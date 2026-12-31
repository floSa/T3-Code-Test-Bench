"""Captures du manuel : chaque geste est fait à la souris, une capture annotée par étape.

Usage : banc-essai/communs/lancer_captures.sh banc-essai/t3code/captures/manuel.py [partie ...]
Parties, dans l'ordre : installer premier permissions fils agents acces. Point de départ : captures/neuf.sh.
"""
import sys

from commun_t3code import *


class M(T3):
    def vis(self, texte, k=0, role=None, exact=True):
        l = (self.pg.get_by_role(role, name=texte, exact=exact) if role else self.pg.get_by_text(texte, exact=exact)).filter(visible=True)
        return l.nth(k) if k >= 0 else l.last

    def bouton(self, texte, k=0):
        """Le bouton entier qui porte ce texte, icône comprise."""
        return self.vis(texte, k).locator("xpath=ancestor-or-self::*[self::button or @role='button' or @role='option' or @role='menuitemradio' or @role='radio' or @role='link'][1]")

    def att(self, s=1):
        self.pg.wait_for_timeout(int(s * 1000))

    def dire(self, texte, envoyer=True):
        self.pg.locator("[contenteditable=true]").filter(visible=True).last.click()
        self.pg.keyboard.type(texte)
        self.att(.4)
        if envoyer:
            self.pg.keyboard.press("Enter")

    def modele(self, agent, fermer=True):
        """Dans le fil ouvert : choisit l'agent (colonne de gauche), puis son modèle « chat »."""
        self.pg.locator("button").filter(has_text=re.compile("chat|Opus|Pi default")).filter(visible=True).last.click()
        self.att()
        d = self.pg.get_by_role("dialog", name="Choisir un modèle")
        d.get_by_role("button", name=agent, exact=True).click()
        self.att(.6)
        return d, d.get_by_role("option", name=re.compile("^chat")).first

    def nouveau(self):
        self.aller("/")
        self.att()

    def approuver(self):
        b = self.pg.get_by_role("button", name=re.compile("^(Approuver|Approve)$")).filter(visible=True).first
        b.wait_for(timeout=120000)
        return b


