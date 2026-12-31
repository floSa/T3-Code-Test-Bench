# T3 Code : manuel utilisateur

Ce manuel apprend à installer T3 Code 0.1.18, à lui confier un travail et à savoir ce que les agents peuvent faire sans demander. Il s'adresse à une personne qui connaît l'application Claude et découvre T3 Code. La partie 1 se lit dans l'ordre et suffit pour s'en servir ; la partie 2 donne les mesures et les preuves.

La réponse courte à « faut-il l'utiliser ? » est en tête du [README du dépôt](../README.md#faut-il-lutiliser-).

| Version décrite | Date des essais | Machine d'essai | Langue de l'interface |
|---|---|---|---|
| T3 Code 0.1.18, OpenCode 2.6.7, Pi 1.12.0, Claude Code 2.1.352 | 26 décembre 2026 | AMD Ryzen 5 9600X, 32 Go, carte graphique 16 Go, WSL2 | français |

## Partie 1. Manuel utilisateur

| N° | Chapitre | Ce qu'on saura faire |
|---|---|---|
| 01 | [Découvrir T3 Code](manuel/01-decouvrir-t3-code.md) | dire si l'outil convient |
| 02 | [Installer T3 Code](manuel/02-installer-t3-code.md) | installer, régler avant le premier fil, arrêter |
| 03 | [Premier fil](manuel/03-premier-fil.md) | demander, approuver, relire, commenter |
| 04 | [Permissions](manuel/04-permissions.md) | savoir ce qui passe sans question |
| 05 | [Plusieurs fils](manuel/05-plusieurs-fils.md) | séparer deux travaux et les réunir |
| 06 | [Changer d'agent](manuel/06-changer-d-agent.md) | passer la main, déléguer, reprendre |
| 07 | [Modèle local et Claude Code](manuel/07-modele-local-et-claude-code.md) | choisir l'agent selon le modèle |
| 08 | [Accès et téléphone](manuel/08-acces-et-telephone.md) | donner et retirer un accès |
| 09 | [En cas de problème](manuel/09-en-cas-de-probleme.md) | réparer à partir d'un message |
| 10 | [Glossaire](manuel/10-glossaire.md) | retrouver le sens d'un mot |

## Partie 2. Évaluation et compléments

| N° | Annexe | Contenu |
|---|---|---|
| A1 | [Évaluation](annexes/A1-evaluation.md) | modèle local, durées, verdict argumenté |
| A2 | [Choisir son matériel](annexes/A2-choisir-son-materiel.md) | trois situations |
| A3 | [Automatiser](annexes/A3-automatiser.md) | ligne de commande, jetons limités, MCP |
| A4 | [Exploitation et sécurité](annexes/A4-exploitation.md) | sauvegarder, mettre à jour, protéger, retirer |
| A5 | [Fonctionnement interne](annexes/A5-fonctionnement-interne.md) | réseau, taille des demandes |
| A6 | [Rapport d'essais](annexes/A6-rapport-d-essais.md) | méthode, constats, non testé |
| | [Carte de l'interface](annexes/carte-interface.md) | chaque écran et le chapitre qui le couvre |

## Parcours conseillés

| Objectif | Lire |
|---|---|
| Savoir si l'outil convient | [tableau du README](../README.md), puis 01 |
| Essayer sans risque | 02, 03, 04 |
| Réunir plusieurs agents | 02 à 07 |
| Vérifier la sécurité | 04, 08, A4, A5 |

## Ce qui reste ouvert

| Point | Raison | Où c'est suivi |
|---|---|---|
| Vrais échanges avec Claude dans T3 Code | Claude Code n'était plus connecté sur la machine | [A6](annexes/A6-rapport-d-essais.md#non-testé) |
| Téléphone, T3 Connect | compte et appareil nécessaires | [08](manuel/08-acces-et-telephone.md) |
| Mode « Accès complet » | décrit, volontairement pas essayé | [04](manuel/04-permissions.md) |
| Mise à jour vers une version suivante | aucune version plus récente le jour de l'essai | [A4](annexes/A4-exploitation.md) |
