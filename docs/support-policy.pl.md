# Polityka wsparcia

## Polecenia

- `/audit status` — Wyświetla wersję pluginu i aktywny tryb.
- `/audit debug` — Zwraca diagnostykę z listy dozwolonych kluczy. Wszystkie sekrety, URI bazy, webhooki i adresy IP są automatycznie ukrywane (`<REDACTED>` / `<REDACTED_IP>`).

## Zgłoszenia błędów

Każde zgłoszenie błędu **musi** zawierać:
1. Typ i wersję serwera (np. Paper `1.21.11` lub Folia `26.3`)
2. Zanonimizowany wynik `/audit debug`
3. Powiązane linie logu `[ERR-XX]`
