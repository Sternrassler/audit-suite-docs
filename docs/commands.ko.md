# 명령어 및 권한

## 명령어

| 명령어 | 에디션 | 지원 버전 | 설명 |
|---|---|---|---|
| `/audit status` | Lite & Pro | `v0.1.0` | 플러그인 버전, 활성 모드, 노드 ID, 문서 URL을 표시합니다. |
| `/audit debug` | Lite & Pro | `v0.1.0` | 지원 문의를 위해 시크릿과 IP가 마스킹된 진단 덤프를 출력합니다. |
| `/audit alerts [limit]` | Lite & Pro | `v0.1.1` | 최근 이상 징후를 채팅 또는 콘솔에 표시합니다(기본 `10`, 최대 `50`). |
| `/audit reload` | Lite & Pro | `v0.1.1` | 서버 재시작 없이 `config.yml`을 원자적으로 다시 불러옵니다. |
| `/audit help` | Lite & Pro | `v0.1.1` | 사용 가능한 모든 `/audit` 하위 명령어를 표시합니다. |
| `/audit list` | Pro | `v0.1.1` | 열린 격리 항목(ID, 대상, 시간, 사유)을 나열합니다. |
| `/audit restore <id>` | Pro | `v0.1.1` | 격리된 아이템 또는 인벤토리를 소유자에게 복구합니다. |
| `/audit trace <player|id>` | Pro | `v0.1.1` | 플레이어 또는 ID의 포렌식 이벤트 체인을 표시합니다. |
| `/audit mode <mode>` | Pro | `v0.1.1` | 실행 중 동작 모드(`OBSERVE_ONLY` 또는 `SOFT_QUARANTINE`)를 전환합니다. |
| `/audit reconcile` | Pro | `v0.1.1` | 열린 격리 상태를 점검하고 정리합니다. |

## 권한

| 권한 | 에디션 | 지원 버전 | 설명 |
|---|---|---|---|
| `auditsuite.admin` | Lite & Pro | `v0.1.0` | `/audit` 관리 명령어 접근 권한(기본값: OP). |
| `auditsuite.notify` | Lite & Pro | `v0.1.1` | 새 이상 징후 감지 시 속도 제한이 적용된 인게임 알림을 수신합니다. |
