"""Session de captures pour T3 Code. L'adresse d'appairage (usage unique) est lue dans donnees/t3code/appairage.txt, écrit
par preparer.sh, et n'est jamais affichée. L'état du navigateur est gardé dans donnees/t3code/navigateur.json."""
import json
import os
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright as sync

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "communs"))
import session_playwright as sp  # noqa: E402
from session_playwright import RACINE, Session  # noqa: E402

# Sans URL_T3 : la cage (donnees/t3code). Avec : l'installation sur la machine (donnees/t3code-claude).
URL = sp.URL = os.environ.get("URL_T3") or sp.URL
ICI = RACINE / ("donnees/t3code-claude" if os.environ.get("URL_T3") else "donnees/t3code")
ETAT, LIEN = ICI / "navigateur.json", ICI / "appairage.txt"


class T3(Session):
    def __init__(self, p, chapitre=None, neuf=False):
        self.b = p.chromium.launch()
        self.ctx = self.b.new_context(viewport={"width": 1440, "height": 900}, locale="fr-FR",
                                      storage_state=str(ETAT) if ETAT.exists() and not neuf else None)
        self.pg = self.ctx.new_page()
        self.chapitre = chapitre
        self.dehors = set()
        self.pg.on("request", lambda r: self.dehors.add(re.sub(r"\?.*", "", r.url)) if r.url.startswith("http")
                   and "//127.0.0.1" not in r.url else None)
        self.pg.on("websocket", lambda w: self.dehors.add(w.url) if "//127.0.0.1" not in w.url else None)

    def connexion(self):
        if LIEN.exists():
            self.pg.goto(LIEN.read_text().strip())
            LIEN.unlink()
        else:
            self.pg.goto(URL)
        self.pg.wait_for_timeout(6000)
        self.garder()

    def garder(self):
        ETAT.write_text(json.dumps(self.ctx.storage_state(indexed_db=True)))
        ETAT.chmod(0o600)

    def fermer(self):
        self.garder()
        if self.dehors:
            print("requêtes du navigateur hors de 127.0.0.1 :", *sorted(self.dehors), sep="\n  ")
        super().fermer()
