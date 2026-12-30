# Установка

1. Скачайте `audit-suite-lite-<version>.jar` (или `audit-suite-pro-<version>.jar`) и поместите в `plugins/`.
2. Запустите сервер один раз. Будут созданы `config.yml`, `secrets.key` (256-бит HMAC — **не удаляйте**; в кластере должен быть одинаковым на всех узлах), `state.meta`, локальная БД H2 и каталог `wal/`.
3. Проверьте работу командой `/audit status`.
