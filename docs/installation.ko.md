# 설치

## 요구 사항

- **서버:** Paper 또는 Folia `1.21.11+` (`26.x`까지 상위 호환)
- **Java:** Java 21 이상
- **네트워크:** 불필요 (100% 오프라인, `bStats` 및 외부 통신 없음)

## 단계

1. `audit-suite-lite-<version>.jar` (또는 `audit-suite-pro-<version>.jar`)를 다운로드합니다.
2. 서버의 `plugins/` 디렉터리에 JAR를 넣습니다.
3. 서버를 한 번 시작하면 다음 파일이 자동 생성됩니다:
   - `plugins/AuditSuiteLite/config.yml` (또는 `AuditSuitePro/config.yml`)
   - `secrets.key` (256비트 HMAC 키 — **절대** 삭제하거나 공유하지 마세요. 클러스터 내 모든 노드에서 동일해야 합니다)
   - `state.meta` (단조 시간 리스 파일)
   - 로컬 H2 데이터베이스(기본값) 및 `wal/` 스풀 디렉터리
4. 콘솔에서 `/audit status`로 확인합니다.
