# ਚੇਂਜਲੌਗ — Foundry Local Workshop

ਇਸ ਵਰਕਸ਼ਾਪ ਦੇ ਸਾਰੇ ਮਹੱਤਵਪੂਰਨ ਬਦਲਾਅ ਹੇਠਾਂ ਦਰਜ ਕੀਤੇ ਗਏ ਹਨ।

---

## ਜਾਰੀ ਨਹੀਂ ਹੋਇਆ — SDK ਅਤੇ ਵਰਕਸ਼ਾਪ ਅੱਪਡੇਟ

### ਬਦਲਿਆ
- Python, JavaScript ਅਤੇ C ਨੂੰ ਮਾਈਗ੍ਰੇਟ ਕੀਤਾ# ਨਮੂਨਿਆਂ ਅਤੇ Zava ਬੈਕਐਂਡਾਂ ਨੂੰ ਮੌਜੂਦਾ Foundry Local SDK APIਜ਼ ’ਤੇ ਲਿਆਂਦਾ, ਜਿਸ ਵਿੱਚ Python Agent Framework ਕਨੈਕਟਰ ਅਤੇ ਨੇਟਿਵ ਆਡੀਓ ਸੈਸ਼ਨ ਸ਼ਾਮਲ ਹਨ।
- ਵਰਕਸ਼ਾਪ ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ ਨੂੰ Python 3.11–3.14, Node.js 22+ ਅਤੇ .NET 10 ਲਈ ਅੱਪਡੇਟ ਕੀਤਾ, ਅਤੇ JavaScript ਪੈਕੇਜ ਦੀਆਂ ਇੰਜਣ ਲੋੜਾਂ ਨੂੰ ਉਨ੍ਹਾਂ ਦੇ ਅਨੁਸਾਰ ਕੀਤਾ।
- ਮੌਜੂਦਾ CLI ਕਮਾਂਡਾਂ, ਮਾਡਲ ਸਮਰੱਥਾ ਦੀ ਖੋਜ, SDK ਜੀਵਨ-ਚੱਕਰ ਅਤੇ ਕਸਟਮ-ਮਾਡਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਲਈ ਅੰਗਰੇਜ਼ੀ ਲੈਬ ਗਾਈਡਾਂ ਅਤੇ README ਨੂੰ ਤਾਜ਼ਾ ਕੀਤਾ।
- ਇਹ ਸਪਸ਼ਟ ਕੀਤਾ ਕਿ ਕਿਹੜੀਆਂ ਇਤਿਹਾਸਕ ਜਾਣੀਆਂ-ਪਛਾਣੀਆਂ ਸਮੱਸਿਆਵਾਂ ਲਈ ਮੌਜੂਦਾ SDK ਸੰਸਕਰਣਾਂ ਅਤੇ ਹਾਰਡਵੇਅਰ ਨਾਲ ਹਾਲੇ ਵੀ ਜਾਂਚ ਦੀ ਲੋੜ ਹੈ।
- ਇੱਕ ਜਾਂਚ ਰਿਪੋਰਟ ਜੋੜੀ ਅਤੇ ਗਾਈਡ ਕੀਤੇ SDK ਅਤੇ ਏਜੰਟ ਅਭਿਆਸ ਮੁੜ ਸ਼ਾਮਲ ਕੀਤੇ।
- NPU ਜਾਂਚ ਸਕ੍ਰਿਪਟ ਨੂੰ ਕਿਸੇ ਖਾਸ ਚੈੱਕਆਉਟ ਅਤੇ ਹਾਰਡਵੇਅਰ ਵਰਣਨ ਤੋਂ ਸੁਤੰਤਰ ਬਣਾਇਆ।
- ਮੁੱਖ C# ਪ੍ਰੋਜੈਕਟ ਲਈ Agent Framework 1.28.0 ਚੁਣਿਆ ਅਤੇ ਸਿੰਗਲ-ਏਜੰਟ ਲੈਬ ਵਿੱਚ ਇਹ ਸੰਸਕਰਣ ਦਰਜ ਕੀਤਾ।
- JavaScript SDK ਨੂੰ 2.5.0 ’ਤੇ ਅੱਪਡੇਟ ਕੀਤਾ ਅਤੇ ਚੈਟ ਤੇ ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ ਲਈ ਨੇਟਿਵ ਸੈਸ਼ਨਾਂ ਦੀ ਵਰਤੋਂ ਕੀਤੀ।

