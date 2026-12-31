# 01. Découvrir T3 Code

> Ce chapitre apprend ce qu'est T3 Code, à qui il sert et à qui il ne sert pas.
> **Point de départ** : aucun.
> **Durée** : environ 5 minutes. **Avant** : rien.

## Ce que c'est

Un **agent de code** est un programme qui reçoit une demande (« corrige cette erreur »), lit les fichiers, les modifie, lance les tests et recommence jusqu'au résultat. Claude Code, Codex, OpenCode et Pi en sont.

**T3 Code n'est pas un agent.** C'est une fenêtre commune qui pilote ceux qui sont déjà installés sur l'ordinateur. Il affiche leurs conversations, transmet les demandes et pose les questions d'approbation. Le travail est fait par l'agent, avec le compte et le modèle de cet agent.

```mermaid
flowchart LR
    N["Navigateur ou téléphone"] --> T["T3 Code<br/>sur l'ordinateur"]
    T --> C["Claude Code"]
    T --> O["OpenCode"]
    T --> P["Pi, Codex, autres"]
    C --> MC["Modèles Claude"]
    O --> ML["Modèle local ou en ligne"]
    P --> MP["Leurs modèles"]
```

Il est gratuit et son code est ouvert (licence MIT). Aucun compte T3 n'est demandé pour l'usage sur un seul ordinateur.

## Ce qu'il apporte

| Fonction | Apport |
|---|---|
| Plusieurs marques d'agents dans la même liste | seule façon simple de suivre ensemble Claude Code, Codex et un agent sur modèle local |
| Changer d'agent au milieu d'un fil | le nouvel agent reçoit la conversation, raccourcie si elle est longue |
| Faire travailler un agent pour un autre | par exemple, un agent délègue une petite tâche à un modèle local |
| Reprise après une coupure | un fil interrompu repart seul quand T3 Code redémarre |
| Être commandé par un autre agent | un programme extérieur peut lire ou lancer des fils, avec un droit choisi |

## Ce qu'il n'apporte pas à qui utilise déjà l'application Claude

L'application Claude sait déjà lancer plusieurs sessions en parallèle, donner à chacune sa copie du projet, relire et commenter les changements, choisir un mode de permission et suivre une session depuis le téléphone. **Pour Claude seul, avec un abonnement, l'apport se limite à la reprise automatique et au pilotage par un autre agent.** En échange, T3 Code ajoute une couche à installer, à mettre à jour et à protéger.

## Quatre points à connaître avant d'installer

1. **Un nouveau fil démarre en « Accès complet ».** L'agent agit alors sans rien demander. Le chapitre 02 change ce réglage avant le premier fil.
2. **La télémétrie est active au départ.** Le chapitre 02 la coupe.
3. **Une personne connectée à T3 Code commande l'ordinateur**, avec les droits du compte qui l'a lancé. Le lien de connexion se protège comme un mot de passe.
4. **Le logiciel change chaque jour.** Une version de travail sort chaque nuit, parfois plusieurs fois par jour. Ce manuel décrit une seule version, la 0.1.18 ; un bouton peut avoir changé de place depuis.

## Choisir son chapitre

| Besoin | Chapitre |
|---|---|
| Installer sans risque | [02](02-installer-t3-code.md) |
| Demander, approuver, relire | [03](03-premier-fil.md) |
| Savoir ce que chaque mode autorise | [04](04-permissions.md) |
| Travailler sur deux choses à la fois | [05](05-plusieurs-fils.md) |
| Passer d'un agent à un autre | [06](06-changer-d-agent.md) |
| Brancher un modèle local ou Claude Code | [07](07-modele-local-et-claude-code.md) |
| Ouvrir l'accès à un agent, au téléphone | [08](08-acces-et-telephone.md) |

---

*Version décrite : T3 Code 0.1.18, essais du 26 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
