![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# パート12：Zava Creative WriterのWeb UIを構築する

> **目標:** Zava Creative Writerにブラウザベースのフロントエンドを追加し、ライブのエージェントステータスバッジとストリーミングされる記事テキストでマルチエージェントのパイプラインをリアルタイムに確認できるようにします。すべてを単一のローカルWebサーバーから配信します。

パート [パート7](part7-zava-creative-writer.md) では、Zava Creative Writerを **CLIアプリケーション** (JavaScript、C#) および **ヘッドレスAPI** (Python)として試しました。このラボでは、共通の **バニラHTML/CSS/JavaScript** フロントエンドを各バックエンドに接続し、ユーザーがターミナルではなくブラウザからパイプラインを操作できるようにします。

---

## 学習内容

| 目標 | 説明 |
|-----------|-------------|
| バックエンドから静的ファイルを配信する | APIルートと同じ階層にHTML/CSS/JSディレクトリをマウントする |
| ブラウザでストリーミングNDJSONを読み取る | Fetch APIと `ReadableStream` を使用して、改行区切りJSONを読み取る |
| ストリーミングメッセージ | バックエンドの進捗メッセージと既知の違いを比較する |
| 段階的なUI更新 | エージェントのステータスバッジを更新し、記事テキストをトークンごとにストリーミングする |
| CLIアプリにHTTP層を追加する | 既存のオーケストレーターのロジックをExpress風サーバーでラップする (JS) またはASP.NET Coreの最小API (C#) |

---

## アーキテクチャ

UIは1組の静的ファイルで構成され、 (`index.html`, `style.css`, `app.js`) 3つすべてのバックエンドで共有されます。各バックエンドは同じ2つのルートを公開します。

![Zava UIのアーキテクチャ — 3つのバックエンドで共有するフロントエンド](../../../images/part12-architecture.svg)

| ルート | メソッド | 用途 |
|-------|--------|---------|
| `/` | GET | 静的UIを配信する |
| `/api/article` | POST | マルチエージェントのパイプラインを実行し、進捗メッセージをストリーミングする |

フロントエンドはJSON本文を送信し、レスポンスを改行区切りJSON (NDJSON)として読み取ります。オブジェクトの各行を処理し、 `type` フィールドを使って適切なパネルを更新し、その他のJSON行は無視します。

リクエスト本文には `research`, `products`と `assignment` の文字列フィールドが含まれます。バックエンドはレスポンスのメディアタイプを `text/event-stream`に設定しますが、Server-Sent Events形式は使用しません。 (`data:` 行と空行の区切り).

Pythonバックエンドは、各進捗メッセージと最終評価の配列を、それぞれ独立したJSON行として出力します。3つのバックエンドが同じ動作をすることは確認されていません。

| メッセージの種類 | 意味 |
|-------------|---------|
| `message` | ステータス更新 (例：「リサーチャーエージェントのタスクを開始しています...」) |
| `researcher` | 調査結果の準備完了 |
| `marketing` | 製品検索結果の準備完了 |
| `writer` | Writerの開始または終了 (次を含む `{ start: true }` または `{ complete: true }`) |
| `partial` | Writerからストリーミングされた単一のトークン (次を含む `{ text: "..." }`) |
| `editor` | Editorの判定準備完了 |
| `error` | 問題が発生しました |

![ブラウザーでのメッセージ種別の振り分け](../../../images/part12-message-types.svg)

![ストリーミングの流れ — ブラウザーとバックエンド間の通信](../../../images/part12-streaming-sequence.svg)

---

## 前提条件

- 完了していること [パート7：Zava Creative Writer](part7-zava-creative-writer.md)
- サポート対象のFoundry Localプラットフォーム：Windows 11、バージョン24H2 (ビルド26100) 以降、またはmacOS/サポート対象アーキテクチャのLinux。プラットフォームの詳細は、 [Foundry Local SDKのリファレンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) を参照してください。
- 実行する予定のバックエンドのランタイム： **Python 3.11～3.14**, **Node.js 22以降**, または **..NET 10 SDK**.
- インターネット接続と初回実行に十分なディスク容量。各バックエンドはSDKを使って `phi-3.5-mini` がまだキャッシュされていない場合にダウンロードします。Foundry Local CLIのインストールや、モデルの事前ダウンロードは不要です。
- 最新のWebブラウザー (Chrome、Edge、Firefox、Safari)

---

## 共有UI

バックエンドのコードに手を加える前に、3つの言語トラックすべてで使用するフロントエンドを少し見てみましょう。ファイルは `zava-creative-writer-local/ui/`:

| ファイル | 用途 |
|------|---------|
| `index.html` | ページレイアウト：入力フォーム、エージェントステータスバッジ、記事の出力領域、折りたたみ可能な詳細パネル |
| `style.css` | ステータスバッジの色分けを含む最小限のスタイル (待機中、実行中、完了、エラー) |
| `app.js` | Fetch呼び出し、 `ReadableStream` 行リーダー、DOM更新ロジック |

> **ヒント:** を `index.html` ブラウザーで直接開くと、レイアウトをプレビューできます。バックエンドがまだないため何も動作しませんが、構成を確認できます。

### ストリームリーダーの仕組み

以下は、 `app.js` から抜粋したもので、レスポンス本文をチャンクごとに読み取り、改行境界で分割します。

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

解析された各メッセージは `handleMessage()`にディスパッチされます。ここでは `msg.type`に基づいて、該当するDOM要素を更新します。 `app.js` ストリーム終了後に残ったバッファをどのように処理するかは、関数全体を確認してください。

---

## 演習

### 演習1：UIを使ってPythonバックエンドを実行する

Pythonの (FastAPI) 版には、すでにストリーミングAPIエンドポイントがあります。変更点は、 `ui/` フォルダーを静的ファイルとしてマウントすることだけです。

**1.1** Python APIディレクトリに移動し、依存関係をインストールします。

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** サーバーを起動します。

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** ブラウザーで `http://localhost:8000`を開きます。3つのテキストフィールドと「記事を生成」ボタンがあるZava Creative WriterのUIが表示されます。

**1.4** をクリックして、 <strong>記事を生成</strong> 既定値を使います。エージェントのステータス変化と、出力パネルに表示される記事テキストを確認します。Editorが修正を要求した場合は、WriterとEditorが再度実行されます。

Editorが無効なJSONや認識できない判断を返した場合、バックエンドは記事が承認されたとみなさず、エラーを送信します。

> **トラブルシューティング:** UIではなくJSONレスポンスが表示される場合は、静的ファイルをマウントする更新済みの `main.py` を実行していることを確認してください。 `/api/article` エンドポイントは元のパスで引き続き動作します。それ以外のすべてのルートでは、静的ファイルマウントがUIを配信します。

**仕組み:** 更新された `main.py` の末尾に1行追加します。

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

これにより、 `zava-creative-writer-local/ui/` のすべてのファイルが静的アセットとして配信され、 `index.html` が既定のドキュメントになります。 `/api/article` POSTルートは静的マウントより先に登録されるため、こちらが優先されます。

---

### 演習2：JavaScript版にWebサーバーを追加する

JavaScript版は現在、CLIアプリケーションです。 (`main.mjs`)新しいファイル `server.mjs`は、同じエージェントモジュールをHTTPサーバーの背後でラップし、共有UIを配信します。

**2.1** JavaScriptディレクトリに移動し、依存関係をインストールします。

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Webサーバーを起動します。

```bash
node server.mjs
```

```powershell
node server.mjs
```

次のように表示されるはずです。

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** をブラウザーで開き、 `http://localhost:3000` をクリックして <strong>記事を生成</strong>. JavaScriptバックエンドも同じUIを配信します。ステータスメッセージをPythonバックエンドと比較してください。

**コードを確認する:** を開き、次の主要なパターンを確認します。 `server.mjs` ：

- <strong>静的ファイルの配信</strong> ではNode.js組み込みの `http`, `fs`と `path` モジュールを使用するため、外部フレームワークは必要ありません。
- <strong>パストラバーサル対策</strong> リクエストされたパスを正規化し、 `ui/` ディレクトリ内に収まっていることを確認します。
- **NDJSONストリーミング** は、オブジェクトをシリアライズして内部の改行を取り除き、末尾に改行を追加する `sendLine()` ヘルパーを使用します。
- <strong>エージェントのオーケストレーション</strong> 既存の `researcher.mjs`, `product.mjs`, `writer.mjs`、 `editor.mjs` モジュールを変更せずに再利用します。

<details>
<summary>server.mjsの主要部分</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### 演習3：C# 版に最小APIを追加する

C# 版は現在、コンソールアプリケーションです。新しいプロジェクト `csharp-web`は、ASP.NET Coreの最小APIを使って同じパイプラインをWebサービスとして公開します。

**3.1** C# のWebプロジェクトに移動し、パッケージを復元します。

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Webサーバーを実行します。

```bash
dotnet run
```

```powershell
dotnet run
```

次のように表示されるはずです。

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** をブラウザーで開き、 `http://localhost:5000` をクリックして <strong>記事を生成</strong>.

**コードを確認する:** を開き、 `Program.cs` ディレクトリ内で次の点を確認します。 `csharp-web` ：

- プロジェクトファイルでは、 `Microsoft.NET.Sdk.Web` の代わりに `Microsoft.NET.Sdk`を使用しており、これによりASP.NET Coreのサポートが追加されます。
- 静的ファイルは `UseDefaultFiles` 経由で配信され、 `UseStaticFiles` は共有の `ui/` ディレクトリを指しています。
- の `/api/article` エンドポイントは、NDJSON行を直接 `HttpContext.Response` に書き込み、リアルタイムストリーミングのために各行の後でフラッシュします。
- すべてのエージェントロジック (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) はコンソール版と同じです。

<details>
<summary>csharp-webの主要部分/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### 演習4：エージェントのステータスバッジを確認する

UIを確認したところで、フロントエンドがステータスバッジをどのように更新するか見てみましょう。実際の進捗表示は、バックエンドとモデルが正常に動作し、ストリームが正常に完了するかどうかに左右されます。

**4.1** をエディターで開きます。 `zava-creative-writer-local/ui/app.js` 。

**4.2** 関数を見つけます。メッセージ種別がDOM更新にどのように対応しているか確認してください。 `handleMessage()` ：

| メッセージの種類 | UIの動作 |
|-------------|-----------|
| `message` 「researcher」を含む | Researcherバッジを「実行中」に設定する |
| `researcher` | Researcherバッジを「完了」に設定し、Research Resultsパネルに内容を表示する |
| `marketing` | Product Searchバッジを「完了」に設定し、Product Matchesパネルに内容を表示する |
| `writer` を含む `data.start` | Writerバッジを「実行中」に設定し、記事の出力をクリアする |
| `partial` | トークンのテキストを記事の出力に追加する |
| `writer` を含む `data.complete` | Writerバッジを「完了」に設定する |
| `editor` | Editorバッジを「完了」に設定し、Editor Feedbackパネルに内容を表示する |

**4.3** 記事の下にある折りたたみ可能な「Research Results」、「Product Matches」、「Editor Feedback」パネルを開き、各エージェントが生成した生のJSONを確認します。

---

### 演習5：UIをカスタマイズする (発展課題)

次の拡張機能を1つ以上試してみましょう。

**5.1 単語数を追加する.** Writerの処理完了後、出力パネルの下に記事の単語数を表示します。 `handleMessage` の中で、 `type === "writer"` と `data.complete` がtrueの場合に計算できます。

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 再試行インジケーターを追加する.** Editorが修正を要求すると、パイプラインが再実行されます。ステータスパネルに「Revision 1」や「Revision 2」のバナーを表示します。 `message` 「Revision」を含む種別を監視し、新しいDOM要素を更新します。

**5.3 ダークモード.** 切り替えボタンと、 `.dark` クラスを `<body>`に追加します。 `style.css` 内で背景色、テキスト色、パネル色を `body.dark` セレクターを使って上書きします。

---

## まとめ

| 実施したこと | 方法 |
|-------------|-----|
| PythonバックエンドからUIを配信した | FastAPIで `ui/` フォルダーを `StaticFiles` とともにマウントした |
| JavaScript版にHTTPサーバーを追加した | Node.js組み込みの `server.mjs` モジュールを使って `http` を作成した |
| C# バリアントにWeb APIを追加 | 新しい `csharp-web` ASP.NET CoreのミニマルAPIを使用したプロジェクトを作成 |
| ブラウザーでストリーミングNDJSONを利用 | 使用 `fetch()` と `ReadableStream` 1行ごとのJSON解析 |
| UIをリアルタイムで更新 | メッセージタイプをDOMの更新に対応付け (バッジ、テキスト、折りたたみパネル) |

---

## 主なポイント

1. 同じストリーミングプロトコルに対応したバックエンドであれば、 <strong>共通の静的フロントエンド</strong> 利用でき、OpenAI互換APIパターンの価値が改めて示されます。
2. **改行区切りJSON (NDJSON)** は、ブラウザーの `ReadableStream` APIでネイティブに利用できる、シンプルなストリーミング形式です。
3. この **Python版** はすでにFastAPIエンドポイントがあったため、最小限の変更で済みました。JavaScript版とC# 版には薄いHTTPラッパーが必要でした。
4. UIを **バニラHTML、/CSS、/JS** で構成することで、ワークショップの参加者にとって、ビルドツールやフレームワークへの依存、追加の複雑さを避けられます。
5. 同じエージェントモジュール（ (Researcher、Product、Writer、Editor) ）を変更せずに再利用し、変更するのはトランスポート層だけです。

---

## 関連資料

| リソース | リンク |
|----------|------|
| MDN：Readable Streamsの使用 | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPIの静的ファイル | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Coreの静的ファイル | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON仕様 | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

次に進む： [パート13：ワークショップの完了](part13-workshop-complete.md) このワークショップで作成した内容をすべて振り返ります。

---

[← パート11：ツール呼び出し](part11-tool-calling.md) | [パート13：ワークショップの完了 →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->