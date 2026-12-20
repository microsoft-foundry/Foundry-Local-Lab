# 検証レポート：SDKとコンテンツの更新

## 対象範囲と概要

このレポートでは、英語ソースのFoundry Localワークショップ、サンプル、デプロイリソースを対象としています。完了したチェックと、検証できなかった領域を記録しています。生成された翻訳は対象外です。

- Python、JavaScript、Cを更新# SDKのサンプルと英語のガイダンスを更新しました。生成された翻訳は編集していません。
- Windows x64では、キャッシュ済みの小型モデルを使用して複数のPythonサンプルを実行しました。デフォルトモデルの評価では、3つのトラックすべてで5ケースのスコアカードを両方完了しました。ツール呼び出し自体は成功しましたが、PythonとJavaScriptの最終的なツール呼び出しの回答は不正確でした。
- 3つすべてのC# プロジェクトは、メインプロジェクトにAgent Framework 1.28.0を選択したうえで、厳格なビルドに合格しました。個別に実行したJavaScriptテストでは、キャッシュ済みモデルを使ってSDK、ツール呼び出し、範囲を限定したZavaパイプラインを検証しました。
- macOS、Windows ARM64/NPU、カスタムモデル変換、デフォルトモデルの完全な網羅、およびZava UIパイプライン全体は未検証です。

## テスト環境

実際の実行テストは、Intel Core Ultra 9 285H搭載のWindows x64、Foundry Local CLI 0.14.0、Python 3.13.14、Python SDK 2.5.0を使用しました。Python Agent Frameworkは `1.0.0b261106`、OpenAI Python SDKは2.54.0でした。インストール済みのワークショップマニフェストでは、幅のあるバージョン範囲が許可されています。ここに記載したのは実際にテストしたバージョンです。

Python SDK 2.3.1のwheel（マニフェストの最小バージョン）には、Whisperサンプルで使用されるaudioのインポートが宣言されています。この静的チェックだけでは、この古いバージョンでサンプルが実行できることは確認できません。

JavaScriptのチェックでは、Node.js 24.24.0とOpenAI JavaScript SDK 4.104.0を使用しました。初回の実行ではFoundry Local JavaScript SDK 1.2.4を使用しました。その後のキャッシュのみを使ったチェックではSDK 2.5.0を使用し、ONNX Runtime 1.32.0とONNX Runtime GenAI 0.20.0はセッション用の一時領域に別途復元しました。C# のビルドチェックには.NET SDK 10.0.405を使用しました。

以前に実施したPythonチャットの実行テストでは、モデルのエイリアスとキャッシュをメモリ内で上書きし、キャッシュ済みの `qwen2.5-0.5b` CPU版を使用しました。サンプルファイルのデフォルト設定は、引き続きドキュメントに記載されたエイリアスです。Whisperのテストが成功した際に使用したのは `whisper-tiny`であり、サンプルのデフォルトである `whisper-medium`ではありません。後日実施したデフォルトモデルでの試行については、以下に記録しています。

C# の実行テストでは、ワークショップのプロジェクトと同じ依存関係を持つメインプロジェクトのセッション限定コピーを使用しました。そのコピーでは、キャッシュ済みの `qwen2.5-0.5b` または `whisper-tiny` CPUモデルを使用し、実行プロバイダーのダウンロードをスキップして、不足しているモデルをダウンロードする代わりに失敗するようにしました。これらのテストでは、デフォルトのエイリアスや変更していない起動設定は検証していません。

そのコピーでは、 `dotnet run --no-build --project <copy> -- <command>` は正常に終了し、 `chat`, `rag`, `agent`, `multi`, `toolcall` および `whisper` (については、 `samples/audio/zava-customer-inquiry.wav` を明示的に渡して)に合格しました。 `eval` コマンドは、6件の結果を出力した後、無効なjudge JSONで停止しました。プロセスが正常終了しても、回答の品質が保証されるわけではありません。

C# のcapstoneコンソールについても、キャッシュ済みの小型モデルを使い、ダウンロードと再試行を無効にし、プロンプトとトークン上限を短縮したセッション限定コピーでテストしました。パイプラインは完了しましたが、記事は途中で切れており、不正確な主張が含まれていました。このコピーはGitチェックアウト外にあったため、SourceLinkメタデータなしでビルドされました。実際のプロジェクトは、それ以前に厳格なビルドに合格しています。

JavaScriptの実行テストでは、個別のコピーと `qwen2.5-0.5b`のローカルコピーを使用しました。capstoneでは、コピー内でデフォルトのエイリアスをCPUモデルに置き換え、キャッシュ済みモデルがすでにあることを必須とし、ダウンロードと再試行を無効にして、プロンプトとトークン上限を短縮しました。Web版のコピーでは、一時的なループバックポートも使用しました。範囲を限定したCLIパイプラインはSDK 2.5.0で再実行しました。これらのテストでは、デフォルトモデルの動作、フィードバックループ全体、または回答品質全体は確認できません。

## インベントリ

インベントリには、追跡対象の英語ソースファイルが含まれています。ここに示すのは対象を絞ったテストであり、包括的なテスト網羅性を示すものではありません。最終コミット日はこのブランチのものです。生成された翻訳と翻訳済み画像は対象外です。

