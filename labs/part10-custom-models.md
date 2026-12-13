![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 10: Using Custom or Hugging Face Models with Foundry Local

> **Goal:** Explore how to compile a compatible Hugging Face model into ONNX format, register it with Foundry Local, and use the CLI and an OpenAI-compatible API.

## Overview

Foundry Local ships with a catalogue of pre-compiled models, but you are not limited to that list. Some language models available on [Hugging Face](https://huggingface.co/) or stored locally in PyTorch / Safetensors format can be converted into a compatible ONNX Runtime GenAI model. Support depends on the model architecture, conversion tools and target hardware.

The exercises below explore the **ONNX Runtime GenAI Model Builder**. Microsoft also documents [Olive for model compilation](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) and recommends checking current model-specific recipes. Conversion commands and supported architectures can change between releases.

This lab uses **Qwen/Qwen3-0.6B** from Hugging Face as an example. The example requires a model download and has not been revalidated with every current model-builder release. If conversion fails, consult the current [Foundry Local compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) and the model's recipe before continuing.

---

## Learning Objectives

By the end of this lab you will be able to:

- Explain why custom model compilation is useful and when you might need it
- Install the ONNX Runtime GenAI model builder
- Compile a Hugging Face model to optimised ONNX format with a single command
- Understand the key compilation parameters (execution provider, precision)
- Create model metadata for SDK cache discovery
- Register a compatible compiled model with the Foundry Local CLI
- Run inference against the custom model using the CLI, REST API, and OpenAI SDK

---

## Prerequisites

| Requirement | Details |
|-------------|---------|
| **Foundry Local CLI** | Installed and on your `PATH` ([Part 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | The workshop's supported Python range; the builder also has its own version requirements |
| **pip** | Python package manager |
| **Disk space** | At least 5 GB free for the source and compiled model files |
| **Hugging Face account** | Some models require you to accept a licence before downloading. Qwen3-0.6B uses the Apache 2.0 licence and is freely available. |

---

## Environment Setup

Model compilation requires several large Python packages (PyTorch, ONNX Runtime GenAI, Transformers). Create a dedicated virtual environment so these do not interfere with your system Python or other projects.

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

Upgrade pip to avoid dependency resolution issues:

```bash
python -m pip install --upgrade pip
```

> **Tip:** If you already have a `.venv` from earlier labs, you can reuse it. Just make sure it is activated before continuing.

---

## Concept: The Compilation Pipeline

Foundry Local requires models in ONNX format with ONNX Runtime GenAI configuration. Most open-source models on Hugging Face are distributed as PyTorch or Safetensors weights, so a conversion step is needed.

![Custom model compilation pipeline](../images/custom-model-pipeline.svg)

### What Does the Model Builder Do?

1. **Downloads** the source model from Hugging Face (or reads it from a local path).
2. **Converts** the PyTorch / Safetensors weights to ONNX format.
3. **Quantises** the model to a smaller precision (for example, int4) to reduce memory usage and improve throughput.
4. **Emits** the ONNX Runtime GenAI configuration (`genai_config.json`), the chat template (`chat_template.jinja`), and all tokeniser files so that Foundry Local can load and serve the model.

### ONNX Runtime GenAI Model Builder vs Microsoft Olive

You may encounter references to **Microsoft Olive** as an alternative tool for model optimisation. Both tools can produce ONNX models, but they serve different purposes and have different trade-offs:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Package** | `onnxruntime-genai` | `olive-ai` |
| **Primary purpose** | Convert and quantise generative AI models for ONNX Runtime GenAI inference | End-to-end model optimisation framework supporting many backends and hardware targets |
| **Ease of use** | Single command — one-step conversion + quantisation | Workflow-based — configurable multi-pass pipelines with YAML/JSON |
| **Output format** | ONNX Runtime GenAI format | Generic ONNX, ONNX Runtime GenAI, or other formats depending on workflow |
| **Hardware targets** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN, and more |
| **Quantisation options** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, plus graph optimisations, layer-wise tuning |
| **Model scope** | Generative AI models (LLMs, SLMs) | Any ONNX-convertible model (vision, NLP, audio, multimodal) |
| **Best for** | Quick single-model compilation for local inference | Production pipelines needing fine-grained optimisation control |
| **Dependency footprint** | Moderate (PyTorch, Transformers, ONNX Runtime) | Larger (adds Olive framework, optional extras per workflow) |
| **Foundry Local integration** | Requires compatible assets and registration | Depends on the selected recipe and output format |

> **Note:** Model Builder output and hardware support vary by version and model. The current [Foundry Local compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) uses Olive; check it and the [Olive documentation](https://microsoft.github.io/Olive/) for an up-to-date conversion path. The recipe repository linked from the compilation guide was unavailable when checked.

> **Note:** The Qwen3 conversion and subsequent registration in this lab have not been revalidated end to end with the current tools. If they fail, use the current Foundry Local compilation guide and its supported recipe.

---

## Lab Exercises

### Exercise 1: Install the ONNX Runtime GenAI Model Builder

Install the ONNX Runtime GenAI package, which includes the model builder tool:

```bash
pip install onnxruntime-genai
```

Verify the installation by checking that the model builder is available:

```bash
python -m onnxruntime_genai.models.builder --help
```

You should see help output listing parameters such as `-m` (model name), `-o` (output path), `-p` (precision), and `-e` (execution provider).

> **Note:** The model builder depends on PyTorch, Transformers, ONNX IR and other packages. The `onnxruntime-genai` package alone might not install these builder dependencies. If the help command reports a missing module, install the required dependencies from your approved package source and retry.

Download models only from sources you trust and check their licences. The builder's `hf_remote=true` option permits model-provided code to run; leave it disabled unless you've reviewed and trust that code. See the [builder documentation](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Exercise 2: Compile Qwen3-0.6B for CPU

Run the following command to download the Qwen3-0.6B model from Hugging Face and compile it for CPU inference with int4 quantisation:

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

#### What Each Parameter Does

| Parameter | Purpose | Value Used |
|-----------|---------|------------|
| `-m` | The Hugging Face model ID or a local directory path | `Qwen/Qwen3-0.6B` |
| `-o` | Directory where the compiled ONNX model will be saved | `models/qwen3` |
| `-p` | Quantisation precision applied during compilation | `int4` |
| `-e` | ONNX Runtime execution provider (target hardware) | `cpu` |
| `--extra_options hf_token=false` | Skips Hugging Face authentication (fine for public models) | `hf_token=false` |

Compilation time and memory use depend on the hardware, model, and builder version.

Once the command completes you should see a `models/qwen3` directory containing the compiled model files. Verify the output:

```bash
ls models/qwen3
```

Check for `genai_config.json`, ONNX model assets, and tokenizer configuration. Names and supporting files can differ by model and builder version.

---

### Exercise 3: Compile for GPU (Optional)

If you have an NVIDIA GPU with CUDA support, you can compile a GPU-optimised variant for faster inference:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Note:** GPU compilation requires `onnxruntime-gpu` and a working CUDA installation. If these are not present, the model builder will report an error. You can skip this exercise and continue with the CPU variant.

#### Hardware-Specific Compilation Reference

| Target | Execution Provider (`-e`) | Recommended Precision (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` or `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` or `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Precision Trade-offs

| Precision | Size | Considerations |
|-----------|------|----------------|
| `fp32` | Larger | Baseline; compare on your hardware |
| `fp16` | Smaller than fp32 | Often suited to supported GPU hardware |
| `int8` | Smaller weights | Measure quality and speed for your model |
| `int4` | Smaller weights | Measure quality and speed for your model |

Quantisation can affect quality and performance differently across models and devices. Benchmark the choices that your model and execution provider support.

For supported CUDA configurations, the builder also exposes `--extra_options use_cuda_bf16=true` for BF16 input and output types. Check the [builder reference](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) for model and version constraints; BF16 isn't a universal replacement for the `-p` values above.

---

### Exercise 4: Inspect model configuration

The compiled directory should include `genai_config.json` and the model's tokenizer and chat-template files. The exact files and template format depend on the model and conversion tool. Check the [current compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) if the output differs.

#### Step 1: Inspect the Compiled Output

List the contents of the compiled model directory:

```bash
ls models/qwen3
```

Check for the generated ONNX assets, `genai_config.json`, and tokenizer files. A separate chat-template file may not be present.

#### Step 2: Create metadata for SDK cache discovery

The current compilation guide uses an `inference_model.json` file to name a compiled model for SDK cache discovery. Create a Python script called `generate_model_metadata.py` **in the repository root**:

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

The `Name` identifies the compiled model for the SDK cache example. The CLI registration in Exercise 6 also uses this unique name to avoid confusing it with the catalogue's `qwen3-0.6b` model.

#### Step 3: Verify the Configuration

Open `models/qwen3/inference_model.json` and confirm that it contains the `Name` field. The model's tokenizer and chat-template files are separate from this metadata.

---

### Exercise 5: Verify the Model Directory Structure

The model builder places all compiled files directly into the output directory you specified. Verify that the final structure looks correct:

```bash
ls models/qwen3
```

The directory may contain files like these; names and supporting assets depend on the builder and model:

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

The CLI requires a compatible directory containing `genai_config.json` and its model assets.

---

### Exercise 6: Register the model with the CLI

Register the compiled folder using a distinct model ID. Registration references the existing files; it doesn't copy them into the cache:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Inspect the registered model:

```bash
foundry model info qwen3-workshop:1
```

Keep the compiled directory in place while the registration is in use. `foundry cache cd` changes the cache directory; it doesn't register a model.

---

### Exercise 7: Run the Custom Model with the CLI

Start an interactive chat session with the model ID you registered:

```bash
foundry run qwen3-workshop:1 --verbose
```

The `--verbose` flag shows additional diagnostic information, which is helpful when testing a custom model for the first time. If the model loads successfully you will see an interactive prompt. Try a few messages:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Type `exit` or press `Ctrl+C` to end the session.

> **Troubleshooting:** If the model fails to load, check the following:
> - The `genai_config.json` file was generated by the model builder.
> - The compiled folder is still at the path passed to `foundry model register`.
> - The ONNX model files are in the correct directory.
> - You have enough available RAM for the model, runtime, and selected execution provider.
> - If the model emits `<think>...</think>` tags, check its model-specific documentation and chat template for supported thinking settings.

---

### Exercise 8: Query the Custom Model via the REST API

If you exited the interactive session in Exercise 7, the model may no longer be loaded. Start the Foundry Local service and load the model first:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Check which port the service is running on:

```bash
foundry server status
```

Then send a request (replace `5273` with your actual port if it differs):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows note:** The `curl` command above uses bash syntax. On Windows, use the PowerShell `Invoke-RestMethod` cmdlet below instead.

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

### Exercise 9: Use the Custom Model with the OpenAI SDK

You can connect to your custom model using exactly the same OpenAI SDK code you used for the built-in models (see [Part 3](part3-sdk-and-apis.md)). The only difference is the model name.

In each example, replace `5273` with the port reported by `foundry server status` in Exercise 8. Keep the service running and the registered model loaded while you make the request.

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

> **Key point:** Compatible registered models use the same local API. Individual models may support different features and request parameters.

---

### Exercise 10: Test the Custom Model with the Foundry Local SDK

The CLI registration and an SDK-managed model catalogue are separate ways to find a custom model. To explore SDK-managed inference, use the Python, JavaScript or C# examples in the [current compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Set the SDK's model-cache directory to the **parent** of your compiled model directory, choose `qwen3-workshop:1` from the cached models, and unload it after use. The guide's examples use a different model name and path, so adapt both to this exercise. SDK cache discovery and the Qwen3 conversion have not been revalidated end to end for this workshop.

---

## Choosing a Model to Compile

Qwen3-0.6B is used as the reference example in this lab because it is small, fast to compile, and freely available under the Apache 2.0 licence. However, you can compile many other models. Here are some suggestions:

| Model | Hugging Face ID | Parameters | Licence | Notes |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Very small, fast compilation, good for testing |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Better quality, still fast to compile |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Strong quality, needs more RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Requires licence acceptance on Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | High quality, larger download and longer compilation |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Already in the Foundry Local catalogue (useful for comparison) |

> **Licence reminder:** Always check the model's licence on Hugging Face before using it. Some models (such as Llama) require you to accept a licence agreement and authenticate with `huggingface-cli login` before downloading.

---

## Concepts: When to Use Custom Models

| Scenario | Why Compile Your Own? |
|----------|----------------------|
| **A model you need is not in the catalogue** | The Foundry Local catalogue is curated. If the model you want is not listed, compile it yourself. |
| **Fine-tuned models** | If you have fine-tuned a model on domain-specific data, you need to compile your own weights. |
| **Specific quantisation requirements** | You may want a precision or quantisation strategy that differs from the catalogue default. |
| **Newer model releases** | When a new model is released on Hugging Face, it may not yet be in the Foundry Local catalogue. Compiling it yourself gives you immediate access. |
| **Research and experimentation** | Trying different model architectures, sizes, or configurations locally before committing to a production choice. |

---

## Summary

In this lab you learned how to:

| Step | What You Did |
|------|-------------|
| 1 | Installed the ONNX Runtime GenAI model builder |
| 2 | Compiled `Qwen/Qwen3-0.6B` from Hugging Face into an optimised ONNX model |
| 3 | Created model metadata for SDK cache discovery |
| 4 | Registered the compiled model with the CLI |
| 5 | Ran interactive chat with the custom model via the CLI |
| 6 | Queried the model through the OpenAI-compatible REST API |
| 7 | Connected from Python, JavaScript, and C# using the OpenAI SDK |
| 8 | Explored the current SDK examples for custom models |

Compatible models require a supported architecture, ONNX Runtime GenAI assets and appropriate configuration. The OpenAI-compatible API lets clients use a registered model through the local service.

---

## Key Takeaways

| Concept | Detail |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Converts Hugging Face models to ONNX format with quantisation in a single command |
| ONNX format | Foundry Local requires ONNX models with ONNX Runtime GenAI configuration |
| Chat templates | The model's tokenizer and template describe how to format prompts |
| Hardware targets | Compile for CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU), or WebGPU depending on your hardware |
| Quantisation | Lower precision (int4) reduces size and improves speed at the cost of some accuracy; fp16 retains high quality on GPUs |
| API compatibility | Custom models use the same OpenAI-compatible API as built-in models |
| Foundry Local SDK | Configure the SDK's cache or local catalogue to discover a custom model |

---

## Further Reading

| Resource | Link |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local custom model guide | [Compile models for Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 model family | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive documentation | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Next Steps

Continue to [Part 11: Tool Calling with Local Models](part11-tool-calling.md) to learn how to enable your local models to call external functions.

[← Part 9: Whisper Voice Transcription](part9-whisper-voice-transcription.md) | [Part 11: Tool Calling →](part11-tool-calling.md)
