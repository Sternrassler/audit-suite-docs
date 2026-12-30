# Konfiguration

Standard-`config.yml`:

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

## Schlüssel

| Schlüssel | Default | Beschreibung |
|---|---|---|
| `mode` | `OBSERVE_ONLY` | Werks-Default ist rein beobachtend. Pro unterstützt aktive Soft-Quarantäne. |
| `cluster-id` | `default-cluster` | Cluster-ID, die in jeden HMAC-SHA256-Fingerprint einfließt. |
| `node-id` | `node-1` | Lesbarer Node-Name für Audit-Logs. |
| `node-numeric-id` | `1` | Eindeutige Ganzzahl `0..1023` je Server im Cluster (für Snowflake-IDs). |
| `database.type` | `h2` | Unterstützt: `h2`, `postgresql`, `mariadb`. |
| `database.jdbc-url` | `""` | Leer lassen für lokales H2; vollständige JDBC-URI für PostgreSQL/MariaDB. |
| `database.username` | `sa` | Datenbank-Benutzername. |
| `database.password` | `""` | Datenbank-Passwort. |

## Item-Strategie

- **Unikate (unstackbar):** Erhalten einen 25-Byte-`HMAC-SHA256`-Fingerprint unter `auditsuite:fp`, ohne Lore, DisplayName oder `CustomModelData` zu verändern.
- **Stackbare Items:** Werden niemals mit PDC-Daten markiert (`ItemStack.isSimilar()` bleibt zu 100 % erhalten).
