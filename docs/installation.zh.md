# 安装指南

## 运行要求

- **服务端：** Paper 或 Folia `1.21.11+`（向前兼容至 `26.x`）
- **Java：** Java 21 或更高版本
- **网络：** 无需外网（100% 离线运行，无 `bStats` 或任何遥测）

## 安装步骤

1. 下载 `audit-suite-lite-<version>.jar`（或 `audit-suite-pro-<version>.jar`）。
2. 将 JAR 放入服务端的 `plugins/` 目录。
3. 启动一次服务端，Audit Suite 将自动生成：
   - `plugins/AuditSuiteLite/config.yml`（或 `AuditSuitePro/config.yml`）
   - `secrets.key`（256 位 HMAC 密钥 — **切勿**删除或泄露；多服集群中所有节点必须保持一致）
   - `state.meta`（单调时间租约文件）
   - 本地 H2 数据库（默认）及 `wal/` 缓冲目录
4. 在控制台执行 `/audit status` 验证状态。
