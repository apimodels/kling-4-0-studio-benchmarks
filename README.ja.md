# Kling 4.0 従量課金シミュレーター＆7大バッチ動画生成パイプライン（2026年最新版）

> **Languages:** [English](./README.md) · **日本語** · [Português (BR)](./README.pt-BR.md) · [简体中文](./README.zh-CN.md)  
> **インタラクティブ料金比較ツール:** **[apimodels.github.io/kling-4-0-studio-benchmarks](https://apimodels.github.io/kling-4-0-studio-benchmarks/)**

月額サブスクリプションの「31日クレジット失効」や公式エンタープライズAPIの「最低 `$500` リソースパック前払い＋AK/SK JWT署名」なしで、**[APIMODELS](https://apimodels.app/ja)** の永続プリペイド残高（初回 `$0.20` 無料体験、最低 `$10` チャージ、失敗タスク `$0.00` 課金）から **Kling 全25モデル**（ブラウザ Playground・Creator MCP `/mcp`・統一 REST API）を利用するためのベンチマーク＆オープンソース連携集です。

## 主要モデルの単価一覧（2026-12-15 検証）

- **`kling-4.5-preview`（NEW）**：480p サンプル **`$0.065/秒`** ・ 1080p 本番＆`draft_task_id` 昇格 **`$0.25/秒`**（単発3〜45秒または `auto`、最大5.2万字絵コンテ脚本、14日以内51秒で1080p昇格、多テイク制作費 64% 削減） -> [Playground](https://apimodels.app/ja/models/kling-4.5-preview) · [バッチ試算ツール](https://apimodels.github.io/kling-4-0-studio-benchmarks/kling-4-5-preview-benchmark.html)
- **`kling-4.0`**：720p **`$0.157/秒`** ・ 1080p **`$0.235/秒`**（始点・中間・終点キーフレーム、`@subject` / `@voice` 固定、公式API単価と同額で `$500` パック不要） -> [Playground](https://apimodels.app/ja/models/kling-4.0)
- **`kling-4.0-flash`**：720p **`$0.094/秒`**（5秒ショート動画 `$0.47`） -> [Playground](https://apimodels.app/ja/models/kling-4.0-flash)
- **`kling-motion-control` / `kling-3.0-motion-control`**：**`$0.06〜$0.15/秒`**（3〜30秒のダンス・全身＆表情モーション転写） -> [Playground](https://apimodels.app/ja/models/kling-motion-control)
- **`kling-lip-sync`**：**`$0.067 / 5秒`**（顔検出コール `$0`、2〜60秒の高精度リップシンク吹き替え） -> [Playground](https://apimodels.app/ja/models/kling-lip-sync)
- **`kling-avatar`**：Std **`$0.054/秒`** ・ Pro 1080p **`$0.11/秒`**（1枚の立ち絵＋最大300秒／5分の音声から自然なプレゼンター動画を生成） -> [Playground](https://apimodels.app/ja/models/kling-avatar)

## 7つのオープンソース大量動画生成連携

1. **[Open WebUI チーム動画スタジオ](https://github.com/apimodels/openwebui-kling-video)**（[導入ガイド](https://apimodels.app/blog/open-webui-kling-4-0-video-generation-setup)）
2. **[MoneyPrinterTurbo 縦型ショートAI Bロール](https://github.com/apimodels/moneyprinterturbo-kling)**（[本家 PR #1902](https://github.com/harry0703/MoneyPrinterTurbo/pull/1902) ・ [解説記事](https://apimodels.app/blog/moneyprinterturbo-kling-ai-faceless-shorts-pipeline)）
3. **[Toonflow AIショートドラマ60話連続絵コンテ](https://github.com/apimodels/toonflow-kling-provider)**（[解説記事](https://apimodels.app/blog/ai-short-drama-kling-4-0-toonflow-storyboard-guide)）
4. **[Vercel AI SDK v7 + Remotion React UGC広告量産](https://github.com/apimodels/remotion-kling-starter)**（[解説記事](https://apimodels.app/blog/vercel-ai-sdk-remotion-kling-4-0-video-pipeline)）
5. **[Activepieces & Dify Shopify商品動画自動化](https://github.com/apimodels/activepieces-piece-kling)**（[解説記事](https://apimodels.app/blog/automate-shopify-product-videos-kling-activepieces-dify)）
6. **[SillyTavern 喋る動画キャラクター拡張機能](https://github.com/apimodels/SillyTavern-Kling-Avatar)**（[解説記事](https://apimodels.app/blog/sillytavern-talking-video-avatar-kling-extension-guide)）
7. **[サブスク不要ブラウザスタジオ & Creator MCP (`/mcp`)](https://apimodels.app/blog/use-kling-without-subscription-pay-as-you-go)**（[料金ハブ](https://apimodels.app/access/kling-api-pricing)）
