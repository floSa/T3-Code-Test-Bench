#!/usr/bin/env bash
# Démarre T3 Code (données conservées) et attend que l'interface réponde.
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
service/compose.sh up -d --quiet-pull 2>&1 | tail -2
for _ in $(seq 90); do curl -sf -m 5 -o /dev/null "$URL_UI/" && break; sleep 1; done
curl -sf -m 5 -o /dev/null "$URL_UI/" || { echo "pas de réponse sur $URL_UI : voir service/compose.sh logs" >&2; exit 1; }
echo "T3 Code répond sur $URL_UI. Pour y entrer : service/lien.sh"
