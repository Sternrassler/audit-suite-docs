# 설정

기본 `config.yml`:

```yaml
mode: OBSERVE_ONLY
cluster-id: default-cluster
node-id: node-1
node-numeric-id: 1
database:
  type: h2
  jdbc-url: ""
  username: sa
  password: ""
```

## 키 설명

| 키 | 기본값 | 설명 |
|---|---|---|
| `mode` | `OBSERVE_ONLY` | 출고 기본값은 순수 관찰 모드입니다. Pro는 활성 소프트 격리를 지원합니다. |
| `cluster-id` | `default-cluster` | HMAC-SHA256 아이템 서명에 바인딩되는 클러스터 ID. |
| `node-id` | `node-1` | 감사 로그에 표시되는 노드 이름. |
| `node-numeric-id` | `1` | 클러스터 내 서버별 고유 정수 `0..1023` (Snowflake ID용). |
| `database.type` | `h2` | 지원: `h2`, `postgresql`, `mariadb`. |
| `database.jdbc-url` | `""` | 로컬 H2는 비워 두고, PostgreSQL/MariaDB는 전체 JDBC URI 입력. |
| `database.username` | `sa` | 데이터베이스 사용자 이름. |
| `database.password` | `""` | 데이터베이스 비밀번호. |

## 아이템 전략

- **스택 불가 아이템:** Lore, DisplayName, `CustomModelData` 변경 없이 `auditsuite:fp`에 25바이트 `HMAC-SHA256` 서명을 기록합니다.
- **스택 가능 아이템:** PDC 데이터를 절대 기록하지 않습니다 (`ItemStack.isSimilar()` 100% 유지).
