# Configuration

`config.yml` par défaut :

```yaml
mode: OBSERVE_ONLY
cluster-id: default-cluster
node-id: node-1
node-numeric-id: 1
database:
  type: h2
  jdbc-url: ""
  username: sa
  password: ""
```

## Clés

| Clé | Défaut | Description |
|---|---|---|
| `mode` | `OBSERVE_ONLY` | Le défaut d'usine est strictement observationnel. Pro supporte le Soft-Quarantine actif. |
| `cluster-id` | `default-cluster` | Identifiant de cluster lié aux empreintes HMAC-SHA256. |
| `node-id` | `node-1` | Nom lisible du nœud dans les journaux d'audit. |
| `node-numeric-id` | `1` | Entier unique `0..1023` par serveur dans un cluster (IDs Snowflake). |
| `database.type` | `h2` | Supportés : `h2`, `postgresql`, `mariadb`. |
| `database.jdbc-url` | `""` | Laisser vide pour H2 local ; URI JDBC complète pour PostgreSQL/MariaDB. |
| `database.username` | `sa` | Nom d'utilisateur de la base. |
| `database.password` | `""` | Mot de passe de la base. |

## Stratégie des objets

- **Objets non empilables :** marqués avec une empreinte `HMAC-SHA256` de 25 octets sous `auditsuite:fp` sans modifier Lore, DisplayName ou `CustomModelData`.
- **Objets empilables :** jamais marqués en PDC (`ItemStack.isSimilar()` reste intact à 100 %).
