# Configuration

Default `config.yml`:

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

## Keys

| Key | Default | Description |
|---|---|---|
| `mode` | `OBSERVE_ONLY` | Factory default is strictly observational. Pro supports active soft-quarantine. |
| `cluster-id` | `default-cluster` | Cluster identifier bound into HMAC-SHA256 item fingerprints. |
| `node-id` | `node-1` | Human-readable node name used in audit logs. |
| `node-numeric-id` | `1` | Unique integer `0..1023` per server in a cluster (used for Snowflake IDs). |
| `database.type` | `h2` | Supported: `h2`, `postgresql`, `mariadb`. |
| `database.jdbc-url` | `""` | Leave empty for local H2; set full JDBC URI for PostgreSQL/MariaDB. |
| `database.username` | `sa` | Database username. |
| `database.password` | `""` | Database password. |

## Item Strategy

- **Unstackable items:** Tagged with a 25-byte `HMAC-SHA256` fingerprint under `auditsuite:fp` without modifying Lore, DisplayName, or `CustomModelData`.
- **Stackable items:** Never tagged with PDC data (`ItemStack.isSimilar()` remains 100% intact).
