# കോഡിംഗ് ഏജന്റ് നിർദ്ദേശങ്ങൾ

AI കോഡിംഗ് ഏജന്റുകൾക്ക് സന്ദർഭം നൽകുന്നതാണ് ഈ ഫയൽ (GitHub Copilot, Copilot Workspace, Codex മുതലായവ) ഈ ശേഖരത്തിൽ പ്രവർത്തിക്കുമ്പോൾ.

## പ്രോജക്റ്റിന്റെ അവലോകനം

ഇതൊരു **പ്രായോഗിക ശിൽപ്പശാലയാണ്** AI ആപ്ലിക്കേഷനുകൾ നിർമ്മിക്കുന്നതിനുള്ളത് [Foundry Local](https://foundrylocal.ai) — OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന API വഴി ഭാഷാ മോഡലുകൾ പൂർണമായും ഉപകരണത്തിൽവെച്ച് ഡൗൺലോഡ് ചെയ്യുകയും കൈകാര്യം ചെയ്യുകയും സേവനം നൽകുകയും ചെയ്യുന്ന ഭാരം കുറഞ്ഞ റൺടൈമാണ് ഇത്. ഘട്ടംഘട്ടമായുള്ള ലാബ് ഗൈഡുകളും Python, JavaScript, C എന്നിവയിലെ പ്രവർത്തിപ്പിക്കാവുന്ന കോഡ് സാമ്പിളുകളും ശിൽപ്പശാലയിൽ ഉൾപ്പെടുന്നു.#.

## ശേഖരത്തിന്റെ ഘടന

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

## ഭാഷയും ഫ്രെയിംവർക്ക് വിശദാംശങ്ങളും

### Python
- **സ്ഥാനം:** `python/`, `zava-creative-writer-local/src/api/`
- **ആശ്രിതത്വങ്ങൾ:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **പ്രധാന പാക്കേജുകൾ:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **പിന്തുണയ്ക്കുന്ന ശിൽപ്പശാലാ പരിധി:** Python 3.11–3.14 (Agent Framework കണക്റ്ററിന്റെ ആവശ്യകത)
- **പ്രവർത്തിപ്പിക്കുക:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **സ്ഥാനം:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **ആശ്രിതത്വങ്ങൾ:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **പ്രധാന പാക്കേജുകൾ:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** രണ്ട് JavaScript മാനിഫെസ്റ്റുകളിലും പിൻ ചെയ്തിരിക്കുന്നത് `foundry-local-sdk` 2.5.0.
- **മോഡ്യൂൾ സിസ്റ്റം:** ES മൊഡ്യൂളുകൾ (`.mjs` ഫയലുകൾ, `"type": "module"`)
- **ഏറ്റവും കുറഞ്ഞ പതിപ്പ്:** Node.js 22+
- **പ്രവർത്തിപ്പിക്കുക:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **സ്ഥാനം:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **പ്രോജക്റ്റ് ഫയലുകൾ:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **പ്രധാന പാക്കേജുകൾ:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **ലക്ഷ്യം:** .NET 10.0 (വ്യവസ്ഥാപിത TFM: `net10.0-windows10.0.26100` Windows-ൽ, `net10.0` മറ്റിടങ്ങളിൽ)
- **പ്രവർത്തിപ്പിക്കുക:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## കോഡിംഗ് മാനദണ്ഡങ്ങൾ

### പൊതുവായത്
- എല്ലാ കോഡ് സാമ്പിളുകളും **സ്വയംപര്യാപ്തമായ ഒറ്റ-ഫയൽ ഉദാഹരണങ്ങളാണ്** — പങ്കിട്ട യൂട്ടിലിറ്റി ലൈബ്രറികളോ അബ്സ്ട്രാക്ഷനുകളോ ഇല്ല.
- ഓരോ സാമ്പിളും അതിന്റേതായ ആശ്രിതത്വങ്ങൾ ഇൻസ്റ്റാൾ ചെയ്തശേഷം സ്വതന്ത്രമായി പ്രവർത്തിക്കും.
- API കീകൾ വ്യക്തമായും വ്യാജമായ പ്ലേസ്‌ഹോൾഡറുകളാണ്, ഉദാഹരണത്തിന് `"foundry-local"` അല്ലെങ്കിൽ `"not-required"`.
- റൺടൈമിൽ ഡൈനാമിക് ലോക്കൽ സേവന URL കണ്ടെത്തുക (`manager.urls[0]` Python, JavaScript എന്നിവയിൽ), തുടർന്ന് ചേർക്കുക `/v1` OpenAI ക്ലയന്റിനായി.
- Foundry Local SDK സേവനം ആരംഭിക്കുകയും എൻഡ്‌പോയിന്റ് കണ്ടെത്തുകയും ചെയ്യുന്നു; ഹാർഡ്-കോഡ് ചെയ്ത പോർട്ടുകളേക്കാൾ SDK രീതികൾക്ക് മുൻഗണന നൽകുക.

### Python
- ഉപയോഗിക്കുക `openai` SDK ഉപയോഗിച്ച് `OpenAI(base_url=..., api_key="not-required")`.
- ആരംഭിക്കുക `FoundryLocalManager` ഉപയോഗിച്ച് `Configuration` ൽ നിന്ന് `foundry_local_sdk`, തുടർന്ന് ഉപയോഗിക്കുക `FoundryLocalManager.instance` SDK കൈകാര്യം ചെയ്യുന്ന ലൈഫ്‌സൈക്കിളിനായി.
- സ്ട്രീമിങ്ങിനായി: ഇതിലൂടെ ആവർത്തിക്കുക `stream` ഒബ്ജക്റ്റ് ഉപയോഗിച്ച് `for chunk in stream:`.
- സാമ്പിൾ ഫയലുകളിൽ ടൈപ്പ് അനോട്ടേഷനുകളില്ല (ശിൽപ്പശാലയിലെ പഠിതാക്കൾക്കായി സാമ്പിളുകൾ സംക്ഷിപ്തമായി നിലനിർത്തുക).

### JavaScript
- ES മൊഡ്യൂൾ സിന്റാക്സ്: `import ... from "..."`.
- ഇതുപയോഗിച്ച് മാനേജർ സൃഷ്ടിക്കുക `FoundryLocalManager.create({ appName })`, തുടർന്ന് ഇതിലൂടെ ഒരു മോഡൽ ലഭ്യമാക്കി ലോഡ് ചെയ്യുക `manager.catalog`.
- നേറ്റീവ് ചാറ്റിനായി, ഉപയോഗിക്കുക `ChatSession`, `Request` കൂടാതെ `Item`; ഇതിലൂടെ ഉപയോഗിക്കുക `processStreamingRequest()` ഉപയോഗിച്ച് `for await` സെഷനും മാനേജറും ഡിസ്പോസ് ചെയ്യുക.
- Whisper സാമ്പിൾ ഉപയോഗിക്കുന്നത് `AudioSession` കൂടാതെ `Item.audioFromUri()`; തിരികെ ലഭിച്ച `speechResult` ടെക്സ്റ്റ് പരിശോധിക്കുക.
- OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന HTTP സാമ്പിളുകൾക്കായി, വെബ് സേവനം ആരംഭിച്ച് ഉപയോഗിക്കുക `OpenAI` ഇതിൽ നിന്ന് `"openai"` കണ്ടെത്തിയ URL ഉപയോഗിച്ച്.
- ടോപ്പ്-ലെവൽ `await` എല്ലായിടത്തും ഉപയോഗിക്കുന്നു.

### C#
- Nullable പ്രവർത്തനക്ഷമമാക്കി, implicit usings, .NET 10.
- ഉപയോഗിക്കുക `FoundryLocalManager.CreateAsync()` കൂടാതെ `manager.StartWebServiceAsync()` SDK കൈകാര്യം ചെയ്യുന്ന ലൈഫ്‌സൈക്കിളിനായി.
- സ്ട്രീമിങ്: `CompleteChatStreaming()` ഉപയോഗിച്ച് `foreach (var update in completionUpdates)`.
- പ്രധാന `csharp/Program.cs` ഒരു CLI റൂട്ടറാണ്; ഇത് സ്റ്റാറ്റിക് `RunAsync()` രീതികളിലേക്ക് നിർദ്ദേശിക്കുന്നു.

### ടൂൾ കോൾ ചെയ്യൽ
- ടൂൾ-കോൾ പിന്തുണ മോഡലും വകഭേദവും അനുസരിച്ച് മാറുന്നു; നിലവിലെ കാറ്റലോഗ് മെറ്റാഡാറ്റ പരിശോധിക്കുക.
- ടൂൾ സ്കീമകൾ OpenAI ഫംഗ്ഷൻ-കോൾ JSON ഫോർമാറ്റ് പിന്തുടരുന്നു (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- സംഭാഷണം ഒന്നിലധികം ടേണുകളുള്ള രീതിയാണ് പിന്തുടരുന്നത്: ഉപയോക്താവ് → അസിസ്റ്റന്റ് (tool_calls) → ടൂൾ (ഫലങ്ങൾ) → അസിസ്റ്റന്റ് (അന്തിമ ഉത്തരം).
- ടൂൾ ഫല സന്ദേശങ്ങളിലെ `tool_call_id` മോഡലിന്റെ ടൂൾ കോളിൽ നിന്നുള്ള `id` മായി പൊരുത്തപ്പെടണം.
- സാമ്പിളുകൾ OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന ക്ലയന്റുകളാണ് ഉപയോഗിക്കുന്നത്; C# ഉപയോഗിച്ച് ടൂളുകൾ നിർവചിക്കുന്നു `ChatTool.CreateFunctionTool()`.

### നേറ്റീവ് SDK ക്ലയന്റുകൾ
- JavaScript SDK 2.5.0 നേറ്റീവ് പിന്തുണയ്ക്കുന്നു `ChatSession` കൂടാതെ `AudioSession`. പഴയ നേരിട്ടുള്ള `ChatClient` കൂടാതെ `AudioClient` ഒഴിവാക്കേണ്ടതാണ്; `completeStreamingChat()` ഒരു async iterable തിരികെ നൽകുന്നു.
- JavaScript ടൂൾ-കോൾ സാമ്പിളിൽ OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന HTTP നിലനിർത്തിയിരിക്കുന്നു, കാരണം നേരിട്ടുള്ള `ChatClient` സന്ദേശ പരിശോധന null-content ഉള്ള അസിസ്റ്റന്റ് ടൂൾ കോളുകൾ നിരസിക്കുന്നു.
- നേറ്റീവ് API-കൾ SDK പതിപ്പനുസരിച്ച് മാറുന്നു; ഇൻസ്റ്റാൾ ചെയ്ത പാക്കേജിനായി [നിലവിലെ SDK റഫറൻസിലെ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ഉദാഹരണങ്ങൾ ഉപയോഗിക്കുക.

### റീസണിങ് മോഡലുകൾ
- റീസണിങ് മാർക്കറുകൾ മോഡൽ-നിർദ്ദിഷ്ടമാണ്. അവ പാഴ്സ് ചെയ്യുന്നതിന് മുമ്പ് തിരഞ്ഞെടുത്ത മോഡലിന്റെ ഡോക്യുമെന്റേഷൻ പരിശോധിക്കുക.

## ലാബ് ഗൈഡുകൾ

ലാബ് ഫയലുകൾ ഇവിടെയാണ് `labs/` Markdown ആയി. അവ സ്ഥിരമായ ഒരു ഘടന പിന്തുടരുന്നു:
- ലോഗോ ഹെഡർ ചിത്രം
- ശീർഷകവും ലക്ഷ്യ വിവരണവും
- അവലോകനം, പഠന ലക്ഷ്യങ്ങൾ, മുൻവ്യവസ്ഥകൾ
- ഡയഗ്രാമുകളോടുകൂടിയ ആശയ വിശദീകരണ വിഭാഗങ്ങൾ
- കോഡ് ബ്ലോക്കുകളും പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ടും ഉള്ള നമ്പർ ചെയ്ത അഭ്യാസങ്ങൾ
- സംഗ്രഹ പട്ടിക, പ്രധാന പഠനങ്ങൾ, കൂടുതൽ വായന
- അടുത്ത ഭാഗത്തിലേക്കുള്ള നാവിഗേഷൻ ലിങ്ക്

ലാബ് ഉള്ളടക്കം തിരുത്തുമ്പോൾ:
- നിലവിലുള്ള Markdown ഫോർമാറ്റിങ് ശൈലിയും വിഭാഗ ശ്രേണിയും നിലനിർത്തുക.
- കോഡ് ബ്ലോക്കുകളിൽ ഭാഷ വ്യക്തമാക്കണം (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- ഓപ്പറേറ്റിങ് സിസ്റ്റം അനുസരിച്ച് വ്യത്യാസമുള്ള ഷെൽ കമാൻഡുകൾക്ക് bash, PowerShell വകഭേദങ്ങൾ രണ്ടും നൽകുക.
- ഉപയോഗിക്കുക `> **Note:**`, `> **Tip:**`കൂടാതെ `> **Troubleshooting:**` കാൾഔട്ട് ശൈലികൾ.
- പട്ടികകൾ `| Header | Header |` പൈപ്പ് ഫോർമാറ്റാണ് ഉപയോഗിക്കുന്നത്.

## ബിൽഡ്, ടെസ്റ്റ് കമാൻഡുകൾ

| പ്രവർത്തനം | കമാൻഡ് |
|--------|---------|
| **Python സാമ്പിളുകൾ** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS സാമ്പിളുകൾ** | `cd javascript && npm install && node <script>.mjs` |
| **C# സാമ്പിളുകൾ** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (വെബ്)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (വെബ്)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **ഡയഗ്രാമുകൾ സൃഷ്ടിക്കുക** | `npx mmdc -i <input>.mmd -o <output>.svg` (റൂട്ട് ഡയറക്ടറി ആവശ്യമാണ് `npm install`) |

## ബാഹ്യ ആശ്രിതത്വങ്ങൾ

- **Foundry Local CLI** CLI അഭ്യാസങ്ങൾക്കായി ഉപയോഗിക്കുന്നു (`winget install Microsoft.FoundryLocal` അല്ലെങ്കിൽ `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK-യുടെ ഐച്ഛികമായ **Foundry Local വെബ് സേവനം** ഡൈനാമിക് പോർട്ടിൽ OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന REST API നൽകുന്നു.
- ഒരു സാമ്പിളും പ്രവർത്തിപ്പിക്കാൻ ക്ലൗഡ് സേവനങ്ങളോ API കീകളോ Azure സബ്‌സ്‌ക്രിപ്ഷനുകളോ ആവശ്യമില്ല.
- ഭാഗം 10 (ഇഷ്ടാനുസൃത മോഡലുകൾ) കൂടാതെ ആവശ്യപ്പെടുന്നത് `onnxruntime-genai` Hugging Face-ൽ നിന്ന് മോഡൽ വെയ്റ്റുകൾ ഡൗൺലോഡ് ചെയ്യുന്നു.

## കമ്മിറ്റ് ചെയ്യരുതാത്ത ഫയലുകൾ

ഇത് `.gitignore` ഒഴിവാക്കണം (മിക്കതിനും ഒഴിവാക്കുന്നുണ്ട്):
- `.venv/` — Python വെർച്വൽ എൻവയോൺമെന്റുകൾ
- `node_modules/` — npm ആശ്രിതത്വങ്ങൾ
- `models/` — കംപൈൽ ചെയ്ത ONNX മോഡൽ ഔട്ട്പുട്ട് (— ഭാഗം 10 സൃഷ്ടിക്കുന്ന വലിയ ബൈനറി ഫയലുകൾ)
- `cache_dir/` — Hugging Face മോഡൽ ഡൗൺലോഡ് കാഷെ
- `.olive-cache/` — Microsoft Olive പ്രവർത്തന ഡയറക്ടറി
- `samples/audio/*.wav` — സൃഷ്ടിച്ച ഓഡിയോ സാമ്പിളുകൾ (ഇതുവഴി വീണ്ടും സൃഷ്ടിക്കാവുന്നവ `python samples/audio/generate_samples.py`)
- സാധാരണ Python ബിൽഡ് ആർട്ടിഫാക്ടുകൾ (`__pycache__/`, `*.egg-info/`, `dist/`, മുതലായവ.)

## ലൈസൻസ്

MIT — കാണുക `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->