#!/usr/bin/env bash
# Crée une adresse d'appairage à usage unique pour le navigateur des captures, sans l'afficher.
set -euo pipefail
cd "$(dirname "$0")/../../.."
umask 077
docker exec essai-t3code t3 auth pairing create --ttl 5m --label captures --base-url http://127.0.0.1:3773 --json \
 | python3 -c "import json,sys,re; t=sys.stdin.read(); print(re.search(r'http://[^\"\s]+', t).group(0))" > donnees/t3code/appairage.txt
