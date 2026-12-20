# ਕੋਡਿੰਗ ਏਜੰਟ ਲਈ ਹਦਾਇਤਾਂ

ਇਹ ਫ਼ਾਈਲ AI ਕੋਡਿੰਗ ਏਜੰਟਾਂ ਲਈ ਸੰਦਰਭ ਪ੍ਰਦਾਨ ਕਰਦੀ ਹੈ (GitHub Copilot, Copilot Workspace, Codex ਆਦਿ) ਜੋ ਇਸ ਰਿਪੋਜ਼ਟਰੀ ਵਿੱਚ ਕੰਮ ਕਰ ਰਹੇ ਹਨ।

## ਪ੍ਰੋਜੈਕਟ ਦੀ ਜਾਣਕਾਰੀ

ਇਹ ਇੱਕ **ਵਿਹਾਰਕ ਵਰਕਸ਼ਾਪ** AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਲਈ ਹੈ, ਜਿਸ ਵਿੱਚ [Foundry Local](https://foundrylocal.ai) ਸ਼ਾਮਲ ਹੈ—ਇੱਕ ਹਲਕਾ ਰਨਟਾਈਮ ਜੋ OpenAI-ਅਨੁਕੂਲ API ਰਾਹੀਂ ਭਾਸ਼ਾ ਮਾਡਲਾਂ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਡਿਵਾਈਸ ਉੱਤੇ ਡਾਊਨਲੋਡ, ਪ੍ਰਬੰਧਿਤ ਅਤੇ ਸਰਵ ਕਰਦਾ ਹੈ। ਵਰਕਸ਼ਾਪ ਵਿੱਚ Python, JavaScript ਅਤੇ C ਵਿੱਚ ਕਦਮ-ਦਰ-ਕਦਮ ਲੈਬ ਗਾਈਡਾਂ ਅਤੇ ਚਲਾਉਣਯੋਗ ਕੋਡ ਨਮੂਨੇ ਸ਼ਾਮਲ ਹਨ।#.

## ਰਿਪੋਜ਼ਟਰੀ ਦੀ ਬਣਤਰ

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## ਭਾਸ਼ਾ ਅਤੇ ਫਰੇਮਵਰਕ ਦੇ ਵੇਰਵੇ

### Python
- **ਟਿਕਾਣਾ:** `python/`, `zava-creative-writer-local/src/api/`
- **ਨਿਰਭਰਤਾਵਾਂ:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **ਮੁੱਖ ਪੈਕੇਜ:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **ਵਰਕਸ਼ਾਪ ਲਈ ਸਮਰਥਿਤ ਵਰਜਨ ਸੀਮਾ:** Python 3.11–3.14 (Agent Framework ਕਨੈਕਟਰ ਦੀ ਲੋੜ)
- **ਚਲਾਉਣ ਲਈ:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **ਟਿਕਾਣਾ:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **ਨਿਰਭਰਤਾਵਾਂ:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **ਮੁੱਖ ਪੈਕੇਜ:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** ਦੋਵੇਂ JavaScript ਮੈਨੀਫੈਸਟਾਂ ਵਿੱਚ ਇਹ ਵਰਜਨ ਨਿਰਧਾਰਤ ਹੈ `foundry-local-sdk` 2.5.0.
- **ਮੋਡੀਊਲ ਸਿਸਟਮ:** ES ਮੋਡੀਊਲ (`.mjs` ਫ਼ਾਈਲਾਂ, `"type": "module"`)
- **ਘੱਟੋ-ਘੱਟ ਵਰਜਨ:** Node.js 22+
- **ਚਲਾਉਣ ਲਈ:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **ਟਿਕਾਣਾ:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **ਪ੍ਰੋਜੈਕਟ ਫ਼ਾਈਲਾਂ:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **ਮੁੱਖ ਪੈਕੇਜ:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **ਟੀਚਾ:** .NET 10.0 (ਸ਼ਰਤੀ TFM: `net10.0-windows10.0.26100` Windows ਉੱਤੇ, `net10.0` ਹੋਰ ਥਾਵਾਂ ਉੱਤੇ)
- **ਚਲਾਉਣ ਲਈ:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## ਕੋਡਿੰਗ ਸੰਬੰਧੀ ਰਵਾਇਤਾਂ

### ਆਮ
- ਸਾਰੇ ਕੋਡ ਨਮੂਨੇ ਹਨ **ਸਵੈ-ਨਿਰਭਰ, ਇੱਕੋ-ਫ਼ਾਈਲ ਵਾਲੀਆਂ ਉਦਾਹਰਨਾਂ** — ਇਨ੍ਹਾਂ ਵਿੱਚ ਸਾਂਝੀਆਂ ਯੂਟਿਲਿਟੀ ਲਾਇਬ੍ਰੇਰੀਆਂ ਜਾਂ ਐਬਸਟ੍ਰੈਕਸ਼ਨ ਨਹੀਂ ਹਨ।
- ਹਰ ਨਮੂਨਾ ਆਪਣੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਸਥਾਪਤ ਕਰਨ ਤੋਂ ਬਾਅਦ ਸੁਤੰਤਰ ਤੌਰ ਉੱਤੇ ਚੱਲਦਾ ਹੈ।
- API ਕੁੰਜੀਆਂ ਸਪਸ਼ਟ ਤੌਰ ਉੱਤੇ ਨਕਲੀ ਪਲੇਸਹੋਲਡਰ ਹੁੰਦੀਆਂ ਹਨ, ਜਿਵੇਂ `"foundry-local"` ਜਾਂ `"not-required"`.
- ਚੱਲਦੇ ਸਮੇਂ ਡਾਇਨੈਮਿਕ ਸਥਾਨਕ ਸੇਵਾ URL ਲੱਭੋ (`manager.urls[0]` Python ਅਤੇ JavaScript ਵਿੱਚ), ਫਿਰ ਜੋੜੋ `/v1` OpenAI ਕਲਾਇੰਟ ਲਈ।
- Foundry Local SDK ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਨ ਅਤੇ ਐਂਡਪੋਇੰਟ ਲੱਭਣ ਦਾ ਕੰਮ ਸੰਭਾਲਦਾ ਹੈ; ਹਾਰਡ-ਕੋਡ ਕੀਤੇ ਪੋਰਟਾਂ ਦੀ ਬਜਾਏ SDK ਦੇ ਤਰੀਕਿਆਂ ਨੂੰ ਤਰਜੀਹ ਦਿਓ।

### Python
- ਵਰਤੋ `openai` SDK ਨਾਲ `OpenAI(base_url=..., api_key="not-required")`.
- ਸ਼ੁਰੂ ਕਰੋ `FoundryLocalManager` ਨਾਲ `Configuration` ਤੋਂ `foundry_local_sdk`, ਫਿਰ ਵਰਤੋ `FoundryLocalManager.instance` SDK ਵੱਲੋਂ ਪ੍ਰਬੰਧਿਤ ਜੀਵਨ-ਚੱਕਰ ਲਈ।
- ਸਟ੍ਰੀਮਿੰਗ: ਇਸ ਉੱਤੇ ਦੁਹਰਾਓ `stream` ਆਬਜੈਕਟ ਨੂੰ ਨਾਲ `for chunk in stream:`.
- ਨਮੂਨਾ ਫ਼ਾਈਲਾਂ ਵਿੱਚ ਕਿਸਮ-ਸਬੰਧੀ ਐਨੋਟੇਸ਼ਨ ਨਹੀਂ ਹਨ (ਵਰਕਸ਼ਾਪ ਦੇ ਸਿਖਿਆਰਥੀਆਂ ਲਈ ਨਮੂਨਿਆਂ ਨੂੰ ਸੰਖੇਪ ਰੱਖੋ).

### JavaScript
- ES ਮੋਡੀਊਲ ਸਿੰਟੈਕਸ: `import ... from "..."`.
- ਇਸ ਨਾਲ ਮੈਨੇਜਰ ਬਣਾਓ `FoundryLocalManager.create({ appName })`, ਫਿਰ ਇਸ ਰਾਹੀਂ ਮਾਡਲ ਪ੍ਰਾਪਤ ਅਤੇ ਲੋਡ ਕਰੋ `manager.catalog`.
- ਨੇਟਿਵ ਚੈਟ ਲਈ ਵਰਤੋ `ChatSession`, `Request` ਅਤੇ `Item`; ਇਸਨੂੰ ਵਰਤੋ `processStreamingRequest()` ਨਾਲ `for await` ਅਤੇ ਸੈਸ਼ਨ ਤੇ ਮੈਨੇਜਰ ਨੂੰ ਬੰਦ ਕਰੋ।
- Whisper ਨਮੂਨਾ ਵਰਤਦਾ ਹੈ `AudioSession` ਅਤੇ `Item.audioFromUri()`; ਵਾਪਸ ਮਿਲੇ `speechResult` ਟੈਕਸਟ ਦੀ ਜਾਂਚ ਕਰੋ।
- OpenAI-ਅਨੁਕੂਲ HTTP ਨਮੂਨਿਆਂ ਲਈ, ਵੈੱਬ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਵਰਤੋ `OpenAI` ਤੋਂ `"openai"` ਲੱਭੇ ਗਏ URL ਨਾਲ।
- ਟਾਪ-ਲੈਵਲ `await` ਹਰ ਥਾਂ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।

### C#
- Nullable ਚਾਲੂ, implicit usings, .NET 10।
- ਵਰਤੋ `FoundryLocalManager.CreateAsync()` ਅਤੇ `manager.StartWebServiceAsync()` SDK ਵੱਲੋਂ ਪ੍ਰਬੰਧਿਤ ਜੀਵਨ-ਚੱਕਰ ਲਈ।
- ਸਟ੍ਰੀਮਿੰਗ: `CompleteChatStreaming()` ਨਾਲ `foreach (var update in completionUpdates)`.
- ਮੁੱਖ `csharp/Program.cs` ਇੱਕ CLI ਰਾਊਟਰ ਹੈ ਜੋ static `RunAsync()` ਤਰੀਕਿਆਂ ਵੱਲ ਭੇਜਦਾ ਹੈ।

### ਟੂਲ ਕਾਲਿੰਗ
- ਟੂਲ-ਕਾਲਿੰਗ ਦਾ ਸਮਰਥਨ ਮਾਡਲ ਅਤੇ ਰੂਪ ਅਨੁਸਾਰ ਵੱਖਰਾ ਹੁੰਦਾ ਹੈ; ਮੌਜੂਦਾ ਕੈਟਾਲਾਗ ਮੈਟਾਡੇਟਾ ਜਾਂਚੋ।
- ਟੂਲ ਸਕੀਮਾਵਾਂ OpenAI ਫੰਕਸ਼ਨ-ਕਾਲਿੰਗ JSON ਫਾਰਮੈਟ ਦੀ ਪਾਲਣਾ ਕਰਦੀਆਂ ਹਨ (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- ਗੱਲਬਾਤ ਵਿੱਚ ਕਈ ਵਾਰੀ ਵਾਲਾ ਪੈਟਰਨ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ: user → assistant (tool_calls) → tool (ਨਤੀਜੇ) → assistant (ਅੰਤਿਮ ਜਵਾਬ).
- ਟੂਲ ਨਤੀਜੇ ਵਾਲੇ ਸੁਨੇਹਿਆਂ ਵਿੱਚ `tool_call_id` ਮਾਡਲ ਦੇ ਟੂਲ ਕਾਲ ਤੋਂ ਮਿਲੇ `id` ਨਾਲ ਮੇਲ ਖਾਣਾ ਚਾਹੀਦਾ ਹੈ।
- ਨਮੂਨੇ OpenAI-ਅਨੁਕੂਲ ਕਲਾਇੰਟ ਵਰਤਦੇ ਹਨ; C# ਵਿੱਚ ਟੂਲ ਇਸ ਤਰ੍ਹਾਂ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ `ChatTool.CreateFunctionTool()`.

### ਨੇਟਿਵ SDK ਕਲਾਇੰਟ
- JavaScript SDK 2.5.0 ਨੇਟਿਵ `ChatSession` ਅਤੇ `AudioSession`ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ। ਇਸ ਦੇ ਪੁਰਾਣੇ ਸਿੱਧੇ `ChatClient` ਅਤੇ `AudioClient` ਹੁਣ ਪੁਰਾਣੇ ਮੰਨੇ ਜਾਂਦੇ ਹਨ; `completeStreamingChat()` ਇੱਕ async iterable ਵਾਪਸ ਕਰਦਾ ਹੈ।
- JavaScript ਦਾ ਟੂਲ-ਕਾਲਿੰਗ ਨਮੂਨਾ OpenAI-ਅਨੁਕੂਲ HTTP ਵਰਤਦਾ ਰਹਿੰਦਾ ਹੈ, ਕਿਉਂਕਿ ਸਿੱਧੀ `ChatClient` ਸੁਨੇਹਾ-ਜਾਂਚ null-ਸਮੱਗਰੀ ਵਾਲੀਆਂ assistant ਟੂਲ ਕਾਲਾਂ ਨੂੰ ਅਸਵੀਕਾਰ ਕਰਦੀ ਹੈ।
- ਨੇਟਿਵ API, SDK ਵਰਜਨ ਅਨੁਸਾਰ ਵੱਖ-ਵੱਖ ਹੁੰਦੀਆਂ ਹਨ; ਇੰਸਟਾਲ ਕੀਤੇ ਪੈਕੇਜ ਲਈ [ਮੌਜੂਦਾ SDK ਹਵਾਲੇ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ਵਿੱਚ ਦਿੱਤੀਆਂ ਉਦਾਹਰਨਾਂ ਵਰਤੋ।

### ਤਰਕਸ਼ੀਲ ਮਾਡਲ
- ਤਰਕ ਦੇ ਮਾਰਕਰ ਮਾਡਲ-ਵਿਸ਼ੇਸ਼ ਹੁੰਦੇ ਹਨ। ਉਨ੍ਹਾਂ ਨੂੰ ਪਾਰਸ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਚੁਣੇ ਹੋਏ ਮਾਡਲ ਦਾ ਦਸਤਾਵੇਜ਼ ਵੇਖੋ।

## ਲੈਬ ਗਾਈਡਾਂ

ਲੈਬ ਫ਼ਾਈਲਾਂ ਇਸ ਵਿੱਚ ਹਨ `labs/` Markdown ਵਜੋਂ। ਇਨ੍ਹਾਂ ਦੀ ਬਣਤਰ ਇਕਸਾਰ ਹੈ:
- ਲੋਗੋ ਵਾਲੀ ਸਿਰਲੇਖ ਤਸਵੀਰ
- ਸਿਰਲੇਖ ਅਤੇ ਉਦੇਸ਼ ਬਾਰੇ ਕਾਲਆਉਟ
- ਸੰਖੇਪ ਜਾਣਕਾਰੀ, ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼, ਪੂਰਵ-ਲੋੜਾਂ
- ਚਿੱਤਰਾਂ ਸਮੇਤ ਸੰਕਲਪਾਂ ਦੀ ਵਿਆਖਿਆ ਵਾਲੇ ਭਾਗ
- ਕੋਡ ਬਲਾਕਾਂ ਅਤੇ ਉਮੀਦ ਕੀਤੇ ਨਤੀਜਿਆਂ ਵਾਲੇ ਨੰਬਰਬੱਧ ਅਭਿਆਸ
- ਸੰਖੇਪ ਸਾਰਣੀ, ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ, ਹੋਰ ਪੜ੍ਹਨ ਲਈ
- ਅਗਲੇ ਭਾਗ ਵੱਲ ਲੈ ਜਾਣ ਵਾਲਾ ਨੈਵੀਗੇਸ਼ਨ ਲਿੰਕ

ਲੈਬ ਸਮੱਗਰੀ ਵਿੱਚ ਸੋਧ ਕਰਦੇ ਸਮੇਂ:
- ਮੌਜੂਦਾ Markdown ਫਾਰਮੈਟਿੰਗ ਸ਼ੈਲੀ ਅਤੇ ਭਾਗਾਂ ਦੀ ਲੜੀ ਕਾਇਮ ਰੱਖੋ।
- ਕੋਡ ਬਲਾਕਾਂ ਵਿੱਚ ਭਾਸ਼ਾ ਦਰਸਾਉਣੀ ਲਾਜ਼ਮੀ ਹੈ (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- ਜਿੱਥੇ OS ਦਾ ਫ਼ਰਕ ਮਹੱਤਵ ਰੱਖਦਾ ਹੋਵੇ, ਸ਼ੈੱਲ ਕਮਾਂਡਾਂ ਦੇ bash ਅਤੇ PowerShell ਦੋਵੇਂ ਰੂਪ ਦਿਓ।
- ਵਰਤੋ `> **Note:**`, `> **Tip:**`, ਅਤੇ `> **Troubleshooting:**` ਕਾਲਆਉਟ ਸ਼ੈਲੀਆਂ।
- ਸਾਰਣੀਆਂ `| Header | Header |` ਪਾਈਪ ਫਾਰਮੈਟ ਵਰਤਦੀਆਂ ਹਨ।

## ਬਿਲਡ ਅਤੇ ਟੈਸਟ ਕਮਾਂਡਾਂ

| ਕਾਰਵਾਈ | ਕਮਾਂਡ |
|--------|---------|
| **Python ਨਮੂਨੇ** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS ਨਮੂਨੇ** | `cd javascript && npm install && node <script>.mjs` |
| **C# ਨਮੂਨੇ** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (ਵੈੱਬ)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (ਵੈੱਬ)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **ਚਿੱਤਰ ਬਣਾਓ** | `npx mmdc -i <input>.mmd -o <output>.svg` (ਲਈ ਰੂਟ ਦੀ ਲੋੜ ਹੈ `npm install`) |

## ਬਾਹਰੀ ਨਿਰਭਰਤਾਵਾਂ

- **Foundry Local CLI** CLI ਅਭਿਆਸਾਂ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ (`winget install Microsoft.FoundryLocal` ਜਾਂ `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK ਦੀ ਵਿਕਲਪਿਕ **Foundry Local ਵੈੱਬ ਸੇਵਾ** ਇੱਕ ਡਾਇਨੈਮਿਕ ਪੋਰਟ ਉੱਤੇ OpenAI-ਅਨੁਕੂਲ REST API ਉਪਲਬਧ ਕਰਦੀ ਹੈ।
- ਕਿਸੇ ਵੀ ਨਮੂਨੇ ਨੂੰ ਚਲਾਉਣ ਲਈ ਕਲਾਊਡ ਸੇਵਾਵਾਂ, API ਕੁੰਜੀਆਂ ਜਾਂ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨਾਂ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।
- ਭਾਗ 10 (ਕਸਟਮ ਮਾਡਲਾਂ) ਲਈ ਵਾਧੂ ਤੌਰ ਉੱਤੇ ਲੋੜੀਂਦਾ ਹੈ `onnxruntime-genai` ਅਤੇ Hugging Face ਤੋਂ ਮਾਡਲ ਵਜ਼ਨ ਡਾਊਨਲੋਡ ਕਰਦਾ ਹੈ।

## ਉਹ ਫ਼ਾਈਲਾਂ ਜਿਨ੍ਹਾਂ ਨੂੰ ਕਮਿਟ ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ

ਇਸ `.gitignore` ਨੂੰ ਅਣਡਿੱਠਾ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ (ਅਤੇ ਜ਼ਿਆਦਾਤਰ ਲਈ ਅਜਿਹਾ ਕਰਦਾ ਹੈ):
- `.venv/` — Python ਵਰਚੁਅਲ ਵਾਤਾਵਰਨ
- `node_modules/` — npm ਨਿਰਭਰਤਾਵਾਂ
- `models/` — ਕੰਪਾਇਲ ਕੀਤਾ ONNX ਮਾਡਲ ਆਉਟਪੁੱਟ (ਵੱਡੀਆਂ ਬਾਈਨਰੀ ਫ਼ਾਈਲਾਂ, ਜੋ ਭਾਗ 10 ਵੱਲੋਂ ਬਣਾਈਆਂ ਗਈਆਂ ਹਨ)
- `cache_dir/` — Hugging Face ਮਾਡਲ ਡਾਊਨਲੋਡ ਕੈਸ਼
- `.olive-cache/` — Microsoft Olive ਦੀ ਕਾਰਜਕਾਰੀ ਡਾਇਰੈਕਟਰੀ
- `samples/audio/*.wav` — ਬਣਾਈਆਂ ਗਈਆਂ ਆਡੀਓ ਨਮੂਨਾ ਫ਼ਾਈਲਾਂ (ਇਨ੍ਹਾਂ ਨੂੰ ਮੁੜ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ `python samples/audio/generate_samples.py`)
- Python ਦੇ ਮਿਆਰੀ ਬਿਲਡ ਆਰਟੀਫੈਕਟ (`__pycache__/`, `*.egg-info/`, `dist/`, ਆਦਿ।)

## ਲਾਇਸੈਂਸ

MIT — ਵੇਖੋ `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->