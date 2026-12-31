#!/usr/bin/env bash
# Crée le projet d'essai : une petite boutique de vélos fictive en Python, avec une erreur volontaire (test rouge).
# Usage : service/projet-jouet.sh <dossier>   (ne fait rien si le dossier existe)
set -euo pipefail
D="${1:?dossier manquant}"
[ -e "$D/.git" ] && exit 0
mkdir -p "$D"; cd "$D"
cat > panier.py <<'P'
"""Panier d'une boutique de vélos."""


def total(articles):
    """Somme des prix multipliés par les quantités."""
    return sum(a["prix"] for a in articles)


def remise(montant, taux):
    """Montant après une remise en pourcentage."""
    return montant - montant * taux / 100
P
cat > test_panier.py <<'P'
import unittest

from panier import remise, total


class TestPanier(unittest.TestCase):
    def test_total(self):
        articles = [{"prix": 20, "quantite": 2}, {"prix": 5, "quantite": 3}]
        self.assertEqual(total(articles), 55)

    def test_remise(self):
        self.assertEqual(remise(200, 10), 180)


if __name__ == "__main__":
    unittest.main()
P
printf '# Boutique de vélos\n\nTests : `python3 -m unittest`\n' > README.md
printf '__pycache__/\n' > .gitignore
git init -q -b main
git config user.name "Camille Essai"; git config user.email "camille@example.test"
git add -A; git -c core.hooksPath=/dev/null commit -q -m "Boutique : premier état"
echo "projet d'essai créé"
