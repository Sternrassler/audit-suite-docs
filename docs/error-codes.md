# Error Codes

| Code | Area | Cause & Admin Action |
|---|---|---|
| `[ERR-CFG-01]` | Config | Invalid YAML syntax or missing required field (check line/column in log). Fix `config.yml` and restart. |
| `[ERR-CFG-02]` | Config | Invalid value range (e.g. `retention-days < 1`, unknown `mode`, invalid or conflicting `node-numeric-id`). |
| `[ERR-CFG-03]` | Config | Schema migration error while updating `config.yml` (backup created). |
| `[ERR-ENV-01]` | Platform | Unsupported server platform (hybrid fork like Mohist/Arclight/CatServer) or both Lite & Pro JARs installed simultaneously. |
| `[ERR-ENV-02]` | Platform | Unsupported Java or server API version (`< Java 21` or `< Paper 1.21`). |
| `[ERR-DB-01]` | Storage | Database connection failed on startup or missing write permissions. Verify JDBC URI and credentials. |
| `[ERR-DB-02]` | Storage | Runtime remote DB outage/timeout -> Circuit Breaker `OPEN`, Fail-Open WAL spool active. |
| `[ERR-DB-03]` | Storage | Spool quota full (`events` 52 MB / `quarantine` 3 MB / `staff-audit` 1 MB) -> protection policy active (`OBSERVE_DROP_OLDEST`). |
| `[ERR-DB-04]` | Storage | Corrupted frame at the end of a WAL segment skipped during replay (CRC32 mismatch). |
| `[ERR-MEM-01]` | Runtime | In-memory MPSC ring buffer full -> event dropped (Fail-Open, rate-limited 1x/60s). |
| `[ERR-SEC-01]` | Security | Forged or mismatched `auditsuite:fp` HMAC-SHA256 tag (`ANOMALY_FORGED_TAG`). Verify `secrets.key` and `cluster-id`. |
| `[ERR-SEC-02]` | Security | `secrets.key` could not be loaded/saved or has overly permissive file permissions. |
| `[ERR-NET-01]` | Pro/Cluster | Redis connection lost -> `clusterStateStale = true`, cross-server quarantine paused, local protection continues. |
