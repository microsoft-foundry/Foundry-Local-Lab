<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local ワークショップ - オンデバイスで AI アプリを構築

自分のマシンで言語モデルを実行し、次を使ってインテリジェントなアプリケーションを構築する実践型ワークショップ： [Foundry Local](https://foundrylocal.ai) および [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local とは?** Foundry Local は、言語モデルをすべて自分のハードウェア上でダウンロード、管理、提供できる軽量なランタイムです。 **OpenAI 互換 API** を公開するため、OpenAI に対応したツールや SDK ならどれでも接続できます。クラウドアカウントは不要です。

### 🌐 多言語サポート

#### GitHub Actions によるサポート (自動更新で常に最新)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[アラビア語](../ar/README.md) | [ベンガル語](../bn/README.md) | [ブルガリア語](../bg/README.md) | [ビルマ語 (ミャンマー)](../my/README.md) | [中国語 (簡体字)](../zh-CN/README.md) | [中国語 (繁体字、香港)](../zh-HK/README.md) | [中国語 (繁体字、マカオ)](../zh-MO/README.md) | [中国語 (繁体字、台湾)](../zh-TW/README.md) | [クロアチア語](../hr/README.md) | [チェコ語](../cs/README.md) | [デンマーク語](../da/README.md) | [オランダ語](../nl/README.md) | [エストニア語](../et/README.md) | [フィンランド語](../fi/README.md) | [フランス語](../fr/README.md) | [ドイツ語](../de/README.md) | [ギリシャ語](../el/README.md) | [ヘブライ語](../he/README.md) | [ヒンディー語](../hi/README.md) | [ハンガリー語](../hu/README.md) | [インドネシア語](../id/README.md) | [イタリア語](../it/README.md) | [日本語](./README.md) | [カンナダ語](../kn/README.md) | [クメール語](../km/README.md) | [韓国語](../ko/README.md) | [リトアニア語](../lt/README.md) | [マレー語](../ms/README.md) | [マラヤーラム語](../ml/README.md) | [マラーティー語](../mr/README.md) | [ネパール語](../ne/README.md) | [ナイジェリア・ピジン語](../pcm/README.md) | [ノルウェー語](../no/README.md) | [ペルシア語 (ファルシー語)](../fa/README.md) | [ポーランド語](../pl/README.md) | [ポルトガル語 (ブラジル)](../pt-BR/README.md) | [ポルトガル語 (ポルトガル)](../pt-PT/README.md) | [パンジャブ語 (グルムキー文字)](../pa/README.md) | [ルーマニア語](../ro/README.md) | [ロシア語](../ru/README.md) | [セルビア語 (キリル文字)](../sr/README.md) | [スロバキア語](../sk/README.md) | [スロベニア語](../sl/README.md) | [スペイン語](../es/README.md) | [スワヒリ語](../sw/README.md) | [スウェーデン語](../sv/README.md) | [タガログ語 (フィリピン語)](../tl/README.md) | [タミル語](../ta/README.md) | [テルグ語](../te/README.md) | [タイ語](../th/README.md) | [トルコ語](../tr/README.md) | [ウクライナ語](../uk/README.md) | [ウルドゥー語](../ur/README.md) | [ベトナム語](../vi/README.md)

> **ローカルにクローンする場合?**
>
> このリポジトリには50以上の言語翻訳が含まれているため、ダウンロードサイズが大幅に増加します。翻訳を含めずにクローンするには、スパースチェックアウトを使用します。
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> これにより、ダウンロード時間を大幅に短縮しながら、コースを完了するために必要なものをすべて取得できます。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## 学習目標

このワークショップを終えると、次のことができるようになります。

| # | 目標 |
|---|-----------|
| 1 | Foundry Local をインストールし、CLI でモデルを管理する |
| 2 | Foundry Local SDK API を使ったプログラムによるモデル管理を習得する |
| 3 | Python、JavaScript、C# SDK |
| 4 | Retrieval-Augmented Generation（検索拡張生成） (RAG) パイプラインを構築し、自分のデータに基づいた回答を生成する |
| 5 | 永続的な指示とペルソナを備えた AI エージェントを作成する |
| 6 | フィードバックループを備えたマルチエージェントのワークフローをオーケストレーションする |
| 7 | 本番環境向けの総合アプリ、Zava Creative Writer を試す |
| 8 | ゴールデンデータセットと LLM-as-judge による採点で評価フレームワークを構築する |
| 9 | Whisper で音声を文字起こしする - Foundry Local SDK を使ったオンデバイスの音声テキスト変換 |
| 10 | ONNX Runtime GenAI と Foundry Local でカスタムモデルまたは Hugging Face モデルをコンパイルして実行する |
| 11 | ツール呼び出しパターンを使って、ローカルモデルから外部関数を呼び出せるようにする |
| 12 | リアルタイムストリーミングに対応した、Zava Creative Writer のブラウザベース UI を構築する |

---

## 前提条件

| 要件 | 詳細 |
|-------------|---------|
| <strong>ハードウェア</strong> | 要件はモデルと実行プロバイダーによって異なります。選択したバリアントに必要なメモリとディスク容量を確保してください。 |
| **OS** | Windows、Apple シリコン搭載 Mac の macOS、またはサポート対象の Linux。 [サポート対象プラットフォーム](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | 次の方法でインストールします： `winget install Microsoft.FoundryLocal` (Windows) または `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS)。詳細は、 [CLI リファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) と [リリース](https://github.com/microsoft/Foundry-Local/releases) を参照してください。 |
| <strong>言語ランタイム</strong> | **Python 3.11–3.14**, **.NET 10 SDK**, または **Node.js 22+**, 選択したトラックに応じて使用します |
| **Git** | このリポジトリのクローンに使用します |

---

## はじめに

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| 言語 | クイックスタート |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## ワークショップの各パート

### パート1：Foundry Local を使い始める

**ラボガイド:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local とは何か、その仕組み
- Windows と macOS への CLI のインストール
- モデルを確認する - 一覧表示、ダウンロード、実行
- モデルのエイリアスと動的ポートについて

---

### パート2：Foundry Local SDK の詳細

**ラボガイド:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- アプリケーション開発で CLI ではなく SDK を使う理由
- Python、JavaScript、C の最新 SDK パターン#
- サービス管理、カタログの参照、モデルのライフサイクル (ダウンロード、読み込み、アンロード)
- クイックスタートのパターン：Python `initialize()`、JavaScript `create()`、C# `CreateAsync()`
- モデルのメタデータ、エイリアス、ハードウェアに応じたバリアント選択

---

### パート3：SDK と API

**ラボガイド:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Python、JavaScript、C から Foundry Local に接続する#
- Foundry Local SDK を使用してサービスをプログラムで管理する
- OpenAI 互換 API 経由でチャット補完をストリーミングする
- 各言語の SDK メソッドリファレンス

**コードサンプル:**

| 言語 | ファイル | 説明 |
|----------|------|-------------|
| Python | `python/foundry-local.py` | 基本的なストリーミングチャット |
| C# | `csharp/BasicChat.cs` | .NET によるストリーミングチャット |
| JavaScript | `javascript/foundry-local.mjs` | Node.js によるストリーミングチャット |

---

### パート4：Retrieval-Augmented Generation（検索拡張生成） (RAG)

**ラボガイド:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG とは何か、なぜ重要なのか
- インメモリのナレッジベースを構築する
- スコアリングを使ったキーワード重複検索
- 根拠に基づくシステムプロンプトを作成する
- オンデバイスで完全な RAG パイプラインを実行する

**コードサンプル:**

| 言語 | ファイル |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### パート5：AI エージェントの構築

**ラボガイド:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- AI エージェントとは (単純な LLM 呼び出しとの違い)
- 「 `ChatAgent` 」パターンと Microsoft Agent Framework
- システム指示、ペルソナ、複数ターンの会話
- 構造化出力 (JSON) エージェントから

**コードサンプル:**

| 言語 | ファイル | 説明 |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent Framework を使った単一エージェント |
| C# | `csharp/SingleAgent.cs` | 単一エージェント (ChatAgent パターン) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | 単一エージェント (ChatAgent パターン) |

---

### パート6：マルチエージェントのワークフロー

**ラボガイド:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- マルチエージェントのパイプライン：Researcher → Writer → Editor
- 逐次オーケストレーションとフィードバックループ
- 共有設定と構造化された引き継ぎ
- 独自のマルチエージェントワークフローを設計する

**コードサンプル:**

| 言語 | ファイル | 説明 |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | 3エージェントのパイプライン |
| C# | `csharp/MultiAgent.cs` | 3エージェントのパイプライン |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | 3エージェントのパイプライン |

---

### パート7：Zava Creative Writer - 総合アプリケーション

**ラボガイド:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- 4つの特化型エージェントを備えた、本番環境を想定したマルチエージェントアプリ
- 評価者主導のフィードバックループを備えた逐次パイプライン
- ストリーミング出力、製品カタログ検索、構造化された JSON による引き継ぎ
- Python による完全な実装 (FastAPI)、JavaScript (Node.js CLI)、C# (.NET コンソール)

**コードサンプル:**

| 言語 | ディレクトリ | 説明 |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | オーケストレーターを備えた FastAPI ウェブサービス |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI アプリケーション |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 コンソールアプリケーション |

---

### パート8：評価主導の開発

**ラボガイド:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- ゴールデンデータセットを使って AI エージェントの体系的な評価フレームワークを構築する
- ルールベースのチェック (長さ、キーワードの網羅率、禁止用語) + LLM-as-judge による採点
- 集計スコアカードを使ってプロンプトのバリアントを並べて比較する
- パート7の Zava Editor エージェントパターンをオフラインテストスイートに拡張する
- Python、JavaScript、C# トラック

**コードサンプル:**

| 言語 | ファイル | 説明 |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | 評価フレームワーク |
| C# | `csharp/AgentEvaluation.cs` | 評価フレームワーク |
| JavaScript | `javascript/foundry-local-eval.mjs` | 評価フレームワーク |

---

### パート9：Whisper による音声文字起こし

**ラボガイド:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- ローカルで実行する OpenAI Whisper を使った音声テキスト変換
- プライバシーを優先した音声処理 - 音声がデバイスの外に送信されることはありません
- Python、JavaScript、C# トラック。JavaScript のサンプルではネイティブの `AudioSession`
- 実践練習用に Zava をテーマにしたサンプル音声ファイルを収録

**コードサンプル:**

| 言語 | ファイル | 説明 |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper による音声文字起こし |
| C# | `csharp/WhisperTranscription.cs` | Whisper音声文字起こし |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper音声文字起こし |

> **注記:** サンプルではFoundry Local SDKを使ってWhisperモデルをダウンロードして読み込み、その後、ネイティブのオーディオセッションまたはクライアントを使って文字起こしを行います。利用可能なWhisperエイリアスはカタログで確認してください。モデルのダウンロードにはインターネット接続が必要ですが、推論はローカルで実行されます。

---

### パート10：カスタムモデルまたはHugging Faceモデルの使用

**実習ガイド:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ONNX Runtime GenAI model builderを使ってHugging Faceモデルを最適化されたONNX形式にコンパイルする
- ハードウェア固有のコンパイル (CPU、NVIDIA GPU、DirectML、WebGPU) および量子化 (int4、fp16、bf16)
- Foundry Local用のチャットテンプレート設定ファイルを作成する
- コンパイル済みモデルをFoundry Localキャッシュに追加する
- CLI、REST API、OpenAI SDKを使ってカスタムモデルを実行する
- 参考例：Qwenのコンパイル/Qwen3-0.6Bを最初から最後まで

---

### パート11：ローカルモデルでのツール呼び出し

**実習ガイド:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- ローカルモデルが外部関数を呼び出せるようにする (ツール/関数呼び出し)
- OpenAIの関数呼び出し形式を使ってツールスキーマを定義する
- 複数ターンにわたるツール呼び出しの会話フローを処理する
- ツール呼び出しをローカルで実行し、結果をモデルに返す
- ツール呼び出しを使う前にモデルの機能を確認する
- ツール呼び出しにOpenAI互換クライアントを使う

**コードサンプル:**

| 言語 | ファイル | 説明 |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | 天気と人口のツールを使ったツール呼び出し/ツール |
| C# | `csharp/ToolCalling.cs` | .NETでのツール呼び出し |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | OpenAIクライアントを使ったツール呼び出し |

---

### パート12：Zava Creative WriterのWeb UIを構築する

**実習ガイド:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writerにブラウザベースのフロントエンドを追加する
- 共有UIをPythonから配信する (FastAPI)、JavaScript (Node.js HTTP)、およびC# (ASP.NET Core)
- Fetch APIとReadableStreamを使って、ブラウザでストリーミングNDJSONを処理する
- エージェントのステータスバッジと記事テキストのリアルタイムストリーミングを表示する

**コード (共有UI):**

| ファイル | 説明 |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | ページレイアウト |
| `zava-creative-writer-local/ui/style.css` | スタイル設定 |
| `zava-creative-writer-local/ui/app.js` | ストリーム読み取りとDOM更新のロジック |

**バックエンドの追加機能:**

| 言語 | ファイル | 説明 |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | 静的UIの配信機能を追加 |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | オーケストレーターをラップする新しいHTTPサーバー |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | 新しいASP.NET CoreミニマルAPIプロジェクト |

---

### パート13：ワークショップ完了

**実習ガイド:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- 全12パートを通して構築した内容のまとめ
- アプリケーションを拡張するためのアイデア
- リソースとドキュメントへのリンク

---

## プロジェクト構成

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## リソース

| リソース | リンク |
|----------|------|
| Foundry Localのウェブサイト | [foundrylocal.ai](https://foundrylocal.ai) |
| モデルカタログ | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry LocalのGitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| スタートガイド | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDKリファレンス | [Microsoft Learn - SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## ライセンス

このプロジェクトは、 [MITライセンス](../../LICENSE).

---

**楽しく開発しましょう！ 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->