![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 10: How to Use Custom or Hugging Face Models with Foundry Local

> **Goal:** Learn how to compile compatible Hugging Face model into ONNX format, register am with Foundry Local, and use CLI plus OpenAI-compatible API.

## Overview

Foundry Local come with catalogue of models wey don compile already, but you no dey limited to that list. Some language models wey dey available for [Hugging Face](https://huggingface.co/) or wey you store for local PyTorch / Safetensors format fit convert to ONNX Runtime GenAI model wey compatible. Support depend on model architecture, conversion tools, and target hardware.

The exercises below go explore **ONNX Runtime GenAI Model Builder**. Microsoft also get documentation for [Olive for model compilation](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) and e recommend make you check the latest recipes for each model. Conversion commands and supported architectures fit change between releases.

This lab dey use **Qwen/Qwen3-0.6B** from Hugging Face as example. This example need model download, and dem never recheck am with every current model-builder release. If conversion no work, check the current [Foundry Local compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) and the model recipe before you continue.

---

## Learning Objectives

Before this lab finish, you go fit:

- Explain why custom model compilation useful and when you fit need am
- Install the ONNX Runtime GenAI model builder
- Compile Hugging Face model to optimized ONNX format with one command
- Understand the main compilation parameters (execution provider, precision)
- Create model metadata make SDK fit discover cache
- Register compatible compiled model with Foundry Local CLI
- Run inference with the custom model using CLI, REST API, and OpenAI SDK

---

## Prerequisites

| Requirement | Details |
|-------------|---------|
| **Foundry Local CLI** | Don install am and e dey your `PATH` ([Part 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | The Python range wey this workshop support; the builder get im own version requirements too |
| **pip** | Python package manager |
| **Disk space** | At least 5 GB free space for the source files and compiled model files |
| **Hugging Face account** | Some models need you to accept licence before you download dem. Qwen3-0.6B use Apache 2.0 licence and anybody fit use am free. |

---

## Environment Setup

Model compilation need several big Python packages (PyTorch, ONNX Runtime GenAI, Transformers). Create separate virtual environment so dem no go disturb your system Python or other projects.

```bash
# From the repository root
python -m venv .venv
```

Activate the environment:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Upgrade pip to prevent dependency resolution wahala:

```bash
python -m pip install --upgrade pip
```

> **Tip:** If you already get one `.venv` from earlier labs, you fit use am again. Just make sure say e don activate before you continue.

---

## Concept: The Compilation Pipeline

Foundry Local need models for ONNX format with ONNX Runtime GenAI configuration. Most open-source models for Hugging Face dey distributed as PyTorch or Safetensors weights, so dem need conversion step.

![Custom model compilation pipeline](../../../images/custom-model-pipeline.svg)

### Wetin the Model Builder dey do?

1. **E download** the source model from Hugging Face (or e read am from local path).
2. **E convert** the PyTorch / Safetensors weights to ONNX format.
3. **E quantize** the model to lower precision (for example, int4) to reduce memory use and improve throughput.
4. **E produce** the ONNX Runtime GenAI configuration (`genai_config.json`), the chat template (`chat_template.jinja`), and all tokenizer files so Foundry Local fit load and serve the model.

### ONNX Runtime GenAI Model Builder vs Microsoft Olive

You fit see references to **Microsoft Olive** as another tool for model optimization. Both tools fit produce ONNX models, but dem get different purposes and trade-offs:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Package** | `onnxruntime-genai` | `olive-ai` |
| **Main purpose** | Convert and quantize generative AI models for ONNX Runtime GenAI inference | End-to-end model optimization framework wey support many backends and hardware targets |
| **How easy e be to use** | One command — convert and quantize in one step | Workflow-based — configurable multi-pass pipelines with YAML/JSON |
| **Output format** | ONNX Runtime GenAI format | Generic ONNX, ONNX Runtime GenAI, or other formats depending on workflow |
| **Hardware targets** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN, and more |
| **Quantization options** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, plus graph optimizations and layer-by-layer tuning |
| **Model scope** | Generative AI models (LLMs, SLMs) | Any model wey fit convert to ONNX (vision, NLP, audio, multimodal) |
| **Best for** | Quick compilation of one model for local inference | Production pipelines wey need detailed control over optimization |
| **Dependency size** | Medium (PyTorch, Transformers, ONNX Runtime) | Bigger (e add Olive framework and optional extras for each workflow) |
| **Foundry Local integration** | E need compatible assets and registration | E depend on the recipe wey you choose and the output format |

> **Note:** Model Builder output and hardware support dey change according to version and model. The current [Foundry Local compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) dey use Olive; check am and the [Olive documentation](https://microsoft.github.io/Olive/) to find current conversion method. The recipe repository wey the compilation guide link to no dey available when we check am.

> **Note:** Dem never recheck the Qwen3 conversion and the registration wey follow am in this lab from beginning to end with the current tools. If dem no work, use the current Foundry Local compilation guide and the recipe wey e support.

---

## Lab Exercises

### Exercise 1: Install the ONNX Runtime GenAI Model Builder

Install the ONNX Runtime GenAI package, wey include the model builder tool:

```bash
pip install onnxruntime-genai
```

Check say the installation work by confirming say model builder dey available:

```bash
python -m onnxruntime_genai.models.builder --help
```

You suppose see help output wey list parameters like `-m` (model name), `-o` (output path), `-p` (precision), and `-e` (execution provider).

> **Note:** The model builder depend on PyTorch, Transformers, ONNX IR, and other packages. The `onnxruntime-genai` package by itself fit no install these builder dependencies. If the help command report say module dey miss, install the dependencies wey you need from approved package source, then try again.

Only download models from sources wey you trust, and check their licences. The builder `hf_remote=true` option allow code wey model provide to run; leave am off unless you don review and trust that code. Check the [builder documentation](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Exercise 2: Compile Qwen3-0.6B for CPU

Run this command to download Qwen3-0.6B model from Hugging Face and compile am for CPU inference with int4 quantization:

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

#### Wetin Each Parameter Dey Do

| Parameter | Purpose | Value wey dem use |
|-----------|---------|------------|
| `-m` | Hugging Face model ID or path to local directory | `Qwen/Qwen3-0.6B` |
| `-o` | Directory wey go store the compiled ONNX model | `models/qwen3` |
| `-p` | Quantization precision wey dem apply during compilation | `int4` |
| `-e` | ONNX Runtime execution provider (target hardware) | `cpu` |
| `--extra_options hf_token=false` | Skip Hugging Face authentication (e dey fine for public models) | `hf_token=false` |

Compilation time and memory use depend on hardware, model, and builder version.

After the command finish, you suppose see `models/qwen3` directory wey contain the compiled model files. Check the output:

```bash
ls models/qwen3
```

Check for `genai_config.json`, ONNX model assets, and tokenizer configuration. Names and supporting files fit differ according to model and builder version.

---

### Exercise 3: Compile for GPU (Optional)

If you get NVIDIA GPU with CUDA support, you fit compile GPU-optimized version for faster inference:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Note:** GPU compilation need `onnxruntime-gpu` and working CUDA installation. If dem no dey available, the model builder go show error. You fit skip this exercise and continue with CPU version.

#### Reference for Hardware-Specific Compilation

| Target | Execution Provider (`-e`) | Precision wey dem recommend (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` or `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` or `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Precision Trade-offs

| Precision | Size | Things to consider |
|-----------|------|----------------|
| `fp32` | Bigger | Baseline; compare am on your hardware |
| `fp16` | Smaller pass fp32 | E often fit supported GPU hardware |
| `int8` | Smaller weights | Measure quality and speed for your model |
| `int4` | Smaller weights | Measure quality and speed for your model |

Quantization fit affect quality and performance differently across models and devices. Test the options wey your model and execution provider support.

For CUDA configurations wey dem support, the builder also get `--extra_options use_cuda_bf16=true` for BF16 input and output types. Check the [builder reference](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) for model and version limits; BF16 no be replacement wey work everywhere instead of the `-p` values wey dey above.

---

### Exercise 4: Check model configuration

The compiled directory suppose contain `genai_config.json` and the tokenizer and chat-template files for the model. The exact files and template format depend on the model and conversion tool. Check the [current compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) if the output different.

#### Step 1: Check the Compiled Output

List the contents of the compiled model directory:

```bash
ls models/qwen3
```

Check for generated ONNX assets, `genai_config.json`, and tokenizer files. E fit no get separate chat-template file.

#### Step 2: Create metadata for SDK cache discovery

The current compilation guide dey use `inference_model.json` file to give compiled model name for SDK cache discovery. Create Python script wey dem call `generate_model_metadata.py` **for the repository root**:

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

Run the script from the repository root:

```bash
python generate_model_metadata.py
```

The `Name` dey identify compiled model for the SDK cache example. The CLI registration for Exercise 6 also dey use this unique name so e no go mix am up with model for the catalogue `qwen3-0.6b` model.

#### Step 3: Check the Configuration

Open `models/qwen3/inference_model.json` and confirm say e contain the `Name` field. The tokenizer and chat-template files for the model dey separate from this metadata.

---

### Exercise 5: Check the Model Directory Structure

The model builder dey put all compiled files directly inside the output directory wey you specify. Check say the final structure correct:

```bash
ls models/qwen3
```

The directory fit contain files like these; names and supporting assets depend on the builder and model:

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

The CLI need compatible directory wey contain `genai_config.json` and its model assets.

---

### Exercise 6: Register the model with the CLI

Register the compiled folder with different model ID. Registration dey point to the existing files; e no copy dem into the cache:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Check the registered model:

```bash
foundry model info qwen3-workshop:1
```

Leave the compiled directory where e dey while you dey use the registration. `foundry cache cd` e dey change the cache directory; e no register any model.

---

### Exercise 7: Run the Custom Model with the CLI

Start interactive chat session wit di model ID wey you register:

```bash
foundry run qwen3-workshop:1 --verbose
```

Di `--verbose` flag dey show extra diagnostic information, wey dey helpful when you dey test custom model for di first time. If di model load well, you go see interactive prompt. Try small messages:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Type `exit` or press `Ctrl+C` to end di session.

> **Troubleshooting:** If di model no load, check dis things:
> - Di `genai_config.json` file na di model builder generate am.
> - Di compiled folder still dey di path wey you pass give `foundry model register`.
> - Di ONNX model files dey di correct directory.
> - RAM wey dey available enough for di model, runtime, and execution provider wey you select.
> - If di model dey produce `<think>...</think>` tags, check di model-specific documentation and chat template to know which thinking settings e support.

---

### Exercise 8: Query di Custom Model through REST API

If you comot from di interactive session for Exercise 7, di model fit don unload. Start Foundry Local service and load di model first:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Check which port di service dey run on:

```bash
foundry server status
```

After dat, send request (replace `5273` with your actual port if e different):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows note:** Di `curl` command wey dey above use bash syntax. For Windows, use PowerShell `Invoke-RestMethod` cmdlet wey dey below instead.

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

### Exercise 9: Use di Custom Model with OpenAI SDK

You fit connect to your custom model using exactly di same OpenAI SDK code wey you use for built-in models (see [Part 3](part3-sdk-and-apis.md)). Na only di model name different.

For each example, replace `5273` with di port wey `foundry server status` report for Exercise 8. Make di service dey run and di registered model dey loaded while you dey make di request.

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

> **Important point:** Registered models wey compatible dey use di same local API. Different models fit support different features and request parameters.

---

### Exercise 10: Test di Custom Model with Foundry Local SDK

CLI registration and SDK-managed model catalogue na two different ways to find custom model. To explore inference wey SDK manage, use Python, JavaScript or C# examples wey dey for di [current compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Set di SDK model-cache directory to di **parent** of your compiled model directory, choose `qwen3-workshop:1` from di cached models, and unload am after use. Di examples for di guide use different model name and path, so change both to match dis exercise. Dem never revalidate SDK cache discovery and di Qwen3 conversion from start reach end for dis workshop.

---

## How to Choose Model to Compile

We use Qwen3-0.6B as di reference example for dis lab because e small, quick to compile, and freely available under Apache 2.0 licence. But you fit compile plenty other models. See some suggestions here:

| Model | Hugging Face ID | Parameters | Licence | Notes |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Very small, quick to compile, good for testing |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Better quality, and still quick to compile |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Strong quality, e need more RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | You need to accept licence for Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | High quality, but download bigger and compilation longer |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | E don dey inside Foundry Local catalogue (e go help for comparison) |

> **Licence reminder:** Always check di model licence for Hugging Face before you use am. Some models (like Llama) need you to accept licence agreement and authenticate with `huggingface-cli login` before you download am.

---

## Concepts: When to Use Custom Models

| Situation | Why You Go Compile Your Own? |
|----------|----------------------|
| **Di model wey you need no dey for di catalogue** | Foundry Local catalogue get selected models. If di model wey you want no dey listed, compile am yourself. |
| **Fine-tuned models** | If you don fine-tune model with data for one specific area, you need to compile your own weights. |
| **Specific quantisation requirements** | You fit want precision or quantisation strategy wey different from di catalogue default. |
| **Newer model releases** | When dem release new model for Hugging Face, e fit never dey for Foundry Local catalogue. If you compile am yourself, you go get access straight away. |
| **Research and experimentation** | Try different model architectures, sizes, or configurations locally before you settle on one for production. |

---

## Summary

For dis lab, you learn how to:

| Step | Wetin You Do |
|------|-------------|
| 1 | Install ONNX Runtime GenAI model builder |
| 2 | Compile `Qwen/Qwen3-0.6B` from Hugging Face into optimised ONNX model |
| 3 | Create model metadata so SDK cache fit discover am |
| 4 | Register di compiled model with CLI |
| 5 | Run interactive chat with di custom model through CLI |
| 6 | Query di model through OpenAI-compatible REST API |
| 7 | Connect from Python, JavaScript, and C# using OpenAI SDK |
| 8 | Explore di current SDK examples for custom models |

Models wey compatible need supported architecture, ONNX Runtime GenAI assets, and correct configuration. OpenAI-compatible API let clients use registered model through local service.

---

## Main Points

| Concept | Details |
|---------|--------|
| ONNX Runtime GenAI Model Builder | E convert Hugging Face models to ONNX format with quantisation, all with one command |
| ONNX format | Foundry Local need ONNX models with ONNX Runtime GenAI configuration |
| Chat templates | Di model tokenizer and template describe how to format prompts |
| Hardware targets | Compile for CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU), or WebGPU, depending on your hardware |
| Quantisation | Lower precision (int4) decrease size and increase speed, but some accuracy fit reduce; fp16 keep high quality on GPUs |
| API compatibility | Custom models dey use di same OpenAI-compatible API as built-in models |
| Foundry Local SDK | Set up di SDK cache or local catalogue so e fit discover custom model |

---

## More to Read

| Resource | Link |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local custom model guide | [Compile models for Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 model family | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive documentation | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Next Steps

Continue to [Part 11: Tool Calling with Local Models](part11-tool-calling.md) to learn how to make your local models call external functions.

[← Part 9: Whisper Voice Transcription](part9-whisper-voice-transcription.md) | [Part 11: Tool Calling →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->