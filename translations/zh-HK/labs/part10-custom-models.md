![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 10 部分：在 Foundry Local 使用自訂或 Hugging Face 模型

> **目標:** 了解如何將相容的 Hugging Face 模型編譯成 ONNX 格式、在 Foundry Local 註冊模型，並使用 CLI 和相容 OpenAI 的 API。

## 概覽

Foundry Local 隨附預先編譯模型的目錄，但你不受限於清單中的模型。部分語言模型可在 [Hugging Face](https://huggingface.co/) 取得，或以 PyTorch / Safetensors 格式儲存在本機；這些模型可轉換成相容的 ONNX Runtime GenAI 模型。支援與否視乎模型架構、轉換工具和目標硬件而定。

以下練習會介紹 **ONNX Runtime GenAI Model Builder**. Microsoft 亦有提供有關 [使用 Olive 編譯模型的文件](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 並建議查閱最新的特定模型操作指南。不同版本的轉換命令和支援的架構可能有所不同。

本實驗會使用 Hugging Face 上的 **Qwen/Qwen3-0.6B** 作為示例。此示例需要下載模型，且未有針對所有現行版本的 model-builder 重新驗證。如果轉換失敗，請參閱最新的 [Foundry Local 編譯指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 以及該模型的操作指南，再繼續操作。

---

## 學習目標

完成本實驗後，你將能夠：

- 解釋自訂模型編譯的用途，以及何時可能需要使用
- 安裝 ONNX Runtime GenAI model builder
- 使用單一命令將 Hugging Face 模型編譯成最佳化的 ONNX 格式
- 了解主要的編譯參數 (執行提供者、精度)
- 建立模型中繼資料，以便 SDK 探索快取
- 使用 Foundry Local CLI 註冊相容的已編譯模型
- 使用 CLI、REST API 和 OpenAI SDK，對自訂模型執行推論

---

## 先決條件

| 要求 | 詳細資料 |
|-------------|---------|
| **Foundry Local CLI** | 已安裝並位於你的 `PATH` ([第 1 部分](part1-getting-started.md)) |
| **Python 3.11–3.14** | 工作坊支援的 Python 版本範圍；model builder 本身亦有版本要求 |
| **pip** | Python 套件管理程式 |
| <strong>磁碟空間</strong> | 至少有 5 GB 可用空間，用於來源模型和已編譯模型檔案 |
| **Hugging Face 帳戶** | 下載部分模型前，你需要接受其授權條款。Qwen3-0.6B 使用 Apache 2.0 授權，可免費使用。 |

---

## 環境設定

模型編譯需要安裝數個大型 Python 套件 (PyTorch、ONNX Runtime GenAI、Transformers)。請建立專用的虛擬環境，避免這些套件影響系統 Python 或其他專案。

```bash
# From the repository root
python -m venv .venv
```

啟用環境：

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

升級 pip，以避免依賴項解析問題：

```bash
python -m pip install --upgrade pip
```

> **提示:** 如果你已在之前的實驗中建立 `.venv` ，可以重用。只要確保在繼續操作前已啟用即可。

---

## 概念：編譯流程

Foundry Local 需要使用 ONNX 格式並附有 ONNX Runtime GenAI 設定的模型。Hugging Face 上大部分開源模型都是以 PyTorch 或 Safetensors 權重發佈，因此需要先進行轉換。

![自訂模型編譯流程](../../../images/custom-model-pipeline.svg)

### Model Builder 有甚麼作用？

1. **從 Hugging Face 下載** 來源模型 (或從本機路徑讀取).
2. <strong>將</strong> PyTorch 或 / Safetensors 權重轉換成 ONNX 格式。
3. <strong>量化</strong> 模型，將其轉換成較低精度 (例如 int4) 以減少記憶體用量並提升吞吐量。
4. <strong>輸出</strong> ONNX Runtime GenAI 設定 (`genai_config.json`)、聊天範本 (`chat_template.jinja`)以及所有 tokenizer 檔案，讓 Foundry Local 可以載入並提供模型服務。

### ONNX Runtime GenAI Model Builder 與 Microsoft Olive

你可能會看到其他資料提及 **Microsoft Olive** 這個模型最佳化工具。兩者都可以產生 ONNX 模型，但用途和取捨各有不同：

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| <strong>套件</strong> | `onnxruntime-genai` | `olive-ai` |
| <strong>主要用途</strong> | 將生成式 AI 模型轉換及量化，以便使用 ONNX Runtime GenAI 執行推論 | 端對端模型最佳化架構，支援多種後端和硬件目標 |
| <strong>易用程度</strong> | 單一命令 — 一步完成轉換和量化 | 以工作流程為本 — 可透過 YAML 設定多階段管道/JSON |
| <strong>輸出格式</strong> | ONNX Runtime GenAI 格式 | 視乎工作流程而定，可輸出通用 ONNX、ONNX Runtime GenAI 或其他格式 |
| <strong>硬件目標</strong> | CPU、CUDA、DirectML、TensorRT RTX、WebGPU | CPU、CUDA、DirectML、TensorRT、Qualcomm QNN 等 |
| <strong>量化選項</strong> | int4、int8、fp16、fp32 | int4 (AWQ、GPTQ、RTN)、int8、fp16，以及圖形最佳化、逐層調校 |
| <strong>模型範圍</strong> | 生成式 AI 模型 (LLM、SLM) | 任何可轉換成 ONNX 的模型 (視覺、NLP、音訊、多模態) |
| <strong>最適合用途</strong> | 快速編譯單一模型，以便在本機推論 | 需要精細控制最佳化的生產環境管道 |
| <strong>依賴項規模</strong> | 中等 (PyTorch、Transformers、ONNX Runtime) | 較大 (需額外安裝 Olive 架構及各工作流程的選用擴充套件) |
| **與 Foundry Local 的整合** | 需要相容的資產並進行註冊 | 視乎所選操作指南和輸出格式而定 |

> **注意:** Model Builder 的輸出和硬件支援會因版本和模型而異。目前的 [Foundry Local 編譯指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 使用 Olive；請查閱該指南和 [Olive 文件](https://microsoft.github.io/Olive/) 以取得最新的轉換方法。檢查時，編譯指南連結的操作指南存放庫無法使用。

> **注意:** 本實驗中的 Qwen3 轉換和後續註冊步驟，尚未使用現行工具完成端對端重新驗證。如果失敗，請使用最新的 Foundry Local 編譯指南及其支援的操作指南。

---

## 實驗練習

### 練習 1：安裝 ONNX Runtime GenAI Model Builder

安裝包含 model builder 工具的 ONNX Runtime GenAI 套件：

```bash
pip install onnxruntime-genai
```

檢查 model builder 是否可用，以確認安裝成功：

```bash
python -m onnxruntime_genai.models.builder --help
```

你應該會看到列出參數的說明輸出，例如 `-m` (模型名稱), `-o` (輸出路徑), `-p` (精度)以及 `-e` (執行提供者).

> **注意:** Model Builder 依賴 PyTorch、Transformers、ONNX IR 和其他套件。單獨安裝 `onnxruntime-genai` 套件可能不會安裝這些 model builder 依賴項。如果說明命令顯示缺少模組，請從你認可的套件來源安裝所需依賴項，然後重試。

只從你信任的來源下載模型，並查看其授權條款。Model Builder 的 `hf_remote=true` 選項會允許執行模型提供的程式碼；除非你已審查並信任該程式碼，否則請保持停用。請參閱 [model builder 文件](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### 練習 2：為 CPU 編譯 Qwen3-0.6B

執行以下命令，從 Hugging Face 下載 Qwen3-0.6B 模型，並使用 int4 量化為 CPU 推論進行編譯：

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

#### 各參數的作用

| 參數 | 用途 | 使用的值 |
|-----------|---------|------------|
| `-m` | Hugging Face 模型 ID 或本機目錄路徑 | `Qwen/Qwen3-0.6B` |
| `-o` | 儲存已編譯 ONNX 模型的目錄 | `models/qwen3` |
| `-p` | 編譯時套用的量化精度 | `int4` |
| `-e` | ONNX Runtime 執行提供者 (目標硬件) | `cpu` |
| `--extra_options hf_token=false` | 略過 Hugging Face 驗證 (適用於公開模型) | `hf_token=false` |

編譯時間和記憶體用量取決於硬件、模型和 model builder 版本。

命令完成後，你應該會看到一個 `models/qwen3` 目錄，內含已編譯模型檔案。請驗證輸出：

```bash
ls models/qwen3
```

檢查是否有 `genai_config.json`、ONNX 模型資產和 tokenizer 設定。名稱和支援檔案可能因模型和 model builder 版本而異。

---

### 練習 3：為 GPU 編譯 (選做)

如果你有支援 CUDA 的 NVIDIA GPU，可以編譯 GPU 最佳化版本，以加快推論速度：

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **注意:** GPU 編譯需要 `onnxruntime-gpu` 和正常運作的 CUDA 安裝。如果未具備這些條件，model builder 會回報錯誤。你可以跳過此練習，繼續使用 CPU 版本。

#### 硬件專用編譯參考

| 目標 | 執行提供者 (`-e`) | 建議精度 (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` 或 `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` 或 `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### 精度取捨

| 精度 | 大小 | 注意事項 |
|-----------|------|----------------|
| `fp32` | 較大 | 基準；請在你的硬件上比較 |
| `fp16` | 比 fp32 小 | 通常適合支援的 GPU 硬件 |
| `int8` | 權重較小 | 請測量你的模型的品質和速度 |
| `int4` | 權重較小 | 請測量你的模型的品質和速度 |

不同模型和裝置的量化效果和效能可能各有不同。請基準測試你的模型和執行提供者所支援的選項。

對於支援的 CUDA 設定，builder 亦提供 `--extra_options use_cuda_bf16=true` 選項，可使用 BF16 輸入和輸出類型。請查閱 [builder 參考文件](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) 了解模型和版本限制；BF16 並非以上 `-p` 值的通用替代方案。

---

### 練習 4：檢查模型設定

已編譯目錄應包含 `genai_config.json` 以及模型的 tokenizer 和聊天範本檔案。實際檔案和範本格式視乎模型和轉換工具而定。如果輸出不同，請查閱 [最新的編譯指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 。

#### 步驟 1：檢查已編譯的輸出

列出已編譯模型目錄的內容：

```bash
ls models/qwen3
```

檢查是否有產生的 ONNX 資產、 `genai_config.json`以及 tokenizer 檔案。未必會有獨立的聊天範本檔案。

#### 步驟 2：建立供 SDK 探索快取使用的中繼資料

最新的編譯指南會使用 `inference_model.json` 檔案，為供 SDK 探索快取使用的已編譯模型命名。請在存放庫根目錄建立名為 `generate_model_metadata.py` **的 Python 指令碼**:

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

在存放庫根目錄執行指令碼：

```bash
python generate_model_metadata.py
```

此 `Name` 會在 SDK 快取範例中識別已編譯模型。練習 6 中的 CLI 註冊亦會使用這個唯一名稱，避免與目錄中的 `qwen3-0.6b` 模型混淆。

#### 步驟 3：驗證設定

開啟 `models/qwen3/inference_model.json` 並確認其中包含 `Name` 欄位。模型的 tokenizer 和聊天範本檔案與此中繼資料分開存放。

---

### 練習 5：驗證模型目錄結構

Model Builder 會將所有已編譯檔案直接放入你指定的輸出目錄。請確認最終結構正確：

```bash
ls models/qwen3
```

目錄可能會包含以下檔案；名稱和支援資產視乎 builder 和模型而定：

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

CLI 需要一個包含 `genai_config.json` 及其模型資產的相容目錄。

---

### 練習 6：使用 CLI 註冊模型

使用不同的模型 ID 註冊已編譯資料夾。註冊會參照現有檔案，不會將檔案複製到快取：

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

檢查已註冊的模型：

```bash
foundry model info qwen3-workshop:1
```

註冊仍在使用期間，請勿移動已編譯目錄。 `foundry cache cd` 會變更快取目錄；不會註冊模型。

---

### 練習 7：使用 CLI 執行自訂模型

使用已註冊的模型 ID 啟動互動式聊天工作階段：

```bash
foundry run qwen3-workshop:1 --verbose
```

旗標 `--verbose` 會顯示額外的診斷資訊，首次測試自訂模型時尤其有用。如果模型成功載入，你會看到互動式提示符。試着傳送幾則訊息：

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

輸入 `exit` 或按 `Ctrl+C` 以結束工作階段。

> **疑難排解:** 如果模型無法載入，請檢查以下事項：
> - `genai_config.json` 檔案已由模型建置工具產生。
> - 已編譯的資料夾仍位於傳遞給以下項目的路徑： `foundry model register`.
> - ONNX 模型檔案位於正確的目錄中。
> - 有足夠的可用 RAM 供模型、執行階段及所選執行提供者使用。
> - 如果模型輸出 `<think>...</think>` 標籤，請查看該模型專屬的文件及聊天範本，了解支援的思考設定。

---

### 練習 8：透過 REST API 查詢自訂模型

如果你已退出練習 7 的互動式工作階段，模型可能已不再載入。請先啟動 Foundry Local 服務並載入模型：

```bash
foundry server start
foundry model load qwen3-workshop:1
```

檢查服務正在使用哪個連接埠：

```bash
foundry server status
```

然後傳送請求 (如果連接埠不同，請將 `5273` 替換為實際的連接埠):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows 注意事項:** 上述 `curl` 指令使用 bash 語法。在 Windows 上，請改用以下 PowerShell `Invoke-RestMethod` 指令程式。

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

### 練習 9：使用 OpenAI SDK 搭配自訂模型

你可以使用與內建模型完全相同的 OpenAI SDK 程式碼連接自訂模型 (參閱 [第 3 部分](part3-sdk-and-apis.md))。唯一的分別是模型名稱。

在每個範例中，將 `5273` 替換為練習 8 中由 `foundry server status` 回報的連接埠。傳送請求時，請保持服務運行及已註冊模型處於載入狀態。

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

> **重點:** 相容的已註冊模型使用相同的本機 API。個別模型支援的功能和請求參數可能不同。

---

### 練習 10：使用 Foundry Local SDK 測試自訂模型

CLI 註冊和 SDK 管理的模型目錄是尋找自訂模型的兩種不同方式。要探索由 SDK 管理的推論，請使用 Python、JavaScript 或 C# 範例，見 [現行編譯指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

將 SDK 的模型快取目錄設為已編譯模型目錄的 <strong>上層</strong> 目錄，從快取模型中選擇 `qwen3-workshop:1` ，並在使用後卸載。指南範例使用不同的模型名稱和路徑，因此請按此練習調整兩者。SDK 快取探索及 Qwen3 轉換尚未在此工作坊中重新進行端對端驗證。

---

## 選擇要編譯的模型

本實驗室使用 Qwen3-0.6B 作為參考範例，因為它體積小、編譯快，並可根據 Apache 2.0 授權免費使用。不過，你也可以編譯許多其他模型。以下是一些建議：

| 模型 | Hugging Face ID | 參數 | 授權 | 備註 |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | 體積非常小、編譯快，適合測試 |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | 品質較佳，編譯仍然快速 |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | 品質優良，需要更多 RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | 需要在 Hugging Face 接受授權條款 |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | 品質高，但下載量較大，編譯時間較長 |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | 已收錄於 Foundry Local 目錄 (適合用作比較) |

> **授權提醒:** 使用模型前，務必在 Hugging Face 檢查其授權條款。部分模型 (例如 Llama) 要求你在下載前接受授權協議，並使用 `huggingface-cli login` 進行驗證。

---

## 概念：何時使用自訂模型

| 情境 | 為何要自行編譯？ |
|----------|----------------------|
| <strong>所需模型不在目錄中</strong> | Foundry Local 目錄經過精選。如果想要的模型不在清單中，可自行編譯。 |
| <strong>微調模型</strong> | 如果你已使用特定領域的資料微調模型，就需要編譯自己的權重。 |
| <strong>特定量化需求</strong> | 你可能需要與目錄預設值不同的精度或量化策略。 |
| <strong>較新的模型版本</strong> | 當新模型在 Hugging Face 發佈時，可能尚未收錄於 Foundry Local 目錄。自行編譯即可立即使用。 |
| <strong>研究與實驗</strong> | 在決定生產環境使用的模型之前，先在本機試驗不同的模型架構、大小或設定。 |

---

## 總結

在本實驗室中，你學會了如何：

| 步驟 | 完成的事項 |
|------|-------------|
| 1 | 安裝 ONNX Runtime GenAI 模型建置工具 |
| 2 | 將 Hugging Face 上的 `Qwen/Qwen3-0.6B` 編譯成經最佳化的 ONNX 模型 |
| 3 | 建立供 SDK 快取探索使用的模型中繼資料 |
| 4 | 透過 CLI 註冊已編譯的模型 |
| 5 | 透過 CLI 使用自訂模型進行互動式聊天 |
| 6 | 透過相容 OpenAI 的 REST API 查詢模型 |
| 7 | 使用 OpenAI SDK 從 Python、JavaScript 和 C# 進行連接 |
| 8 | 探索適用於自訂模型的現行 SDK 範例 |

相容模型需要受支援的架構、ONNX Runtime GenAI 資產及適當設定。相容 OpenAI 的 API 讓用戶端可透過本機服務使用已註冊的模型。

---

## 重點摘要

| 概念 | 詳情 |
|---------|--------|
| ONNX Runtime GenAI 模型建置工具 | 以單一指令將 Hugging Face 模型轉換為 ONNX 格式並進行量化 |
| ONNX 格式 | Foundry Local 需要具備 ONNX Runtime GenAI 設定的 ONNX 模型 |
| 聊天範本 | 模型的 tokenizer 和範本定義了提示的格式 |
| 硬件目標 | 視乎硬件，為 CPU、NVIDIA GPU (CUDA)、DirectML (Windows GPU)或 WebGPU 編譯 |
| 量化 | 較低精度 (int4) 可減少大小並提高速度，但會犧牲部分準確度；fp16 在 GPU 上可保持高品質 |
| API 相容性 | 自訂模型與內建模型使用相同的相容 OpenAI API |
| Foundry Local SDK | 設定 SDK 的快取或本機目錄，以探索自訂模型 |

---

## 延伸閱讀

| 資源 | 連結 |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local 自訂模型指南 | [為 Foundry Local 編譯模型](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 模型系列 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive 文件 | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## 後續步驟

繼續閱讀 [第 11 部分：使用本機模型呼叫工具](part11-tool-calling.md) ，了解如何讓本機模型呼叫外部函數。

[← 第 9 部分：Whisper 語音轉錄](part9-whisper-voice-transcription.md) | [第 11 部分：工具呼叫 →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->