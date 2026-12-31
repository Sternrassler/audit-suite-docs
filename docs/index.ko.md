# Audit Suite 문서

**Audit Suite**는 **Paper** 및 **Folia** (`1.21+` ~ `26.x`, Java 21+)용 포렌식 복사 방지(Anti-Dupe) 및 경제 감사 플러그인입니다. NMS 미사용, 텔레메트리 제로, 100% 오프라인 동작을 지원합니다.

## 에디션

- **Lite Edition** (Modrinth / Hangar, 무료): `OBSERVE_ONLY` 모드, 스택 불가 아이템용 HMAC-SHA256 PDC 핑거프린팅(`auditsuite:fp`), 스택 가능 아이템 흐름/잔액 불변성 검증, 로컬 H2 / PostgreSQL / MariaDB 영속화, 64 MB Fail-Open WAL 스풀.
- **Pro Edition** (BuiltByBit, 상용): 가역적 소프트 격리(`/audit restore`), 컨테이너 동결(`FREEZE_HIGH_VALUE_CONTAINERS`), Redis 크로스 서버 삼각 측량, Discord 웹훅 알림 추가.

## 성능 및 리소스 예산

- **틱 예산:** `500 events/s` 기준 평균 `< 0.25 ms/tick`, P99 `< 1.0 ms/tick` (측정: `0.085 ms` / `0.59 ms`).
- **힙 예산:** 최대 부하 시 `<= 64 MB` (측정 증가분: `16.3 MB`).
- **종료 드레인:** Paper 및 Folia `1.21.11` / `26.3` 오프라인 환경에서 `<= 3.0 s` (측정: `0.6–0.85 s`).

## 빠른 링크

- [설치](installation.md)
- [설정](configuration.md)
- [명령어 및 권한](commands.md)
- [오류 코드](error-codes.md)
- [지원 정책](support-policy.md)
