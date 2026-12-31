"""Coupure de T3 Code pendant qu'un agent travaille, puis redémarrage : que devient le fil ? (faux modèle, réponse lente de 60 s)

Usage : python3 banc-essai/t3code/reprise.py
"""
import json
import subprocess
import time


AGENTS = (("opencode", "local/chat"), ("pi", "local/chat"), ("claudeAgent", "chat"))


def t3(*c):
    r = subprocess.run(["docker", "exec", "-w", "/projets/velo-boutique", "essai-t3code", "t3", "thread", *c, "--json"], capture_output=True, text=True)
    return json.loads(r.stdout) if r.stdout.strip() else {"erreur": r.stderr[-300:]}


def etat(fil):
    d = t3("show", fil)
    m = [x for x in d["messages"] if x["role"] == "assistant"]
    return d["thread"]["status"], (m[-1]["text"][-40:] if m else ""), sum(len(x["text"]) for x in m)


for agent, modele in AGENTS:
    fil = t3("start", ".", "Réponse très lent", "--provider", agent, "--model", modele, "--title", f"Coupure {agent}")["threadId"]
    time.sleep(20)
    print(f"{agent:12} avant la coupure : {etat(fil)}")
    subprocess.run(["docker", "kill", "essai-t3code"], capture_output=True)      # coupure brutale, sans arrêt propre
    subprocess.run(["docker", "start", "essai-t3code"], capture_output=True)
    time.sleep(20)
    print(f"{agent:12} 20 s après le redémarrage : {etat(fil)}")
    d = t3("send", fil, "Quelle mémoire reste-t-il de ce fil ?", "--wait")
    print(f"{agent:12} message suivant : {etat(fil)}", flush=True)
