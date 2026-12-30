# 지원 정책

## 지원 채널

- **Lite 에디션 (Modrinth / Hangar):** [GitHub Issues](https://github.com/sternrassler/audit-suite-docs/issues)를 통한 커뮤니티 지원 (최선 노력, 응답 시간 보장 없음).
- **Pro 에디션 (BuiltByBit):** 인증된 구매자를 위한 **BuiltByBit Conversations** 또는 이메일(`audit-support@sternrassler.de`) 직접 지원 (목표 응답 시간: 영업일 기준 24–48시간).

## 지원 범위

**지원됨:**
- Modrinth, Hangar 또는 BuiltByBit의 공식 릴리스 JAR
- Paper 및 Folia `1.21+`
- `/audit debug` 출력 및 관련 `[ERR-XX]` 로그 라인이 포함된 재현 가능한 문제

**지원되지 않음:**
- 자체 컴파일되었거나 수정된 JAR
- 지원되지 않는 서버 소프트웨어(Spigot, CraftBukkit, 하이브리드 서버) 또는 순정 Paper/Folia에서 재현되지 않는 포크
- 최소 재현 단계가 없는 타사 플러그인 충돌
- 라이선스가 없거나 유출된 Pro 사본

## 환불 정책 (Pro)

BuiltByBit의 디지털 상품은 다운로드 후 환불이 불가능합니다. 단, 지원되는 Paper/Folia 버전에서 확인되고 재현 가능한 기술적 결함이 합리적인 기간 내에 해결되지 않는 경우는 예외입니다.

## 명령어

- `/audit status` — 플러그인 버전과 활성 모드를 표시합니다.
- `/audit debug` — 허용 목록 기반 진단 요약을 출력합니다. 모든 시크릿, 데이터베이스 URI, 웹훅, IP 주소는 자동으로 마스킹됩니다(`<REDACTED>` / `<REDACTED_IP>`).

## 버그 리포트

모든 버그 리포트에는 다음이 **반드시** 포함되어야 합니다:
1. 서버 유형 및 버전 (예: Paper `1.21.11` 또는 Folia `26.3`)
2. 익명화된 `/audit debug` 출력
3. 관련 `[ERR-XX]` 로그 라인
