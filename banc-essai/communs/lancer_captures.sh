#!/usr/bin/env bash
# Lance un script de captures Playwright dans le conteneur officiel (rien à installer sur la machine).
# Le conteneur rejoint le réseau Docker du banc : l'application s'ouvre par le nom de son conteneur.
# Le paquet Python playwright (même version que l'image, lue dans son étiquette) est installé une fois dans
# donnees/playwright/site (dossier ignoré par git).
# Usage : banc-essai/communs/lancer_captures.sh <script.py relatif au dépôt> [arguments]
#   ex. banc-essai/communs/lancer_captures.sh banc-essai/<solution>/captures/manuel.py 03-premiers-pas
set -euo pipefail
cd "$(dirname "$0")/../.."
set -a; . banc-essai/communs/banc.env; set +a
: "${IMAGE_PLAYWRIGHT:?IMAGE_PLAYWRIGHT absente de banc.env}"
VERSION_PW="$(sed -E 's/.*:v([0-9]+\.[0-9]+\.[0-9]+).*/\1/' <<<"$IMAGE_PLAYWRIGHT")"
mkdir -p donnees/playwright
if [ ! -d donnees/playwright/site/playwright ]; then
  docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$PWD/donnees/playwright:/pw" "$IMAGE_PLAYWRIGHT" \
    pip install -q --target /pw/site "playwright==$VERSION_PW"
fi
docker run --rm --name "${PREFIXE}-captures" --network "$RESEAU" --user "$(id -u):$(id -g)" -e HOME=/tmp \
  -e PYTHONPATH=/pw/site:/depot/banc-essai/communs -v "$PWD/donnees/playwright:/pw" -v "$PWD:/depot" -w /depot \
  "$IMAGE_PLAYWRIGHT" python "$@"
