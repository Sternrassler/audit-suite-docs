# Commands & Permissions

## Commands

| Command | Edition | Since | Description |
|---|---|---|---|
| `/audit status` | Lite & Pro | `v0.1.0` | Show plugin version, active mode, node ID, and documentation URL. |
| `/audit debug` | Lite & Pro | `v0.1.0` | Output a secret- and IP-redacted diagnostic dump for support issues. |
| `/audit alerts [limit]` | Lite & Pro | `v0.1.1` | List recent dupe and economy anomalies in chat or console (default `10`, max `50`). |
| `/audit reload` | Lite & Pro | `v0.1.1` | Reload `config.yml` atomically without restarting the server. |
| `/audit help` | Lite & Pro | `v0.1.1` | Show all available `/audit` subcommands (also shown on unknown subcommands). |
| `/audit list` | Pro | `v0.1.1` | List open soft-quarantine entries with ID, target, timestamp, and reason. |
| `/audit restore <id>` | Pro | `v0.1.1` | Restore a quarantined item or inventory back to its owner. |
| `/audit trace <player|id>` | Pro | `v0.1.1` | Show the forensic event and transaction chain for a player or ID. |
| `/audit mode <mode>` | Pro | `v0.1.1` | Switch the active mode (`OBSERVE_ONLY` or `SOFT_QUARANTINE`) at runtime. |
| `/audit reconcile` | Pro | `v0.1.1` | Check and reconcile open or pending quarantine states. |

## Permissions

| Permission | Edition | Since | Description |
|---|---|---|---|
| `auditsuite.admin` | Lite & Pro | `v0.1.0` | Access to `/audit` administration commands (default: OP). |
| `auditsuite.notify` | Lite & Pro | `v0.1.1` | Receive rate-limited in-game alerts when new anomalies are detected. |
