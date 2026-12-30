# Dokumentacja Audit Suite

**Audit Suite** to kryminalistyczny plugin anty-dupe i audytu ekonomii dla **Paper** oraz **Folia** (`1.21+` do `26.x`, Java 21+), bez NMS, bez telemetrii i w 100% offline.

## Edycje

- **Lite Edition** (Modrinth / Hangar, darmowa): tryb `OBSERVE_ONLY`, odcisk PDC HMAC-SHA256 (`auditsuite:fp`) dla przedmiotów niestackowalnych, niezmienniczość przepływów/sald dla stackowalnych, lokalna baza H2 / PostgreSQL / MariaDB oraz bufor WAL Fail-Open 64 MB.
- **Pro Edition** (BuiltByBit, komercyjna): dodaje odwracalną miękką kwarantannę (`/audit restore`), zamrażanie kontenerów (`FREEZE_HIGH_VALUE_CONTAINERS`), triangulację cross-serwerową przez Redis i alerty webhook Discord.

## Szybkie linki

- [Instalacja](installation.md)
- [Konfiguracja](configuration.md)
- [Kody błędów](error-codes.md)
- [Polityka wsparcia](support-policy.md)
