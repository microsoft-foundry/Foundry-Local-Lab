# కోడింగ్ ఏజెంట్ సూచనలు

ఈ ఫైల్ AI కోడింగ్ ఏజెంట్లకు సందర్భ సమాచారాన్ని అందిస్తుంది (GitHub Copilot, Copilot Workspace, Codex మొదలైనవి) ఈ రిపాజిటరీలో పనిచేస్తున్నప్పుడు.

## ప్రాజెక్ట్ అవలోకనం

ఇది **ప్రయోగాత్మక వర్క్‌షాప్** దీంతో AI అప్లికేషన్‌లను రూపొందించడానికి [Foundry Local](https://foundrylocal.ai) — OpenAI-అనుకూల API ద్వారా పూర్తిగా పరికరంలోనే భాషా మోడళ్లను డౌన్‌లోడ్ చేసి, నిర్వహించి, అందించే తేలికపాటి రన్‌టైమ్. ఈ వర్క్‌షాప్‌లో దశలవారీ ల్యాబ్ మార్గదర్శకాలు మరియు Python, JavaScript, C భాషల్లో అమలు చేయగల కోడ్ నమూనాలు ఉన్నాయి.#.

## రిపాజిటరీ నిర్మాణం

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

## భాష మరియు ఫ్రేమ్‌వర్క్ వివరాలు

### Python
- **స్థానం:** `python/`, `zava-creative-writer-local/src/api/`
- **డిపెండెన్సీలు:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **ప్రధాన ప్యాకేజీలు:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **వర్క్‌షాప్‌కు మద్దతు ఉన్న పరిధి:** Python 3.11–3.14 (Agent Framework కనెక్టర్ అవసరం)
- **అమలు చేయండి:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **స్థానం:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **డిపెండెన్సీలు:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **ప్రధాన ప్యాకేజీలు:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** రెండు JavaScript మానిఫెస్ట్‌లలోనూ `foundry-local-sdk` 2.5.0.
- **మాడ్యూల్ సిస్టమ్:** ES మాడ్యూల్స్ (`.mjs` ఫైళ్లు, `"type": "module"`)
- **కనీస వెర్షన్:** Node.js 22+
- **అమలు చేయండి:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **స్థానం:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **ప్రాజెక్ట్ ఫైళ్లు:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **ప్రధాన ప్యాకేజీలు:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **లక్ష్యం:** .NET 10.0 (షరతులతో కూడిన TFM: `net10.0-windows10.0.26100` Windowsలో, `net10.0` ఇతర చోట్ల)
- **అమలు చేయండి:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## కోడింగ్ సంప్రదాయాలు

### సాధారణం
- అన్ని కోడ్ నమూనాలు **స్వతంత్రంగా పనిచేసే ఒకే-ఫైల్ ఉదాహరణలు** — పంచుకునే యుటిలిటీ లైబ్రరీలు లేదా అబ్స్ట్రాక్షన్‌లు లేవు.
- ప్రతి నమూనా దాని స్వంత డిపెండెన్సీలను ఇన్‌స్టాల్ చేసిన తర్వాత స్వతంత్రంగా అమలవుతుంది.
- API కీలు స్పష్టంగా కల్పిత ప్లేస్‌హోల్డర్‌లుగా ఉంటాయి, ఉదాహరణకు `"foundry-local"` లేదా `"not-required"`.
- రన్‌టైమ్‌లో డైనమిక్ స్థానిక సేవా URLను కనుగొనండి (`manager.urls[0]` Python మరియు JavaScriptలో), ఆపై జోడించండి `/v1` OpenAI క్లయింట్ కోసం.
- Foundry Local SDK సేవ ప్రారంభం మరియు ఎండ్‌పాయింట్ గుర్తింపును నిర్వహిస్తుంది; హార్డ్‌కోడ్ చేసిన పోర్ట్‌ల కంటే SDK పద్ధతులకు ప్రాధాన్యత ఇవ్వండి.

### Python
- ఉపయోగించండి `openai` తో కూడిన SDKను `OpenAI(base_url=..., api_key="not-required")`.
- ప్రారంభించండి `FoundryLocalManager` తో `Configuration` నుంచి `foundry_local_sdk`, ఆపై ఉపయోగించండి `FoundryLocalManager.instance` SDK నిర్వహించే లైఫ్‌సైకిల్ కోసం.
- స్ట్రీమింగ్: దీనిపై పునరావృతం చేయండి `stream` తో ఉన్న ఆబ్జెక్ట్‌ను `for chunk in stream:`.
- నమూనా ఫైళ్లలో టైప్ అనోటేషన్‌లు లేవు (వర్క్‌షాప్ నేర్చుకునేవారి కోసం నమూనాలను సంక్షిప్తంగా ఉంచండి).

### JavaScript
- ES మాడ్యూల్ సింటాక్స్: `import ... from "..."`.
- దీనితో మేనేజర్‌ను సృష్టించండి `FoundryLocalManager.create({ appName })`, ఆపై దీని ద్వారా మోడల్‌ను పొందండి, లోడ్ చేయండి `manager.catalog`.
- నేటివ్ చాట్ కోసం, ఉపయోగించండి `ChatSession`, `Request` మరియు `Item`; దీనిని వినియోగించండి `processStreamingRequest()` తో `for await` మరియు సెషన్, మేనేజర్‌లను డిస్పోజ్ చేయండి.
- Whisper నమూనా ఉపయోగించేది `AudioSession` మరియు `Item.audioFromUri()`; తిరిగి వచ్చిన `speechResult` టెక్స్ట్‌ను పరిశీలించండి.
- OpenAI-అనుకూల HTTP నమూనాల కోసం, వెబ్ సేవను ప్రారంభించి ఉపయోగించండి `OpenAI` నుంచి `"openai"` కనుగొన్న URLతో.
- టాప్-లెవల్ `await` అంతటా ఉపయోగించబడుతుంది.

### C#
- Nullable ప్రారంభించబడింది, implicit usings, .NET 10.
- ఉపయోగించండి `FoundryLocalManager.CreateAsync()` మరియు `manager.StartWebServiceAsync()` SDK నిర్వహించే లైఫ్‌సైకిల్ కోసం.
- స్ట్రీమింగ్: `CompleteChatStreaming()` తో `foreach (var update in completionUpdates)`.
- ప్రధాన `csharp/Program.cs` స్టాటిక్ పద్ధతులకు పంపించే CLI రూటర్ `RunAsync()` పద్ధతులు.

### టూల్ కాలింగ్
- టూల్-కాలింగ్ మద్దతు మోడల్ మరియు వేరియంట్‌ను బట్టి మారుతుంది; ప్రస్తుత కేటలాగ్ మెటాడేటాను తనిఖీ చేయండి.
- టూల్ స్కీమాలు OpenAI ఫంక్షన్-కాలింగ్ JSON ఫార్మాట్‌ను అనుసరిస్తాయి (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- సంభాషణ బహుళ-మలుపుల నమూనాను ఉపయోగిస్తుంది: యూజర్ → అసిస్టెంట్ (tool_calls) → టూల్ (ఫలితాలు) → అసిస్టెంట్ (చివరి సమాధానం).
- టూల్ ఫలిత సందేశాల్లోని `tool_call_id` మోడల్ టూల్ కాల్‌లోని `id` తో సరిపోలాలి.
- నమూనాలు OpenAI-అనుకూల క్లయింట్‌లను ఉపయోగిస్తాయి; C# దీనితో టూల్‌లను నిర్వచిస్తుంది `ChatTool.CreateFunctionTool()`.

### నేటివ్ SDK క్లయింట్లు
- JavaScript SDK 2.5.0 నేటివ్ `ChatSession` మరియు `AudioSession`కు మద్దతు ఇస్తుంది. దాని పాత ప్రత్యక్ష `ChatClient` మరియు `AudioClient` వాడుక నిలిపివేయబడింది; `completeStreamingChat()` ఒక async iterableను అందిస్తుంది.
- JavaScript టూల్-కాలింగ్ నమూనా OpenAI-అనుకూల HTTPనే ఉపయోగిస్తుంది, ఎందుకంటే ప్రత్యక్ష `ChatClient` మెసేజ్ ధ్రువీకరణ null-content అసిస్టెంట్ టూల్ కాల్‌లను తిరస్కరిస్తుంది.
- నేటివ్ APIలు SDK వెర్షన్‌ను బట్టి మారుతాయి; ఇన్‌స్టాల్ చేసిన ప్యాకేజీ కోసం [ప్రస్తుత SDK సూచనలోని](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ఉదాహరణలను ఉపయోగించండి.

### రీజనింగ్ మోడళ్లు
- రీజనింగ్ మార్కర్లు మోడల్-నిర్దిష్టమైనవి. వాటిని పార్స్ చేసే ముందు ఎంచుకున్న మోడల్ డాక్యుమెంటేషన్‌ను తనిఖీ చేయండి.

## ల్యాబ్ మార్గదర్శకాలు

ల్యాబ్ ఫైళ్లు `labs/` లో Markdown రూపంలో ఉన్నాయి. అవి స్థిరమైన నిర్మాణాన్ని అనుసరిస్తాయి:
- లోగో హెడర్ చిత్రం
- శీర్షిక మరియు లక్ష్య కాలౌట్
- అవలోకనం, అభ్యసన లక్ష్యాలు, ముందస్తు అవసరాలు
- రేఖాచిత్రాలతో కూడిన భావన వివరణ విభాగాలు
- కోడ్ బ్లాక్‌లు మరియు ఆశించిన అవుట్‌పుట్‌తో కూడిన సంఖ్యా క్రమంలోని వ్యాయామాలు
- సారాంశ పట్టిక, ముఖ్యాంశాలు, తదుపరి పఠనం
- తదుపరి భాగానికి నావిగేషన్ లింక్

ల్యాబ్ కంటెంట్‌ను సవరించేటప్పుడు:
- ప్రస్తుత Markdown ఫార్మాటింగ్ శైలి మరియు విభాగాల క్రమాన్ని కొనసాగించండి.
- కోడ్ బ్లాక్‌లలో భాషను తప్పనిసరిగా పేర్కొనాలి (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- ఆపరేటింగ్ సిస్టమ్‌ను బట్టి మారే షెల్ కమాండ్‌లకు bash మరియు PowerShell రెండింటి రూపాలను అందించండి.
- ఉపయోగించండి `> **Note:**`, `> **Tip:**`, మరియు `> **Troubleshooting:**` కాలౌట్ శైలులు.
- పట్టికలు `| Header | Header |` పైప్ ఫార్మాట్‌ను ఉపయోగిస్తాయి.

## బిల్డ్ మరియు పరీక్ష కమాండ్‌లు

| చర్య | కమాండ్ |
|--------|---------|
| **Python నమూనాలు** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS నమూనాలు** | `cd javascript && npm install && node <script>.mjs` |
| **C# నమూనాలు** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (వెబ్)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (వెబ్)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **రేఖాచిత్రాలను రూపొందించండి** | `npx mmdc -i <input>.mmd -o <output>.svg` (రూట్ అవసరం `npm install`) |

## బాహ్య డిపెండెన్సీలు

- **Foundry Local CLI** CLI వ్యాయామాల కోసం ఉపయోగించబడుతుంది (`winget install Microsoft.FoundryLocal` లేదా `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK యొక్క ఐచ్ఛిక **Foundry Local వెబ్ సేవ** డైనమిక్ పోర్ట్‌లో OpenAI-అనుకూల REST APIను అందిస్తుంది.
- ఏ నమూనానైనా అమలు చేయడానికి క్లౌడ్ సేవలు, API కీలు లేదా Azure సబ్‌స్క్రిప్షన్‌లు అవసరం లేదు.
- భాగం 10 (అనుకూల మోడళ్లు) అదనంగా అవసరం `onnxruntime-genai` మరియు Hugging Face నుంచి మోడల్ వెయిట్‌లను డౌన్‌లోడ్ చేస్తుంది.

## కమిట్ చేయకూడని ఫైళ్లు

ఇది `.gitignore` మినహాయించాలి (మరియు చాలా వాటికి అలాగే చేస్తుంది):
- `.venv/` — Python వర్చువల్ ఎన్విరాన్‌మెంట్‌లు
- `node_modules/` — npm డిపెండెన్సీలు
- `models/` — కంపైల్ చేసిన ONNX మోడల్ అవుట్‌పుట్ (పెద్ద బైనరీ ఫైళ్లు, భాగం 10 ద్వారా రూపొందించబడతాయి)
- `cache_dir/` — Hugging Face మోడల్ డౌన్‌లోడ్ కాష్
- `.olive-cache/` — Microsoft Olive పని డైరెక్టరీ
- `samples/audio/*.wav` — రూపొందించిన ఆడియో నమూనాలు (దీనితో మళ్లీ రూపొందించబడతాయి `python samples/audio/generate_samples.py`)
- ప్రామాణిక Python బిల్డ్ ఆర్టిఫాక్ట్‌లు (`__pycache__/`, `*.egg-info/`, `dist/`, మొదలైనవి.)

## లైసెన్స్

MIT — చూడండి `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->