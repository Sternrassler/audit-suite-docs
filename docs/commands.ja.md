# コマンドと権限

## コマンド

| コマンド | エディション | 対応バージョン | 説明 |
|---|---|---|---|
| `/audit status` | Lite & Pro | `v0.1.0` | プラグインのバージョン、現在のモード、ノードID、ドキュメントURLを表示します。 |
| `/audit debug` | Lite & Pro | `v0.1.0` | サポート用にシークレットとIPをマスクした診断ダンプを出力します。 |
| `/audit alerts [limit]` | Lite & Pro | `v0.1.1` | 最近の異常をチャットまたはコンソールに表示します（初期値 `10`、最大 `50`）。 |
| `/audit reload` | Lite & Pro | `v0.1.1` | サーバーを再起動せずに `config.yml` をアトミックに再読み込みします。 |
| `/audit help` | Lite & Pro | `v0.1.1` | 利用可能な `/audit` サブコマンド一覧を表示します。 |
| `/audit list` | Pro | `v0.1.1` | 未処理の隔離エントリ（ID・対象・時刻・理由）を一覧表示します。 |
| `/audit restore <id>` | Pro | `v0.1.1` | 隔離されたアイテムまたはインベントリを元の所有者へ復元します。 |
| `/audit trace <player|id>` | Pro | `v0.1.1` | プレイヤーまたはIDのフォレンジックイベント履歴を表示します。 |
| `/audit mode <mode>` | Pro | `v0.1.1` | 実行中に動作モード（`OBSERVE_ONLY` / `SOFT_QUARANTINE`）を切り替えます。 |
| `/audit reconcile` | Pro | `v0.1.1` | 未処理または保留中の隔離状態を整合・整理します。 |

## 権限

| 権限 | エディション | 対応バージョン | 説明 |
|---|---|---|---|
| `auditsuite.admin` | Lite & Pro | `v0.1.0` | `/audit` 管理コマンドへのアクセス権限（デフォルト: OP）。 |
| `auditsuite.notify` | Lite & Pro | `v0.1.1` | 新しい異常検知時にレート制限付きのゲーム内通知を受信します。 |
