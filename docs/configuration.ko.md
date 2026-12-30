# 설정

`config.yml` 주요 키: `mode` (기본값 `OBSERVE_ONLY`), `cluster-id`, `node-id`, `node-numeric-id` (`0..1023`), `database.type` (`h2`, `postgresql`, `mariadb`), `database.jdbc-url`, `database.username`, `database.password`.

- **스택 불가 아이템:** Lore, DisplayName, `CustomModelData` 변경 없이 `auditsuite:fp`에 25바이트 `HMAC-SHA256` 서명을 기록합니다.
- **스택 가능 아이템:** PDC 데이터를 절대 기록하지 않습니다 (`ItemStack.isSimilar()` 100% 유지).
