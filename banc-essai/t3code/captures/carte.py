"""Carte de l'interface : ouvre chaque page de réglages, garde une capture de repérage et le texte."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from commun_t3code import T3, sync  # noqa: E402

PAGES = {"general": "Général", "apparence": "Apparence", "discussion": "Discussion", "diffs": "Diffs et pull requests",
         "raccourcis": "Raccourcis clavier", "voix": "Voix", "snapshots": "SnapShots", "fournisseurs": "Fournisseurs",
         "outils": "Outils", "conversations": "Conversations", "navigateur": "Navigateur", "appareils": "Appareils",
         "taches-planifiees": "Tâches planifiées", "projets": "Projets", "versions-et-tickets": "Versions et tickets",
         "worktrees": "Worktrees", "environnements": "Environnements", "partage": "Partage et accès",
         "maintenance": "Maintenance", "labs": "Labs", "a-propos": "À propos", "archives": "Archives"}

if __name__ == "__main__":
    with sync() as p:
        s = T3(p, "carte")
        s.connexion()
        s.aller("/settings/general")
        for nom, titre in PAGES.items():
            s.pg.get_by_role("button", name=titre, exact=True).last.click()
            s.pg.wait_for_timeout(1800)
            print(nom, s.pg.url)
            s.ecran(nom)
        s.fermer()
