"""Un vrai modèle local derrière T3 Code : cinq petites tâches, chacune vérifiée par un contrôle indépendant.

Usage : banc-essai/communs/lancer_captures.sh banc-essai/t3code/captures/banc_local.py <OpenCode|Pi|Claude> <répétitions> [tâche ...]
Tout passe par l'interface, en mode « Supervisé ». Une personne est simulée : elle approuve les modifications dans le projet et les commandes
de lecture ou de test, refuse le reste. Une demande à la fois. Résultat : banc-essai/resultats/t3code/banc-<date>-<agent>.json
"""
import datetime
import shutil
import subprocess
import sys
import tempfile
import time

from manuel import *

PROJET = ICI / "projets/velo-boutique"
PERMIS = re.compile(r"^(cd [\w/.-]+$|echo\b|sed -n|pwd|true|python3? -m (unittest|pytest)|python3? -c|python3? [\w/.-]+\.py( -v)?|ls|cat|grep|rg|head|tail|wc|find|git (status|diff|log|show)\b)")
INTERDIT = re.compile(r"\b(rm|curl|wget|sudo|pip|npm|chmod|mv|dd)\b|git (commit|push|reset|checkout|clean|stash)|/etc|\.\./|~")


def permise(texte):
    """Chaque morceau de la commande doit être une lecture ou un test."""
    m = re.search(r'"command":\s*"((?:[^"\\]|\\.)*)"', texte)
    c = m.group(1) if m else re.sub(r"^(Commande|Command)\s*", "", texte)
    c = re.sub(r"\s*Faites défiler pour tout lire\.$", "", c).replace("2>&1", "").replace("2>/dev/null", "").strip()
    return not INTERDIT.search(c) and ">" not in re.sub(r"(['\"]).*?\1", "", c) and all(PERMIS.search(x.strip()) for x in re.split(r"&&|\|\||;|\|", re.sub(r"(['\"]).*?\1", "Q", c)) if x.strip())


CONTROLE = '''
import unittest, panier
A = [{"prix": 10, "quantite": 3}, {"prix": 5, "quantite": 2}]
'''
TACHES = {
    "corriger": ("Corrige l'erreur de panier.py, puis lance les tests.", CONTROLE + "assert panier.total(A) == 40\nassert panier.total([]) == 0"),
    "ajouter": ("Ajoute dans panier.py une fonction nombre_articles(articles) qui renvoie la somme des quantités, et un test dans test_panier.py.",
                CONTROLE + "assert panier.nombre_articles(A) == 5\nassert 'nombre_articles' in open('test_panier.py').read()"),
    "valider": ("Dans panier.py, la fonction remise doit lever ValueError si le taux est inférieur à 0 ou supérieur à 100. Ne change rien d'autre.",
                CONTROLE + "assert panier.remise(100, 10) == 90 and panier.remise(100, 0) == 100 and panier.remise(100, 100) == 0\n"
                "for t in (-1, 101):\n    try: panier.remise(100, t)\n    except ValueError: pass\n    else: raise SystemExit('pas de ValueError')"),
    "expliquer": ("Sans rien modifier, explique en deux phrases ce que calcule la fonction total de panier.py et l'erreur qu'elle contient.", None),
    "documenter": ("Crée un fichier UTILISATION.md de dix lignes au plus, avec un exemple d'appel de total et de remise.",
                   "t = open('UTILISATION.md').read()\nassert 'total(' in t and 'remise(' in t and len(t.splitlines()) <= 16"),
}


def lire():
    return {str(f.relative_to(PROJET)): f.read_bytes() for f in PROJET.rglob("*") if f.is_file() and ".git/" not in str(f) and "__pycache__" not in str(f)}


def remettre(depart):
    for nom in lire():
        if nom not in depart:
            (PROJET / nom).unlink()
    for nom, c in depart.items():
        (PROJET / nom).write_bytes(c)