| パス | 種類 | 言語/ランタイム | 依存関係ファイル | テスト | 最終コミット |
|---|---|---|---|---|---|
| `.gitignore` | 設定 | 各種 | — | N/A | 2026-03-10 |
| `AGENTS.md` | ドキュメント | Markdown/テキスト | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | ドキュメント | Markdown/テキスト | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | ドキュメント | Markdown/テキスト | — | N/A | 2026-12-13 |
| `LICENSE` | ドキュメント | Markdown/テキスト | — | N/A | 2026-03-06 |
| `README.md` | ドキュメント | Markdown/テキスト | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | ドキュメント | Markdown/テキスト | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | サンプル | .NET | `csharp/csharp.csproj` | いいえ | 2026-12-13 |
| `csharp/BasicChat.cs` | サンプル | .NET | `csharp/csharp.csproj` | いいえ | 2026-12-13 |
| `csharp/MultiAgent.cs` | サンプル | .NET | `csharp/csharp.csproj` | いいえ | 2026-12-13 |
| `csharp/Program.cs` | サンプル | .NET | `csharp/csharp.csproj` | いいえ | 2026-03-11 |
| `csharp/RagPipeline.cs` | サンプル | .NET | `csharp/csharp.csproj` | いいえ | 2026-12-13 |
| `csharp/SingleAgent.cs` | サンプル | .NET | `csharp/csharp.csproj` | いいえ | 2026-12-13 |
| `csharp/ToolCalling.cs` | サンプル | .NET | `csharp/csharp.csproj` | いいえ | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | サンプル | .NET | `csharp/csharp.csproj` | 対象を絞った | 2026-12-13 |
| `csharp/csharp.csproj` | 設定 | .NET | `csharp/csharp.csproj` | いいえ | 2026-12-13 |
| `images/custom-model-pipeline.svg` | リソース | 画像 | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | リソース | 画像 | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | リソース | 画像 | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | リソース | 画像 | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | リソース | 画像 | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | リソース | 画像 | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | リソース | 画像 | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | リソース | 画像 | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | リソース | 画像 | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | リソース | 画像 | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | リソース | 画像 | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | リソース | 画像 | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | リソース | 画像 | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | リソース | 画像 | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | リソース | 画像 | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | リソース | 画像 | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | リソース | 画像 | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | リソース | 画像 | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | サンプル | Node.js | `javascript/package.json` | 対象を絞った | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | テスト | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | サンプル | Node.js | `javascript/package.json` | いいえ | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | サンプル | Node.js | `javascript/package.json` | いいえ | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | サンプル | Node.js | `javascript/package.json` | 対象を絞った | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | テスト | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | サンプル | Node.js | `javascript/package.json` | 対象を絞った | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | テスト | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | サンプル | Node.js | `javascript/package.json` | いいえ | 2026-12-13 |
| `javascript/foundry-local.mjs` | サンプル | Node.js | `javascript/package.json` | いいえ | 2026-12-13 |
| `javascript/package.json` | 設定 | Node.js | `javascript/package.json` | いいえ | 2026-12-13 |
| `labs/part1-getting-started.md` | ラボ | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | ラボ | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | ラボ | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | ラボ | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | ラボ | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | ラボ | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | ラボ | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | ラボ | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | ラボ | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | ラボ | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | ラボ | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | ラボ | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | ラボ | Markdown | — | N/A | 2026-12-13 |
| `package.json` | 設定 | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | サンプル | Python | `python/requirements.txt` | 対象を絞った | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | サンプル | Python | `python/requirements.txt` | いいえ | 2026-12-13 |
| `python/foundry-local-rag.py` | サンプル | Python | `python/requirements.txt` | いいえ | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | サンプル | Python | `python/requirements.txt` | 対象を絞った | 2026-12-13 |
| `python/foundry-local-whisper.py` | サンプル | Python | `python/requirements.txt` | 対象を絞った | 2026-12-13 |
| `python/foundry-local-with-agf.py` | サンプル | Python | `python/requirements.txt` | いいえ | 2026-12-13 |
| `python/foundry-local.py` | サンプル | Python | `python/requirements.txt` | いいえ | 2026-12-13 |
| `python/requirements.txt` | 設定 | Python | `python/requirements.txt` | いいえ | 2026-12-13 |
| `python/tests/test_audio_generator.py` | テスト | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | テスト | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | テスト | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | テスト | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | テスト | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | テスト | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | リソース | オーディオ/ドキュメント | オーディオのREADMEを参照 | いいえ | 2026-03-11 |
| `samples/audio/generate_samples.py` | スクリプト | Python | オーディオのREADMEを参照 | 重点確認 | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | リソース | オーディオ/ドキュメント | オーディオのREADMEを参照 | いいえ | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | リソース | オーディオ/ドキュメント | オーディオのREADMEを参照 | いいえ | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | リソース | オーディオ/ドキュメント | オーディオのREADMEを参照 | いいえ | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | リソース | オーディオ/ドキュメント | オーディオのREADMEを参照 | いいえ | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | リソース | オーディオ/ドキュメント | オーディオのREADMEを参照 | いいえ | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | リソース | オーディオ/ドキュメント | オーディオのREADMEを参照 | いいえ | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | テスト | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | テスト | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | 設定 | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | テスト | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | スクリプト | PowerShell | — | 重点確認 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | アプリ | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重点確認 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | アプリ | Python | `zava-creative-writer-local/src/api/requirements.txt` | いいえ | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | アプリ | Python | `zava-creative-writer-local/src/api/requirements.txt` | いいえ | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | アプリ | Python | `zava-creative-writer-local/src/api/requirements.txt` | いいえ | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | アプリ | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重点確認 | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | アプリ | Python | `zava-creative-writer-local/src/api/requirements.txt` | いいえ | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | アプリ | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重点確認 | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | アプリ | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重点確認 | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | 設定 | Python | `zava-creative-writer-local/src/api/requirements.txt` | いいえ | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | アプリ | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 重点確認 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 設定 | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | いいえ | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | アプリ | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 重点確認 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 設定 | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | いいえ | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | アプリ | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 重点確認 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | アプリ | Node.js | `zava-creative-writer-local/src/javascript/package.json` | いいえ | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | アプリ | Node.js | `zava-creative-writer-local/src/javascript/package.json` | いいえ | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | 設定 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | いいえ | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | アプリ | Node.js | `zava-creative-writer-local/src/javascript/package.json` | いいえ | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | アプリ | Node.js | `zava-creative-writer-local/src/javascript/package.json` | いいえ | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | アプリ | Node.js | `zava-creative-writer-local/src/javascript/package.json` | いいえ | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | アプリ | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 重点確認 | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | アプリ | Node.js | `zava-creative-writer-local/src/javascript/package.json` | いいえ | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | テスト | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | テスト | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | テスト | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | テスト | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | UI | ブラウザー | — | いいえ | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | UI | ブラウザー | — | いいえ | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | UI | ブラウザー | — | いいえ | 2026-03-11 |

次のものは見つかりませんでした： `.github/` ディレクトリ、リポジトリCIワークフロー、Dependabot設定、CodeQLワークフロー、 `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` または `CONTRIBUTING.md` チェックアウト内にあることを確認できませんでした。リポジトリ設定と組織レベルのセキュリティ機能は確認していません。

## ラボとコードの対応表

| パート | Python | JavaScript | C# |
|---|---|---|---|
| 1：CLI | CLI演習 | CLI演習 | CLI演習 |
| 2～3：SDKとチャット | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4：RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5：単一エージェント | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6：マルチエージェント | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7：Zava総合演習 | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8：評価 | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9：Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10：カスタムモデル | ラボのコマンドとコード内の例 | ラボのコマンドとコード内の例 | ラボのコマンドとコード内の例 |
| 11：ツール呼び出し | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12：Web UI | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13：まとめ | 概要 | 概要 | 概要 |

パート12では、次のファイルを共有しています： `zava-creative-writer-local/ui/`パート9では、 `samples/audio/`を使用します。パート1、10、13には、各言語専用のサンプルファイルはありません。対応するファイルの存在は確認しましたが、すべてのコード例が実行されたことを示すものではありません。

## パートおよびトラック別の結果