### ਠੀਕ ਕੀਤਾ
- ਮੁਲਾਂਕਣ ਨਮੂਨਿਆਂ ਵਿੱਚ ਜੱਜ ਦੇ ਅਣਉਮੀਦੇ ਜਵਾਬਾਂ ਨੂੰ ਇਕਸਾਰ ਢੰਗ ਨਾਲ ਸੰਭਾਲਿਆ, ਬਿਨਾਂ ਕੋਈ ਡਿਫ਼ਾਲਟ ਸਕੋਰ ਘੜੇ।
- ਨਾ-ਉਪਲਬਧ Olive ਰੈਸਿਪੀਜ਼ ਲਿੰਕ ਨੂੰ ਪਹੁੰਚਯੋਗ Olive ਦਸਤਾਵੇਜ਼ਾਂ ਨਾਲ ਬਦਲਿਆ।
- JavaScript ਵੈੱਬ ਸਰਵਰ ਦਾ ਸਾਂਝੇ Zava UI ਵੱਲ ਪਾਥ ਠੀਕ ਕੀਤਾ।
- ਅੱਪਸਟ੍ਰੀਮ ਐਂਕਰ ਬਦਲਣ ਤੋਂ ਬਾਅਦ ਪਲੇਟਫਾਰਮ ਜਾਣਕਾਰੀ ਲਿੰਕ ਅੱਪਡੇਟ ਕੀਤਾ।
- ਨਵੇਂ ਬਣੇ ਨਮੂਨਾ WAV ਫ਼ਾਈਲਾਂ ਅਤੇ ਸਥਾਨਕ ਵਾਤਾਵਰਣ-ਫ਼ਾਈਲ ਦੇ ਰੂਪਾਂ ਨੂੰ ਅਣਡਿੱਠਾ ਕੀਤਾ।
- ਗੁੰਮ ਜਾਂ ਖਾਲੀ ਬਣੀਆਂ ਆਡੀਓ ਫ਼ਾਈਲਾਂ ਨੂੰ ਤਰੁੱਟੀਆਂ ਵਜੋਂ ਰਿਪੋਰਟ ਕੀਤਾ ਅਤੇ ਮੌਜੂਦਾ ਫ਼ਾਈਲਾਂ ਦੀ ਵੱਖਰੀ ਗਿਣਤੀ ਕੀਤੀ।
- Python ਨਮੂਨਿਆਂ ਅਤੇ ਕੈਪਸਟੋਨ ਦੀਆਂ ਲਿੰਟ ਸਮੱਸਿਆਵਾਂ ਹੱਲ ਕੀਤੀਆਂ।
- Python ਕੈਪਸਟੋਨ ਦੇ ਰਿਵਿਜ਼ਨ ਅਤੇ ਅੰਤਿਮ ਮੁਲਾਂਕਣ ਇਵੈਂਟਾਂ ਨੂੰ ਸਹੀ ਢੰਗ ਨਾਲ NDJSON ਵਜੋਂ ਫ੍ਰੇਮ ਕੀਤਾ।
- ਅਵੈਧ ਕੈਪਸਟੋਨ ਐਡੀਟਰ ਫ਼ੈਸਲਿਆਂ ਨੂੰ ਸਵੀਕਾਰਤਾ ਮੰਨਣ ਦੀ ਬਜਾਏ ਰੱਦ ਕੀਤਾ।
- JavaScript ਅਤੇ C# ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ ਨਮੂਨਿਆਂ ਵਿੱਚ ਵਾਧੂ ਜਾਂ ਹੋਰ RIFF ਚੰਕਾਂ ਵਾਲੀਆਂ WAV ਫ਼ਾਈਲਾਂ ਤੋਂ PCM ਆਡੀਓ ਸੁਰੱਖਿਅਤ ਰੱਖਿਆ।
- ਨਮੂਨਾ ਆਡੀਓ ਗਾਈਡ ਦਾ ਭਾਗ ਨੰਬਰ, ਮਿਆਦਾਂ ਅਤੇ ਬਣਾਉਣ ਦੀਆਂ ਹਦਾਇਤਾਂ ਠੀਕ ਕੀਤੀਆਂ।

---

## 2026-03-11 — ਭਾਗ 12 ਅਤੇ 13, ਵੈੱਬ UI, Whisper ਮੁੜ-ਲਿਖਤ, WinML/QNN ਸੁਧਾਰ ਅਤੇ ਜਾਂਚ

