#!/usr/bin/env bash
# Sauvegarde à froid de donnees/<solution> dans donnees/sauvegardes/ : arrête l'application le temps de l'archive,
# puis la redémarre, même si l'archive échoue. Archive faite dans un conteneur jetable, en root (certains fichiers
# appartiennent à root).
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
: "${IMAGE_OUTIL:?IMAGE_OUTIL absente de banc.env}"
mkdir -p donnees/sauvegardes
A="donnees/sauvegardes/${SOLUTION}-$(date +%Y%m%d-%H%M%S).tar.gz"
service/arreter.sh >/dev/null
trap 'service/demarrer.sh >/dev/null' EXIT
docker run --rm --user 0:0 --entrypoint tar -v "$PWD/donnees:/d" "$IMAGE_OUTIL" -czf "/d/${A#donnees/}" -C /d "$SOLUTION"
docker run --rm --user 0:0 --entrypoint chown -v "$PWD/donnees:/d" "$IMAGE_OUTIL" "$(id -u):$(id -g)" "/d/${A#donnees/}"
echo "$A ($(du -h "$A" | cut -f1))"
