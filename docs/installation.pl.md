# Instalacja

1. Pobierz `audit-suite-lite-<version>.jar` (lub `audit-suite-pro-<version>.jar`) i umieść w `plugins/`.
2. Uruchom serwer raz, aby wygenerować `config.yml`, `secrets.key` (256-bitowy klucz HMAC — **nigdy** nie usuwaj ani nie udostępniaj; w klastrze musi być identyczny na wszystkich węzłach), `state.meta`, lokalną bazę H2 i katalog `wal/`.
3. Zweryfikuj w konsoli poleceniem `/audit status`.
