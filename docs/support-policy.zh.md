# 支持政策

## 支持渠道

- **Lite 版（Modrinth / Hangar）：** 通过 [GitHub Issues](https://github.com/sternrassler/audit-suite-docs/issues) 提供社区支持（尽力而为，不保证响应时间）。
- **Pro 版（BuiltByBit）：** 通过 **BuiltByBit Conversations** 或发送电子邮件至 `audit-support@sternrassler.de` 为已验证买家提供直接支持（目标响应时间：工作日 24–48 小时）。

## 支持范围

**支持：**
- 来自 Modrinth、Hangar 或 BuiltByBit 的官方发布 JAR
- Paper 与 Folia `1.21+`
- 附带 `/audit debug` 输出及相关 `[ERR-XX]` 日志行的可复现问题

**不支持：**
- 自行编译或修改的 JAR
- 不受支持的服务端软件（Spigot、CraftBukkit、混合端）或无法在原版 Paper/Folia 上复现的分支端
- 无最小复现步骤的第三方插件冲突
- 未经授权或泄露的 Pro 副本

## 退款政策（Pro）

BuiltByBit 上的数字商品在下载后原则上不予退款，除非在受支持的 Paper/Folia 版本上存在经确认、可复现的技术缺陷，且无法在合理期限内修复。

## 命令

- `/audit status` — 显示插件版本与当前运行模式。
- `/audit debug` — 输出基于白名单的诊断摘要。所有密钥、数据库 URI、Webhook 与 IP 地址都会自动脱敏（`<REDACTED>` / `<REDACTED_IP>`）。

## 错误报告

每份错误报告**必须**包含：
1. 服务端类型与版本（例如 Paper `1.21.11` 或 Folia `26.3`）
2. `/audit debug` 的匿名化输出
3. 相关的 `[ERR-XX]` 日志行