| パート | Python | JavaScript | C# |
|---|---|---|---|
| 1：CLI | WindowsでCLIのバージョン、カタログ、モデル情報の各コマンドを確認しました。既定の対話型モデルの実行は再確認していません。 | 同じCLI。 | 同じCLI。 |
| 2～3：SDKとチャット | キャッシュ済みの小型モデルを使い、SDKマネージャー、モデルの読み込み、動的に検出されたエンドポイント、ストリーミングチャットを実行しました。 | SDK 2.5.0のネイティブチャットサンプルをキャッシュのみで実行できるよう複製し、応答をストリーミングしました。この実行では既定のエイリアスをテストしておらず、応答には事実誤認が含まれていました。 | プロバイダーのセットアップ後、既定のチャットサンプルは正常に実行されました。 |
| 4：RAG | キャッシュ済みの小型モデルでサンプルを実行しました。出力品質は体系的に評価していません。 | SDK 2.5.0のサンプルを実行範囲を限定して複製し、キャッシュ済みモデルで実行しましたが、取得したコンテキストにないインストールの詳細が含まれていました。 | プロバイダーのセットアップ後、既定のRAGサンプルが実行されました。根拠付けの品質は体系的に評価していません。 |
| 5～6：エージェント | キャッシュ済みの小型モデルで単一エージェントとマルチエージェントのサンプルを実行しました。Agent Frameworkで完全な応答とストリーミング応答を確認し、2ターンのセッションでは最初のターンで入力した名前が保持されました。 | SDK 2.5.0のサンプルを実行範囲を限定して複製し、キャッシュ済みモデルで単一エージェントとマルチエージェントの呼び出しを完了しました。マルチエージェントの出力は途中で切れていました。 | プロバイダーのセットアップ後、既定の単一エージェントおよびマルチエージェントのサンプルが完了しました。出力品質は体系的に評価していません。 |
| 7：Zava総合演習 | モックを使ったエージェントテストでは、受け入れと2回の修正パスを対象としています。ライブAPIパイプライン全体は実行していません。 | キャッシュ済みモデルを使うCLIの複製版で、SDK 2.5.0により調査、製品検索、執筆、編集を完了しました。既定の設定と修正は試していません。 | キャッシュ済みモデルを使うコンソールの複製版でパイプラインを完了しました。記事は途中で切れ、誤りも含まれていました。既定の設定と修正は未検証です。 |
| 8：評価 | 既定のモデルで、5ケースからなる両方のスコアカードを完了しました。それ以前の小型モデルによる実行では、判定出力が無効だったため、7件の結果の後に停止しました。 | 既定のモデルで、5ケースからなる両方のスコアカードを完了しました。それ以前の実行範囲を限定した小型モデルの実行では、判定出力が無効だったため、1件の結果の後に停止しました。 | プロバイダーのセットアップが成功した後、既定のモデルで5ケースからなる両方のスコアカードを完了しました。それ以前のキャッシュ済みモデルによる実行では、判定出力が無効だったため、6件の結果の後に停止しました。 |
| 9：Whisper | 既定の `whisper-medium` サンプルでは、チャンク分割を使って6つすべてのWAVからテキストが返されましたが、長い文字起こしには抜けがありました。文字起こし全体の正確性は評価していません。 | 既定の `whisper-medium` サンプルでは、チャンク分割を使って6つすべてのWAVからテキストが返されましたが、長い文字起こしには抜けがありました。文字起こし全体の正確性は評価していません。 | CPUを選択した `whisper-medium` 検証用の複製版では、以下の比較にある6つすべてのファイルを文字起こししました。既定のCUDA版は読み込まれましたが、ランタイム依存関係が利用できなかったため、最初のファイルで文字起こしに失敗しました。 |
| 10：カスタムモデル | Qwen3の変換、登録、推論は実行していません。 | カスタムモデルの推論は未実行。 | カスタムモデルの推論は未実行。 |
| 11：ツール呼び出し | キャッシュ済みモデルは `get_weather`を要求しましたが、最終回答では誤ってエラーが発生したと主張しました。 | モックベースのテストでは、ツール結果を含む会話と直接回答を対象としています。SDK 2.5.0を使ったキャッシュ済みモデルの実行では、 `get_weather`を要求しましたが、最終回答では誤ってエラーが発生したと主張しました。 | 検証用の複製版は `get_weather`を要求しましたが、最終回答では誤ってエラーが発生したと主張しました。 |
| 12：Web UI | 既定のFastAPI実行では、Edgeで有効なNDJSONとライターのテキストがストリーミングされましたが、10分以内にエディターへは到達しませんでした。 | 既定のWeb実行では、Edgeで有効なNDJSONとライターのテキストがストリーミングされましたが、10分以内にエディターへは到達しませんでした。 | 既定のWeb実行では、Edgeで有効なNDJSONがストリーミングされ、エディターが要求した修正まで到達しました。次のエディター応答は無効で、UIにはエラーが表示されました。それにもかかわらず、すべてのバッジは `done`のままでした。正常に完了したかは未確認です。 |

パート13および未変更のワークショップ内容の残りは、この重点更新レビューの対象外でした。「未実行」というステータスは合格を意味しません。

### 既定モデルを使った追加確認

これらの確認は、モデルと実行プロバイダーのダウンロードを有効にしたWindows x64環境で実施しました。他のプラットフォームやハードウェアでの結果を示すものではありません。

