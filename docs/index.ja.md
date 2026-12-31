# Audit Suite ドキュメント

**Audit Suite** は **Paper** および **Folia**（`1.21+` ～ `26.x`、Java 21+）向けのフォレンジック・重複対策（Anti-Dupe）および経済監査プラグインです。NMS 不使用・テレメトリ完全ゼロ・100% オフラインで動作します。

## エディション

- **Lite Edition**（Modrinth / Hangar、無料）：`OBSERVE_ONLY` モード、スタック不可アイテム向け HMAC-SHA256 PDC フィンガープリント（`auditsuite:fp`）、スタック可能アイテムのフロー/残高不変性検証、ローカル H2 / PostgreSQL / MariaDB 永続化、64 MB Fail-Open WAL スプール。
- **Pro Edition**（BuiltByBit、商用）：可逆的ソフト隔離（`/audit restore`）、コンテナ凍結（`FREEZE_HIGH_VALUE_CONTAINERS`）、Redis クロスサーバー・トライアンギュレーション、Discord Webhook アラートを追加。

## パフォーマンスとリソース予算

- **Tick 予算:** `500 events/s` 時に平均 `< 0.25 ms/tick`、P99 `< 1.0 ms/tick`（実測: `0.085 ms` / `0.59 ms`）。
- **ヒープ予算:** 最大負荷時 `<= 64 MB`（実測増加分: `16.3 MB`）。
- **シャットダウン排出:** Paper / Folia `1.21.11` & `26.3` オフライン環境で `<= 3.0 s`（実測: `0.6–0.85 s`）。

## クイックリンク

- [インストール](installation.md)
- [設定](configuration.md)
- [コマンドと権限](commands.md)
- [エラーコード](error-codes.md)
- [サポートポリシー](support-policy.md)