### ਸ਼ਾਮਲ ਕੀਤਾ
- **ਭਾਗ 12: Zava Creative Writer ਲਈ ਵੈੱਬ UI ਬਣਾਉਣਾ** — ਨਵੀਂ ਲੈਬ ਗਾਈਡ (`labs/part12-zava-ui.md`) ਜਿਸ ਵਿੱਚ ਸਟ੍ਰੀਮਿੰਗ NDJSON, ਬ੍ਰਾਊਜ਼ਰ `ReadableStream`, ਲਾਈਵ ਏਜੰਟ ਸਥਿਤੀ ਬੈਜ ਅਤੇ ਲੇਖ ਦੇ ਟੈਕਸਟ ਦੀ ਰੀਅਲ-ਟਾਈਮ ਸਟ੍ਰੀਮਿੰਗ ਬਾਰੇ ਅਭਿਆਸ ਹਨ
- **ਭਾਗ 13: ਵਰਕਸ਼ਾਪ ਪੂਰੀ** — ਨਵੀਂ ਸੰਖੇਪ ਲੈਬ (`labs/part13-workshop-complete.md`) ਜਿਸ ਵਿੱਚ ਸਾਰੇ 12 ਭਾਗਾਂ ਦੀ ਸਮੀਖਿਆ, ਅਗਲੇ ਵਿਚਾਰ ਅਤੇ ਸਰੋਤ ਲਿੰਕ ਹਨ
- **Zava UI ਫਰੰਟ ਐਂਡ:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — ਸਾਂਝਾ ਸਾਦਾ HTML/CSS/JS ਬ੍ਰਾਊਜ਼ਰ ਇੰਟਰਫੇਸ, ਜਿਸਦੀ ਵਰਤੋਂ ਤਿੰਨੇ ਬੈਕਐਂਡ ਕਰਦੇ ਹਨ
- **JavaScript HTTP ਸਰਵਰ:** `zava-creative-writer-local/src/javascript/server.mjs` — ਬ੍ਰਾਊਜ਼ਰ ਰਾਹੀਂ ਪਹੁੰਚ ਲਈ ਆਰਕੈਸਟਰੇਟਰ ਨੂੰ ਸਮੇਟਣ ਵਾਲਾ ਨਵਾਂ Express-ਸ਼ੈਲੀ HTTP ਸਰਵਰ
- **C# ASP.NET Core ਬੈਕਐਂਡ:** `zava-creative-writer-local/src/csharp-web/Program.cs` ਅਤੇ `ZavaCreativeWriterWeb.csproj` — UI ਅਤੇ ਸਟ੍ਰੀਮਿੰਗ NDJSON ਪੇਸ਼ ਕਰਨ ਵਾਲਾ ਨਵਾਂ ਮਿਨੀਮਲ API ਪ੍ਰੋਜੈਕਟ
- **ਆਡੀਓ ਨਮੂਨਾ ਜਨਰੇਟਰ:** `samples/audio/generate_samples.py` — ਆਫ਼ਲਾਈਨ TTS ਸਕ੍ਰਿਪਟ, ਜੋ `pyttsx3` ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਭਾਗ 9 ਲਈ Zava-ਥੀਮ ਵਾਲੀਆਂ WAV ਫ਼ਾਈਲਾਂ ਬਣਾਉਂਦੀ ਹੈ
- **ਆਡੀਓ ਨਮੂਨਾ:** `samples/audio/zava-full-project-walkthrough.wav` — ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ ਜਾਂਚ ਲਈ ਨਵਾਂ ਲੰਮਾ ਆਡੀਓ ਨਮੂਨਾ
- **ਜਾਂਚ ਸਕ੍ਰਿਪਟ:** `validate-npu-workaround.ps1` — NPU ਦੀ ਜਾਂਚ ਲਈ ਸਵੈਚਾਲਿਤ PowerShell ਸਕ੍ਰਿਪਟ/QNN ਹੱਲ ਨੂੰ ਸਾਰੇ C# ਨਮੂਨਿਆਂ ਵਿੱਚ ਲਾਗੂ ਕਰਨ ਲਈ
- **Mermaid ਡਾਇਗ੍ਰਾਮ SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML ਲਈ ਕਰਾਸ-ਪਲੇਟਫਾਰਮ ਸਹਾਇਤਾ:** ਸਾਰੀਆਂ 3 C# `.csproj` ਫ਼ਾਈਲਾਂ (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) ਹੁਣ ਕਰਾਸ-ਪਲੇਟਫਾਰਮ ਸਹਾਇਤਾ ਲਈ ਸ਼ਰਤੀ TFM ਅਤੇ ਆਪਸੀ ਤੌਰ ’ਤੇ ਵਿਸ਼ੇਸ਼ ਪੈਕੇਜ ਰੈਫ਼ਰੈਂਸ ਵਰਤਦੀਆਂ ਹਨ। Windows ’ਤੇ: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (ਸੁਪਰਸੈੱਟ, ਜਿਸ ਵਿੱਚ QNN EP ਪਲੱਗਇਨ ਸ਼ਾਮਲ ਹੈ). ਗੈਰ-Windows ’ਤੇ: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (ਬੇਸ SDK). Zava ਪ੍ਰੋਜੈਕਟਾਂ ਵਿੱਚ ਹਾਰਡਕੋਡ ਕੀਤਾ `win-arm64` RID ਆਟੋ-ਡਿਟੈਕਟ ਨਾਲ ਬਦਲਿਆ ਗਿਆ। ਇੱਕ ਟ੍ਰਾਂਜ਼ਿਟਿਵ ਡਿਪੈਂਡੈਂਸੀ ਹੱਲ ਵਿੱਚੋਂ `Microsoft.ML.OnnxRuntime.Gpu.Linux` ਦੇ ਨੇਟਿਵ ਐਸੈੱਟ ਬਾਹਰ ਰੱਖੇ ਗਏ ਹਨ, ਕਿਉਂਕਿ ਇਸ ਵਿੱਚ ਟੁੱਟਿਆ ਹੋਇਆ win-arm64 ਰੈਫ਼ਰੈਂਸ ਹੈ। ਪਹਿਲਾਂ ਵਾਲਾ try/catch NPU ਹੱਲ ਸਾਰੀਆਂ 7 C# ਫ਼ਾਈਲਾਂ ਵਿੱਚੋਂ ਹਟਾ ਦਿੱਤਾ ਗਿਆ ਹੈ।

