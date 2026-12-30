# インストール

1. `audit-suite-lite-<version>.jar`（または `audit-suite-pro-<version>.jar`）を `plugins/` に配置します。
2. サーバーを一度起動すると、`config.yml`、`secrets.key`（256-bit HMAC キー — **絶対に**削除・共有しないでください。クラスター内では全ノードで同一にします）、`state.meta`、ローカル H2 DB、`wal/` が生成されます。
3. コンソールで `/audit status` を実行して確認します。
