# 오류 코드

| 코드 | 영역 | 원인 및 관리자 조치 |
|---|---|---|
| `[ERR-CFG-01]` | Config | 잘못된 YAML 구문 또는 필수 필드 누락. `config.yml`을 수정하고 재시작하세요. |
| `[ERR-CFG-02]` | Config | 허용 범위 초과(예: `retention-days < 1`, 알 수 없는 `mode`, `node-numeric-id` 충돌). |
| `[ERR-CFG-03]` | Config | `config.yml` 업데이트 중 스키마 마이그레이션 오류(백업 생성됨). |
| `[ERR-ENV-01]` | Platform | 지원되지 않는 플랫폼(Mohist/Arclight/CatServer 등) 또는 Lite와 Pro 동시 설치. |
| `[ERR-ENV-02]` | Platform | 지원되지 않는 Java 또는 서버 API 버전(`< Java 21` 또는 `< Paper 1.21`). |
| `[ERR-DB-01]` | Storage | 시작 시 DB 연결 실패 또는 쓰기 권한 부족. JDBC URI 및 자격 증명을 확인하세요. |
| `[ERR-DB-02]` | Storage | 런타임 원격 DB 장애/타임아웃 -> 서킷 브레이커 `OPEN`, Fail-Open WAL 활성. |
| `[ERR-DB-03]` | Storage | 스풀 할당량 초과(`events` 52 MB / `quarantine` 3 MB / `staff-audit` 1 MB) -> `OBSERVE_DROP_OLDEST` 활성. |
| `[ERR-DB-04]` | Storage | 재생 중 WAL 세그먼트 끝의 손상된 프레임 건너뜀(CRC32 불일치). |
| `[ERR-MEM-01]` | Runtime | 인메모리 MPSC 링 버퍼 가득 참 -> 이벤트 폐기(Fail-Open, 60초당 1회 로그). |
| `[ERR-SEC-01]` | Security | 위조되거나 일치하지 않는 `auditsuite:fp` 서명(`ANOMALY_FORGED_TAG`). `secrets.key` 및 `cluster-id` 확인. |
| `[ERR-SEC-02]` | Security | `secrets.key` 로드/저장 실패 또는 파일 권한이 너무 넓습니다. |
| `[ERR-NET-01]` | Pro/Cluster | Redis 연결 끊김 -> `clusterStateStale = true`, 크로스 서버 격리 일시 중지. |
