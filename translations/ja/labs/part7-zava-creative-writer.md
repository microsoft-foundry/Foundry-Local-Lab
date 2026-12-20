![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第7部：Zava Creative Writer - 最終課題アプリケーション

> **目標:** 4つの専門エージェントが連携し、ローカルモデルを使ってZava Retail DIYの記事を作成するマルチエージェントアプリケーションを体験します。

これはワークショップの <strong>最終課題ラボ</strong> です。これまでに学んだすべての内容を統合します。SDKの統合 (第3部)、ローカルデータからの検索 (第4部)、エージェントのペルソナ (第5部)、マルチエージェントのオーケストレーション (第6部) を、次の言語で利用できる完全なアプリケーションにまとめます： **Python**, **JavaScript**, および **C#**.

---

## 体験する内容

| 概念 | Zava Writerでの実装箇所 |
|---------|----------------------------|
| モデルの準備 | 共有設定でローカルモデルを選択、ダウンロード、読み込み |
| RAG形式の検索 | Product agentがローカルカタログを検索 |
| エージェントの専門化 | それぞれ異なるシステムプロンプトを持つ4つのエージェント |
| ストリーミング出力 | Writerがトークンをリアルタイムで出力 |
| 構造化された引き継ぎ | Researcher → JSON、Editor → JSON判定 |
| フィードバックループ | Editorは最大2回の修正を要求可能 |

---

## アーキテクチャ

Zava Creative Writerは、 <strong>評価結果に基づくフィードバックを伴う逐次パイプライン</strong>. を使用します。3つの言語実装はいずれも同じアーキテクチャに従います：

![Zava Creative Writerのアーキテクチャ](../../../translated_images/ja/part7-zava-architecture.6abd0d700b667bf6.webp)

### 4つのエージェント

| エージェント | 入力 | 出力 | 目的 |
|-------|-------|--------|---------|
| **Researcher** | トピック + 任意のフィードバック | `{"web": [{url, name, description}, ...]}` | LLMを使って背景情報を調査 |
| **Product Search** | 製品コンテキスト文字列 | 一致する製品のリスト | LLMが生成したクエリ + ローカルカタログに対するキーワード検索 |
| **Writer** | 調査結果 + 製品 + 課題 + フィードバック | ストリーミングされる記事テキスト (で分割 `---`) | 雑誌品質の記事をリアルタイムで執筆 |
| **Editor** | 記事 + Writerの自己フィードバック | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | 品質を確認し、必要に応じて再試行を開始 |

### パイプラインの流れ

1. **Researcher** がトピックを受け取り、構造化された調査メモを作成 (JSON)
2. **Product Search** がLLM生成の検索語を使ってローカル製品カタログを検索
3. **Writer** が調査結果 + 製品 + 課題を組み合わせて記事をストリーミングし、次の `---` 区切り文字
4. <strong>の後に自己フィードバックを追加</strong> が記事を確認し、次のJSON判定を返す：
   - `"accept"` → パイプライン完了
   - `"revise"` → フィードバックをResearcherとWriterに返す (最大2回再試行)

> **重要:** Researcherはモデルを使ってメモを生成しますが、ウェブ検索や情報源の検証は行いません。記事を使用する前に、事実関係と引用をすべて確認してください。Editorの判定もモデルが生成するもので、品質を保証するものではありません。

Editorが無効なJSONまたは認識できない判定を返した場合、記事を受け入れたものとして扱わず、パイプラインはエラーを報告します。

---

## 前提条件

- 次を完了していること [第6部：マルチエージェントのワークフロー](part6-multi-agent-workflows.md)
- サポート対象のデバイスと、次のための十分なディスク容量 `phi-3.5-mini` 必要に応じてサンプルがダウンロードするモデル
- PythonサービスにはPython 3.11～3.14、JavaScriptにはNode.js 22以降、またはCには.NET 10 SDK#

---

## 演習

### 演習1 - Zava Creative Writerを実行する

使用する言語を選び、アプリケーションを実行します：

<details>
<summary><strong>🐍 Python - FastAPI Webサービス</strong></summary>

Python版はローカルの **Webサービス** として動作し、REST APIを提供します。これはワークショップ用の例であり、本番運用向けに堅牢化されたバックエンドではありません。

**セットアップ (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**セットアップ (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**実行:**
```bash
uvicorn main:app --reload
```

**別のターミナルからテストする (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**別のターミナルからテストする (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

このエンドポイントは `text/event-stream` を宣言しますが、Server-Sent Eventsではなく、改行区切りのJSONを出力します。PowerShellでは応答がバッファリングされることがあります。Editorの修正と最終評価の記録は、それぞれ個別のJSON行として表示されます。

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript版は **CLIアプリケーション**, として動作し、エージェントの進行状況と記事をコンソールに直接出力します。

**セットアップ:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**実行:**
```bash
node main.mjs
```

次の内容が表示されます：
1. Foundry Localモデルのダウンロードと読み込み状況
2. 各エージェントがステータスメッセージとともに順番に実行される
3. 記事がリアルタイムでコンソールにストリーミングされる
4. Editorによる受け入れ/または修正の判定

</details>

<details>
<summary><strong>💜 C# - .NETコンソールアプリ</strong></summary>

C# 版は、同じパイプラインとストリーミング出力を備えた **.NETコンソールアプリケーション** として動作します。

**セットアップ:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**実行:**
```bash
dotnet run
```

JavaScript版と同じ形式で出力されます。エージェントのステータスメッセージ、ストリーミングされる記事、Editorの判定が表示されます。

</details>

---

### 演習2 - コード構成を調べる

各言語の実装には、同じ論理コンポーネントがあります。構成を比較してください：

**Python** (`src/api/`):
| ファイル | 目的 |
|------|---------|
| `foundry_config.py` | Foundry Localの共有マネージャー、モデル、クライアント |
| `orchestrator.py` | フィードバックループを伴うパイプラインの調整 |
| `main.py` | FastAPIエンドポイント (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON出力を伴うLLMベースの調査 |
| `agents/product/product.py` | LLM生成のクエリ + キーワード検索 |
| `agents/writer/writer.py` | 記事のストリーミング生成 |
| `agents/editor/editor.py` | JSON形式の受け入れ/または修正の判定 |

**JavaScript** (`src/javascript/`):
| ファイル | 目的 |
|------|---------|
| `foundryConfig.mjs` | Foundry Localの共有設定とダウンロード状況 |
| `main.mjs` | オーケストレーター + CLIエントリーポイント |
| `researcher.mjs` | LLMベースの調査エージェント |
| `product.mjs` | LLMによるクエリ生成 + キーワード検索 |
| `writer.mjs` | 記事のストリーミング生成 (非同期ジェネレーター) |
| `editor.mjs` | JSON形式の受け入れ/または修正の判定 |
| `products.mjs` | 製品カタログデータ |

**C#** (`src/csharp/`):
| ファイル | 目的 |
|------|---------|
| `Program.cs` | モデルの読み込み、エージェント、オーケストレーター、フィードバックループを含む完全なパイプライン |
| `ZavaCreativeWriter.csproj` | Foundry LocalとOpenAIパッケージを使用する.NET 10プロジェクト |

> **設計上の注意点:** Pythonでは各エージェントをそれぞれ独自のファイルに分けます/ディレクトリ (大規模なチームに適しています)。JavaScriptではエージェントごとに1つのモジュールを使用します (中規模のプロジェクトに適しています)。C# ではすべてを1つのファイル内のローカル関数にまとめます (自己完結型の例に適しています)。本番環境では、チームの慣習に合ったパターンを選んでください。

---

### 演習3 - 共有設定をたどる

パイプライン内のすべてのエージェントは、1つのFoundry Localモデルクライアントを共有します。各言語での設定方法を確認してください：

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

この抜粋では、エイリアスから読み込み済みモデルとローカルHTTPクライアントを作成する方法を示します。すべてのエージェントが `client` と `model_id`をインポートします。完全なファイルでは、セットアップ失敗時の処理や、シャットダウン時にクライアント、サービス、モデル、マネージャーを終了する処理も行います。

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

この抜粋では、サービスを開始し、クライアントの構築前にモデルを準備します。すべてのエージェントが `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.csの先頭</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

エージェント関数は共有の `chatClient` を同じファイル内で使用します。完全なサンプルでは、実行プロバイダーも検出します。これはハードウェアアクセラレーションを有効にできるランタイムコンポーネントです。

</details>

> **重要なパターン:** モデルを選択し、必要に応じてダウンロードしてから、リクエストを送信する前に読み込みます。Pythonのサンプルでは読み込み後にWebサービスを開始しますが、JavaScriptとC# のサンプルでは先にサービスを開始します。どちらも動的に割り当てられるサービスURLを使用します。

---

### 演習4 - フィードバックループを理解する

フィードバックループによって、このパイプラインは「スマート」になります。Editorは作業を差し戻して修正させることができます。ロジックをたどってみましょう：

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**考えてみましょう:**
- 再試行回数の上限が2に設定されているのはなぜですか？回数を増やすとどうなりますか？
- Researcherには `researchFeedback` が渡されるのに対し、Writerには `editorFeedback`?
- が渡されるのはなぜですか？

---

### 演習5 - エージェントを変更する

エージェントの動作を変更し、パイプラインにどのような影響があるかを確認してみましょう：

| 変更内容 | 変更する内容 |
|-------------|----------------|
| **より厳格なEditor** | 少なくとも1回は必ず修正を要求するように、Editorのシステムプロンプトを変更する |
| <strong>より長い記事</strong> | Writerのプロンプトの「800-1000語」を「1500-2000語」に変更する |
| <strong>別の製品</strong> | 製品カタログの製品を追加または変更する |
| <strong>新しい調査トピック</strong> | デフォルトの `researchContext` を別の題材に変更する |
| **JSONのみを返すResearcher** | Researcherが3～5項目ではなく10項目を返すようにする |

> **ヒント:** 3つの言語はいずれも同じアーキテクチャを実装しているため、最も慣れている言語で同じ変更を加えることができます。

---

### 演習6 - 5つ目のエージェントを追加する

新しいエージェントを追加してパイプラインを拡張しましょう。例：

| エージェント | パイプライン内の位置 | 目的 |
|-------|-------------------|---------|
| <strong>ファクトチェッカー</strong> | Writerの後、Editorの前 | 調査データと照合して主張を検証する |
| **SEO最適化エージェント** | Editorが受け入れた後 | メタディスクリプション、キーワード、スラッグを追加する |
| <strong>イラストレーター</strong> | Editorが受け入れた後 | 記事用の画像プロンプトを生成する |
| <strong>翻訳エージェント</strong> | Editorが受け入れた後 | 記事を別の言語に翻訳する |

**手順:**
1. エージェントのシステムプロンプトを作成する
2. エージェント関数を作成する (使用する言語の既存パターンに合わせる)
3. 適切な位置でオーケストレーターに組み込む
4. 出力の/ログを更新し、新しいエージェントの貢献を表示する

---

## Foundry Localとエージェントの連携

このアプリケーションでは、通常のチャット呼び出しと目的を絞ったプロンプトを使って、専門エージェントを作成します。オーケストレーションはアプリケーション内に記述されており、エージェントフレームワークが提供するものではありません：

| レイヤー | コンポーネント | 役割 |
|-------|-----------|------|
| <strong>ランタイム</strong> | Foundry Local | モデルをローカルにダウンロード、管理、提供する |
| <strong>クライアント</strong> | OpenAI SDK | ローカルエンドポイントにチャット補完リクエストを送信する |
| <strong>エージェント</strong> | システムプロンプト + チャット呼び出し | 目的を絞った指示によって特化した動作を実現する |
| <strong>オーケストレーター</strong> | パイプラインコーディネーター | データフロー、実行順序、フィードバックループを管理する |

重要なポイント：同じ基本的なオーケストレーションの考え方を、ローカルエンドポイントでも利用できます。モデルの機能、出力品質、サポートされるAPIは、クラウドサービスとは異なる場合があります。フレームワークを使った別の方法については、次を参照してください： [Foundry LocalとMicrosoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## 重要なポイント

| 概念 | 学んだ内容 |
|---------|-----------------|
| アプリケーションのアーキテクチャ | 共有設定と個別のエージェントを使ったマルチエージェントの例の構成方法 |
| モデルの準備 | モデルの選択、キャッシュ、読み込み、接続方法 |
| エージェントの専門化 | 4つのエージェントそれぞれが、目的に特化した指示と固有の出力形式を持つ |
| ストリーミング生成 | Writerがトークンをリアルタイムで出力し、応答性の高いUIを実現する |
| フィードバックループ | Editorによる再試行で修正を要求できるが、出力には引き続き確認が必要 |
| 複数言語に共通するパターン | 同じアーキテクチャがPython、JavaScript、Cで動作する# |
| ローカルAPI | Foundry Localはローカル推論用にOpenAI互換のエンドポイントを提供する |

---

## 次のステップ

続けて [第8部：評価主導の開発](part8-evaluation-led-development.md) に進み、ゴールデンデータセット、ルールベースのチェック、LLM-as-judgeによるスコアリングを使って、エージェントの体系的な評価フレームワークを構築します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->