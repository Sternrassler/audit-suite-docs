# 設定

デフォルトの `config.yml`：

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

## 設定キー

| キー | デフォルト | 説明 |
|---|---|---|
| `mode` | `OBSERVE_ONLY` | 初期設定は完全な監視専用です。Pro 版はアクティブなソフト隔離に対応します。 |
| `cluster-id` | `default-cluster` | HMAC-SHA256 アイテム署名に紐づくクラスター識別子。 |
| `node-id` | `node-1` | 監査ログに表示されるノード名。 |
| `node-numeric-id` | `1` | クラスター内のサーバーごとに一意の整数 `0..1023`（Snowflake ID 用）。 |
| `database.type` | `h2` | 対応：`h2`、`postgresql`、`mariadb`。 |
| `database.jdbc-url` | `""` | ローカル H2 の場合は空欄、PostgreSQL/MariaDB は完全な JDBC URI を指定。 |
| `database.username` | `sa` | データベースユーザー名。 |
| `database.password` | `""` | データベースパスワード。 |

## アイテム戦略

- **スタック不可アイテム：** Lore・DisplayName・`CustomModelData` を変更せず、`auditsuite:fp` に 25 バイトの `HMAC-SHA256` 署名を付与します。
- **スタック可能アイテム：** PDC データは一切付与しません（`ItemStack.isSimilar()` を 100% 維持）。
