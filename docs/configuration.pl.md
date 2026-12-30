# Konfiguracja

Domyślny `config.yml`:

```yaml
mode: OBSERVE_ONLY
cluster-id: default-cluster
node-id: node-1
node-numeric-id: 1
database:
  type: h2
  jdbc-url: ""
  username: sa
  password: ""
```

## Klucze

| Klucz | Domyślnie | Opis |
|---|---|---|
| `mode` | `OBSERVE_ONLY` | Domyślny tryb fabryczny to wyłącznie obserwacja. Pro wspiera aktywną miękką kwarantannę. |
| `cluster-id` | `default-cluster` | Identyfikator klastra powiązany z podpisami HMAC-SHA256. |
| `node-id` | `node-1` | Czytelna nazwa węzła w logach audytu. |
| `node-numeric-id` | `1` | Unikalna liczba całkowita `0..1023` na serwer w klastrze (ID Snowflake). |
| `database.type` | `h2` | Obsługiwane: `h2`, `postgresql`, `mariadb`. |
| `database.jdbc-url` | `""` | Zostaw puste dla lokalnego H2; podaj pełny JDBC URI dla PostgreSQL/MariaDB. |
| `database.username` | `sa` | Nazwa użytkownika bazy danych. |
| `database.password` | `""` | Hasło bazy danych. |

## Strategia przedmiotów

- **Przedmioty niestackowalne:** oznaczane 25-bajtowym podpisem `HMAC-SHA256` w `auditsuite:fp` bez zmiany Lore, DisplayName ani `CustomModelData`.
- **Przedmioty stackowalne:** nigdy nie otrzymują tagów PDC (`ItemStack.isSimilar()` pozostaje w 100% nienaruszone).
