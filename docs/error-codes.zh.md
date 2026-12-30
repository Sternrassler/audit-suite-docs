# 错误代码

| 代码 | 原因 | 管理员处理方式 |
|---|---|---|
| `[ERR-SEC-01]` | 物品上的 `auditsuite:fp` HMAC-SHA256 签名被伪造或不匹配（`ANOMALY_FORGED_TAG`）。 | 检查物品与玩家记录；确认集群内所有节点使用相同的 `secrets.key` 和 `cluster-id`。 |
| `[ERR-DB-03]` | 数据库写入失败；熔断器已打开，事件写入本地 64 MB CRC32 WAL（写满时触发 `OBSERVE_DROP_OLDEST`）。 | 检查数据库连接与凭据。数据库恢复后 WAL 将自动回放。 |