def installer(s):
    pg = s.pg
    s.aller("/pair")
    s.ecran("01-appairage", [(pg.get_by_role("textbox").first, ""), (s.vis("Continue", role="button"), "")])
    pg.goto("about:blank")
    s.connexion()
    pg.get_by_text("Add more agents").click()
    s.att()
    s.ecran("02-accueil", [(s.vis("Ready"), ""), (pg.get_by_text("OpenCode", exact=True).locator("xpath=following::button[1]"), ""),
                           (pg.get_by_text("Pi", exact=True).locator("xpath=following::button[1]"), ""), (s.vis("Find my projects", role="button"), ""),
                           (pg.get_by_role("checkbox").first, ""), (s.vis("Start", role="button"), ""), ((352, 846, 545, 24), "")])
    for a in ("OpenCode", "Pi"):
        pg.get_by_text(a, exact=True).locator("xpath=following::button[normalize-space()='Turn on'][1]").click()
        s.att(4)
    s.vis("Start", role="button").click()
    s.att(2)
    s.aller("/settings/general")
    l = pg.get_by_text("Language", exact=True).first
    l.scroll_into_view_if_needed()
    l.locator("xpath=following::button[1] | following::*[@role='combobox'][1]").first.click()
    s.att()
    pg.get_by_role("option", name="Français").click()
    s.att(2)
    s.ecran("03-langue", [(pg.get_by_text("Langue", exact=True).locator("xpath=following::*[@role='combobox'][1]").first, ""),
                          (pg.get_by_text("Télémétrie", exact=True).locator("xpath=following::*[@role='combobox'][1]").first, "")])
    s.aller("/settings/threads")
    s.vis("Accès complet").click()
    s.att()
    s.ecran("04-permission-de-depart", [(pg.get_by_role("option", name=re.compile("^Supervisé")).first, ""), (pg.get_by_role("option", name=re.compile("^Accès complet")).first, "")])
    pg.get_by_role("option", name=re.compile("^Supervisé")).first.click()
    s.att()
    s.vis("Opus 5.6").click()
    s.att()
    d = pg.get_by_role("dialog", name="Choisir un modèle")
    oc, m = d.get_by_role("button", name="OpenCode", exact=True), d.get_by_role("option", name=re.compile("chat")).first
    oc.click()
    s.att()
    s.ecran("05-modele-de-depart", [(oc, ""), (m, "")])
    m.click()
    s.att(1.5)
    choix = pg.get_by_role("button", name="low").locator("xpath=preceding::button[1]")
    suite = pg.get_by_text("Suggérer le prochain prompt", exact=True).locator("xpath=following::*[@role='switch'][1]")
    suite.scroll_into_view_if_needed()
    suite.click()
    choix.click()
    s.att()
    oc.click()
    s.att()
    s.ecran("06-textes-annexes", [(oc, ""), (m, ""), (suite, "")])
    m.click()
    s.att(1.5)
    s.aller("/")
    pg.get_by_role("button", name="Ajouter un projet").last.click()
    s.att()
    s.ecran("07-ajouter-un-projet", [(s.bouton("Dossier local"), "")])
    s.vis("Dossier local").click()
    s.att()
    pg.keyboard.press("Control+a")
    pg.keyboard.type("/projets/velo-boutique/")
    s.att(2)
    s.ecran("08-dossier-du-projet", [(pg.get_by_role("dialog").get_by_role("combobox").first, ""), (pg.get_by_role("dialog").get_by_role("button", name=re.compile("Ajouter")).first, "")])
    pg.get_by_role("dialog").get_by_role("button", name=re.compile("Ajouter")).first.click()
    s.att(4)


def corriger(s, garder=lambda *a: None):
    """Le fil de départ : une correction, deux approbations. Sert aussi au vrai modèle, qui peut demander davantage."""
    s.dire("Corrige l'erreur de panier.py, puis lance les tests.")
    n = 0
    while n < 12:
        fin = s.pg.get_by_text(re.compile("^A travaillé pendant")).filter(visible=True)
        b = s.pg.get_by_role("button", name=re.compile("^(Approuver|Approve)$")).filter(visible=True)
        s.pg.wait_for_function("() => [...document.querySelectorAll('*')].some(e => e.children.length == 0 && e.offsetParent && /^(Approuver|Approve|A travaillé pendant.*)$/.test(e.textContent.trim()))", timeout=300000)
        s.att(.7)
        if not b.count():
            break
        n += 1
        garder(n, b.first)
        b.first.click()
        s.att(1.5)
    fin.first.wait_for()
    return n


def reseau(s):
    """Coupe la recherche de mises à jour, seule source d'appels extérieurs restante."""
    pg = s.pg
    s.aller("/settings/maintenance")
    v = pg.get_by_text("Vérification des mises à jour des fournisseurs", exact=True).locator("xpath=following::*[@role='switch'][1]")
    if v.get_attribute("aria-checked") == "true":
        v.click()
    s.att()
    s.ecran("09-mises-a-jour", [(v, ""), (pg.get_by_text("Poursuivre les fils après un redémarrage", exact=True).locator("xpath=following::*[@role='switch'][1]"), "")])


def utilisation(s):
    pg = s.pg
    s.nouveau()
    pg.keyboard.press("Control+u")
    s.att(3)
    s.ecran("05-autoriser-la-lecture", [(pg.get_by_role("switch").filter(visible=True).first, ""), (s.vis("Ne pas autoriser", role="button"), ""), (s.vis("Autoriser", role="button"), "")])
    s.vis("Autoriser", role="button").click()
    s.att(5)
    s.vis("Tokens").click()
    s.att(4)


