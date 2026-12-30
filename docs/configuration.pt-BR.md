# Configuração

`config.yml` padrão:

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

## Chaves

| Chave | Padrão | Descrição |
|---|---|---|
| `mode` | `OBSERVE_ONLY` | Padrão de fábrica apenas observacional. Pro suporta quarentena suave ativa. |
| `cluster-id` | `default-cluster` | ID do cluster vinculado às assinaturas HMAC-SHA256. |
| `node-id` | `node-1` | Nome legível do nó nos logs. |
| `node-numeric-id` | `1` | Inteiro único `0..1023` por servidor no cluster (IDs Snowflake). |
| `database.type` | `h2` | Suportado: `h2`, `postgresql`, `mariadb`. |
| `database.jdbc-url` | `""` | Vazio para H2 local; URI JDBC completa para PostgreSQL/MariaDB. |
| `database.username` | `sa` | Usuário do banco de dados. |
| `database.password` | `""` | Senha do banco de dados. |

## Estratégia de itens

- **Itens não empilháveis:** Marcados com assinatura `HMAC-SHA256` de 25 bytes em `auditsuite:fp` sem alterar Lore, DisplayName ou `CustomModelData`.
- **Itens empilháveis:** Nunca recebem dados PDC (`ItemStack.isSimilar()` permanece 100% intacto).
