# Dokumentacja Audit Suite

**Audit Suite** to kryminalistyczny plugin anty-dupe i audytu ekonomii dla **Paper** oraz **Folia** (`1.21+` do `26.x`, Java 21+), bez NMS, bez telemetrii i w 100% offline.

## Edycje

- **Lite Edition** (Modrinth / Hangar, darmowa): tryb `OBSERVE_ONLY`, odcisk PDC HMAC-SHA256 (`auditsuite:fp`) dla przedmiotów niestackowalnych, niezmienniczość przepływów/sald dla stackowalnych, lokalna baza H2 / PostgreSQL / MariaDB oraz bufor WAL Fail-Open 64 MB.
- **Pro Edition** (BuiltByBit, komercyjna): dodaje odwracalną miękką kwarantannę (`/audit restore`), zamrażanie kontenerów (`FREEZE_HIGH_VALUE_CONTAINERS`), triangulację cross-serwerową przez Redis i alerty webhook Discord.

## Wydajność i budżet zasobów

- **Budżet ticka:** `< 0,25 ms/tick` średnio, `< 1,0 ms/tick` P99 przy `500 zdarzeń/s` (zmierzono: `0,085 ms` / `0,59 ms`).
- **Budżet sterty (heap):** `<= 64 MB` pod pełnym obciążeniem (zmierzono: `16,3 MB` delta).
- **Zatrzymanie:** `<= 3,0 s` offline na Paper i Folia `1.21.11` / `26.3` (zmierzono: `0,6–0,85 s`).

## Szybkie linki

- [Instalacja](installation.md)
- [Konfiguracja](configuration.md)
- [Komendy i uprawnienia](commands.md)
- [Kody błędów](error-codes.md)
- [Polityka wsparcia](support-policy.md)
