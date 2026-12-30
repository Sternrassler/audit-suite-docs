# 配置说明

默认 `config.yml`：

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

## 配置项

| 配置项 | 默认值 | 说明 |
|---|---|---|
| `mode` | `OBSERVE_ONLY` | 出厂默认仅观察记录。Pro 版支持主动软隔离。 |
| `cluster-id` | `default-cluster` | 绑定到 HMAC-SHA256 物品指纹的集群标识。 |
| `node-id` | `node-1` | 日志中显示的可读节点名称。 |
| `node-numeric-id` | `1` | 集群内每台服务器唯一的整数 `0..1023`（用于 Snowflake ID）。 |
| `database.type` | `h2` | 支持：`h2`、`postgresql`、`mariadb`。 |
| `database.jdbc-url` | `""` | 本地 H2 留空即可；PostgreSQL/MariaDB 填写完整 JDBC URI。 |
| `database.username` | `sa` | 数据库用户名。 |
| `database.password` | `""` | 数据库密码。 |

## 物品策略

- **不可堆叠物品：** 在 `auditsuite:fp` 下写入 25 字节 `HMAC-SHA256` 指纹，不修改 Lore、DisplayName 或 `CustomModelData`。
- **可堆叠物品：** 绝不写入 PDC 数据（`ItemStack.isSimilar()` 100% 保持兼容）。