def premier(s):
    pg = s.pg
    s.nouveau()
    s.dire("Corrige l'erreur de panier.py, puis lance les tests.", envoyer=False)
    s.ecran("01-nouveau-fil", [(pg.locator("[contenteditable=true]").filter(visible=True).last, ""), (s.bouton(re.compile("^chat local")), ""),
                               (s.bouton("Checkout actuel"), ""), (s.bouton("Supervisé"), ""), (s.vis("Envoyer le message", role="button"), "")])
    pg.keyboard.press("Control+a")
    pg.keyboard.press("Delete")
    s.att(.5)

    def garder(n, b):
        carte = pg.get_by_text(re.compile("^Approbation de|^Approbation requise")).filter(visible=True).last
        plus = b.locator("xpath=following::button[1]")
        refus = pg.get_by_role("button", name=re.compile("^(Refuser|Decline)$")).filter(visible=True).first
        if n <= 2:
            s.ecran(f"0{n + 1}-approbation-{n}", [(carte, ""), (refus, ""), (b, ""), (plus, ""), (pg.get_by_text("Approbation", exact=True).filter(visible=True).first, "")])

    corriger(s, garder)
    s.att(3)
    s.ecran("04-resultat", [(pg.get_by_text(re.compile("^A travaillé pendant")).filter(visible=True).first, ""), (s.bouton("Modifications"), "")])
    s.vis("Modifications").click()
    s.att(2)
    pg.get_by_role("button", name=re.compile("panier.py$")).filter(visible=True).first.click()
    s.att(1.5)
    pg.mouse.move(1100, 230)
    s.att(.6)
    s.ecran("05-relire", [(s.vis("Portée du diff : Modifications", role="button"), ""), ((905, 208, 530, 19), ""), ((905, 229, 530, 19), ""), ((924, 229, 19, 19), "")])
    pg.mouse.click(934, 238)
    s.att()
    pg.keyboard.type("Ajoute un test pour un panier vide.")
    s.att(.5)
    s.ecran("06-commenter", [(pg.locator("textarea").filter(visible=True).last, ""), (s.vis("Commenter"), "")])
    s.vis("Commenter").click()
    s.att()
    s.ecran("07-envoyer-le-commentaire", [(s.vis(re.compile("panier.py L6")), ""), (s.vis("Envoyer le message", role="button"), "")])


def permissions(s):
    pg = s.pg
    s.nouveau()
    s.vis("Supervisé").click()
    s.att()
    s.ecran("01-changer-de-mode", [(e, "") for e in pg.locator("[role=radio],[role=menuitemradio]").filter(visible=True).all()])


def fils(s):
    pg = s.pg
    s.nouveau()
    s.vis("Checkout actuel", k=-1).click()
    s.att()
    s.ecran("01-choisir-l-espace", [(s.pg.get_by_role("menuitemradio", name=re.compile("Checkout actuel|Check")).first, ""), (s.bouton("Nouveau worktree"), "")])
    s.vis("Nouveau worktree").click()
    s.att()
    s.dire("Écris une note dans NOTES.md.")
    s.approuver()
    s.att()
    s.ecran("02-deux-fils", [(pg.get_by_text("Approbation", exact=True).filter(visible=True).first, ""), (s.vis(re.compile("^t3-"), -1), ""),
                             (s.vis(re.compile("^t3/"), -1), "")])
    s.approuver().click()
    s.att(6)
    s.vis("Modifications").click()
    s.att(2)
    s.ecran("03-changements-du-fil", [(s.vis("Portée du diff : Modifications", role="button"), ""), (pg.get_by_text("NOTES.md", exact=True).filter(visible=True).last, "")])
    s.aller("/settings/worktrees")
    s.att(2)


