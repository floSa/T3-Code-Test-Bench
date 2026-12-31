# A2. Choisir son matériel

> **Objet** : ce que T3 Code et ses agents demandent à la machine.
> **Prérequis** : chapitre 01.
> **Version décrite** : T3 Code 0.1.18, essais du 26 décembre 2026
> **Statut des informations** : [Vérifié] essai exécuté dans ce dépôt ; [Source] documentation citée ; [Estimation] calcul ou jugement ; [À tester] non essayé
> **Précautions** : une seule machine mesurée (AMD Ryzen 5 9600X, 32 Go, carte graphique de 16 Go, WSL2).

## Sommaire

- [Mesures](#mesures)
- [Trois situations](#trois-situations)
- [Dépannage](#dépannage)
- [Sources](#sources)

## Mesures

| Élément | Valeur |
|---|---|
| Disque, installation directe | 519 Mo [Vérifié] |
| Disque, cage avec trois agents | environ 3 Go [Vérifié] |
| Mémoire au repos | 310 à 530 Mo [Vérifié] |
| Mémoire avec une trentaine de fils d'essai | environ 1 Go, relevé à l'écran [Estimation] |

## Trois situations

| Situation | Matériel | Statut |
|---|---|---|
| Agents avec un modèle en ligne | un ordinateur ordinaire ; compter 1 Go libre | [Estimation] |
| Un petit modèle local | carte graphique de 16 Go ; résultats dans [A1](A1-evaluation.md) | [Vérifié] |
| Un modèle local avec 64 000 jetons de contexte ou plus | davantage de mémoire graphique | [À tester] |

[Estimation] Pour un usage par OpenCode ou Pi dans T3 Code, viser au moins 32 000 jetons de contexte. La consigne et les outils en occupent déjà 7 000 (OpenCode) à 22 000 (Pi).

## Dépannage

| Signe | Cause | Remède |
|---|---|---|
| Machine lente avec beaucoup de fils | un programme par fil actif | attendre la fin des fils en cours |
| Réponses lentes de deux fils à la fois | un seul modèle local pour les deux | un fil à la fois |

## Sources

- [exploitation](../../banc-essai/resultats/t3code/exploitation-2026-12-26.txt), [installation sur la machine](../../banc-essai/resultats/t3code/machine-2026-12-26.txt), [tailles](../../banc-essai/resultats/t3code/tailles-2026-12-26.txt)
