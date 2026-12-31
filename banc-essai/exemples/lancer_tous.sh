#!/usr/bin/env bash
# Rejoue les exemples dans l'ordre. Sorties d'origine : sorties_verifiees.txt
cd "$(dirname "$0")"
for f in 0*.sh; do echo "== $f"; "./$f"; done
