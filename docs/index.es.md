# Documentación de Audit Suite

**Audit Suite** es un plugin forense anti-dupe y de auditoría económica para **Paper** y **Folia** (`1.21+` a `26.x`, Java 21+), sin NMS, sin telemetría y 100 % funcional sin conexión.

## Ediciones

- **Lite Edition** (Modrinth / Hangar, gratuita): modo `OBSERVE_ONLY`, huella PDC HMAC-SHA256 (`auditsuite:fp`) para ítems no apilables, invariancia de flujo y saldo para apilables, persistencia local H2 / PostgreSQL / MariaDB y spool WAL Fail-Open de 64 MB.
- **Pro Edition** (BuiltByBit, comercial): añade cuarentena suave reversible (`/audit restore`), congelación de contenedores (`FREEZE_HIGH_VALUE_CONTAINERS`), triangulación cross-server vía Redis y alertas por webhook de Discord.

## Rendimiento y presupuesto de recursos

- **Presupuesto de tick:** `< 0,25 ms/tick` media, `< 1,0 ms/tick` P99 a `500 eventos/s` (medido: `0,085 ms` / `0,59 ms`).
- **Presupuesto de heap:** `<= 64 MB` bajo carga máxima (medido: `16,3 MB` delta).
- **Drenaje al apagar:** `<= 3,0 s` sin conexión en Paper y Folia `1.21.11` / `26.3` (medido: `0,6–0,85 s`).

## Enlaces rápidos

- [Instalación](installation.md)
- [Configuración](configuration.md)
- [Comandos y permisos](commands.md)
- [Códigos de error](error-codes.md)
- [Política de soporte](support-policy.md)
