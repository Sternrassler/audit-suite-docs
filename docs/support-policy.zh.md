# 支持政策

## 命令

- `/audit status` — 显示插件版本与当前运行模式。
- `/audit debug` — 输出白名单诊断信息。所有密钥、数据库 URI、Webhook 与 IP 地址均会自动脱敏（`<REDACTED>` / `<REDACTED_IP>`）。

## 提交错误报告

每份错误报告**必须**包含：
1. 服务端类型与版本（例如 Paper `1.21.11` 或 Folia `26.3`）
2. `/audit debug` 的脱敏输出
3. 相关的 `[ERR-XX]` 日志行
