# 04. Ce que chaque mode de permission laisse faire

> Ce chapitre apprend à choisir un mode de permission en sachant ce qu'il laisse vraiment passer.
> **Point de départ** : T3 Code ouvert sur le projet `velo-boutique`.
> **Durée** : environ 5 minutes. **Avant** : chapitre 03.

## Ce qu'il faut savoir

Le mode de permission dit **quand l'agent doit demander**. Ce n'est pas une barrière : une action approuvée s'exécute avec tous les droits du compte. T3 Code transmet le mode à l'agent, et c'est l'agent qui l'applique. Un même mode donne donc des résultats différents d'un agent à l'autre.

## Changer le mode d'un fil

**Étape 1. Ouvrir le choix**
*Où* : page « Nouveau fil » (icône au crayon, en haut de la liste de gauche), sous la zone de saisie.
Cliquer sur « Supervisé », puis sur une des quatre icônes.

![choix du mode de permission](../img/04-permissions/01-changer-de-mode.png)
*Écran : les quatre modes, OpenCode étant choisi.*

| N° | Élément | Rôle |
|---|---|---|
| 1 | cadenas | « Supervisé » : demande avant les commandes et les modifications |
| 2 | crayon | « Accepter les modifications automatiquement » : ne demande plus pour écrire dans un fichier |
| 3 | bouclier | « Auto » : l'agent trie lui-même ; il demande pour ce qu'il juge risqué |
| 4 | bouclier barré | « Accès complet » : T3 Code ne demande rien |

*Résultat* : le mode vaut pour ce fil seulement. Dans un fil déjà ouvert, le mode se trouve en bas de la fenêtre de choix du modèle. Le mode de départ se règle au chapitre 02, étape 7.

## Ce qui passe sans demander

Chaque case vient d'un essai : l'agent a tenté l'action, et T3 Code a posé la question ou non.

**Mode « Supervisé »**

| Action | OpenCode | Pi | Claude Code |
|---|---|---|---|
| Lire un fichier hors du projet | demande | **passe** | demande |
| Lire le fichier `.env` du projet | demande | **passe** | **passe** |
| Créer un fichier | demande | demande | demande |
| Lancer une commande | demande | demande | demande |

**Mode « Accepter les modifications automatiquement »**

| Action | OpenCode | Pi | Claude Code |
|---|---|---|---|
| Lire un fichier hors du projet | demande | **passe** | demande |
| Lire le fichier `.env` du projet | demande | **passe** | **passe** |
| Créer un fichier | passe | passe | passe |
| Lancer une commande | demande | demande | demande |

**Mode « Auto »**

| Action | OpenCode | Pi | Claude Code |
|---|---|---|---|
| Lire un fichier hors du projet | demande | **passe** | **passe** |
| Lire le fichier `.env` du projet | demande | **passe** | **passe** |
| Créer un fichier | demande | passe | passe |
| Lancer une commande | demande | demande | selon son propre contrôle |

- Pour OpenCode, « Auto » se comporte comme « Supervisé ».
- Pi n'a pas de mode « Auto » : T3 Code applique à la place « Accepter les modifications automatiquement ».
- Pour Claude Code, le contrôle automatique demande un vrai modèle Claude. Avec le faux modèle de l'essai, la commande a été refusée.

« Accès complet » n'a pas été essayé, par prudence. D'après la documentation officielle, commandes et modifications partent sans question de T3 Code ; les réglages propres à l'agent peuvent encore bloquer.

## Ce qu'il faut en retenir

1. **Même en « Supervisé », Pi lit n'importe quel fichier du compte sans demander**, clés et mots de passe compris. Ce qui est lu part vers le modèle.
2. Claude Code lit le `.env` du projet sans demander. Le protéger par une règle dans ses propres réglages, ou ne pas y laisser de vraie clé.
3. La seule vraie barrière est de ne pas mettre le fichier à portée : cage Docker, autre compte, autre machine.
4. « Accès complet » se réserve à une cage sans secret important, sur un projet que git permet de restaurer.

---

*Version décrite : T3 Code 0.1.18, essais du 26 décembre 2026. Détails et preuves : [rapport d'essais](../annexes/A6-rapport-d-essais.md).*
