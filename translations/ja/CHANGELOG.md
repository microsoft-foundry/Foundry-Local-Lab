# 変更履歴 — Foundry Local Workshop

このワークショップでの重要な変更を以下に記録します。

---

## 未リリース — SDKとワークショップの更新

### 変更
- Python、JavaScript、C# のサンプルとZavaバックエンドを、Python Agent Frameworkコネクターやネイティブオーディオセッションなど、最新のFoundry Local SDK APIに移行しました。
- ワークショップの前提条件をPython 3.11～3.14、Node.js 22以降、.NET 10に更新し、JavaScriptパッケージのエンジン要件もこれに合わせました。
- 英語版のラボガイドとREADMEを更新し、最新のCLIコマンド、モデル機能の検出、SDKのライフサイクル、カスタムモデルの登録を反映しました。
- 現在のSDKバージョンとハードウェアでの検証がまだ必要な、過去の既知の問題を明確にしました。
- 検証レポートを追加し、ガイド付きのSDKおよびエージェント演習を復元しました。
- NPU検証スクリプトを、特定のチェックアウトやハードウェアの説明に依存しないようにしました。
- メインのC# プロジェクトでAgent Framework 1.28.0を採用し、単一エージェントのラボにバージョンを記載しました。
- JavaScript SDKを2.5.0に更新し、チャットと文字起こしにネイティブセッションを使用しました。

### 修正
- 評価サンプル全体で予期しない判定結果を一貫して処理し、デフォルトのスコアを捏造しないようにしました。
- アクセスできないOliveレシピへのリンクを、アクセス可能なOliveドキュメントへのリンクに置き換えました。
- JavaScriptウェブサーバーから共有Zava UIへのパスを修正しました。
- 上流のアンカー変更に伴い、プラットフォーム情報へのリンクを更新しました。
- 新たに生成されたサンプルWAVファイルと、ローカルの環境ファイルの派生ファイルを無視するようにしました。
- 生成されたオーディオファイルが見つからない場合や空の場合はエラーとして報告し、既存のファイルは別途カウントするようにしました。
- Pythonサンプルとキャップストーンのlint検出結果を解消しました。
- Pythonキャップストーンの改訂イベントと最終評価イベントを、適切なNDJSON形式に保つようにしました。
- 無効なキャップストーンエディターの判断を、承認として扱わず拒否するようにしました。
- JavaScriptおよびCの文字起こしサンプルで、RIFFチャンクが拡張または追加されたWAVファイルのPCMオーディオを保持するようにしました。# サンプルの音声ガイドのパート番号、再生時間、生成手順を修正しました。
- サンプルの音声ガイドのパート番号、再生時間、生成手順を修正しました。

---

## 2026-03-11 — パート12・13、Web UI、Whisperの書き換え、WinML/QNNの修正と検証

### 追加
- **パート12：Zava Creative Writer用Web UIの構築** — 新しいラボガイド (`labs/part12-zava-ui.md`) NDJSONストリーミング、ブラウザー `ReadableStream`、ライブエージェントステータスバッジ、リアルタイムの記事テキストストリーミングを扱う演習
- **パート13：ワークショップの完了** — 新しいまとめのラボ (`labs/part13-workshop-complete.md`) 全12パートの振り返り、発展的なアイデア、リソースへのリンクを含む
- **Zava UIフロントエンド:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — 共有の素のHTML/CSS/JSブラウザーインターフェース。3つのバックエンドすべてが使用
- **JavaScript HTTPサーバー:** `zava-creative-writer-local/src/javascript/server.mjs` — ブラウザーベースのアクセス用にオーケストレーターをラップする、新しいExpress形式のHTTPサーバー
- **C# ASP.NET Coreバックエンド:** `zava-creative-writer-local/src/csharp-web/Program.cs` および `ZavaCreativeWriterWeb.csproj` — UIの配信とNDJSONのストリーミングを行う、新しいMinimal APIプロジェクト
- **オーディオサンプルジェネレーター:** `samples/audio/generate_samples.py` — オフラインのTTSスクリプト。 `pyttsx3` を使って、パート9向けのZavaをテーマにしたWAVファイルを生成
- **オーディオサンプル:** `samples/audio/zava-full-project-walkthrough.wav` — 文字起こしのテスト用に、新しい長尺のオーディオサンプル
- **検証スクリプト:** `validate-npu-workaround.ps1` — NPUの/QNN回避策をすべてのC# サンプルで検証する自動PowerShellスクリプト
- **Mermaid図のSVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinMLのクロスプラットフォーム対応:** 3つすべてのC# `.csproj` ファイル (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) で、クロスプラットフォーム対応のために条件付きTFMと相互排他的なパッケージ参照を使用するようになりました。Windowsでは、 `net9.0-windows10.0.26100` TFMと `Microsoft.AI.Foundry.Local.WinML` (QNN EPプラグインを含むスーパーセット)を使用します。Windows以外では、 `net9.0` TFMと `Microsoft.AI.Foundry.Local` (基本SDK)を使用します。Zavaプロジェクトのハードコードされた `win-arm64` RIDは自動検出に置き換えました。また、win-arm64参照が壊れている `Microsoft.ML.OnnxRuntime.Gpu.Linux` からネイティブアセットを除外する、推移的依存関係への回避策を追加しました。以前のtry/catchによるNPU回避策は、7つすべてのC# ファイルから削除しました。

