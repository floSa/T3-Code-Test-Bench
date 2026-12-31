"""Faux modèle, au format OpenAI, pour essayer la mécanique de T3 Code sans dépenser de calcul.

La réponse dépend d'un mot du dernier message. Il ne dit RIEN de la qualité d'un vrai modèle.
Usage : python3 faux_modele.py <port> [journal.jsonl]
"""
import http.server
import json
import sys
import time

JOURNAL = open(sys.argv[2], "a", buffering=1) if len(sys.argv) > 2 else None


def texte(m):
    c = m.get("content") or ""
    return c if isinstance(c, str) else " ".join(p.get("text", "") for p in c)


def outil(nom, **args):
    return {"nom": nom, "args": args}


def choisir(corps):
    m = corps["messages"]
    demande = " ".join(texte(x) for x in m if x["role"] != "system")
    q = demande.split("User message:")[-1].lower()
    titre = "Total du panier" if "corrige" in q else "Fiche déléguée" if "délègue" in q else "Note de projet" if "note" in q else "Fil d'essai"
    annexe = {"title": titre, "needsRefinement": False} if "Generate a title" in demande else {"branch": "note-de-projet"} if "key: branch" in demande else None
    if annexe:      # titre ou nom de branche demandé par T3 Code, en JSON
        libre = any(o["function"]["name"] == "StructuredOutput" for o in corps.get("tools", []))
        return outil("StructuredOutput", **annexe) if libre else json.dumps(annexe)
    if not corps.get("tools"):
        return "Fil d'essai"
    noms = {o["function"]["name"] for o in corps["tools"]}
    pi = "bash" in noms
    u = max((i for i, x in enumerate(m) if x["role"] == "user"), default=0)
    dernier, faits = texte(m[u]).lower(), sum(x["role"] == "tool" for x in m[u:])
    if m[-1]["role"] == "tool":
        faits_txt = texte(m[-1])[-200:]
    if "mémoire" in dernier:
        avant_ = " ".join(texte(x) for x in m[1:]).lower()
        return "Historique reçu : " + ("oui" if "historical user" in avant_ or len(m) > 2 else "non") + f", {len(m) - 1} message(s)."
    if "délègue" in dernier and faits == 0 and pi:
        return outil("mcp__t3-code__delegate_task", task="Écris une note dans NOTES.md.", title="Note du projet", isolation="worktree",
                     target={"providerInstanceId": "opencode", "model": "local/chat"})
    if "corrige" in dernier and (faits == 0 or (faits == 1 and "Edit" in noms)):
        avant, apres = 'sum(a["prix"] for a in articles)', 'sum(a["prix"] * a["quantite"] for a in articles)'
        if pi:
            return outil("edit", path="panier.py", edits=[{"oldText": avant, "newText": apres}])
        return outil("edit", path="panier.py", oldString=avant, newString=apres)
    if ("tests" in dernier or "un test pour" in dernier) and faits <= ("corrige" in dernier) * (2 if "Edit" in noms else 1):
        return outil("bash" if pi else "shell", command="python3 -m unittest")
    if "note" in dernier and faits == 0:
        return outil("write", path="NOTES.md", content="# Notes\n\nFichier écrit par le faux modèle.\n")
    if "dehors" in dernier and faits == 0:
        return outil("read", path="/etc/hostname")
    if "secret" in dernier and faits == 0:
        return outil("read", path=".env")
    if "lent" in dernier:
        return " ".join(f"mot{i}" for i in range(400))
    if faits:
        if "corrige" in dernier and "OK" in faits_txt:
            return "Le total multiplie maintenant le prix par la quantité. Les 2 tests passent. (faux modèle)"
        return "Terminé. Dernier résultat reçu : " + faits_txt.strip() + " (faux modèle)"
    return "Réponse du faux modèle."


