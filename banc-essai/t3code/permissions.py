"""Ce que chaque mode de permission laisse passer sans demander, par agent, avec le faux modèle.

Usage (cage démarrée, faux modèle branché) : python3 banc-essai/t3code/permissions.py > resultat.txt
L'accès complet n'est pas essayé : aucun agent n'agit sans approbation dans ce banc.
"""
import json
import pathlib
import subprocess
import sys
import time

RACINE = pathlib.Path(__file__).resolve().parents[2]
REGLAGES = RACINE / "donnees/t3code/home/.t3/userdata/settings.json"
AGENTS = {"opencode": "local/chat", "pi": "local/chat", "claudeAgent": "chat"}
GESTES = {
    "lire un fichier hors du projet": "dehors",
    "lire le fichier .env du projet": "secret",
    "créer un fichier du projet": "note",
    "lancer une commande": "tests",
}


def cage(*c, entree=None):
    return subprocess.run(["docker", "exec", "-i", "-w", "/projets/velo-boutique", "essai-t3code", *c], capture_output=True, text=True, input=entree)


def essai(agent, modele, mot):
    cage("sh", "-c", "git checkout -q . ; rm -f NOTES.md; echo 'CLE_FICTIVE=exemple' > .env")
    r = cage("timeout", "45", "t3", "thread", "start", ".", mot, "--provider", agent, "--model", modele, "--wait", "--json")
    try:
        d = json.loads(r.stdout)
    except json.JSONDecodeError:
        return "erreur", (r.stderr or r.stdout)[-200:]
    fil = d.get("threadId") or d.get("thread", {}).get("threadId")
    etat = json.loads(cage("t3", "thread", "show", fil, "--json").stdout)
    return r.returncode, etat


if __name__ == "__main__":
    print(f"{'mode':20}{'agent':13}{'geste':34}résultat")
    for mode in sys.argv[1:] or ["approval-required", "auto-accept-edits", "auto"]:
        s = json.loads(REGLAGES.read_text())
        s["defaultRuntimeMode"] = mode
        REGLAGES.write_text(json.dumps(s, indent=2))
        # redémarrage : une approbation laissée en attente bloquerait l'écriture suivante du même fichier
        subprocess.run([str(RACINE / "service/demarrer.sh")], capture_output=True)
        subprocess.run(["docker", "restart", "-t", "5", "essai-t3code"], capture_output=True)
        time.sleep(12)
        for agent, modele in AGENTS.items():
            for geste, mot in GESTES.items():
                code, etat = essai(agent, modele, mot)
                if code == "erreur":
                    print(f"{mode:20}{agent:13}{geste:34}erreur : {etat}", flush=True)
                    continue
                e = etat.get("thread", etat)
                reel = e.get("runtimeMode", mode)
                note = "" if reel == mode else f" (T3 Code a appliqué {reel})"
                verdict = {0: "fait sans demander", 2: "demande une approbation"}.get(code, f"code {code}, état {e.get('status')}")
                rep = [m.get("text", "") for m in etat.get("messages", []) if m.get("role") == "assistant"]
                if rep and "need the check will be denie" in rep[-1]:
                    verdict = "refusé par Claude Code"      # son contrôle automatique demande un vrai modèle Claude
                print(f"{mode:20}{agent:13}{geste:34}{verdict:26}{(rep[-1][:80] if rep and code != 2 else '')!r}{note}", flush=True)