### 変更
- **パート9 (Whisper):** 大幅に書き換えました。JavaScriptでは、手動のONNX Runtime推論の代わりにSDK組み込みの `AudioClient` (`model.createAudioClient()`) を使用するようになりました。アーキテクチャの説明、比較表、パイプライン図を更新し、JS/とC# `AudioClient` のアプローチと、PythonのONNX Runtimeアプローチを比較する内容にしました。
- **パート11:** ナビゲーションリンクを更新し、 (からパート12に移動するようにしました)。ツール呼び出しのフロー図とシーケンス図のSVGも追加しました
- **パート10:** ワークショップの最後で終わらず、パート12を経由するようにナビゲーションを更新しました
- **Python Whisper (`foundry-local-whisper.py`):** オーディオサンプルを追加し、エラー処理を改善しました
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** を使用するように書き換えました `model.createAudioClient()` を使い、 `audioClient.transcribe()` 手動のONNX Runtimeセッションを使用しないようにしました
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** APIと合わせて静的UIファイルも配信するように更新しました
- **Zava C# コンソール (`zava-creative-writer-local/src/csharp/Program.cs`):** NPUの回避策を削除しました (WinMLパッケージで処理されるようになりました)
- **README.md:** コードサンプル表とバックエンドの追加を含むパート12のセクションを追加し、パート13のセクションを追加しました。また、学習目標とプロジェクト構成を更新しました
- **KNOWN-ISSUES.md:** 解決済みの問題を削除しました：問題 #7 (C# SDKのNPUモデルバリアント — WinMLパッケージで処理されるようになりました)。残りの問題を #1–#6件に振り直しました。環境の詳細を.NET SDK 10.0.104に更新しました
- **AGENTS.md:** 新しい `zava-creative-writer-local` 項目を含めるようにプロジェクト構成ツリーを更新 (`ui/`, `csharp-web/`, `server.mjs`)。C# の主要パッケージと条件付きTFMの詳細を更新
- **ラボ/part2-foundry-local-sdk.md:** を更新し、 `.csproj` 条件付きTFM、相互排他的なパッケージ参照、説明を含む完全なクロスプラットフォームパターンを示すようにしました

### 検証済み
- 3つすべてのC# プロジェクト (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) がWindows ARM64で正常にビルドされます
- チャットサンプル (`dotnet run chat`)：モデルが `phi-3.5-mini-instruct-qnn-npu:1` としてWinML経由で読み込まれます/QNN — NPUバリアントがCPUへのフォールバックなしで直接読み込まれます
- エージェントサンプル (`dotnet run agent`)：複数ターンの会話を含めてエンドツーエンドで実行され、終了コードは0です
- Foundry Local CLI v0.8.117と、.NET SDK 9.0.312上のSDK v0.9.0

---

## 2026-03-11 — コードの修正、モデルの整理、Mermaid図、検証

