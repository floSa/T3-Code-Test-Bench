# Banc d'essai

T3 Code doit être en marche (`service/installer.sh`). Les commandes partent de la racine du dépôt. Un seul essai à la fois.

| Essai | Commande | Durée |
|---|---|---|
| exemples | `banc-essai/exemples/lancer_tous.sh` | 10 s |
| ce qui sort sur le réseau | `banc-essai/t3code/reseau.sh` | 2 min |
| permissions, trois modes et trois agents | `python3 banc-essai/t3code/permissions.py` | 7 min |
| accès avec et sans droit | `python3 banc-essai/t3code/acces.py` | 10 s |
| reprise après coupure ; tue le conteneur | `python3 banc-essai/t3code/reprise.py` | 2 min |
| sauvegarde, restauration, redémarrage | `banc-essai/t3code/exploitation.sh` | 1 min |
| taille des demandes | `python3 banc-essai/t3code/tailles.py <journal>` | immédiat |
| cinq tâches avec le modèle local | `banc-essai/communs/lancer_captures.sh banc-essai/t3code/captures/banc_local.py OpenCode 3` | 10 à 20 min |
| captures d'écran et autorisation MCP | `banc-essai/t3code/captures/neuf.sh`, puis `banc-essai/communs/lancer_captures.sh banc-essai/t3code/captures/manuel.py` | 4 min |

`captures/neuf.sh` **efface les fils de la cage**.

## Le faux modèle

Permissions, reprise et captures emploient `banc-essai/t3code/faux_modele.py` : un petit serveur qui répond toujours la même action au même mot. Les résultats ne dépendent donc pas de l'humeur d'un modèle. Il parle les formats d'OpenAI et d'Anthropic.

```bash
docker run -d --rm --name essai-t3code-faux --network essai-t3code-net \
  -v "$PWD/banc-essai/t3code:/b:ro" essai-t3code:0.1.18 python3 /b/faux_modele.py 9090
```

Écrire ensuite dans `service/.env` : `LLM_CENTRAL_URL=http://essai-t3code-faux:9090/v1`, `LLM_CENTRAL_KEY=faux`, `CLAUDE_LOCAL_URL=http://essai-t3code-faux:9090`, puis relancer `service/installer.sh`.

Résultats bruts : `banc-essai/resultats/t3code/`. Contrôle de la documentation : `uv run python banc-essai/communs/verifier_docs.py`.
