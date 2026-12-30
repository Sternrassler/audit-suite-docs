# Audit Suite 文档

**Audit Suite** 是一款面向 **Paper** 与 **Folia**（`1.21+` 至 `26.x`，Java 21+）的取证级反刷物品与经济审计插件，零 NMS、零遥测，支持 100% 离线运行。

## 版本

- **Lite Edition**（Modrinth / Hangar，免费）：`OBSERVE_ONLY` 模式、面向不可堆叠物品的 HMAC-SHA256 PDC 指纹（`auditsuite:fp`）、面向可堆叠物品的流量与余额不变量校验、本地 H2 / PostgreSQL / MariaDB 持久化以及 64 MB Fail-Open WAL 缓冲。
- **Pro Edition**（BuiltByBit，商业版）：新增可逆软隔离（`/audit restore`）、容器冻结（`FREEZE_HIGH_VALUE_CONTAINERS`）、基于 Redis 的跨服三角定位以及 Discord Webhook 告警。

## 快速链接

- [安装指南](installation.md)
- [配置说明](configuration.md)
- [错误代码](error-codes.md)
- [支持政策](support-policy.md)
