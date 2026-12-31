"""Mesures communes à tous les bancs (bibliothèque standard seulement).

Installé dans banc-essai/communs/banc/. À importer depuis un script d'essai :

    from mesures import Echantillonneur, chrono, pct, vram_nvidia, ecrire_resultat

- chrono() : contexte qui mesure une durée en secondes ;
- Echantillonneur(conteneurs) : thread qui relève la mémoire de conteneurs (docker stats) pendant un essai et garde le pic ;
- pct(valeurs, q) : percentile (p50, p95) ;
- vram_nvidia() : VRAM utilisée, ou « sans objet » sans carte NVIDIA ;
- attendre(url, delai_s) : attend qu'une URL réponde (durée de démarrage mesurée) ;
- ecrire_resultat(solution, etiquette, resultat) : banc-essai/resultats/<solution>/banc-<date>-<etiquette>.json,
  plus un .md lisible. Un résultat contient toujours : date, solution, etiquette, config (réglages en vigueur),
  mesures (valeurs) ; ne jamais y mettre de secret.
"""
import contextlib
import datetime
import json
import re
import subprocess
import threading
import time
import urllib.request
from pathlib import Path

RACINE = Path(__file__).resolve().parents[3]
_UNITES = {"GiB": 1024, "MiB": 1, "KiB": 1 / 1024, "B": 1 / 2**20}


@contextlib.contextmanager
def chrono():
    """with chrono() as t: ... ; t.s donne la durée en secondes (arrondie à 0,01)."""
    class T:
        s = None
    t, debut = T(), time.time()
    try:
        yield t
    finally:
        t.s = round(time.time() - debut, 2)


class Echantillonneur(threading.Thread):
    """Relève la mémoire des conteneurs (docker stats) pendant un essai ; pics[nom] = pic en Mo."""

    def __init__(self, conteneurs, pas=5):
        super().__init__(daemon=True)
        self.conteneurs, self.pas, self.stop, self.pics = list(conteneurs), pas, threading.Event(), {}

    def run(self):
        while not self.stop.is_set():
            out = subprocess.run(["docker", "stats", "--no-stream", "--format", "{{.Name}};{{.MemUsage}}", *self.conteneurs],
                                 capture_output=True, text=True).stdout
            for ligne in out.strip().splitlines():
                nom, mem = ligne.split(";")
                v = mem.split("/")[0].strip()
                if not v[:1].isdigit():      # « -- » : conteneur arrêté pendant l'essai
                    continue
                mo = float(re.sub(r"[A-Za-z]+", "", v)) * _UNITES[re.sub(r"[\d.]+", "", v)]
                self.pics[nom] = max(self.pics.get(nom, 0), round(mo))
            self.stop.wait(self.pas)

    def arreter(self):
        self.stop.set()
        self.join(timeout=30)
        return self.pics


def vram_nvidia():
    """VRAM GPU utilisée (nvidia-smi), à relever en fin d'essai ; « sans objet » sans carte NVIDIA."""
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=memory.used,memory.total", "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=5).stdout.strip().splitlines()[0]
        used, total = (int(x) for x in out.split(","))
        return f"{used} Mo / {total} Mo (nvidia-smi, mesuré en fin d'essai)"
    except Exception:
        return "sans objet (aucun GPU NVIDIA)"


def pct(valeurs, q):
    valeurs = sorted(valeurs)
    return round(valeurs[min(len(valeurs) - 1, int(round(q / 100 * (len(valeurs) - 1))))], 2) if valeurs else None


def attendre(url, delai_s=300, pas=2):
    """Attend qu'une URL réponde (code 2xx ou 3xx) ; renvoie la durée d'attente en secondes, ou None au dépassement."""
    debut = time.time()
    while time.time() - debut < delai_s:
        try:
            with urllib.request.urlopen(url, timeout=5) as r:
                if r.status < 400:
                    return round(time.time() - debut, 1)
        except Exception:
            pass
        time.sleep(pas)
    return None


def ecrire_resultat(solution, etiquette, resultat):
    """Écrit banc-essai/resultats/<solution>/banc-<date>-<etiquette>.json et .md ; renvoie le chemin du .json."""
    resultat = {"date": datetime.datetime.now().isoformat(timespec="seconds"), "solution": solution,
                "etiquette": etiquette, **resultat}
    dossier = RACINE / f"banc-essai/resultats/{solution}"
    dossier.mkdir(parents=True, exist_ok=True)
    base = dossier / f"banc-{resultat['date'][:10]}-{etiquette}"
    base.with_suffix(".json").write_text(json.dumps(resultat, ensure_ascii=False, indent=2))
    md = [f"# Banc {solution} — {etiquette} — {resultat['date']}", "", "| Mesure | Valeur |", "|---|---|"]
    md += [f"| {k} | {json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v} |"
           for k, v in resultat.get("mesures", {}).items()]
    base.with_suffix(".md").write_text("\n".join(md) + "\n")
    print("->", base.with_suffix(".json").relative_to(RACINE))
    return base.with_suffix(".json")
