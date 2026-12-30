# インストール

## 要件

- **サーバー：** Paper または Folia `1.21.11+`（`26.x` まで前方互換）
- **Java：** Java 21 以上
- **ネットワーク：** 不要（100% オフライン、`bStats` や外部通信ゼロ）

## 手順

1. `audit-suite-lite-<version>.jar`（または `audit-suite-pro-<version>.jar`）をダウンロードします。
2. サーバーの `plugins/` ディレクトリに JAR を配置します。
3. サーバーを一度起動します。Audit Suite が自動生成するファイル：
   - `plugins/AuditSuiteLite/config.yml`（または `AuditSuitePro/config.yml`）
   - `secrets.key`（256-bit HMAC キー — **絶対に**削除・共有しないでください。クラスター内では全ノードで同一にします）
   - `state.meta`（単調時間リースファイル）
   - ローカル H2 データベース（デフォルト）および `wal/` スプールディレクトリ
4. コンソールで `/audit status` を実行して確認します。
