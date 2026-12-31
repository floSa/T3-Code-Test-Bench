#!/usr/bin/env bash
# Installe T3 Code dans un conteneur, avec OpenCode et Pi. Peut être relancé sans risque.
# Journal : banc-essai/resultats/t3code/installation-<date>.log
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
LOG="banc-essai/resultats/$SOLUTION/installation-$(date +%F).log"
mkdir -p donnees/telechargements "donnees/$SOLUTION/home" "donnees/$SOLUTION/projets" "$(dirname "$LOG")"
exec > >(sed -u "s#$PWD#.#g" | tee -a "$LOG") 2>&1
echo "=== installation $(date -Iseconds)"; t0=$(date +%s)
service/telecharger.sh
docker network inspect "$RESEAU" >/dev/null 2>&1 || docker network create "$RESEAU" >/dev/null
docker network inspect llm-net >/dev/null 2>&1 || docker network create llm-net >/dev/null
service/compose.sh build --quiet
service/projet-jouet.sh "donnees/$SOLUTION/projets/velo-boutique"
service/configurer.sh
service/demarrer.sh
docker exec essai-t3code sh -c 'echo "T3 Code : $(t3 --version)"; echo "OpenCode : $(opencode --version)"; echo "Pi : $(pi --version 2>&1)"'
docker images essai-t3code --format 'image : {{.Repository}}:{{.Tag}} {{.Size}}'
docker ps --filter name=essai-t3code --format '{{.Names}} {{.Ports}}'
echo "durée : $(( $(date +%s) - t0 )) s"
