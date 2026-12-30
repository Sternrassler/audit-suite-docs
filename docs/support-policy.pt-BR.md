# Política de Suporte

## Canais de Suporte

- **Edição Lite (Modrinth / Hangar):** Suporte comunitário via [GitHub Issues](https://github.com/sternrassler/audit-suite-docs/issues) (melhor esforço, sem tempo de resposta garantido).
- **Edição Pro (BuiltByBit):** Suporte direto para compradores verificados via **BuiltByBit Conversations** ou por e-mail em `audit-support@sternrassler.de` (tempo de resposta alvo: 24–48 horas em dias úteis).

## Escopo do Suporte

**Suportado:**
- JARs oficiais de lançamento do Modrinth, Hangar ou BuiltByBit
- Paper e Folia `1.21+`
- Problemas reproduzíveis acompanhados da saída de `/audit debug` e das linhas de log `[ERR-XX]` relevantes

**Não suportado:**
- JARs compilados por conta própria ou modificados
- Software de servidor não suportado (Spigot, CraftBukkit, servidores híbridos) ou forks se o problema não puder ser reproduzido no Paper/Folia padrão
- Conflitos com plugins de terceiros sem uma reprodução mínima
- Cópias Pro não licenciadas ou vazadas

## Reembolsos (Pro)

Bens digitais no BuiltByBit não são reembolsáveis após o download, exceto em caso de defeito técnico verificado e reproduzível em uma versão suportada do Paper/Folia que não possa ser resolvido em prazo razoável.

## Comandos

- `/audit status` — Mostra a versão do plugin e o modo ativo.
- `/audit debug` — Gera um resumo de diagnóstico por lista de permissões. Todos os segredos, URIs de banco de dados, webhooks e endereços IP são automaticamente ocultados (`<REDACTED>` / `<REDACTED_IP>`).

## Relatórios de Bug

Todo relatório de bug **deve** incluir:
1. Tipo e versão do servidor (ex.: Paper `1.21.11` ou Folia `26.3`)
2. A saída anonimizada de `/audit debug`
3. Linhas de log `[ERR-XX]` relevantes