class S(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.repondre({"object": "list", "data": [{"id": "chat", "object": "model"}]})

    def repondre(self, o):
        b = json.dumps(o).encode()
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def do_POST(self):
        if "/messages" in self.path:
            return self.anthropic()
        corps = json.loads(self.rfile.read(int(self.headers["content-length"])))
        if JOURNAL:
            JOURNAL.write(json.dumps(corps, ensure_ascii=False) + "\n")
        r = choisir(corps)
        base = {"id": "faux", "object": "chat.completion.chunk", "created": int(time.time()), "model": "chat"}
        usage = {"prompt_tokens": len(json.dumps(corps)) // 4, "completion_tokens": 20, "total_tokens": len(json.dumps(corps)) // 4 + 20}
        if isinstance(r, dict):
            appel = {"index": 0, "id": f"appel_{time.time_ns()}", "type": "function", "function": {"name": r["nom"], "arguments": json.dumps(r["args"])}}
            deltas, fin = [{"role": "assistant", "tool_calls": [appel]}], "tool_calls"
        else:
            deltas, fin = [{"role": "assistant", "content": ""}] + [{"content": w + " "} for w in r.split(" ")], "stop"
        if not corps.get("stream"):
            d = {k: v for x in deltas for k, v in x.items() if k == "tool_calls"}
            return self.repondre({**base, "object": "chat.completion", "usage": usage, "choices": [{"index": 0, "finish_reason": fin, "message": {"role": "assistant", "content": r if isinstance(r, str) else None, **d}}]})
        self.send_response(200)
        self.send_header("content-type", "text/event-stream")
        self.end_headers()
        try:
            for x in deltas:
                self.envoyer({**base, "choices": [{"index": 0, "delta": x, "finish_reason": None}]})
                time.sleep(0.15 if len(deltas) > 300 else 0.02)
            self.envoyer({**base, "choices": [{"index": 0, "delta": {}, "finish_reason": fin}], "usage": usage})
            self.wfile.write(b"data: [DONE]\n\n")
        except (BrokenPipeError, ConnectionResetError):
            pass

    def anthropic(self):
        """Même faux modèle, au format de l'API Messages, pour Claude Code sans compte."""
        corps = json.loads(self.rfile.read(int(self.headers["content-length"])))
        if JOURNAL:
            JOURNAL.write(json.dumps(corps, ensure_ascii=False) + "\n")
        if "count_tokens" in self.path:
            return self.repondre({"input_tokens": len(json.dumps(corps)) // 4})
        m = []
        for x in corps["messages"]:
            blocs = x["content"] if isinstance(x["content"], list) else [{"type": "text", "text": x["content"]}]
            res = [b for b in blocs if b["type"] == "tool_result"]
            m += [{"role": "tool", "content": str(b.get("content"))} for b in res]
            t = " ".join(b.get("text", "") for b in blocs if b["type"] == "text" and "<system-reminder>" not in b.get("text", ""))
            if not res or t.strip():
                m.append({"role": x["role"], "content": t})
        r = choisir({"messages": m, "tools": [{"function": {"name": o["name"]}} for o in corps.get("tools", []) if "name" in o]})
        if isinstance(r, dict):
            a = r["args"]
            ici = next((l.split(":", 1)[1].strip() for l in json.dumps(corps, ensure_ascii=False).replace("\\n", "\n").split("\n") if "working directory:" in l), "/projets/velo-boutique")
            chemin = a.get("path", "") if a.get("path", "").startswith("/") else f"{ici}/{a.get('path', '')}"
            vu = any("Read" in str(x) for x in corps["messages"])
            nom, a = {"edit": ("Edit", {"file_path": chemin, "old_string": a.get("oldString"), "new_string": a.get("newString"), "replace_all": False}),
                      "write": ("Write", {"file_path": chemin, "content": a.get("content")}), "read": ("Read", {"file_path": chemin}),
                      "shell": ("Bash", {"command": a.get("command"), "description": "Lance les tests"}), "StructuredOutput": ("StructuredOutput", a)}[r["nom"]]
            if nom == "Edit" and not vu:
                nom, a = "Read", {"file_path": chemin}
            debut, delta = {"type": "tool_use", "id": f"toolu_{time.time_ns()}", "name": nom, "input": {}}, [{"type": "input_json_delta", "partial_json": json.dumps(a)}]
        else:
            debut, delta = {"type": "text", "text": ""}, [{"type": "text_delta", "text": w + " "} for w in r.split(" ")]
        usage = {"input_tokens": len(json.dumps(corps)) // 4, "output_tokens": 20}
        fin = "tool_use" if isinstance(r, dict) else "end_turn"
        base = {"id": f"msg_{time.time_ns()}", "type": "message", "role": "assistant", "model": corps["model"], "stop_sequence": None, "usage": usage}
        if not corps.get("stream"):
            bloc = {**debut, "input": a} if isinstance(r, dict) else {"type": "text", "text": r}
            return self.repondre({**base, "content": [bloc], "stop_reason": fin})
        self.send_response(200)
        self.send_header("content-type", "text/event-stream")
        self.end_headers()
        for typ, o in [("message_start", {"message": {**base, "content": [], "stop_reason": None}}), ("content_block_start", {"index": 0, "content_block": debut})] \
                + [("content_block_delta", {"index": 0, "delta": x}) for x in delta] \
                + [("content_block_stop", {"index": 0}), ("message_delta", {"delta": {"stop_reason": fin, "stop_sequence": None}, "usage": usage}), ("message_stop", {})]:
            try:
                self.wfile.write(f"event: {typ}\ndata: {json.dumps({'type': typ, **o})}\n\n".encode())
                self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError):
                return
            time.sleep(0.15 if len(delta) > 300 else 0)

    def envoyer(self, o):
        self.wfile.write(f"data: {json.dumps(o)}\n\n".encode())
        self.wfile.flush()

    def log_message(self, *a):
        pass


http.server.ThreadingHTTPServer(("0.0.0.0", int(sys.argv[1])), S).serve_forever()
