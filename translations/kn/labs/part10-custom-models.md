![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ಭಾಗ 10: Foundry Local ಜೊತೆಗೆ ಕಸ್ಟಮ್ ಅಥವಾ Hugging Face ಮಾದರಿಗಳನ್ನು ಬಳಸುವುದು

> **ಗುರಿ:** ಹೊಂದಾಣಿಕೆಯ Hugging Face ಮಾದರಿಯನ್ನು ONNX ಸ್ವರೂಪಕ್ಕೆ ಕಂಪೈಲ್ ಮಾಡುವುದು, ಅದನ್ನು Foundry Local ನಲ್ಲಿ ನೋಂದಾಯಿಸುವುದು ಮತ್ತು CLI ಹಾಗೂ OpenAI-ಹೊಂದಾಣಿಕೆಯ API ಬಳಸುವುದು ಹೇಗೆಂದು ತಿಳಿಯಿರಿ.

## ಅವಲೋಕನ

Foundry Local ಪೂರ್ವಕಂಪೈಲ್ ಮಾಡಿದ ಮಾದರಿಗಳ ಕ್ಯಾಟಲಾಗ್‌ನೊಂದಿಗೆ ಬರುತ್ತದೆ, ಆದರೆ ನೀವು ಆ ಪಟ್ಟಿಗೆ ಮಾತ್ರ ಸೀಮಿತರಾಗಿಲ್ಲ. ಲಭ್ಯವಿರುವ ಕೆಲವು ಭಾಷಾ ಮಾದರಿಗಳನ್ನು [Hugging Face](https://huggingface.co/) ನಲ್ಲಿ ಅಥವಾ ಸ್ಥಳೀಯವಾಗಿ PyTorch / Safetensors ಸ್ವರೂಪದಲ್ಲಿ ಸಂಗ್ರಹಿಸಿರುವುದನ್ನು ಹೊಂದಾಣಿಕೆಯ ONNX Runtime GenAI ಮಾದರಿಯಾಗಿ ಪರಿವರ್ತಿಸಬಹುದು. ಬೆಂಬಲವು ಮಾದರಿ ಆರ್ಕಿಟೆಕ್ಚರ್, ಪರಿವರ್ತನಾ ಪರಿಕರಗಳು ಮತ್ತು ಗುರಿ ಹಾರ್ಡ್‌ವೇರ್ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿದೆ.

ಕೆಳಗಿನ ಅಭ್ಯಾಸಗಳು **ONNX Runtime GenAI Model Builder**. ಅನ್ನು ಅನ್ವೇಷಿಸುತ್ತವೆ. Microsoft ಇವುಗಳನ್ನೂ ದಾಖಲಿಸಿದೆ: [ಮಾದರಿ ಕಂಪೈಲೇಶನ್‌ಗಾಗಿ Olive](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ಮತ್ತು ಪ್ರಸ್ತುತ ಮಾದರಿ-ನಿರ್ದಿಷ್ಟ ರೆಸಿಪಿಗಳನ್ನು ಪರಿಶೀಲಿಸಲು ಶಿಫಾರಸು ಮಾಡುತ್ತದೆ. ಬಿಡುಗಡೆಗಳ ನಡುವೆ ಪರಿವರ್ತನಾ ಆಜ್ಞೆಗಳು ಮತ್ತು ಬೆಂಬಲಿತ ಆರ್ಕಿಟೆಕ್ಚರ್‌ಗಳು ಬದಲಾಗಬಹುದು.

ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ **Qwen/Qwen3-0.6B** ಅನ್ನು Hugging Face ನಿಂದ ಉದಾಹರಣೆಯಾಗಿ ಬಳಸಲಾಗಿದೆ. ಈ ಉದಾಹರಣೆಗೆ ಮಾದರಿಯನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಬೇಕಾಗುತ್ತದೆ ಮತ್ತು ಪ್ರಸ್ತುತ ಇರುವ ಪ್ರತಿಯೊಂದು model-builder ಬಿಡುಗಡೆ ಜೊತೆಗೆ ಮರುಪರಿಶೀಲನೆ ಮಾಡಲಾಗಿಲ್ಲ. ಪರಿವರ್ತನೆ ವಿಫಲವಾದರೆ, ಮುಂದುವರಿಯುವ ಮೊದಲು ಪ್ರಸ್ತುತ [Foundry Local ಕಂಪೈಲೇಶನ್ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ಮತ್ತು ಮಾದರಿಯ ರೆಸಿಪಿಯನ್ನು ನೋಡಿ.

---

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಪ್ರಯೋಗಾಲಯದ ಕೊನೆಯಲ್ಲಿ ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- ಕಸ್ಟಮ್ ಮಾದರಿ ಕಂಪೈಲೇಶನ್ ಏಕೆ ಉಪಯುಕ್ತ ಮತ್ತು ಯಾವಾಗ ಅಗತ್ಯವಾಗಬಹುದು ಎಂಬುದನ್ನು ವಿವರಿಸುವುದು
- ONNX Runtime GenAI model builder ಅನ್ನು ಸ್ಥಾಪಿಸುವುದು
- ಒಂದೇ ಆಜ್ಞೆಯೊಂದಿಗೆ Hugging Face ಮಾದರಿಯನ್ನು ಆಪ್ಟಿಮೈಸ್ ಮಾಡಿದ ONNX ಸ್ವರೂಪಕ್ಕೆ ಕಂಪೈಲ್ ಮಾಡುವುದು
- ಪ್ರಮುಖ ಕಂಪೈಲೇಶನ್ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು (ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪ್ರೊವೈಡರ್, ಪ್ರಿಸಿಷನ್)
- SDK ಕ್ಯಾಶ್ ಕಂಡುಹಿಡಿಯಲು ಮಾದರಿ ಮೆಟಾಡೇಟಾ ರಚಿಸುವುದು
- ಹೊಂದಾಣಿಕೆಯ ಕಂಪೈಲ್ ಮಾಡಿದ ಮಾದರಿಯನ್ನು Foundry Local CLI ಯಲ್ಲಿ ನೋಂದಾಯಿಸುವುದು
- CLI, REST API ಮತ್ತು OpenAI SDK ಬಳಸಿ ಕಸ್ಟಮ್ ಮಾದರಿಯ ವಿರುದ್ಧ ಇನ್‌ಫರೆನ್ಸ್ ನಡೆಸುವುದು

---

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

| ಅವಶ್ಯಕತೆ | ವಿವರಗಳು |
|-------------|---------|
| **Foundry Local CLI** | ಸ್ಥಾಪಿತವಾಗಿರಬೇಕು ಮತ್ತು ನಿಮ್ಮ `PATH` ([ಭಾಗ 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | ಕಾರ್ಯಾಗಾರವು ಬೆಂಬಲಿಸುವ Python ಆವೃತ್ತಿಗಳ ವ್ಯಾಪ್ತಿ; builder ಗೂ ತನ್ನದೇ ಆದ ಆವೃತ್ತಿ ಅವಶ್ಯಕತೆಗಳಿವೆ |
| **pip** | Python ಪ್ಯಾಕೇಜ್ ನಿರ್ವಾಹಕ |
| **ಡಿಸ್ಕ್ ಸ್ಥಳ** | ಮೂಲ ಮತ್ತು ಕಂಪೈಲ್ ಮಾಡಿದ ಮಾದರಿ ಫೈಲ್‌ಗಳಿಗಾಗಿ ಕನಿಷ್ಠ 5 GB ಖಾಲಿ ಸ್ಥಳ |
| **Hugging Face ಖಾತೆ** | ಕೆಲವು ಮಾದರಿಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುವ ಮೊದಲು ಅವುಗಳ ಪರವಾನಗಿಯನ್ನು ಒಪ್ಪಿಕೊಳ್ಳಬೇಕಾಗುತ್ತದೆ. Qwen3-0.6B Apache 2.0 ಪರವಾನಗಿಯನ್ನು ಬಳಸುತ್ತದೆ ಮತ್ತು ಉಚಿತವಾಗಿ ಲಭ್ಯವಿದೆ. |

---

## ಪರಿಸರ ಸಿದ್ಧತೆ

ಮಾದರಿ ಕಂಪೈಲೇಶನ್‌ಗೆ ಹಲವು ದೊಡ್ಡ Python ಪ್ಯಾಕೇಜ್‌ಗಳ ಅಗತ್ಯವಿದೆ (PyTorch, ONNX Runtime GenAI, Transformers). ಇವು ನಿಮ್ಮ ಸಿಸ್ಟಮ್ Python ಅಥವಾ ಇತರ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರದಂತೆ ಪ್ರತ್ಯೇಕ ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರಚಿಸಿ.

```bash
# From the repository root
python -m venv .venv
```

ಪರಿಸರವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

ಅವಲಂಬನೆ ಪರಿಹಾರದ ಸಮಸ್ಯೆಗಳನ್ನು ತಪ್ಪಿಸಲು pip ಅನ್ನು ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಿ:

```bash
python -m pip install --upgrade pip
```

> **ಸಲಹೆ:** ಹಿಂದಿನ ಪ್ರಯೋಗಾಲಯಗಳಿಂದ ನಿಮ್ಮ ಬಳಿ ಈಗಾಗಲೇ `.venv` ಇದ್ದರೆ, ಅದನ್ನೇ ಮರುಬಳಕೆ ಮಾಡಬಹುದು. ಮುಂದುವರಿಯುವ ಮೊದಲು ಅದು ಸಕ್ರಿಯವಾಗಿದೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ.

---

## ಪರಿಕಲ್ಪನೆ: ಕಂಪೈಲೇಶನ್ ಪೈಪ್‌ಲೈನ್

Foundry Local ಗೆ ONNX ಸ್ವರೂಪದಲ್ಲಿರುವ, ONNX Runtime GenAI ಸಂರಚನೆಯುಳ್ಳ ಮಾದರಿಗಳ ಅಗತ್ಯವಿದೆ. Hugging Face ನಲ್ಲಿನ ಹೆಚ್ಚಿನ ಓಪನ್-ಸೋರ್ಸ್ ಮಾದರಿಗಳನ್ನು PyTorch ಅಥವಾ Safetensors ತೂಕಗಳಾಗಿ ವಿತರಿಸಲಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಅವುಗಳನ್ನು ಪರಿವರ್ತಿಸಬೇಕಾಗುತ್ತದೆ.

![ಕಸ್ಟಮ್ ಮಾದರಿ ಕಂಪೈಲೇಶನ್ ಪೈಪ್‌ಲೈನ್](../../../images/custom-model-pipeline.svg)

### Model Builder ಏನು ಮಾಡುತ್ತದೆ?

1. **ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ** Hugging Face ನಿಂದ ಮೂಲ ಮಾದರಿಯನ್ನು (ಅಥವಾ ಸ್ಥಳೀಯ ಪಥದಿಂದ ಓದುತ್ತದೆ).
2. **ಪರಿವರ್ತಿಸುತ್ತದೆ** PyTorch / Safetensors ತೂಕಗಳನ್ನು ONNX ಸ್ವರೂಪಕ್ಕೆ.
3. **ಕ್ವಾಂಟೈಸ್ ಮಾಡುತ್ತದೆ** ಮಾದರಿಯನ್ನು ಕಡಿಮೆ ಪ್ರಿಸಿಷನ್‌ಗೆ (ಉದಾಹರಣೆಗೆ, int4) ಪರಿವರ್ತಿಸಿ ಮೆಮೊರಿ ಬಳಕೆಯನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ ಮತ್ತು ಥ್ರೂಪುಟ್ ಸುಧಾರಿಸುತ್ತದೆ.
4. **ರಚಿಸುತ್ತದೆ** ONNX Runtime GenAI ಸಂರಚನೆಯನ್ನು (`genai_config.json`), ಚಾಟ್ ಟೆಂಪ್ಲೇಟ್ ಅನ್ನು (`chat_template.jinja`)ಮತ್ತು Foundry Local ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡಿ ಸರ್ವ್ ಮಾಡಲು ಅಗತ್ಯವಿರುವ ಎಲ್ಲಾ ಟೋಕನೈಸರ್ ಫೈಲ್‌ಗಳನ್ನು.

### ONNX Runtime GenAI Model Builder ಮತ್ತು Microsoft Olive

ನೀವು **Microsoft Olive** ಅನ್ನು ಮಾದರಿ ಆಪ್ಟಿಮೈಸೇಶನ್‌ಗಾಗಿ ಪರ್ಯಾಯ ಸಾಧನವಾಗಿ ಕಾಣಬಹುದು. ಎರಡೂ ಸಾಧನಗಳು ONNX ಮಾದರಿಗಳನ್ನು ರಚಿಸಬಹುದು, ಆದರೆ ಅವು ವಿಭಿನ್ನ ಉದ್ದೇಶಗಳಿಗೆ ಸೇವೆ ಸಲ್ಲಿಸುತ್ತವೆ ಮತ್ತು ವಿಭಿನ್ನ ಅನುಕೂಲ-ಅನಾನುಕೂಲಗಳನ್ನು ಹೊಂದಿವೆ:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **ಪ್ಯಾಕೇಜ್** | `onnxruntime-genai` | `olive-ai` |
| **ಪ್ರಮುಖ ಉದ್ದೇಶ** | ONNX Runtime GenAI ಇನ್‌ಫರೆನ್ಸ್‌ಗಾಗಿ ಜನರೇಟಿವ್ AI ಮಾದರಿಗಳನ್ನು ಪರಿವರ್ತಿಸುವುದು ಮತ್ತು ಕ್ವಾಂಟೈಸ್ ಮಾಡುವುದು | ಹಲವು ಬ್ಯಾಕೆಂಡ್‌ಗಳು ಮತ್ತು ಹಾರ್ಡ್‌ವೇರ್ ಗುರಿಗಳನ್ನು ಬೆಂಬಲಿಸುವ ಸಂಪೂರ್ಣ ಮಾದರಿ ಆಪ್ಟಿಮೈಸೇಶನ್ ಫ್ರೇಮ್‌ವರ್ಕ್ |
| **ಬಳಕೆಯ ಸರಳತೆ** | ಒಂದೇ ಆಜ್ಞೆ — ಒಂದೇ ಹಂತದಲ್ಲಿ ಪರಿವರ್ತನೆ + ಕ್ವಾಂಟೈಸೇಶನ್ | ವರ್ಕ್‌ಫ್ಲೋ ಆಧಾರಿತ — YAML ಮೂಲಕ ಕಾನ್ಫಿಗರ್ ಮಾಡಬಹುದಾದ ಬಹು-ಹಂತದ ಪೈಪ್‌ಲೈನ್‌ಗಳು/JSON |
| **ಔಟ್‌ಪುಟ್ ಸ್ವರೂಪ** | ONNX Runtime GenAI ಸ್ವರೂಪ | ವರ್ಕ್‌ಫ್ಲೋಗೆ ಅನುಗುಣವಾಗಿ ಸಾಮಾನ್ಯ ONNX, ONNX Runtime GenAI ಅಥವಾ ಇತರ ಸ್ವರೂಪಗಳು |
| **ಹಾರ್ಡ್‌ವೇರ್ ಗುರಿಗಳು** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN ಮತ್ತು ಇನ್ನಷ್ಟು |
| **ಕ್ವಾಂಟೈಸೇಶನ್ ಆಯ್ಕೆಗಳು** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, ಜೊತೆಗೆ ಗ್ರಾಫ್ ಆಪ್ಟಿಮೈಸೇಶನ್‌ಗಳು ಮತ್ತು ಲೇಯರ್-ವಾರು ಟ್ಯೂನಿಂಗ್ |
| **ಮಾದರಿ ವ್ಯಾಪ್ತಿ** | ಜನರೇಟಿವ್ AI ಮಾದರಿಗಳು (LLMಗಳು, SLMಗಳು) | ONNX ಗೆ ಪರಿವರ್ತಿಸಬಹುದಾದ ಯಾವುದೇ ಮಾದರಿ (ದೃಷ್ಟಿ, NLP, ಆಡಿಯೊ, ಮಲ್ಟಿಮೋಡಲ್) |
| **ಅತ್ಯುತ್ತಮ ಬಳಕೆ** | ಸ್ಥಳೀಯ ಇನ್‌ಫರೆನ್ಸ್‌ಗಾಗಿ ಒಂದೇ ಮಾದರಿಯನ್ನು ತ್ವರಿತವಾಗಿ ಕಂಪೈಲ್ ಮಾಡುವುದು | ಸೂಕ್ಷ್ಮ ಆಪ್ಟಿಮೈಸೇಶನ್ ನಿಯಂತ್ರಣ ಅಗತ್ಯವಿರುವ ಉತ್ಪಾದನಾ ಪೈಪ್‌ಲೈನ್‌ಗಳು |
| **ಅವಲಂಬನೆಗಳ ಗಾತ್ರ** | ಮಧ್ಯಮ (PyTorch, Transformers, ONNX Runtime) | ಹೆಚ್ಚು (Olive ಫ್ರೇಮ್‌ವರ್ಕ್ ಮತ್ತು ವರ್ಕ್‌ಫ್ಲೋಗೆ ಅನುಗುಣವಾಗಿ ಐಚ್ಛಿಕ ಹೆಚ್ಚುವರಿ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಸೇರಿಸುತ್ತದೆ) |
| **Foundry Local ಏಕೀಕರಣ** | ಹೊಂದಾಣಿಕೆಯ ಆಸ್ತಿಗಳು ಮತ್ತು ನೋಂದಣಿ ಅಗತ್ಯವಿದೆ | ಆಯ್ಕೆ ಮಾಡಿದ ರೆಸಿಪಿ ಮತ್ತು ಔಟ್‌ಪುಟ್ ಸ್ವರೂಪವನ್ನು ಅವಲಂಬಿಸಿದೆ |

> **ಸೂಚನೆ:** Model Builder ಔಟ್‌ಪುಟ್ ಮತ್ತು ಹಾರ್ಡ್‌ವೇರ್ ಬೆಂಬಲವು ಆವೃತ್ತಿ ಹಾಗೂ ಮಾದರಿಗೆ ಅನುಗುಣವಾಗಿ ಬದಲಾಗುತ್ತವೆ. ಪ್ರಸ್ತುತ [Foundry Local ಕಂಪೈಲೇಶನ್ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) Olive ಅನ್ನು ಬಳಸುತ್ತದೆ; ನವೀಕೃತ ಪರಿವರ್ತನಾ ಮಾರ್ಗಕ್ಕಾಗಿ ಅದನ್ನು ಮತ್ತು [Olive ದಸ್ತಾವೇಜನ್ನು](https://microsoft.github.io/Olive/) ಪರಿಶೀಲಿಸಿ. ಕಂಪೈಲೇಶನ್ ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ ಲಿಂಕ್ ಮಾಡಲಾದ ರೆಸಿಪಿ ರೆಪೊಸಿಟರಿ ಪರಿಶೀಲನೆಯ ಸಮಯದಲ್ಲಿ ಲಭ್ಯವಿರಲಿಲ್ಲ.

> **ಸೂಚನೆ:** ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿನ Qwen3 ಪರಿವರ್ತನೆ ಮತ್ತು ನಂತರದ ನೋಂದಣಿಯನ್ನು ಪ್ರಸ್ತುತ ಪರಿಕರಗಳೊಂದಿಗೆ ಆರಂಭದಿಂದ ಕೊನೆಯವರೆಗೆ ಮರುಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ. ಅವು ವಿಫಲವಾದರೆ, ಪ್ರಸ್ತುತ Foundry Local ಕಂಪೈಲೇಶನ್ ಮಾರ್ಗದರ್ಶಿ ಮತ್ತು ಅದರಲ್ಲಿ ಬೆಂಬಲಿತವಾಗಿರುವ ರೆಸಿಪಿಯನ್ನು ಬಳಸಿ.

---

## ಪ್ರಯೋಗಾಲಯದ ಅಭ್ಯಾಸಗಳು

### ಅಭ್ಯಾಸ 1: ONNX Runtime GenAI Model Builder ಅನ್ನು ಸ್ಥಾಪಿಸಿ

Model Builder ಪರಿಕರವನ್ನು ಒಳಗೊಂಡಿರುವ ONNX Runtime GenAI ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಸ್ಥಾಪಿಸಿ:

```bash
pip install onnxruntime-genai
```

Model Builder ಲಭ್ಯವಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ ಅನುಸ್ಥಾಪನೆಯನ್ನು ದೃಢಪಡಿಸಿ:

```bash
python -m onnxruntime_genai.models.builder --help
```

ಇವುಗಳಂತಹ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವ ಸಹಾಯ ಔಟ್‌ಪುಟ್ ಕಾಣಬೇಕು: `-m` (ಮಾದರಿ ಹೆಸರು), `-o` (ಔಟ್‌ಪುಟ್ ಪಥ), `-p` (ಪ್ರಿಸಿಷನ್)ಮತ್ತು `-e` (ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪ್ರೊವೈಡರ್).

> **ಸೂಚನೆ:** Model Builder, PyTorch, Transformers, ONNX IR ಮತ್ತು ಇತರ ಪ್ಯಾಕೇಜ್‌ಗಳ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿದೆ. ಕೇವಲ `onnxruntime-genai` ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಸ್ಥಾಪಿಸುವುದರಿಂದ ಈ builder ಅವಲಂಬನೆಗಳು ಸ್ಥಾಪನೆಯಾಗದೇ ಇರಬಹುದು. ಸಹಾಯ ಆಜ್ಞೆಯು ಕಾಣೆಯಾದ ಮಾಡ್ಯೂಲ್ ಬಗ್ಗೆ ತಿಳಿಸಿದರೆ, ನಿಮ್ಮ ಅನುಮೋದಿತ ಪ್ಯಾಕೇಜ್ ಮೂಲದಿಂದ ಅಗತ್ಯ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.

ನೀವು ನಂಬುವ ಮೂಲಗಳಿಂದ ಮಾತ್ರ ಮಾದರಿಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಮತ್ತು ಅವುಗಳ ಪರವಾನಗಿಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. Builder ನ `hf_remote=true` ಆಯ್ಕೆಯು ಮಾದರಿಯೊಂದಿಗೆ ಒದಗಿಸಲಾದ ಕೋಡ್ ರನ್ ಆಗಲು ಅನುಮತಿಸುತ್ತದೆ; ಆ ಕೋಡ್ ಅನ್ನು ಪರಿಶೀಲಿಸಿ ನಂಬುವವರೆಗೆ ಇದನ್ನು ನಿಷ್ಕ್ರಿಯವಾಗಿಯೇ ಬಿಡಿ. ನೋಡಿ: [builder ದಸ್ತಾವೇಜುಗಳು](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### ಅಭ್ಯಾಸ 2: CPU ಗಾಗಿ Qwen3-0.6B ಅನ್ನು ಕಂಪೈಲ್ ಮಾಡಿ

Hugging Face ನಿಂದ Qwen3-0.6B ಮಾದರಿಯನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ, int4 ಕ್ವಾಂಟೈಸೇಶನ್‌ನೊಂದಿಗೆ CPU ಇನ್‌ಫರೆನ್ಸ್‌ಗಾಗಿ ಕಂಪೈಲ್ ಮಾಡಲು ಈ ಕೆಳಗಿನ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ:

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

#### ಪ್ರತಿಯೊಂದು ಪ್ಯಾರಾಮೀಟರ್ ಏನು ಮಾಡುತ್ತದೆ

| ಪ್ಯಾರಾಮೀಟರ್ | ಉದ್ದೇಶ | ಬಳಸಿದ ಮೌಲ್ಯ |
|-----------|---------|------------|
| `-m` | Hugging Face ಮಾದರಿ ID ಅಥವಾ ಸ್ಥಳೀಯ ಡೈರೆಕ್ಟರಿ ಪಥ | `Qwen/Qwen3-0.6B` |
| `-o` | ಕಂಪೈಲ್ ಮಾಡಿದ ONNX ಮಾದರಿಯನ್ನು ಉಳಿಸುವ ಡೈರೆಕ್ಟರಿ | `models/qwen3` |
| `-p` | ಕಂಪೈಲೇಶನ್ ಸಮಯದಲ್ಲಿ ಅನ್ವಯಿಸುವ ಕ್ವಾಂಟೈಸೇಶನ್ ಪ್ರಿಸಿಷನ್ | `int4` |
| `-e` | ONNX Runtime ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪ್ರೊವೈಡರ್ (ಗುರಿ ಹಾರ್ಡ್‌ವೇರ್) | `cpu` |
| `--extra_options hf_token=false` | Hugging Face ದೃಢೀಕರಣವನ್ನು ಬಿಟ್ಟುಬಿಡುತ್ತದೆ (ಸಾರ್ವಜನಿಕ ಮಾದರಿಗಳಿಗೆ ಸೂಕ್ತ) | `hf_token=false` |

ಕಂಪೈಲೇಶನ್ ಸಮಯ ಮತ್ತು ಮೆಮೊರಿ ಬಳಕೆ ಹಾರ್ಡ್‌ವೇರ್, ಮಾದರಿ ಮತ್ತು builder ಆವೃತ್ತಿಯನ್ನು ಅವಲಂಬಿಸಿರುತ್ತವೆ.

ಆಜ್ಞೆ ಪೂರ್ಣಗೊಂಡ ನಂತರ, ನೀವು `models/qwen3` ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಕಂಪೈಲ್ ಮಾಡಿದ ಮಾದರಿ ಫೈಲ್‌ಗಳನ್ನು ಕಾಣಬೇಕು. ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಿ:

```bash
ls models/qwen3
```

ಇವುಗಳಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ: `genai_config.json`, ONNX ಮಾದರಿ ಆಸ್ತಿಗಳು ಮತ್ತು ಟೋಕನೈಸರ್ ಸಂರಚನೆ. ಹೆಸರುಗಳು ಮತ್ತು ಸಹಾಯಕ ಫೈಲ್‌ಗಳು ಮಾದರಿ ಹಾಗೂ builder ಆವೃತ್ತಿಗೆ ಅನುಗುಣವಾಗಿ ಬದಲಾಗಬಹುದು.

---

### ಅಭ್ಯಾಸ 3: GPU ಗಾಗಿ ಕಂಪೈಲ್ ಮಾಡಿ (ಐಚ್ಛಿಕ)

CUDA ಬೆಂಬಲವಿರುವ NVIDIA GPU ನಿಮ್ಮಲ್ಲಿದ್ದರೆ, ವೇಗವಾದ ಇನ್‌ಫರೆನ್ಸ್‌ಗಾಗಿ GPU-ಆಪ್ಟಿಮೈಸ್ ಮಾಡಿದ ರೂಪಾಂತರವನ್ನು ಕಂಪೈಲ್ ಮಾಡಬಹುದು:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **ಸೂಚನೆ:** GPU ಕಂಪೈಲೇಶನ್‌ಗೆ `onnxruntime-gpu` ಮತ್ತು ಕಾರ್ಯನಿರ್ವಹಿಸುವ CUDA ಅನುಸ್ಥಾಪನೆ ಅಗತ್ಯ. ಇವು ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, Model Builder ದೋಷವನ್ನು ತೋರಿಸುತ್ತದೆ. ಈ ಅಭ್ಯಾಸವನ್ನು ಬಿಟ್ಟು CPU ರೂಪಾಂತರದೊಂದಿಗೆ ಮುಂದುವರಿಯಬಹುದು.

#### ಹಾರ್ಡ್‌ವೇರ್-ನಿರ್ದಿಷ್ಟ ಕಂಪೈಲೇಶನ್ ಉಲ್ಲೇಖ

| ಗುರಿ | ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪ್ರೊವೈಡರ್ (`-e`) | ಶಿಫಾರಸು ಮಾಡಿದ ಪ್ರಿಸಿಷನ್ (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` ಅಥವಾ `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` ಅಥವಾ `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### ಪ್ರಿಸಿಷನ್‌ನಲ್ಲಿನ ವ್ಯತ್ಯಾಸಗಳು

| ಪ್ರಿಸಿಷನ್ | ಗಾತ್ರ | ಪರಿಗಣನೆಗಳು |
|-----------|------|----------------|
| `fp32` | ದೊಡ್ಡದು | ಮೂಲಮಾನದ ಮಟ್ಟ; ನಿಮ್ಮ ಹಾರ್ಡ್‌ವೇರ್‌ನಲ್ಲಿ ಹೋಲಿಕೆ ಮಾಡಿ |
| `fp16` | fp32 ಗಿಂತ ಚಿಕ್ಕದು | ಬೆಂಬಲಿತ GPU ಹಾರ್ಡ್‌ವೇರ್‌ಗೆ ಸಾಮಾನ್ಯವಾಗಿ ಸೂಕ್ತ |
| `int8` | ಚಿಕ್ಕ ತೂಕಗಳು | ನಿಮ್ಮ ಮಾದರಿಯ ಗುಣಮಟ್ಟ ಮತ್ತು ವೇಗವನ್ನು ಅಳೆಯಿರಿ |
| `int4` | ಚಿಕ್ಕ ತೂಕಗಳು | ನಿಮ್ಮ ಮಾದರಿಯ ಗುಣಮಟ್ಟ ಮತ್ತು ವೇಗವನ್ನು ಅಳೆಯಿರಿ |

ಕ್ವಾಂಟೈಸೇಶನ್ ವಿಭಿನ್ನ ಮಾದರಿಗಳು ಮತ್ತು ಸಾಧನಗಳಲ್ಲಿ ಗುಣಮಟ್ಟ ಹಾಗೂ ಕಾರ್ಯಕ್ಷಮತೆಯ ಮೇಲೆ ವಿಭಿನ್ನ ಪರಿಣಾಮ ಬೀರಬಹುದು. ನಿಮ್ಮ ಮಾದರಿ ಮತ್ತು ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪ್ರೊವೈಡರ್ ಬೆಂಬಲಿಸುವ ಆಯ್ಕೆಗಳನ್ನು ಬೆಂಚ್‌ಮಾರ್ಕ್ ಮಾಡಿ.

ಬೆಂಬಲಿತ CUDA ಸಂರಚನೆಗಳಿಗಾಗಿ, builder ಈ ಆಯ್ಕೆಯನ್ನೂ ಒದಗಿಸುತ್ತದೆ: `--extra_options use_cuda_bf16=true` BF16 ಇನ್‌ಪುಟ್ ಮತ್ತು ಔಟ್‌ಪುಟ್ ಪ್ರಕಾರಗಳಿಗಾಗಿ. ಪರಿಶೀಲಿಸಿ: [builder ಉಲ್ಲೇಖ](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) ಮಾದರಿ ಮತ್ತು ಆವೃತ್ತಿಯ ನಿರ್ಬಂಧಗಳಿಗಾಗಿ; BF16 ಎಲ್ಲ ಸಂದರ್ಭಗಳಲ್ಲೂ ಮೇಲಿನ `-p` ಮೌಲ್ಯಗಳಿಗೆ ಪರ್ಯಾಯವಲ್ಲ.

---

### ಅಭ್ಯಾಸ 4: ಮಾದರಿ ಸಂರಚನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ಕಂಪೈಲ್ ಮಾಡಿದ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ `genai_config.json` ಮತ್ತು ಮಾದರಿಯ ಟೋಕನೈಸರ್ ಹಾಗೂ ಚಾಟ್ ಟೆಂಪ್ಲೇಟ್ ಫೈಲ್‌ಗಳು ಇರಬೇಕು. ನಿಖರವಾದ ಫೈಲ್‌ಗಳು ಮತ್ತು ಟೆಂಪ್ಲೇಟ್ ಸ್ವರೂಪವು ಮಾದರಿ ಹಾಗೂ ಪರಿವರ್ತನಾ ಸಾಧನವನ್ನು ಅವಲಂಬಿಸಿರುತ್ತದೆ. ಔಟ್‌ಪುಟ್ ಭಿನ್ನವಾಗಿದ್ದರೆ, [ಪ್ರಸ್ತುತ ಕಂಪೈಲೇಶನ್ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ಪರಿಶೀಲಿಸಿ.

#### ಹಂತ 1: ಕಂಪೈಲ್ ಮಾಡಿದ ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಿ

ಕಂಪೈಲ್ ಮಾಡಿದ ಮಾದರಿ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿರುವ ವಿಷಯಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ:

```bash
ls models/qwen3
```

ರಚಿಸಲಾದ ONNX ಆಸ್ತಿಗಳು, `genai_config.json`ಮತ್ತು ಟೋಕನೈಸರ್ ಫೈಲ್‌ಗಳಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ. ಪ್ರತ್ಯೇಕ ಚಾಟ್ ಟೆಂಪ್ಲೇಟ್ ಫೈಲ್ ಇರದೇ ಇರಬಹುದು.

#### ಹಂತ 2: SDK ಕ್ಯಾಶ್ ಪತ್ತೆಗಾಗಿ ಮೆಟಾಡೇಟಾ ರಚಿಸಿ

ಪ್ರಸ್ತುತ ಕಂಪೈಲೇಶನ್ ಮಾರ್ಗದರ್ಶಿಯು ಕಂಪೈಲ್ ಮಾಡಿದ ಮಾದರಿಗೆ SDK ಕ್ಯಾಶ್ ಪತ್ತೆಗಾಗಿ ಹೆಸರಿಡಲು `inference_model.json` ಫೈಲ್ ಅನ್ನು ಬಳಸುತ್ತದೆ. ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಎಂಬ ಹೆಸರಿನ Python ಸ್ಕ್ರಿಪ್ಟ್ ರಚಿಸಿ: `generate_model_metadata.py` **ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ**:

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

ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ ಸ್ಕ್ರಿಪ್ಟ್ ಚಲಾಯಿಸಿ:

```bash
python generate_model_metadata.py
```

ಇದು `Name` SDK ಕ್ಯಾಶ್ ಉದಾಹರಣೆಗಾಗಿ ಕಂಪೈಲ್ ಮಾಡಿದ ಮಾದರಿಯನ್ನು ಗುರುತಿಸುತ್ತದೆ. ಕ್ಯಾಟಲಾಗ್‌ನ `qwen3-0.6b` ಮಾದರಿಯೊಂದಿಗೆ ಗೊಂದಲವಾಗದಂತೆ ಅಭ್ಯಾಸ 6 ರ CLI ನೋಂದಣಿಯಲ್ಲಿಯೂ ಈ ವಿಶಿಷ್ಟ ಹೆಸರನ್ನು ಬಳಸಲಾಗುತ್ತದೆ.

#### ಹಂತ 3: ಸಂರಚನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

ತೆರೆದು `models/qwen3/inference_model.json` ಅದರಲ್ಲಿ `Name` ಫೀಲ್ಡ್ ಇದೆಯೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ. ಮಾದರಿಯ ಟೋಕನೈಸರ್ ಮತ್ತು ಚಾಟ್ ಟೆಂಪ್ಲೇಟ್ ಫೈಲ್‌ಗಳು ಈ ಮೆಟಾಡೇಟಾದಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿರುತ್ತವೆ.

---

### ಅಭ್ಯಾಸ 5: ಮಾದರಿ ಡೈರೆಕ್ಟರಿ ರಚನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

Model Builder ನೀವು ನಿರ್ದಿಷ್ಟಪಡಿಸಿದ ಔಟ್‌ಪುಟ್ ಡೈರೆಕ್ಟರಿಯಲ್ಲೇ ಎಲ್ಲಾ ಕಂಪೈಲ್ ಮಾಡಿದ ಫೈಲ್‌ಗಳನ್ನು ಇರಿಸುತ್ತದೆ. ಅಂತಿಮ ರಚನೆ ಸರಿಯಾಗಿದೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಿ:

```bash
ls models/qwen3
```

ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ ಇಂತಹ ಫೈಲ್‌ಗಳು ಇರಬಹುದು; ಹೆಸರುಗಳು ಮತ್ತು ಸಹಾಯಕ ಆಸ್ತಿಗಳು builder ಹಾಗೂ ಮಾದರಿಯನ್ನು ಅವಲಂಬಿಸಿರುತ್ತವೆ:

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

CLI ಗೆ `genai_config.json` ಮತ್ತು ಅದರ ಮಾದರಿ ಆಸ್ತಿಗಳನ್ನು ಒಳಗೊಂಡ ಹೊಂದಾಣಿಕೆಯ ಡೈರೆಕ್ಟರಿ ಅಗತ್ಯವಿದೆ.

---

### ಅಭ್ಯಾಸ 6: CLI ಯಲ್ಲಿ ಮಾದರಿಯನ್ನು ನೋಂದಾಯಿಸಿ

ವಿಭಿನ್ನ ಮಾದರಿ ID ಬಳಸಿ ಕಂಪೈಲ್ ಮಾಡಿದ ಫೋಲ್ಡರ್ ಅನ್ನು ನೋಂದಾಯಿಸಿ. ನೋಂದಣಿಯು ಅಸ್ತಿತ್ವದಲ್ಲಿರುವ ಫೈಲ್‌ಗಳನ್ನು ಉಲ್ಲೇಖಿಸುತ್ತದೆ; ಅವುಗಳನ್ನು ಕ್ಯಾಶ್‌ಗೆ ನಕಲಿಸುವುದಿಲ್ಲ:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

ನೋಂದಾಯಿತ ಮಾದರಿಯನ್ನು ಪರಿಶೀಲಿಸಿ:

```bash
foundry model info qwen3-workshop:1
```

ನೋಂದಣಿ ಬಳಕೆಯಲ್ಲಿರುವಾಗ ಕಂಪೈಲ್ ಮಾಡಿದ ಡೈರೆಕ್ಟರಿಯನ್ನು ಹಾಗೆಯೇ ಇರಿಸಿ. `foundry cache cd` ಕ್ಯಾಶ್ ಡೈರೆಕ್ಟರಿಯನ್ನು ಬದಲಾಯಿಸುತ್ತದೆ; ಮಾದರಿಯನ್ನು ನೋಂದಾಯಿಸುವುದಿಲ್ಲ.

---

### ಅಭ್ಯಾಸ 7: CLI ಬಳಸಿ ಕಸ್ಟಮ್ ಮಾದರಿಯನ್ನು ಚಲಾಯಿಸಿ

ನೀವು ನೋಂದಾಯಿಸಿದ ಮಾದರಿ ID ಬಳಸಿ ಸಂವಾದಾತ್ಮಕ ಚಾಟ್ ಅಧಿವೇಶನವನ್ನು ಪ್ರಾರಂಭಿಸಿ:

```bash
foundry run qwen3-workshop:1 --verbose
```

ಈ `--verbose` ಫ್ಲ್ಯಾಗ್ ಹೆಚ್ಚುವರಿ ರೋಗನಿರ್ಣಯ ಮಾಹಿತಿಯನ್ನು ತೋರಿಸುತ್ತದೆ. ಕಸ್ಟಮ್ ಮಾದರಿಯನ್ನು ಮೊದಲ ಬಾರಿ ಪರೀಕ್ಷಿಸುವಾಗ ಇದು ಸಹಾಯಕವಾಗುತ್ತದೆ. ಮಾದರಿ ಯಶಸ್ವಿಯಾಗಿ ಲೋಡ್ ಆದರೆ ಸಂವಾದಾತ್ಮಕ ಪ್ರಾಂಪ್ಟ್ ಕಾಣಿಸುತ್ತದೆ. ಕೆಲವು ಸಂದೇಶಗಳನ್ನು ಪ್ರಯತ್ನಿಸಿ:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

ಟೈಪ್ ಮಾಡಿ `exit` ಅಥವಾ ಅಧಿವೇಶನವನ್ನು ಕೊನೆಗೊಳಿಸಲು `Ctrl+C` ಒತ್ತಿರಿ.

> **ದೋಷನಿವಾರಣೆ:** ಮಾದರಿ ಲೋಡ್ ಆಗದಿದ್ದರೆ, ಕೆಳಗಿನವುಗಳನ್ನು ಪರಿಶೀಲಿಸಿ:
> - `genai_config.json` ಫೈಲ್ ಅನ್ನು ಮಾದರಿ ಬಿಲ್ಡರ್ ರಚಿಸಿದೆ.
> - ಕಂಪೈಲ್ ಮಾಡಿದ ಫೋಲ್ಡರ್ ಇನ್ನೂ `foundry model register`.
> - ONNX ಮಾದರಿ ಫೈಲ್‌ಗಳು ಸರಿಯಾದ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿವೆ.
> - ಮಾದರಿ, ರನ್‌ಟೈಮ್ ಮತ್ತು ಆಯ್ಕೆ ಮಾಡಿದ ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪ್ರೊವೈಡರ್‌ಗೆ ಸಾಕಷ್ಟು RAM ಲಭ್ಯವಿದೆ.
> - ಮಾದರಿ `<think>...</think>` ಟ್ಯಾಗ್‌ಗಳನ್ನು ನೀಡಿದರೆ, ಬೆಂಬಲಿತ ಥಿಂಕಿಂಗ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳಿಗಾಗಿ ಅದರ ಮಾದರಿ-ನಿರ್ದಿಷ್ಟ ದಸ್ತಾವೇಜು ಮತ್ತು ಚಾಟ್ ಟೆಂಪ್ಲೇಟ್ ಪರಿಶೀಲಿಸಿ.

---

### ಅಭ್ಯಾಸ 8: REST API ಮೂಲಕ ಕಸ್ಟಮ್ ಮಾದರಿಯನ್ನು ಪ್ರಶ್ನಿಸಿ

ಅಭ್ಯಾಸ 7ರಲ್ಲಿ ಸಂವಾದಾತ್ಮಕ ಅಧಿವೇಶನದಿಂದ ನಿರ್ಗಮಿಸಿದ್ದರೆ, ಮಾದರಿ ಇನ್ನು ಮುಂದೆ ಲೋಡ್ ಆಗಿರದಿರಬಹುದು. ಮೊದಲು Foundry Local ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸಿ ಮತ್ತು ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡಿ:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

ಸೇವೆ ಯಾವ ಪೋರ್ಟ್‌ನಲ್ಲಿ ಚಾಲನೆಯಲ್ಲಿದೆ ಎಂಬುದನ್ನು ಪರಿಶೀಲಿಸಿ:

```bash
foundry server status
```

ನಂತರ ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸಿ (ಬದಲಾಯಿಸಿ `5273` ನಿಮ್ಮ ಪೋರ್ಟ್ ಬೇರೆ ಇದ್ದರೆ ಅದನ್ನು ಬಳಸಿ):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows ಸೂಚನೆ:** ಮೇಲಿನ `curl` ಆಜ್ಞೆಯು bash ಸಿಂಟ್ಯಾಕ್ಸ್ ಬಳಸುತ್ತದೆ. Windows ನಲ್ಲಿ, ಬದಲಿಗೆ ಕೆಳಗಿನ PowerShell `Invoke-RestMethod` cmdlet ಬಳಸಿ.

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

### ಅಭ್ಯಾಸ 9: OpenAI SDK ಜೊತೆ ಕಸ್ಟಮ್ ಮಾದರಿಯನ್ನು ಬಳಸಿ

ಅಂತರ್ನಿರ್ಮಿತ ಮಾದರಿಗಳಿಗಾಗಿ ಬಳಸಿದ ಅದೇ OpenAI SDK ಕೋಡ್ ಬಳಸಿ ನಿಮ್ಮ ಕಸ್ಟಮ್ ಮಾದರಿಗೆ ಸಂಪರ್ಕಿಸಬಹುದು (ನೋಡಿ [ಭಾಗ 3](part3-sdk-and-apis.md)). ಮಾದರಿಯ ಹೆಸರಷ್ಟೇ ವ್ಯತ್ಯಾಸ.

ಪ್ರತಿ ಉದಾಹರಣೆಯಲ್ಲೂ, `5273` ಅನ್ನು `foundry server status` ಅಭ್ಯಾಸ 8ರಲ್ಲಿ ವರದಿಯಾದ ಪೋರ್ಟ್‌ನಿಂದ ಬದಲಾಯಿಸಿ. ವಿನಂತಿ ಮಾಡುವಾಗ ಸೇವೆಯನ್ನು ಚಾಲನೆಯಲ್ಲಿಯೇ ಇರಿಸಿ ಮತ್ತು ನೋಂದಾಯಿಸಿದ ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡಿರಿಸಿ.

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

> **ಮುಖ್ಯ ಅಂಶ:** ಹೊಂದಾಣಿಕೆಯ ನೋಂದಾಯಿತ ಮಾದರಿಗಳು ಒಂದೇ ಸ್ಥಳೀಯ API ಅನ್ನು ಬಳಸುತ್ತವೆ. ಪ್ರತ್ಯೇಕ ಮಾದರಿಗಳು ವಿಭಿನ್ನ ವೈಶಿಷ್ಟ್ಯಗಳು ಮತ್ತು ವಿನಂತಿ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಬೆಂಬಲಿಸಬಹುದು.

---

### ಅಭ್ಯಾಸ 10: Foundry Local SDK ಬಳಸಿ ಕಸ್ಟಮ್ ಮಾದರಿಯನ್ನು ಪರೀಕ್ಷಿಸಿ

CLI ನೋಂದಣಿ ಮತ್ತು SDK-ನಿರ್ವಹಿತ ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್ ಕಸ್ಟಮ್ ಮಾದರಿಯನ್ನು ಹುಡುಕುವ ಎರಡು ಪ್ರತ್ಯೇಕ ವಿಧಾನಗಳಾಗಿವೆ. SDK-ನಿರ್ವಹಿತ ಇನ್‌ಫರೆನ್ಸ್ ಅನ್ನು ಅನ್ವೇಷಿಸಲು, Python, JavaScript ಅಥವಾ C# ಉದಾಹರಣೆಗಳನ್ನು [ಪ್ರಸ್ತುತ ಸಂಕಲನ ಮಾರ್ಗದರ್ಶಿಯಲ್ಲಿ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

SDKಯ ಮಾದರಿ-ಕ್ಯಾಶ್ ಡೈರೆಕ್ಟರಿಯನ್ನು ನಿಮ್ಮ ಕಂಪೈಲ್ ಮಾಡಿದ ಮಾದರಿ ಡೈರೆಕ್ಟರಿಯ **ಮೂಲ** ಗೆ ಹೊಂದಿಸಿ, ಕ್ಯಾಶ್‌ನಲ್ಲಿರುವ ಮಾದರಿಗಳಿಂದ `qwen3-workshop:1` ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ಬಳಕೆಯ ನಂತರ ಅದನ್ನು ಅನ್‌ಲೋಡ್ ಮಾಡಿ. ಮಾರ್ಗದರ್ಶಿಯ ಉದಾಹರಣೆಗಳು ಬೇರೆ ಮಾದರಿ ಹೆಸರು ಮತ್ತು ಮಾರ್ಗವನ್ನು ಬಳಸುತ್ತವೆ, ಆದ್ದರಿಂದ ಈ ಅಭ್ಯಾಸಕ್ಕೆ ಅನುಗುಣವಾಗಿ ಎರಡನ್ನೂ ಬದಲಾಯಿಸಿ. ಈ ಕಾರ್ಯಾಗಾರಕ್ಕಾಗಿ SDK ಕ್ಯಾಶ್ ಪತ್ತೆ ಮತ್ತು Qwen3 ಪರಿವರ್ತನೆಯನ್ನು ಆರಂಭದಿಂದ ಕೊನೆಯವರೆಗೆ ಮರುಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ.

---

## ಕಂಪೈಲ್ ಮಾಡಲು ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವುದು

ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ Qwen3-0.6B ಅನ್ನು ಉಲ್ಲೇಖ ಉದಾಹರಣೆಯಾಗಿ ಬಳಸಲಾಗಿದೆ. ಇದು ಚಿಕ್ಕದಾಗಿದೆ, ವೇಗವಾಗಿ ಕಂಪೈಲ್ ಆಗುತ್ತದೆ ಮತ್ತು Apache 2.0 ಪರವಾನಗಿಯಡಿ ಉಚಿತವಾಗಿ ಲಭ್ಯವಿದೆ. ಆದರೂ, ನೀವು ಇನ್ನೂ ಅನೇಕ ಮಾದರಿಗಳನ್ನು ಕಂಪೈಲ್ ಮಾಡಬಹುದು. ಕೆಲವು ಸಲಹೆಗಳು ಇಲ್ಲಿವೆ:

| ಮಾದರಿ | Hugging Face ID | ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು | ಪರವಾನಗಿ | ಟಿಪ್ಪಣಿಗಳು |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | ಬಹಳ ಚಿಕ್ಕದು, ವೇಗವಾಗಿ ಕಂಪೈಲ್ ಆಗುತ್ತದೆ, ಪರೀಕ್ಷೆಗೆ ಉತ್ತಮ |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | ಉತ್ತಮ ಗುಣಮಟ್ಟ, ಆದರೂ ವೇಗವಾಗಿ ಕಂಪೈಲ್ ಆಗುತ್ತದೆ |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | ಉತ್ತಮ ಗುಣಮಟ್ಟ, ಹೆಚ್ಚಿನ RAM ಅಗತ್ಯವಿದೆ |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Hugging Faceನಲ್ಲಿ ಪರವಾನಗಿ ಸ್ವೀಕಾರ ಅಗತ್ಯವಿದೆ |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | ಉತ್ತಮ ಗುಣಮಟ್ಟ, ಹೆಚ್ಚಿನ ಗಾತ್ರದ ಡೌನ್‌ಲೋಡ್ ಮತ್ತು ದೀರ್ಘ ಕಂಪೈಲೇಶನ್ |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | ಈಗಾಗಲೇ Foundry Local ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿದೆ (ಹೋಲಿಕೆಗಾಗಿ ಉಪಯುಕ್ತ) |

> **ಪರವಾನಗಿ ಜ್ಞಾಪನೆ:** ಬಳಸುವ ಮೊದಲು Hugging Faceನಲ್ಲಿ ಮಾದರಿಯ ಪರವಾನಗಿಯನ್ನು ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಿ. ಕೆಲವು ಮಾದರಿಗಳಿಗೆ (Llamaದಂತಹ) ಪರವಾನಗಿ ಒಪ್ಪಂದವನ್ನು ಸ್ವೀಕರಿಸಿ, ಡೌನ್‌ಲೋಡ್ ಮಾಡುವ ಮೊದಲು `huggingface-cli login` ಬಳಸಿ ದೃಢೀಕರಿಸುವ ಅಗತ್ಯವಿದೆ.

---

## ಪರಿಕಲ್ಪನೆಗಳು: ಕಸ್ಟಮ್ ಮಾದರಿಗಳನ್ನು ಯಾವಾಗ ಬಳಸಬೇಕು

| ಸಂದರ್ಭ | ನಿಮ್ಮದೇ ಮಾದರಿಯನ್ನು ಏಕೆ ಕಂಪೈಲ್ ಮಾಡಬೇಕು? |
|----------|----------------------|
| **ನಿಮಗೆ ಬೇಕಾದ ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಇಲ್ಲ** | Foundry Local ಕ್ಯಾಟಲಾಗ್ ಆಯ್ದ ಮಾದರಿಗಳನ್ನು ಹೊಂದಿದೆ. ನಿಮಗೆ ಬೇಕಾದ ಮಾದರಿ ಪಟ್ಟಿಯಲ್ಲಿಲ್ಲದಿದ್ದರೆ, ಅದನ್ನು ನೀವೇ ಕಂಪೈಲ್ ಮಾಡಿ. |
| **ಫೈನ್-ಟ್ಯೂನ್ ಮಾಡಿದ ಮಾದರಿಗಳು** | ಡೊಮೇನ್-ನಿರ್ದಿಷ್ಟ ಡೇಟಾದಲ್ಲಿ ಮಾದರಿಯನ್ನು ಫೈನ್-ಟ್ಯೂನ್ ಮಾಡಿದ್ದರೆ, ನಿಮ್ಮದೇ ತೂಕಗಳನ್ನು ಕಂಪೈಲ್ ಮಾಡಬೇಕಾಗುತ್ತದೆ. |
| **ನಿರ್ದಿಷ್ಟ ಕ್ವಾಂಟೈಸೇಶನ್ ಅಗತ್ಯಗಳು** | ಕ್ಯಾಟಲಾಗ್‌ನ ಡೀಫಾಲ್ಟ್‌ಗಿಂತ ಭಿನ್ನವಾದ ನಿಖರತೆ ಅಥವಾ ಕ್ವಾಂಟೈಸೇಶನ್ ತಂತ್ರವನ್ನು ನೀವು ಬಯಸಬಹುದು. |
| **ಹೊಸ ಮಾದರಿ ಬಿಡುಗಡೆಗಳು** | Hugging Faceನಲ್ಲಿ ಹೊಸ ಮಾದರಿ ಬಿಡುಗಡೆಯಾದಾಗ, ಅದು ಇನ್ನೂ Foundry Local ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಇಲ್ಲದಿರಬಹುದು. ನೀವೇ ಕಂಪೈಲ್ ಮಾಡುವುದರಿಂದ ಅದನ್ನು ತಕ್ಷಣ ಬಳಸಬಹುದು. |
| **ಸಂಶೋಧನೆ ಮತ್ತು ಪ್ರಯೋಗ** | ಉತ್ಪಾದನಾ ಬಳಕೆಗೆ ಆಯ್ಕೆ ಮಾಡುವ ಮೊದಲು ಸ್ಥಳೀಯವಾಗಿ ವಿಭಿನ್ನ ಮಾದರಿ ಆರ್ಕಿಟೆಕ್ಚರ್‌ಗಳು, ಗಾತ್ರಗಳು ಅಥವಾ ಸಂರಚನೆಗಳನ್ನು ಪ್ರಯತ್ನಿಸುವುದು. |

---

## ಸಾರಾಂಶ

ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ ನೀವು ಕಲಿತದ್ದು:

| ಹಂತ | ನೀವು ಮಾಡಿದ ಕೆಲಸ |
|------|-------------|
| 1 | ONNX Runtime GenAI model builder ಅನ್ನು ಸ್ಥಾಪಿಸಿದೆ |
| 2 | Hugging Faceನಿಂದ `Qwen/Qwen3-0.6B` ಅನ್ನು ಆಪ್ಟಿಮೈಸ್ ಮಾಡಿದ ONNX ಮಾದರಿಯಾಗಿ ಕಂಪೈಲ್ ಮಾಡಿದೆ |
| 3 | SDK ಕ್ಯಾಶ್ ಪತ್ತೆಗಾಗಿ ಮಾದರಿ ಮೆಟಾಡೇಟಾವನ್ನು ರಚಿಸಿದೆ |
| 4 | ಕಂಪೈಲ್ ಮಾಡಿದ ಮಾದರಿಯನ್ನು CLIನಲ್ಲಿ ನೋಂದಾಯಿಸಿದೆ |
| 5 | CLI ಮೂಲಕ ಕಸ್ಟಮ್ ಮಾದರಿಯೊಂದಿಗೆ ಸಂವಾದಾತ್ಮಕ ಚಾಟ್ ನಡೆಸಿದೆ |
| 6 | OpenAI-ಹೊಂದಾಣಿಕೆಯ REST API ಮೂಲಕ ಮಾದರಿಯನ್ನು ಪ್ರಶ್ನಿಸಿದೆ |
| 7 | Python, JavaScript ಮತ್ತು Cನಿಂದ ಸಂಪರ್ಕಿಸಿದೆ# OpenAI SDK ಬಳಸಿ |
| 8 | ಕಸ್ಟಮ್ ಮಾದರಿಗಳಿಗಾಗಿ ಪ್ರಸ್ತುತ SDK ಉದಾಹರಣೆಗಳನ್ನು ಅನ್ವೇಷಿಸಿದೆ |

ಹೊಂದಾಣಿಕೆಯ ಮಾದರಿಗಳಿಗೆ ಬೆಂಬಲಿತ ಆರ್ಕಿಟೆಕ್ಚರ್, ONNX Runtime GenAI ಆಸ್ತಿಗಳು ಮತ್ತು ಸೂಕ್ತ ಸಂರಚನೆ ಅಗತ್ಯ. OpenAI-ಹೊಂದಾಣಿಕೆಯ API ಮೂಲಕ ಕ್ಲೈಂಟ್‌ಗಳು ಸ್ಥಳೀಯ ಸೇವೆಯಲ್ಲಿರುವ ನೋಂದಾಯಿತ ಮಾದರಿಯನ್ನು ಬಳಸಬಹುದು.

---

## ಮುಖ್ಯ ಅಂಶಗಳು

| ಪರಿಕಲ್ಪನೆ | ವಿವರ |
|---------|--------|
| ONNX Runtime GenAI Model Builder | ಒಂದೇ ಆಜ್ಞೆಯಲ್ಲಿ ಕ್ವಾಂಟೈಸೇಶನ್ ಸಹಿತ Hugging Face ಮಾದರಿಗಳನ್ನು ONNX ಸ್ವರೂಪಕ್ಕೆ ಪರಿವರ್ತಿಸುತ್ತದೆ |
| ONNX ಸ್ವರೂಪ | Foundry Localಗೆ ONNX Runtime GenAI ಸಂರಚನೆಯಿರುವ ONNX ಮಾದರಿಗಳು ಅಗತ್ಯ |
| ಚಾಟ್ ಟೆಂಪ್ಲೇಟ್‌ಗಳು | ಮಾದರಿಯ ಟೋಕನೈಜರ್ ಮತ್ತು ಟೆಂಪ್ಲೇಟ್ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಹೇಗೆ ಫಾರ್ಮ್ಯಾಟ್ ಮಾಡಬೇಕೆಂದು ವಿವರಿಸುತ್ತವೆ |
| ಹಾರ್ಡ್‌ವೇರ್ ಗುರಿಗಳು | CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU)ಅಥವಾ ನಿಮ್ಮ ಹಾರ್ಡ್‌ವೇರ್‌ಗೆ ಅನುಗುಣವಾಗಿ WebGPUಗಾಗಿ ಕಂಪೈಲ್ ಮಾಡಿ |
| ಕ್ವಾಂಟೈಸೇಶನ್ | ಕಡಿಮೆ ನಿಖರತೆ (int4) ಕೆಲವು ನಿಖರತೆಯ ತ್ಯಾಗದೊಂದಿಗೆ ಗಾತ್ರವನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತದೆ ಮತ್ತು ವೇಗವನ್ನು ಹೆಚ್ಚಿಸುತ್ತದೆ; fp16 GPUಗಳಲ್ಲಿ ಉತ್ತಮ ಗುಣಮಟ್ಟವನ್ನು ಉಳಿಸುತ್ತದೆ |
| API ಹೊಂದಾಣಿಕೆ | ಕಸ್ಟಮ್ ಮಾದರಿಗಳು ಅಂತರ್ನಿರ್ಮಿತ ಮಾದರಿಗಳಂತೆಯೇ OpenAI-ಹೊಂದಾಣಿಕೆಯ API ಅನ್ನು ಬಳಸುತ್ತವೆ |
| Foundry Local SDK | ಕಸ್ಟಮ್ ಮಾದರಿಯನ್ನು ಪತ್ತೆಹಚ್ಚಲು SDKಯ ಕ್ಯಾಶ್ ಅಥವಾ ಸ್ಥಳೀಯ ಕ್ಯಾಟಲಾಗ್ ಅನ್ನು ಸಂರಚಿಸಿ |

---

## ಹೆಚ್ಚಿನ ಓದು

| ಸಂಪನ್ಮೂಲ | ಲಿಂಕ್ |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local ಕಸ್ಟಮ್ ಮಾದರಿ ಮಾರ್ಗದರ್ಶಿ | [Foundry Localಗಾಗಿ ಮಾದರಿಗಳನ್ನು ಕಂಪೈಲ್ ಮಾಡಿ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 ಮಾದರಿ ಕುಟುಂಬ | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive ದಸ್ತಾವೇಜು | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## ಮುಂದಿನ ಹಂತಗಳು

ಮುಂದುವರಿಯಿರಿ [ಭಾಗ 11: ಸ್ಥಳೀಯ ಮಾದರಿಗಳೊಂದಿಗೆ ಟೂಲ್ ಕಾಲಿಂಗ್](part11-tool-calling.md) ಸ್ಥಳೀಯ ಮಾದರಿಗಳು ಬಾಹ್ಯ ಕಾರ್ಯಗಳನ್ನು ಹೇಗೆ ಕರೆಯುವಂತೆ ಸಕ್ರಿಯಗೊಳಿಸಬೇಕೆಂದು ತಿಳಿಯಲು.

[← ಭಾಗ 9: Whisper ಧ್ವನಿ ಲಿಪ್ಯಂತರ](part9-whisper-voice-transcription.md) | [ಭಾಗ 11: ಟೂಲ್ ಕಾಲಿಂಗ್ →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->