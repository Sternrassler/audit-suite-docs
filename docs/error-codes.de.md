# Fehlercodes

| Code | Bereich | Ursache & Lösungsschritt |
|---|---|---|
| `[ERR-CFG-01]` | Config | Ungültige YAML-Syntax oder fehlendes Pflichtfeld (Zeile/Spalte im Log prüfen). `config.yml` korrigieren und neu starten. |
| `[ERR-CFG-02]` | Config | Ungültiger Wertebereich (z. B. `retention-days < 1`, unbekannter `mode`, ungültige oder doppelte `node-numeric-id`). |
| `[ERR-CFG-03]` | Config | Schema-Migrationsfehler beim Aktualisieren von `config.yml` (Backup wurde erstellt). |
| `[ERR-ENV-01]` | Plattform | Nicht unterstützte Server-Plattform (Hybrid-Fork wie Mohist/Arclight/CatServer) oder Lite & Pro gleichzeitig installiert. |
| `[ERR-ENV-02]` | Plattform | Nicht unterstützte Java- oder Server-API-Version (`< Java 21` oder `< Paper 1.21`). |
| `[ERR-DB-01]` | Storage | Datenbankverbindung beim Start fehlgeschlagen oder fehlende Schreibrechte. JDBC-URI und Zugangsdaten prüfen. |
| `[ERR-DB-02]` | Storage | Laufzeit-Ausfall/Timeout der Remote-DB -> Circuit-Breaker `OPEN`, Fail-Open-WAL-Spool aktiv. |
| `[ERR-DB-03]` | Storage | Spool-Kontingent voll (`events` 52 MB / `quarantine` 3 MB / `staff-audit` 1 MB) -> Schutzpolitik aktiv (`OBSERVE_DROP_OLDEST`). |
| `[ERR-DB-04]` | Storage | Beschädigter Frame am Ende eines WAL-Segments beim Replay übersprungen (CRC32-Mismatch). |
| `[ERR-MEM-01]` | Runtime | In-Memory-MPSC-Ringpuffer voll -> Event verworfen (Fail-Open, gedrosselt 1×/60 s). |
| `[ERR-SEC-01]` | Security | Ungültiges oder manipuliertes `auditsuite:fp`-HMAC-Tag (`ANOMALY_FORGED_TAG`). `secrets.key` und `cluster-id` prüfen. |
| `[ERR-SEC-02]` | Security | `secrets.key` konnte nicht geladen/gesichert werden oder weist zu breite Dateirechte auf. |
| `[ERR-NET-01]` | Pro/Cluster | Redis-Verbindung unterbrochen -> `clusterStateStale = true`, Cross-Server-Quarantäne pausiert, lokaler Schutz läuft weiter. |
