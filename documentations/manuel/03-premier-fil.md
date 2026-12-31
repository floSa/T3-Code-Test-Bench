# 03. Premier fil : demander, approuver, relire

> Ce chapitre apprend à confier une correction à un agent, à approuver ses actions et à relire son travail.
> **Point de départ** : T3 Code ouvert, projet `velo-boutique` ajouté, mode « Supervisé ».
> **Durée** : environ 10 minutes. **Avant** : chapitre 02.

## Ce qu'il faut savoir

Un **fil** est une conversation avec un agent, attachée à un projet. Le projet d'essai contient une erreur volontaire : le total du panier oublie la quantité, et ses tests échouent.

Les captures de ce chapitre ont été faites avec un **faux modèle**, un petit programme qui répond toujours la même chose. L'écran est le même avec un vrai modèle ; la phrase finale change. Le chapitre 07 montre le résultat d'un vrai modèle local.

## Demander

**Étape 1. Écrire la demande**
*Où* : page « Nouveau fil ». Elle s'ouvre à la fin du chapitre 02 ; ensuite, elle s'ouvre avec l'icône au crayon, en haut de la liste de gauche.
Écrire `Corrige l'erreur de panier.py, puis lance les tests.` Vérifier que « Supervisé » est affiché, puis envoyer.

![nouveau fil](../img/03-premier-fil/01-nouveau-fil.png)
*Écran : demande prête à partir.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | zone de saisie | la demande |
| 2 | « chat local » | agent et modèle qui répondront |
| 3 | « Checkout actuel » | l'agent travaille directement dans le dossier du projet (« Checkout local » une fois le fil lancé) |
| 4 | « Supervisé » | mode de permission de ce fil |
| 5 | flèche | envoie la demande |

*Résultat* : le fil apparaît à gauche et l'agent commence.

## Approuver

**Étape 2. Autoriser la modification**
*Où* : milieu du fil.
Lire la carte, puis cliquer sur « Approve ».

![approbation d'une modification](../img/03-premier-fil/02-approbation-1.png)
*Écran : l'agent demande à modifier un fichier.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Approbation de modification de fichier » | nature de l'action |
| 2 | « Decline » | refuse |
| 3 | « Approve » | autorise cette fois (« Approuver » avec d'autres agents) |
| 4 | trois points | autres choix, dont l'autorisation pour toute la session |
| 5 | « Approbation » | ce fil attend une réponse, visible même depuis un autre fil |

*Résultat* : le fichier est modifié.

> **Attention.** Avec OpenCode, la carte donne le nom du fichier, **pas le changement**. L'approbation se fait donc à l'aveugle ; la relecture de l'étape 5 est indispensable. Avec Pi, la carte montre le contenu.

**Étape 3. Autoriser la commande**
*Où* : milieu du fil.
Lire la commande en entier, puis cliquer sur « Approve ».

![approbation d'une commande](../img/03-premier-fil/03-approbation-2.png)
*Écran : l'agent demande à lancer les tests.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Approbation de commande » | la commande exacte est écrite dessous |
| 2 | « Decline » | refuse |
| 3 | « Approve » | autorise cette fois |
| 4 | trois points | autres choix |
| 5 | « Approbation » | ce fil attend une réponse |

*Résultat* : les tests tournent.

Pour refuser en expliquant pourquoi, écrire un message dans la zone de saisie. L'envoi de ce message refuse l'action et donne la nouvelle consigne à l'agent.

## Relire

**Étape 4. Ouvrir les changements**
*Où* : panneau de droite, ligne « Modifications ».
Cliquer sur la ligne.

![fil terminé](../img/03-premier-fil/04-resultat.png)
*Écran : l'agent a terminé.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « A travaillé pendant » | déplie la liste de tout ce que l'agent a fait |
| 2 | « Modifications » | nombre de lignes ajoutées et retirées |

*Résultat* : le panneau « Diff » s'ouvre à droite.

**Étape 5. Lire les lignes changées**
*Où* : panneau « Diff ».
Cliquer sur la flèche devant `panier.py`. Passer la souris sur une ligne pour faire apparaître le bouton bleu.

![lignes changées](../img/03-premier-fil/05-relire.png)
*Écran : changement ligne par ligne.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « Modifications » | choisit ce qui est comparé : tout, le dernier tour, un commit |
| 2 | ligne rouge | texte retiré |
| 3 | ligne verte | texte ajouté |
| 4 | bouton bleu | commente cette ligne |

*Résultat* : le changement est lisible avant d'être gardé.

**Étape 6. Commenter une ligne**
*Où* : bouton bleu de la ligne verte.
Écrire la remarque, puis cliquer sur « Commenter ».

![commentaire sur une ligne](../img/03-premier-fil/06-commenter.png)
*Écran : remarque attachée à une ligne.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | zone de texte | la remarque |
| 2 | « Commenter » | l'ajoute au prochain message |

*Résultat* : la remarque est rangée dans la zone de saisie. Rien n'est encore envoyé.

**Étape 7. Envoyer les remarques**
*Où* : zone de saisie.
Ajouter d'autres remarques au besoin, puis envoyer.

![envoi des remarques](../img/03-premier-fil/07-envoyer-le-commentaire.png)
*Écran : remarque prête à partir.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | « panier.py L6 » | la remarque et la ligne visée |
| 2 | flèche | envoie toutes les remarques d'un coup |

*Résultat* : l'agent reçoit chaque remarque avec la ligne concernée.

## Ce que T3 Code n'a pas fait

Le fichier est modifié sur le disque, mais **aucun commit n'est ajouté à la branche**. Pour annuler le changement, dans un terminal de l'ordinateur :

```bash
docker exec essai-t3code git -C /projets/velo-boutique checkout -- panier.py
```

Cette commande efface aussi les changements plus anciens de ce fichier, s'ils n'étaient pas enregistrés. Elle ne retire pas un fichier nouveau.

---

*Version décrite : T3 Code 0.1.18, essais du 26 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
