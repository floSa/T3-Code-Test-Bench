#!/usr/bin/env bash
# Télécharge l'archive officielle de T3 Code (GitHub) et vérifie son empreinte, écrite ici.
set -euo pipefail
cd "$(dirname "$0")/.."
set -a; . banc-essai/communs/banc.env; set +a
A="t3-$VERSION-linux-x64.tar.gz"
mkdir -p donnees/telechargements; cd donnees/telechargements
[ -f "$A" ] || curl -fL --retry 3 -sS -o "$A" "https://github.com/pingdotgg/t3code/releases/download/v$VERSION/$A"
echo "f0e117ca1fd9319a6161db432f99db7f51ef26d59e1efdb5dd3001eab97f75b2  $A" | sha256sum -c -
