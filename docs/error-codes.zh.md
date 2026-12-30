# 错误代码

| 代码 | 模块 | 原因与管理员处理方式 |
|---|---|---|
| `[ERR-CFG-01]` | Config | YAML 语法无效或缺少必填字段。请检查日志中的行列号并修正 `config.yml` 后重启。 |
| `[ERR-CFG-02]` | Config | 参数值越界（例如 `retention-days < 1`、未知 `mode` 或 `node-numeric-id` 冲突）。 |
| `[ERR-CFG-03]` | Config | 升级 `config.yml` 时发生结构迁移错误（已自动创建备份）。 |
| `[ERR-ENV-01]` | Platform | 不支持的服务端平台（如 Mohist/Arclight/CatServer 混合端）或同时安装了 Lite 与 Pro。 |
| `[ERR-ENV-02]` | Platform | 不支持的 Java 或服务端 API 版本（`< Java 21` 或 `< Paper 1.21`）。 |
| `[ERR-DB-01]` | Storage | 启动时数据库连接失败或缺少写入权限。请检查 JDBC URI 与凭据。 |
| `[ERR-DB-02]` | Storage | 运行时远程数据库故障/超时 -> 熔断器 `OPEN`，Fail-Open WAL 缓冲已激活。 |
| `[ERR-DB-03]` | Storage | WAL 配额已满（`events` 52 MB / `quarantine` 3 MB / `staff-audit` 1 MB）-> 已触发 `OBSERVE_DROP_OLDEST` 保护策略。 |
| `[ERR-DB-04]` | Storage | 回放 WAL 时跳过段尾损坏的数据帧（CRC32 校验不匹配）。 |
| `[ERR-MEM-01]` | Runtime | 内存 MPSC 环形缓冲区已满 -> 事件已丢弃（Fail-Open，每 60 秒最多记录 1 次）。 |
| `[ERR-SEC-01]` | Security | `auditsuite:fp` HMAC-SHA256 签名伪造或不匹配（`ANOMALY_FORGED_TAG`）。请核对 `secrets.key` 与 `cluster-id`。 |
| `[ERR-SEC-02]` | Security | 无法加载/保存 `secrets.key` 或文件权限过宽。 |
| `[ERR-NET-01]` | Pro/Cluster | Redis 连接断开 -> `clusterStateStale = true`，跨服隔离暂停，本地防护继续运行。 |
