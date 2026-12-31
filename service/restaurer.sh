#!/usr/bin/env bash
# Restaure une sauvegarde faite par sauvegarder.sh. Les données actuelles sont d'abord mises de côté dans
# donnees/<solution>.avant-restauration-<date> (jamais supprimées par ce script).
# L'archive est contrôlée avant de toucher à quoi que ce soit.
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
: "${IMAGE_OUTIL:?IMAGE_OUTIL absente de banc.env}"
A="${1:?usage : restaurer.sh donnees/sauvegardes/<solution>-....tar.gz}"
A="${A#"$PWD/"}"
[[ "$A" == donnees/* && -f "$A" ]] || { echo "archive introuvable dans donnees/ de ce dépôt : $A" >&2; exit 1; }
contenu="$(tar -tzf "$A")" || { echo "archive illisible : $A" >&2; exit 1; }
[[ "$contenu" == "$SOLUTION/"* ]] || { echo "cette archive n'est pas une sauvegarde de $SOLUTION : $A" >&2; exit 1; }
service/arreter.sh >/dev/null
COTE="${SOLUTION}.avant-restauration-$(date +%Y%m%d-%H%M%S)"
docker run --rm --user 0:0 --entrypoint mv -v "$PWD/donnees:/d" "$IMAGE_OUTIL" "/d/$SOLUTION" "/d/$COTE"
docker run --rm --user 0:0 --entrypoint tar -v "$PWD/donnees:/d" "$IMAGE_OUTIL" -xzf "/d/${A#donnees/}" -C /d
service/demarrer.sh >/dev/null
echo "restauré depuis $A ; anciennes données : donnees/$COTE"
