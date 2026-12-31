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
    if not corps.get("tools"):
        q = texte(m[-1])
        if "key: branch" in q:
            return json.dumps({"branch": "note-de-projet"})
        return json.dumps({"title": "Fil du faux modèle"}) if "JSON" in q else "Fil du faux modèle"
    noms = {o["function"]["name"] for o in corps["tools"]}
    pi = "bash" in noms
    u = max((i for i, x in enumerate(m) if x["role"] == "user"), default=0)
    dernier, faits = texte(m[u]).lower(), sum(x["role"] == "tool" for x in m[u:])
    if m[-1]["role"] == "tool":
        faits_txt = texte(m[-1])[-200:]
    if "mémoire" in dernier:
        avant_ = " ".join(texte(x) for x in m[1:]).lower()
        return "Historique reçu : " + ("oui" if "historical user" in avant_ or len(m) > 2 else "non") + f", {len(m) - 1} message(s)."
    if "corrige" in dernier and faits == 0:
        avant, apres = 'sum(a["prix"] for a in articles)', 'sum(a["prix"] * a["quantite"] for a in articles)'
        if pi:
            return outil("edit", path="panier.py", edits=[{"oldText": avant, "newText": apres}])
        return outil("edit", path="panier.py", oldString=avant, newString=apres)
    if "tests" in dernier and faits <= ("corrige" in dernier):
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
        return "Terminé. Dernier résultat reçu : " + faits_txt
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

    def envoyer(self, o):
        self.wfile.write(f"data: {json.dumps(o)}\n\n".encode())
        self.wfile.flush()

    def log_message(self, *a):
        pass


http.server.ThreadingHTTPServer(("0.0.0.0", int(sys.argv[1])), S).serve_forever()
