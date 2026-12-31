# Comandos y permisos

## Comandos

| Comando | Edición | Desde | Descripción |
|---|---|---|---|
| `/audit status` | Lite & Pro | `v0.1.0` | Muestra versión del plugin, modo activo, ID de nodo y URL de documentación. |
| `/audit debug` | Lite & Pro | `v0.1.0` | Genera un volcado de diagnóstico con secretos e IPs redactados. |
| `/audit alerts [limit]` | Lite & Pro | `v0.1.1` | Lista anomalías recientes en chat o consola (por defecto `10`, máx. `50`). |
| `/audit reload` | Lite & Pro | `v0.1.1` | Recarga `config.yml` de forma atómica sin reiniciar el servidor. |
| `/audit help` | Lite & Pro | `v0.1.1` | Muestra todos los subcomandos `/audit` disponibles. |
| `/audit list` | Pro | `v0.1.1` | Lista cuarentenas abiertas con ID, objetivo, hora y motivo. |
| `/audit restore <id>` | Pro | `v0.1.1` | Restaura un ítem o inventario en cuarentena a su propietario. |
| `/audit trace <player|id>` | Pro | `v0.1.1` | Muestra la cadena forense de eventos para un jugador o ID. |
| `/audit mode <mode>` | Pro | `v0.1.1` | Cambia el modo activo (`OBSERVE_ONLY` o `SOFT_QUARANTINE`) en ejecución. |
| `/audit reconcile` | Pro | `v0.1.1` | Reconcilia estados de cuarentena abiertos o pendientes. |

## Permisos

| Permiso | Edición | Desde | Descripción |
|---|---|---|---|
| `auditsuite.admin` | Lite & Pro | `v0.1.0` | Acceso a los comandos de administración `/audit` (por defecto: OP). |
| `auditsuite.notify` | Lite & Pro | `v0.1.1` | Recibe alertas en el juego con límite de frecuencia ante nuevas anomalías. |