### ਬਦਲਿਆ
- **ਭਾਗ 9 (Whisper):** ਵੱਡੇ ਪੱਧਰ ’ਤੇ ਮੁੜ ਲਿਖਿਆ — JavaScript ਹੁਣ SDK ਦਾ ਬਿਲਟ-ਇਨ `AudioClient` (`model.createAudioClient()`) ਵਰਤਦਾ ਹੈ, ਨਾ ਕਿ ਹੱਥੀਂ ONNX Runtime ਇਨਫ਼ਰੈਂਸ; JS/C# `AudioClient` ਪਹੁੰਚ ਅਤੇ Python ONNX Runtime ਪਹੁੰਚ ਦਿਖਾਉਣ ਲਈ ਆਰਕੀਟੈਕਚਰ ਵੇਰਵੇ, ਤੁਲਨਾ ਟੇਬਲਾਂ ਅਤੇ ਪਾਈਪਲਾਈਨ ਡਾਇਗ੍ਰਾਮ ਅੱਪਡੇਟ ਕੀਤੇ
- **ਭਾਗ 11:** ਨੈਵੀਗੇਸ਼ਨ ਲਿੰਕ ਅੱਪਡੇਟ ਕੀਤੇ (ਹੁਣ ਭਾਗ 12 ਵੱਲ ਲੈ ਜਾਂਦੇ ਹਨ); ਟੂਲ-ਕਾਲਿੰਗ ਫ਼ਲੋ ਅਤੇ ਸੀਕੁਐਂਸ ਲਈ ਰੈਂਡਰ ਕੀਤੇ SVG ਡਾਇਗ੍ਰਾਮ ਜੋੜੇ
- **ਭਾਗ 10:** ਵਰਕਸ਼ਾਪ ਦੇ ਅੰਤ ’ਤੇ ਰੁਕਣ ਦੀ ਬਜਾਏ ਭਾਗ 12 ਰਾਹੀਂ ਜਾਣ ਲਈ ਨੈਵੀਗੇਸ਼ਨ ਅੱਪਡੇਟ ਕੀਤੀ
- **Python Whisper (`foundry-local-whisper.py`):** ਵਾਧੂ ਆਡੀਓ ਨਮੂਨਿਆਂ ਅਤੇ ਸੁਧਰੇ ਹੋਏ ਤਰੁੱਟੀ ਪ੍ਰਬੰਧਨ ਨਾਲ ਵਿਸਤਾਰ ਕੀਤਾ
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** ਵਰਤਣ ਲਈ ਮੁੜ ਲਿਖਿਆ `model.createAudioClient()` ਦੇ ਨਾਲ `audioClient.transcribe()` ਹੱਥੀਂ ਬਣਾਏ ONNX Runtime ਸੈਸ਼ਨਾਂ ਦੀ ਬਜਾਏ
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** API ਦੇ ਨਾਲ ਸਥਿਰ UI ਫ਼ਾਈਲਾਂ ਪੇਸ਼ ਕਰਨ ਲਈ ਅੱਪਡੇਟ ਕੀਤਾ
- **Zava C# ਕੰਸੋਲ (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU ਹੱਲ ਹਟਾਇਆ (ਹੁਣ WinML ਪੈਕੇਜ ਰਾਹੀਂ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ)
- **README.md:** ਕੋਡ ਨਮੂਨਾ ਟੇਬਲਾਂ ਅਤੇ ਬੈਕਐਂਡ ਜੋੜਾਂ ਸਮੇਤ ਭਾਗ 12 ਦਾ ਸੈਕਸ਼ਨ ਜੋੜਿਆ; ਭਾਗ 13 ਦਾ ਸੈਕਸ਼ਨ ਜੋੜਿਆ; ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਢਾਂਚਾ ਅੱਪਡੇਟ ਕੀਤਾ
- **KNOWN-ISSUES.md:** ਹੱਲ ਹੋ ਚੁੱਕੀ ਸਮੱਸਿਆ ਹਟਾਈ #7 (C# SDK NPU ਮਾਡਲ ਰੂਪ — ਹੁਣ WinML ਪੈਕੇਜ ਰਾਹੀਂ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ). ਬਾਕੀ ਸਮੱਸਿਆਵਾਂ ਨੂੰ ਮੁੜ ਨੰਬਰ ਦਿੱਤੇ #1–#6। .NET SDK 10.0.104 ਨਾਲ ਵਾਤਾਵਰਣ ਦੇ ਵੇਰਵੇ ਅੱਪਡੇਟ ਕੀਤੇ
- **AGENTS.md:** ਨਵੇਂ `zava-creative-writer-local` ਐਂਟਰੀਆਂ ਨਾਲ ਪ੍ਰੋਜੈਕਟ ਢਾਂਚੇ ਦਾ ਟ੍ਰੀ ਅੱਪਡੇਟ ਕੀਤਾ (`ui/`, `csharp-web/`, `server.mjs`); C# ਮੁੱਖ ਪੈਕੇਜ ਅਤੇ ਸ਼ਰਤੀ TFM ਵੇਰਵੇ ਅੱਪਡੇਟ ਕੀਤੇ
- **ਲੈਬਾਂ/part2-foundry-local-sdk.md:** ਅੱਪਡੇਟ ਕੀਤਾ `.csproj` ਉਦਾਹਰਨ ਨੂੰ ਸ਼ਰਤੀ TFM, ਆਪਸੀ ਤੌਰ ’ਤੇ ਵਿਸ਼ੇਸ਼ ਪੈਕੇਜ ਰੈਫ਼ਰੈਂਸ ਅਤੇ ਵਿਆਖਿਆਤਮਕ ਨੋਟ ਵਾਲਾ ਪੂਰਾ ਕਰਾਸ-ਪਲੇਟਫਾਰਮ ਪੈਟਰਨ ਦਿਖਾਉਣ ਲਈ

### ਜਾਂਚਿਆ
- ਸਾਰੇ 3 C# ਪ੍ਰੋਜੈਕਟ (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) Windows ARM64 ’ਤੇ ਸਫਲਤਾਪੂਰਵਕ ਬਿਲਡ ਹੁੰਦੇ ਹਨ
- ਚੈਟ ਨਮੂਨਾ (`dotnet run chat`): ਮਾਡਲ ਇਸ ਤਰ੍ਹਾਂ ਲੋਡ ਹੁੰਦਾ ਹੈ `phi-3.5-mini-instruct-qnn-npu:1` WinML ਰਾਹੀਂ/QNN — NPU ਰੂਪ CPU fallback ਤੋਂ ਬਿਨਾਂ ਸਿੱਧਾ ਲੋਡ ਹੁੰਦਾ ਹੈ
- ਏਜੰਟ ਨਮੂਨਾ (`dotnet run agent`): ਬਹੁ-ਵਾਰੀ ਗੱਲਬਾਤ ਨਾਲ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਚੱਲਦਾ ਹੈ, ਐਗਜ਼ਿਟ ਕੋਡ 0
- Foundry Local CLI v0.8.117 ਅਤੇ .NET SDK 9.0.312 ’ਤੇ SDK v0.9.0