| 領域 | 確認結果 |
|---|---|
| PythonのチャットとRAG | ドキュメントに記載された `phi-3.5-mini` チャットおよびRAGのサンプルは応答を生成しました。チャット出力をリダイレクトすると、当初はWindowsコンソールのエンコーディングが原因で失敗しました。設定すると、 `PYTHONUTF8=1` チャットは最後まで実行されました。RAG応答の品質は体系的に評価していません。 |
| Pythonのツール呼び出し | 既定の `qwen2.5-0.5b` サンプルは天気ツールを要求しましたが、誤った最終回答を返しました。プロンプトだけを変更したセッション内コピーでは、人口ツールを要求し、880万人を返しました。出力をリダイレクトするにはUTF-8が必要でした。 |
| Pythonのツール呼び出し / Qwen3 | を使用したメモリ内コピーでは、それぞれのプロンプトに対して天気ツールと人口ツールを要求しました。どちらも最初は空の最終回答を返しました。その後、更新版サンプルを使って天気を実行したところ、ツールの結果が表示され、明示的な空回答エラーで終了しました。 `qwen3-0.6b` 」 |
| Pythonのツール呼び出し / Phi-4-mini | を使用したメモリ内コピーは `phi-4-mini` モデルをダウンロードして読み込みましたが、構造化されたツール呼び出しではなく、テキスト形式のJSON関数リクエストを直接の応答として返しました。ツールは実行されませんでした。 |
| PythonエージェントとFastAPI | 最初のデフォルト起動はカタログの転送エラー後に失敗し、選択されたモデルが見つからないと報告しました。これはエイリアスが存在しない証拠ではありません。後のFastAPIでの再試行ではデフォルトモデルが読み込まれ、ヘッドレスEdgeで共有UIが提供されました。記事リクエストはHTTP 200と、有効なNDJSONレコード789件を返しました。ストリーミングされたwriterのテキストも含まれ、researcherとmarketingのバッジは `done`に達しましたが、writerは `running` 、editorは `waiting`のままでした。リクエストは10分以内に完了せず、評価フィードバックループは検証できませんでした。 |
| Python Whisper | 最初のデフォルト `whisper-medium` 実行はカタログの転送エラー後に失敗しました。その後、ガード付きの再試行でモデルをダウンロードし、6つのWAVすべてについてテキストを返して正常終了しました。最長のファイルは9チャンクに分割されましたが、出力ではかなりの箇所が抜けていました。文字起こし全体の精度は評価していません。 |
| Pythonの評価 | メモリ不足のため最初の実行を停止した後、デフォルトの `phi-3.5-mini` CPUモデルをガード付きで実行し、5ケースからなる両方のスコアカードを完了しました。ベースラインの総合スコアは0.95、特化版は0.97でした。モデル判定器は10件すべての回答に5/点を付けました。これらの自動スコアは回答の品質を立証するものではありません。 |
| JavaScriptチャット | デフォルトの `phi-3.5-mini` モデルはダウンロードされ、読み込まれましたが、131,072トークンのコンテキスト用キー・バリューキャッシュの割り当て中にネイティブ生成が失敗しました。出力上限を小さくした再試行では回答が出力されましたが、同時実行中のチェックで利用可能なメモリがほぼ尽きたため、終了を確認する前に停止しました。空きメモリが安全しきい値を下回った際、さらに行ったガード付き再試行も停止しました。この上限設定が解決策になることは検証されていません。 |
| JavaScriptの評価 | デフォルトの `phi-3.5-mini` モデルは5ケースからなる両方のスコアカードを完了しました。ベースラインの総合スコアは0.95、特化版は0.97でした。モデル判定器は10件すべての回答に5/点を付けました。これらの自動スコアは回答の品質を立証するものではありません。 |
| JavaScriptのツール呼び出し | デフォルトの `qwen2.5-0.5b` サンプルは天気ツールを要求し、シミュレートされた結果を表示しましたが、最終回答では誤ってエラーが発生したと述べていました。 |
| JavaScriptのツール呼び出し / Qwen3 | エイリアスのみを `qwen3-0.6b` に変更した分離コピーは天気ツールを要求して結果を表示し、その後、新しい明示的な空回答エラーで終了しました。 |
| JavaScriptのツール呼び出し / Phi-4-mini | エイリアスのみを `phi-4-mini` に変更した分離コピーは、モデルのダウンロードが8分以内に完了しなかったため停止しました。ツール呼び出しはテストしていません。 |
| JavaScript Whisper | デフォルトのサンプルは `openai-whisper-medium-generic-cpu:4`を使用し、6つのWAVすべてについてテキストを返して正常終了しました。最長の録音は9チャンクに分割されました。出力には欠落があり、文字起こし全体の精度は評価していません。 |
| JavaScriptウェブ | デフォルトのバックエンドは当初、カタログの転送エラー後に失敗しました。再試行ではデフォルトのCPUモデルが読み込まれ、ヘッドレスEdgeで共有UIが提供されました。記事リクエストはHTTP 200と、有効なNDJSONレコード724件を返しました。ストリーミングされたwriterのテキストも含まれ、researcherとmarketingのバッジは `done`に達しましたが、writerは `running` 、editorは `waiting`のままでした。リクエストは10分以内に完了せず、評価フィードバックループは検証できませんでした。 |
| C# チャット、RAG、エージェント | SDKがCUDAプロバイダーのダウンロード失敗後にTensorRT RTXモデルを選択したため、最初のチャット設定は失敗しました。プロバイダーの設定が正常に完了した後、変更していない `chat`, `rag`, `agent` と `multi` のコマンドは `phi-3.5-mini-instruct-trtrtx-gpu:2`で完了しました。出力品質は体系的に採点していません。 |
| C# ウェブ | 最初の実行では、CUDAプロバイダーのダウンロード失敗後にTensorRT RTXのバリアントが選択されました。CUDAライブラリが見つからず、モデルの読み込みに失敗しました。その後の再試行でプロバイダーの設定が完了し、ヘッドレスEdgeでUIが提供されました。記事リクエストはHTTP 200と有効なNDJSONレコード3,016件を返しました。editorは改訂を要求し、researchとwritingが再実行されましたが、次のeditorの応答は無効で、4つのバッジがすべて `done`. |
| C# ツール呼び出し | 後の実行では、実行プロバイダーの設定が成功したと報告され、デフォルトの `qwen2.5-0.5b` がダウンロードされましたが、選択されたOpenVINO NPUバリアントは、実験的なONNX Runtime関数が利用できず読み込みに失敗しました。ツール呼び出しにも最終回答にも到達しませんでした。 |
| C# 評価 | 実行プロバイダーの設定が成功したと報告された後、デフォルトの `phi-3.5-mini-instruct-trtrtx-gpu:2` モデルは5ケースからなる両方のスコアカードを完了しました。ベースラインの総合スコアは0.93、特化版は0.94でした。モデル判定器は10件すべての回答に5/点を付けました。これらの自動スコアは回答の品質を立証するものではありません。 |
| C# Whisper | デフォルトの `whisper-medium` ダウンロードと `openai-whisper-medium-cuda-gpu:3` 読み込みはプロバイダーの設定後に成功しました。最初のWAVで文字起こしに失敗し、ランタイムは `nvrtc64_120_0.dll` が見つからないことと、cuDNN Flash Attentionのグラフエラーを報告しました。 |
| Part 10ビルダー | `onnxruntime-genai` 0.20.0がインストールされましたが、 `onnx_ir` が見つからず、ビルダーのヘルプ表示に失敗しました。設定されたパッケージソースからビルダーの前提条件をインストールしようとしたところ、TLSタイムアウトとパッケージの整合性不一致が発生しました。その後の再試行でも整合性チェックに失敗し、回避はしていません。Hugging Faceのモデル設定にはアクセスできましたが、変換、キャッシュ登録、推論は実行していません。 |

### Part 9 長時間音声の追加検証

PythonとJavaScriptの最初のデフォルト実行では、どちらも `zava-full-project-walkthrough.wav` のかなりの箇所が抜けていましたが、最後の文は出力されました。別途、制限付きのPython SDK 2.5.0による検証では、録音の30～60秒区間に同じ `openai-whisper-medium-generic-cpu:4` モデルのバリアントと英語オプションを使用しました。返されたのは `the`だけでした。同じ区間を15秒ずつ2回に分けてリクエストすると、生成器の参照テキストにある文言のより多くの部分が返されました。この単一区間の結果から、信頼できるチャンクサイズを確立することはできませんでした。

後続のA/B実行に先立ち、比較では <strong>順序付き単語再現率</strong> を、 `samples/audio/generate_samples.py`に含まれる参照トークン数で割った、小文字化したASCII英数字の単語トークン列の最長共通部分列として定義しました。大文字小文字と句読点は無視しますが、話し言葉の数字や製品名は正規化しません。これは単語の重複度を測るものであり、意味や事実の正確さを測るものではありません。15秒への変更には、完了した各トラックで6ファイルの重みなし平均が少なくとも0.05改善し、どのファイルも0.02を超えて低下しないことを求めました。これらは実用上のスクリーニング基準であり、統計的な保証ではありません。

Python、JavaScript、C# のサンプルのセッション内コピーは、SDK 2.5.0、英語、 `openai-whisper-medium-generic-cpu:4`を使用し、Windows x64でチェックイン済みの6つのWAVを処理しました。30秒チャンクと15秒チャンクでそれぞれ実行しました。コピーではセッション内のモデルキャッシュを使用し、C# ではCPUバリアントを明示的に選択して、プロバイダーのダウンロードを省略しました。15秒のバッチ実行は最後のファイルまで進みましたが、5分のガードにより停止しました。そのファイルは同じモデルとチャンクサイズを使い、新しいセッションで個別に完了しました。丸め後の再現率スコアは3つのトラックで同一でした。

