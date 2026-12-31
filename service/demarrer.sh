#!/usr/bin/env bash
# Démarre T3 Code (données conservées) et attend que l'interface réponde.
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
docker network inspect "$RESEAU" >/dev/null 2>&1 || docker network create "$RESEAU" >/dev/null
service/compose.sh up -d
pret=0
for _ in $(seq 90); do curl -s -m 5 -o /dev/null -w '%{http_code}' "$URL_UI/" | grep -qE '^(200|30[0-9])$' && { pret=1; break; }; sleep 2; done
[ $pret = 1 ] || { echo "pas de réponse sur $URL_UI après 3 minutes : voir service/compose.sh logs --tail 50" >&2; exit 1; }
echo "Interface : $URL_UI  (identifiants : donnees/IDENTIFIANTS-LOCAUX.txt)"
