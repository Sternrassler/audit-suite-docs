# Comandos e permissões

## Comandos

| Comando | Edição | Desde | Descrição |
|---|---|---|---|
| `/audit status` | Lite & Pro | `v0.1.0` | Exibe versão do plugin, modo ativo, ID do nó e URL da documentação. |
| `/audit debug` | Lite & Pro | `v0.1.0` | Gera um diagnóstico com segredos e IPs ocultados para suporte. |
| `/audit alerts [limit]` | Lite & Pro | `v0.1.1` | Lista anomalias recentes no chat ou console (padrão `10`, máx. `50`). |
| `/audit reload` | Lite & Pro | `v0.1.1` | Recarrega `config.yml` atomicamente sem reiniciar o servidor. |
| `/audit help` | Lite & Pro | `v0.1.1` | Mostra todos os subcomandos `/audit` disponíveis. |
| `/audit list` | Pro | `v0.1.1` | Lista quarentenas abertas com ID, alvo, horário e motivo. |
| `/audit restore <id>` | Pro | `v0.1.1` | Restaura um item ou inventário em quarentena ao proprietário. |
| `/audit trace <player|id>` | Pro | `v0.1.1` | Exibe a cadeia forense de eventos de um jogador ou ID. |
| `/audit mode <mode>` | Pro | `v0.1.1` | Alterna o modo ativo (`OBSERVE_ONLY` ou `SOFT_QUARANTINE`) em execução. |
| `/audit reconcile` | Pro | `v0.1.1` | Verifica e reconcilia estados de quarentena abertos. |

## Permissões

| Permissão | Edição | Desde | Descrição |
|---|---|---|---|
| `auditsuite.admin` | Lite & Pro | `v0.1.0` | Acesso aos comandos administrativos `/audit` (padrão: OP). |
| `auditsuite.notify` | Lite & Pro | `v0.1.1` | Recebe alertas no jogo com limite de taxa ao detectar anomalias. |