| 録音 | 30秒 | 15秒 |
|---|---:|---:|
| 顧客からの問い合わせ | 1.000 | 1.000 |
| プロジェクト全体の説明 | 0.717 | 0.752 |
| 製品レビュー | 0.926 | 0.543 |
| プロジェクト計画 | 0.876 | 0.570 |
| サポート通話 | 0.988 | 0.988 |
| ワークショップの準備 | 0.940 | 0.933 |
| <strong>重みなし平均</strong> | **0.908** | **0.798** |

短いチャンクでは長いファイルのスコアは改善しましたが、他の2ファイルでは大幅に低下したため、事前に定めた基準を満たさず、サンプルでは30秒チャンクを維持します。各設定での実行は、単一のCPUバリアントを使った各1回のみであり、C# の最終ファイルは別途実行しました。これらの結果は、一般的な同等性、精度、または欠落の原因を証明するものではありません。完全な文字起こしを録音と照合して確認してください。

### Part 8 再実行比較

追加の未変更デフォルトモデル評価を、上記の完了済み実行と同じデータセット、プロンプトのバリエーション、SDKバージョン、モデルバリアントを用いて、同じWindows x64マシン上で各トラックにつき1回、順次実行しました。PythonとJavaScriptでは `Phi-3.5-mini-instruct-generic-cpu:2`を使用し、C# では `phi-3.5-mini-instruct-trtrtx-gpu:2`を使用しました。3つの再実行はすべて完了しました。

再実行に先立ち、この検証では表示された丸め後スコアについて、総合スコアの絶対差は最大0.05、各ルールスコアは最大0.10、1～5の判定スコアは最大1点という実用上の許容差を定めました。総合スコアのしきい値は5パーセントポイントのスクリーニング基準です。ルールスコアのしきい値は、離散的なキーワードカバレッジの小さな変化を許容し、判定スコアのしきい値は序数尺度で1段階の差を許容します。これらは比較上の選択であり、統計的に確立された境界や品質の保証ではありません。

| トラック | ベースライン総合：初回 → 再実行 | 特化版総合：初回 → 再実行 | ケースごとの比較 |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | 10件すべてのルールスコア、判定スコア、キーワード比率、長さ/、禁止語チェックに変化はありませんでした。 |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | 10件すべてのルールスコア、判定スコア、キーワード比率、長さ/、禁止語チェックに変化はありませんでした。 |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | 10件中7件のルールスコアが変化し、3件はケースごとの許容差0.10を超えました。判定スコアは10件すべて5/のままで、長さチェックにも変化はありませんでした。禁止語チェック1件が不合格から合格に変わりました。 |

C#では、変化したルールスコアは、ベースラインのケース2が0.87 → 1.00、ケース3が0.93 → 0.87、ケース4が0.87 → 1.00、特化版のケース1が1.00 → 0.93、ケース2が1.00 → 0.93、ケース3が0.87 → 0.93、ケース4が0.67 → 0.93でした。禁止語チェックの変化は特化版のケース4で発生しました。総合スコアの変化はすべて0.05の基準内でしたが、C# では集計値が基準内でも、ケース単位のばらつきがルールスコアの基準を超えました。サンプルでは、ケース単位の総合的な合格基準は定めていません。

これは各トラック2回の実行で観察された結果であり、一般的な再現性や事実の正確さを証明するものではありません。表示スコアが同一でも、モデルの応答が同一であるとは限りません。

## チェックと制限事項

| チェック | 結果 |
|---|---|
| `python -m unittest discover -s python/tests -v` | ツール結果の出力と空回答の処理、音声生成器のエラー処理、判定器の解析、長いWAVのチャンク分割、writerストリームのクリーンアップ、オーケストレーターの改訂フレーミングを含む、焦点を絞ったPythonテスト15件に合格しました。 |
| Capstoneエディターの回帰チェック | Pythonテスト2件、JavaScriptテスト2件、C# ハーネスで、受け入れ、改訂、形式不正のエディター判定を網羅しています。PythonとJavaScriptのテストでは、初回と改訂の経路で発生するエラーイベントも確認しています。C# のcapstoneプロジェクトはどちらも、警告をエラーとして扱う設定でビルドされました。 |
| WAVチャンク分割の回帰チェック | チェックイン済みの6つのWAVヘッダー、標準およびパディング済みチャンク、PCMのバイト単位での完全な保持、JavaScriptとC#での不正入力の拒否を含む、トラック横断の設定済みテスト9件に合格しました。ハーネスが設定されていない場合、JavaScriptのみの実行では4件が合格し、トラック横断の5ケースがスキップされました。 |
| Pythonのコンパイル | 追跡対象の英語ソースPythonファイル20件すべてを、分離された短い出力パスを使ってコンパイルしました。 |
| Pythonウェブのスモークテスト | モックエージェントを使用し、FastAPIのテストクライアントは共有UIの対応ファイルと、2回の改訂を含む記事リクエストに対する有効なNDJSONレコード30件を返しました。実モデルやブラウザーは使用していません。 |
| `node --test` ツール呼び出しと評価テスト | 空回答の回帰テストを追加したものを含む5件のテストが、分離されたSDK 2.5.0のインストールで合格しました。API応答はモックでした。 |
| JavaScriptの依存関係チェック | JavaScriptの両方のマニフェストをスクラッチ環境にインストールし、SDK 2.5.0と宣言された依存関係の制約を解決しました。解決済みの依存関係グラフを対象とするアドバイザリ照会では、どちらも指摘はありませんでした。アドバイザリソースの網羅性は不明です。リポジトリのロックファイルは生成していません。 |
| `node --check` | JavaScriptファイル18件すべてで構文チェックに合格しました。対応するネイティブペイロードをスクラッチ環境に復元した後、分離したSDKプローブとキャッシュ済みモデルを選んだ実行が正常に開始しました。 |
| JavaScriptウェブのスモークテスト | 分離コピーは、 `node --no-warnings server.mjs` とキャッシュ済みモデルを使って起動しました。制限付きの `POST /api/article` では、パイプラインイベントとwriterの部分出力イベントとともに200を返しました。パスの修正後、 `GET /` と `GET /app.js` は200を返し、共有UIのファイルと一致しました。POSTは再実行していません。 |
| `dotnet build -warnaserror` | 両方のcapstoneプロジェクトは、ビルド依存関係の更新後に復元とビルドができました。メインプロジェクトはAgent Framework 1.28.0およびOpenAI 2.15.0で復元とビルドができました。最新の安定版として1.29.0を選択していましたが、設定されたソースからは取得できませんでした (`NU1102`)。その実行時の動作は検証していません。 |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | 現在のソースでは脆弱なパッケージは報告されませんでした。これは、ソースに完全なアドバイザリデータベースが含まれていることを示すものではありません。 |
| メインプロジェクトの互換性ビルド | Part 2 のカタログ、Part 5 の会話、Part 6 の見出しスニペットを使って、Agent Framework 1.28.0 でビルドしたセッション内コピー。別のハーネスで、このコピーに対してジャッジパーサーの12ケースが合格しました。 |
| C# RID なしの確認 | Windows x64 では、セッション内のプロジェクトコピーから `RuntimeIdentifier` プロパティを削除したところ、警告をエラーとして扱ってビルドできました。その後 SDK 2.5.0 でキャッシュ済みモデルのチャットを実行しました。ARM64 と macOS は未検証です。 |
| Ruff | Python のサンプル、テスト、音声生成ツール、capstone API は `ruff check` 9件の指摘を解決した後、合格しました。 |
| ドキュメント | Markdown と HTML のローカルリンク、画像参照、ローカルアンカーを確認したところ、136件の参照に失敗はありませんでした。プラットフォームリンクの修正後、公開URL 58件と参照先アンカーは正常に応答しました。ローカル例9件、XML名前空間識別子3件、パッケージサービスURL 1件は対象外としました。この確認では、あらゆるMarkdownリンク形式を網羅したり、すべてのスニペットを実行したりしていません。 |
| 画像および音声アセット | 追跡対象の画像18点はすべてSVGとして解析できるか、PNGのCRCおよび画像ストリーム検査に合格しました。追跡対象のWAVファイル6点はすべてヘッダーを読み取れました。Windowsのスクラッチ環境ではpyttsx3 2.99でWAVファイル6点を生成しました。更新後のスクリプトは別途短いWAVを1点生成して確認し、2回目の実行では正しくスキップしました。 |
| Mermaid CLI | ルートマニフェストをスクリプト無効でスクラッチ環境にインストールし、既存のローカルEdgeブラウザーを使って小さなテスト図をSVGにレンダリングしました。リポジトリには追跡対象の `.mmd` ソースファイルがありません。 |
| 生成アセット | 更新コミットには、翻訳済みファイル、モデルアセット、生成音声は含まれていません。 |
| NPU検証スクリプト | `tests/validate-npu-workaround.tests.ps1` は、Windows PowerShell および PowerShell 7 で成功と失敗を模擬したケースに合格しました。Windows x64 では、実際の事前チェックはサンプル実行前に `NU1102` で停止しました。NPUで実行できることは確認されていません。 |

