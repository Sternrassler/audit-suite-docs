# Konfiguracja

Klucze `config.yml`: `mode` (domyślnie `OBSERVE_ONLY`), `cluster-id`, `node-id`, `node-numeric-id` (`0..1023`), `database.type` (`h2`, `postgresql`, `mariadb`), `database.jdbc-url`, `database.username`, `database.password`.

- **Przedmioty niestackowalne:** oznaczane 25-bajtowym podpisem `HMAC-SHA256` w `auditsuite:fp` bez zmiany Lore, DisplayName ani `CustomModelData`.
- **Przedmioty stackowalne:** nigdy nie otrzymują tagów PDC (`ItemStack.isSimilar()` pozostaje w 100% nienaruszone).
