# Rapport de mission : T3 Code

Bilan du 26 décembre 2026, version 0.1.18.

## Réponse

Une personne qui n'utilise que Claude, sur ordinateur et téléphone, **n'a pas besoin de T3 Code**. L'outil devient utile avec plusieurs marques d'agents, ou un agent sur modèle local à côté de Claude. Tableau comparatif : [README](../README.md#faut-il-lutiliser-).

## Résultats

1. Modèle local : OpenCode dans T3 Code fonctionne, 16 tâches réussies sur 20 avec un modèle de 4 milliards de paramètres. Pi est refusé avec 16 384 jetons de contexte.
2. Réseau : télémétrie active au départ. Une fois les réglages du manuel faits, la cage n'a contacté aucun serveur pendant une minute au repos.
3. Permissions : « Accès complet » au départ. « Supervisé » ne protège pas la lecture avec Pi, ni le fichier `.env` avec Claude Code.
4. Accès : 11 vérifications sur 11. Une adresse d'appairage ne sert qu'une fois.
5. Coupure : les fils des trois agents repartent seuls, sauf si une approbation était en attente.
6. Installation directe : 519 Mo, retrait complet, réglages de Claude Code inchangés après un démarrage sans fil.

## Ce qui n'a pas été essayé

Un vrai échange avec Claude dans T3 Code (connexion de la machine expirée), le téléphone et T3 Connect, « Accès complet », les agents avec compte, la mise à jour. Aucune durée n'est publiée pour le modèle local. Liste complète : [annexe A6](annexes/A6-rapport-d-essais.md#non-testé).

## Contrôles

| Contrôle | Résultat |
|---|---|
| `verifier_docs.py` | 0 point |
| relecture par un lecteur neuf | 20 remarques, puis 7 ; toutes traitées |
| contrôle des faits par un second relecteur | 18 points, traités |
| secrets et données personnelles dans les fichiers suivis par git | aucun |

## Retirer les deux installations

```bash
banc-essai/communs/nettoyer.sh
service/avec-claude.sh desinstaller
```

Restent l'image Docker `essai-t3code:0.1.18`, les téléchargements et les sauvegardes, dans `donnees/`. Les sauvegardes contiennent des accès : les supprimer à la main.
