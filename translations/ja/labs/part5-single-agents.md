![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# パート5：Agent FrameworkでAIエージェントを構築する

> **目標:** ローカルのFoundry Localモデルを使用し、指示と定義済みの役割を持つエージェントを構築します。

## AIエージェントとは？

パート3では、モデルにプロンプトを送信しました。エージェントでは、そのモデルに指示を加え、タスクを実行する仕組みを用意します。たとえば、役に立つコードレビュアーとして振る舞うよう指示できます。エージェントによってはツールを使ったり会話履歴を保持したりできますが、これらの機能は設定が必要です。「エージェント」という言葉だけで保証されるものではありません。

このラボでは、エージェントを実行し、役割を変更して、ターン間でコンテキストを引き継ぐ方法を確認します。回答を生成するのは引き続きモデルなので、重要な結果は確認してください。

![ChatAgentパターン](../../../translated_images/ja/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) は、さまざまなモデルプロバイダー向けのエージェント抽象化を提供します。PythonではFoundry Localとの統合を使用します。C# では、ローカルサービスを参照する汎用のOpenAI互換チャットクライアントをラップします。このフレームワークの [Foundry Local統合ガイド](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) には、現在、ネイティブの.NETプロバイダーは記載されていません。一方、JavaScriptの例では、OpenAIクライアントを使った小規模な <strong>手書きの実装</strong> `ChatAgent` を用いており、Agent Frameworkとの統合ではありません。

| 概念 | このワークショップでの意味 |
|---------|------------------|
| クライアント | エージェントをローカルモデルに接続します。 |
| 指示 | 役割と望ましい振る舞いを説明します。 |
| 実行 | タスクを送信し、応答を受け取ります。 |
| セッションまたは履歴 | 明示的に再利用した場合に、以前のターンを引き継ぎます。 |

---

## 演習

### 演習1 - エージェントパターンを理解する

エージェントは、モデルクライアントと指示、呼び出しを組み合わせたものです。指示はユーザーメッセージとは異なり、エージェントの継続的な役割を示します。一方、ユーザーメッセージは今回の実行で行うタスクを伝えます。

コードレビュアーを考えてみましょう。指示では建設的なフィードバックを求め、ユーザーメッセージではレビュー対象のコードを渡します。指示を短い要約を求める内容に変更したら、回答はどのように変わるでしょうか？

### 演習2 - 単一エージェントの例を実行する

いずれか1つの言語を選んでください。初回の実行ではモデルと実行プロバイダーがダウンロードされる場合があるため、時間とディスク容量に余裕を持ってください。サンプルではエイリアスが異なります。Pythonでは `phi-4-mini`を使用し、JavaScriptとC# では `phi-3.5-mini`を使用します。エイリアスが利用できない場合は、互換性のあるチャットモデルを `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Python 3.11～3.14を使用します。リポジトリのルートから、ワークショップ環境をセットアップしてください。

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

macOSまたはLinuxの場合：

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

を読んでください [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py)をインポートします。 `Agent` から `agent_framework` と `FoundryLocalClient` から `agent_framework.foundry`を作成し、 `FoundryLocalClient(model=alias)`に渡します。 `Agent(client=client, ...)`を出力し、続いて `result.text`を使って `agent.run(..., stream=True)` ストリーミング応答を受け取ります。クライアントはモデルとローカルHTTPサービスを準備します。サンプルでは終了時にクライアントとマネージャーを閉じます。詳しくは、 [Foundry Localの公式統合ガイド](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Node.js 22以降を使用してください。次を読んでください [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` はマネージャーを返し、Webサービスを起動します。サンプルではモデルを読み込み、検出したURLと `/v1`を使ってOpenAIクライアントを構築します。独自の `ChatAgent` は、指示、保存済みの履歴、ユーザーメッセージを送信し、各ターンをメモリ内の配列に保存します。

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

を読んでください [`SingleAgent.cs`](../../../csharp/SingleAgent.cs)。サンプルでは実行プロバイダーとモデルを準備し、ローカルサービスを起動して、OpenAI `ChatClient` クライアントを検出したURLに向けます。 `AsAIAgent()` はそのクライアントをAgent Frameworkのエージェントとしてラップし、 `AIAgent`. `RunAsync()` は応答を返し、 `RunStreamingAsync()` は更新を返します。このプロジェクトは.NET 10を対象とし、 `Microsoft.Agents.AI.OpenAI` 1.28.0を参照します。新しいリリースについては、 [Agent Frameworkのリリースノート](https://github.com/microsoft/agent-framework/releases) と [OpenAIの公式統合ガイド](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**期待される結果:** PythonとC# では完全なジョークとストリーミング応答が出力されます。JavaScriptの例では完全な応答が1つ出力されます。表現はモデルや実行ごとに異なります。

> **トラブルシューティング:** モデルが見つからない、または読み込めない場合は、パート1～2で利用可能なエイリアスとハードウェアを確認してください。古いSDKの例を混在させず、選択したプロジェクトのマニフェストで依存関係のバージョンを確認してください。

### 演習3 - ペルソナを変更する

指示はエージェントの応答を形作るのに役立ちます。選択したサンプルの `instructions` テキストを置き換えて、次の役割のいずれかを試してください。

| ペルソナ | 指示の例 |
|---------|----------------------|
| コードレビュアー | 「読みやすさと正確さについて、建設的なフィードバックをしてください。」 |
| 旅行ガイド | 「旅行者向けのアクティビティを提案し、それぞれの選択理由を簡潔に説明してください。」 |
| ソクラテス式の家庭教師 | 「すぐに答えを教えるのではなく、質問を通じて学習者を導いてください。」 |
| テクニカルライター | 「技術的なアイデアをわかりやすく説明し、短い例を含めてください。」 |

1. 役割に合うよう、ユーザープロンプトを変更します。
2. もう一度サンプルを実行し、元の回答と比較します。
3. 指示をより具体的にして、もう一度試します。

**期待される結果:** 応答には新しい役割が反映されるはずですが、指示によって正確な出力や指示への準拠が保証されるわけではありません。

### 演習4 - ターン間でコンテキストを引き継ぐ

エージェントに指示を設定しただけでは、独立した呼び出し間で会話が共有されるとは限りません。 <strong>セッション</strong> は会話のコンテキストを保持するため、両方の呼び出しで再利用します。このワークショップのPythonおよびC# の単一エージェントサンプルでは共有セッションを渡さないため、2回の呼び出しをメモリのデモとして扱うべきではありません。この演習では、呼び出しを置き換える前に、エージェントの指示を「あなたは役に立つアシスタントです」に変更してください。

Pythonのサンプルでは、 `agent`を作成した後、 `try` 内にある非ストリーミングとストリーミングのデモ部分を次のように置き換えます。

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

C# のサンプルでは、 `joker`を作成した後、 `var prompt` からストリーミング出力までのコードを次のように置き換えます。

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

これらは既存のサンプルメソッド内に追加するコードであり、単独のファイルではありません。JavaScriptの単一エージェントサンプルでは、すでに `this.history`が保持されています。既存の `agent.run()` 呼び出しと出力文を、クリーンアップの前に次のように置き換えます。

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

どちらの呼び出しも同じエージェントインスタンスを使います。履歴はメモリ内にのみ存在し、プロセスの終了時に失われます。

**期待される結果:** 2回目の応答では、1回目のターンで伝えた名前を使える場合があります。使えない場合は、メッセージまたはセッションを確認して再試行してください。生成される回答は決定的ではありません。詳しくは、 [Agent Frameworkの会話とメモリ](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### 演習5 - 構造化出力を要求する

エージェントに、次のフィールドを持つJSONオブジェクトで `sentiment` と `summary` の値を含む短い文を返すよう依頼します。次のPython演習は既存の単一エージェントサンプルをベースにしています。インポートの近くに `import json` を追加し、エージェントの指示を `Return only JSON with string fields sentiment and summary.`に変更して、 `try` 内のデモ呼び出しを次のように置き換えます。

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

JavaScriptまたはC#では、指示に同じ変更を適用し、サンプルから返されたテキストに対して、それぞれ `JSON.parse` または `System.Text.Json.JsonDocument.Parse`を使用します。解析エラーを処理し、使用する前に両方のフィールドが存在し、文字列であることを確認してください。サンプルを数回実行し、検証に失敗した場合は生の応答を比較してください。

**期待される結果:** 有用なJSONオブジェクトが得られる場合もありますが、指示だけではスキーマを強制できず、有効な応答も保証されません。モデルが自己申告する確信度を、較正された確率として扱わないでください。サポートされている構造化出力のオプションについては、 [Agent Frameworkの構造化出力ガイド](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## 重要なポイント

| 概念 | 学んだこと |
|---------|-----------------|
| 役割 | 指示は振る舞いを導きますが、それを保証するものではありません。 |
| フレームワークと独自コード | PythonとC# ではAgent Frameworkを使用し、JavaScriptでは独自のラッパーを実装しています。 |
| 会話 | コンテキストを引き継ぐには、セッションを再利用するか、履歴を明示的に保持します。 |
| 構造化出力 | JSONを要求した場合でも、モデルの出力を解析して検証します。 |
| ローカル実行 | Foundry Localはデバイス上でモデルを実行します。初回のダウンロードには接続が必要です。 |

## 次のステップ

続けて [パート6：マルチエージェントワークフロー](part6-multi-agent-workflows.md) に進み、特化したエージェントをパイプラインに接続します。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->