# 오류 코드

| 코드 | 원인 | 관리자 조치 |
|---|---|---|
| `[ERR-SEC-01]` | 위조되거나 일치하지 않는 `auditsuite:fp` HMAC-SHA256 서명 (`ANOMALY_FORGED_TAG`). | 아이템 및 플레이어 기록을 확인하고 모든 노드의 `secrets.key`와 `cluster-id`가 동일한지 확인하세요. |
| `[ERR-DB-03]` | DB 쓰기 실패. 서킷 브레이커가 열려 로컬 64 MB CRC32 WAL에 기록 중입니다. | DB 연결 및 자격 증명을 확인하세요. 복구 후 WAL이 자동 재생됩니다. |
