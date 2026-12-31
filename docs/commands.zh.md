# 命令与权限

## 命令

| 命令 | 版本 | 起始版本 | 说明 |
|---|---|---|---|
| `/audit status` | Lite & Pro | `v0.1.0` | 显示插件版本、当前模式、节点 ID 与文档地址。 |
| `/audit debug` | Lite & Pro | `v0.1.0` | 输出已脱敏密钥与 IP 的诊断信息用于支持排查。 |
| `/audit alerts [limit]` | Lite & Pro | `v0.1.1` | 在聊天或控制台列出最近的异常记录（默认 `10`，上限 `50`）。 |
| `/audit reload` | Lite & Pro | `v0.1.1` | 无需重启服务器即可原子重载 `config.yml`。 |
| `/audit help` | Lite & Pro | `v0.1.1` | 显示所有可用的 `/audit` 子命令。 |
| `/audit list` | Pro | `v0.1.1` | 列出未处理的软隔离条目（ID、目标、时间、原因）。 |
| `/audit restore <id>` | Pro | `v0.1.1` | 将软隔离中的物品或背包恢复给原持有者。 |
| `/audit trace <player|id>` | Pro | `v0.1.1` | 查看玩家或 ID 的取证事件与交易链。 |
| `/audit mode <mode>` | Pro | `v0.1.1` | 运行时切换模式（`OBSERVE_ONLY` 或 `SOFT_QUARANTINE`）。 |
| `/audit reconcile` | Pro | `v0.1.1` | 核对并清理未完成或挂起的隔离状态。 |

## 权限

| 权限 | 版本 | 起始版本 | 说明 |
|---|---|---|---|
| `auditsuite.admin` | Lite & Pro | `v0.1.0` | 访问 `/audit` 管理命令（默认：OP）。 |
| `auditsuite.notify` | Lite & Pro | `v0.1.1` | 在检测到新异常时接收带速率限制的游戏内告警。 |