### 修正
- **21個すべてのコードサンプル (Python 7個、JavaScript 7個、C 7個#):** 終了時にクリーンアップを追加 `model.unload()` / `unload_model()` / `model.UnloadAsync()` OGAのメモリリーク警告を解消するため、終了時のクリーンアップを追加しました (既知の問題 #4)
- **csharp/WhisperTranscription.cs:** 不安定な `AppContext.BaseDirectory` 相対パスを、ディレクトリをさかのぼって `FindSamplesDirectory()` を見つける `samples/audio` ための処理に置き換えました (既知の問題 #7)
- **csharp/csharp.csproj:** ハードコードされた `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` を、自動検出によるフォールバックに置き換えました。 `$(NETCoreSdkRuntimeIdentifier)` を使うことで、 `dotnet run` フラグなしで、どのプラットフォームでも動作します `-r` フラグ ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### 変更
- **パート8:** 評価主導の反復ループを、ASCII枠線の図からレンダリング済みSVG画像に変更しました
- **パート10:** コンパイルパイプライン図を、ASCIIの矢印からレンダリング済みSVG画像に変更しました
- **パート11:** ツール呼び出しのフロー図とシーケンス図を、レンダリング済みSVG画像に変更しました
- **パート10:** 「ワークショップの完了」!セクションをパート11に移動しました (最終ラボ)。「次のステップ」リンクに置き換えました
- **KNOWN-ISSUES.md:** CLI v0.8.117を基準に、すべての問題を全面的に再検証しました。解決済みの問題を削除しました：OGAメモリリーク (クリーンアップを追加)、Whisperのパス (FindSamplesDirectory)、HTTP 500を伴う継続的な推論 (は再現できませんでした。 [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice 制限事項 (が `"required"` およびqwen2.5-0.5bでの特定の関数指定とともに動作するようになりました)。JS Whisperの問題を更新しました — 現在、すべてのファイルが空の/バイナリ出力を返します (。v0.9.xでのリグレッションのため、重大度をMajorに引き上げました)。 #4つのC# RIDに自動検出による回避策を適用し、 [#497](https://github.com/microsoft/Foundry-Local/issues/497) リンクを追加しました。未解決の問題は7件です。
- **javascript/foundry-local-whisper.mjs:** クリーンアップ用の変数名を修正しました (`whisperModel` → `model`)

### 検証済み
- Python： `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — クリーンアップを含めて正常に実行
- JavaScript： `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — クリーンアップを含めて正常に実行
- C#: `dotnet build` は警告0件、エラー0件で成功 (net9.0ターゲット)
- Pythonファイル7個すべてが `py_compile` 構文チェックに合格
- JavaScriptファイル7個すべてが `node --check` 構文検証に合格

---

## 2026-03-10 — パート11：ツール呼び出し、SDK APIの拡張、モデル対応範囲

### 追加
- **パート11：ローカルモデルによるツール呼び出し** — 新しいラボガイド (`labs/part11-tool-calling.md`) ツールスキーマ、複数ターンのフロー、複数のツール呼び出し、カスタムツール、ChatClientによるツール呼び出し、 `tool_choice`
- **Pythonサンプル:** `python/foundry-local-tool-calling.py` — 次を使ったツール呼び出し `get_weather`/`get_population` OpenAI SDKによるツール
- **JavaScriptサンプル:** `javascript/foundry-local-tool-calling.mjs` — SDKネイティブの `ChatClient` (`model.createChatClient()`)
- **C# サンプル:** `csharp/ToolCalling.cs` — 次を使ったツール呼び出し `ChatTool.CreateFunctionTool()` OpenAI C# SDKを使った
- **パート2、演習7:** ネイティブの `ChatClient` — `model.createChatClient()` (JS) および `model.GetChatClientAsync()` (C#) をOpenAI SDKの代替として紹介
- **パート2、演習8:** モデルのバリアントとハードウェアの選択 — `selectVariant()`, `variants`、NPUバリアントの表 (7モデル)
- **パート2、演習9:** モデルのアップグレードとカタログの更新 — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **パート2、演習10:** 推論モデル — `phi-4-mini-reasoning` を使った `<think>` タグ解析の例
- **パート3、演習4:** `createChatClient` OpenAI SDKの代替として、ストリーミングコールバックパターンのドキュメントとともに紹介
- **AGENTS.md:** ツール呼び出し、ChatClient、推論モデルのコーディング規約を追加

### 変更
- **パート1:** モデルカタログを拡張 — phi-4-mini-reasoning、gpt-oss-20b、phi-4、qwen2.5-7b、qwen2.5-coder-7b、whisper-large-v3-turboを追加
- **パート2:** APIリファレンス表を拡張 — 次を追加 `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **パート2:** 新しい演習に対応するため、演習7～9を10～13に振り直しました
- **パート3:** 主なポイントの表を更新し、ネイティブのChatClientを追加しました
- **README.md:** コードサンプル表を含むパート11のセクションと学習目標を追加 #11。プロジェクト構成ツリーを更新
- **csharp/Program.cs:** をCLIルーターに追加し、ヘルプテキストを更新 `toolcall` case

---

## 2026-03-09 — SDK v0.9.0への更新、イギリス英語、検証

### 変更
- **すべてのコードサンプル (Python、JavaScript、C#):** Foundry Local SDK v0.9.0 APIに更新 — 不足していた `await catalog.getModel()` (を修正 `await`)し、 `FoundryLocalManager` 初期化パターンを更新し、エンドポイント検出を修正
- **すべてのラボガイド (パート1～10):** イギリス英語に統一 (colour、catalogue、optimisedなど)
- **すべてのラボガイド:** SDK コード例を更新し、v0.9.0 API サーフェスに適合
- **すべてのラボガイド:** API リファレンステーブルと演習コードブロックを更新
- **JavaScript の重大な修正:** 不足していた `await` on `catalog.getModel()` — ... を返していました `Promise` not a `Model` オブジェクトを返し、後続処理でサイレントに失敗していました

### 検証済み
- すべての Python サンプルが Foundry Local サービスに対して正常に実行される
- すべての JavaScript サンプルが正常に実行される (Node.js 18 以降)
- C# プロジェクトは .NET 9.0 でビルド・実行可能 (net8.0 SDK アセンブリとの将来互換性)
- ワークショップ全体で29ファイルを変更・検証

---

## ファイル一覧

| ファイル | 最終更新日 | 説明 |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | モデルカタログを拡張 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | 演習7～10を追加し、API テーブルを拡充 |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | 新規演習4 (ChatClient)、要点を更新 |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + イギリス英語 |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + イギリス英語 |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + イギリス英語 |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + イギリス英語 |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid 図 |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + イギリス英語 |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid 図を追加し、「ワークショップ完了」をパート11に移動 |
| `labs/part11-tool-calling.md` | 2026-03-11 | 新しいラボ、Mermaid 図、「ワークショップ完了」セクション |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | 新規：ツール呼び出しサンプル |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | 新規：ツール呼び出しサンプル |
| `csharp/ToolCalling.cs` | 2026-03-10 | 新規：ツール呼び出しサンプル |
| `csharp/Program.cs` | 2026-03-10 | 追加された `toolcall` CLI コマンド |
| `README.md` | 2026-03-10 | パート11、プロジェクト構成 |
| `AGENTS.md` | 2026-03-10 | ツール呼び出し + ChatClient の規約 |
| `KNOWN-ISSUES.md` | 2026-03-11 | 解決済みの Issue を削除 #7、未解決の Issue は6件 |
| `csharp/csharp.csproj` | 2026-03-11 | クロスプラットフォーム TFM、WinML/ベース SDK の条件付き参照 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | クロスプラットフォーム TFM、RID を自動検出 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | クロスプラットフォーム TFM、RID を自動検出 |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU の try を削除/catch の回避策 |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU の try を削除/catch の回避策 |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU の try を削除/catch の回避策 |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU の try を削除/catch の回避策 |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU の try を削除/catch の回避策 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | クロスプラットフォームの .csproj サンプル |
| `AGENTS.md` | 2026-03-11 | C# パッケージと TFM の詳細を更新 |
| `CHANGELOG.md` | 2026-03-11 | このファイル |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->