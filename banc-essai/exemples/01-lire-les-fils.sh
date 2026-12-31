#!/usr/bin/env bash
# Projets et fils connus de T3 Code, sans ouvrir la page. Lecture seule.
docker exec -w /projets/velo-boutique essai-t3code t3 --version
docker exec -w /projets/velo-boutique essai-t3code t3 thread list --json | python3 -c "
import json, sys
for f in json.load(sys.stdin):
    print(f.get('status'), '|', f.get('title'))"
