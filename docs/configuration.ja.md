# 設定

`config.yml` の主なキー：`mode`（既定値 `OBSERVE_ONLY`）、`cluster-id`、`node-id`、`node-numeric-id`（`0..1023`）、`database.type`（`h2`, `postgresql`, `mariadb`）、`database.jdbc-url`、`database.username`、`database.password`。

- **スタック不可アイテム：** Lore・DisplayName・`CustomModelData` を変更せず、`auditsuite:fp` に 25 バイトの `HMAC-SHA256` 署名を付与します。
- **スタック可能アイテム：** PDC データは一切付与しません（`ItemStack.isSimilar()` を 100% 維持）。
