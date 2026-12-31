#!/usr/bin/env bash
# Affiche une adresse d'appairage à usage unique, à ouvrir dans le navigateur de cette machine. À traiter comme un mot de passe.
docker exec essai-t3code t3 auth pairing create --ttl 5m --base-url http://127.0.0.1:3773
