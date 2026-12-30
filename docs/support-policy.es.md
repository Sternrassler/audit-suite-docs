# Política de Soporte

## Canales de Soporte

- **Edición Lite (Modrinth / Hangar):** Soporte comunitario a través de [GitHub Issues](https://github.com/sternrassler/audit-suite-docs/issues) (mejor esfuerzo, sin tiempo de respuesta garantizado).
- **Edición Pro (BuiltByBit):** Soporte directo para compradores verificados mediante **BuiltByBit Conversations** o por correo electrónico a `audit-support@sternrassler.de` (tiempo de respuesta objetivo: 24–48 horas en días hábiles).

## Alcance del Soporte

**Soportado:**
- Archivos JAR oficiales publicados en Modrinth, Hangar o BuiltByBit
- Paper y Folia `1.21+`
- Errores reproducibles acompañados de la salida de `/audit debug` y las líneas de registro `[ERR-XX]` relevantes

**No soportado:**
- Archivos JAR compilados por cuenta propia o modificados
- Software de servidor no soportado (Spigot, CraftBukkit, servidores híbridos) o forks si el error no puede reproducirse en Paper/Folia estándar
- Conflictos con plugins de terceros sin una reproducción mínima
- Copias Pro sin licencia o filtradas

## Reembolsos (Pro)

Los bienes digitales en BuiltByBit no son reembolsables tras la descarga, salvo en caso de un defecto técnico verificado y reproducible en una versión soportada de Paper/Folia que no pueda resolverse en un plazo razonable.

## Comandos

- `/audit status` — Muestra la versión del plugin y el modo activo.
- `/audit debug` — Genera un resumen de diagnóstico basado en lista blanca. Todos los secretos, URIs de bases de datos, webhooks y direcciones IP se ocultan automáticamente (`<REDACTED>` / `<REDACTED_IP>`).

## Reportes de Errores

Todo reporte de error **debe** incluir:
1. Tipo y versión del servidor (p. ej. Paper `1.21.11` o Folia `26.3`)
2. La salida anonimizada de `/audit debug`
3. Las líneas de registro `[ERR-XX]` relevantes