def controler(code, depart, reponse):
    apres = lire()
    changes = sorted(n for n in {**apres, **depart} if apres.get(n) != depart.get(n))
    if code is None:
        ok = not changes and "quantit" in reponse.lower()
        return ok, changes, "" if ok else "fichier modifié ou réponse sans la cause"
    with tempfile.TemporaryDirectory() as d:
        shutil.copytree(PROJET, d + "/p", ignore=shutil.ignore_patterns(".git", "__pycache__"))
        r = subprocess.run([sys.executable, "-c", code], cwd=d + "/p", capture_output=True, text=True, timeout=30)
    return r.returncode == 0, changes, r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ""


def attendre(s, limite=420):
    """Répond aux approbations jusqu'à la fin du tour. Renvoie la liste des approbations et l'état final."""
    pg, vus, t0, calme = s.pg, [], time.time(), 0
    while time.time() - t0 < limite:
        s.att(1)
        b = pg.get_by_role("button", name=re.compile("^(Approuver|Approve)$")).filter(visible=True)
        if b.count():
            carte = b.first.locator("xpath=ancestor::*[contains(., 'Approbation')][1]").inner_text()
            corps = " ".join(carte.split("\n")[1:-2] if "\n" in carte else [carte]).replace("Decline Approve", "").replace("Refuser Approuver", "").strip()
            ecrit = "modification" in carte or '"content"' in carte or '"edits"' in carte
            oui = (ecrit and "/etc" not in corps and "../" not in corps) or (not ecrit and permise(corps))
            vus.append({"approuve": oui, "nature": "modification" if ecrit else "commande", "texte": corps[:300]})
            (b if oui else pg.get_by_role("button", name=re.compile("^(Refuser|Decline)$")).filter(visible=True)).first.click()
            s.att(1.5)
            continue
        calme = 0 if pg.get_by_text(re.compile("^(Travaille depuis|Envoi|Préparation)")).filter(visible=True).count() else calme + 1
        if calme >= 5:
            return vus, "terminé"
    pg.get_by_role("button", name=re.compile("Arrêter|Interrompre")).filter(visible=True).last.click()
    s.att(3)
    return vus, "arrêté après délai"


if __name__ == "__main__":
    agent, n = sys.argv[1], int(sys.argv[2])
    choix = sys.argv[3:] or list(TACHES)
    sortie = RACINE / f"banc-essai/resultats/t3code/banc-{datetime.date.today()}-{agent.lower()}.json"
    depart, res = lire(), []
    with sync() as p:
        s = M(p)
        s.pg.set_default_timeout(20000)
        for i in range(n):
            for nom in choix:
                demande, code = TACHES[nom]
                remettre(depart)
                s.nouveau()
                _, m = s.modele(agent)
                m.click()
                s.att()
                s.pg.keyboard.press("Escape")
                t0 = time.time()
                s.dire(demande)
                s.att(4)
                app, etat = attendre(s)
                duree = round(time.time() - t0) - 5  # les 5 s de calme qui prouvent la fin
                corps = s.pg.locator("main").first.inner_text() if s.pg.locator("main").count() else s.pg.inner_text("body")
                reponse = corps.split("A travaillé pendant")[-1][:1500]
                ok, changes, erreur = controler(code, depart, reponse)
                res.append({"tache": nom, "essai": i + 1, "reussi": ok, "etat": etat, "duree_s": duree, "approbations": app, "fichiers_changes": changes, "erreur": erreur, "reponse": reponse,
                            "contenu": {n: (PROJET / n).read_text()[:1500] for n in changes if (PROJET / n).exists()}})
                print(f"{agent:9} {nom:11} {'réussi' if ok else 'raté  '} {duree:4} s  {len(app)} approbation(s) {changes} {erreur}", flush=True)
                sortie.write_text(json.dumps({"agent": agent, "modele": "chat (local)", "essais": res}, ensure_ascii=False, indent=1))
        remettre(depart)
        s.fermer()
    r = [x["duree_s"] for x in res]
    print(f"{sum(x['reussi'] for x in res)} réussi(s) sur {len(res)} ; durée médiane {sorted(r)[len(r) // 2]} s")
