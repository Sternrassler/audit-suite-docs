# Códigos de erro

| Código | Causa | Ação do administrador |
|---|---|---|
| `[ERR-SEC-01]` | Assinatura `auditsuite:fp` HMAC-SHA256 forjada ou incompatível (`ANOMALY_FORGED_TAG`). | Inspecione o item e o histórico do jogador; confirme que todos os nós compartilham o mesmo `secrets.key` e `cluster-id`. |
| `[ERR-DB-03]` | Falha de escrita no banco; Circuit Breaker aberto e eventos gravados no WAL CRC32 local de 64 MB (`OBSERVE_DROP_OLDEST` se lotar). | Verifique conectividade/credenciais do banco. Após recuperação, o WAL é reprocessado automaticamente. |