def agents(s):
    pg = s.pg
    s.nouveau()
    pg.get_by_text("Note de projet").filter(visible=True).first.click()
    s.att(2)
    d, m = s.modele("Pi")
    s.ecran("01-changer-d-agent", [(d.get_by_role("button", name="Pi", exact=True), ""), (m, "")])
    m.click()
    s.att()
    pg.keyboard.press("Escape")
    s.dire("Quelle mémoire reste-t-il de ce fil ?")
    pg.get_by_text(re.compile("^Historique reçu")).first.wait_for(timeout=60000)
    s.att(2)
    s.ecran("02-transfert", [(s.vis("Transfert de contexte"), ""), (pg.get_by_text(re.compile("^Historique reçu")).first, "")])
    s.nouveau()
    d, m = s.modele("Pi")
    m.click()
    s.att()
    pg.keyboard.press("Escape")
    s.dire("Délègue à OpenCode l'écriture d'une fiche.")
    s.approuver()
    s.att()
    s.ecran("03-demande-de-delegation", [(s.vis("Approbation de commande"), ""), (s.approuver(), "")])
    s.approuver().click()
    pg.get_by_text(re.compile("^Approbation requise par")).first.wait_for(timeout=60000)
    s.att(1.5)
    s.ecran("04-tache-deleguee", [(s.vis("Note du projet"), ""), (pg.get_by_text(re.compile("^Approbation requise par")).first, ""), (s.approuver(), ""), (s.vis(re.compile("^Lignée")), "")])
    s.approuver().click()
    s.att(8)


def acces(s):
    sys.path.insert(0, str(RACINE / "banc-essai/t3code"))
    import essai_mcp
    pg = s.pg
    s.ctx.route("http://127.0.0.1:9999/**", lambda r: r.fulfill(status=200, body="retour"))
    code = (ICI / "code-mcp.txt").read_text().split()
    clients = {}
    for i, (nom, mode) in enumerate((("Agent en lecture seule", "Lecture seule"), ("Agent supervisé", "Supervisé"))):
        c = clients[mode] = essai_mcp.Client(nom)
        s.pg.goto(c.adresse)
        s.att(2.5)
        champ = pg.get_by_placeholder("Coller un code")
        champ.fill(code[i])
        s.att()
        par_defaut = pg.get_by_role("button", name=re.compile("^Approuver")).first.inner_text()
        print("choix présélectionné après le code :", par_defaut)
        s.vis(mode).click()
        s.att(.5)
        b = s.vis(f"Approuver {mode}", role="button")
        if i == 0:
            s.ecran("01-autoriser-un-agent", [(champ, ""), (s.bouton("Lecture seule"), ""), (b, "")], masques=[champ])
        b.click()
        s.att(2.5)
        c.finir(pg.url)
        print(nom, "droits :", c.droits)
    lit, agit = clients["Lecture seule"], clients["Supervisé"]
    proj = lit.outil("t3_project_list")[1]["result"]["structuredContent"]["projects"][0]["id"]
    print("lecture seule, liste des projets : reçue ; outils visibles :", len(lit.appel("tools/list")[1]["result"]["tools"]))
    a = dict(projectId=proj, title="Tests demandés par un autre agent", message="Lance les tests.", modelSelection={"instanceId": "opencode", "model": "local/chat"},
             workspaceStrategy={"type": "root"})
    dire = lambda r: r[1]["result"]["content"][0]["text"][:230]
    print("lecture seule, lancer un fil :", dire(lit.outil("t3_thread_launch", clientRequestId="e1", **a)))
    print("supervisé, lancer un fil en accès complet :", dire(agit.outil("t3_thread_launch", clientRequestId="e2", runtimeMode="full-access", **a)))
    r = agit.outil("t3_thread_launch", clientRequestId="e3", runtimeMode="approval-required", **a)
    print("supervisé, lancer un fil supervisé : état", r[1]["result"]["structuredContent"]["status"])
    s.att(6)
    s.aller("/settings/access")
    s.ecran("02-qui-peut-se-connecter", [(s.vis("Utiliser dans une autre app (MCP)"), ""), (s.vis("Déconnecter les autres clients"), ""), (s.vis("Créer un lien"), ""), (s.vis("Agent en lecture seule"), ""), (s.vis("Accès réseau"), "")])
    s.vis("Déconnecter les autres clients").click()
    s.att(1.5)
    conf = pg.get_by_role("alertdialog").get_by_role("button").last
    if conf.count():
        conf.click()
        s.att(2)
    print("après déconnexion, lecture :", lit.outil("t3_project_list")[0])


