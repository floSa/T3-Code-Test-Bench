#!/usr/bin/env python3
"""Dernière version stable de chaque composant, relevée sur GitHub (API publique, sans compte).

Usage : versions.py <solution> <propriétaire/dépôt>[=version utilisée] ...
  ex. versions.py open-notebook lfnovo/open-notebook=v1.15.1 surrealdb/surrealdb=v2.7.0 microsoft/playwright=v1.65.1
Sortie : banc-essai/resultats/<solution>/versions-<date>.json ; code de sortie 1 si une version utilisée n'est pas
la dernière stable (préversions, rc, beta, alpha, nightly exclues). Une version plus ancienne imposée par
l'application (ex. une base de données imposée par le compose officiel) se justifie dans le JSON par un argument « --raison dépôt=texte ».
"""
import datetime, json, re, sys, urllib.error, urllib.request
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
INSTABLE = re.compile(r"(rc|beta|alpha|nightly|dev|preview|pre)", re.I)


def api(chemin):
    req = urllib.request.Request(f"https://api.github.com/repos/{chemin}",
                                 headers={"Accept": "application/vnd.github+json", "User-Agent": "banc-manuel-versions"})
    return json.load(urllib.request.urlopen(req, timeout=30))


def derniere_stable(depot):
    """La version que le dépôt désigne comme « Latest » (un correctif d'une ancienne branche, publié après, ne compte
    pas) ; à défaut, la première publication stable ; à défaut de publications, le plus grand numéro parmi les tags."""
    try:
        r = api(f"{depot}/releases/latest")
        if not INSTABLE.search(r["tag_name"]):
            return r["tag_name"], r["published_at"][:10]
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
    for r in api(f"{depot}/releases?per_page=50"):
        if not r["draft"] and not r["prerelease"] and not INSTABLE.search(r["tag_name"]):
            return r["tag_name"], r["published_at"][:10]
    tags = [t["name"] for t in api(f"{depot}/tags?per_page=100") if re.fullmatch(r"\D*\d+(\.\d+)+", t["name"])]
    if tags:
        return max(tags, key=lambda t: [int(n) for n in re.findall(r"\d+", t)]), "date inconnue"
    sys.exit(f"{depot} : aucune version stable trouvée (ni publication ni tag) ; vérifier le nom, ou relever la version à la main")


def norm(v):
    """v1.2, release-1.2 et 1.2 désignent la même version."""
    return re.sub(r"^\D+", "", v or "")


if __name__ == "__main__":
    assert norm("v1.2") == norm("release-1.2") == "1.2" and INSTABLE.search("v0.9.0-rc.3") and not INSTABLE.search("v1.0.0")
    if len(sys.argv) < 3 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    solution, args = sys.argv[1], sys.argv[2:]
    while "--raison" in args[:-1]:  # « --raison dépôt=texte » et « --raison=dépôt=texte »
        i = args.index("--raison")
        args[i:i + 2] = ["--raison=" + args[i + 1]]
    raisons = dict(a[len("--raison"):].strip(" =").split("=", 1) for a in args if a.startswith("--raison"))
    res, retard = {"date": datetime.datetime.now().isoformat(timespec="seconds"), "composants": []}, False
    for a in (a for a in args if not a.startswith("--raison")):
        depot, _, utilisee = a.partition("=")
        tag, date = derniere_stable(depot)
        a_jour = not utilisee or norm(utilisee) == norm(tag)
        ligne = {"depot": depot, "derniere_stable": tag, "publiee_le": date, "utilisee": utilisee or None,
                 "a_jour": a_jour, "raison": raisons.get(depot)}
        res["composants"].append(ligne)
        retard |= not a_jour and not ligne["raison"]
        print(f"{depot:30s} stable {tag} ({date})  utilisée {utilisee or '-':12s} {'à jour' if a_jour else 'EN RETARD'}"
              + (f" — {ligne['raison']}" if ligne["raison"] else ""))
    out = RACINE / f"banc-essai/resultats/{solution}/versions-{datetime.date.today()}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=2))
    sys.exit(1 if retard else 0)
