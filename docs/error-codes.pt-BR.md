# Códigos de erro

| Código | Área | Causa e ação do administrador |
|---|---|---|
| `[ERR-CFG-01]` | Config | Sintaxe YAML inválida ou campo obrigatório ausente. Corrija `config.yml` e reinicie. |
| `[ERR-CFG-02]` | Config | Intervalo de valores inválido (ex.: `retention-days < 1`, `mode` desconhecido ou `node-numeric-id` duplicado). |
| `[ERR-CFG-03]` | Config | Erro de migração de esquema ao atualizar `config.yml` (backup criado). |
| `[ERR-ENV-01]` | Plataforma | Plataforma não suportada (fork híbrido como Mohist/Arclight/CatServer) ou Lite e Pro instalados juntos. |
| `[ERR-ENV-02]` | Plataforma | Versão de Java ou API do servidor não suportada (`< Java 21` ou `< Paper 1.21`). |
| `[ERR-DB-01]` | Storage | Falha na conexão com o banco ao iniciar ou sem permissão de escrita. Verifique URI JDBC e credenciais. |
| `[ERR-DB-02]` | Storage | Queda/timeout do banco remoto -> Circuit Breaker `OPEN`, spool WAL Fail-Open ativo. |
| `[ERR-DB-03]` | Storage | Cota do spool cheia (`events` 52 MB / `quarantine` 3 MB / `staff-audit` 1 MB) -> política `OBSERVE_DROP_OLDEST` ativa. |
| `[ERR-DB-04]` | Storage | Frame corrompido no fim de um segmento WAL ignorado no replay (incompatibilidade CRC32). |
| `[ERR-MEM-01]` | Runtime | Ring buffer MPSC em memória cheio -> evento descartado (Fail-Open, máx. 1×/60 s). |
| `[ERR-SEC-01]` | Security | Assinatura `auditsuite:fp` forjada ou incompatível (`ANOMALY_FORGED_TAG`). Verifique `secrets.key` e `cluster-id`. |
| `[ERR-SEC-02]` | Security | Falha ao carregar/salvar `secrets.key` ou permissões de arquivo muito amplas. |
| `[ERR-NET-01]` | Pro/Cluster | Conexão Redis perdida -> `clusterStateStale = true`, quarentena cross-server pausada, proteção local ativa. |
