#!/usr/bin/env bash
# État : conteneurs, ports, réponse de l'interface, mémoire de l'application.
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
docker ps -a --filter "label=com.docker.compose.project=${PREFIXE}-${SOLUTION}" --format 'table {{.Names}}\t{{.Status}}\t{{.Ports}}'
echo "Interface : HTTP $(curl -s -m 5 -o /dev/null -w '%{http_code}' "$URL_UI/")"
# shellcheck disable=SC2086
docker stats --no-stream --format 'table {{.Name}}\t{{.MemUsage}}\t{{.CPUPerc}}' $CONTENEURS 2>/dev/null
