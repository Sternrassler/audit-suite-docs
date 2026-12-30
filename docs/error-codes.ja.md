# エラーコード

| コード | 領域 | 原因と管理者対応 |
|---|---|---|
| `[ERR-CFG-01]` | Config | YAML 構文エラーまたは必須項目の欠落。`config.yml` を修正して再起動してください。 |
| `[ERR-CFG-02]` | Config | 値の範囲外（例：`retention-days < 1`、不明な `mode`、`node-numeric-id` の競合）。 |
| `[ERR-CFG-03]` | Config | `config.yml` 更新時のスキーマ移行エラー（バックアップ作成済み）。 |
| `[ERR-ENV-01]` | Platform | 非対応プラットフォーム（Mohist/Arclight/CatServer 等）または Lite と Pro の同時導入。 |
| `[ERR-ENV-02]` | Platform | 非対応の Java またはサーバー API バージョン（`< Java 21` または `< Paper 1.21`）。 |
| `[ERR-DB-01]` | Storage | 起動時の DB 接続失敗または書き込み権限不足。JDBC URI と認証情報を確認してください。 |
| `[ERR-DB-02]` | Storage | 実行時のリモート DB 障害/タイムアウト -> サーキットブレーカー `OPEN`、Fail-Open WAL 有効。 |
| `[ERR-DB-03]` | Storage | スプール上限到達（`events` 52 MB / `quarantine` 3 MB / `staff-audit` 1 MB）-> `OBSERVE_DROP_OLDEST` 作動。 |
| `[ERR-DB-04]` | Storage | WAL セグメント末尾の破損フレームをリプレイ時にスキップ（CRC32 不一致）。 |
| `[ERR-MEM-01]` | Runtime | メモリ内 MPSC リングバッファ満杯 -> イベント破棄（Fail-Open、60 秒に 1 回ログ）。 |
| `[ERR-SEC-01]` | Security | `auditsuite:fp` HMAC-SHA256 署名の改ざん・不一致（`ANOMALY_FORGED_TAG`）。`secrets.key` と `cluster-id` を確認。 |
| `[ERR-SEC-02]` | Security | `secrets.key` の読み書き失敗、またはファイル権限が広すぎます。 |
| `[ERR-NET-01]` | Pro/Cluster | Redis 接続切断 -> `clusterStateStale = true`、クロスサーバー隔離を一時停止。 |
