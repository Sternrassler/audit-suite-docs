# Instalação

## Requisitos

- **Servidor:** Paper ou Folia `1.21.11+` (compatível até `26.x`)
- **Java:** Java 21 ou superior
- **Rede:** Não necessária (100% offline, sem `bStats` nem telemetria)

## Passos

1. Baixe `audit-suite-lite-<version>.jar` (ou `audit-suite-pro-<version>.jar`).
2. Coloque o JAR na pasta `plugins/` do servidor.
3. Inicie o servidor uma vez. O Audit Suite gera:
   - `plugins/AuditSuiteLite/config.yml` (ou `AuditSuitePro/config.yml`)
   - `secrets.key` (chave HMAC de 256 bits — **nunca** exclua ou compartilhe; em um cluster, mantenha idêntica em todos os nós)
   - `state.meta` (arquivo de lease de tempo monotônico)
   - Banco H2 local (padrão) e diretório `wal/`
4. Verifique no console com `/audit status`.
