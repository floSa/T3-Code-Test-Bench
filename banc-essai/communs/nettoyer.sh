#!/usr/bin/env bash
# Supprime la solution installée par ce dépôt : conteneurs, volumes et réseau du projet compose
# <PREFIXE>-<SOLUTION>, puis le dossier donnees/<SOLUTION>/ (et donnees/playwright avec --tout).
# Ne vise que des noms explicites issus de banc.env : les conteneurs d'autres projets, et tout service partagé géré
# ailleurs (par exemple le service de modèles), ne sont jamais touchés. Jamais lancé automatiquement en fin de mission.
# Usage : banc-essai/communs/nettoyer.sh [--tout] [--oui]
set -euo pipefail
cd "$(dirname "$0")/../.."
set -a; . banc-essai/communs/banc.env; set +a
projet="${PREFIXE}-${SOLUTION}"
[[ "$projet" =~ ^[a-z0-9-]+$ ]] || { echo "nom de projet invalide : $projet"; exit 1; }
tout=0; oui=0
for a in "$@"; do case "$a" in --tout) tout=1;; --oui) oui=1;; esac; done

echo "À supprimer : projet compose $projet (conteneurs, volumes, réseaux créés par lui), dossier donnees/$SOLUTION/"
[ $tout = 1 ] && echo "              et donnees/playwright/ et le réseau $RESEAU s'il n'est plus utilisé"
if [ $oui = 0 ]; then read -r -p "Confirmer (oui/non) ? " r; [ "$r" = oui ] || exit 1; fi

[ -x service/compose.sh ] && service/compose.sh down -v --remove-orphans || true
# Les fichiers créés par les conteneurs appartiennent parfois à root : suppression par un conteneur jetable,
# fait de l'image de l'application (déjà présente, donc sans téléchargement).
if [ -d "donnees/$SOLUTION" ]; then
  : "${IMAGE_OUTIL:?IMAGE_OUTIL absente de banc.env}"
  docker run --rm --user 0:0 --entrypoint rm -v "$PWD/donnees:/d" "$IMAGE_OUTIL" -rf "/d/$SOLUTION"
fi
if [ $tout = 1 ]; then
  rm -rf donnees/playwright
  if docker network inspect "$RESEAU" >/dev/null 2>&1; then
    docker network rm "$RESEAU" >/dev/null 2>&1 || echo "réseau $RESEAU encore utilisé : conservé"
  fi
fi
echo "Terminé."
