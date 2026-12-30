# Kody błędów

| Kod | Przyczyna | Działanie administratora |
|---|---|---|
| `[ERR-SEC-01]` | Sfałszowany lub niezgodny podpis `auditsuite:fp` (`ANOMALY_FORGED_TAG`). | Sprawdź przedmiot i historię gracza; upewnij się, że wszystkie węzły mają ten sam `secrets.key` i `cluster-id`. |
| `[ERR-DB-03]` | Błąd zapisu do bazy danych; Circuit Breaker otwarty, zdarzenia trafiają do lokalnego 64 MB CRC32 WAL. | Sprawdź połączenie i dane logowania bazy. Po odzyskaniu bazy WAL odtworzy się automatycznie. |
