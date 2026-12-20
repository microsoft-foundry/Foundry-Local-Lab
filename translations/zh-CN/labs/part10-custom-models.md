![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 10 部分：在 Foundry Local 中使用自定义模型或 Hugging Face 模型

> **目标:** 探索如何将兼容的 Hugging Face 模型编译为 ONNX 格式、在 Foundry Local 中注册，并使用 CLI 和兼容 OpenAI 的 API。

## 概述

Foundry Local 附带预编译模型目录，但你并不局限于该列表。Hugging Face 上提供的某些语言模型，或以 PyTorch [Hugging Face](https://huggingface.co/) 或本地 / Safetensors 格式存储的模型，可以转换为兼容的 ONNX Runtime GenAI 模型。是否支持取决于模型架构、转换工具和目标硬件。

以下练习将介绍 **ONNX Runtime GenAI Model Builder**. Microsoft 还记录了 [用于模型编译的 Olive](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 并建议查看最新的特定模型方案。转换命令和支持的架构可能会随版本变化。

本实验使用 Hugging Face 上的 **Qwen/Qwen3-0.6B** 作为示例。该示例需要下载模型，且尚未针对所有当前版本的 model builder 重新验证。如果转换失败，请在继续之前查阅最新的 [Foundry Local 编译指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 和模型方案。

---

## 学习目标

完成本实验后，你将能够：

- 说明自定义模型编译的用途，以及何时可能需要它
- 安装 ONNX Runtime GenAI model builder
- 使用单条命令将 Hugging Face 模型编译为经过优化的 ONNX 格式
- 了解关键编译参数 (执行提供程序、精度)
- 创建用于 SDK 缓存发现的模型元数据
- 使用 Foundry Local CLI 注册兼容的编译后模型
- 使用 CLI、REST API 和 OpenAI SDK 对自定义模型运行推理

---

## 先决条件

| 要求 | 详细信息 |
|-------------|---------|
| **Foundry Local CLI** | 已安装，并在你的 `PATH` ([第 1 部分](part1-getting-started.md)) |
| **Python 3.11–3.14** | 本研讨会支持的 Python 版本范围；model builder 也有自己的版本要求 |
| **pip** | Python 包管理器 |
| <strong>磁盘空间</strong> | 至少有 5 GB 可用空间，用于存放源模型和编译后的模型文件 |
| **Hugging Face 帐户** | 有些模型需要先接受许可协议才能下载。Qwen3-0.6B 使用 Apache 2.0 许可，可免费获取。 |

---

## 环境设置

模型编译需要安装几个较大的 Python 包 (PyTorch、ONNX Runtime GenAI、Transformers)。请创建专用虚拟环境，避免这些包影响系统 Python 或其他项目。

```bash
# From the repository root
python -m venv .venv
```

激活环境：

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

升级 pip，以避免依赖项解析问题：

```bash
python -m pip install --upgrade pip
```

> **提示:** 如果你已在之前的实验中创建了 `.venv` ，可以重复使用。只需确保在继续之前已激活它。

---

## 概念：编译流程

Foundry Local 要求模型采用 ONNX 格式，并包含 ONNX Runtime GenAI 配置。Hugging Face 上的大多数开源模型以 PyTorch 或 Safetensors 权重形式分发，因此需要进行转换。

![自定义模型编译流程](../../../images/custom-model-pipeline.svg)

### Model Builder 的作用是什么？

1. **从 Hugging Face** 下载源模型 (，或从本地路径读取).
2. <strong>将</strong> PyTorch / 或 Safetensors 权重转换为 ONNX 格式。
3. <strong>将模型</strong> 量化 (为较低精度) （例如 int4），以减少内存用量并提高吞吐量。
4. <strong>生成</strong> ONNX Runtime GenAI 配置 (`genai_config.json`)、聊天模板 (`chat_template.jinja`)以及所有分词器文件，以便 Foundry Local 加载并提供模型服务。

### ONNX Runtime GenAI Model Builder 与 Microsoft Olive

你可能会看到将 **Microsoft Olive** 作为模型优化替代工具的相关介绍。两种工具都能生成 ONNX 模型，但用途不同，权衡也各不相同：

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| <strong>软件包</strong> | `onnxruntime-genai` | `olive-ai` |
| <strong>主要用途</strong> | 为 ONNX Runtime GenAI 推理转换并量化生成式 AI 模型 | 端到端模型优化框架，支持多种后端和硬件目标 |
| <strong>易用性</strong> | 单条命令——一步完成转换和量化 | 基于工作流——可通过 YAML 配置多阶段处理流程/JSON |
| <strong>输出格式</strong> | ONNX Runtime GenAI 格式 | 通用 ONNX、ONNX Runtime GenAI 或其他格式，具体取决于工作流 |
| <strong>硬件目标</strong> | CPU、CUDA、DirectML、TensorRT RTX、WebGPU | CPU、CUDA、DirectML、TensorRT、Qualcomm QNN 等 |
| <strong>量化选项</strong> | int4、int8、fp16、fp32 | int4 (AWQ、GPTQ、RTN)、int8、fp16，以及图优化、逐层调优 |
| <strong>模型范围</strong> | 生成式 AI 模型 (LLM、SLM) | 任何可转换为 ONNX 的模型 (视觉、NLP、音频、多模态) |
| <strong>最适合</strong> | 快速编译单个模型以进行本地推理 | 需要精细优化控制的生产流程 |
| <strong>依赖项占用</strong> | 中等 (PyTorch、Transformers、ONNX Runtime) | 较大 (增加 Olive 框架以及各工作流的可选附加项) |
| **与 Foundry Local 的集成** | 需要兼容的资源并进行注册 | 取决于所选方案和输出格式 |

> **注意:** Model Builder 的输出和硬件支持因版本和模型而异。当前的 [Foundry Local 编译指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 使用 Olive；请查阅该指南以及 [Olive 文档](https://microsoft.github.io/Olive/) 以了解最新的转换流程。检查时，编译指南中链接的方案存储库无法访问。

> **注意:** 本实验中的 Qwen3 转换和后续注册尚未使用当前工具进行端到端重新验证。如果操作失败，请使用最新的 Foundry Local 编译指南及其支持的方案。

---

## 实验练习

### 练习 1：安装 ONNX Runtime GenAI Model Builder

安装包含 model builder 工具的 ONNX Runtime GenAI 包：

```bash
pip install onnxruntime-genai
```

检查 model builder 是否可用，以验证安装：

```bash
python -m onnxruntime_genai.models.builder --help
```

你应该会看到列出参数的帮助输出，例如 `-m` (模型名称), `-o` (输出路径), `-p` (精度)和 `-e` (执行提供程序).

> **注意:** Model Builder 依赖 PyTorch、Transformers、ONNX IR 等包。仅安装 `onnxruntime-genai` 包可能不会安装这些 builder 依赖项。如果帮助命令提示缺少模块，请从经批准的包源安装所需依赖项，然后重试。

仅从可信来源下载模型，并检查其许可协议。Builder 的 `hf_remote=true` 选项允许运行模型提供的代码；除非你已审查并信任这些代码，否则请保持禁用。请参阅 [builder 文档](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### 练习 2：为 CPU 编译 Qwen3-0.6B

运行以下命令，从 Hugging Face 下载 Qwen3-0.6B 模型，并使用 int4 量化为 CPU 推理进行编译：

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

#### 各参数的作用

| 参数 | 用途 | 使用的值 |
|-----------|---------|------------|
| `-m` | Hugging Face 模型 ID 或本地目录路径 | `Qwen/Qwen3-0.6B` |
| `-o` | 用于保存编译后 ONNX 模型的目录 | `models/qwen3` |
| `-p` | 编译时应用的量化精度 | `int4` |
| `-e` | ONNX Runtime 执行提供程序 (目标硬件) | `cpu` |
| `--extra_options hf_token=false` | 跳过 Hugging Face 身份验证 (适用于公开模型) | `hf_token=false` |

编译时间和内存用量取决于硬件、模型和 builder 版本。

命令完成后，你应该会看到一个 `models/qwen3` 目录，其中包含编译后的模型文件。验证输出：

```bash
ls models/qwen3
```

检查是否存在 `genai_config.json`、ONNX 模型资源和分词器配置。名称和支持文件可能因模型和 builder 版本而异。

---

### 练习 3：为 GPU 编译 (可选)

如果你有支持 CUDA 的 NVIDIA GPU，可以编译 GPU 优化版本，以加快推理速度：

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **注意:** GPU 编译需要 `onnxruntime-gpu` 以及可正常工作的 CUDA 安装。如果缺少这些条件，model builder 会报错。你可以跳过本练习，继续使用 CPU 版本。

#### 特定硬件编译参考

| 目标 | 执行提供程序 (`-e`) | 建议精度 (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` 或 `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` 或 `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### 精度权衡

| 精度 | 大小 | 注意事项 |
|-----------|------|----------------|
| `fp32` | 较大 | 基准；请在你的硬件上进行比较 |
| `fp16` | 比 fp32 小 | 通常适用于受支持的 GPU 硬件 |
| `int8` | 权重较小 | 请针对你的模型测量质量和速度 |
| `int4` | 权重较小 | 请针对你的模型测量质量和速度 |

不同模型和设备上的量化对质量和性能的影响各不相同。请对你的模型和执行提供程序所支持的选项进行基准测试。

对于受支持的 CUDA 配置，builder 还提供 `--extra_options use_cuda_bf16=true` 用于 BF16 输入和输出类型。请查看 [builder 参考文档](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) 了解模型和版本限制；BF16 并不能普遍替代上文的 `-p` 值。

---

### 练习 4：检查模型配置

编译后的目录应包含 `genai_config.json` 以及模型的分词器和聊天模板文件。具体文件和模板格式取决于模型和转换工具。如果输出不同，请查看 [最新编译指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 。

#### 步骤 1：检查编译后的输出

列出编译后模型目录的内容：

```bash
ls models/qwen3
```

检查生成的 ONNX 资源、 `genai_config.json`以及分词器文件。可能不会有单独的聊天模板文件。

#### 步骤 2：创建用于 SDK 缓存发现的元数据

当前的编译指南使用一个 `inference_model.json` 文件，为 SDK 缓存发现命名编译后的模型。在仓库根目录中创建名为 `generate_model_metadata.py` **的 Python 脚本**:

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

从仓库根目录运行该脚本：

```bash
python generate_model_metadata.py
```

该 `Name` 用于在 SDK 缓存示例中标识编译后的模型。练习 6 中的 CLI 注册也会使用此唯一名称，以免与目录中的 `qwen3-0.6b` 模型混淆。

#### 步骤 3：验证配置

打开 `models/qwen3/inference_model.json` 并确认其中包含 `Name` 字段。模型的分词器和聊天模板文件与此元数据是分开的。

---

### 练习 5：验证模型目录结构

Model Builder 会将所有编译后的文件直接放入你指定的输出目录。请验证最终结构是否正确：

```bash
ls models/qwen3
```

目录中可能包含如下文件；具体名称和支持资源取决于 builder 和模型：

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

CLI 需要一个兼容目录，其中包含 `genai_config.json` 及其模型资源。

---

### 练习 6：通过 CLI 注册模型

使用不同的模型 ID 注册编译后的文件夹。注册会引用现有文件，不会将其复制到缓存中：

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

检查已注册的模型：

```bash
foundry model info qwen3-workshop:1
```

在使用注册期间，请勿移动编译后的目录。 `foundry cache cd` 只会更改缓存目录；它不会注册模型。

---

### 练习 7：使用 CLI 运行自定义模型

使用你注册的模型 ID 启动交互式聊天会话：

```bash
foundry run qwen3-workshop:1 --verbose
```

该 `--verbose` 标志会显示更多诊断信息，这在首次测试自定义模型时很有帮助。如果模型成功加载，你会看到交互式提示符。试着发送几条消息：

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

输入 `exit` 或按 `Ctrl+C` 结束会话。

> **故障排除:** 如果模型无法加载，请检查以下事项：
> - 该 `genai_config.json` 文件由模型生成器生成。
> - 编译后的文件夹仍位于传递给 `foundry model register`.
> - ONNX 模型文件位于正确的目录中。
> - 可用 RAM 足以供模型、运行时和所选执行提供程序使用。
> - 如果模型输出 `<think>...</think>` 标签，请查看该模型专属的文档和聊天模板，了解支持的思考设置。

---

### 练习 8：通过 REST API 查询自定义模型

如果你已退出练习 7 中的交互式会话，模型可能已不再加载。请先启动 Foundry Local 服务并加载模型：

```bash
foundry server start
foundry model load qwen3-workshop:1
```

检查服务正在使用哪个端口：

```bash
foundry server status
```

然后发送请求 (替换 `5273` 如果端口不同，请使用实际端口):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows 注意事项:** 上面的 `curl` 命令使用 Bash 语法。在 Windows 上，请改用下面的 PowerShell `Invoke-RestMethod` 命令。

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

### 练习 9：通过 OpenAI SDK 使用自定义模型

你可以使用与内置模型完全相同的 OpenAI SDK 代码连接自定义模型 (请参阅 [第 3 部分](part3-sdk-and-apis.md))。唯一的区别是模型名称。

在每个示例中，将 `5273` 替换为 `foundry server status` 在练习 8 中报告的端口。发送请求时，请保持服务运行并确保已加载注册的模型。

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

> **要点:** 兼容的注册模型使用相同的本地 API。不同模型支持的功能和请求参数可能有所不同。

---

### 练习 10：使用 Foundry Local SDK 测试自定义模型

通过 CLI 注册模型和使用由 SDK 管理的模型目录，是查找自定义模型的两种不同方式。要探索由 SDK 管理的推理，请使用 Python、JavaScript 或 C# 示例，参阅 [当前的编译指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

。将 SDK 的模型缓存目录设置为已编译模型目录的 <strong>父目录</strong> ，从缓存模型中选择 `qwen3-workshop:1` ，并在使用后卸载该模型。指南中的示例使用了不同的模型名称和路径，因此请根据本练习进行调整。对于本次工作坊，尚未端到端重新验证 SDK 缓存发现和 Qwen3 转换。

---

## 选择要编译的模型

本实验使用 Qwen3-0.6B 作为参考示例，因为它体积小、编译速度快，并且依据 Apache 2.0 许可证免费提供。不过，你也可以编译许多其他模型。以下是一些建议：

| 模型 | Hugging Face ID | 参数量 | 许可证 | 备注 |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | 体积很小，编译速度快，适合测试 |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | 质量更好，编译速度仍然很快 |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | 质量出色，但需要更多 RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | 需要在 Hugging Face 上接受许可证 |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | 质量高，但下载量更大且编译时间更长 |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | 已在 Foundry Local 目录中 (适合用于比较) |

> **许可证提醒:** 使用模型前，请务必在 Hugging Face 上查看其许可证。有些模型 (例如 Llama) 要求你接受许可证协议，并通过 `huggingface-cli login` 进行身份验证，然后才能下载。

---

## 概念：何时使用自定义模型

| 场景 | 自行编译的原因 |
|----------|----------------------|
| <strong>目录中没有你需要的模型</strong> | Foundry Local 目录经过精心筛选。如果目录中没有你想要的模型，可以自行编译。 |
| <strong>微调模型</strong> | 如果你使用特定领域的数据微调了模型，就需要自行编译模型权重。 |
| <strong>特定的量化要求</strong> | 你可能需要采用不同于目录默认设置的精度或量化策略。 |
| <strong>较新的模型版本</strong> | Hugging Face 上发布新模型时，它可能尚未收录在 Foundry Local 目录中。自行编译即可立即使用该模型。 |
| <strong>研究与实验</strong> | 在确定用于生产环境的方案之前，先在本地试用不同的模型架构、大小或配置。 |

---

## 总结

在本实验中，你学会了如何：

| 步骤 | 完成的操作 |
|------|-------------|
| 1 | 安装 ONNX Runtime GenAI 模型生成器 |
| 2 | 将 Hugging Face 上的 `Qwen/Qwen3-0.6B` 编译为优化后的 ONNX 模型 |
| 3 | 创建用于 SDK 缓存发现的模型元数据 |
| 4 | 通过 CLI 注册编译后的模型 |
| 5 | 通过 CLI 使用自定义模型进行交互式聊天 |
| 6 | 通过兼容 OpenAI 的 REST API 查询模型 |
| 7 | 从 Python、JavaScript 和 C# 使用 OpenAI SDK 进行连接 |
| 8 | 探索当前面向自定义模型的 SDK 示例 |

兼容模型需要采用受支持的架构，并具备 ONNX Runtime GenAI 资源及适当的配置。兼容 OpenAI 的 API 允许客户端通过本地服务使用已注册的模型。

---

## 要点

| 概念 | 详情 |
|---------|--------|
| ONNX Runtime GenAI 模型生成器 | 通过单条命令将 Hugging Face 模型转换为 ONNX 格式并进行量化 |
| ONNX 格式 | Foundry Local 要求使用带有 ONNX Runtime GenAI 配置的 ONNX 模型 |
| 聊天模板 | 模型的分词器和模板用于说明如何设置提示的格式 |
| 硬件目标 | 针对 CPU、NVIDIA GPU (CUDA)、DirectML (Windows GPU)或 WebGPU 进行编译，具体取决于你的硬件 |
| 量化 | 较低的精度 (int4) 可减小模型体积并提升速度，但会牺牲部分准确度；fp16 则能在 GPU 上保持较高质量 |
| API 兼容性 | 自定义模型使用与内置模型相同的兼容 OpenAI 的 API |
| Foundry Local SDK | 配置 SDK 的缓存或本地目录，以发现自定义模型 |

---

## 延伸阅读

| 资源 | 链接 |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local 自定义模型指南 | [为 Foundry Local 编译模型](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 模型系列 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive 文档 | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## 后续步骤

继续阅读 [第 11 部分：使用本地模型调用工具](part11-tool-calling.md) ，了解如何让本地模型调用外部函数。

[← 第 9 部分：Whisper 语音转录](part9-whisper-voice-transcription.md) | [第 11 部分：工具调用 →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->