"""Un agent extérieur se connecte à T3 Code par MCP (OAuth, autorisation donnée dans le navigateur).

Appelé par le scénario de captures : `Client()` prépare l'adresse d'autorisation, `finir(adresse de retour)` échange le code.
Aucun jeton n'est affiché. Bibliothèque standard seulement.
"""
import base64
import hashlib
import json
import secrets
import urllib.error
import urllib.parse
import urllib.request

B = "http://127.0.0.1:3773"
RETOUR = "http://127.0.0.1:9999/retour"


def http(url, corps=None, forme=False, **h):
    donnees = None
    if corps is not None:
        donnees = (urllib.parse.urlencode(corps) if forme else json.dumps(corps)).encode()
        h["content-type"] = "application/x-www-form-urlencoded" if forme else "application/json"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, donnees, h), timeout=60) as r:
            return r.status, r.read().decode(), r.headers
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode(), e.headers


class Client:
    def __init__(self, nom="Agent extérieur d'essai"):
        self.meta = json.loads(http(B + "/.well-known/oauth-authorization-server")[1])
        code, t, _ = http(self.meta["registration_endpoint"], {"client_name": nom, "redirect_uris": [RETOUR], "token_endpoint_auth_method": "none",
                                                              "grant_types": ["authorization_code", "refresh_token"], "response_types": ["code"]})
        assert code in (200, 201), t
        self.id, self.verif, self.session, self.jeton, self.n = json.loads(t)["client_id"], secrets.token_urlsafe(48), None, None, 0
        defi = base64.urlsafe_b64encode(hashlib.sha256(self.verif.encode()).digest()).rstrip(b"=").decode()
        self.adresse = self.meta["authorization_endpoint"] + "?" + urllib.parse.urlencode({
            "response_type": "code", "client_id": self.id, "redirect_uri": RETOUR, "code_challenge": defi, "code_challenge_method": "S256",
            "state": "essai", "scope": "orchestration:read orchestration:operate", "resource": B + "/mcp"})

    def finir(self, retour):
        code = urllib.parse.parse_qs(urllib.parse.urlparse(retour).query)["code"][0]
        s, t, _ = http(self.meta["token_endpoint"], {"grant_type": "authorization_code", "code": code, "redirect_uri": RETOUR, "client_id": self.id,
                                                    "code_verifier": self.verif, "resource": B + "/mcp"}, forme=True)
        assert s == 200, t
        self.jeton = json.loads(t)["access_token"]
        self.droits = json.loads(t).get("scope")
        self.appel("initialize", protocolVersion="2025-06-18", capabilities={}, clientInfo={"name": "essai", "version": "1"})
        self.appel("notifications/initialized")

    def appel(self, methode, **p):
        self.n += 1
        corps = {"jsonrpc": "2.0", "method": methode, "params": p}
        if not methode.startswith("notifications"):
            corps["id"] = self.n
        h = {"authorization": f"Bearer {self.jeton}", "accept": "application/json, text/event-stream", "mcp-protocol-version": "2025-06-18"}
        if self.session:
            h["mcp-session-id"] = self.session
        s, t, e = http(B + "/mcp", corps, **h)
        self.session = e.get("mcp-session-id") or self.session
        lignes = [x[6:] for x in t.splitlines() if x.startswith("data: ")]
        return s, json.loads(lignes[-1] if lignes else t or "{}")

    def outil(self, nom, **a):
        return self.appel("tools/call", name=nom, arguments=a)
