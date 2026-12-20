# ಕೋಡಿಂಗ್ ಏಜೆಂಟ್ ಸೂಚನೆಗಳು

ಈ ಫೈಲ್ AI ಕೋಡಿಂಗ್ ಏಜೆಂಟ್‌ಗಳಿಗೆ ಸಂದರ್ಭವನ್ನು ಒದಗಿಸುತ್ತದೆ (GitHub Copilot, Copilot Workspace, Codex ಇತ್ಯಾದಿ) ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ ಕೆಲಸ ಮಾಡುವಾಗ.

## ಪ್ರಾಜೆಕ್ಟ್ ಅವಲೋಕನ

ಇದು **ಪ್ರಾಯೋಗಿಕ ಕಾರ್ಯಾಗಾರ** ಇವುಗಳೊಂದಿಗೆ AI ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು [Foundry Local](https://foundrylocal.ai) — OpenAI-ಹೊಂದಾಣಿಕೆಯ API ಮೂಲಕ ಭಾಷಾ ಮಾದರಿಗಳನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ಸಾಧನದಲ್ಲೇ ಡೌನ್‌ಲೋಡ್ ಮಾಡುವ, ನಿರ್ವಹಿಸುವ ಮತ್ತು ಒದಗಿಸುವ ಹಗುರವಾದ ರನ್‌ಟೈಮ್. ಈ ಕಾರ್ಯಾಗಾರದಲ್ಲಿ ಹಂತ ಹಂತದ ಪ್ರಯೋಗಾಲಯ ಮಾರ್ಗದರ್ಶಿಗಳು ಹಾಗೂ Python, JavaScript ಮತ್ತು C ಭಾಷೆಗಳಲ್ಲಿನ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಕೋಡ್ ಮಾದರಿಗಳಿವೆ.#.

## ರೆಪೊಸಿಟರಿ ರಚನೆ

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

## ಭಾಷೆ ಮತ್ತು ಫ್ರೇಮ್‌ವರ್ಕ್ ವಿವರಗಳು

### Python
- **ಸ್ಥಳ:** `python/`, `zava-creative-writer-local/src/api/`
- **ಅವಲಂಬನೆಗಳು:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **ಪ್ರಮುಖ ಪ್ಯಾಕೇಜ್‌ಗಳು:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **ಕಾರ್ಯಾಗಾರಕ್ಕೆ ಬೆಂಬಲಿತ ವ್ಯಾಪ್ತಿ:** Python 3.11–3.14 (Agent Framework ಕನೆಕ್ಟರ್‌ನ ಅವಶ್ಯಕತೆ)
- **ಚಲಾಯಿಸಿ:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **ಸ್ಥಳ:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **ಅವಲಂಬನೆಗಳು:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **ಪ್ರಮುಖ ಪ್ಯಾಕೇಜ್‌ಗಳು:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** ಎರಡೂ JavaScript ಮ್ಯಾನಿಫೆಸ್ಟ್‌ಗಳಲ್ಲಿ ಈ ಆವೃತ್ತಿಯನ್ನು ನಿಗದಿಪಡಿಸಲಾಗಿದೆ `foundry-local-sdk` 2.5.0.
- **ಮಾಡ್ಯೂಲ್ ವ್ಯವಸ್ಥೆ:** ES ಮಾಡ್ಯೂಲ್‌ಗಳು (`.mjs` ಫೈಲ್‌ಗಳು, `"type": "module"`)
- **ಕನಿಷ್ಠ ಆವೃತ್ತಿ:** Node.js 22+
- **ಚಲಾಯಿಸಿ:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **ಸ್ಥಳ:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **ಪ್ರಾಜೆಕ್ಟ್ ಫೈಲ್‌ಗಳು:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **ಪ್ರಮುಖ ಪ್ಯಾಕೇಜ್‌ಗಳು:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **ಗುರಿ:** .NET 10.0 (ಷರತ್ತುಬದ್ಧ TFM: `net10.0-windows10.0.26100` Windows ನಲ್ಲಿ, `net10.0` ಇತರ ಕಡೆಗಳಲ್ಲಿ)
- **ಚಲಾಯಿಸಿ:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## ಕೋಡಿಂಗ್ ಸಂಪ್ರದಾಯಗಳು

### ಸಾಮಾನ್ಯ
- ಎಲ್ಲಾ ಕೋಡ್ ಮಾದರಿಗಳು **ಸ್ವತಂತ್ರವಾದ ಏಕ-ಫೈಲ್ ಉದಾಹರಣೆಗಳಾಗಿವೆ** — ಹಂಚಿಕೆಯ ಉಪಯುಕ್ತತಾ ಲೈಬ್ರರಿಗಳು ಅಥವಾ ಅಮೂರ್ತೀಕರಣಗಳಿಲ್ಲ.
- ತಮ್ಮದೇ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿದ ನಂತರ ಪ್ರತಿಯೊಂದು ಮಾದರಿಯನ್ನೂ ಪ್ರತ್ಯೇಕವಾಗಿ ಚಲಾಯಿಸಬಹುದು.
- API ಕೀಗಳು ಸ್ಪಷ್ಟವಾಗಿ ನಕಲಿ ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳಾಗಿವೆ; ಉದಾಹರಣೆಗೆ `"foundry-local"` ಅಥವಾ `"not-required"`.
- ಚಾಲನೆಯ ಸಮಯದಲ್ಲಿ ಡೈನಾಮಿಕ್ ಸ್ಥಳೀಯ ಸೇವೆಯ URL ಪತ್ತೆಮಾಡಿ (`manager.urls[0]` Python ಮತ್ತು JavaScript‌ನಲ್ಲಿ), ನಂತರ ಇದನ್ನು ಸೇರಿಸಿ `/v1` OpenAI ಕ್ಲೈಂಟ್‌ಗಾಗಿ.
- Foundry Local SDK ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸಿ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಪತ್ತೆಮಾಡುತ್ತದೆ; ಹಾರ್ಡ್-ಕೋಡ್ ಮಾಡಿದ ಪೋರ್ಟ್‌ಗಳಿಗಿಂತ SDK ಮಾದರಿಗಳಿಗೆ ಆದ್ಯತೆ ನೀಡಿ.

### Python
- ಬಳಸಿ `openai` SDK ಅನ್ನು ಇದರೊಂದಿಗೆ `OpenAI(base_url=..., api_key="not-required")`.
- ಪ್ರಾರಂಭಿಸಿ `FoundryLocalManager` ಇದರೊಂದಿಗೆ `Configuration` ಇಂದ `foundry_local_sdk`, ನಂತರ ಬಳಸಿ `FoundryLocalManager.instance` SDK ನಿರ್ವಹಿಸುವ ಜೀವನಚಕ್ರಕ್ಕಾಗಿ.
- ಸ್ಟ್ರೀಮಿಂಗ್: ಇದರ ಮೇಲೆ ಪುನರಾವರ್ತಿಸಿ `stream` ಇದರೊಂದಿಗೆ ಇರುವ ವಸ್ತು `for chunk in stream:`.
- ಮಾದರಿ ಫೈಲ್‌ಗಳಲ್ಲಿ ಯಾವುದೇ ಪ್ರಕಾರ ಟಿಪ್ಪಣಿಗಳಿಲ್ಲ (ಕಾರ್ಯಾಗಾರದ ಕಲಿಯುವವರಿಗಾಗಿ ಮಾದರಿಗಳನ್ನು ಸಂಕ್ಷಿಪ್ತವಾಗಿರಿಸಿ).

### JavaScript
- ES ಮಾಡ್ಯೂಲ್ ಸಿಂಟ್ಯಾಕ್ಸ್: `import ... from "..."`.
- ಇದನ್ನು ಬಳಸಿ ಮ್ಯಾನೇಜರ್ ರಚಿಸಿ `FoundryLocalManager.create({ appName })`, ನಂತರ ಇದರ ಮೂಲಕ ಮಾದರಿಯನ್ನು ಪಡೆದು ಲೋಡ್ ಮಾಡಿ `manager.catalog`.
- ಸ್ಥಳೀಯ ಚಾಟ್‌ಗಾಗಿ, ಬಳಸಿ `ChatSession`, `Request` ಮತ್ತು `Item`; ಇದರೊಂದಿಗೆ ಬಳಕೆಯನ್ನು ಮುಂದುವರಿಸಿ `processStreamingRequest()` ಇದರೊಂದಿಗೆ `for await` ಸೆಷನ್ ಮತ್ತು ಮ್ಯಾನೇಜರ್ ಅನ್ನು ಮುಕ್ತಾಯಗೊಳಿಸಿ.
- Whisper ಮಾದರಿಯು ಇದನ್ನು ಬಳಸುತ್ತದೆ `AudioSession` ಮತ್ತು `Item.audioFromUri()`; ಹಿಂತಿರುಗಿಸಿದುದನ್ನು ಪರಿಶೀಲಿಸಿ `speechResult` ಪಠ್ಯ.
- OpenAI-ಹೊಂದಾಣಿಕೆಯ HTTP ಮಾದರಿಗಳಿಗಾಗಿ, ವೆಬ್ ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸಿ ಮತ್ತು ಬಳಸಿ `OpenAI` ಇಂದ `"openai"` ಪತ್ತೆಹಚ್ಚಿದ URL ಜೊತೆಗೆ.
- ಟಾಪ್-ಲೆವೆಲ್ `await` ಅನ್ನು ಎಲ್ಲೆಡೆ ಬಳಸಲಾಗಿದೆ.

### C#
- Nullable ಸಕ್ರಿಯಗೊಳಿಸಲಾಗಿದೆ, implicit usings, .NET 10.
- ಬಳಸಿ `FoundryLocalManager.CreateAsync()` ಮತ್ತು `manager.StartWebServiceAsync()` SDK ನಿರ್ವಹಿಸುವ ಜೀವನಚಕ್ರಕ್ಕಾಗಿ.
- ಸ್ಟ್ರೀಮಿಂಗ್: `CompleteChatStreaming()` ಇದರೊಂದಿಗೆ `foreach (var update in completionUpdates)`.
- ಮುಖ್ಯ `csharp/Program.cs` ಸ್ಥಿರ `RunAsync()` ವಿಧಾನಗಳಿಗೆ ಕಳುಹಿಸುವ CLI ರೌಟರ್ ಆಗಿದೆ.

### ಟೂಲ್ ಕರೆಮಾಡುವಿಕೆ
- ಟೂಲ್ ಕರೆಮಾಡುವಿಕೆಯ ಬೆಂಬಲವು ಮಾದರಿ ಮತ್ತು ಅದರ ರೂಪಾಂತರದ ಪ್ರಕಾರ ಬದಲಾಗುತ್ತದೆ; ಪ್ರಸ್ತುತ ಕ್ಯಾಟಲಾಗ್ ಮೆಟಾಡೇಟಾವನ್ನು ಪರಿಶೀಲಿಸಿ.
- ಟೂಲ್ ಸ್ಕೀಮಾಗಳು OpenAI ಫಂಕ್ಷನ್-ಕಾಲಿಂಗ್ JSON ಸ್ವರೂಪವನ್ನು ಅನುಸರಿಸುತ್ತವೆ (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- ಸಂಭಾಷಣೆಯು ಬಹು-ಸುತ್ತಿನ ಮಾದರಿಯನ್ನು ಅನುಸರಿಸುತ್ತದೆ: ಬಳಕೆದಾರ → ಸಹಾಯಕ (tool_calls) → ಟೂಲ್ (ಫಲಿತಾಂಶಗಳು) → ಸಹಾಯಕ (ಅಂತಿಮ ಉತ್ತರ).
- ಟೂಲ್ ಫಲಿತಾಂಶ ಸಂದೇಶಗಳಲ್ಲಿನ `tool_call_id` ಮಾದರಿಯ ಟೂಲ್ ಕರೆಯಲ್ಲಿನ `id` ಇದಕ್ಕೆ ಹೊಂದಿಕೆಯಾಗಿರಬೇಕು.
- ಮಾದರಿಗಳು OpenAI-ಹೊಂದಾಣಿಕೆಯ ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ; C# ಇದರೊಂದಿಗೆ ಟೂಲ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ `ChatTool.CreateFunctionTool()`.

### ಸ್ಥಳೀಯ SDK ಕ್ಲೈಂಟ್‌ಗಳು
- JavaScript SDK 2.5.0 ಸ್ಥಳೀಯ `ChatSession` ಮತ್ತು `AudioSession`ಅನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ. ಇದರ ಹಳೆಯ ನೇರ `ChatClient` ಮತ್ತು `AudioClient` ಅಸಮ್ಮತಿಗೊಳಿಸಲಾಗಿದೆ; `completeStreamingChat()` ಅಸಿಂಕ್ ಪುನರಾವರ್ತನೀಯವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.
- JavaScript ಟೂಲ್-ಕಾಲಿಂಗ್ ಮಾದರಿಯು OpenAI-ಹೊಂದಾಣಿಕೆಯ HTTP ಅನ್ನು ಮುಂದುವರಿಸುತ್ತದೆ, ಏಕೆಂದರೆ ನೇರ `ChatClient` ಸಂದೇಶ ಪರಿಶೀಲನೆಯು null-content ಹೊಂದಿರುವ assistant tool calls ಅನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ.
- ಸ್ಥಳೀಯ APIಗಳು SDK ಆವೃತ್ತಿಯಂತೆ ಬದಲಾಗುತ್ತವೆ; ಸ್ಥಾಪಿತ ಪ್ಯಾಕೇಜ್‌ಗಾಗಿ [ಪ್ರಸ್ತುತ SDK ಉಲ್ಲೇಖದಲ್ಲಿನ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ಉದಾಹರಣೆಗಳನ್ನು ಬಳಸಿ.

### ತಾರ್ಕಿಕ ಮಾದರಿಗಳು
- ತಾರ್ಕಿಕ ಗುರುತುಗಳು ಮಾದರಿಗೆ ಅನುಗುಣವಾಗಿರುತ್ತವೆ. ಅವುಗಳನ್ನು ಪಾರ್ಸ್ ಮಾಡುವ ಮೊದಲು ಆಯ್ಕೆಮಾಡಿದ ಮಾದರಿಯ ದಸ್ತಾವೇಜನ್ನು ಪರಿಶೀಲಿಸಿ.

## ಪ್ರಯೋಗಾಲಯ ಮಾರ್ಗದರ್ಶಿಗಳು

ಪ್ರಯೋಗಾಲಯ ಫೈಲ್‌ಗಳು ಇಲ್ಲಿವೆ `labs/` Markdown ಆಗಿ. ಅವು ಒಂದೇ ರೀತಿಯ ರಚನೆಯನ್ನು ಅನುಸರಿಸುತ್ತವೆ:
- ಲೋಗೋ ಹೆಡರ್ ಚಿತ್ರ
- ಶೀರ್ಷಿಕೆ ಮತ್ತು ಗುರಿಯ ಕಾಲ್‌ಔಟ್
- ಅವಲೋಕನ, ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು, ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು
- ಚಿತ್ರಗಳಿರುವ ಪರಿಕಲ್ಪನೆ ವಿವರಣೆಯ ವಿಭಾಗಗಳು
- ಕೋಡ್ ಬ್ಲಾಕ್‌ಗಳು ಮತ್ತು ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್ ಇರುವ ಸಂಖ್ಯೆಯ ವ್ಯಾಯಾಮಗಳು
- ಸಾರಾಂಶ ಕೋಷ್ಟಕ, ಪ್ರಮುಖ ಅಂಶಗಳು, ಮತ್ತಷ್ಟು ಓದಿಗಾಗಿ
- ಮುಂದಿನ ಭಾಗಕ್ಕೆ ನ್ಯಾವಿಗೇಶನ್ ಲಿಂಕ್

ಪ್ರಯೋಗಾಲಯದ ವಿಷಯವನ್ನು ಸಂಪಾದಿಸುವಾಗ:
- ಈಗಿರುವ Markdown ಫಾರ್ಮ್ಯಾಟಿಂಗ್ ಶೈಲಿ ಮತ್ತು ವಿಭಾಗಗಳ ಶ್ರೇಣಿಯನ್ನು ಕಾಪಾಡಿಕೊಳ್ಳಿ.
- ಕೋಡ್ ಬ್ಲಾಕ್‌ಗಳಲ್ಲಿ ಭಾಷೆಯನ್ನು ಸೂಚಿಸಬೇಕು (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಮ್ ಮುಖ್ಯವಾಗಿರುವ ಶೆಲ್ ಆಜ್ಞೆಗಳಿಗೆ bash ಮತ್ತು PowerShell ಎರಡೂ ರೂಪಗಳನ್ನು ಒದಗಿಸಿ.
- ಬಳಸಿ `> **Note:**`, `> **Tip:**`, ಮತ್ತು `> **Troubleshooting:**` ಕಾಲ್‌ಔಟ್ ಶೈಲಿಗಳನ್ನು.
- ಕೋಷ್ಟಕಗಳು ಈ `| Header | Header |` ಪೈಪ್ ಸ್ವರೂಪವನ್ನು ಬಳಸುತ್ತವೆ.

## ಬಿಲ್ಡ್ ಮತ್ತು ಪರೀಕ್ಷಾ ಆಜ್ಞೆಗಳು

| ಕ್ರಿಯೆ | ಆಜ್ಞೆ |
|--------|---------|
| **Python ಮಾದರಿಗಳು** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS ಮಾದರಿಗಳು** | `cd javascript && npm install && node <script>.mjs` |
| **C# ಮಾದರಿಗಳು** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (ವೆಬ್)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (ವೆಬ್)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **ಚಿತ್ರಗಳನ್ನು ರಚಿಸಿ** | `npx mmdc -i <input>.mmd -o <output>.svg` (ರೂಟ್ ಅಗತ್ಯವಿದೆ `npm install`) |

## ಬಾಹ್ಯ ಅವಲಂಬನೆಗಳು

- **Foundry Local CLI** CLI ವ್ಯಾಯಾಮಗಳಿಗಾಗಿ ಬಳಸಲಾಗುತ್ತದೆ (`winget install Microsoft.FoundryLocal` ಅಥವಾ `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDKಯ ಐಚ್ಛಿಕ **Foundry Local ವೆಬ್ ಸೇವೆ** ಡೈನಾಮಿಕ್ ಪೋರ್ಟ್‌ನಲ್ಲಿ OpenAI-ಹೊಂದಾಣಿಕೆಯ REST API ಅನ್ನು ಒದಗಿಸುತ್ತದೆ.
- ಯಾವುದೇ ಮಾದರಿಯನ್ನು ಚಲಾಯಿಸಲು ಕ್ಲೌಡ್ ಸೇವೆಗಳು, API ಕೀಗಳು ಅಥವಾ Azure ಚಂದಾದಾರಿಕೆಗಳು ಅಗತ್ಯವಿಲ್ಲ.
- ಭಾಗ 10 (ಕಸ್ಟಮ್ ಮಾದರಿಗಳಿಗೆ) ಹೆಚ್ಚುವರಿಯಾಗಿ ಅಗತ್ಯವಿದೆ `onnxruntime-genai` ಮತ್ತು Hugging Face ನಿಂದ ಮಾದರಿ ತೂಕಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ.

## ಕಮಿಟ್ ಮಾಡಬಾರದ ಫೈಲ್‌ಗಳು

ಇದು `.gitignore` ಹೊರಗಿಡಬೇಕು (ಮತ್ತು ಹೆಚ್ಚಿನವುಗಳಿಗೆ ಹಾಗೆಯೇ ಮಾಡುತ್ತದೆ):
- `.venv/` — Python ವರ್ಚುವಲ್ ಪರಿಸರಗಳು
- `node_modules/` — npm ಅವಲಂಬನೆಗಳು
- `models/` — ಕಂಪೈಲ್ ಮಾಡಿದ ONNX ಮಾದರಿ ಔಟ್‌ಪುಟ್ (— ಭಾಗ 10ರಿಂದ ರಚಿಸಲಾದ ದೊಡ್ಡ ಬೈನರಿ ಫೈಲ್‌ಗಳು)
- `cache_dir/` — Hugging Face ಮಾದರಿ ಡೌನ್‌ಲೋಡ್ ಕ್ಯಾಶ್
- `.olive-cache/` — Microsoft Olive ಕಾರ್ಯನಿರ್ವಹಣಾ ಡೈರೆಕ್ಟರಿ
- `samples/audio/*.wav` — ರಚಿಸಲಾದ ಆಡಿಯೊ ಮಾದರಿಗಳು (ಇವುಗಳನ್ನು ಇದರ ಮೂಲಕ ಮತ್ತೆ ರಚಿಸಬಹುದು `python samples/audio/generate_samples.py`)
- ಪ್ರಮಾಣಿತ Python ಬಿಲ್ಡ್ ಆರ್ಟಿಫ್ಯಾಕ್ಟ್‌ಗಳು (`__pycache__/`, `*.egg-info/`, `dist/`, ಇತ್ಯಾದಿ.)

## ಪರವಾನಗಿ

MIT — ಇಲ್ಲಿ ನೋಡಿ `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->