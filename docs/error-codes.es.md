# Códigos de error

| Código | Causa | Acción del administrador |
|---|---|---|
| `[ERR-SEC-01]` | Firma `auditsuite:fp` HMAC-SHA256 falsificada o no coincidente (`ANOMALY_FORGED_TAG`). | Revisa el ítem y el historial del jugador; verifica que todos los nodos compartan el mismo `secrets.key` y `cluster-id`. |
| `[ERR-DB-03]` | Fallo al escribir en la base de datos; Circuit Breaker abierto y eventos guardados en el WAL CRC32 local de 64 MB (`OBSERVE_DROP_OLDEST` si se llena). | Comprueba la conectividad/credenciales de la BD. Al recuperarse, el WAL se reproduce automáticamente. |
