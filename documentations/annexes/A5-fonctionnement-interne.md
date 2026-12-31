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
| Trois agents, télémétrie et recherche de mises à jour coupées, 60 s au repos | **aucun** |
| Tout le parcours du manuel, télémétrie coupée | `registry.npmjs.org`, `raw.githubusercontent.com`, `models.opencode.ai`, un serveur de mises à jour d'Antigravity |

Ces mesures valent pour la cage, qui coupe aussi les mises à jour propres à OpenCode et à Claude Code (`OPENCODE_DISABLE_AUTOUPDATE`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`, `DISABLE_AUTOUPDATER`). L'installation directe ne les coupe pas.

Le parcours du manuel contacte encore quatre sites. Une partie vient de la recherche de mises à jour, coupée seulement à l'étape 10 du chapitre 02. [Source] La page « Utilisation » télécharge de son côté une grille de prix sur `raw.githubusercontent.com`. Le navigateur, lui, n'a rien demandé hors de `127.0.0.1`.

[Vérifié] Contenu de l'envoi de démarrage, capté sur un serveur local : identifiant d'installation brouillé, version, système, nombre de projets et de fils. [Source] Au niveau de départ (« Minimal »), chaque tour envoie aussi l'agent, le modèle, le mode de permission, la durée, le résultat et les jetons, sans texte ni contenu de fichier. L'éditeur garde ces données 5 ans ; le niveau « Full » en envoie davantage.

**Attention** : l'agent a son propre trafic. Avec un modèle en ligne, le code lu part chez le fournisseur du modèle, que T3 Code soit utilisé ou non.

## Taille des demandes

[Vérifié] Caractères envoyés au modèle avant même la question, relevés par le faux modèle. [Estimation] Jetons : un pour quatre caractères.

| Agent | Outils | Caractères | Jetons, environ | Tient dans 16 384 jetons |
|---|---|---|---|---|
| Pi seul, sans T3 Code | 4 | 5 400 | 1 400 | oui |
| OpenCode dans T3 Code | 12 | 29 100 | 7 300 | oui, avec peu de marge |
| Claude Code dans T3 Code | 16 | 68 500 | 17 100 | non |
| Pi dans T3 Code | 91 | 78 100 | 19 500 | non : refusé, 21 715 jetons comptés par le serveur |

T3 Code donne ses propres outils aux agents ; Pi les reçoit tous d'un coup (91 au total). C'est ce qui alourdit la demande.

[Vérifié] Un nouveau fil envoie en plus une demande de titre, et une demande de nom de branche avec un espace de travail à part.

## Dépannage

| Signe | Cause | Remède |
|---|---|---|
| Trafic inattendu | recherche de mises à jour active | « Maintenance », chapitre 02, étape 10 |
| « the prompt exceeds the model's context window » | consigne plus grande que la mémoire du modèle | autre agent, ou modèle avec plus de contexte |

## Sources

- Réseau : [réglages d'origine](../../banc-essai/resultats/t3code/reseau-2026-12-26-telemetrie-par-defaut.txt), [télémétrie coupée](../../banc-essai/resultats/t3code/reseau-2026-12-26-telemetrie-coupee.txt), [agents, contrôles actifs](../../banc-essai/resultats/t3code/reseau-2026-12-26-agents-controles-actifs.txt), [agents, contrôles coupés](../../banc-essai/resultats/t3code/reseau-2026-12-26-agents-controles-coupes.txt), [parcours](../../banc-essai/resultats/t3code/reseau-2026-12-26-parcours-manuel.txt), [contenu de la télémétrie](../../banc-essai/resultats/t3code/telemetrie-contenu-2026-12-26.txt)
- Taille des demandes : [tailles](../../banc-essai/resultats/t3code/tailles-2026-12-26.txt), script `banc-essai/t3code/tailles.py`
- Télémétrie, d'après l'éditeur : <https://github.com/pingdotgg/t3code/tree/v0.1.18/docs/user>
