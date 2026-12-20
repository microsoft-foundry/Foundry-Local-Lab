![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# パート 2：Foundry Local SDK の詳細

> **目標:** Foundry Local SDK を使用してローカルモデルを検出・管理し、ローカル Web サービスをいつ使用すべきかを理解します。

## 概要

パート 1 では、Foundry Local コマンドライン インターフェイスを使ってモデルを調べました (CLI) 。今度は、ソフトウェア開発キットを使ってアプリケーションから同じ作業を行います (SDK)。SDK はアプリケーション内でモデルを準備する部分と考えてください。その後、チャットコードでモデルを使って質問に答えられます。

Python、JavaScript、または C#。言語を 1 つ選び、自分のペースで演習を進めてください。 [現在の SDK リファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) が、API 全体の正式なリファレンスです。

## 学習目標

このラボを終えると、次のことができるようになります。

- CLI と SDK の違いを説明する。
- マネージャーを初期化し、そのカタログからモデルを見つける。
- モデルのダウンロード、読み込み、アンロードの違いを説明する。
- エイリアス、ハードウェア バリアント、実行プロバイダーについて説明する。
- ネイティブ推論とオプションのローカル Web サービスのどちらを使うか選択する。

---

## 前提条件

「 [パート 1](part1-getting-started.md)」を完了してください。ワークショップのサンプルでは、Python 3.11～3.14、Node.js 22 以降、または .NET 10 SDK を使用してください。後半の演習で使用する Agent Framework の依存関係も考慮し、Python のバージョン範囲を設定しています。

CLI はカタログの調査に便利ですが、現在の SDK では、アプリケーションのエンドユーザーのデバイスに CLI をインストールする必要はありません。最初にパッケージ、モデル、場合によっては実行プロバイダーをダウンロードする際に、インターネット接続が必要です。

> **注:** ワークショップの C# プロジェクトは、長期サポート リリースの .NET 10 を対象としています。.NET 9 は 2026 年 11 月 10 日にサポート終了となりました。詳しくは [.NET のライフサイクル](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## 概念：SDK と CLI

どちらのツールもローカルモデルを管理しますが、用途は異なります。対話的に操作する場合は CLI を、プログラム自体でモデルを管理する場合は SDK を使用します。

| タスク | CLI | SDK |
|------|-----|-----|
| モデルの検出 | `foundry model list` | マネージャーのカタログを参照 |
| モデルのダウンロード | `foundry model download <alias>` | モデル オブジェクト経由でダウンロード |
| サーバーの調査 | `foundry server status` | オプションの Web サービスを起動し、その URL を確認 |
| 推論の実行 | CLI コマンド | ネイティブのプロセス内推論、または OpenAI 互換のローカル エンドポイント |

「 **コントロール プレーン** 」はモデルを準備します。つまり、モデルを検出、ダウンロード、読み込み、アンロードします。「 **データ プレーン** 」は推論を処理し、プロンプトを送信して生成された応答を受け取ります。ネイティブ推論には HTTP サーバーは必要ありません。外部の推論 SDK を使う場合は、オプションのローカル Web サービスを使用します。

---

## ラボ演習

### 演習 1：SDK のインストール

異なる世代の SDK のコードを組み合わせず、ワークショップ プロジェクトの依存関係ファイルを使用してください。チェックアウトしたリポジトリ内のファイルを確認し、実際にインストールされているバージョンを確認します。

<details>
<summary><h3>🐍 Python</h3></summary>

リポジトリのルートから仮想環境を作成して有効化します。

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS または Linux では、次を使用します。

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

現在のパッケージは `foundry-local-sdk`で、インポート名は `foundry_local_sdk`です。古い `foundry_local` インポートとコンストラクターによる初期化はレガシー SDK のものです。詳しくは [移行ガイド](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

ワークショップの `package.json` では `foundry-local-sdk` 2.5.0 が固定されています。v2 の JavaScript ソースは [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)にあります。古い `sdk/js` ディレクトリにはレガシー実装が記載されています。異なるメジャー バージョンのパッケージのサンプルを混在させないでください。

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

新しいプロジェクトでは、 [現在の SDK リファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) で `Microsoft.AI.Foundry.Local`が使用されています。プラットフォーム固有のプロジェクト設定、ランタイム識別子、オプションの Linux GPU 依存関係が重要です。古い WinML パッケージのバージョン範囲をコピーするのではなく、このリファレンスと [公式 Web サーバー プロジェクト](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)に従ってください。 [NuGet パッケージ ページ](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) には公開済みのバージョンが掲載されています。

> **注:** 公式サンプルのプロジェクト設定自体が .NET 9 を対象としている場合があります。新規プロジェクトで使用する前に対象フレームワークを確認し、サポート対象のフレームワークに適合させてください。また、お使いのプラットフォームで動作を確認してください。

</details>

### 演習 2：カタログを調べる

「 <strong>カタログ</strong> 」には SDK で利用できるモデルが一覧表示されます。すべてのモデルがダウンロード済みという意味ではありません。まず、 [現在の SDK リファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)にある使用言語向けの短いクイックスタートを確認してください。マネージャーを作成してモデルを読み込まずに一覧表示します。

| 言語 | 初期化とカタログ |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`、次に `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`、次に `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`、次に `FoundryLocalManager.Instance.GetCatalogAsync()` および `ListModelsAsync()` |

Python のシングルトンへのアクセスは、現在の Python API の一部です。JavaScript 2.5.0 では、 `create()` が返すマネージャーを使い、終了時に破棄します。

<details>
<summary><h3>🐍 Python</h3></summary>

この例を `inspect_catalog.py` 内の `python`として保存し、そのディレクトリから実行します。 `python inspect_catalog.py` そのディレクトリから実行します。

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**想定される結果:** 件数と最大 10 個のエイリアスが表示されます。この一覧表示ではモデルはダウンロードされません。一覧表示が失敗した場合でも、マネージャーは閉じられます。

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

ワークショップの依存関係をインストールした後、この JavaScript 2.5.0 の完全な例を試してください。次の名前で保存します。 `inspect-catalog.mjs` 内の `javascript`として保存し、そのディレクトリから実行します。 `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**想定される結果:** エイリアスの数、選択された ID、そのエイリアスのバリアントの ID と利用可能なメタデータが表示されます。数とフィールドはデバイスやカタログによって異なります。そのエイリアスがない場合は、 `foundry model list`から別のものを選んでください。カタログを調べてもモデルはダウンロードされません。この例は [バージョン指定の JavaScript モデル API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) と [メタデータ型](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

の中に [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)の直後に次を挿入します。 `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

次を実行します。 `dotnet run chat` から `csharp`. **想定される結果:** サンプルが選択したモデルのダウンロードと読み込みを続ける前に、件数と最大 10 個のエイリアスが表示されます。このスニペットは既存のメソッドに追加するもので、単独で実行するプログラムではありません。

</details>

トラック間でメタデータを調べるには、 `foundry model info phi-3.5-mini` と `foundry model list --variants` を使用し、古い `FoundryModelInfo` API のフィールドに依存しないようにします。

### 演習 3：ダウンロード、読み込み、アンロード

次に、モデルがたどる過程を確認します。「 <strong>キャッシュ</strong> 」はディスク上のストレージです。読み込みを行うと、選択したモデルが推論のためにランタイムに移されます。アンロードするとメモリから解放されますが、キャッシュされたダウンロードは削除されません。

1. エイリアスを `foundry model list` または SDK カタログから選びます。「 <strong>エイリアス</strong> 」とは、たとえば `phi-4-mini`, `phi-3.5-mini`のような短い名前で、または `qwen2.5-0.5b`.
2. を使ってモデル オブジェクトを取得します。 `manager.catalog.get_model(alias)` Python では `await manager.catalog.getModel(alias)` 、JavaScript では `await catalog.GetModelAsync(alias)` 、C では#.
3. を使います。検索に成功したことを確認します。必要ならダウンロードしてから読み込みます。使用後はアンロードし、リソースをクリーンアップしてください。

チャットの完全な例については、対応するワークショップ サンプルを確認してください。 [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)、または [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)です。パート 3 では実行方法を説明します。Python と JavaScript のサンプルではクリーンアップに `finally` を使用します。C# のサンプルは通常の処理経路でアンロードするため、応用する際はエラー時にも安全にクリーンアップできるようにしてください。

| 手順 | Python | JavaScript | C# |
|------|--------|------------|----|
| ダウンロード | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| 読み込み | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| アンロード | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

これらは手順 2 で取得したモデルに対する個別の操作であり、単独で実行するプログラムではありません。アンロード後もダウンロード済みのコピーはキャッシュに残るため、次回の実行時に再利用できます。

まず CLI でライフサイクル全体を試します。利用できない場合はエイリアスを置き換えてください。

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**想定される結果:** アンロード後も、キャッシュされたモデルは一覧に表示されます。初回のダウンロードには時間がかかる場合があります。これらのコマンドは CLI のデーモンを管理します。SDK アプリケーションは独自のプロセス内ランタイムを管理し、設定やキャッシュの場所が異なる場合があります。デーモンの読み込み済みモデル一覧が SDK アプリケーションの読み込み済みモデル一覧と同じだとは限りません。詳しくは [CLI リファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

同じライフサイクルを SDK から確認するには、以下の演習 5 にある JavaScript の完全な例を使用します。独自のマネージャーを使って、操作の前後にキャッシュ済みモデルと読み込み済みモデルを確認します。

> **ヒント:** 初回のダウンロードには数分かかり、かなりのディスク容量が必要になる場合があります。利用可能なモデル、モデル サイズ、対応ハードウェアは変わる可能性があるため、固定リストに頼らず最新のカタログを確認してください。 [上流プロジェクト](https://github.com/microsoft/Foundry-Local) では GPT-OSS、Qwen、DeepSeek、Mistral、Phi などのモデル ファミリーが紹介されていますが、すべてのモデルやバリアントがすべてのデバイスで利用できるわけではありません。

### 演習 4：バリアントとハードウェアを理解する

「 <strong>バリアント</strong> 」とは、特定のランタイムまたはデバイス向けに準備されたモデルです。「 <strong>実行プロバイダー</strong> (（EP）) 」は推論を CPU、GPU、NPU などのハードウェアに接続します。エイリアスを使うと、SDK は利用可能な適切なバリアントを選択できますが、すべての構成で特定のデバイスや最高のパフォーマンスが保証されるわけではありません。

を実行し、 `foundry model list --variants` と `foundry model info <alias>` を使って利用可能な選択肢を調べます。SDK 固有のメタデータや選択メソッドについては、インストールしたバージョンのリファレンスを確認してください。

メタデータを使うと、モデルをダウンロードする前にタスク、サイズ、ライセンス、利用可能なバリアントを比較できます。これらの詳細は最新のカタログで確認してください。チャットに適したモデルが、音声の文字起こしやツール呼び出しにも適しているとは限りません。

現在の [推論統合ガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) の例には、実行プロバイダーの登録が含まれています。ハードウェアのサポートと設定は、プラットフォームやパッケージのバージョンによって異なります。別個の WinML パッケージがある、または特定の NPU プロバイダーが存在すると決めつけず、公式のプロジェクト設定とデバイスで利用可能なプロバイダーを確認してください。

### 演習 5：ネイティブ推論とローカル HTTP のどちらを使うか

ネイティブ推論はアプリケーション プロセス内で実行されます。モデルを必要とするのがそのアプリケーションだけの場合、最初に試す方法として適しています。 [ネイティブ チャット ガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) には、各言語向けの最新の完全な例が掲載されています。

ローカル Web サービスは OpenAI 互換の REST エンドポイントを公開します。OpenAI SDK や別の HTTP クライアントからモデルを呼び出す場合に使用します。サービスを起動してから割り当てられた URL を取得し、パート 3 に示すように OpenAI クライアント用に `/v1` を追加します。動的に割り当てられるポートを使うと、固定ポートが空いていることを前提にせずに済みます。

> **注:** JavaScript SDK 2.5.0 では、以下のネイティブの例に `ChatSession` を使用します。以前の直接的な `ChatClient` は非推奨で、応答形式も異なります。詳しくは [ネイティブ チャット ガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

を参照してください。ネイティブ ストリーミングと SDK のライフサイクル確認を組み合わせて試しましょう。この JavaScript 2.5.0 の完全な例を次の名前で保存します。 `native-lifecycle.mjs` 内の `javascript` として保存し、実行します。 `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**想定される結果:** テキストがチャンク単位で届きます。アンロード後、このマネージャーの読み込み済み一覧からモデルは消えますが、キャッシュには残ります。一覧には他のモデルも表示される場合があります。この例では Web サービスを起動しません。デバイスで追加の実行プロバイダー設定が必要な場合は、 [公式の統合ガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **トラブルシューティング:** ネイティブ生成では、モデルのコンテキストキャッシュにかなりのメモリが必要になることがあります。割り当てに失敗した場合は、メモリを大量に消費する他のアプリケーションを閉じるか、次のような小さめのモデルを試してください。 `qwen2.5-0.5b`などを、エイリアスを変更して指定します。結果とメモリ要件は、モデルやデバイスによって異なります。

PythonとC# の学習者は、 [ネイティブチャットガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)にある完全な例に沿って操作し、その結果をPart 3のHTTPサンプルと比較できます。

### 演習6：モデルのバージョンとカタログの更新を確認する

利用可能なモデルカタログは時間とともに変化します。JavaScript 2.5.0のカタログ演習では、 `model` を取得した後に以下を追加して、選択したバリアントとカタログ内の最新の一致するバージョンを比較します。

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**期待される結果:** IDは一致する場合も異なる場合もあります。これはSDKのカタログメタデータを確認するもので、モデルの更新、ダウンロード、読み込み、アップグレードを強制するものではありません。別のバージョンを選ぶ前に、バリアント、サイズ、ライセンス、ハードウェアとの互換性を確認してください。このメソッドは [バージョン管理されたカタログのソース](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

以前のPython `refresh_catalog()`, `is_model_upgradeable()`と `upgrade_model()` の例は、古いAPI向けのものです。明示的な更新やアップグレードを試す前に、インストール済みバージョンの [現行リファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) と移行ガイドを確認してください。このラボでは、APIを検証せずに同等の公開操作があるとは主張しません。

### 演習7：推論モデルを比較する

お使いのデバイスで利用できる2つ目のチャットモデルのエイリアスを試してください。カタログに、お使いのハードウェア向けの `phi-4-mini-reasoning` がある場合は、同じ数学の問題を使って、別の利用可能なチャットモデルと比較します。Microsoftの [モデルカード](https://huggingface.co/microsoft/Phi-4-mini-reasoning) では、数学的推論に重点を置いていることが説明されています。

たとえば、 `foundry model list`内のエイリアスを確認してから、以下を個別に実行します。

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**期待される結果:** 答えを391と比較し、応答時間と出力の長さを観察します。モデルによって答えが異なる場合や、誤った答えを返す場合があります。推論モデルにはモデル固有のマーカーが含まれることがあります。すべてのモデルが推論を公開したり、同じタグを使用したりするとは限らないため、注意してください。推論モデルのエイリアスが利用できない場合は、利用可能なチャットモデルを2つ比較してください。

モデルが見つからない、または読み込めない場合は、カタログを再度一覧表示し、互換性のあるバリアントを試してください。 [CLIリファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) およびインストール済みバージョンのSDKリファレンスを確認してから、ハードウェア設定を変更してください。

---

## 重要なポイント

| 概念 | 学んだこと |
|---------|------------------|
| カタログとキャッシュ | 利用可能なモデルとダウンロード済みモデルは、別々の一覧です。 |
| ライフサイクル | 検出 → ダウンロード → 読み込み → 使用 → アンロード。 |
| エイリアス | 短い名前を使うと、利用可能なハードウェア向けバリアントを選びやすくなります。 |
| ネイティブとREST | プロセス内推論にWebサービスは必要ありません。OpenAI互換クライアントでは、オプションのローカルエンドポイントを使用します。 |
| バージョン | SDKの世代によってAPIは異なります。インストール済みパッケージに対応した例を使用してください。 |

## リソース

- [現行SDKリファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK移行ガイド](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [推論SDKの統合](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [ネイティブチャット補完](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## 次のステップ

次に進み、 [Part 3：OpenAIでSDKを使用する](part3-sdk-and-apis.md) OpenAIクライアントをローカルモデルに接続します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->