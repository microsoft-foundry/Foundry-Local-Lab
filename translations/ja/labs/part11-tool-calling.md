![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# パート11：ローカルモデルでのツール呼び出し

> **目標:** ローカルモデルが外部関数を呼び出せるようにする (ツール) これにより、リアルタイムデータの取得、計算の実行、APIとのやり取りが可能になります。すべてデバイス上でプライベートに実行されます。

## ツール呼び出しとは？

ツール呼び出し (別名 <strong>関数呼び出し</strong>) とは、言語モデルが、ユーザーの定義した関数の実行を要求できる仕組みです。答えを推測する代わりに、モデルはツールが役立つ場面を認識し、コードで実行するための構造化されたリクエストを返します。アプリケーションが関数を実行して結果を送り返すと、モデルはその情報を最終回答に反映します。

![ツール呼び出しの流れ](../../../images/tool-calling-flow.svg)

このパターンは、次のことができるエージェントを構築するうえで不可欠です。

- <strong>最新データを調べる</strong> (天気、株価、データベースクエリ)
- <strong>正確な計算を行う</strong> (計算、単位変換)
- <strong>操作を実行する</strong> (メールの送信、チケットの作成、レコードの更新)
- <strong>プライベートシステムにアクセスする</strong> (内部API、ファイルシステム)

---

## ツール呼び出しの仕組み

ツール呼び出しの流れは4つの段階から成ります。

| 段階 | 処理内容 |
|-------|-------------|
| **1. ツールを定義する** | JSON Schemaを使用して、利用可能な関数（名前、説明、パラメーター）を記述します |
| **2. モデルが判断する** | モデルはメッセージとツール定義を受け取ります。ツールが役立つ場合、テキスト回答の代わりに `tool_calls` レスポンスを返します |
| **3. ローカルで実行する** | コードでツール呼び出しを解析し、関数を実行して結果を取得します |
| **4. 最終回答** | ツールの結果をモデルに送り返すと、モデルが最終回答を生成します |

> **重要なポイント:** モデルがコードを実行することはありません。モデルが行うのは、ツールの呼び出しを <em>要求する</em> ことだけです。その要求に応じるかどうかはアプリケーションが決定するため、完全な制御を維持できます。

---

## ツール呼び出しをサポートするモデル

すべてのモデルがツール呼び出しをサポートしているわけではありません。カタログには、次のようなモデルが含まれています。 `qwen2.5-0.5b`, `qwen3-0.6b` および `phi-4-mini` これらは機能としてツール呼び出しを掲げています。利用可否、機能、ダウンロードサイズはバリアントによって異なり、カタログの更新に伴って変わることがあります。

使用する予定のモデルを確認してください。

```bash
foundry model info qwen2.5-0.5b -o json
```

を探し、サンプルを実行する前に選択したバリアントを確認してください。このラボでは `supportsToolCalling` を使用します。サポート対象のモデルでも、予想外のツール呼び出しを生成したり、ツールを呼び出さないことがあります。 `qwen2.5-0.5b`を使用します。

---

## 学習目標

このラボを終えると、次のことができるようになります。

- ツール呼び出しのパターンと、AIエージェントにとって重要な理由を説明する
- OpenAIの関数呼び出し形式でツールスキーマを定義する
- 複数ターンにわたるツール呼び出しの会話フローを処理する
- ツール呼び出しをローカルで実行し、結果をモデルに返す
- ツール呼び出しのシナリオに適したモデルを選ぶ

---

## 前提条件

| 要件 | 詳細 |
|-------------|---------|
| **Foundry Local CLI** | インストール済みで、 `PATH` ([パート1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python、JavaScript、またはC# SDKがインストール済み ([パート2](part2-foundry-local-sdk.md)) |
| <strong>ツール呼び出しに対応したモデル</strong> | qwen2.5-0.5b (は自動的にダウンロードされます) |

---

## 演習

### 演習1 — ツール呼び出しの流れを理解する

コードを書く前に、このシーケンス図を確認してください。

![ツール呼び出しのシーケンス図](../../../images/tool-calling-sequence.svg)

**重要なポイント:**

1. ツールはあらかじめJSON Schemaオブジェクトとして定義します
2. モデルの応答には `tool_calls` 通常のコンテンツではなく、が含まれます
3. 各ツール呼び出しには一意の `id` があり、結果を返す際にそれを参照する必要があります
4. モデルは、これまでのすべてのメッセージに加えて <em>さらに</em> ツールの結果も参照して最終回答を生成します
5. 1つの応答で複数のツールが呼び出される場合があります

> **ディスカッション:** モデルが関数を直接実行せず、ツール呼び出しを返すのはなぜでしょうか？これによってどのようなセキュリティ上の利点が得られますか？

---

### 演習2 — ツールスキーマを定義する

ツールは標準のOpenAI関数呼び出し形式を使用して定義します。各ツールには次のものが必要です。

- **`type`**: 必ず `"function"`
- **`function.name`**: 説明的な関数名 (例： `get_weather`)
- **`function.description`**: 明確な説明 — モデルはこれを使ってツールを呼び出すタイミングを判断します
- **`function.parameters`**: 想定される引数を記述したJSON Schemaオブジェクト

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **ツールの説明に関するベストプラクティス:**
> - 具体的に記述する：「天気を取得する」より「指定した都市の現在の天気を取得する」のほうが適切です
> - パラメーターを明確に説明する：モデルは説明を読んで適切な値を設定します
> - 必須パラメーターと任意パラメーターを明示する — モデルが何を尋ねるべきか判断しやすくなります

---

### 演習3 — ツール呼び出しのサンプルを実行する

各言語のサンプルでは2つのツールを定義し (`get_weather` および `get_population`)、ツールの使用を促す可能性のある質問を送信し、要求されたツールをローカルで実行して、最終回答のために結果を送り返します。

サンプルのツールは <strong>シミュレーションデータ</strong>: を返します。天気はハードコードされ、人口の値は小さな検索テーブルから取得されます。天気サービスへの接続やリアルタイム情報の取得は行いません。また、モデルがツールの使用を拒否したり、空の応答を返したり、不正確な最終回答をしたりする場合もあるため、回答を表示されたツールの結果と照らし合わせてください。通常のテキストとして出力された関数リクエストは、構造化されたツール呼び出しではなく、サンプルによって実行されません。

<details>
<summary><strong>🐍 Python</strong></summary>

**前提条件:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**実行:**
```bash
python foundry-local-tool-calling.py
```

> **トラブルシューティング:** Windowsで、出力のリダイレクト時に `UnicodeEncodeError`が発生する場合は、サンプルを開始する前にPowerShellで `$env:PYTHONIOENCODING = "utf-8"` を実行してください。

**想定される出力:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

<strong>コードの解説</strong> (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**前提条件:**
```bash
cd javascript
npm install
```

**実行:**
```bash
node foundry-local-tool-calling.mjs
```

**想定される出力:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

<strong>コードの解説</strong> (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDKはモデルを読み込み、ローカルサービスを起動します。サンプルは `model.id` を `modelId` としてヘルパーに渡します。このヘルパーはOpenAI SDKを使ってメッセージとツール定義を送信します。

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

サンプルの残りの部分では `assistantMessage.tool_calls`を確認し、要求された各ローカル関数を実行して、その結果をモデルに送り返します。出力はモデルや実行ごとに異なるため、最終回答をツールの結果と照らし合わせてください。

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**前提条件:**
```bash
cd csharp
dotnet restore
```

**実行:**
```bash
dotnet run toolcall
```

**想定される出力:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

<strong>コードの解説</strong> (`csharp/ToolCalling.cs`):

C# は `ChatTool.CreateFunctionTool` ヘルパーを使ってツールを定義します。

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### 演習4 — ツール呼び出しの会話フロー

メッセージ構造を理解することは非常に重要です。以下に、各段階の `messages` 配列を示した一連の流れを示します。

**段階1 — 最初のリクエスト:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**段階2 — モデルが次の内容で応答 tool_calls (コンテンツではなく):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**段階3 — アシスタントのメッセージとツールの結果を追加する:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**段階4 — モデルがツールの結果を使って最終回答を生成する.**

> **重要:** ツールのメッセージ内の `tool_call_id` は、ツール呼び出しの `id` と一致している必要があります。これによってモデルは結果とリクエストを関連付けます。

---

### 演習5 — 複数のツール呼び出し

モデルは1つの応答で複数のツール呼び出しを要求できます。複数の呼び出しが発生するようにユーザーメッセージを変更してみましょう。

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

モデルは2つの `tool_calls` を返す場合があります。1つは `get_weather` 用、もう1つは `get_population`用です。サンプルはループ処理によって複数の呼び出しを処理しますが、モデルが呼び出しを減らしたり、直接回答したりする可能性もあります。

> **試してみましょう:** ユーザーメッセージを変更して、サンプルをもう一度実行してください。モデルは両方のツールを呼び出しますか？

---

### 演習6 — 独自のツールを追加する

サンプルのいずれかを拡張して、新しいツールを追加します。たとえば、 `get_time` ツールを追加します。

1. ツールスキーマを定義します。
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. 実行ロジックを追加します。
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. ツールを `tools` 配列に追加し、次の質問でテストします：「東京の現在時刻は？」

> **チャレンジ:** 計算を実行するツールを追加します。たとえば、 `convert_temperature` 摂氏と華氏を変換するツールです。「100°Fを摂氏に変換して」と入力してテストしてください。

---

### 演習7 — ローカルのツール呼び出しクライアントを比較する

PythonとJavaScriptのサンプルでは、Foundry LocalのローカルRESTエンドポイントとOpenAI SDKを使用します。Foundry Local SDKには、HTTPクライアントを必要としないネイティブセッションAPIも用意されています。

サンプルのリクエストとツール結果のループを、JavaScriptの例と比較してください。 [Foundry Localでツール呼び出しを使用する](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)。どちらの方法でも、アプリケーションが要求された関数を処理し、その結果をモデルに返します。

---

### 演習8 — 理解する tool_choice

この `tool_choice` パラメーターは、モデルがツールをどのように使用するかを指定します。

| 値 | 動作 |
|-------|-----------|
| `"auto"` | ツールを呼び出すかどうかをモデルが判断する (デフォルト) |
| `"none"` | ツールが提供されていても、モデルはツールを呼び出しません |
| `"required"` | 少なくとも1つのツール呼び出しを要求する (ベストエフォート) |
| `{"type": "function", "function": {"name": "get_weather"}}` | 指定したツールを要求する (ベストエフォート) |

Pythonのサンプルで各オプションを試してください。

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **注意:** サポート状況はモデルによって異なります。 `"required"` および名前付き関数の選択肢はベストエフォートであるため、処理する前に応答にツール呼び出しが含まれているか必ず確認してください。

---

## よくある問題

| 問題 | 解決策 |
|---------|----------|
| モデルがツールを呼び出さない | モデルがツール呼び出しに対応しているか確認し、定義したツールのいずれかを必要とするプロンプトを試してください。 |
| `tool_call_id` の不一致 | ハードコードした値ではなく、必ずツール呼び出しの応答から得られる `id` を使用してください |
| モデルが不正なJSONを返す `arguments` | 小規模モデルでは、無効なJSONが生成されることがあります。 `JSON.parse()` をtry/catchで囲んでください |
| モデルが存在しないツールを呼び出す | の中にデフォルトのハンドラーを追加してください `execute_tool` 関数 |
| ツール呼び出しが無限ループする | ラウンド数に上限を設定する (例：5) 無限ループを防ぐため |

---

## 重要なポイント

1. <strong>ツール呼び出し</strong> を使うと、モデルは答えを推測する代わりに関数の実行を要求できます
2. モデルは <strong>コードを実行しません</strong>; 何を実行するかはアプリケーションが決定します
3. ツールは、 **JSON Schema** を使用し、OpenAIの関数呼び出し形式に従うオブジェクトとして定義します
4. 会話では、 <strong>複数ターンのパターン</strong>: （ユーザー、次にアシスタント (tool_calls)、次にツール (の結果)、次にアシスタントの (最終回答）を使用します)
5. 選択した <strong>モデルとバリアントがツール呼び出しに対応していることを必ず確認してください</strong>.
6. ツール呼び出しリクエストの送信には、OpenAI互換のローカルエンドポイントまたはSDKのネイティブセッションAPIを使用します

---

次のパートへ進む： [パート12：Zava Creative WriterのWeb UI構築](part12-zava-ui.md) マルチエージェントのパイプラインにリアルタイムストリーミング対応のブラウザベースのフロントエンドを追加します。

---

[← パート10：カスタムモデル](part10-custom-models.md) | [パート12：Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->