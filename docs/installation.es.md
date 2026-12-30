# Instalación

## Requisitos

- **Servidor:** Paper o Folia `1.21.11+` (compatible hasta `26.x`)
- **Java:** Java 21 o superior
- **Red:** No requerida (100 % sin conexión, sin `bStats` ni telemetría)

## Pasos

1. Descarga `audit-suite-lite-<version>.jar` (o `audit-suite-pro-<version>.jar`).
2. Coloca el JAR en la carpeta `plugins/` de tu servidor.
3. Inicia el servidor una vez. Audit Suite genera:
   - `plugins/AuditSuiteLite/config.yml` (o `AuditSuitePro/config.yml`)
   - `secrets.key` (clave HMAC de 256 bits — **nunca** la elimines ni la compartas; en un clúster debe ser idéntica en todos los nodos)
   - `state.meta` (archivo de concesión de tiempo monótono)
   - Base de datos H2 local (por defecto) y directorio `wal/`
4. Verifica en la consola con `/audit status`.
