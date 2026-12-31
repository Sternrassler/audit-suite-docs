# Audit Suite Documentation

**Audit Suite** is a forensic anti-dupe and economy audit plugin for **Paper** and **Folia** (`1.21+` to `26.x`, Java 21+), built with zero NMS, zero telemetry, and 100% offline capability.

## Editions

- **Lite Edition** (Modrinth / Hangar, free): `OBSERVE_ONLY` mode, HMAC-SHA256 PDC fingerprinting (`auditsuite:fp`) for unstackable items, stackable flow/balance invariance, local H2 / PostgreSQL / MariaDB persistence, and 64 MB fail-open WAL spool.
- **Pro Edition** (BuiltByBit, commercial): Adds reversible Soft-Quarantine (`/audit restore`), container freeze (`FREEZE_HIGH_VALUE_CONTAINERS`), Redis cross-server presence triangulation, and Discord webhook alerts.

## Performance & Resource Budget

- **Tick budget:** `< 0.25 ms/tick` mean, `< 1.0 ms/tick` P99 at `500 events/s` (measured: `0.085 ms` / `0.59 ms`).
- **Heap budget:** `<= 64 MB` under full bounded load (measured: `16.3 MB` delta).
- **Shutdown drain:** `<= 3.0 s` offline on Paper & Folia `1.21.11` / `26.3` (measured: `0.6–0.85 s`).

## Quick Links

- [Installation](installation.md)
- [Configuration](configuration.md)
- [Commands & Permissions](commands.md)
- [Error Codes](error-codes.md)
- [Support Policy](support-policy.md)
