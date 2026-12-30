# Документация Audit Suite

**Audit Suite** — это форензик-плагин для защиты от дюпов и аудита экономики для **Paper** и **Folia** (`1.21+` до `26.x`, Java 21+), без NMS, без телеметрии и со 100% автономной работой.

## Редакции

- **Lite Edition** (Modrinth / Hangar, бесплатно): режим `OBSERVE_ONLY`, HMAC-SHA256 PDC-фингерпринтинг (`auditsuite:fp`) для нестакаемых предметов, инвариантность потоков и баланса для стакаемых предметов, локальная БД H2 / PostgreSQL / MariaDB и 64 МБ Fail-Open WAL-спул.
- **Pro Edition** (BuiltByBit, коммерческая): добавляет обратимый Soft-Quarantine (`/audit restore`), заморозку контейнеров (`FREEZE_HIGH_VALUE_CONTAINERS`), кросс-серверную триангуляцию через Redis и оповещения в Discord-вебхуки.

## Быстрые ссылки

- [Установка](installation.md)
- [Конфигурация](configuration.md)
- [Коды ошибок](error-codes.md)
- [Политика поддержки](support-policy.md)
