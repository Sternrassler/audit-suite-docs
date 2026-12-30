# Códigos de error

| Código | Área | Causa y acción del administrador |
|---|---|---|
| `[ERR-CFG-01]` | Config | Sintaxis YAML inválida o campo obligatorio faltante. Corrige `config.yml` y reinicia. |
| `[ERR-CFG-02]` | Config | Rango de valores inválido (p. ej. `retention-days < 1`, `mode` desconocido o `node-numeric-id` en conflicto). |
| `[ERR-CFG-03]` | Config | Error de migración de esquema al actualizar `config.yml` (copia de seguridad creada). |
| `[ERR-ENV-01]` | Plataforma | Plataforma no soportada (fork híbrido como Mohist/Arclight/CatServer) o Lite y Pro instalados a la vez. |
| `[ERR-ENV-02]` | Plataforma | Versión de Java o API del servidor no soportada (`< Java 21` o `< Paper 1.21`). |
| `[ERR-DB-01]` | Storage | Fallo de conexión a la BD al iniciar o sin permisos de escritura. Verifica URI JDBC y credenciales. |
| `[ERR-DB-02]` | Storage | Caída/timeout de BD remota en ejecución -> Circuit Breaker `OPEN`, spool WAL Fail-Open activo. |
| `[ERR-DB-03]` | Storage | Cuota de spool llena (`events` 52 MB / `quarantine` 3 MB / `staff-audit` 1 MB) -> política `OBSERVE_DROP_OLDEST` activa. |
| `[ERR-DB-04]` | Storage | Trama dañada al final de un segmento WAL omitida al reproducir (CRC32 no coincide). |
| `[ERR-MEM-01]` | Runtime | Ring buffer MPSC en memoria lleno -> evento descartado (Fail-Open, máx. 1×/60 s). |
| `[ERR-SEC-01]` | Security | Firma `auditsuite:fp` falsificada o no coincidente (`ANOMALY_FORGED_TAG`). Verifica `secrets.key` y `cluster-id`. |
| `[ERR-SEC-02]` | Security | No se pudo cargar/guardar `secrets.key` o tiene permisos de archivo demasiado amplios. |
| `[ERR-NET-01]` | Pro/Cluster | Conexión Redis perdida -> `clusterStateStale = true`, cuarentena cross-server pausada, protección local activa. |