---

## 2026-03-11 — ਕੋਡ ਸੁਧਾਰ, ਮਾਡਲ ਸਫ਼ਾਈ, Mermaid ਡਾਇਗ੍ਰਾਮ ਅਤੇ ਜਾਂਚ

### ਠੀਕ ਕੀਤਾ
- **ਸਾਰੇ 21 ਕੋਡ ਨਮੂਨੇ (7 Python, 7 JavaScript, 7 C#):** ਐਗਜ਼ਿਟ ਵੇਲੇ ਸਫ਼ਾਈ ਜੋੜੀ `model.unload()` / `unload_model()` / `model.UnloadAsync()` ਤਾਂ ਜੋ OGA ਮੈਮੋਰੀ ਲੀਕ ਦੀਆਂ ਚੇਤਾਵਨੀਆਂ ਹੱਲ ਹੋਣ (ਜਾਣੀ-ਪਛਾਣੀ ਸਮੱਸਿਆ #4)
- **csharp/WhisperTranscription.cs:** ਨਾਜ਼ੁਕ `AppContext.BaseDirectory` ਸਾਪੇਖ ਪਾਥ ਨੂੰ `FindSamplesDirectory()` ਨਾਲ ਬਦਲਿਆ, ਜੋ ਲੱਭਣ ਲਈ ਡਾਇਰੈਕਟਰੀਆਂ ਵਿੱਚ ਉੱਪਰ ਵੱਲ ਜਾਂਦਾ ਹੈ `samples/audio` ਭਰੋਸੇਯੋਗ ਢੰਗ ਨਾਲ (ਜਾਣੀ-ਪਛਾਣੀ ਸਮੱਸਿਆ #7)
- **csharp/csharp.csproj:** ਹਾਰਡਕੋਡ ਕੀਤੇ `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` ਨੂੰ ਵਰਤ ਕੇ ਆਟੋ-ਡਿਟੈਕਟ fallback ਨਾਲ ਬਦਲਿਆ `$(NETCoreSdkRuntimeIdentifier)` ਤਾਂ ਜੋ `dotnet run` ਕਿਸੇ ਵੀ ਪਲੇਟਫਾਰਮ ’ਤੇ ਇਸ ਤੋਂ ਬਿਨਾਂ ਕੰਮ ਕਰੇ `-r` ਫ਼ਲੈਗ ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### ਬਦਲਿਆ
- **ਭਾਗ 8:** ASCII ਬਾਕਸ ਡਾਇਗ੍ਰਾਮ ਨੂੰ ਰੈਂਡਰ ਕੀਤੀ SVG ਤਸਵੀਰ ਵਿੱਚ ਬਦਲਿਆ
- **ਭਾਗ 10:** ASCII ਤੀਰਾਂ ਵਾਲੇ ਕੰਪਾਇਲੇਸ਼ਨ ਪਾਈਪਲਾਈਨ ਡਾਇਗ੍ਰਾਮ ਨੂੰ ਰੈਂਡਰ ਕੀਤੀ SVG ਤਸਵੀਰ ਵਿੱਚ ਬਦਲਿਆ
- **ਭਾਗ 11:** ਟੂਲ-ਕਾਲਿੰਗ ਫ਼ਲੋ ਅਤੇ ਸੀਕੁਐਂਸ ਡਾਇਗ੍ਰਾਮਾਂ ਨੂੰ ਰੈਂਡਰ ਕੀਤੀਆਂ SVG ਤਸਵੀਰਾਂ ਵਿੱਚ ਬਦਲਿਆ
- **ਭਾਗ 10:** “ਵਰਕਸ਼ਾਪ ਪੂਰੀ!” ਸੈਕਸ਼ਨ ਨੂੰ ਭਾਗ 11 ਵਿੱਚ ਲਿਜਾਇਆ (ਅੰਤਿਮ ਲੈਬ); ਇਸ ਦੀ ਥਾਂ “ਅਗਲੇ ਕਦਮ” ਲਿੰਕ ਰੱਖਿਆ
- **KNOWN-ISSUES.md:** CLI v0.8.117 ਦੇ ਮੁਕਾਬਲੇ ਸਾਰੀਆਂ ਸਮੱਸਿਆਵਾਂ ਦੀ ਪੂਰੀ ਮੁੜ-ਜਾਂਚ। ਹੱਲ ਹੋ ਚੁੱਕੀਆਂ ਸਮੱਸਿਆਵਾਂ ਹਟਾਈਆਂ: OGA ਮੈਮੋਰੀ ਲੀਕ (ਸਫ਼ਾਈ ਜੋੜੀ ਗਈ), Whisper ਪਾਥ (FindSamplesDirectory), ਲਗਾਤਾਰ HTTP 500 ਇਨਫ਼ਰੈਂਸ (ਦੁਹਰਾਇਆ ਨਹੀਂ ਜਾ ਸਕਿਆ, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice ਸੀਮਾਵਾਂ (ਹੁਣ ਇਸ ਨਾਲ ਕੰਮ ਕਰਦੀਆਂ ਹਨ `"required"` ਅਤੇ qwen2.5-0.5b ’ਤੇ ਖਾਸ ਫੰਕਸ਼ਨ ਟਾਰਗੇਟਿੰਗ). JS Whisper ਸਮੱਸਿਆ ਅੱਪਡੇਟ ਕੀਤੀ — ਹੁਣ ਸਾਰੀਆਂ ਫ਼ਾਈਲਾਂ ਖਾਲੀ/ਬਾਈਨਰੀ ਆਉਟਪੁੱਟ ਦਿੰਦੀਆਂ ਹਨ (v0.9.x ਤੋਂ ਰਿਗ੍ਰੈਸ਼ਨ, ਗੰਭੀਰਤਾ Major ਕੀਤੀ). ਅੱਪਡੇਟ ਕੀਤਾ #4 C# RID ਨੂੰ ਆਟੋ-ਡਿਟੈਕਟ ਹੱਲ ਅਤੇ [#497](https://github.com/microsoft/Foundry-Local/issues/497) ਲਿੰਕ ਨਾਲ। 7 ਖੁੱਲ੍ਹੀਆਂ ਸਮੱਸਿਆਵਾਂ ਬਾਕੀ ਹਨ।
- **javascript/foundry-local-whisper.mjs:** ਸਫ਼ਾਈ ਵਾਲੇ ਵੇਰੀਏਬਲ ਦਾ ਨਾਮ ਠੀਕ ਕੀਤਾ (`whisperModel` → `model`)

### ਜਾਂਚਿਆ
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — ਸਫ਼ਾਈ ਸਮੇਤ ਸਫਲਤਾਪੂਰਵਕ ਚਲਾਇਆ
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — ਸਫ਼ਾਈ ਸਮੇਤ ਸਫਲਤਾਪੂਰਵਕ ਚਲਾਇਆ
- C#: `dotnet build` 0 ਚੇਤਾਵਨੀਆਂ, 0 ਤਰੁੱਟੀਆਂ ਨਾਲ ਸਫਲ ਹੁੰਦਾ ਹੈ (net9.0 ਟਾਰਗੇਟ)
- ਸਾਰੀਆਂ 7 Python ਫ਼ਾਈਲਾਂ `py_compile` ਸਿੰਟੈਕਸ ਜਾਂਚ ਪਾਸ ਕਰਦੀਆਂ ਹਨ
- ਸਾਰੀਆਂ 7 JavaScript ਫ਼ਾਈਲਾਂ `node --check` ਸਿੰਟੈਕਸ ਜਾਂਚ ਪਾਸ ਕਰਦੀਆਂ ਹਨ

---

## 2026-03-10 — ਭਾਗ 11: ਟੂਲ ਕਾਲਿੰਗ, SDK API ਦਾ ਵਿਸਤਾਰ ਅਤੇ ਮਾਡਲ ਕਵਰੇਜ

### ਸ਼ਾਮਲ ਕੀਤਾ
- **ਭਾਗ 11: ਸਥਾਨਕ ਮਾਡਲਾਂ ਨਾਲ ਟੂਲ ਕਾਲਿੰਗ** — ਨਵੀਂ ਲੈਬ ਗਾਈਡ (`labs/part11-tool-calling.md`) ਜਿਸ ਵਿੱਚ ਟੂਲ ਸਕੀਮਾ, ਬਹੁ-ਵਾਰੀ ਫ਼ਲੋ, ਕਈ ਟੂਲ ਕਾਲਾਂ, ਕਸਟਮ ਟੂਲ, ChatClient ਟੂਲ ਕਾਲਿੰਗ ਅਤੇ `tool_choice`
- **Python ਨਮੂਨਾ:** `python/foundry-local-tool-calling.py` — ਇਸ ਨਾਲ ਟੂਲ ਕਾਲਿੰਗ `get_weather`/`get_population` OpenAI SDK ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹੋਏ ਟੂਲ
- **JavaScript ਨਮੂਨਾ:** `javascript/foundry-local-tool-calling.mjs` — SDK ਦੇ ਨੇਟਿਵ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਟੂਲ ਕਾਲਿੰਗ `ChatClient` (`model.createChatClient()`)
- **C# ਨਮੂਨਾ:** `csharp/ToolCalling.cs` — ਇਸ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਟੂਲ ਕਾਲਿੰਗ `ChatTool.CreateFunctionTool()` OpenAI C# SDK ਨਾਲ
- **ਭਾਗ 2, ਅਭਿਆਸ 7:** ਨੇਟਿਵ `ChatClient` — `model.createChatClient()` (JS) ਅਤੇ `model.GetChatClientAsync()` (C#) OpenAI SDK ਦੇ ਵਿਕਲਪਾਂ ਵਜੋਂ
- **ਭਾਗ 2, ਅਭਿਆਸ 8:** ਮਾਡਲ ਰੂਪ ਅਤੇ ਹਾਰਡਵੇਅਰ ਚੋਣ — `selectVariant()`, `variants`, NPU ਰੂਪਾਂ ਦੀ ਟੇਬਲ (7 ਮਾਡਲ)
- **ਭਾਗ 2, ਅਭਿਆਸ 9:** ਮਾਡਲ ਅੱਪਗ੍ਰੇਡ ਅਤੇ ਕੈਟਾਲਾਗ ਅੱਪਡੇਟ — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **ਭਾਗ 2, ਅਭਿਆਸ 10:** ਰੀਜ਼ਨਿੰਗ ਮਾਡਲ — `phi-4-mini-reasoning` ਇਸ ਨਾਲ `<think>` ਟੈਗ ਪਾਰਸਿੰਗ ਦੀਆਂ ਉਦਾਹਰਨਾਂ
- **ਭਾਗ 3, ਅਭਿਆਸ 4:** `createChatClient` OpenAI SDK ਦੇ ਵਿਕਲਪ ਵਜੋਂ, ਸਟ੍ਰੀਮਿੰਗ callback ਪੈਟਰਨ ਦੇ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਸਮੇਤ
- **AGENTS.md:** ਟੂਲ ਕਾਲਿੰਗ, ChatClient ਅਤੇ ਰੀਜ਼ਨਿੰਗ ਮਾਡਲਾਂ ਲਈ ਕੋਡਿੰਗ ਨਿਯਮ ਜੋੜੇ

### ਬਦਲਿਆ
- **ਭਾਗ 1:** ਮਾਡਲ ਕੈਟਾਲਾਗ ਵਿਸਤਾਰਿਆ — phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b ਅਤੇ whisper-large-v3-turbo ਜੋੜੇ
- **ਭਾਗ 2:** API ਹਵਾਲਾ ਟੇਬਲਾਂ ਦਾ ਵਿਸਤਾਰ ਕੀਤਾ — ਜੋੜਿਆ `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **ਭਾਗ 2:** ਨਵੇਂ ਅਭਿਆਸਾਂ ਲਈ ਥਾਂ ਬਣਾਉਣ ਵਾਸਤੇ ਅਭਿਆਸ 7-9 ਨੂੰ 10-13 ਮੁੜ ਨੰਬਰ ਦਿੱਤੇ
- **ਭਾਗ 3:** ਨੇਟਿਵ ChatClient ਸ਼ਾਮਲ ਕਰਨ ਲਈ ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ ਦੀ ਟੇਬਲ ਅੱਪਡੇਟ ਕੀਤੀ
- **README.md:** ਕੋਡ ਨਮੂਨਾ ਟੇਬਲ ਸਮੇਤ ਭਾਗ 11 ਦਾ ਸੈਕਸ਼ਨ ਜੋੜਿਆ; ਸਿੱਖਣ ਦਾ ਉਦੇਸ਼ ਜੋੜਿਆ #11; ਪ੍ਰੋਜੈਕਟ ਢਾਂਚੇ ਦਾ ਟ੍ਰੀ ਅੱਪਡੇਟ ਕੀਤਾ
- **csharp/Program.cs:** ਜੋੜਿਆ `toolcall` CLI ਰਾਊਟਰ ਵਿੱਚ ਕੇਸ ਅਤੇ ਮਦਦ ਲਿਖਤ ਅੱਪਡੇਟ ਕੀਤੀ

---

## 2026-03-09 — SDK v0.9.0 ਅੱਪਡੇਟ, ਬ੍ਰਿਟਿਸ਼ ਅੰਗਰੇਜ਼ੀ ਅਤੇ ਜਾਂਚ ਦਾ ਦੌਰ

### ਬਦਲਿਆ
- **ਸਾਰੇ ਕੋਡ ਨਮੂਨੇ (Python, JavaScript, C#):** Foundry Local SDK v0.9.0 API ’ਤੇ ਅੱਪਡੇਟ ਕੀਤੇ — ਠੀਕ ਕੀਤਾ `await catalog.getModel()` (ਗੁੰਮ ਸੀ `await`), ਅੱਪਡੇਟ ਕੀਤਾ `FoundryLocalManager` init ਪੈਟਰਨ, ਐਂਡਪੌਇੰਟ ਖੋਜ ਠੀਕ ਕੀਤੀ
- **ਸਾਰੀਆਂ ਲੈਬ ਗਾਈਡਾਂ (ਭਾਗ 1-10):** ਬ੍ਰਿਟਿਸ਼ ਅੰਗਰੇਜ਼ੀ ਵਿੱਚ ਬਦਲੀਆਂ (colour, catalogue, optimised ਆਦਿ।)
- **ਸਾਰੀਆਂ ਲੈਬ ਗਾਈਡਾਂ:** v0.9.0 API ਸਤਹ ਨਾਲ ਮੇਲ ਕਰਨ ਲਈ SDK ਕੋਡ ਉਦਾਹਰਨਾਂ ਅੱਪਡੇਟ ਕੀਤੀਆਂ
- **ਸਾਰੀਆਂ ਲੈਬ ਗਾਈਡਾਂ:** API ਰੈਫ਼ਰੈਂਸ ਟੇਬਲਾਂ ਅਤੇ ਅਭਿਆਸ ਕੋਡ ਬਲਾਕ ਅੱਪਡੇਟ ਕੀਤੇ
- **JavaScript ਦੀ ਅਹਿਮ ਸੁਧਾਰ:** ਗੁੰਮ `await` ਉੱਤੇ `catalog.getModel()` — ਨੇ ਵਾਪਸ ਕੀਤਾ `Promise` ਨਾ ਕਿ `Model` ਆਬਜੈਕਟ, ਜਿਸ ਕਾਰਨ ਅੱਗੇ ਚੁੱਪਚਾਪ ਨਾਕਾਮੀਆਂ ਹੋਈਆਂ

### ਪੜਤਾਲਿਆ ਗਿਆ
- ਸਾਰੇ Python ਨਮੂਨੇ Foundry Local ਸੇਵਾ ਨਾਲ ਸਫਲਤਾਪੂਰਵਕ ਚੱਲਦੇ ਹਨ
- ਸਾਰੇ JavaScript ਨਮੂਨੇ ਸਫਲਤਾਪੂਰਵਕ ਚੱਲਦੇ ਹਨ (Node.js 18+)
- C# ਪ੍ਰੋਜੈਕਟ .NET 9.0 ਉੱਤੇ ਬਣਦਾ ਅਤੇ ਚੱਲਦਾ ਹੈ (net8.0 SDK ਅਸੈਂਬਲੀ ਤੋਂ ਅੱਗੇ-ਅਨੁਕੂਲ)
- ਵਰਕਸ਼ਾਪ ਵਿੱਚ 29 ਫ਼ਾਈਲਾਂ ਸੋਧੀਆਂ ਅਤੇ ਪੜਤਾਲੀਆਂ ਗਈਆਂ

---

## ਫ਼ਾਈਲ ਸੂਚਕਾਂਕ

| ਫ਼ਾਈਲ | ਆਖਰੀ ਵਾਰ ਅੱਪਡੇਟ ਕੀਤਾ | ਵੇਰਵਾ |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | ਮਾਡਲ ਕੈਟਾਲਾਗ ਦਾ ਵਿਸਤਾਰ ਕੀਤਾ |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | ਨਵੇਂ ਅਭਿਆਸ 7-10, API ਟੇਬਲਾਂ ਦਾ ਵਿਸਤਾਰ |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | ਨਵਾਂ ਅਭਿਆਸ 4 (ChatClient), ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ ਅੱਪਡੇਟ ਕੀਤੀਆਂ |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + ਬ੍ਰਿਟਿਸ਼ ਅੰਗਰੇਜ਼ੀ |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + ਬ੍ਰਿਟਿਸ਼ ਅੰਗਰੇਜ਼ੀ |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + ਬ੍ਰਿਟਿਸ਼ ਅੰਗਰੇਜ਼ੀ |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + ਬ੍ਰਿਟਿਸ਼ ਅੰਗਰੇਜ਼ੀ |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid ਡਾਇਗ੍ਰਾਮ |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + ਬ੍ਰਿਟਿਸ਼ ਅੰਗਰੇਜ਼ੀ |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid ਡਾਇਗ੍ਰਾਮ, Workshop Complete ਨੂੰ ਭਾਗ 11 ਵਿੱਚ ਭੇਜਿਆ |
| `labs/part11-tool-calling.md` | 2026-03-11 | ਨਵੀਂ ਲੈਬ, Mermaid ਡਾਇਗ੍ਰਾਮ, Workshop Complete ਭਾਗ |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | ਨਵਾਂ: ਟੂਲ ਕਾਲਿੰਗ ਨਮੂਨਾ |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | ਨਵਾਂ: ਟੂਲ ਕਾਲਿੰਗ ਨਮੂਨਾ |
| `csharp/ToolCalling.cs` | 2026-03-10 | ਨਵਾਂ: ਟੂਲ ਕਾਲਿੰਗ ਨਮੂਨਾ |
| `csharp/Program.cs` | 2026-03-10 | ਸ਼ਾਮਲ ਕੀਤਾ `toolcall` CLI ਕਮਾਂਡ |
| `README.md` | 2026-03-10 | ਭਾਗ 11, ਪ੍ਰੋਜੈਕਟ ਢਾਂਚਾ |
| `AGENTS.md` | 2026-03-10 | ਟੂਲ ਕਾਲਿੰਗ + ChatClient ਦੇ ਰਿਵਾਜ |
| `KNOWN-ISSUES.md` | 2026-03-11 | ਹੱਲ ਹੋ ਚੁੱਕਿਆ ਮੁੱਦਾ ਹਟਾਇਆ #7, 6 ਖੁੱਲ੍ਹੇ ਮੁੱਦੇ ਬਾਕੀ |
| `csharp/csharp.csproj` | 2026-03-11 | ਕਰਾਸ-ਪਲੇਟਫਾਰਮ TFM, WinML/ਬੇਸ SDK ਦੀਆਂ ਸ਼ਰਤੀ refs |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | ਕਰਾਸ-ਪਲੇਟਫਾਰਮ TFM, RID ਦੀ ਆਟੋ-ਪਛਾਣ |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | ਕਰਾਸ-ਪਲੇਟਫਾਰਮ TFM, RID ਦੀ ਆਟੋ-ਪਛਾਣ |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU try ਹਟਾਇਆ/catch ਵਰਕਅਰਾਊਂਡ |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU try ਹਟਾਇਆ/catch ਵਰਕਅਰਾਊਂਡ |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU try ਹਟਾਇਆ/catch ਵਰਕਅਰਾਊਂਡ |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU try ਹਟਾਇਆ/catch ਵਰਕਅਰਾਊਂਡ |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU try ਹਟਾਇਆ/catch ਵਰਕਅਰਾਊਂਡ |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | ਕਰਾਸ-ਪਲੇਟਫਾਰਮ .csproj ਉਦਾਹਰਨ |
| `AGENTS.md` | 2026-03-11 | C# ਪੈਕੇਜਾਂ ਅਤੇ TFM ਦੇ ਵੇਰਵੇ ਅੱਪਡੇਟ ਕੀਤੇ |
| `CHANGELOG.md` | 2026-03-11 | ਇਹ ਫ਼ਾਈਲ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->