def fournisseurs(s):
    """Sans CLAUDE_LOCAL_URL dans service/.env : Claude Code est vu comme non connecté, comme sur une machine neuve."""
    pg = s.pg
    s.aller("/settings/providers")
    s.att(4)
    s.vis("OpenCode").click()
    s.att(2)
    env = pg.get_by_role("button", name="Ajouter une variable").filter(visible=True).first
    s.ecran("01-agent-pret", [(s.bouton("OpenCode"), ""), (pg.get_by_role("switch").filter(visible=True).first, ""),
                              (pg.get_by_placeholder("opencode", exact=True).first, ""), (env, "")])
    s.vis("Claude").click()
    s.att(2)
    s.ecran("02-claude-non-connecte", [(s.bouton("Claude"), ""), (pg.get_by_role("button", name="Se connecter").filter(visible=True).first, ""),
                                       (pg.get_by_placeholder("~/.claude", exact=True).first, "")])


def local(s):
    """Avec un vrai modèle local : la correction du panier, jusqu'à la relecture."""
    from banc_local import attendre
    pg = s.pg
    s.nouveau()
    s.dire("Corrige l'erreur de panier.py, puis lance les tests.")
    s.att(4)
    print("approbations :", len(attendre(s)[0]))
    relire_local(s)


def relire_local(s):
    """Rouvre le dernier fil et relit son changement. La durée est masquée : carte graphique partagée le jour de l'essai."""
    pg = s.pg
    s.nouveau()
    if not pg.get_by_text("Rechercher", exact=True).filter(visible=True).count():  # liste de gauche repliée par un passage précédent
        pg.keyboard.press("Control+b")
        s.att()
    pg.get_by_text(re.compile("^Corrige l'erreur de panier")).filter(visible=True).first.click()
    s.att(2)
    onglet = pg.get_by_text("Diff", exact=True).filter(visible=True)
    (onglet if onglet.count() else pg.get_by_role("button", name=re.compile("^Modifications")).filter(visible=True)).first.click()
    s.att(3)
    pg.keyboard.press("Control+b")
    s.att()
    pg.mouse.click(917, 108)  # flèche devant panier.py, premier et seul fichier changé
    s.att(2)
    s.ecran("03-reponse-du-modele-local", [(pg.get_by_role("listitem").filter(has_text="total").filter(visible=True).first, ""), (pg.get_by_role("listitem").filter(has_text="remise").filter(visible=True).first, ""),
                                           ((905, 329, 530, 58), "")],
            masques=[pg.get_by_text(re.compile("^A travaillé pendant")).filter(visible=True).first])


PARTIES = {"fournisseurs": ("07-modele-local", fournisseurs), "local": ("07-modele-local", local), "relire_local": ("07-modele-local", relire_local), "installer": ("02-installer", installer), "reseau": ("02-installer", reseau), "utilisation": ("06-changer-d-agent", utilisation), "premier": ("03-premier-fil", premier), "permissions": ("04-permissions", permissions),
           "fils": ("05-plusieurs-fils", fils), "agents": ("06-changer-d-agent", agents), "acces": ("08-acces", acces)}

if __name__ == "__main__":
    for nom in sys.argv[1:]:
        chapitre, f = PARTIES[nom]
        with sync() as p:
            s = M(p, chapitre)
            s.pg.set_default_timeout(15000)
            try:
                f(s)
            except Exception:
                s.pg.screenshot(path="/depot/donnees/exploration/erreur.png")
                raise
            finally:
                s.fermer()
        print("partie finie :", nom)