チャンク分割なしで最初に実行したPython Whisperリクエストでは、34.9秒の録音が途中で切れました。チャンク分割を使うと、251.8秒の録音は最後の文まで到達しました。キャッシュのみの `whisper-tiny` 検証用コピーを使い、3トラックすべてで同梱録音6点すべてのテキストが返されました。これはカバレッジ向上の証拠であり、文字起こし品質や言語間の同等性を完全に検証したものではありません。JavaScript と C# は RIFF 形式チャンクとデータチャンクを検出するようになりました。Python は標準の `wave` パーサーを使用します。

6ファイルの確認には、コマンド `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` および `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`を使用しました。コピーは同梱のWAVディレクトリとキャッシュ済みCPUモデルを使い、モデルのダウンロードを拒否しました。既定の `whisper-medium` 構成はテストしていません。JavaScriptのテスト全件検出は、別の2つのテストでチェックアウト依存関係が欠けていたため実行できませんでした。対象を絞ったWAVテストとエディターテストは合格しました。

評価サンプルは、JSON形式のスコア、またはJSON以外のテキスト内で明確に識別できるスコアを受け入れ、推論が欠けている場合に報告するようになりました。その他の無効なジャッジ応答では、既定のスコアを生成せずに実行を停止します。レビュー済みのラボは既存のワークショップ構成を使い、対象を絞った説明と注意事項を追加していますが、初学者向け執筆チェックリスト全体（段階的なコード例やセクションの導入を含む）が一律に満たされているわけではありません。完全なスタイル準拠を主張する前に、教育的観点からの追加レビューが必要です。

## Issue と pull request の状況

2026-12-13 の読み取り専用クエリでは、オープンなissueが3件、オープンなpull requestは0件、過去90日間にクローズされたissueはありませんでした。オープンなissue 3件はいずれもラベルも担当者もなく、 #7 は60日を超えて更新がありませんでした。以下の推奨事項は GitHub 上での操作ではありません。

| Issue | Part / 言語 | カテゴリ | 重大度 | 状況 | 重複 / 上流 | 推奨アクション |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API変更 | 高 | 次の内容を確認済み `origin/main`：報告されている0.x依存関係とインポートは引き続き存在します。更新ブランチではサンプルを移行しています。 | — | クローズするかどうかを決める前に、移行内容を確認してください。 |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | インストール / Windows ARM64 | ハードウェア / インストーラー | 高 | ARM64 では元のインストール失敗を再現できませんでした。報告されたリリースアセットは HEAD リクエストに HTTP 200 を返しました。 | 次と関連 #30。ただし、根本的な同一性は未確認です。 | 処置を決める前に、ARM64での最新のインストール結果を依頼してください。 |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | インストール / Windows x64 | インストーラー | 高 | 元のスクリーンショットでは404が示されています。報告されたリリースアセットは HEAD リクエストに HTTP 200 を返しましたが、新たなインストールは試していません。 | 次と関連 #29。アーキテクチャが異なります。 | 処置を決める前に、x64での最新のインストール結果を依頼してください。 |

| PR | タイトル | 種類 | CI | 競合 | リスク | 推奨アクション |
|---|---|---|---|---|---|---|
| — | オープンなpull requestは返されませんでした | — | — | — | — | 対応不要。 |

ラベル、コメント、クローズ、マージは行っていません。上記のissue状況はスナップショットであり、網羅的な再現ではありません。

## コンテンツと検証の所見

