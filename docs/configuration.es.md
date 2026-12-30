# Configuración

`config.yml` por defecto:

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

## Claves

| Clave | Por defecto | Descripción |
|---|---|---|
| `mode` | `OBSERVE_ONLY` | Por defecto solo observa. Pro soporta cuarentena suave activa. |
| `cluster-id` | `default-cluster` | ID de clúster vinculada a las huellas HMAC-SHA256. |
| `node-id` | `node-1` | Nombre legible del nodo en los registros. |
| `node-numeric-id` | `1` | Entero único `0..1023` por servidor en el clúster (IDs Snowflake). |
| `database.type` | `h2` | Soportado: `h2`, `postgresql`, `mariadb`. |
| `database.jdbc-url` | `""` | Vacío para H2 local; URI JDBC completa para PostgreSQL/MariaDB. |
| `database.username` | `sa` | Usuario de la base de datos. |
| `database.password` | `""` | Contraseña de la base de datos. |

## Estrategia de ítems

- **Ítems no apilables:** Etiquetados con una huella `HMAC-SHA256` de 25 bytes bajo `auditsuite:fp` sin modificar Lore, DisplayName ni `CustomModelData`.
- **Ítems apilables:** Nunca reciben datos PDC (`ItemStack.isSimilar()` se mantiene al 100 %).
