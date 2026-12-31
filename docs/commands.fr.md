# Commandes et permissions

## Commandes

| Commande | Édition | Depuis | Description |
|---|---|---|---|
| `/audit status` | Lite & Pro | `v0.1.0` | Affiche la version du plugin, le mode actif, l'ID du nœud et l'URL de la documentation. |
| `/audit debug` | Lite & Pro | `v0.1.0` | Génère un diagnostic avec secrets et IP masqués pour le support. |
| `/audit alerts [limit]` | Lite & Pro | `v0.1.1` | Liste les anomalies récentes dans le chat ou la console (défaut `10`, max `50`). |
| `/audit reload` | Lite & Pro | `v0.1.1` | Recharge `config.yml` de façon atomique sans redémarrer le serveur. |
| `/audit help` | Lite & Pro | `v0.1.1` | Affiche toutes les sous-commandes `/audit` disponibles. |
| `/audit list` | Pro | `v0.1.1` | Liste les quarantaines ouvertes avec ID, cible, horodatage et motif. |
| `/audit restore <id>` | Pro | `v0.1.1` | Restaure un objet ou inventaire mis en quarantaine vers son propriétaire. |
| `/audit trace <player|id>` | Pro | `v0.1.1` | Affiche la chaîne forensique d'événements pour un joueur ou un ID. |
| `/audit mode <mode>` | Pro | `v0.1.1` | Bascule le mode actif (`OBSERVE_ONLY` ou `SOFT_QUARANTINE`) à chaud. |
| `/audit reconcile` | Pro | `v0.1.1` | Vérifie et réconcilie les états de quarantaine ouverts. |

## Permissions

| Permission | Édition | Depuis | Description |
|---|---|---|---|
| `auditsuite.admin` | Lite & Pro | `v0.1.0` | Accès aux commandes d'administration `/audit` (par défaut : OP). |
| `auditsuite.notify` | Lite & Pro | `v0.1.1` | Reçoit des alertes en jeu limitées en fréquence lors de nouvelles anomalies. |
