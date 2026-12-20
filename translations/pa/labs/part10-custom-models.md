![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ਭਾਗ 10: Foundry Local ਨਾਲ ਕਸਟਮ ਜਾਂ Hugging Face ਮਾਡਲਾਂ ਦੀ ਵਰਤੋਂ

> **ਉਦੇਸ਼:** ਜਾਣੋ ਕਿ ਅਨੁਕੂਲ Hugging Face ਮਾਡਲ ਨੂੰ ONNX ਫਾਰਮੈਟ ਵਿੱਚ ਕਿਵੇਂ ਕੰਪਾਇਲ ਕਰਨਾ ਹੈ, ਇਸਨੂੰ Foundry Local ਨਾਲ ਰਜਿਸਟਰ ਕਰਨਾ ਹੈ, ਅਤੇ CLI ਤੇ OpenAI-ਅਨੁਕੂਲ API ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਕਰਨੀ ਹੈ।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

Foundry Local ਪਹਿਲਾਂ ਤੋਂ ਕੰਪਾਇਲ ਕੀਤੇ ਮਾਡਲਾਂ ਦੀ ਸੂਚੀ ਨਾਲ ਆਉਂਦਾ ਹੈ, ਪਰ ਤੁਸੀਂ ਸਿਰਫ਼ ਉਸ ਸੂਚੀ ਤੱਕ ਸੀਮਿਤ ਨਹੀਂ ਹੋ। ਇੱਥੇ ਉਪਲਬਧ ਕੁਝ ਭਾਸ਼ਾ ਮਾਡਲ [Hugging Face](https://huggingface.co/) 'ਤੇ ਜਾਂ PyTorch ਵਿੱਚ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਸਟੋਰ ਕੀਤੇ / Safetensors ਫਾਰਮੈਟ ਵਾਲੇ ਮਾਡਲਾਂ ਨੂੰ ਅਨੁਕੂਲ ONNX Runtime GenAI ਮਾਡਲ ਵਿੱਚ ਬਦਲਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਸਮਰਥਨ ਮਾਡਲ ਆਰਕੀਟੈਕਚਰ, ਕਨਵਰਜ਼ਨ ਟੂਲਾਂ ਅਤੇ ਟਾਰਗੇਟ ਹਾਰਡਵੇਅਰ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ।

ਹੇਠਾਂ ਦਿੱਤੇ ਅਭਿਆਸ **ONNX Runtime GenAI Model Builder**. ਦੀ ਪੜਚੋਲ ਕਰਦੇ ਹਨ। Microsoft [ਮਾਡਲ ਕੰਪਾਇਲੇਸ਼ਨ ਲਈ Olive](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ਦਾ ਵੀ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਕਰਦਾ ਹੈ ਅਤੇ ਮੌਜੂਦਾ ਮਾਡਲ-ਵਿਸ਼ੇਸ਼ ਰੈਸਿਪੀਆਂ ਜਾਂਚਣ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਦਾ ਹੈ। ਕਨਵਰਜ਼ਨ ਕਮਾਂਡਾਂ ਅਤੇ ਸਮਰਥਿਤ ਆਰਕੀਟੈਕਚਰ ਰਿਲੀਜ਼ਾਂ ਦੇ ਨਾਲ ਬਦਲ ਸਕਦੇ ਹਨ।

ਇਸ ਲੈਬ ਵਿੱਚ **Hugging Face ਤੋਂ/Qwen3-0.6B** ਨੂੰ ਉਦਾਹਰਨ ਵਜੋਂ ਵਰਤਿਆ ਗਿਆ ਹੈ। ਇਸ ਉਦਾਹਰਨ ਲਈ ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ ਅਤੇ ਹਰ ਮੌਜੂਦਾ ਮਾਡਲ-ਬਿਲਡਰ ਰਿਲੀਜ਼ ਨਾਲ ਇਸਦੀ ਮੁੜ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ। ਜੇ ਕਨਵਰਜ਼ਨ ਅਸਫਲ ਹੋਵੇ, ਤਾਂ ਅੱਗੇ ਵਧਣ ਤੋਂ ਪਹਿਲਾਂ ਮੌਜੂਦਾ [Foundry Local ਕੰਪਾਇਲੇਸ਼ਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ਅਤੇ ਮਾਡਲ ਦੀ ਰੈਸਿਪੀ ਵੇਖੋ।

---

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਲੈਬ ਦੇ ਅੰਤ ਤੱਕ ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- ਸਮਝਾਉਣਾ ਕਿ ਕਸਟਮ ਮਾਡਲ ਕੰਪਾਇਲੇਸ਼ਨ ਕਿਉਂ ਲਾਭਦਾਇਕ ਹੈ ਅਤੇ ਇਸਦੀ ਲੋੜ ਕਦੋਂ ਪੈ ਸਕਦੀ ਹੈ
- ONNX Runtime GenAI ਮਾਡਲ ਬਿਲਡਰ ਇੰਸਟਾਲ ਕਰਨਾ
- ਇੱਕੋ ਕਮਾਂਡ ਨਾਲ Hugging Face ਮਾਡਲ ਨੂੰ ਅਨੁਕੂਲਿਤ ONNX ਫਾਰਮੈਟ ਵਿੱਚ ਕੰਪਾਇਲ ਕਰਨਾ
- ਕੰਪਾਇਲੇਸ਼ਨ ਦੇ ਮੁੱਖ ਪੈਰਾਮੀਟਰ ਸਮਝਣਾ (ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਪ੍ਰੋਵਾਈਡਰ, ਪ੍ਰਿਸੀਜ਼ਨ)
- SDK ਕੈਸ਼ ਖੋਜ ਲਈ ਮਾਡਲ ਮੈਟਾਡੇਟਾ ਬਣਾਉਣਾ
- Foundry Local CLI ਨਾਲ ਅਨੁਕੂਲ ਕੰਪਾਇਲ ਕੀਤਾ ਮਾਡਲ ਰਜਿਸਟਰ ਕਰਨਾ
- CLI, REST API ਅਤੇ OpenAI SDK ਨਾਲ ਕਸਟਮ ਮਾਡਲ ਤੋਂ ਇਨਫਰੈਂਸ ਚਲਾਉਣਾ

---

## ਪੂਰਵ-ਲੋੜਾਂ

| ਲੋੜ | ਵੇਰਵੇ |
|-------------|---------|
| **Foundry Local CLI** | ਇੰਸਟਾਲ ਕੀਤਾ ਹੋਇਆ ਅਤੇ ਤੁਹਾਡੇ `PATH` ([ਭਾਗ 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | ਵਰਕਸ਼ਾਪ ਵੱਲੋਂ ਸਮਰਥਿਤ Python ਰੇਂਜ; ਬਿਲਡਰ ਦੀਆਂ ਆਪਣੀਆਂ ਵਰਜਨ ਲੋੜਾਂ ਵੀ ਹਨ |
| **pip** | Python ਪੈਕੇਜ ਮੈਨੇਜਰ |
| **ਡਿਸਕ ਦੀ ਜਗ੍ਹਾ** | ਸਰੋਤ ਅਤੇ ਕੰਪਾਇਲ ਕੀਤੀਆਂ ਮਾਡਲ ਫਾਈਲਾਂ ਲਈ ਘੱਟੋ-ਘੱਟ 5 GB ਖਾਲੀ |
| **Hugging Face ਖਾਤਾ** | ਕੁਝ ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਤੁਹਾਨੂੰ ਲਾਇਸੈਂਸ ਸਵੀਕਾਰ ਕਰਨਾ ਪੈ ਸਕਦਾ ਹੈ। Qwen3-0.6B Apache 2.0 ਲਾਇਸੈਂਸ ਅਧੀਨ ਹੈ ਅਤੇ ਮੁਫ਼ਤ ਉਪਲਬਧ ਹੈ। |

---

## ਵਾਤਾਵਰਣ ਸੈੱਟਅੱਪ

ਮਾਡਲ ਕੰਪਾਇਲੇਸ਼ਨ ਲਈ ਕਈ ਵੱਡੇ Python ਪੈਕੇਜ ਲੋੜੀਂਦੇ ਹਨ (PyTorch, ONNX Runtime GenAI, Transformers). ਇਨ੍ਹਾਂ ਨੂੰ ਤੁਹਾਡੇ ਸਿਸਟਮ Python ਜਾਂ ਹੋਰ ਪ੍ਰੋਜੈਕਟਾਂ ਵਿੱਚ ਦਖ਼ਲ ਦੇਣ ਤੋਂ ਰੋਕਣ ਲਈ ਇੱਕ ਵੱਖਰਾ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਬਣਾਓ।

```bash
# From the repository root
python -m venv .venv
```

ਵਾਤਾਵਰਣ ਸਰਗਰਮ ਕਰੋ:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

ਨਿਰਭਰਤਾ ਹੱਲ ਕਰਨ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ ਤੋਂ ਬਚਣ ਲਈ pip ਅੱਪਗ੍ਰੇਡ ਕਰੋ:

```bash
python -m pip install --upgrade pip
```

> **ਸੁਝਾਅ:** ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਪਹਿਲਾਂ ਦੀਆਂ ਲੈਬਾਂ ਤੋਂ `.venv` ਪਹਿਲਾਂ ਹੀ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਇਸਨੂੰ ਦੁਬਾਰਾ ਵਰਤ ਸਕਦੇ ਹੋ। ਅੱਗੇ ਵਧਣ ਤੋਂ ਪਹਿਲਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਹ ਸਰਗਰਮ ਹੈ।

---

## ਸੰਕਲਪ: ਕੰਪਾਇਲੇਸ਼ਨ ਪਾਈਪਲਾਈਨ

Foundry Local ਲਈ ONNX ਫਾਰਮੈਟ ਵਿੱਚ ਮਾਡਲ ਅਤੇ ONNX Runtime GenAI ਸੰਰਚਨਾ ਲੋੜੀਂਦੀ ਹੈ। Hugging Face 'ਤੇ ਜ਼ਿਆਦਾਤਰ ਓਪਨ-ਸੋਰਸ ਮਾਡਲ PyTorch ਜਾਂ Safetensors ਵਜ਼ਨਾਂ ਵਜੋਂ ਵੰਡੇ ਜਾਂਦੇ ਹਨ, ਇਸ ਲਈ ਕਨਵਰਜ਼ਨ ਕਰਨਾ ਪੈਂਦਾ ਹੈ।

![ਕਸਟਮ ਮਾਡਲ ਕੰਪਾਇਲੇਸ਼ਨ ਪਾਈਪਲਾਈਨ](../../../images/custom-model-pipeline.svg)

### ਮਾਡਲ ਬਿਲਡਰ ਕੀ ਕਰਦਾ ਹੈ?

1. **ਡਾਊਨਲੋਡ ਕਰਦਾ ਹੈ** Hugging Face ਤੋਂ ਸਰੋਤ ਮਾਡਲ (ਜਾਂ ਇਸਨੂੰ ਸਥਾਨਕ ਪਾਥ ਤੋਂ ਪੜ੍ਹਦਾ ਹੈ).
2. **ਬਦਲਦਾ ਹੈ** PyTorch ਜਾਂ / Safetensors ਵਜ਼ਨਾਂ ਨੂੰ ONNX ਫਾਰਮੈਟ ਵਿੱਚ।
3. **ਕੁਆਂਟਾਈਜ਼ ਕਰਦਾ ਹੈ** ਮਾਡਲ ਨੂੰ ਘੱਟ ਪ੍ਰਿਸੀਜ਼ਨ ਵਿੱਚ (ਉਦਾਹਰਨ ਵਜੋਂ, int4) ਤਾਂ ਜੋ ਮੈਮੋਰੀ ਦੀ ਵਰਤੋਂ ਘਟੇ ਅਤੇ ਥਰੂਪੁੱਟ ਸੁਧਰੇ।
4. **ਤਿਆਰ ਕਰਦਾ ਹੈ** ONNX Runtime GenAI ਸੰਰਚਨਾ (`genai_config.json`), ਚੈਟ ਟੈਂਪਲੇਟ (`chat_template.jinja`)ਅਤੇ ਸਾਰੀਆਂ ਟੋਕਨਾਈਜ਼ਰ ਫਾਈਲਾਂ, ਤਾਂ ਜੋ Foundry Local ਮਾਡਲ ਨੂੰ ਲੋਡ ਕਰਕੇ ਸੇਵਾ ਦੇ ਸਕੇ।

### ONNX Runtime GenAI Model Builder ਬਨਾਮ Microsoft Olive

ਤੁਹਾਨੂੰ **Microsoft Olive** ਦਾ ਜ਼ਿਕਰ ਮਾਡਲ ਅਨੁਕੂਲਨ ਲਈ ਇੱਕ ਵਿਕਲਪਕ ਟੂਲ ਵਜੋਂ ਮਿਲ ਸਕਦਾ ਹੈ। ਦੋਵੇਂ ਟੂਲ ONNX ਮਾਡਲ ਤਿਆਰ ਕਰ ਸਕਦੇ ਹਨ, ਪਰ ਉਨ੍ਹਾਂ ਦੇ ਉਦੇਸ਼ ਅਤੇ ਫ਼ਾਇਦੇ-ਨੁਕਸਾਨ ਵੱਖਰੇ ਹਨ:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **ਪੈਕੇਜ** | `onnxruntime-genai` | `olive-ai` |
| **ਮੁੱਖ ਉਦੇਸ਼** | ONNX Runtime GenAI ਇਨਫਰੈਂਸ ਲਈ ਜਨਰੇਟਿਵ AI ਮਾਡਲਾਂ ਨੂੰ ਬਦਲਣਾ ਅਤੇ ਕੁਆਂਟਾਈਜ਼ ਕਰਨਾ | ਕਈ ਬੈਕਐਂਡਾਂ ਅਤੇ ਹਾਰਡਵੇਅਰ ਟਾਰਗੇਟਾਂ ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲਾ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਮਾਡਲ ਅਨੁਕੂਲਨ ਫਰੇਮਵਰਕ |
| **ਵਰਤੋਂ ਦੀ ਸੌਖ** | ਇੱਕ ਕਮਾਂਡ — ਇੱਕੋ ਪੜਾਅ ਵਿੱਚ ਕਨਵਰਜ਼ਨ ਅਤੇ ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ | ਵਰਕਫਲੋ-ਅਧਾਰਿਤ — YAML ਨਾਲ ਸੰਰਚਿਤ ਕੀਤੀਆਂ ਜਾ ਸਕਣ ਵਾਲੀਆਂ ਬਹੁ-ਪੜਾਅ ਪਾਈਪਲਾਈਨਾਂ/JSON |
| **ਆਉਟਪੁੱਟ ਫਾਰਮੈਟ** | ONNX Runtime GenAI ਫਾਰਮੈਟ | ਵਰਕਫਲੋ ਦੇ ਅਨੁਸਾਰ Generic ONNX, ONNX Runtime GenAI ਜਾਂ ਹੋਰ ਫਾਰਮੈਟ |
| **ਹਾਰਡਵੇਅਰ ਟਾਰਗੇਟ** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN ਅਤੇ ਹੋਰ |
| **ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਵਿਕਲਪ** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, ਨਾਲ ਹੀ ਗ੍ਰਾਫ਼ ਅਨੁਕੂਲਨ ਅਤੇ ਲੇਅਰ-ਅਨੁਸਾਰ ਟਿਊਨਿੰਗ |
| **ਮਾਡਲ ਦਾ ਦਾਇਰਾ** | ਜਨਰੇਟਿਵ AI ਮਾਡਲ (LLM, SLM) | ਕੋਈ ਵੀ ONNX ਵਿੱਚ ਬਦਲਿਆ ਜਾ ਸਕਣ ਵਾਲਾ ਮਾਡਲ (ਵਿਜ਼ਨ, NLP, ਆਡੀਓ, ਮਲਟੀਮੋਡਲ) |
| **ਇਸ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ** | ਸਥਾਨਕ ਇਨਫਰੈਂਸ ਲਈ ਇੱਕ ਮਾਡਲ ਦਾ ਤੇਜ਼ ਕੰਪਾਇਲੇਸ਼ਨ | ਵਧੇਰੇ ਬਾਰੀਕੀ ਨਾਲ ਅਨੁਕੂਲਨ ਨਿਯੰਤਰਣ ਦੀ ਲੋੜ ਵਾਲੀਆਂ ਉਤਪਾਦਨ ਪਾਈਪਲਾਈਨਾਂ |
| **ਨਿਰਭਰਤਾਵਾਂ ਦਾ ਭਾਰ** | ਦਰਮਿਆਨਾ (PyTorch, Transformers, ONNX Runtime) | ਵੱਧ (Olive ਫਰੇਮਵਰਕ ਅਤੇ ਵਰਕਫਲੋ ਅਨੁਸਾਰ ਵਿਕਲਪਿਕ ਵਾਧੂ ਪੈਕੇਜ ਸ਼ਾਮਲ ਕਰਦਾ ਹੈ) |
| **Foundry Local ਨਾਲ ਏਕੀਕਰਨ** | ਅਨੁਕੂਲ ਐਸੈੱਟਾਂ ਅਤੇ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਦੀ ਲੋੜ | ਚੁਣੀ ਰੈਸਿਪੀ ਅਤੇ ਆਉਟਪੁੱਟ ਫਾਰਮੈਟ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ |

> **ਨੋਟ:** Model Builder ਦਾ ਆਉਟਪੁੱਟ ਅਤੇ ਹਾਰਡਵੇਅਰ ਸਮਰਥਨ ਵਰਜਨ ਅਤੇ ਮਾਡਲ ਅਨੁਸਾਰ ਵੱਖਰਾ ਹੁੰਦਾ ਹੈ। ਮੌਜੂਦਾ [Foundry Local ਕੰਪਾਇਲੇਸ਼ਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) Olive ਵਰਤਦੀ ਹੈ; ਇਸਨੂੰ ਅਤੇ [Olive ਦਸਤਾਵੇਜ਼](https://microsoft.github.io/Olive/) ਨੂੰ ਵੇਖ ਕੇ ਨਵੀਨਤਮ ਕਨਵਰਜ਼ਨ ਤਰੀਕਾ ਜਾਣੋ। ਜਾਂਚ ਸਮੇਂ ਕੰਪਾਇਲੇਸ਼ਨ ਗਾਈਡ ਨਾਲ ਲਿੰਕ ਕੀਤਾ ਰੈਸਿਪੀ ਰਿਪੋਜ਼ਟਰੀ ਉਪਲਬਧ ਨਹੀਂ ਸੀ।

> **ਨੋਟ:** ਇਸ ਲੈਬ ਵਿੱਚ Qwen3 ਕਨਵਰਜ਼ਨ ਅਤੇ ਉਸ ਤੋਂ ਬਾਅਦ ਦੀ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਦੀ ਮੌਜੂਦਾ ਟੂਲਾਂ ਨਾਲ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਮੁੜ ਜਾਂਚ ਨਹੀਂ ਕੀਤੀ ਗਈ। ਜੇ ਇਹ ਅਸਫਲ ਹੋਣ, ਤਾਂ ਮੌਜੂਦਾ Foundry Local ਕੰਪਾਇਲੇਸ਼ਨ ਗਾਈਡ ਅਤੇ ਇਸਦੀ ਸਮਰਥਿਤ ਰੈਸਿਪੀ ਵਰਤੋ।

---

## ਲੈਬ ਅਭਿਆਸ

### ਅਭਿਆਸ 1: ONNX Runtime GenAI Model Builder ਇੰਸਟਾਲ ਕਰੋ

ONNX Runtime GenAI ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰੋ, ਜਿਸ ਵਿੱਚ ਮਾਡਲ ਬਿਲਡਰ ਟੂਲ ਸ਼ਾਮਲ ਹੈ:

```bash
pip install onnxruntime-genai
```

ਮਾਡਲ ਬਿਲਡਰ ਉਪਲਬਧ ਹੈ ਜਾਂ ਨਹੀਂ, ਇਹ ਜਾਂਚ ਕੇ ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ:

```bash
python -m onnxruntime_genai.models.builder --help
```

ਤੁਹਾਨੂੰ ਪੈਰਾਮੀਟਰਾਂ ਦੀ ਸੂਚੀ ਵਾਲੀ ਮਦਦ ਆਉਟਪੁੱਟ ਦਿਖਾਈ ਦੇਣੀ ਚਾਹੀਦੀ ਹੈ, ਜਿਵੇਂ ਕਿ `-m` (ਮਾਡਲ ਦਾ ਨਾਮ), `-o` (ਆਉਟਪੁੱਟ ਪਾਥ), `-p` (ਪ੍ਰਿਸੀਜ਼ਨ)ਅਤੇ `-e` (ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਪ੍ਰੋਵਾਈਡਰ).

> **ਨੋਟ:** ਮਾਡਲ ਬਿਲਡਰ PyTorch, Transformers, ONNX IR ਅਤੇ ਹੋਰ ਪੈਕੇਜਾਂ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ। ਸਿਰਫ਼ `onnxruntime-genai` ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਨ ਨਾਲ ਇਹ ਬਿਲਡਰ ਨਿਰਭਰਤਾਵਾਂ ਸ਼ਾਇਦ ਇੰਸਟਾਲ ਨਾ ਹੋਣ। ਜੇ ਮਦਦ ਕਮਾਂਡ ਗੁੰਮ ਮੋਡੀਊਲ ਬਾਰੇ ਦੱਸੇ, ਤਾਂ ਆਪਣੇ ਮਨਜ਼ੂਰਸ਼ੁਦਾ ਪੈਕੇਜ ਸਰੋਤ ਤੋਂ ਲੋੜੀਂਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰੋ।

ਮਾਡਲ ਸਿਰਫ਼ ਭਰੋਸੇਯੋਗ ਸਰੋਤਾਂ ਤੋਂ ਡਾਊਨਲੋਡ ਕਰੋ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਲਾਇਸੈਂਸ ਜਾਂਚੋ। ਬਿਲਡਰ ਦਾ `hf_remote=true` ਵਿਕਲਪ ਮਾਡਲ ਵੱਲੋਂ ਦਿੱਤੇ ਕੋਡ ਨੂੰ ਚਲਾਉਣ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ; ਇਸਨੂੰ ਬੰਦ ਰੱਖੋ, ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਉਸ ਕੋਡ ਦੀ ਸਮੀਖਿਆ ਕਰਕੇ ਇਸ 'ਤੇ ਭਰੋਸਾ ਨਾ ਕਰ ਲਵੋ। ਵੇਖੋ [ਬਿਲਡਰ ਦਸਤਾਵੇਜ਼](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### ਅਭਿਆਸ 2: CPU ਲਈ Qwen3-0.6B ਕੰਪਾਇਲ ਕਰੋ

Hugging Face ਤੋਂ Qwen3-0.6B ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰਨ ਅਤੇ int4 ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਨਾਲ CPU ਇਨਫਰੈਂਸ ਲਈ ਕੰਪਾਇਲ ਕਰਨ ਵਾਸਤੇ ਹੇਠਾਂ ਦਿੱਤੀ ਕਮਾਂਡ ਚਲਾਓ:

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

#### ਹਰ ਪੈਰਾਮੀਟਰ ਦਾ ਕੰਮ

| ਪੈਰਾਮੀਟਰ | ਉਦੇਸ਼ | ਵਰਤਿਆ ਮੁੱਲ |
|-----------|---------|------------|
| `-m` | Hugging Face ਮਾਡਲ ID ਜਾਂ ਸਥਾਨਕ ਡਾਇਰੈਕਟਰੀ ਪਾਥ | `Qwen/Qwen3-0.6B` |
| `-o` | ਉਹ ਡਾਇਰੈਕਟਰੀ ਜਿੱਥੇ ਕੰਪਾਇਲ ਕੀਤਾ ONNX ਮਾਡਲ ਸੇਵ ਕੀਤਾ ਜਾਵੇਗਾ | `models/qwen3` |
| `-p` | ਕੰਪਾਇਲੇਸ਼ਨ ਦੌਰਾਨ ਲਾਗੂ ਕੀਤੀ ਜਾਣ ਵਾਲੀ ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਪ੍ਰਿਸੀਜ਼ਨ | `int4` |
| `-e` | ONNX Runtime ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਪ੍ਰੋਵਾਈਡਰ (ਟਾਰਗੇਟ ਹਾਰਡਵੇਅਰ) | `cpu` |
| `--extra_options hf_token=false` | Hugging Face ਪ੍ਰਮਾਣੀਕਰਨ ਛੱਡ ਦਿੰਦਾ ਹੈ (ਜਨਤਕ ਮਾਡਲਾਂ ਲਈ ਠੀਕ ਹੈ) | `hf_token=false` |

ਕੰਪਾਇਲੇਸ਼ਨ ਦਾ ਸਮਾਂ ਅਤੇ ਮੈਮੋਰੀ ਦੀ ਵਰਤੋਂ ਹਾਰਡਵੇਅਰ, ਮਾਡਲ ਅਤੇ ਬਿਲਡਰ ਵਰਜਨ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ।

ਕਮਾਂਡ ਪੂਰੀ ਹੋਣ 'ਤੇ ਤੁਹਾਨੂੰ ਇੱਕ `models/qwen3` ਡਾਇਰੈਕਟਰੀ ਦਿਖਾਈ ਦੇਣੀ ਚਾਹੀਦੀ ਹੈ ਜਿਸ ਵਿੱਚ ਕੰਪਾਇਲ ਕੀਤੀਆਂ ਮਾਡਲ ਫਾਈਲਾਂ ਹਨ। ਆਉਟਪੁੱਟ ਦੀ ਜਾਂਚ ਕਰੋ:

```bash
ls models/qwen3
```

ਜਾਂਚੋ ਕਿ `genai_config.json`, ONNX ਮਾਡਲ ਐਸੈੱਟ ਅਤੇ ਟੋਕਨਾਈਜ਼ਰ ਸੰਰਚਨਾ ਮੌਜੂਦ ਹਨ। ਨਾਮ ਅਤੇ ਸਹਾਇਕ ਫਾਈਲਾਂ ਮਾਡਲ ਅਤੇ ਬਿਲਡਰ ਵਰਜਨ ਅਨੁਸਾਰ ਵੱਖਰੀਆਂ ਹੋ ਸਕਦੀਆਂ ਹਨ।

---

### ਅਭਿਆਸ 3: GPU ਲਈ ਕੰਪਾਇਲ ਕਰੋ (ਵਿਕਲਪਿਕ)

ਜੇ ਤੁਹਾਡੇ ਕੋਲ CUDA ਸਮਰਥਨ ਵਾਲਾ NVIDIA GPU ਹੈ, ਤਾਂ ਤੇਜ਼ ਇਨਫਰੈਂਸ ਲਈ GPU-ਅਨੁਕੂਲ ਰੂਪ ਕੰਪਾਇਲ ਕਰ ਸਕਦੇ ਹੋ:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **ਨੋਟ:** GPU ਕੰਪਾਇਲੇਸ਼ਨ ਲਈ `onnxruntime-gpu` ਅਤੇ ਕਾਰਜਸ਼ੀਲ CUDA ਇੰਸਟਾਲੇਸ਼ਨ ਲੋੜੀਂਦੀ ਹੈ। ਜੇ ਇਹ ਉਪਲਬਧ ਨਾ ਹੋਣ, ਤਾਂ ਮਾਡਲ ਬਿਲਡਰ ਗਲਤੀ ਦਿਖਾਏਗਾ। ਤੁਸੀਂ ਇਹ ਅਭਿਆਸ ਛੱਡ ਕੇ CPU ਰੂਪ ਨਾਲ ਅੱਗੇ ਵਧ ਸਕਦੇ ਹੋ।

#### ਹਾਰਡਵੇਅਰ-ਵਿਸ਼ੇਸ਼ ਕੰਪਾਇਲੇਸ਼ਨ ਹਵਾਲਾ

| ਟਾਰਗੇਟ | ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਪ੍ਰੋਵਾਈਡਰ (`-e`) | ਸਿਫ਼ਾਰਸ਼ੀ ਪ੍ਰਿਸੀਜ਼ਨ (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` ਜਾਂ `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` ਜਾਂ `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### ਪ੍ਰਿਸੀਜ਼ਨ ਦੇ ਲਾਭ-ਨੁਕਸਾਨ

| ਪ੍ਰਿਸੀਜ਼ਨ | ਆਕਾਰ | ਵਿਚਾਰਨਯੋਗ ਗੱਲਾਂ |
|-----------|------|----------------|
| `fp32` | ਵੱਡਾ | ਮੁੱਢਲਾ ਮਾਪਦੰਡ; ਆਪਣੇ ਹਾਰਡਵੇਅਰ 'ਤੇ ਤੁਲਨਾ ਕਰੋ |
| `fp16` | fp32 ਨਾਲੋਂ ਛੋਟਾ | ਅਕਸਰ ਸਮਰਥਿਤ GPU ਹਾਰਡਵੇਅਰ ਲਈ ਢੁੱਕਵਾਂ |
| `int8` | ਛੋਟੇ ਵਜ਼ਨ | ਆਪਣੇ ਮਾਡਲ ਦੀ ਗੁਣਵੱਤਾ ਅਤੇ ਗਤੀ ਮਾਪੋ |
| `int4` | ਛੋਟੇ ਵਜ਼ਨ | ਆਪਣੇ ਮਾਡਲ ਦੀ ਗੁਣਵੱਤਾ ਅਤੇ ਗਤੀ ਮਾਪੋ |

ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਵੱਖ-ਵੱਖ ਮਾਡਲਾਂ ਅਤੇ ਡਿਵਾਈਸਾਂ 'ਤੇ ਗੁਣਵੱਤਾ ਅਤੇ ਕਾਰਗੁਜ਼ਾਰੀ ਨੂੰ ਵੱਖਰੇ ਢੰਗ ਨਾਲ ਪ੍ਰਭਾਵਿਤ ਕਰ ਸਕਦੀ ਹੈ। ਆਪਣੇ ਮਾਡਲ ਅਤੇ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਪ੍ਰੋਵਾਈਡਰ ਵੱਲੋਂ ਸਮਰਥਿਤ ਵਿਕਲਪਾਂ ਦੀ ਬੈਂਚਮਾਰਕ ਜਾਂਚ ਕਰੋ।

ਸਮਰਥਿਤ CUDA ਸੰਰਚਨਾਵਾਂ ਲਈ, ਬਿਲਡਰ `--extra_options use_cuda_bf16=true` BF16 ਇਨਪੁੱਟ ਅਤੇ ਆਉਟਪੁੱਟ ਕਿਸਮਾਂ ਲਈ ਵੀ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ। ਵੇਖੋ [ਬਿਲਡਰ ਹਵਾਲਾ](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) ਮਾਡਲ ਅਤੇ ਵਰਜਨ ਦੀਆਂ ਸੀਮਾਵਾਂ ਲਈ; BF16 ਉੱਪਰ ਦਿੱਤੇ `-p` ਮੁੱਲਾਂ ਦਾ ਹਰ ਹਾਲਤ ਵਿੱਚ ਬਦਲ ਨਹੀਂ ਹੈ।

---

### ਅਭਿਆਸ 4: ਮਾਡਲ ਸੰਰਚਨਾ ਦੀ ਜਾਂਚ ਕਰੋ

ਕੰਪਾਇਲ ਕੀਤੀ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ `genai_config.json` ਅਤੇ ਮਾਡਲ ਦੀਆਂ ਟੋਕਨਾਈਜ਼ਰ ਤੇ ਚੈਟ-ਟੈਂਪਲੇਟ ਫਾਈਲਾਂ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ। ਸਹੀ ਫਾਈਲਾਂ ਅਤੇ ਟੈਂਪਲੇਟ ਫਾਰਮੈਟ ਮਾਡਲ ਅਤੇ ਕਨਵਰਜ਼ਨ ਟੂਲ 'ਤੇ ਨਿਰਭਰ ਕਰਦੇ ਹਨ। ਵੇਖੋ [ਮੌਜੂਦਾ ਕੰਪਾਇਲੇਸ਼ਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ਜੇ ਆਉਟਪੁੱਟ ਵੱਖਰੀ ਹੋਵੇ।

#### ਪੜਾਅ 1: ਕੰਪਾਇਲ ਕੀਤੇ ਆਉਟਪੁੱਟ ਦੀ ਜਾਂਚ ਕਰੋ

ਕੰਪਾਇਲ ਕੀਤੀ ਮਾਡਲ ਡਾਇਰੈਕਟਰੀ ਦੀ ਸਮੱਗਰੀ ਸੂਚੀਬੱਧ ਕਰੋ:

```bash
ls models/qwen3
```

ਤਿਆਰ ਕੀਤੇ ONNX ਐਸੈੱਟ, `genai_config.json`ਅਤੇ ਟੋਕਨਾਈਜ਼ਰ ਫਾਈਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਵੱਖਰੀ ਚੈਟ-ਟੈਂਪਲੇਟ ਫਾਈਲ ਮੌਜੂਦ ਨਾ ਹੋਵੇ।

#### ਪੜਾਅ 2: SDK ਕੈਸ਼ ਖੋਜ ਲਈ ਮੈਟਾਡੇਟਾ ਬਣਾਓ

ਮੌਜੂਦਾ ਕੰਪਾਇਲੇਸ਼ਨ ਗਾਈਡ ਵਿੱਚ SDK ਕੈਸ਼ ਖੋਜ ਲਈ ਕੰਪਾਇਲ ਕੀਤੇ ਮਾਡਲ ਦਾ ਨਾਮ ਰੱਖਣ ਵਾਸਤੇ `inference_model.json` ਫਾਈਲ ਵਰਤੀ ਜਾਂਦੀ ਹੈ। ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਮੁੱਖ ਫੋਲਡਰ ਵਿੱਚ `generate_model_metadata.py` **ਨਾਮ ਦੀ Python ਸਕ੍ਰਿਪਟ ਬਣਾਓ**:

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

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਮੁੱਖ ਫੋਲਡਰ ਤੋਂ ਸਕ੍ਰਿਪਟ ਚਲਾਓ:

```bash
python generate_model_metadata.py
```

ਇਹ `Name` SDK ਕੈਸ਼ ਉਦਾਹਰਨ ਲਈ ਕੰਪਾਇਲ ਕੀਤੇ ਮਾਡਲ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ। ਅਭਿਆਸ 6 ਵਿੱਚ CLI ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਵੀ ਕੈਟਾਲਾਗ ਦੇ `qwen3-0.6b` ਮਾਡਲ ਨਾਲ ਗਲਤਫ਼ਹਮੀ ਤੋਂ ਬਚਣ ਲਈ ਇਹ ਵਿਲੱਖਣ ਨਾਮ ਵਰਤਦੀ ਹੈ।

#### ਪੜਾਅ 3: ਸੰਰਚਨਾ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਖੋਲ੍ਹੋ `models/qwen3/inference_model.json` ਅਤੇ ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਇਸ ਵਿੱਚ `Name` ਖੇਤਰ ਮੌਜੂਦ ਹੈ। ਮਾਡਲ ਦੀਆਂ ਟੋਕਨਾਈਜ਼ਰ ਅਤੇ ਚੈਟ-ਟੈਂਪਲੇਟ ਫਾਈਲਾਂ ਇਸ ਮੈਟਾਡੇਟਾ ਤੋਂ ਵੱਖਰੀਆਂ ਹਨ।

---

### ਅਭਿਆਸ 5: ਮਾਡਲ ਡਾਇਰੈਕਟਰੀ ਦੀ ਬਣਤਰ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

ਮਾਡਲ ਬਿਲਡਰ ਸਾਰੀਆਂ ਕੰਪਾਇਲ ਕੀਤੀਆਂ ਫਾਈਲਾਂ ਤੁਹਾਡੇ ਨਿਰਧਾਰਤ ਕੀਤੇ ਆਉਟਪੁੱਟ ਫੋਲਡਰ ਵਿੱਚ ਸਿੱਧੀਆਂ ਰੱਖਦਾ ਹੈ। ਜਾਂਚੋ ਕਿ ਅੰਤਿਮ ਬਣਤਰ ਠੀਕ ਹੈ:

```bash
ls models/qwen3
```

ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਇਸ ਤਰ੍ਹਾਂ ਦੀਆਂ ਫਾਈਲਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ; ਨਾਮ ਅਤੇ ਸਹਾਇਕ ਐਸੈੱਟ ਬਿਲਡਰ ਅਤੇ ਮਾਡਲ 'ਤੇ ਨਿਰਭਰ ਕਰਦੇ ਹਨ:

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

CLI ਲਈ ਅਨੁਕੂਲ ਡਾਇਰੈਕਟਰੀ ਲੋੜੀਂਦੀ ਹੈ ਜਿਸ ਵਿੱਚ `genai_config.json` ਅਤੇ ਇਸਦੇ ਮਾਡਲ ਐਸੈੱਟ ਹੋਣ।

---

### ਅਭਿਆਸ 6: ਮਾਡਲ ਨੂੰ CLI ਨਾਲ ਰਜਿਸਟਰ ਕਰੋ

ਕੰਪਾਇਲ ਕੀਤੇ ਫੋਲਡਰ ਨੂੰ ਵੱਖਰੀ ਮਾਡਲ ID ਨਾਲ ਰਜਿਸਟਰ ਕਰੋ। ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਮੌਜੂਦਾ ਫਾਈਲਾਂ ਦਾ ਹਵਾਲਾ ਦਿੰਦੀ ਹੈ; ਇਹ ਉਨ੍ਹਾਂ ਨੂੰ ਕੈਸ਼ ਵਿੱਚ ਨਕਲ ਨਹੀਂ ਕਰਦੀ:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

ਰਜਿਸਟਰ ਕੀਤੇ ਮਾਡਲ ਦੀ ਜਾਂਚ ਕਰੋ:

```bash
foundry model info qwen3-workshop:1
```

ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਵਰਤੋਂ ਵਿੱਚ ਹੋਣ ਦੌਰਾਨ ਕੰਪਾਇਲ ਕੀਤੀ ਡਾਇਰੈਕਟਰੀ ਨੂੰ ਉਸਦੀ ਥਾਂ 'ਤੇ ਹੀ ਰੱਖੋ। `foundry cache cd` ਕੈਸ਼ ਡਾਇਰੈਕਟਰੀ ਬਦਲਦਾ ਹੈ; ਇਹ ਮਾਡਲ ਰਜਿਸਟਰ ਨਹੀਂ ਕਰਦਾ।

---

### ਅਭਿਆਸ 7: CLI ਨਾਲ ਕਸਟਮ ਮਾਡਲ ਚਲਾਓ

ਤੁਹਾਡੇ ਵੱਲੋਂ ਰਜਿਸਟਰ ਕੀਤੇ ਮਾਡਲ ID ਨਾਲ ਇੰਟਰਐਕਟਿਵ ਚੈਟ ਸੈਸ਼ਨ ਸ਼ੁਰੂ ਕਰੋ:

```bash
foundry run qwen3-workshop:1 --verbose
```

ਇਹ `--verbose` ਫਲੈਗ ਵਾਧੂ ਡਾਇਗਨੌਸਟਿਕ ਜਾਣਕਾਰੀ ਦਿਖਾਉਂਦਾ ਹੈ, ਜੋ ਕਸਟਮ ਮਾਡਲ ਦੀ ਪਹਿਲੀ ਵਾਰ ਜਾਂਚ ਕਰਨ ਵੇਲੇ ਮਦਦਗਾਰ ਹੁੰਦੀ ਹੈ। ਜੇ ਮਾਡਲ ਸਫਲਤਾਪੂਰਵਕ ਲੋਡ ਹੋ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਤੁਹਾਨੂੰ ਇੰਟਰਐਕਟਿਵ ਪ੍ਰੋਂਪਟ ਦਿਖਾਈ ਦੇਵੇਗਾ। ਕੁਝ ਸੁਨੇਹੇ ਅਜ਼ਮਾਓ:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

ਟਾਈਪ ਕਰੋ `exit` ਜਾਂ ਦਬਾਓ `Ctrl+C` ਸੈਸ਼ਨ ਖਤਮ ਕਰਨ ਲਈ।

> **ਸਮੱਸਿਆ-ਨਿਵਾਰਣ:** ਜੇ ਮਾਡਲ ਲੋਡ ਨਹੀਂ ਹੁੰਦਾ, ਤਾਂ ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਗੱਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ:
> - `genai_config.json` ਫਾਈਲ ਮਾਡਲ ਬਿਲਡਰ ਦੁਆਰਾ ਬਣਾਈ ਗਈ ਸੀ।
> - ਕੰਪਾਇਲ ਕੀਤਾ ਫੋਲਡਰ ਹਾਲੇ ਵੀ ਉਸ ਪਾਥ 'ਤੇ ਹੈ ਜੋ `foundry model register`.
> - ONNX ਮਾਡਲ ਫਾਈਲਾਂ ਸਹੀ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਹਨ।
> - ਮਾਡਲ, ਰਨਟਾਈਮ ਅਤੇ ਚੁਣੇ ਹੋਏ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਪ੍ਰੋਵਾਈਡਰ ਲਈ ਤੁਹਾਡੇ ਕੋਲ ਕਾਫ਼ੀ ਉਪਲਬਧ RAM ਹੈ।
> - ਜੇ ਮਾਡਲ `<think>...</think>` ਟੈਗ ਜਾਰੀ ਕਰਦਾ ਹੈ, ਤਾਂ ਸਮਰਥਿਤ ਥਿੰਕਿੰਗ ਸੈਟਿੰਗਾਂ ਲਈ ਇਸਦੇ ਮਾਡਲ-ਵਿਸ਼ੇਸ਼ ਦਸਤਾਵੇਜ਼ ਅਤੇ ਚੈਟ ਟੈਂਪਲੇਟ ਦੀ ਜਾਂਚ ਕਰੋ।

---

### ਅਭਿਆਸ 8: REST API ਰਾਹੀਂ ਕਸਟਮ ਮਾਡਲ ਨੂੰ ਪੁੱਛੋ

ਜੇ ਤੁਸੀਂ ਅਭਿਆਸ 7 ਵਿੱਚ ਇੰਟਰਐਕਟਿਵ ਸੈਸ਼ਨ ਤੋਂ ਬਾਹਰ ਆ ਗਏ ਸੀ, ਤਾਂ ਹੋ ਸਕਦਾ ਹੈ ਮਾਡਲ ਹੁਣ ਲੋਡ ਨਾ ਹੋਵੇ। ਪਹਿਲਾਂ Foundry Local ਸੇਵਾ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਮਾਡਲ ਲੋਡ ਕਰੋ:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

ਜਾਂਚੋ ਕਿ ਸੇਵਾ ਕਿਸ ਪੋਰਟ 'ਤੇ ਚੱਲ ਰਹੀ ਹੈ:

```bash
foundry server status
```

ਫਿਰ ਬੇਨਤੀ ਭੇਜੋ (ਬਦਲੋ `5273` ਨੂੰ ਆਪਣੇ ਅਸਲ ਪੋਰਟ ਨਾਲ, ਜੇ ਇਹ ਵੱਖਰਾ ਹੋਵੇ):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows ਬਾਰੇ ਨੋਟ:** ਉੱਪਰ ਦਿੱਤੀ `curl` ਕਮਾਂਡ bash ਸਿੰਟੈਕਸ ਵਰਤਦੀ ਹੈ। Windows 'ਤੇ, ਇਸ ਦੀ ਥਾਂ PowerShell ਦਾ `Invoke-RestMethod` cmdlet ਵਰਤੋ।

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

### ਅਭਿਆਸ 9: OpenAI SDK ਨਾਲ ਕਸਟਮ ਮਾਡਲ ਵਰਤੋ

ਤੁਸੀਂ ਆਪਣੇ ਕਸਟਮ ਮਾਡਲ ਨਾਲ ਬਿਲਕੁਲ ਉਹੀ OpenAI SDK ਕੋਡ ਵਰਤ ਕੇ ਜੁੜ ਸਕਦੇ ਹੋ ਜੋ ਤੁਸੀਂ ਬਿਲਟ-ਇਨ ਮਾਡਲਾਂ ਲਈ ਵਰਤਿਆ ਸੀ (ਵੇਖੋ [ਭਾਗ 3](part3-sdk-and-apis.md))। ਫ਼ਰਕ ਸਿਰਫ਼ ਮਾਡਲ ਦੇ ਨਾਮ ਦਾ ਹੈ।

ਹਰ ਉਦਾਹਰਨ ਵਿੱਚ, `5273` ਨੂੰ ਉਸ ਪੋਰਟ ਨਾਲ ਬਦਲੋ ਜੋ `foundry server status` ਅਭਿਆਸ 8 ਵਿੱਚ ਦਿਖਾਇਆ ਗਿਆ ਸੀ। ਬੇਨਤੀ ਕਰਦੇ ਸਮੇਂ ਸੇਵਾ ਚੱਲਦੀ ਰੱਖੋ ਅਤੇ ਰਜਿਸਟਰ ਕੀਤਾ ਮਾਡਲ ਲੋਡ ਰੱਖੋ।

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

> **ਮੁੱਖ ਗੱਲ:** ਅਨੁਕੂਲ ਰਜਿਸਟਰ ਕੀਤੇ ਮਾਡਲ ਉਹੀ ਸਥਾਨਕ API ਵਰਤਦੇ ਹਨ। ਵੱਖ-ਵੱਖ ਮਾਡਲਾਂ ਵਿੱਚ ਵੱਖਰੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਬੇਨਤੀ ਪੈਰਾਮੀਟਰਾਂ ਦਾ ਸਮਰਥਨ ਹੋ ਸਕਦਾ ਹੈ।

---

### ਅਭਿਆਸ 10: Foundry Local SDK ਨਾਲ ਕਸਟਮ ਮਾਡਲ ਦੀ ਜਾਂਚ ਕਰੋ

CLI ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਅਤੇ SDK-ਪ੍ਰਬੰਧਿਤ ਮਾਡਲ ਕੈਟਾਲੌਗ, ਕਸਟਮ ਮਾਡਲ ਲੱਭਣ ਦੇ ਵੱਖਰੇ ਤਰੀਕੇ ਹਨ। SDK-ਪ੍ਰਬੰਧਿਤ ਇਨਫਰੈਂਸ ਦੀ ਪੜਚੋਲ ਕਰਨ ਲਈ Python, JavaScript ਜਾਂ C ਦੇ# ਉਦਾਹਰਨਾਂ ਵਰਤੋ, ਜੋ [ਮੌਜੂਦਾ ਕੰਪਾਇਲੇਸ਼ਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

ਵਿੱਚ ਹਨ। SDK ਦੀ ਮਾਡਲ-ਕੈਸ਼ ਡਾਇਰੈਕਟਰੀ ਨੂੰ ਆਪਣੇ ਕੰਪਾਇਲ ਕੀਤੇ ਮਾਡਲ ਡਾਇਰੈਕਟਰੀ ਦੇ **ਮੂਲ** 'ਤੇ ਸੈੱਟ ਕਰੋ, ਕੈਸ਼ ਕੀਤੇ ਮਾਡਲਾਂ ਵਿੱਚੋਂ `qwen3-workshop:1` ਚੁਣੋ ਅਤੇ ਵਰਤੋਂ ਤੋਂ ਬਾਅਦ ਇਸਨੂੰ ਅਨਲੋਡ ਕਰੋ। ਗਾਈਡ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਵੱਖਰਾ ਮਾਡਲ ਨਾਮ ਅਤੇ ਪਾਥ ਵਰਤੇ ਗਏ ਹਨ, ਇਸ ਲਈ ਇਸ ਅਭਿਆਸ ਲਈ ਦੋਹਾਂ ਨੂੰ ਢਾਲੋ। ਇਸ ਵਰਕਸ਼ਾਪ ਲਈ SDK ਕੈਸ਼ ਖੋਜ ਅਤੇ Qwen3 ਰੂਪਾਂਤਰਨ ਦੀ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਮੁੜ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕੀਤੀ ਗਈ ਹੈ।

---

## ਕੰਪਾਇਲ ਕਰਨ ਲਈ ਮਾਡਲ ਚੁਣਨਾ

ਇਸ ਲੈਬ ਵਿੱਚ Qwen3-0.6B ਨੂੰ ਹਵਾਲਾ ਉਦਾਹਰਨ ਵਜੋਂ ਵਰਤਿਆ ਗਿਆ ਹੈ, ਕਿਉਂਕਿ ਇਹ ਛੋਟਾ ਹੈ, ਤੇਜ਼ੀ ਨਾਲ ਕੰਪਾਇਲ ਹੁੰਦਾ ਹੈ ਅਤੇ Apache 2.0 ਲਾਇਸੈਂਸ ਹੇਠ ਮੁਫ਼ਤ ਉਪਲਬਧ ਹੈ। ਹਾਲਾਂਕਿ, ਤੁਸੀਂ ਹੋਰ ਕਈ ਮਾਡਲ ਕੰਪਾਇਲ ਕਰ ਸਕਦੇ ਹੋ। ਇੱਥੇ ਕੁਝ ਸੁਝਾਅ ਹਨ:

| ਮਾਡਲ | Hugging Face ID | ਪੈਰਾਮੀਟਰ | ਲਾਇਸੈਂਸ | ਨੋਟਸ |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | ਬਹੁਤ ਛੋਟਾ, ਤੇਜ਼ ਕੰਪਾਇਲੇਸ਼ਨ, ਜਾਂਚ ਲਈ ਵਧੀਆ |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | ਬਿਹਤਰ ਗੁਣਵੱਤਾ, ਫਿਰ ਵੀ ਤੇਜ਼ੀ ਨਾਲ ਕੰਪਾਇਲ ਹੁੰਦਾ ਹੈ |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | ਉੱਚ ਗੁਣਵੱਤਾ, ਵਧੇਰੇ RAM ਦੀ ਲੋੜ |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Hugging Face 'ਤੇ ਲਾਇਸੈਂਸ ਸਵੀਕਾਰ ਕਰਨਾ ਲਾਜ਼ਮੀ ਹੈ |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | ਉੱਚ ਗੁਣਵੱਤਾ, ਵੱਡਾ ਡਾਊਨਲੋਡ ਅਤੇ ਲੰਮਾ ਕੰਪਾਇਲੇਸ਼ਨ ਸਮਾਂ |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | ਪਹਿਲਾਂ ਹੀ Foundry Local ਕੈਟਾਲੌਗ ਵਿੱਚ ਮੌਜੂਦ (ਤੁਲਨਾ ਲਈ ਲਾਭਦਾਇਕ) |

> **ਲਾਇਸੈਂਸ ਬਾਰੇ ਯਾਦ ਦਿਹਾਨੀ:** ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ ਹਮੇਸ਼ਾ Hugging Face 'ਤੇ ਮਾਡਲ ਦਾ ਲਾਇਸੈਂਸ ਜਾਂਚੋ। ਕੁਝ ਮਾਡਲ, (ਜਿਵੇਂ ਕਿ Llama,) ਡਾਊਨਲੋਡ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਤੁਹਾਨੂੰ ਲਾਇਸੈਂਸ ਸਮਝੌਤਾ ਸਵੀਕਾਰ ਕਰਨ ਅਤੇ `huggingface-cli login` ਨਾਲ ਪ੍ਰਮਾਣਿਤ ਹੋਣ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

---

## ਧਾਰਨਾਵਾਂ: ਕਸਟਮ ਮਾਡਲ ਕਦੋਂ ਵਰਤਣੇ ਹਨ

| ਸਥਿਤੀ | ਆਪਣਾ ਮਾਡਲ ਕੰਪਾਇਲ ਕਿਉਂ ਕਰੀਏ? |
|----------|----------------------|
| **ਤੁਹਾਨੂੰ ਲੋੜੀਂਦਾ ਮਾਡਲ ਕੈਟਾਲੌਗ ਵਿੱਚ ਨਹੀਂ ਹੈ** | Foundry Local ਕੈਟਾਲੌਗ ਚੁਣੇ ਹੋਏ ਮਾਡਲਾਂ ਦਾ ਹੈ। ਜੇ ਤੁਹਾਡਾ ਚਾਹੀਦਾ ਮਾਡਲ ਸੂਚੀਬੱਧ ਨਹੀਂ ਹੈ, ਤਾਂ ਇਸਨੂੰ ਖੁਦ ਕੰਪਾਇਲ ਕਰੋ। |
| **ਫਾਈਨ-ਟਿਊਨ ਕੀਤੇ ਮਾਡਲ** | ਜੇ ਤੁਸੀਂ ਕਿਸੇ ਮਾਡਲ ਨੂੰ ਖੇਤਰ-ਵਿਸ਼ੇਸ਼ ਡਾਟਾ 'ਤੇ ਫਾਈਨ-ਟਿਊਨ ਕੀਤਾ ਹੈ, ਤਾਂ ਤੁਹਾਨੂੰ ਆਪਣੇ ਵਜ਼ਨ ਕੰਪਾਇਲ ਕਰਨੇ ਪੈਣਗੇ। |
| **ਖਾਸ ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਲੋੜਾਂ** | ਤੁਸੀਂ ਅਜਿਹੀ ਸ਼ੁੱਧਤਾ ਜਾਂ ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਰਣਨੀਤੀ ਚਾਹ ਸਕਦੇ ਹੋ ਜੋ ਕੈਟਾਲੌਗ ਦੀ ਡਿਫਾਲਟ ਸੈਟਿੰਗ ਤੋਂ ਵੱਖਰੀ ਹੋਵੇ। |
| **ਨਵੇਂ ਮਾਡਲ ਰਿਲੀਜ਼** | Hugging Face 'ਤੇ ਨਵਾਂ ਮਾਡਲ ਰਿਲੀਜ਼ ਹੋਣ 'ਤੇ, ਹੋ ਸਕਦਾ ਹੈ ਉਹ ਹਾਲੇ Foundry Local ਕੈਟਾਲੌਗ ਵਿੱਚ ਨਾ ਹੋਵੇ। ਇਸਨੂੰ ਖੁਦ ਕੰਪਾਇਲ ਕਰਨ ਨਾਲ ਤੁਹਾਨੂੰ ਤੁਰੰਤ ਪਹੁੰਚ ਮਿਲਦੀ ਹੈ। |
| **ਖੋਜ ਅਤੇ ਪ੍ਰਯੋਗ** | ਉਤਪਾਦਨ ਲਈ ਕੋਈ ਚੋਣ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਵੱਖ-ਵੱਖ ਮਾਡਲ ਆਰਕੀਟੈਕਚਰਾਂ, ਆਕਾਰਾਂ ਜਾਂ ਸੰਰਚਨਾਵਾਂ ਨੂੰ ਅਜ਼ਮਾਉਣਾ। |

---

## ਸਾਰ

ਇਸ ਲੈਬ ਵਿੱਚ ਤੁਸੀਂ ਸਿੱਖਿਆ ਕਿ ਕਿਵੇਂ:

| ਕਦਮ | ਤੁਸੀਂ ਕੀ ਕੀਤਾ |
|------|-------------|
| 1 | ONNX Runtime GenAI ਮਾਡਲ ਬਿਲਡਰ ਇੰਸਟਾਲ ਕੀਤਾ |
| 2 | Hugging Face ਤੋਂ `Qwen/Qwen3-0.6B` ਨੂੰ ਇੱਕ ਅਨੁਕੂਲਿਤ ONNX ਮਾਡਲ ਵਿੱਚ ਕੰਪਾਇਲ ਕੀਤਾ |
| 3 | SDK ਕੈਸ਼ ਖੋਜ ਲਈ ਮਾਡਲ ਮੈਟਾਡਾਟਾ ਬਣਾਇਆ |
| 4 | ਕੰਪਾਇਲ ਕੀਤੇ ਮਾਡਲ ਨੂੰ CLI ਨਾਲ ਰਜਿਸਟਰ ਕੀਤਾ |
| 5 | CLI ਰਾਹੀਂ ਕਸਟਮ ਮਾਡਲ ਨਾਲ ਇੰਟਰਐਕਟਿਵ ਚੈਟ ਕੀਤੀ |
| 6 | OpenAI-ਅਨੁਕੂਲ REST API ਰਾਹੀਂ ਮਾਡਲ ਨੂੰ ਪੁੱਛਿਆ |
| 7 | Python, JavaScript ਅਤੇ C ਤੋਂ ਜੁੜੇ# OpenAI SDK ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ |
| 8 | ਕਸਟਮ ਮਾਡਲਾਂ ਲਈ ਮੌਜੂਦਾ SDK ਉਦਾਹਰਨਾਂ ਦੀ ਪੜਚੋਲ ਕੀਤੀ |

ਅਨੁਕੂਲ ਮਾਡਲਾਂ ਲਈ ਸਮਰਥਿਤ ਆਰਕੀਟੈਕਚਰ, ONNX Runtime GenAI ਐਸੈੱਟ ਅਤੇ ਢੁਕਵੀਂ ਸੰਰਚਨਾ ਲੋੜੀਂਦੀ ਹੈ। OpenAI-ਅਨੁਕੂਲ API ਕਲਾਇੰਟਾਂ ਨੂੰ ਸਥਾਨਕ ਸੇਵਾ ਰਾਹੀਂ ਰਜਿਸਟਰ ਕੀਤਾ ਮਾਡਲ ਵਰਤਣ ਦਿੰਦੀ ਹੈ।

---

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

| ਧਾਰਨਾ | ਵੇਰਵਾ |
|---------|--------|
| ONNX Runtime GenAI ਮਾਡਲ ਬਿਲਡਰ | ਇੱਕੋ ਕਮਾਂਡ ਵਿੱਚ ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਸਮੇਤ Hugging Face ਮਾਡਲਾਂ ਨੂੰ ONNX ਫਾਰਮੈਟ ਵਿੱਚ ਬਦਲਦਾ ਹੈ |
| ONNX ਫਾਰਮੈਟ | Foundry Local ਲਈ ONNX Runtime GenAI ਸੰਰਚਨਾ ਵਾਲੇ ONNX ਮਾਡਲ ਲਾਜ਼ਮੀ ਹਨ |
| ਚੈਟ ਟੈਂਪਲੇਟ | ਮਾਡਲ ਦਾ ਟੋਕਨਾਈਜ਼ਰ ਅਤੇ ਟੈਂਪਲੇਟ ਦੱਸਦੇ ਹਨ ਕਿ ਪ੍ਰੋਂਪਟਾਂ ਨੂੰ ਕਿਵੇਂ ਫਾਰਮੈਟ ਕਰਨਾ ਹੈ |
| ਹਾਰਡਵੇਅਰ ਟਾਰਗੇਟ | CPU, NVIDIA GPU, (CUDA), DirectML (Windows GPU)ਜਾਂ WebGPU ਲਈ ਆਪਣੇ ਹਾਰਡਵੇਅਰ ਅਨੁਸਾਰ ਕੰਪਾਇਲ ਕਰੋ |
| ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ | ਘੱਟ ਸ਼ੁੱਧਤਾ ਵਾਲਾ (int4) ਆਕਾਰ ਘਟਾਉਂਦਾ ਅਤੇ ਕੁਝ ਸ਼ੁੱਧਤਾ ਦੀ ਕੀਮਤ 'ਤੇ ਗਤੀ ਵਧਾਉਂਦਾ ਹੈ; fp16 GPU 'ਤੇ ਉੱਚ ਗੁਣਵੱਤਾ ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ |
| API ਅਨੁਕੂਲਤਾ | ਕਸਟਮ ਮਾਡਲ ਬਿਲਟ-ਇਨ ਮਾਡਲਾਂ ਵਾਲੀ ਹੀ OpenAI-ਅਨੁਕੂਲ API ਵਰਤਦੇ ਹਨ |
| Foundry Local SDK | ਕਸਟਮ ਮਾਡਲ ਲੱਭਣ ਲਈ SDK ਦਾ ਕੈਸ਼ ਜਾਂ ਸਥਾਨਕ ਕੈਟਾਲੌਗ ਸੰਰਚਿਤ ਕਰੋ |

---

## ਹੋਰ ਪੜ੍ਹੋ

| ਸਰੋਤ | ਲਿੰਕ |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local ਕਸਟਮ ਮਾਡਲ ਗਾਈਡ | [Foundry Local ਲਈ ਮਾਡਲ ਕੰਪਾਇਲ ਕਰੋ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 ਮਾਡਲ ਪਰਿਵਾਰ | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive ਦਸਤਾਵੇਜ਼ | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## ਅਗਲੇ ਕਦਮ

ਅੱਗੇ ਜਾਰੀ ਰੱਖੋ [ਭਾਗ 11: ਸਥਾਨਕ ਮਾਡਲਾਂ ਨਾਲ ਟੂਲ ਕਾਲਿੰਗ](part11-tool-calling.md) ਇਹ ਸਿੱਖਣ ਲਈ ਕਿ ਆਪਣੇ ਸਥਾਨਕ ਮਾਡਲਾਂ ਨੂੰ ਬਾਹਰੀ ਫੰਕਸ਼ਨ ਕਾਲ ਕਰਨ ਲਈ ਕਿਵੇਂ ਸਮਰੱਥ ਬਣਾਉਣਾ ਹੈ।

[← ਭਾਗ 9: Whisper ਨਾਲ ਵੌਇਸ ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ](part9-whisper-voice-transcription.md) | [ਭਾਗ 11: ਟੂਲ ਕਾਲਿੰਗ →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->