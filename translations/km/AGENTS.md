# សេចក្តីណែនាំសម្រាប់ភ្នាក់ងារសរសេរកូដ

ឯកសារនេះផ្តល់បរិបទសម្រាប់ភ្នាក់ងារសរសេរកូដ AI (GitHub Copilot, Copilot Workspace, Codex ជាដើម) ដែលធ្វើការនៅក្នុងឃ្លាំងកូដនេះ។

## ទិដ្ឋភាពទូទៅនៃគម្រោង

នេះគឺជា **សិក្ខាសាលាអនុវត្តផ្ទាល់** សម្រាប់បង្កើតកម្មវិធី AI ដោយប្រើ [Foundry Local](https://foundrylocal.ai) — ជា runtime ទម្ងន់ស្រាលដែលទាញយក គ្រប់គ្រង និងផ្តល់សេវាម៉ូដែលភាសាទាំងស្រុងនៅលើឧបករណ៍ តាមរយៈ API ដែលឆបគ្នាជាមួយ OpenAI។ សិក្ខាសាលានេះមានសៀវភៅណែនាំអនុវត្តជាជំហានៗ និងគំរូកូដដែលអាចដំណើរការបាន ក្នុង Python, JavaScript និង C#.

## រចនាសម្ព័ន្ធឃ្លាំងកូដ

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

## ព័ត៌មានលម្អិតអំពីភាសា និង Framework

### Python
- **ទីតាំង:** `python/`, `zava-creative-writer-local/src/api/`
- **ភាពអាស្រ័យ:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **កញ្ចប់សំខាន់ៗ:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **ជួរកំណែដែលសិក្ខាសាលាគាំទ្រ:** Python 3.11–3.14 (តម្រូវការរបស់ connector សម្រាប់ Agent Framework)
- **ដំណើរការ:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **ទីតាំង:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **ភាពអាស្រ័យ:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **កញ្ចប់សំខាន់ៗ:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** manifest ទាំងពីររបស់ JavaScript កំណត់កំណែ `foundry-local-sdk` 2.5.0.
- **ប្រព័ន្ធ Module:** ES modules (`.mjs` ឯកសារ `"type": "module"`)
- **កំណែអប្បបរមា:** Node.js 22+
- **ដំណើរការ:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **ទីតាំង:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **ឯកសារគម្រោង:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **កញ្ចប់សំខាន់ៗ:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **គោលដៅ:** .NET 10.0 (TFM តាមលក្ខខណ្ឌ៖ `net10.0-windows10.0.26100` នៅលើ Windows, `net10.0` នៅកន្លែងផ្សេងទៀត)
- **ដំណើរការ:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## អនុសញ្ញាសរសេរកូដ

### ទូទៅ
- គំរូកូដទាំងអស់គឺជា **ឧទាហរណ៍ឯកសារតែមួយដែលអាចដំណើរការដោយខ្លួនឯងបាន** — មិនប្រើបណ្ណាល័យឧបករណ៍ប្រើប្រាស់រួម ឬ abstraction ទេ។
- គំរូនីមួយៗអាចដំណើរការដោយឯករាជ្យ បន្ទាប់ពីដំឡើងភាពអាស្រ័យរបស់វាផ្ទាល់។
- សោ API ជាតម្លៃជំនួសក្លែងក្លាយដែលបង្ហាញច្បាស់ ដូចជា `"foundry-local"` ឬ `"not-required"`.
- ស្វែងរក URL សេវាកម្មមូលដ្ឋានដែលប្រែប្រួល នៅពេលដំណើរការ (`manager.urls[0]` ក្នុង Python និង JavaScript)បន្ទាប់មកបន្ថែម `/v1` សម្រាប់ OpenAI client។
- Foundry Local SDK គ្រប់គ្រងការចាប់ផ្ដើមសេវាកម្ម និងការស្វែងរក endpoint; គួរប្រើលំនាំរបស់ SDK ជំនួសឱ្យការកំណត់ port ជាក់លាក់។

### Python
- ប្រើ `openai` SDK ជាមួយ `OpenAI(base_url=..., api_key="not-required")`.
- ចាប់ផ្ដើម `FoundryLocalManager` ដោយប្រើ `Configuration` ពី `foundry_local_sdk`បន្ទាប់មកប្រើ `FoundryLocalManager.instance` សម្រាប់វដ្តជីវិតដែលគ្រប់គ្រងដោយ SDK។
- ការផ្សាយបន្តផ្ទាល់៖ ធ្វើការវិលតាម `stream` វត្ថុជាមួយ `for chunk in stream:`.
- មិនមានការកំណត់ប្រភេទក្នុងឯកសារគំរូទេ (ដើម្បីរក្សាឱ្យគំរូមានភាពសាមញ្ញសម្រាប់អ្នករៀនក្នុងសិក្ខាសាលា).

### JavaScript
- វាក្យសម្ព័ន្ធ ES module៖ `import ... from "..."`.
- បង្កើត manager ដោយប្រើ `FoundryLocalManager.create({ appName })`បន្ទាប់មកទាញយក និងផ្ទុកម៉ូដែលតាមរយៈ `manager.catalog`.
- សម្រាប់ការជជែក native ប្រើ `ChatSession`, `Request` និង `Item`; ប្រើប្រាស់ `processStreamingRequest()` ជាមួយ `for await` ហើយបិទ session និង manager។
- គំរូ Whisper ប្រើ `AudioSession` និង `Item.audioFromUri()`; ពិនិត្យមើល `speechResult` អត្ថបទដែលបានត្រឡប់មកវិញ។
- សម្រាប់គំរូ HTTP ដែលឆបគ្នាជាមួយ OpenAI ចាប់ផ្ដើម web service ហើយប្រើ `OpenAI` ពី `"openai"` ជាមួយ URL ដែលបានរកឃើញ។
- កម្រិតកំពូល `await` ត្រូវបានប្រើនៅគ្រប់ទីកន្លែង។

### C#
- បានបើក Nullable, implicit usings, .NET 10។
- ប្រើ `FoundryLocalManager.CreateAsync()` និង `manager.StartWebServiceAsync()` សម្រាប់វដ្តជីវិតដែលគ្រប់គ្រងដោយ SDK។
- ការផ្សាយបន្តផ្ទាល់៖ `CompleteChatStreaming()` ជាមួយ `foreach (var update in completionUpdates)`.
- មេ `csharp/Program.cs` ជា CLI router ដែលបញ្ជូនទៅកាន់ `RunAsync()` method ឋិតិវន្ត។

### ការហៅឧបករណ៍
- ការគាំទ្រការហៅឧបករណ៍ខុសគ្នាទៅតាមម៉ូដែល និង variant; សូមពិនិត្យ metadata ក្នុងកាតាឡុកបច្ចុប្បន្ន។
- schema ឧបករណ៍ប្រើទម្រង់ JSON សម្រាប់ការហៅ function របស់ OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- ការសន្ទនាប្រើលំនាំច្រើនវេន៖ user → assistant (tool_calls) → tool (លទ្ធផល) → assistant (ចម្លើយចុងក្រោយ).
- តម្លៃ `tool_call_id` ក្នុងសារលទ្ធផលរបស់ឧបករណ៍ ត្រូវតែផ្គូផ្គងនឹងតម្លៃ `id` ពីការហៅឧបករណ៍របស់ម៉ូដែល។
- គំរូទាំងនេះប្រើ client ដែលឆបគ្នាជាមួយ OpenAI; C# កំណត់ឧបករណ៍ដោយប្រើ `ChatTool.CreateFunctionTool()`.

### Native SDK Clients
- JavaScript SDK 2.5.0 គាំទ្រ native `ChatSession` និង `AudioSession`។ ការប្រើប្រាស់ដោយផ្ទាល់បែបចាស់របស់វា `ChatClient` និង `AudioClient` ត្រូវបានលែងគាំទ្រ; `completeStreamingChat()` ត្រឡប់មកវិញជា async iterable។
- គំរូហៅឧបករណ៍របស់ JavaScript នៅតែប្រើ HTTP ដែលឆបគ្នាជាមួយ OpenAI ព្រោះការប្រើដោយផ្ទាល់ `ChatClient` ការផ្ទៀងផ្ទាត់សារបដិសេធការហៅឧបករណ៍របស់ assistant ដែលមាន null-content។
- API native ខុសគ្នាតាមកំណែ SDK; ប្រើឧទាហរណ៍ពី [ឯកសារយោង SDK បច្ចុប្បន្ន](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) សម្រាប់កញ្ចប់ដែលបានដំឡើង។

### ម៉ូដែលសន្និដ្ឋាន
- សញ្ញាសម្គាល់សន្និដ្ឋានមានលក្ខណៈជាក់លាក់តាមម៉ូដែល។ សូមពិនិត្យឯកសាររបស់ម៉ូដែលដែលបានជ្រើស មុនពេលញែកវា។

## សៀវភៅណែនាំមន្ទីរពិសោធន៍

ឯកសារមន្ទីរពិសោធន៍ស្ថិតនៅក្នុង `labs/` ជាទម្រង់ Markdown។ ឯកសារទាំងនេះមានរចនាសម្ព័ន្ធស្របគ្នា៖
- រូបភាពក្បាលដែលមានឡូហ្គោ
- ចំណងជើង និងប្រអប់បង្ហាញគោលដៅ
- ទិដ្ឋភាពទូទៅ គោលបំណងសិក្សា និងតម្រូវការជាមុន
- ផ្នែកពន្យល់អំពីគោលគំនិតដែលមានដ្យាក្រាម
- លំហាត់មានលេខរៀង ជាមួយប្លុកកូដ និងលទ្ធផលរំពឹងទុក
- តារាងសង្ខេប ចំណុចសំខាន់ៗដែលបានរៀន និងការអានបន្ថែម
- តំណរុករកទៅផ្នែកបន្ទាប់

ពេលកែសម្រួលខ្លឹមសារមន្ទីរពិសោធន៍៖
- រក្សាទម្រង់ Markdown និងឋានានុក្រមផ្នែកដែលមានស្រាប់។
- ប្លុកកូដត្រូវបញ្ជាក់ភាសា (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- ផ្តល់ជម្រើសទាំង bash និង PowerShell សម្រាប់ពាក្យបញ្ជា shell នៅពេលប្រព័ន្ធប្រតិបត្តិការមានសារៈសំខាន់។
- ប្រើ `> **Note:**`, `> **Tip:**`និង `> **Troubleshooting:**` រចនាប័ទ្មប្រអប់ហៅចំណាប់អារម្មណ៍។
- តារាងប្រើទម្រង់ `| Header | Header |` បំពង់។

## ពាក្យបញ្ជា Build និង Test

| សកម្មភាព | ពាក្យបញ្ជា |
|--------|---------|
| **គំរូ Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **គំរូ JS** | `cd javascript && npm install && node <script>.mjs` |
| **គំរូ C# គំរូ** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **បង្កើតដ្យាក្រាម** | `npx mmdc -i <input>.mmd -o <output>.svg` (ត្រូវការសិទ្ធិ root `npm install`) |

## ភាពអាស្រ័យខាងក្រៅ

- **Foundry Local CLI** ត្រូវបានប្រើសម្រាប់លំហាត់ CLI (`winget install Microsoft.FoundryLocal` ឬ `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- ស្រេចចិត្តរបស់ SDK **សេវាកម្មបណ្ដាញ Foundry Local** ផ្តល់ REST API ដែលឆបគ្នាជាមួយ OpenAI លើ port ដែលប្រែប្រួល។
- មិនចាំបាច់ប្រើសេវាកម្ម cloud, សោ API ឬការជាវ Azure ដើម្បីដំណើរការគំរូណាមួយទេ។
- ផ្នែកទី 10 (ម៉ូដែលផ្ទាល់ខ្លួន) ក៏ត្រូវការ `onnxruntime-genai` ហើយទាញយកទម្ងន់ម៉ូដែលពី Hugging Face។

## ឯកសារដែលមិនគួរដាក់បញ្ចូលក្នុង commit

ឯកសារ `.gitignore` គួរតែមិនរាប់បញ្ចូល (ហើយភាគច្រើនក៏ធ្វើដូច្នេះដែរ):
- `.venv/` — បរិស្ថាននិម្មិត Python
- `node_modules/` — ភាពអាស្រ័យ npm
- `models/` — លទ្ធផលម៉ូដែល ONNX ដែលបានចងក្រង (— ឯកសារគោលពីរធំៗដែលបង្កើតដោយផ្នែកទី 10)
- `cache_dir/` — ឃ្លាំងសម្ងាត់ទាញយកម៉ូដែល Hugging Face
- `.olive-cache/` — ថតការងាររបស់ Microsoft Olive
- `samples/audio/*.wav` — គំរូសំឡេងដែលបានបង្កើត (អាចបង្កើតឡើងវិញតាមរយៈ `python samples/audio/generate_samples.py`)
- សំណល់នៃការបង្កើត Python ស្តង់ដារ (`__pycache__/`, `*.egg-info/`, `dist/`ជាដើម។)

## អាជ្ញាបណ្ណ

MIT — មើល `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->