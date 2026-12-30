# Kody błędów

| Kod | Obszar | Przyczyna i działanie administratora |
|---|---|---|
| `[ERR-CFG-01]` | Config | Nieprawidłowa składnia YAML lub brak wymaganego pola. Popraw `config.yml` i zrestartuj serwer. |
| `[ERR-CFG-02]` | Config | Wartość spoza zakresu (np. `retention-days < 1`, nieznany `mode` lub konflikt `node-numeric-id`). |
| `[ERR-CFG-03]` | Config | Błąd migracji schematu podczas aktualizacji `config.yml` (utworzono kopię zapasową). |
| `[ERR-ENV-01]` | Platform | Nieobsługiwana platforma (fork hybrydowy Mohist/Arclight/CatServer) lub Lite i Pro zainstalowane razem. |
| `[ERR-ENV-02]` | Platform | Nieobsługiwana wersja Java lub API serwera (`< Java 21` lub `< Paper 1.21`). |
| `[ERR-DB-01]` | Storage | Błąd połączenia z bazą przy starcie lub brak praw zapisu. Sprawdź JDBC URI i dane logowania. |
| `[ERR-DB-02]` | Storage | Awaria/timeout zdalnej bazy -> Circuit Breaker `OPEN`, aktywny bufor WAL Fail-Open. |
| `[ERR-DB-03]` | Storage | Limit bufora pełny (`events` 52 MB / `quarantine` 3 MB / `staff-audit` 1 MB) -> polityka `OBSERVE_DROP_OLDEST`. |
| `[ERR-DB-04]` | Storage | Uszkodzona ramka na końcu segmentu WAL pominięta przy odtwarzaniu (błąd CRC32). |
| `[ERR-MEM-01]` | Runtime | Bufor pierścieniowy MPSC w pamięci pełny -> zdarzenie odrzucone (Fail-Open, maks. 1×/60 s). |
| `[ERR-SEC-01]` | Security | Sfałszowany lub niezgodny podpis `auditsuite:fp` (`ANOMALY_FORGED_TAG`). Sprawdź `secrets.key` i `cluster-id`. |
| `[ERR-SEC-02]` | Security | Nie udało się wczytać/zapisać `secrets.key` lub uprawnienia pliku są zbyt szerokie. |
| `[ERR-NET-01]` | Pro/Cluster | Utracono połączenie z Redis -> `clusterStateStale = true`, kwarantanna cross-serwerowa wstrzymana. |
