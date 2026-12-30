# Конфигурация

Основные ключи `config.yml`: `mode` (`OBSERVE_ONLY`), `cluster-id`, `node-id`, `node-numeric-id` (`0..1023`), `database.type` (`h2`, `postgresql`, `mariadb`), `database.jdbc-url`, `database.username`, `database.password`.

- **Нестакаемые предметы:** получают 25-байтный `HMAC-SHA256` тег `auditsuite:fp` без изменения Lore, DisplayName или `CustomModelData`.
- **Стакаемые предметы:** никогда не получают PDC-теги (`ItemStack.isSimilar()` сохраняется на 100%).
