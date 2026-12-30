# Error Codes

| Code | Cause | Admin Action |
|---|---|---|
| `[ERR-SEC-01]` | Forged or mismatched `auditsuite:fp` HMAC-SHA256 signature on an item (`ANOMALY_FORGED_TAG`). | Inspect the item and player history; verify that all cluster nodes share the same `secrets.key` and `cluster-id`. |
| `[ERR-DB-03]` | Database write failed; Circuit Breaker opened and events are spooling to the local 64 MB CRC32 WAL (`OBSERVE_DROP_OLDEST` if full). | Check database connectivity/credentials. Once the DB recovers, the WAL replays automatically. |
