# 08. Accès, autres agents et téléphone

> Ce chapitre apprend qui peut commander T3 Code, comment ouvrir un accès limité à un autre agent et ce que demande l'usage au téléphone.
> **Point de départ** : T3 Code ouvert.
> **Durée** : environ 10 minutes. **Avant** : chapitre 04.

## Qui peut commander

| Qui | Peut faire |
|---|---|
| Quelqu'un qui atteint l'adresse sans code | voir une page vide qui demande un code ; ni projet, ni fil |
| Un navigateur appairé | **tout**, y compris ouvrir un terminal sur l'ordinateur |
| Un autre agent autorisé | lire, ou lancer des fils, dans la limite choisie |

Une adresse d'appairage vaut donc un accès complet à l'ordinateur. Elle ne se met ni dans un message, ni dans une capture d'écran.

## Autoriser un autre agent (MCP)

T3 Code peut être utilisé par un agent lancé ailleurs, par exemple Claude Code dans un terminal. L'adresse à lui donner est `http://127.0.0.1:3773/mcp`. Pour Claude Code, la documentation officielle donne deux commandes, non essayées ici car elles écrivent dans ses réglages : `claude mcp add --transport http t3 http://127.0.0.1:3773/mcp`, puis `claude mcp login t3`. La seconde ouvre la page de l'étape 1. L'essai de ce manuel emploie un petit programme du dépôt à la place de Claude Code (`banc-essai/t3code/essai_mcp.py`).

**Étape 1. Choisir ce que l'agent pourra faire**
*Où* : page ouverte par l'agent dans le navigateur.
Coller un code (la partie qui suit `token=` dans l'adresse donnée par `service/lien.sh`), **choisir « Lecture seule »**, puis approuver.

![autorisation d'un autre agent](../img/08-acces/01-autoriser-un-agent.png)
*Écran : demande d'accès d'un agent extérieur, code masqué.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Code de connexion » | prouve que la demande vient de la bonne personne |
| 2 | « Lecture seule » | lit les projets et les fils, ne lance rien |
| 3 | « Approuver Lecture seule » | le bouton répète le choix : le relire avant de cliquer |

*Résultat* : l'agent est connecté.

> **Attention.** Dès que le code est collé, le choix passe tout seul de « Lecture seule » à « Auto ». Le remettre avant d'approuver.

Deux refus ont été vérifiés : un agent en lecture seule ne peut pas lancer de fil ; un agent « Supervisé » ne peut pas en lancer un en « Accès complet ». D'après l'éditeur, un agent extérieur ne peut pas non plus approuver une action à la place d'une personne.

**Étape 2. Voir et retirer les accès**
*Où* : paramètres, page « Partage et accès ».

![liste des accès](../img/08-acces/02-qui-peut-se-connecter.png)
*Écran : appareils et agents qui peuvent se connecter.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Utiliser dans une autre app (MCP) » | guide pour connecter un agent |
| 2 | « Déconnecter les autres clients » | retire tous les accès, sauf ce navigateur |
| 3 | « Créer un lien » | nouvelle adresse d'appairage |
| 4 | « Agent en lecture seule » | un accès donné |
| 5 | « Accès réseau » | actif ici, car la cage l'exige ; Docker n'ouvre le port que sur cet ordinateur. Dans une installation directe, le laisser coupé |

*Résultat* : après « Déconnecter les autres clients », l'agent est refusé aussitôt.

## Au téléphone (non essayé)

Cette partie vient de la documentation officielle. Elle demande un téléphone, et le plus souvent un compte.

| Chemin | Compte | Ce qui s'ouvre |
|---|---|---|
| **T3 Connect** | compte T3, gratuit jusqu'à 3 ordinateurs | un passage par internet, à travers le service de l'éditeur, sauf si l'appareil joint l'ordinateur directement |
| **Même réseau Wi-Fi** | aucun | le port de T3 Code devient visible de tout le réseau local |
| **Tailscale** | compte Tailscale | un réseau privé entre ses appareils |

- L'application existe pour iPhone et Android. C'est une télécommande : l'ordinateur doit rester allumé.
- Les notifications demandent T3 Connect.
- Avec T3 Connect, tout appareil connecté au même compte peut commander l'ordinateur. Un réglage exige une approbation pour chaque nouvel appareil (« Require approval for new devices » dans la documentation) ; il n'est pas actif au départ. L'activer d'abord.

Pour suivre **Claude Code seul** depuis le téléphone, la fonction « Remote Control » de l'application Claude fait déjà ce travail, sans rien installer.

---

*Version décrite : T3 Code 0.1.18, essais du 26 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
