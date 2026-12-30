# Fehlercodes

| Code | Ursache | Lösungsschritt |
|---|---|---|
| `[ERR-SEC-01]` | Gefälschte oder nicht passende `auditsuite:fp`-HMAC-SHA256-Signatur auf einem Item (`ANOMALY_FORGED_TAG`). | Item und Spieler-Historie prüfen; sicherstellen, dass alle Cluster-Nodes dieselbe `secrets.key` und `cluster-id` nutzen. |
| `[ERR-DB-03]` | Datenbank-Schreibzugriff fehlgeschlagen; Circuit-Breaker offen, Events werden in den lokalen 64-MB-CRC32-WAL geschrieben (`OBSERVE_DROP_OLDEST` bei vollem Spool). | Datenbank-Verbindung und Zugangsdaten prüfen. Nach Erholung spielt der WAL automatisch zurück. |
