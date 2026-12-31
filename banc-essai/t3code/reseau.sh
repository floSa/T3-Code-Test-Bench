#!/usr/bin/env bash
# Mesure ce que T3 Code envoie sur le réseau, installation neuve, sans agent ni page ouverte.
# Un conteneur « sonde » écoute AVANT le démarrage de T3 Code et partage son réseau.
# HOME_COPIE=<dossier> : dossier personnel à employer (agents déjà activés), au lieu d'une installation neuve.
# Usage : banc-essai/t3code/reseau.sh <étiquette> <secondes> [VAR=valeur ...]
set -euo pipefail
cd "$(dirname "$0")/../.."
set -a; . banc-essai/communs/banc.env; set +a
E="$1"; S="$2"; shift 2
D="$PWD/donnees/reseau/$E"; R="banc-essai/resultats/t3code/reseau-$(date +%F)-$E.txt"
mkdir -p "$D"; rm -f "$D"/*.pcap
fin() { docker rm -f essai-t3code-mesure essai-t3code-sonde >/dev/null 2>&1 || true; }
trap fin EXIT; fin
docker run -d --name essai-t3code-sonde --network "$RESEAU" --user 0 --cap-drop ALL --cap-add NET_RAW --cap-add NET_ADMIN \
  "essai-t3code:$VERSION" sh -c 'tcpdump -Z root -i any -U -s 0 -w - > /tmp/c.pcap' >/dev/null
sleep 2
OPT=(); for v in "$@"; do OPT+=(-e "$v"); done
[ -n "${HOME_COPIE:-}" ] && OPT+=(-v "$(realpath "$HOME_COPIE"):/home/essai" -v "$(readlink -f "$HOME/.local/bin/claude"):/opt/claude/claude:ro")
docker run -d --init --name essai-t3code-mesure --network container:essai-t3code-sonde "${OPT[@]}" "essai-t3code:$VERSION" \
  t3 serve --host 127.0.0.1 --port 3799 >/dev/null
sleep "$S"
docker stop -t 20 essai-t3code-mesure >/dev/null; sleep 2
docker cp -q essai-t3code-sonde:/tmp/c.pcap "$D/c.pcap"
{ echo "T3 Code $VERSION, ${HOME_COPIE:+agents OpenCode, Pi et Claude Code activés}$([ -n "${HOME_COPIE:-}" ] || echo "installation neuve"), $S s, réglage : ${*:-par défaut} ($(date +%F))"
  python3 -I banc-essai/t3code/lire_pcap.py "$D/c.pcap"; } | tee "$R"