| ID | 領域 | 所見 | カテゴリ | 重大度 | 判断 / 根拠 | 関連issue |
|---|---|---|---|---|---|---|
| C1 | Part 8 / 全トラック | ジャッジの出力によってPythonがクラッシュしたり、黙って既定のスコアを出したりする可能性がありました。 | サンプルの不具合 | 中 | 解析を修正し、対象を絞ったPythonおよびJavaScriptのテストを追加しました。既定モデルでの実行と1回の再実行では、3トラックすべてで両方のスコアカードが完了しました。以前の小型モデルでの実行は、無効なジャッジ出力で停止しました。C# では再実行時にケースごとの差が確認されました。より広範な再現性は未検証です。 | — |
| C2 | Part 10 | リンク先のOliveレシピリポジトリは HTTP 404 を返しました。 | リンク切れ | 低 | リンクを到達可能なOliveドキュメントに置き換えました。現在の Microsoft Learn ガイドは、引き続き利用できないリポジトリにリンクしています。上流への報告は候補ですが、まだ提出していません。 | — |
| C3 | NPU検証スクリプト | スクリプトにはローカルチェックアウトのパスがハードコードされ、過去のデバイス、バージョン、実行結果がアサートされていました。 | スクリプト | 中 | パスとレポートを修正し、ビルドの事前チェックを追加し、ログ中の指標は確定的でないと明記しました。実際のNPU実行は依然として阻まれています。 | — |
| C4 | C# / メインプロジェクト | 構成済みパッケージソースから Agent Framework 1.29.0 を取得できませんでした。 | 依存関係の入手可能性 | 高 | 安定版の1.28.0を選択しました。実際のプロジェクトは復元してビルドでき、キャッシュ済みモデルのコピーで Agent Framework の完了呼び出しとストリーミング呼び出しを実行しました。後続リリースと既定モデルでの実行は未検証です。 | — |
| C5 | JavaScript / すべてのサンプルとcapstone | スクリプト無効のSDKインストールには、完全なネイティブランタイムペイロードが含まれていませんでした。 | 環境 / SDKインストール | 高 | スクラッチ環境で対応するネイティブペイロードを別途復元しました。SDK 2.5.0 の起動と、選択したキャッシュ済みモデルでの実行は成功しました。既定のインストールと残りのサンプルは未検証です。 | — |
| C6 | インストール / Windows | ARM64 と x64 のインストーラーで404が報告されました。 | モデル / ランタイムのインストール | 高 | 両方の過去のアセットURLは HEAD に HTTP 200 を返しました。パッケージのインストールとARM64での実行は再テストしていません。 | #29, #30 |
| C7 | Part 12 / JavaScript | Webサーバーは共有UIを次の場所から解決していました。 `src` そのため、capstoneルートではなく、静的リクエストが404を返していました。 | アプリの不具合 | 中 | 相対UIパスを修正しました。分離したサーバーは対応するHTMLファイルとJavaScriptファイルを返しました。 | — |
| C8 | Part 9 / 音声生成ツール | WAVファイルが欠落または空でも、スクリプトは正常終了したと報告していました。 | スクリプトの不具合 | 中 | 出力が欠落または空の場合にエラーを発生させ、失敗時にエンジンを停止するようにし、対象を絞ったテストを追加しました。 | — |
| C9 | Part 9 / JavaScript | SDK 1.2.4 と 2.5.0 では、短い文字起こしで読み取れるテキストが返されましたが、音声の長さは報告されませんでした。 | SDK / APIの動作 | 低 | 上流への報告を検討する前に、長さのメタデータを現在のSDK仕様と比較してください。 | — |
| C10 | Parts 7 と 12 / Python | リビジョン通知がタプルになっており、最終評価配列に行終端文字がなく、NDJSONのフレーミングが壊れていました。また、最後のリビジョンの完了イベントも省略されていました。 | アプリの不具合 | 中 | フレーミングと最終ステータスイベントを修正しました。対象を絞ったテストでは、受け入れ、2回のリビジョン、モックHTTP応答を検証しています。実行環境でのテストでは有効なNDJSONをストリーミングしましたが、10分以内にエディターまで到達しませんでした。 | — |
| C11 | Parts 7 と 12 / 全トラック | 無効なエディター出力が承認として扱われ、レビューされていない記事が承認済みとして表示される可能性がありました。 | アプリの不具合 | 高 | Python、JavaScript、両方のC# アプリケーションで無効または認識できない判断を拒否するようにし、Webバックエンドはエラーを返すようにしました。対象を絞ったオフラインテストで各トラックを網羅しています。 | — |
| C12 | Part 9 / JavaScript と C# | チャンク分割処理はWAVヘッダーを44バイトと仮定していましたが、同梱の録音6点すべてで音声データは46バイト目から始まります。 | サンプルの不具合 | 中 | RIFFチャンクを解析してPCMフレームを保持するようにしました。トラック間テストではチャンクデータをバイト単位で比較し、キャッシュ済みモデルの検証コピーでは6ファイルすべてを文字起こししました。 | — |
| C13 | ネイティブJavaScriptチャット | 既定の `phi-3.5-mini` 生成は Windows x64 でコンテキストキャッシュを確保できず失敗しました。 | SDK / モデルの動作 | 高 | トラブルシューティングの説明を追加しました。出力上限を下げても、安全に完了する既定の実行は確認できませんでした。上流への報告を提出する前に、コンテキスト確保を再現して調査してください。 | — |
| C14 | C# / 実行プロバイダー | プロバイダーとモデルの選択によって推論が失敗しました。 | SDK / プロバイダーの選択 | 高 | CUDAプロバイダーの設定失敗後にTensorRT RTXモデルが選択され、既定のチャットとWeb起動が最初は失敗しました。後の評価実行はプロバイダー設定後に成功しました。ツール呼び出し用OpenVINO NPUバリアントは、利用できない実験的ランタイム関数が原因で失敗しました。既定のCUDA Whisperは、NVRTCの欠落とcuDNNエラーにより推論中に失敗しました。CPUバリアントの分離ダウンロードは候補となる8つのリージョンすべてで失敗したため、フォールバックは追加しませんでした。 | — |
| C15 | Part 11 / 全トラック | ラボでは回答とツール結果を比較するよう学習者に指示していましたが、サンプルでは返された結果を表示していませんでした。 | サンプル出力 | 中 | 3トラックすべてで、最終回答の前にシミュレートされた各ツール結果を出力するようにしました。Python と JavaScript の出力回帰テストは合格し、既定のPython実行では結果が表示され、C# は厳格なビルドに合格しました。C# の実行時出力は未検証です。 | — |
| C16 | Part 11 / 全トラック | ツール呼び出し後にモデルが空の回答テキストを返しても、サンプルは処理の成功を報告したり、有用な回答を何も表示しなかったりする可能性がありました。 | サンプルのエラー処理 | 中 | ツールを直接呼び出した後、またはツール呼び出し後に回答が空の場合、エラーとして報告するようにしました。対象を絞ったPythonとJavaScriptのテストでは両方の経路を確認しており、実行環境でのQwen3チェックでは両トラックでツール呼び出し後のエラーを確認しました。C# は厳格なビルドに合格しましたが、実行時の回答経路は未検証です。 | — |
| C17 | Part 12 / 共有UI | Cの実行中にエディターが失敗した後、# リビジョンでは、UIにエラーが表示されましたが、4つのエージェントバッジはすべて引き続き次の状態を示していました。 `done`. | ステータス報告 | 中 | すべてのトラックでリビジョン時にresearcher-startイベントを追加し、Cの# およびJavaScriptのリビジョンフローにeditor-startイベントを追加しました。Edgeで決定論的なJavaScriptのリビジョン後エラーストリームを実行すると、エラーが表示され、エディターバッジは `running`ではなく、 `error`の状態になりました。共有UIのエラー状態処理と、合格するブラウザー回帰テストは未対応です。 | — |
| C18 | Part 9 / 長時間音声 | 既定のPythonおよびJavaScriptの文字起こしでは、最後の文まで到達していたにもかかわらず、相当量の部分が抜けていました。 | モデル / SDKの動作 | 高 | 6ファイル、3トラックのCPU比較では、15秒チャンクにより長いファイルのスコアが1つ改善した一方、別の2つは大幅に低下しました。30秒チャンクを維持し、学習者向けの説明を追加しました。原因、信頼できるチャンク分割戦略、より広範な同等性は未検証です。 | — |

過去の既知の問題1～3および5は、完了としてクローズされた上流の報告にリンクしています。これらのクローズは、現在のSDKがSnapdragonハードウェアで検証済みであることを証明するものではありません。現在のSDK 2.5.0パッケージには `net8.0`, `net9.0` および `netstandard2.0` アセンブリが含まれています。JavaScriptのWhisperに関する問題は未検証のままで、対応するissueリンクも確認されていません。

