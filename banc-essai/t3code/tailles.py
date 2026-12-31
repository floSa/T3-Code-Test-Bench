"""Taille des premières demandes envoyées au modèle par chaque agent, d'après le journal du faux modèle.

Usage : python3 banc-essai/t3code/tailles.py <journal.jsonl>"""
import json
import statistics
import sys

par = {}
for ligne in open(sys.argv[1]):
    d = json.loads(ligne)
    consigne = json.dumps(d.get("system") or [m for m in d.get("messages", []) if m["role"] in ("system", "developer")], ensure_ascii=False)
    outils = d.get("tools") or []
    if sum(m["role"] == "user" for m in d.get("messages", [])) > 1 or any(m["role"] == "assistant" for m in d["messages"]):
        continue
    nom = "OpenCode" if "running in OpenCode" in consigne else "Claude Code" if "Claude" in consigne[:600] else "Pi" if "pi" in consigne[:400].lower() else "autre"
    nom += f", {len(outils)} outils" if outils else ", sans outil (titre, branche)"
    par.setdefault(nom, []).append(len(json.dumps(d["messages"], ensure_ascii=False)) + len(json.dumps(outils, ensure_ascii=False)) + len(json.dumps(d.get("system") or "", ensure_ascii=False)))
for nom, t in sorted(par.items()):
    print(f"{nom:45} {len(t):4} demande(s), médiane {int(statistics.median(t)):6} caractères, environ {int(statistics.median(t) / 4):5} jetons")
