# Конфигурация

`config.yml` по умолчанию:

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

## Ключи

| Ключ | По умолчанию | Описание |
|---|---|---|
| `mode` | `OBSERVE_ONLY` | Заводской режим — только наблюдение. Pro поддерживает активный Soft-Quarantine. |
| `cluster-id` | `default-cluster` | Идентификатор кластера, привязанный к отпечаткам HMAC-SHA256. |
| `node-id` | `node-1` | Читаемое имя узла в логах аудита. |
| `node-numeric-id` | `1` | Уникальное целое число `0..1023` для каждого сервера в кластере (Snowflake ID). |
| `database.type` | `h2` | Поддерживаются: `h2`, `postgresql`, `mariadb`. |
| `database.jdbc-url` | `""` | Оставьте пустым для локальной H2; укажите полный JDBC URI для PostgreSQL/MariaDB. |
| `database.username` | `sa` | Имя пользователя БД. |
| `database.password` | `""` | Пароль БД. |

## Стратегия предметов

- **Нестакаемые предметы:** помечаются 25-байтным отпечатком `HMAC-SHA256` в `auditsuite:fp` без изменения Lore, DisplayName или `CustomModelData`.
- **Стакаемые предметы:** никогда не получают PDC-данные (`ItemStack.isSimilar()` сохраняется на 100%).
