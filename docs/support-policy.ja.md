# サポートポリシー

## サポートチャネル

- **Lite 版（Modrinth / Hangar）：** [GitHub Issues](https://github.com/sternrassler/audit-suite-docs/issues) を通じたコミュニティサポート（ベストエフォート、応答時間の保証なし）。
- **Pro 版（BuiltByBit）：** 認証済み購入者向けの **BuiltByBit Conversations** またはメール（`audit-support@sternrassler.de`）による直接サポート（目標応答時間：営業日 24〜48 時間）。

## サポート対象範囲

**サポート対象：**
- Modrinth、Hangar、または BuiltByBit の公式リリース JAR
- Paper および Folia `1.21+`
- `/audit debug` の出力と関連する `[ERR-XX]` ログ行を伴う再現可能な問題

**サポート対象外：**
- 独自ビルドまたは改変された JAR
- 非対応サーバーソフトウェア（Spigot、CraftBukkit、ハイブリッドサーバー）または純正 Paper/Folia で再現しないフォーク
- 最小再現手順のないサードパーティプラグインとの競合
- 無許可または流出した Pro コピー

## 返金ポリシー（Pro）

BuiltByBit のデジタル商品はダウンロード後の返金不可となります。ただし、サポート対象の Paper/Folia バージョン上で確認・再現可能な技術的欠陥があり、合理的な期間内に修正できない場合を除きます。

## コマンド

- `/audit status` — プラグインのバージョンと現在のモードを表示します。
- `/audit debug` — 許可リストに基づく診断サマリーを出力します。すべてのシークレット、データベース URI、Webhook、IP アドレスは自動的にマスクされます（`<REDACTED>` / `<REDACTED_IP>`）。

## バグ報告

すべてのバグ報告には以下を**必ず**含めてください：
1. サーバーの種類とバージョン（例：Paper `1.21.11` または Folia `26.3`）
2. `/audit debug` の匿名化された出力
3. 関連する `[ERR-XX]` ログ行