## セキュリティレビュー

非公開の対象を絞ったレビューでは、更新内容と関連するリポジトリ境界を調査しました。更新に固有の悪用可能な問題は確認されませんでした。ブランチのコミットパッチに対する正規表現スキャンでは、テスト対象の秘密鍵、トークン、接続文字列のパターンに一致するものは見つかりませんでした。バイナリコンテンツと未認識の秘密情報形式は対象外です。以前の履歴チェックではテキストblob 1,654件を対象としましたが、バイナリblob 611件と2 MiBを超えるblob 2件はスキップしました。どちらのチェックも、専用の全履歴シークレットスキャンの代わりにはなりません。

GitHub Advisory Databaseへのクエリでは、ローカルのPython検証環境と、キャッシュ済みのnpmおよびNuGet依存関係グラフに含まれる異なるバージョン359件を対象としました。結果はメンテナーによるレビュー用に非公開で保存されています。これらは解決済みバージョンのスナップショットであり、マニフェストで許可されるすべてのバージョンや、プラットフォーム固有の依存関係をすべて監査したものではありません。リポジトリのセキュリティ設定は確認できませんでした。

## 参考資料

- [Foundry Local SDK リファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK 移行ガイド](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Local ネイティブ音声ガイダンス](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Local カスタムモデルコンパイルガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI モデルビルダー](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## 推奨される次の手順

1. メインのC# プロジェクトのデフォルトモデルを検証し、リリースノートを確認したうえで、より新しい Agent Framework リリースを検討してください。
2. Windows と macOS で、各デフォルトモデルのサンプルとすべての Zava バックエンドを実行してください。ストリーミング、改訂、評価、文字起こし、ツール呼び出し結果の品質も含めます。モデルのバリアントとハードウェアを記録してください。
3. Qwen3 の変換と登録の手順をエンドツーエンドで検証するか、検証済みの最新レシピに置き換えてください。
4. 過去の既知の問題を、該当するハードウェアで再確認してください。リポジトリ全体の検証を主張する前に、別個の issue、プルリクエスト、非公開のセキュリティ作業を完了してください。
5. Windows と macOS で、依存関係を復元し、Python をコンパイルして lint を実行し、対象を絞った Python と JavaScript のテストを実行し、JavaScript の構文をチェックして、3つすべてのC# プロジェクトをビルドします。C# スモークテストを追加します。

## メンテナーの対応リスト

- **プルリクエスト:** 以前のスナップショットでは、オープン中のプルリクエストはありませんでした。更新版が現在公開されています。 #31。マージする前に、記載されている検証の不足点を確認してください。
- **Issue:** 次の報告者に #29および #30について、それぞれのインストールを再試行するよう依頼してください。 #7の移行を確認し、クローズするかどうかを判断してください。メンテナーの確認なしにクローズやマージを提案するものではありません。
- **上流への報告:** Microsoft Learn のカスタムモデルガイドには、利用できない Olive recipes リポジトリへのリンクがあります。適切な連絡先を確認したうえで、そのドキュメントのリンクについて上流に報告してください。上流への issue は作成していません。
- **コミュニティの健全性とセキュリティ:** Microsoft の標準的な `SECURITY.md` およびコントリビューション/サポートガイダンスを検討してください。リポジトリのセキュリティ設定は確認されていません。メンテナーは、適切に、Dependabot のアラートとセキュリティ更新、プッシュ保護付きのシークレットスキャン、CodeQL を確認して有効にしてください。
- **シークレット:** 全履歴を対象とした専用のシークレットスキャンを利用できなかったため、ローテーションの必要性について結論は出せません。
- **ランタイムとモデル:** 特にネイティブ JavaScript の割り当てとC# プロバイダー選択のケースを中心に、デフォルトモデルの実行を完了してください。macOS と NPU での実行は未検証のままです。新しい Agent Framework バージョンは別途評価してください。

### 上流への報告案

これらは上流への報告候補の草案にすぎません。提出する前に、適切なリポジトリを確認し、動作を再現してください。

**ネイティブ JavaScript のコンテキスト割り当て**

> **タイトル:** デフォルトの Phi-3.5 ネイティブチャットで、大容量のコンテキストキャッシュ割り当てが試みられる
>
> Windows x64 で Foundry Local JavaScript SDK 2.5.0 は `Phi-3.5-mini-instruct-generic-cpu:2`を読み込みましたが、 `ChatSession.processStreamingRequest()` 131,072 トークンのコンテキスト用のキー値キャッシュの割り当てに失敗しました。出力制限を設定しても、正常に完了した実行は確認できませんでした。ネイティブのコンテキスト割り当てを制限する方法と、モデルが報告するコンテキスト長が想定どおりかどうかを明確にしてください。

**C# プロバイダーを考慮したモデル選択**

> **タイトル:** CUDA プロバイダーのセットアップ失敗後に TensorRT RTX バリアントが選択される
>
> Windows x64 で Foundry Local C# SDK 2.5.0 を使用したところ、他のプロバイダーは登録された一方で、CUDA プロバイダーのダウンロードに失敗しました。デフォルトの `phi-3.5-mini` 検索では TensorRT RTX バリアントが選択されましたが、その読み込みは `onnxruntime-genai-cuda.dll` が見つからなかったため失敗しました。一部のプロバイダーのセットアップに失敗した後、アプリケーションで利用可能なバリアントをどのように選択すべきかを明確にしてください。

<strong>カスタムモデルのドキュメントリンク</strong>

> **タイトル:** カスタムモデルコンパイルガイドから、利用できない Olive recipes へのリンクがある
>
> Foundry Local のカスタムモデルコンパイルガイドから Olive recipes リポジトリへのリンクを開こうとしましたが、確認時に HTTP 404 が返されました。現在のレシピの場所を確認し、リンクを更新してください。暫定的な代替として、ワークショップでは Olive ドキュメントへのリンクが掲載されています。

**JavaScript の音声長メタデータ**

> **タイトル:** ネイティブ音声文字起こしで返される長さメタデータを明確にする
>
> Windows x64 のキャッシュのみを使用する確認で、Foundry Local JavaScript SDK 2.5.0 と `whisper-tiny`を使ったところ、短い WAV から文字起こしテキストが返されましたが、音声の長さは確認できませんでした。長さのメタデータが想定されているか確認し、想定されている場合は取得方法を文書化してください。提出する前に、最新の SDK で再現してください。

**Whisper の長時間音声での欠落**

> **タイトル:** Whisper medium で30秒の音声リクエストの大部分が欠落する可能性がある
>
> Windows x64 で Python SDK 2.5.0 と `openai-whisper-medium-generic-cpu:4`を使用したところ、ワークショップの `zava-full-project-walkthrough.wav` 英語オプションでは `the` の30～60秒の区間から返されたのは一部だけでした。同じ区間に対して別々に15秒のリクエストを2回行うと、かなり多くの音声が返されました。変更を加えていない Python と JavaScript のサンプルでも、全体の出力から一部の箇所が欠落しました。想定されるリクエストの長さと、この動作がモデルのバリアントまたはランタイムに固有のものかどうかを調査してください。これは草案であり、上流への issue は作成していません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->