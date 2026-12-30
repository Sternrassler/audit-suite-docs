# Audit Suite Documentation

**Audit Suite** is a forensic anti-dupe and economy audit plugin for **Paper** and **Folia** (`1.21+` to `26.x`, Java 21+), built with zero NMS, zero telemetry, and 100% offline capability.

## Editions

- **Lite Edition** (Modrinth / Hangar, free): `OBSERVE_ONLY` mode, HMAC-SHA256 PDC fingerprinting (`auditsuite:fp`) for unstackable items, stackable flow/balance invariance, local H2 / PostgreSQL / MariaDB persistence, and 64 MB fail-open WAL spool.
- **Pro Edition** (BuiltByBit, commercial): Adds reversible Soft-Quarantine (`/audit restore`), container freeze (`FREEZE_HIGH_VALUE_CONTAINERS`), Redis cross-server presence triangulation, and Discord webhook alerts.

## Quick Links

- [Installation](installation.md)
- [Configuration](configuration.md)
- [Error Codes](error-codes.md)
- [Support Policy](support-policy.md)
