# T3 Code : service, banc d'essai et manuel utilisateur

**T3 Code est une fenêtre commune pour plusieurs agents de code (Claude Code, Codex, OpenCode, Pi…).** Ce dépôt l'installe dans une cage, mesure ce qu'il fait vraiment et répond à une question : que gagne une personne qui utilise déjà l'application Claude ?

> T3 Code change chaque jour. Tout ce qui suit vaut pour la **version 0.1.18**, essayée le **26 décembre 2026**.

## Faut-il l'utiliser ?

**Non, pour qui n'utilise que Claude.** L'application Claude fait déjà l'essentiel : sessions en parallèle, copie du projet par session, relecture des changements, modes de permission, suivi au téléphone.

**Oui, dans un cas précis** : employer plusieurs marques d'agents, ou un agent sur modèle local à côté de Claude, et vouloir passer un travail de l'un à l'autre dans une seule liste.

| | Application Claude | T3 Code | Terminal |
|---|---|---|---|
| Agents | Claude seulement | une dizaine de marques, dont Claude Code | tous, un par fenêtre |
| Modèle local | non prévu | oui, à travers OpenCode ; Pi demande plus de 16 384 jetons de contexte | oui, à travers OpenCode ou Pi |
| Plusieurs tâches à la fois | oui | oui | oui, à organiser soi-même |
| Copie du projet par tâche (git worktree) | oui, à activer | oui, à activer | à la main |
| Relire et commenter les changements | oui | oui | avec un autre outil |
| Passer un fil d'un agent à un autre | non | **oui** | non |
| Reprise seule après un redémarrage | à la réouverture de la session | **oui** | à la main |
| Téléphone | oui, avec l'abonnement | oui, avec T3 Connect ou un réseau privé (non essayé) | oui pour Claude Code (Remote Control) |
| Réglage de départ | mode choisi pour chaque session | **accès complet : l'agent agit sans demander** | propre à chaque agent |
| Télémétrie de l'éditeur | selon ses réglages | active au départ, se coupe | celle de l'agent |
| Coût | abonnement Claude | gratuit, plus l'abonnement ou le modèle de chaque agent | idem |
| À entretenir | rien ou presque | une couche de plus, qui change chaque jour | chaque agent |

Colonne « Application Claude » : d'après sa documentation officielle, pas d'après un essai. Colonne « T3 Code » : essais de ce dépôt, sauf mention.

**À savoir avant tout** : Claude Code n'a pas pu être essayé avec un vrai modèle Claude dans T3 Code, car il n'était plus connecté sur la machine d'essai. Sa mécanique (approbations, reprise, modes) a été vérifiée avec un faux modèle.

## Lire

Commencer par le **[manuel](documentations/README.md)**. Chapitre décisif pour la sécurité : [ce que chaque mode de permission laisse faire](documentations/manuel/04-permissions.md).

![Docker](https://img.shields.io/badge/docker-compose-2496ED)
![T3 Code](https://img.shields.io/badge/t3code-0.1.18-informational)
![Licence](https://img.shields.io/badge/licence-MIT-green)

```text
T3-Code-Test-Bench/
├── service/            installer, démarrer, arrêter, sauvegarder, restaurer
├── banc-essai/
│   ├── exemples/       ligne de commande et accès limité, sorties vérifiées
│   ├── t3code/         essais, faux modèle, captures d'écran
│   ├── communs/        outils partagés
│   └── resultats/      résultats bruts
└── documentations/
    ├── manuel/         10 chapitres
    ├── annexes/        mesures, matériel, automatisation, sécurité, réseau, essais
    └── img/            captures annotées
```

## Lancer

Il faut Docker et un modèle local au format OpenAI.

```bash
cp service/.env.example service/.env      # puis remplir l'adresse et la clé du modèle
service/installer.sh
service/lien.sh                           # adresse à ouvrir dans le navigateur, valable une fois
```

L'adresse n'est accessible que depuis la machine. Suite : [chapitre 02](documentations/manuel/02-installer-t3-code.md).

## Résultats

| Question | Réponse mesurée |
|---|---|
| Ce qui sort sur le réseau, réglages d'origine | télémétrie vers `ingest.t3.codes`, et `raw.githubusercontent.com` |
| Après les réglages du manuel, au repos | rien |
| Accès avec et sans droit | 11 vérifications conformes sur 11 : ce qui doit être refusé l'est |
| « Supervisé » protège-t-il les fichiers ? | pas la lecture : Pi lit hors du projet et le fichier `.env` sans demander |
| Coupure en plein travail | les fils des trois agents repartent seuls ; la réponse coupée est perdue, une approbation en attente est annulée |
| Modèle local | par OpenCode : 16 tâches réussies sur 20 avec un modèle de 4 milliards de paramètres ; par Pi : impossible avec 16 384 jetons de contexte |
| Mémoire, disque | 310 à 530 Mo de mémoire au repos ; sur disque, environ 3 Go en cage, 519 Mo en installation directe |

Détail : [annexe A1](documentations/annexes/A1-evaluation.md). Bilan : [rapport](documentations/rapport.md). Versions : [fiche technique](documentations/fiche-technique.md). Rejouer : [banc d'essai](banc-essai/README.md).
