"""Base des scénarios Playwright du manuel (exécutée DANS le conteneur Playwright, via lancer_captures.sh).

Usage dans un scénario banc-essai/<solution>/captures/manuel.py :

    import sys
    from pathlib import Path
    from playwright.sync_api import sync_playwright
    sys.path.insert(0, str(Path(__file__).parents[2] / "communs"))          # banc-essai/communs
    from session_playwright import Session, ENV

    class MaSession(Session):
        def connexion(self):                       # propre à l'application : à écrire
            self.aller("/login")
            self.pg.locator("input[type=password]").fill(SECRETS["MOT_DE_PASSE"])
            ...

Ce module fournit :
- ENV : variables de banc-essai/communs/banc.env ;
- Session : navigateur 1440 x 900, langue fr-FR ; aller(chemin, attendre=) ; ecran(nom, elements, masques, ...) ;
- ecran() enchaîne : attente d'un élément, annotation (rectangle rouge, pastille numérotée), capture dans
  documentations/img/<chapitre>/<nom>.png, texte de la page dans banc-essai/resultats/<solution>/captures/<chapitre>/<nom>.txt.

Règles qui évitent les reprises (apprises sur cinq manuels) :
- ne jamais attendre « networkidle » : une interface qui interroge son API en continu ne l'atteint jamais ;
  attendre un élément visible (attendre=locator), puis une courte pause ;
- une capture = un écran nouveau ; plein=True pour une page plus haute que la fenêtre ; clip= pour recadrer ;
- les secrets (mot de passe, clé, jeton) sont masqués avec masques=[locator] AVANT la capture ;
- une fenêtre modale plus haute que l'écran : réduire le zoom (page.evaluate("document.body.style.zoom='0.8'")) ou
  capturer l'élément de la fenêtre ; vérifier que les pastilles ne sont pas décalées par le défilement d'une zone.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from annoter import capture  # noqa: E402

RACINE = Path(__file__).resolve().parents[2]


def lire_env(chemin):
    """Lit un fichier KEY=valeur (guillemets facultatifs, commentaires # ignorés)."""
    env = {}
    for ligne in Path(chemin).read_text().splitlines():
        ligne = ligne.strip()
        if not ligne or ligne.startswith("#") or "=" not in ligne:
            continue
        k, v = ligne.split("=", 1)
        env[k.strip()] = v.split(" #")[0].strip().strip('"').strip("'")
    return env


ENV = lire_env(RACINE / "banc-essai/communs/banc.env")
SOLUTION = ENV["SOLUTION"]
URL = ENV["URL_UI_CONTENEUR"]          # adresse vue depuis le conteneur Playwright (nom du conteneur de l'application)
IMG = RACINE / "documentations/img"
TXT = RACINE / f"banc-essai/resultats/{SOLUTION}/captures"


class Session:
    def __init__(self, p, chapitre=None):
        self.b = p.chromium.launch()
        self.ctx = self.b.new_context(viewport={"width": 1440, "height": 900}, locale="fr-FR")
        self.pg = self.ctx.new_page()
        self.chapitre = chapitre

    def aller(self, chemin, attendre=None):
        self.pg.goto(URL + chemin)
        self.pg.wait_for_load_state("load")
        if attendre is not None:
            attendre.wait_for(state="visible", timeout=30000)
        self.pg.wait_for_timeout(2000)

    def connexion(self):
        """À surcharger : ouvrir la page de connexion et se connecter avec les identifiants locaux."""
        raise NotImplementedError

    def ecran(self, nom, elements=(), masques=(), plein=False, clip=None, attendre=None, chapitre=None):
        """Capture annotée. elements : [(locator, "libellé"), ...] dans l'ordre des pastilles 1, 2, 3...
        Renvoie la liste (n, libellé) pour écrire le tableau N° | Élément | Rôle."""
        ch = chapitre or self.chapitre
        if attendre is not None:
            attendre.wait_for(state="visible", timeout=60000)
        self.pg.wait_for_timeout(500)
        return capture(self.pg, IMG / ch / f"{nom}.png", elements, masques, plein, clip, texte=TXT / ch / f"{nom}.txt")

    def fermer(self):
        self.b.close()
