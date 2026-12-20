![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# パート6：マルチエージェントのワークフロー

> **目標:** 専門化されたエージェントをローカルの逐次ワークフローに接続し、エージェント間で情報がどのように受け渡されるかを理解します。

## マルチエージェントを使う理由

パート5では、1つのエージェントに役割を与えました。マルチエージェントのワークフローでは、より大きなタスクを小さな役割に分割します。たとえば、あるエージェントがメモの案を作成し、別のエージェントが下書きを書き、3つ目のエージェントがレビューします。

この分離によって各ステップを確認しやすくなりますが、結果が自動的に正確になるわけではありません。各エージェントは誤りを繰り返したり、新たな誤りを生じさせたりする可能性があるため、重要な主張は信頼できる情報源に照らして確認してください。

![マルチエージェントのワークフロー](../../../translated_images/ja/part6-multi-agent-flow.8814fb729ce55c93.webp)

| パターン | 説明 |
|---------|-------------|
| 逐次処理 | あるステップの出力が次のステップの入力になります。 |
| フィードバックループ | 評価者からのフィードバックを受けて修正します。停止条件を設定します。 |
| 共有モデル | エージェントは同じローカルモデルまたはエンドポイントを使いますが、指示はそれぞれ異なります。これによって会話履歴が自動的に共有されるわけではありません。 |
| 構造化された受け渡し | JSON オブジェクトなどの検証済み構造を使うと、出力を処理しやすくなります。 |

---

## 演習

### 演習1 - マルチエージェントのパイプラインを実行する

サンプルでは、Researcher → Writer → Editor の順に処理します。言語を選び、リポジトリのルートからサンプル全体を実行してください。初回はモデルと実行プロバイダーのダウンロードに時間がかかる場合があります。

<details>
<summary><strong>🐍 Python</strong></summary>

Python 3.11～3.14 では、ワークショップ環境をセットアップします。

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

macOS または Linux の場合：

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

次のファイルを確認してください [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py)。これにより、1つの Agent Framework `Agent` オブジェクトを使用する3つの `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

次のファイルを確認してください [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs)。これはサンプルに含まれる独自実装の `ChatAgent`のインスタンスを3つ使用します。Microsoft Agent Framework は使用しません。各インスタンスは、ローカルサービスを指す OpenAI クライアントを共有します。このマルチエージェント用ラッパーは会話履歴を保持しません。

ワークショップの `package.json`.

</details>

<details>
<summary><strong>💜 C##</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

次のファイルを確認してください [`MultiAgent.cs`](../../../csharp/MultiAgent.cs)。これは `AsAIAgent()` を使い、1つのローカル OpenAI チャットクライアントから3つの Agent Framework エージェントを作成します。このプロジェクトの対象は .NET 10 です。

</details>

**期待される結果:** プログラムは調査メモ、下書き、編集上の判定を出力します。Python のサンプルでは `phi-4-mini`を使用し、JavaScript と C# のサンプルでは `phi-3.5-mini`を使用します。出力とモデルの利用可否は環境によって異なります。必要に応じて、利用可能な別のチャットエイリアスを選択してください。

### 演習2 - 受け渡しを追跡する

サンプル内の次の3つの呼び出しを見つけ、データの流れを追ってください。

1. 「 **Researcher** 」はトピックを受け取り、メモを作成します。
2. 「 **Writer** 」はそのメモを受け取り、記事の下書きを作成します。
3. 「 **Editor** 」はメモと下書きの両方を受け取り、判定を出します。

Python と JavaScript では、受け渡しに直前の結果の `.text`を使用します。C## では、返された応答オブジェクトを次のプロンプトに埋め込みます。コードは各エージェントを明示的に順番に呼び出します。Python と C## では Agent Framework の **エージェントを使用していますが、**, この3つの例はいずれも Agent Framework のワークフローを構築していません。順序付けはアプリケーションコードで独自に実装されています。

**期待される結果:** 各エージェントがどのテキストを受け取るかを正確に特定できます。これらのサンプルでは Researcher にウェブ検索ツールがありません。「調査」はモデルがすでに持つ知識から生成されるもので、検証済みの根拠ではありません。Editor は下書きとメモを比較できますが、メモが正しいかどうかを独立して確かめることはできません。

> **ヒント:** 「 `ACCEPT` 」や「 `REVISE` 」という判定は、ここでは生成されたテキストにすぎません。サンプルはそれを出力するだけで、解析、再試行、公開ルールの適用は行いません。

### 演習3 - 4つ目のエージェントを追加する

選んだサンプルのコピーを拡張し、Editor の呼び出しの後に見出し作成エージェントを追加します。3つの異なる見出しを提案するよう指示し、下書きを渡してください。既存のエージェントと同じ構築パターンを使います。Python の場合は `Agent(client=client, ...)`、JavaScript の場合は `new ChatAgent({ client, modelId: model.id, ... })`、C# の場合は# `chatClient.AsAIAgent(...)`.

Editor の判定を出力した後、クリーンアップの前に、該当する例を挿入してください。これらのコード片はサンプルで既に作成されている変数を使います。単独で実行できるプログラムではありません。

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

コード片は既存の `try` ブロック内に置き、クライアントが開いたままになるようにしてください。

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C##</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**期待される結果:** 新しいステップは、下書きに基づく見出しの候補を出力します。既存の処理順では、Editor の判定に関係なく実行されます。承認された場合にのみ実行したい場合は、テキストによる判定が信頼できると想定せず、その判断を明示的に実装して検証してください。

代わりに、主張を提供されたメモと照合する「ファクトチェッカー」を追加することもできます。独立した信頼できる情報源にアクセスできない場合は、これを <strong>整合性チェッカー</strong> と表現してください。

### 演習4 - ワークフローを設計する

コードを書く前に、分野を選び、各役割の入力と出力を説明してください。

| 分野 | シーケンスの例 |
|--------|------------------|
| コードレビュー | 分析者 → レビュアー → 要約者 |
| カスタマーサポート | 分類者 → 回答者 → 品質チェッカー |
| 教育 | クイズ作成者 → 回答者 → 採点者 |
| データ分析 | 解釈者 → 分析者 → レポーター |

1. 3つの役割と、それぞれへの指示を定義します。
2. 各ステップに渡す情報と、応答がない場合の処理を決めます。
3. 使用言語のサンプルを使って、逐次処理版を実装します。
4. 必要に応じて、最大試行回数と、上限に達した場合の明確な結果を定めた修正ループを追加します。

**期待される結果:** 呼び出しの順序、各役割が受け取るコンテキスト、ワークフローが停止するタイミングを説明できます。フィードバックループの追加は拡張機能であり、サンプルにすでに含まれている機能ではありません。

---

## オーケストレーションのパターン

### 逐次パイプライン

![逐次パイプライン](../../../translated_images/ja/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

逐次パイプラインでは、前の段階が終わると次の段階が実行されます。各受け渡しを確認できるため、デバッグが簡単です。

### フィードバックループ

![フィードバックループ](../../../translated_images/ja/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

レビュアーは再試行を要求できます。明示的な判断、試行回数の上限、エラー処理を実装してください。モデルの判定だけでは、信頼できる制御手段になりません。

### 共有コンテキスト

![共有コンテキスト](../../../translated_images/ja/part6-shared-context.63704188ab4995e4.webp)

クライアントやモデルを共有するとセットアップの手間は省けますが、それだけで会話履歴が共有されるわけではありません。サンプルでは、メモと下書きをプロンプトで明示的に渡します。より大規模なパイプラインには、 [Agent Framework の逐次オーケストレーション](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) がワークフロービルダーを提供しています。会話の受け渡し方法は、これらの独自実装のプロンプトとは異なるため、動作が同じだと想定せず、ガイドを参照してください。

---

## 重要なポイント

| 概念 | 学んだこと |
|---------|-----------------|
| 専門化 | 指示によって、各エージェントに異なる役割を与えます。 |
| 受け渡し | アプリケーションコードが選択した出力を後続のステップに渡します。 |
| オーケストレーション | サンプルではエージェントを順番に呼び出しますが、フレームワークのワークフロービルダーは使用しません。 |
| 検証 | 生成された調査内容や編集上の判定には、独立した確認が必要です。 |
| フィードバック | 再試行と停止条件は明示的に実装する必要があります。 |

## リソース

- [Agent Framework の Foundry Local 統合](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Agent Framework の OpenAI 統合](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [逐次オーケストレーション](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## 次のステップ

次に進み、 [パート7：Zava クリエイティブライター](part7-zava-creative-writer.md) を通じて、より大規模なマルチエージェントアプリケーションを見ていきましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->