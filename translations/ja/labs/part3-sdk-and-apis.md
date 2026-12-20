![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# パート 3: Foundry Local SDK と OpenAI の使用

> **目標:** ローカルモデルに接続し、ストリーミング応答を確認します。

## 概要

パート 2 では、Foundry Local SDK がモデルを準備する方法を確認しました。このラボでは、ネイティブセッションまたは OpenAI 互換クライアントを介して質問します。

SDK は <strong>制御プレーン</strong>: （モデルの検索、ダウンロード、読み込み）を管理します。 <strong>データプレーン</strong>, では、OpenAI クライアントからオプションのローカル Web サービスにチャットリクエストを送信できる一方、ネイティブセッションはプロセス内で実行されます。Python、JavaScript、または C#.

![SDK のアーキテクチャ](../../../translated_images/ja/part3-sdk-architecture.9925e51f20a277e5.webp)

## 学習目標

このラボを終えると、次のことができるようになります。

- Foundry Local SDK を使用してモデルを準備する。
- オプションの Web サービスとそのローカル URL について説明する。
- ネイティブセッションまたは OpenAI SDK クライアントを使用して、チャット補完リクエストを送信する。
- ストリーミングと完全な応答の受信の違いを説明する。
- ネイティブのプロセス内チャットと OpenAI 互換 HTTP を比較する。

---

## 前提条件

完了していること [パート 1](part1-getting-started.md) および [パート 2](part2-foundry-local-sdk.md)。選択したトラックに応じて、Python 3.11～3.14、Node.js 22 以降、または .NET 10 SDK をインストールしてください。Python のバージョン範囲は、ワークショップの要件に含まれる Agent Framework の依存関係にも対応しています。

C# プロジェクトは .NET 10 を対象としています。 [.NET のライフサイクル](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

を参照してください。最初にパッケージとモデルをダウンロードするには、インターネット接続が必要です。モデルの利用可否とハードウェアのサポート状況は異なります。 `foundry model list` を使用すると、お使いのデバイスで利用できるエイリアスを確認できます。

---

## ラボ演習

### 演習 1: 環境をセットアップする

選択したサンプルに付属する依存関係マニフェストを使用してください。これにより、SDK の世代が異なるものを混在させずに、インストールする API とサンプルを揃えられます。

<details>
<summary><b>🐍 Python</b></summary>

リポジトリのルートで、仮想環境を作成して有効化します。

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS または Linux の場合:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

現在の Foundry パッケージは `foundry-local-sdk`です。インポート名は `foundry_local_sdk`; `openai` で、クライアントを提供します。以前の `foundry_local` インポートと `FoundryLocalManager(alias)` bootstrap はレガシー API です。 [移行ガイド](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

このプロジェクトでは `foundry-local-sdk` と `openai`をインストールします。SDK のバージョンは `package.json` によって決まります。他のリリースの例を使用する前に確認してください。

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

このプロジェクトでは Foundry Local と OpenAI の NuGet パッケージを使用します。新しいプロジェクトでは、 [現行の SDK プロジェクト構成](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) と、プラットフォーム固有の実行プロバイダーに関するガイダンスを使用してください。 `0.9.x` WinML パッケージを参照する古いプロジェクトファイルはレガシーです。移行せずに、その設定を現行 SDK の手順と組み合わせないでください。

</details>

### 演習 2: ストリーミングチャット補完を実行する

選択したトラックのサンプル全体を開き、実行する前に次の手順を確認してください。

1. **マネージャーを初期化し、** カタログからエイリアスを指定してモデルを取得します。
2. **モデルをダウンロードして読み込み、** 推論の準備を整えます。
3. **リクエストの経路を選択します。:** Python と C# はローカル Web サービスと OpenAI クライアントを使用します。JavaScript はネイティブな `ChatSession`を作成するため、Web サービスは起動しません。
4. **チャット補完を送信し、** 読み込んだモデルを使用します。到着するテキストチャンクを順に出力し、最後にクリーンアップします。

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

内容を確認してから [`foundry-local.py`](../../../python/foundry-local.py)、 `python` ディレクトリで実行します。

```bash
python foundry-local.py
```

を確認してください。 `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`と `model.download()` / `model.load()`。 `manager.start_web_service()`の後、サンプルは OpenAI のベース URL を `manager.urls[0]`から作成します。API キーはこのローカルエンドポイント用のプレースホルダーです。

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

内容を確認してから [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)、 `javascript` ディレクトリで実行します。

```bash
node foundry-local.mjs
```

マネージャーは、 `FoundryLocalManager.create()`の戻り値です。サンプルでは、 `manager.catalog`を通じてモデルを取得して読み込み、その後 `ChatSession` と `Request`を作成します。 `for await` ループは `processStreamingRequest()`からテキスト項目を出力します。セッション、モデル、マネージャーは `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

内容を確認してください。 [`BasicChat.cs`](../../../csharp/BasicChat.cs)。リポジトリのルーターは、このサンプルを `csharp` ディレクトリから実行します。

```bash
dotnet run chat
```

に従って、カタログの検索、ダウンロードと読み込みを行い、その後 OpenAI の `CreateAsync`呼び出しを行います。 `ChatClient` 現行の別の例については、 [公式の C# Web サーバーのサンプル](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

を参照してください。黄金比に関する質問への応答が表示されるはずです。正確な表現は異なります。初回実行時は、モデルや実行プロバイダーのダウンロードに時間がかかることがあります。エイリアスを利用できない場合は、カタログから別のチャットモデルを選択してください。

> **トラブルシューティング:** OpenAI クライアントが接続できない場合は、URL の読み取り前に Web サービスが起動していること、およびクライアントがその URL と `/v1`を使用していることを確認してください。推測したポートに置き換えないでください。現在のセットアップとプロバイダーの登録については、 [公式の統合例](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

を比較してください。Windows で、リダイレクトされた Python の出力によって `UnicodeEncodeError`が発生する場合は、サンプルを実行する前に PowerShell で `$env:PYTHONIOENCODING = "utf-8"` を設定してください。モデルの応答には、ターミナルの既定のエンコードで扱えない文字が含まれることがあります。

### 演習 3: プロンプトを試す

サンプルが動作したら、一度に 1 つだけ変更し、結果を比較します。

1. ユーザーの質問を変更します。モデルが回答するには、どのような情報が必要ですか？
2. システムメッセージを追加してアシスタントの役割を説明し、ユーザーの質問は同じままにします。
3. 非ストリーミングの補完を試します。クライアントは、到着するチャンクを順に出力するのではなく、回答全体を返します。 [統合ガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) に従って、使用言語とインストール済み SDK に合わせてください。
4. エイリアスを、利用可能な別のチャットモデルに変更します。ダウンロードサイズだけでなく、応答時間と品質を比較してください。

エイリアスはカタログ検索に使われる短い名前です。 `model.id` は選択したバリアントを識別します。HTTP クライアントはリクエストでこの ID を使用し、JavaScript のネイティブセッションはモデルオブジェクトから作成されます。

### 演習 4: ネイティブチャットを試す

上記の Python と C# の例ではローカル HTTP エンドポイントを使用します。JavaScript の例ではネイティブチャットを使用し、プロセス内で実行されるため、そのエンドポイントを起動する必要はありません。アプリケーションで外部 HTTP クライアントが不要な場合に便利です。

API は SDK の世代によって異なります。JavaScript パッケージ 2.5.0 は `ChatSession`に対応しています。以前の直接的な `ChatClient` は非推奨です。 [ネイティブチャットガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ではネイティブセッションについて説明しています。選択する API に対応したサンプル全体と依存関係のバージョンを使用してください。

---

## 重要なポイント

| 概念 | 学んだこと |
|---------|------------------|
| 制御プレーン | Foundry Local がモデルを準備し、管理します。 |
| データプレーン | 推論クライアントがプロンプトを送信し、回答を受け取ります。 |
| 動的エンドポイント | サービスの起動後にサービス URL を読み取り、 `/v1`. |
| と組み合わせて使用します。 | ストリーミング |
| 応答は、まとまった 1 つのメッセージではなく、チャンク単位で届きます。 | 互換性 |
| Foundry Local は OpenAI 互換インターフェイスをサポートしますが、個々の機能やモデルによって異なる場合があります。 | ネイティブチャット |

## プロセス内推論は、ローカル HTTP クライアントに代わる方法です。

- [リソース](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [現行 SDK リファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [SDK 移行ガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [OpenAI 互換の推論統合](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## ネイティブチャット補完

次のステップ [次に進み、](part4-rag-fundamentals.md) パート 4: RAG アプリケーションの構築で、独自のドキュメントに基づいてローカルモデルの回答を生成する方法を学びましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->