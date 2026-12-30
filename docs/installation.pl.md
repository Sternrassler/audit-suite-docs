# Instalacja

## Wymagania

- **Serwer:** Paper lub Folia `1.21.11+` (kompatybilność w przód do `26.x`)
- **Java:** Java 21 lub nowsza
- **Sieć:** Niewymagana (100% offline, brak `bStats` i telemetrii)

## Kroki

1. Pobierz `audit-suite-lite-<version>.jar` (lub `audit-suite-pro-<version>.jar`).
2. Umieść plik JAR w katalogu `plugins/` serwera.
3. Uruchom serwer raz. Audit Suite wygeneruje:
   - `plugins/AuditSuiteLite/config.yml` (lub `AuditSuitePro/config.yml`)
   - `secrets.key` (256-bitowy klucz HMAC — **nigdy** nie usuwaj ani nie udostępniaj; w klastrze musi być identyczny na wszystkich węzłach)
   - `state.meta` (plik monotonicznej dzierżawy czasu)
   - Lokalną bazę H2 (domyślnie) i katalog `wal/`
4. Zweryfikuj w konsoli poleceniem `/audit status`.
