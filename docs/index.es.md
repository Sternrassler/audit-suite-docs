# Documentación de Audit Suite

**Audit Suite** es un plugin forense anti-dupe y de auditoría económica para **Paper** y **Folia** (`1.21+` a `26.x`, Java 21+), sin NMS, sin telemetría y 100 % funcional sin conexión.

## Ediciones

- **Lite Edition** (Modrinth / Hangar, gratuita): modo `OBSERVE_ONLY`, huella PDC HMAC-SHA256 (`auditsuite:fp`) para ítems no apilables, invariancia de flujo y saldo para apilables, persistencia local H2 / PostgreSQL / MariaDB y spool WAL Fail-Open de 64 MB.
- **Pro Edition** (BuiltByBit, comercial): añade cuarentena suave reversible (`/audit restore`), congelación de contenedores (`FREEZE_HIGH_VALUE_CONTAINERS`), triangulación cross-server vía Redis y alertas por webhook de Discord.

## Enlaces rápidos

- [Instalación](installation.md)
- [Configuración](configuration.md)
- [Códigos de error](error-codes.md)
- [Política de soporte](support-policy.md)
