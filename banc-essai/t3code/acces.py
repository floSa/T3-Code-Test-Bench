"""Qui peut commander T3 Code : essais d'accès sans droit, avec droit réduit, puis après révocation.

Usage (cage démarrée) : python3 banc-essai/t3code/acces.py > resultat.txt
Aucun jeton n'est affiché ; les sessions créées ici sont révoquées à la fin.
"""
import json
import subprocess
import time
import urllib.error
import urllib.request

B = "http://127.0.0.1:3773"


def t3(*c):
    return subprocess.run(["docker", "exec", "-w", "/projets/velo-boutique", "essai-t3code", "t3", *c], capture_output=True, text=True).stdout


def appel(chemin, corps=None, jeton=None, **entetes):
    h = {"content-type": "application/json", "accept": "application/json, text/event-stream", **entetes}
    if jeton:
        h["authorization"] = f"Bearer {jeton}"
    q = urllib.request.Request(B + chemin, data=json.dumps(corps).encode() if corps is not None else None, headers=h)
    try:
        with urllib.request.urlopen(q, timeout=15) as r:
            return r.status, r.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode()


def ligne(quoi, attendu, r):
    code, texte = r
    print(f"{'OK ' if code in attendu else 'NON'} {quoi:62} {code}  {texte[:110]!r}")


INIT = {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "essai", "version": "1"}}}
SHELL = "/api/projects"

if __name__ == "__main__":
    ligne("page d'accueil sans droit (coquille vide de l'interface)", {200}, (appel("/")[0], ""))
    ligne("liste des projets et fils sans droit", {401}, appel(SHELL))
    ligne("MCP sans droit", {401}, appel("/mcp", INIT))
    ligne("jeton inventé", {401}, appel(SHELL, jeton="invente"))
    j = json.loads(t3("auth", "session", "issue", "--scope", "orchestration:read", "--ttl", "10m", "--label", "essai lecture", "--json"))
    jeton, sid = j.get("token") or j.get("accessToken"), j.get("sessionId")
    ligne("lecture avec un jeton limité à la lecture", {200}, (lambda r: (r[0], "contenu reçu" if r[0] == 200 else r[1]))(appel(SHELL, jeton=jeton)))
    ligne("ordre envoyé avec ce même jeton de lecture", {403}, appel("/api/projects/mutate", {"type": "project.create", "commandId": "essai-1", "projectId": "essai-interdit", "title": "Interdit", "workspaceRoot": "/tmp"}, jeton=jeton))
    ligne("MCP avec ce jeton (il faut une autorisation OAuth à part)", {401, 403}, appel("/mcp", INIT, jeton=jeton))
    t3("auth", "session", "revoke", sid)
    ligne("lecture après révocation", {401}, appel(SHELL, jeton=jeton))

    # adresse d'appairage : une seule fois, et pas après sa durée de vie
    def code(duree):
        return json.loads(t3("auth", "pairing", "create", "--ttl", duree, "--label", "essai", "--json"))["credential"]

    def entrer(c):
        r = appel("/api/auth/browser-session", {"credential": c})
        return r[0], "session ouverte" if r[0] == 200 else r[1]

    c = code("5m")
    ligne("code d'appairage, première utilisation", {200}, entrer(c))
    ligne("même code, seconde utilisation", {401}, entrer(c))
    c = code("1s")
    time.sleep(3)
    ligne("code d'appairage expiré", {401}, entrer(c))
    for s in json.loads(t3("auth", "session", "list", "--json")):
        if s.get("client", {}).get("label") == "essai" or s.get("label") == "essai":
            t3("auth", "session", "revoke", s["sessionId"])
