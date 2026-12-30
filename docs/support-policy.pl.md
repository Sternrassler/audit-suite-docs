# Polityka Wsparcia

## Kanały Wsparcia

- **Edycja Lite (Modrinth / Hangar):** Wsparcie społecznościowe przez [GitHub Issues](https://github.com/sternrassler/audit-suite-docs/issues) (best-effort, bez gwarantowanego czasu odpowiedzi).
- **Edycja Pro (BuiltByBit):** Bezpośrednie wsparcie dla zweryfikowanych kupujących przez **BuiltByBit Conversations** lub e-mail na adres `audit-support@sternrassler.de` (docelowy czas odpowiedzi: 24–48 godzin w dni robocze).

## Zakres Wsparcia

**Wspierane:**
- Oficjalne pliki JAR z Modrinth, Hangar lub BuiltByBit
- Paper oraz Folia `1.21+`
- Powtarzalne błędy wraz z wynikiem `/audit debug` i odpowiednimi liniami logu `[ERR-XX]`

**Niewspierane:**
- Samodzielnie kompilowane lub zmodyfikowane pliki JAR
- Niewspierane oprogramowanie serwera (Spigot, CraftBukkit, serwery hybrydowe) lub forki, jeśli błędu nie można odtworzyć na czystym Paper/Folia
- Konflikty z zewnętrznymi pluginami bez minimalnej reprodukcji
- Nielicencjonowane lub wykradzione kopie Pro

## Zwroty (Pro)

Produkty cyfrowe na BuiltByBit nie podlegają zwrotowi po pobraniu, z wyjątkiem potwierdzonej, powtarzalnej wady technicznej na wspieranej wersji Paper/Folia, której nie można naprawić w rozsądnym terminie.

## Polecenia

- `/audit status` — Wyświetla wersję pluginu i aktywny tryb.
- `/audit debug` — Generuje podsumowanie diagnostyczne oparte na liście dozwolonych. Wszystkie sekrety, URI baz danych, webhooki i adresy IP są automatycznie ukrywane (`<REDACTED>` / `<REDACTED_IP>`).

## Zgłoszenia Błędów

Każde zgłoszenie błędu **musi** zawierać:
1. Typ i wersję serwera (np. Paper `1.21.11` lub Folia `26.3`)
2. Zanonimizowany wynik `/audit debug`
3. Odpowiednie linie logu `[ERR-XX]`
