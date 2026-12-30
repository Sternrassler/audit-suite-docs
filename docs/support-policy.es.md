# Política de soporte

## Comandos

- `/audit status` — Muestra la versión del plugin y el modo activo.
- `/audit debug` — Muestra un diagnóstico filtrado por lista blanca. Todos los secretos, URIs de BD, webhooks e IPs se censuran automáticamente (`<REDACTED>` / `<REDACTED_IP>`).

## Reportes de errores

Todo reporte de error **debe** incluir:
1. Tipo y versión del servidor (p. ej. Paper `1.21.11` o Folia `26.3`)
2. La salida anonimizada de `/audit debug`
3. Líneas de registro `[ERR-XX]` relevantes
