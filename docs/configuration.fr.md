# Configuration

Clés de `config.yml` : `mode` (`OBSERVE_ONLY` par défaut), `cluster-id`, `node-id`, `node-numeric-id` (`0..1023`), `database.type` (`h2`, `postgresql`, `mariadb`), `database.jdbc-url`, `database.username`, `database.password`.

- **Objets non empilables :** marqués avec une empreinte `HMAC-SHA256` de 25 octets sous `auditsuite:fp` sans modifier Lore, DisplayName ou `CustomModelData`.
- **Objets empilables :** jamais marqués en PDC (`ItemStack.isSimilar()` reste intact à 100 %).
