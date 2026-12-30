# Коды ошибок

| Код | Модуль | Причина и действие администратора |
|---|---|---|
| `[ERR-CFG-01]` | Config | Некорректный синтаксис YAML или отсутствует обязательное поле. Исправьте `config.yml` и перезапустите сервер. |
| `[ERR-CFG-02]` | Config | Недопустимое значение (напр., `retention-days < 1`, неизвестный `mode` или конфликт `node-numeric-id`). |
| `[ERR-CFG-03]` | Config | Ошибка миграции схемы при обновлении `config.yml` (создана резервная копия). |
| `[ERR-ENV-01]` | Platform | Неподдерживаемая платформа (гибрид Mohist/Arclight/CatServer) или одновременно установлены Lite и Pro. |
| `[ERR-ENV-02]` | Platform | Неподдерживаемая версия Java или API сервера (`< Java 21` или `< Paper 1.21`). |
| `[ERR-DB-01]` | Storage | Ошибка подключения к БД при запуске или нет прав на запись. Проверьте JDBC URI и учётные данные. |
| `[ERR-DB-02]` | Storage | Сбой/таймаут удалённой БД -> Circuit Breaker `OPEN`, активен Fail-Open WAL-спул. |
| `[ERR-DB-03]` | Storage | Квота спула заполнена (`events` 52 МБ / `quarantine` 3 МБ / `staff-audit` 1 МБ) -> политика `OBSERVE_DROP_OLDEST`. |
| `[ERR-DB-04]` | Storage | Повреждённый фрейм в конце сегмента WAL пропущен при воспроизведении (несовпадение CRC32). |
| `[ERR-MEM-01]` | Runtime | Кольцевой буфер MPSC переполнен -> событие отброшено (Fail-Open, не чаще 1×/60 с). |
| `[ERR-SEC-01]` | Security | Поддельная или неверная подпись `auditsuite:fp` (`ANOMALY_FORGED_TAG`). Проверьте `secrets.key` и `cluster-id`. |
| `[ERR-SEC-02]` | Security | Не удалось загрузить/сохранить `secrets.key` или слишком широкие права доступа к файлу. |
| `[ERR-NET-01]` | Pro/Cluster | Соединение с Redis прервано -> `clusterStateStale = true`, кросс-серверный карантин приостановлен. |
