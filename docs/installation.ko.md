# 설치

1. `audit-suite-lite-<version>.jar` (또는 `audit-suite-pro-<version>.jar`)를 `plugins/` 폴더에 넣습니다.
2. 서버를 한 번 시작하면 `config.yml`, `secrets.key` (256비트 HMAC 키 — **절대** 삭제/공유하지 마세요. 클러스터 내 모든 노드에서 동일해야 합니다), `state.meta`, 로컬 H2 DB, `wal/`이 생성됩니다.
3. 콘솔에서 `/audit status`로 확인합니다.
