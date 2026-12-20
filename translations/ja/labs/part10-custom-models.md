![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# パート 10：Foundry Local でカスタムモデルまたは Hugging Face モデルを使用する

> **目標:** 互換性のある Hugging Face モデルを ONNX 形式にコンパイルし、Foundry Local に登録して、CLI と OpenAI 互換 API を使用する方法を学びます。

## 概要

Foundry Local には、あらかじめコンパイルされたモデルのカタログが用意されていますが、選択肢はその一覧に限られません。 [Hugging Face](https://huggingface.co/) で公開されている一部の言語モデルや、ローカルに保存された PyTorch / Safetensors 形式のモデルは、互換性のある ONNX Runtime GenAI モデルに変換できます。サポート状況はモデルアーキテクチャ、変換ツール、対象ハードウェアによって異なります。

以下の演習では、 **ONNX Runtime GenAI Model Builder**. を取り上げます。Microsoft は [モデルのコンパイル用に Olive](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) についても説明しており、モデルごとの最新レシピを確認することを推奨しています。変換コマンドやサポートされるアーキテクチャは、リリースごとに変わることがあります。

この演習では、Hugging Face の **Qwen/Qwen3-0.6B** を例として使用します。この例ではモデルのダウンロードが必要で、現在のすべての model-builder リリースで再検証されているわけではありません。変換に失敗した場合は、続行する前に最新の [Foundry Local のコンパイルガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) とモデルのレシピを確認してください。

---

## 学習目標

この演習を終えると、次のことができるようになります。

- カスタムモデルのコンパイルが有用な理由と、必要となる場面を説明する
- ONNX Runtime GenAI model builder をインストールする
- 1 つのコマンドで Hugging Face モデルを最適化された ONNX 形式にコンパイルする
- コンパイルの主なパラメーターを理解する (実行プロバイダー、精度)
- SDK キャッシュ検出用のモデルメタデータを作成する
- 互換性のあるコンパイル済みモデルを Foundry Local CLI に登録する
- CLI、REST API、OpenAI SDK を使ってカスタムモデルで推論を実行する

---

## 前提条件

| 要件 | 詳細 |
|-------------|---------|
| **Foundry Local CLI** | インストール済みであること。 `PATH` ([パート 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | このワークショップでサポートされる Python のバージョン範囲です。builder にも独自のバージョン要件があります |
| **pip** | Python のパッケージマネージャー |
| <strong>ディスク容量</strong> | ソースファイルとコンパイル済みモデルファイル用に、少なくとも 5 GB の空き容量 |
| **Hugging Face アカウント** | モデルによっては、ダウンロード前にライセンスへの同意が必要です。Qwen3-0.6B は Apache 2.0 ライセンスで、自由に利用できます。 |

---

## 環境のセットアップ

モデルのコンパイルには、容量の大きな Python パッケージがいくつか必要です (PyTorch、ONNX Runtime GenAI、Transformers)。システムの Python や他のプロジェクトに影響しないよう、専用の仮想環境を作成してください。

```bash
# From the repository root
python -m venv .venv
```

環境を有効化します。

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

依存関係の解決に関する問題を避けるため、pip をアップグレードします。

```bash
python -m pip install --upgrade pip
```

> **ヒント:** 以前の演習で使用した `.venv` がある場合は、再利用できます。続行する前に有効化してください。

---

## 概念：コンパイルパイプライン

Foundry Local では、ONNX 形式で、ONNX Runtime GenAI 構成を備えたモデルが必要です。Hugging Face 上のオープンソースモデルの多くは、PyTorch または Safetensors の重みとして配布されるため、変換が必要です。

![カスタムモデルのコンパイルパイプライン](../../../images/custom-model-pipeline.svg)

### Model Builder の機能

1. <strong>ダウンロード</strong> Hugging Face からソースモデルを (取得するか、ローカルパスから読み込みます。).
2. <strong>変換</strong> PyTorch または / Safetensors の重みを ONNX 形式に変換します。
3. <strong>量子化</strong> モデルをより低い精度に (（たとえば int4 に）) して、メモリ使用量を抑え、スループットを向上させます。
4. <strong>出力</strong> ONNX Runtime GenAI 構成 (`genai_config.json`)、チャットテンプレート (`chat_template.jinja`)、トークナイザーファイル一式を出力し、Foundry Local でモデルを読み込んで提供できるようにします。

### ONNX Runtime GenAI Model Builder と Microsoft Olive

モデル最適化の代替ツールとして、 **Microsoft Olive** への言及を目にすることがあります。どちらのツールも ONNX モデルを生成できますが、目的やトレードオフは異なります。

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| <strong>パッケージ</strong> | `onnxruntime-genai` | `olive-ai` |
| <strong>主な目的</strong> | ONNX Runtime GenAI 推論向けの生成 AI モデルを変換、量子化する | 多様なバックエンドやハードウェアをサポートするエンドツーエンドのモデル最適化フレームワーク |
| <strong>使いやすさ</strong> | 単一コマンド — 変換と量子化を一度に実行 | ワークフロー方式 — YAML で構成可能な複数パスのパイプライン/JSON |
| <strong>出力形式</strong> | ONNX Runtime GenAI 形式 | ワークフローに応じて、汎用 ONNX、ONNX Runtime GenAI、その他の形式 |
| <strong>ハードウェア対象</strong> | CPU、CUDA、DirectML、TensorRT RTX、WebGPU | CPU、CUDA、DirectML、TensorRT、Qualcomm QNN など |
| <strong>量子化オプション</strong> | int4、int8、fp16、fp32 | int4 (AWQ、GPTQ、RTN)、int8、fp16、およびグラフ最適化、レイヤー単位の調整 |
| <strong>モデルの対象範囲</strong> | 生成 AI モデル (LLM、SLM) | ONNX に変換可能なあらゆるモデル (ビジョン、NLP、音声、マルチモーダル) |
| <strong>適した用途</strong> | ローカル推論向けの単一モデルをすばやくコンパイル | きめ細かな最適化制御が必要な本番パイプライン |
| <strong>依存関係の規模</strong> | 中程度 (PyTorch、Transformers、ONNX Runtime) | 大きい (Olive フレームワークと、ワークフローごとのオプション追加パッケージを含む) |
| **Foundry Local との統合** | 互換性のあるアセットと登録が必要 | 選択したレシピと出力形式によって異なる |

> **注:** Model Builder の出力とハードウェアのサポート状況は、バージョンやモデルによって異なります。最新の [Foundry Local のコンパイルガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) では Olive を使用しています。最新の変換手順については、このガイドと [Olive のドキュメント](https://microsoft.github.io/Olive/) を確認してください。コンパイルガイドからリンクされているレシピリポジトリは、確認時点で利用できませんでした。

> **注:** この演習の Qwen3 の変換と、その後の登録は、現在のツールでエンドツーエンドの再検証が行われていません。失敗した場合は、最新の Foundry Local コンパイルガイドと、そこでサポートされているレシピを使用してください。

---

## 演習

### 演習 1：ONNX Runtime GenAI Model Builder をインストールする

model builder ツールを含む ONNX Runtime GenAI パッケージをインストールします。

```bash
pip install onnxruntime-genai
```

model builder が利用可能であることを確認して、インストールを検証します。

```bash
python -m onnxruntime_genai.models.builder --help
```

次のように、 `-m` (モデル名), `-o` (出力パス), `-p` (精度)などのパラメーターを一覧表示するヘルプが表示されます。また、 `-e` (実行プロバイダー).

> **注:** Model Builder は、PyTorch、Transformers、ONNX IR などのパッケージに依存します。 `onnxruntime-genai` パッケージだけでは、これらの builder 依存関係がインストールされない場合があります。ヘルプコマンドでモジュールが見つからないと表示された場合は、承認済みのパッケージソースから必要な依存関係をインストールして、再試行してください。

信頼できるソースからのみモデルをダウンロードし、ライセンスを確認してください。builder の `hf_remote=true` オプションを指定すると、モデルが提供するコードが実行されます。そのコードを確認して信頼できると判断した場合を除き、無効のままにしてください。 [builder のドキュメント](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### 演習 2：Qwen3-0.6B を CPU 向けにコンパイルする

次のコマンドを実行して、Hugging Face から Qwen3-0.6B モデルをダウンロードし、int4 量子化を使用して CPU 推論向けにコンパイルします。

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### 各パラメーターの役割

| パラメーター | 目的 | 使用する値 |
|-----------|---------|------------|
| `-m` | Hugging Face のモデル ID、またはローカルディレクトリのパス | `Qwen/Qwen3-0.6B` |
| `-o` | コンパイル済み ONNX モデルを保存するディレクトリ | `models/qwen3` |
| `-p` | コンパイル時に適用する量子化精度 | `int4` |
| `-e` | ONNX Runtime 実行プロバイダー (対象ハードウェア) | `cpu` |
| `--extra_options hf_token=false` | Hugging Face 認証を省略 (公開モデルであれば問題ありません) | `hf_token=false` |

コンパイル時間とメモリ使用量は、ハードウェア、モデル、builder のバージョンによって異なります。

コマンドが完了すると、コンパイル済みモデルファイルを含む `models/qwen3` ディレクトリが作成されます。出力を確認します。

```bash
ls models/qwen3
```

次のファイルがあることを確認します。 `genai_config.json`、ONNX モデルアセット、トークナイザー構成。ファイル名やサポートファイルは、モデルや builder のバージョンによって異なる場合があります。

---

### 演習 3：GPU 向けにコンパイルする (任意)

CUDA に対応した NVIDIA GPU がある場合は、推論を高速化するため、GPU 向けに最適化したバリアントをコンパイルできます。

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **注:** GPU 向けのコンパイルには `onnxruntime-gpu` と、動作する CUDA 環境が必要です。これらが用意されていない場合、model builder はエラーを報告します。この演習は省略し、CPU バリアントで続行できます。

#### ハードウェア別コンパイルのリファレンス

| 対象 | 実行プロバイダー (`-e`) | 推奨精度 (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` または `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` または `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### 精度によるトレードオフ

| 精度 | サイズ | 留意事項 |
|-----------|------|----------------|
| `fp32` | 大きい | ベースライン。使用するハードウェアで比較してください |
| `fp16` | fp32 より小さい | サポート対象の GPU ハードウェアに適している場合が多い |
| `int8` | 重みが小さい | 使用するモデルで品質と速度を測定してください |
| `int4` | 重みが小さい | 使用するモデルで品質と速度を測定してください |

量子化が品質やパフォーマンスに与える影響は、モデルやデバイスによって異なります。使用するモデルと実行プロバイダーでサポートされる選択肢をベンチマークしてください。

サポート対象の CUDA 構成では、builder は BF16 の入出力型向けに `--extra_options use_cuda_bf16=true` も提供します。モデルやバージョンの制約については、 [builder のリファレンス](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) を確認してください。BF16 は上記の `-p` 値を常に置き換えられるわけではありません。

---

### 演習 4：モデル構成を確認する

コンパイル済みディレクトリには、 `genai_config.json` と、モデルのトークナイザーおよびチャットテンプレートのファイルが含まれているはずです。正確なファイルやテンプレート形式は、モデルと変換ツールによって異なります。出力が異なる場合は、 [最新のコンパイルガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) を確認してください。

#### 手順 1：コンパイル済み出力を確認する

コンパイル済みモデルディレクトリの内容を一覧表示します。

```bash
ls models/qwen3
```

生成された ONNX アセット、 `genai_config.json`、トークナイザーファイルがあることを確認します。チャットテンプレートファイルが別途存在しない場合もあります。

#### 手順 2：SDK キャッシュ検出用のメタデータを作成する

最新のコンパイルガイドでは、コンパイル済みモデルを SDK キャッシュ検出用に命名するため、 `inference_model.json` ファイルを使用しています。リポジトリのルートに `generate_model_metadata.py` **という名前の Python スクリプトを作成します**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

リポジトリのルートからスクリプトを実行します。

```bash
python generate_model_metadata.py
```

は、SDK キャッシュの例でコンパイル済みモデルを識別します。演習 6 での CLI 登録でも、カタログ内の `Name` モデルと取り違えないよう、この一意の名前を使用します。 `qwen3-0.6b` モデル

#### 手順 3：構成を確認する

を開き、 `models/qwen3/inference_model.json` フィールドが含まれていることを確認します。モデルのトークナイザーおよびチャットテンプレートのファイルは、このメタデータとは別です。 `Name` フィールド

---

### 演習 5：モデルディレクトリの構造を確認する

model builder は、指定した出力ディレクトリにコンパイル済みファイルをすべて直接配置します。最終的な構造が正しいことを確認します。

```bash
ls models/qwen3
```

ディレクトリには、次のようなファイルが含まれる場合があります。ファイル名やサポートアセットは、builder とモデルによって異なります。

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

CLI には、次を含む互換性のあるディレクトリが必要です。 `genai_config.json` と、そのモデルアセット。

---

### 演習 6：モデルを CLI に登録する

異なるモデル ID を指定して、コンパイル済みフォルダーを登録します。登録では既存のファイルを参照し、キャッシュにはコピーしません。

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

登録済みモデルを確認します。

```bash
foundry model info qwen3-workshop:1
```

登録を使用している間は、コンパイル済みディレクトリをそのまま保持してください。 `foundry cache cd` はキャッシュディレクトリを変更するものであり、モデルを登録するものではありません。

---

### 演習 7：CLI でカスタムモデルを実行する

登録したモデル ID を使って対話型チャットセッションを開始します:

```bash
foundry run qwen3-workshop:1 --verbose
```

この `--verbose` フラグを指定すると、診断情報が追加表示されます。カスタムモデルを初めてテストする際に役立ちます。モデルの読み込みに成功すると、対話型プロンプトが表示されます。いくつかメッセージを送ってみましょう:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

入力するか `exit` または `Ctrl+C` を押してセッションを終了します。

> **トラブルシューティング:** モデルの読み込みに失敗した場合は、次の点を確認してください:
> - `genai_config.json` ファイルがモデルビルダーによって生成されている。
> - コンパイル済みフォルダーが、 `foundry model register`.
> - ONNX モデルファイルが正しいディレクトリにある。
> - モデル、ランタイム、選択した実行プロバイダーに必要な RAM の空き容量がある。
> - モデルが `<think>...</think>` タグを出力する場合は、そのモデル固有のドキュメントとチャットテンプレートで、サポートされている思考設定を確認してください。

---

### 演習 8: REST API 経由でカスタムモデルに問い合わせる

演習 7 の対話型セッションを終了した場合、モデルはすでにアンロードされている可能性があります。まず Foundry Local サービスを起動し、モデルを読み込んでください:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

サービスが実行されているポートを確認します:

```bash
foundry server status
```

次にリクエストを送信します (異なる場合は置き換えてください `5273` 実際のポート番号を指定します):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows に関する注意:** 上記の `curl` コマンドは bash の構文を使用しています。Windows では、代わりに以下の PowerShell の `Invoke-RestMethod` コマンドレットを使用してください。

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### 演習 9: OpenAI SDK でカスタムモデルを使う

組み込みモデルで使用したものとまったく同じ OpenAI SDK コードを使って、カスタムモデルに接続できます (「 [パート 3](part3-sdk-and-apis.md))」を参照してください。異なるのはモデル名だけです。

各例で、 `5273` を `foundry server status` 演習 8 で報告されたポートに置き換えてください。リクエストを行う間は、サービスを実行したままにし、登録したモデルを読み込んでおいてください。

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **重要なポイント:** 互換性のある登録済みモデルは、同じローカル API を使用します。モデルによって、サポートされる機能やリクエストパラメーターが異なる場合があります。

---

### 演習 10: Foundry Local SDK でカスタムモデルをテストする

CLI での登録と、SDK が管理するモデルカタログは、カスタムモデルを見つけるための別々の方法です。SDK が管理する推論を試すには、Python、JavaScript、または C の# 例を [現在のコンパイルガイド](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

SDK のモデルキャッシュディレクトリを、コンパイル済みモデルディレクトリの <strong>親ディレクトリ</strong> に設定し、キャッシュされたモデルから `qwen3-workshop:1` を選択して、使用後にアンロードします。このガイドの例では異なるモデル名とパスを使用しているため、この演習に合わせて両方を変更してください。SDK のキャッシュ検出と Qwen3 の変換については、このワークショップ向けにエンドツーエンドで再検証されていません。

---

## コンパイルするモデルの選択

このラボでは、Qwen3-0.6B を基準例として使用します。サイズが小さく、コンパイルが速く、Apache 2.0 ライセンスのもとで自由に利用できるためです。ただし、ほかにも多くのモデルをコンパイルできます。以下にいくつか例を挙げます:

| モデル | Hugging Face ID | パラメーター数 | ライセンス | 備考 |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | 非常に小さく、コンパイルが速い。テストに最適 |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | 品質が向上し、コンパイルも引き続き高速 |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | 高品質だが、より多くの RAM が必要 |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Hugging Face でライセンスへの同意が必要 |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | 高品質だが、ダウンロードサイズが大きく、コンパイルに時間がかかる |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | すでに Foundry Local カタログに掲載 (比較に便利) |

> **ライセンスに関する注意:** モデルを使用する前に、必ず Hugging Face でそのモデルのライセンスを確認してください。一部のモデルは (Llama など) ダウンロード前にライセンス契約への同意と `huggingface-cli login` による認証が必要です。

---

## 概念: カスタムモデルを使う場面

| シナリオ | 独自にコンパイルする理由 |
|----------|----------------------|
| <strong>必要なモデルがカタログにない</strong> | Foundry Local カタログに掲載されているモデルは厳選されています。必要なモデルが一覧にない場合は、自分でコンパイルしてください。 |
| <strong>ファインチューニング済みモデル</strong> | ドメイン固有のデータでモデルをファインチューニングした場合は、独自の重みをコンパイルする必要があります。 |
| <strong>特定の量子化要件</strong> | カタログの既定値とは異なる精度や量子化方式を使用したい場合があります。 |
| <strong>新しいモデルのリリース</strong> | Hugging Face で新しいモデルが公開されても、Foundry Local カタログにはまだ掲載されていないことがあります。自分でコンパイルすれば、すぐに利用できます。 |
| <strong>研究と実験</strong> | 本番環境で使用するモデルを決定する前に、さまざまなモデルアーキテクチャ、サイズ、構成をローカルで試します。 |

---

## まとめ

このラボでは、次の方法を学びました:

| 手順 | 実施内容 |
|------|-------------|
| 1 | ONNX Runtime GenAI model builder をインストールした |
| 2 | Hugging Face から `Qwen/Qwen3-0.6B` をコンパイルし、最適化された ONNX モデルを作成した |
| 3 | SDK のキャッシュ検出用のモデルメタデータを作成した |
| 4 | コンパイル済みモデルを CLI に登録した |
| 5 | CLI を使ってカスタムモデルとの対話型チャットを実行した |
| 6 | OpenAI 互換 REST API 経由でモデルに問い合わせた |
| 7 | Python、JavaScript、C から接続した# OpenAI SDK を使って |
| 8 | カスタムモデル向けの現在の SDK の例を確認した |

互換性のあるモデルには、サポート対象のアーキテクチャ、ONNX Runtime GenAI アセット、適切な構成が必要です。OpenAI 互換 API を使うと、クライアントはローカルサービス経由で登録済みモデルを利用できます。

---

## 重要なポイント

| 概念 | 詳細 |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Hugging Face のモデルを、量子化を含めて単一のコマンドで ONNX 形式に変換する |
| ONNX 形式 | Foundry Local では、ONNX Runtime GenAI の構成を備えた ONNX モデルが必要 |
| チャットテンプレート | モデルのトークナイザーとテンプレートによって、プロンプトの形式が定義される |
| ハードウェアのターゲット | CPU、NVIDIA GPU (CUDA)、DirectML (Windows GPU)、または WebGPU 向けに、ハードウェアに応じてコンパイルする |
| 量子化 | 低精度の (int4) では、一部の精度を犠牲にしてサイズを縮小し、速度を向上させる。fp16 では GPU 上で高い品質を維持できる |
| API の互換性 | カスタムモデルは、組み込みモデルと同じ OpenAI 互換 API を使用する |
| Foundry Local SDK | カスタムモデルを検出できるよう、SDK のキャッシュまたはローカルカタログを構成する |

---

## 関連資料

| リソース | リンク |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local のカスタムモデルガイド | [Foundry Local 用モデルのコンパイル](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 モデルファミリー | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive のドキュメント | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## 次のステップ

続けて [パート 11: ローカルモデルでのツール呼び出し](part11-tool-calling.md) ローカルモデルで外部関数を呼び出せるようにする方法を学びます。

[← パート 9: Whisper 音声文字起こし](part9-whisper-voice-transcription.md) | [パート 11: ツール呼び出し →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->