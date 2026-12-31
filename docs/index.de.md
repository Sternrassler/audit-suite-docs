# Audit Suite Dokumentation

**Audit Suite** ist ein forensisches Anti-Dupe- und Economy-Audit-Plugin für **Paper** und **Folia** (`1.21+` bis `26.x`, Java 21+), ohne NMS, ohne Telemetrie und zu 100 % offline lauffähig.

## Editionen

- **Lite-Edition** (Modrinth / Hangar, kostenlos): `OBSERVE_ONLY`-Modus, HMAC-SHA256-PDC-Fingerprinting (`auditsuite:fp`) für Unikate, Fluss-/Bilanz-Invarianz für Stackables, H2 / PostgreSQL / MariaDB und 64-MB-Fail-Open-WAL-Spool.
- **Pro-Edition** (BuiltByBit, kommerziell): Ergänzt reversible Soft-Quarantäne (`/audit restore`), Container-Freeze (`FREEZE_HIGH_VALUE_CONTAINERS`), Redis-Cross-Server-Triangulation und Discord-Webhook-Alerts.

## Performance & Ressourcenbudget

- **Tick-Budget:** `< 0,25 ms/Tick` Schnitt, `< 1,0 ms/Tick` P99 bei `500 Events/s` (gemessen: `0,085 ms` / `0,59 ms`).
- **Heap-Budget:** `<= 64 MB` unter Volllast (gemessen: `16,3 MB` Delta).
- **Shutdown-Drain:** `<= 3,0 s` offline auf Paper & Folia `1.21.11` / `26.3` (gemessen: `0,6–0,85 s`).

## Schnellzugriff

- [Installation](installation.md)
- [Konfiguration](configuration.md)
- [Befehle & Berechtigungen](commands.md)
- [Fehlercodes](error-codes.md)
- [Support-Richtlinie](support-policy.md)
