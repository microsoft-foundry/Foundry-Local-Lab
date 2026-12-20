# コーディングエージェント向けの指示

このファイルでは、AIコーディングエージェント向けに (GitHub Copilot、Copilot Workspace、Codexなど) このリポジトリで作業する際の情報を提供します。

## プロジェクト概要

これは <strong>実践型ワークショップ</strong> を使ったAIアプリケーション構築のための [Foundry Local](https://foundrylocal.ai) に関するものです。Foundry Localは、OpenAI互換APIを介して言語モデルをすべてデバイス上でダウンロード、管理、提供する軽量ランタイムです。このワークショップには、手順を追ったラボガイドと、Python、JavaScript、C#.

## リポジトリ構成

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## 言語とフレームワークの詳細

### Python
- **場所:** `python/`, `zava-creative-writer-local/src/api/`
- **依存関係:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **主要パッケージ:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **ワークショップの対応範囲:** Python 3.11～3.14 (Agent Frameworkコネクターの要件)
- **実行方法:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **場所:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **依存関係:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **主要パッケージ:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** JavaScriptの両方のマニフェストでは、 `foundry-local-sdk` 2.5.0.
- **モジュールシステム:** ESモジュール (`.mjs` ファイルで固定されています。 `"type": "module"`)
- **最小バージョン:** Node.js 22以降
- **実行方法:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **場所:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **プロジェクトファイル:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **主要パッケージ:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **ターゲット:** .NET 10.0 (条件付きTFM: `net10.0-windows10.0.26100` Windowsでは、 `net10.0` それ以外では)
- **実行方法:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## コーディング規約

### 全般
- すべてのコードサンプルは <strong>単一ファイルで完結する例</strong> であり、共通のユーティリティライブラリや抽象化はありません。
- 各サンプルは、それぞれの依存関係をインストールすれば単独で実行できます。
- APIキーには、次のような明らかな偽のプレースホルダーを使用します。 `"foundry-local"` または `"not-required"`.
- 実行時に動的なローカルサービスURLを取得し、 (`manager.urls[0]` PythonとJavaScriptでは)その後、 `/v1` をOpenAIクライアントに追加します。
- Foundry Local SDKがサービスの起動とエンドポイントの検出を処理します。ポートをハードコードせず、SDKのパターンを優先してください。

### Python
- 使用する `openai` SDKを使って `OpenAI(base_url=..., api_key="not-required")`.
- 初期化し、 `FoundryLocalManager` を使って `Configuration` から `foundry_local_sdk`その後、使用します。 `FoundryLocalManager.instance` SDKが管理するライフサイクルに対応します。
- ストリーミングでは、 `stream` オブジェクトを反復処理します。 `for chunk in stream:`.
- サンプルファイルでは型注釈を使わず、 (ワークショップの学習者向けにサンプルを簡潔に保ちます。).

### JavaScript
- ESモジュール構文: `import ... from "..."`.
- 次の方法でマネージャーを作成し、 `FoundryLocalManager.create({ appName })`を介してモデルを取得して読み込みます。 `manager.catalog`.
- ネイティブチャットでは、 `ChatSession`, `Request` および `Item`を使い、 `processStreamingRequest()` を `for await` で消費して、セッションとマネージャーを破棄します。
- Whisperのサンプルでは、 `AudioSession` および `Item.audioFromUri()`を使います。返された `speechResult` テキストを調べてください。
- OpenAI互換HTTPのサンプルでは、Webサービスを起動して、 `OpenAI` から `"openai"` 検出したURLを使います。
- トップレベルの `await` を全体で使用します。

### C#
- Nullableを有効化し、暗黙的なusingと.NET 10を使用します。
- 使用する `FoundryLocalManager.CreateAsync()` および `manager.StartWebServiceAsync()` を使ってSDK管理のライフサイクルに対応します。
- ストリーミング: `CompleteChatStreaming()` を使って `foreach (var update in completionUpdates)`.
- メインの `csharp/Program.cs` は、静的な `RunAsync()` メソッドに振り分けるCLIルーターです。

### ツール呼び出し
- ツール呼び出しのサポートはモデルやバリアントによって異なります。最新のカタログメタデータを確認してください。
- ツールスキーマは、OpenAIの関数呼び出し用JSON形式に従います。 (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- 会話では複数ターンのパターンを使います。ユーザー → アシスタント (tool_calls) → ツール (の結果) → アシスタントの (最終回答).
- ツール結果メッセージ内の `tool_call_id` は、モデルのツール呼び出しの `id` と一致している必要があります。
- サンプルではOpenAI互換クライアントを使用します。C# では、次の方法でツールを定義します。 `ChatTool.CreateFunctionTool()`.

### ネイティブSDKクライアント
- JavaScript SDK 2.5.0は、ネイティブの `ChatSession` と `AudioSession`に対応しています。従来の直接的な `ChatClient` と `AudioClient` は非推奨です。 `completeStreamingChat()` は非同期イテラブルを返します。
- JavaScriptのツール呼び出しサンプルでは、直接的な `ChatClient` メッセージ検証が、コンテンツがnullのアシスタントツール呼び出しを拒否するため、OpenAI互換HTTPを引き続き使用します。
- ネイティブAPIはSDKのバージョンによって異なります。 [現在のSDKリファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) から、インストール済みパッケージ向けの例を使用してください。

### 推論モデル
- 推論マーカーはモデルによって異なります。解析する前に、選択したモデルのドキュメントを確認してください。

## ラボガイド

ラボファイルは `labs/` にMarkdown形式で置かれています。構成は一貫しています。
- ロゴヘッダー画像
- タイトルと目標のコールアウト
- 概要、学習目標、前提条件
- 図を含む概念説明のセクション
- コードブロックと期待される出力を含む番号付き演習
- まとめの表、重要なポイント、参考資料
- 次のパートへのナビゲーションリンク

ラボの内容を編集する際は、
- 既存のMarkdown書式とセクション階層を維持してください。
- コードブロックには言語を指定してください (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- OSによって異なるシェルコマンドについては、bash版とPowerShell版の両方を用意してください。
- 使用する `> **Note:**`, `> **Tip:**`、および `> **Troubleshooting:**` コールアウトのスタイル。
- 表には `| Header | Header |` パイプ形式を使用します。

## ビルドとテストのコマンド

| 操作 | コマンド |
|--------|---------|
| **Pythonサンプル** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JSサンプル** | `cd javascript && npm install && node <script>.mjs` |
| **C# サンプル** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (Web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (Web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| <strong>図の生成</strong> | `npx mmdc -i <input>.mmd -o <output>.svg` (にはroot権限が必要です `npm install`) |

## 外部依存関係

- **Foundry Local CLI** はCLI演習で使用します (`winget install Microsoft.FoundryLocal` または `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDKのオプションの **Foundry Local Webサービス** は、動的なポートでOpenAI互換REST APIを公開します。
- どのサンプルの実行にも、クラウドサービス、APIキー、Azureサブスクリプションは必要ありません。
- パート10の (カスタムモデル) には、さらに `onnxruntime-genai` が必要で、Hugging Faceからモデルの重みをダウンロードします。

## コミットしてはいけないファイル

では、 `.gitignore` を除外する必要があります。ほとんどの項目はすでに除外されています。 (以下の):
- `.venv/` — Python仮想環境
- `node_modules/` — npmの依存関係
- `models/` — コンパイル済みONNXモデルの出力 (— パート10で生成される大容量のバイナリファイル)
- `cache_dir/` — Hugging Faceモデルのダウンロードキャッシュ
- `.olive-cache/` — Microsoft Oliveの作業ディレクトリ
- `samples/audio/*.wav` — 生成された音声サンプル (（次を使って再生成できます: `python samples/audio/generate_samples.py`)
- — 標準的なPythonビルド成果物 (`__pycache__/`, `*.egg-info/`, `dist/`など）)

## ライセンス

MIT — 詳細は次を参照してください: `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->