# A5. Fonctionnement interne

> **Objet** : qui parle à qui, ce qui sort sur le réseau, ce que chaque agent envoie au modèle.
> **Prérequis** : chapitre 01.
> **Version décrite** : T3 Code 0.1.18, essais du 26 décembre 2026
> **Statut des informations** : [Vérifié] essai exécuté dans ce dépôt ; [Source] documentation citée ; [Estimation] calcul ou jugement ; [À tester] non essayé
> **Précautions** : les mesures du réseau valent pour cette version et ces réglages.

## Sommaire

- [Chemin d'une demande](#chemin-dune-demande)
- [Ce qui sort sur le réseau](#ce-qui-sort-sur-le-réseau)
- [Taille des demandes](#taille-des-demandes)
- [Dépannage](#dépannage)
- [Sources](#sources)

## Chemin d'une demande

```mermaid
sequenceDiagram
    participant N as Navigateur
    participant T as T3 Code
    participant A as Agent (OpenCode, Pi, Claude Code)
    participant M as Modèle
    N->>T: demande
    T->>A: demande et mode de permission
    A->>M: consigne, outils, demande
    M-->>A: action à faire
    A->>T: approbation ?
    T->>N: carte d'approbation
    N->>T: réponse
    T->>A: réponse
    A-->>T: résultat et texte
    T-->>N: fil et changements
```

[Vérifié] T3 Code lance le programme de l'agent sur l'ordinateur. Pour Claude Code, c'est le programme déjà installé, avec ses réglages, ses skills et ses consignes [Source].

## Ce qui sort sur le réseau

[Vérifié] Mesuré en écoutant tout le trafic du conteneur (`banc-essai/t3code/reseau.sh`), modèle mis à part.

| Situation | Serveurs contactés |
|---|---|
| Installation neuve, réglages d'origine, 100 s | `ingest.t3.codes` (télémétrie, 2 519 octets), `raw.githubusercontent.com` |
| Télémétrie coupée, 100 s | `raw.githubusercontent.com` |
| Trois agents, télémétrie coupée, 60 s | `registry.npmjs.org` |
| Trois agents, télémétrie et recherche de mises à jour coupées, 60 s | **aucun** |
| Tout le parcours du manuel, télémétrie coupée | `registry.npmjs.org`, `raw.githubusercontent.com`, `models.opencode.ai`, un serveur de mises à jour d'Antigravity |

Le parcours du manuel contacte encore quatre sites, car la recherche de mises à jour n'est coupée qu'à l'étape 10 du chapitre 02. Le navigateur, lui, n'a rien demandé hors de `127.0.0.1`.

[Vérifié] Contenu d'un envoi de télémétrie, capté sur un serveur local : identifiant d'installation brouillé, version, système, nombre de projets et de fils. Ni texte, ni nom de fichier. [Source] L'éditeur garde ces données 5 ans ; le niveau « Full » en envoie davantage.

**Attention** : l'agent a son propre trafic. Avec un modèle en ligne, le code lu part chez le fournisseur du modèle, que T3 Code soit utilisé ou non.

## Taille des demandes

[Vérifié] Caractères envoyés au modèle avant même la question, relevés par le faux modèle. [Estimation] Jetons : un pour quatre caractères.

| Agent | Caractères | Jetons, environ | Tient dans 16 384 jetons |
|---|---|---|---|
| Pi seul, sans T3 Code | 5 600 | 1 400 | oui |
| OpenCode dans T3 Code | 29 200 | 7 300 | oui, avec peu de marge |
| Claude Code dans T3 Code | 71 800 | 18 000 | non |
| Pi dans T3 Code | 80 000 | 20 000 | voir [A1](A1-evaluation.md) |

T3 Code ajoute ses propres outils à Pi (91 au total). C'est ce qui alourdit la demande.

[Vérifié] Un nouveau fil envoie en plus une demande de titre, et une demande de nom de branche avec un espace de travail à part.

## Dépannage

| Signe | Cause | Remède |
|---|---|---|
| Trafic inattendu | recherche de mises à jour active | « Maintenance », chapitre 02, étape 10 |
| « Prompt is too long » | consigne plus grande que la mémoire du modèle | autre agent, ou modèle avec plus de contexte |

## Sources

- Réseau : [réglages d'origine](../../banc-essai/resultats/t3code/reseau-2026-12-26-telemetrie-par-defaut.txt), [télémétrie coupée](../../banc-essai/resultats/t3code/reseau-2026-12-26-telemetrie-coupee.txt), [agents, contrôles actifs](../../banc-essai/resultats/t3code/reseau-2026-12-26-agents-controles-actifs.txt), [agents, contrôles coupés](../../banc-essai/resultats/t3code/reseau-2026-12-26-agents-controles-coupes.txt), [parcours](../../banc-essai/resultats/t3code/reseau-2026-12-26-parcours-manuel.txt), [contenu de la télémétrie](../../banc-essai/resultats/t3code/telemetrie-contenu-2026-12-26.txt)
- Télémétrie, d'après l'éditeur : <https://github.com/pingdotgg/t3code/tree/v0.1.18/docs/user>
