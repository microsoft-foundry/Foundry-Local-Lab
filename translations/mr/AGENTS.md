# कोडिंग एजंटसाठी सूचना

ही फाइल AI कोडिंग एजंटना संदर्भ देते (GitHub Copilot, Copilot Workspace, Codex इत्यादी) या रिपॉझिटरीमध्ये काम करताना.

## प्रकल्पाचा आढावा

हा **प्रत्यक्ष सरावावर आधारित वर्कशॉप** AI अनुप्रयोग तयार करण्यासाठी आहे, ज्यात [Foundry Local](https://foundrylocal.ai) — हे हलके रनटाइम भाषा मॉडेल्स पूर्णपणे डिव्हाइसवर डाउनलोड करते, व्यवस्थापित करते आणि OpenAI-सुसंगत API द्वारे उपलब्ध करून देते. या वर्कशॉपमध्ये Python, JavaScript आणि C मधील टप्प्याटप्प्याने प्रयोग मार्गदर्शिका आणि चालवता येणारे कोड नमुने समाविष्ट आहेत.#.

## रिपॉझिटरीची रचना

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

## भाषा आणि फ्रेमवर्कची माहिती

### Python
- **स्थान:** `python/`, `zava-creative-writer-local/src/api/`
- **अवलंबित्वे:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **महत्त्वाची पॅकेजेस:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **समर्थित वर्कशॉप आवृत्ती-व्याप्ती:** Python 3.11–3.14 (Agent Framework कनेक्टरची आवश्यकता)
- **चालवा:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **स्थान:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **अवलंबित्वे:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **महत्त्वाची पॅकेजेस:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** दोन्ही JavaScript मॅनिफेस्टमध्ये आवृत्ती निश्चित केली आहे `foundry-local-sdk` 2.5.0.
- **मॉड्यूल प्रणाली:** ES मॉड्यूल्स (`.mjs` फाइल्स, `"type": "module"`)
- **किमान आवृत्ती:** Node.js 22+
- **चालवा:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **स्थान:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **प्रकल्प फाइल्स:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **महत्त्वाची पॅकेजेस:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **लक्ष्य:** .NET 10.0 (सशर्त TFM: `net10.0-windows10.0.26100` Windows वर, `net10.0` इतरत्र)
- **चालवा:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## कोडिंग परंपरा

### सामान्य
- सर्व कोड नमुने **स्वयंपूर्ण, एकाच फाइलमधील उदाहरणे आहेत** — सामायिक युटिलिटी लायब्ररी किंवा अमूर्त रचना नाहीत.
- स्वतःची अवलंबित्वे स्थापित केल्यानंतर प्रत्येक नमुना स्वतंत्रपणे चालतो.
- API की स्पष्टपणे बनावट प्लेसहोल्डर आहेत, उदाहरणार्थ `"foundry-local"` किंवा `"not-required"`.
- डायनॅमिक स्थानिक सेवा URL रनटाइमवेळी शोधा (`manager.urls[0]` Python आणि JavaScript मध्ये), आणि त्यानंतर जोडा `/v1` OpenAI क्लायंटसाठी.
- Foundry Local SDK सेवा सुरू करणे आणि एंडपॉइंट शोधणे हाताळते; हार्ड-कोड केलेल्या पोर्टऐवजी SDK पद्धती वापरण्यास प्राधान्य द्या.

### Python
- वापरा `openai` SDK सोबत `OpenAI(base_url=..., api_key="not-required")`.
- आरंभ करा `FoundryLocalManager` यासह `Configuration` यामधून `foundry_local_sdk`, त्यानंतर वापरा `FoundryLocalManager.instance` SDK-व्यवस्थापित जीवनचक्रासाठी.
- स्ट्रीमिंग: यावर पुनरावृत्ती करा `stream` ऑब्जेक्ट, ज्यामध्ये `for chunk in stream:`.
- नमुना फाइल्समध्ये प्रकारविषयक टिपणे नाहीत (वर्कशॉपमधील शिकणाऱ्यांसाठी नमुने संक्षिप्त ठेवतात).

### JavaScript
- ES मॉड्यूल सिंटॅक्स: `import ... from "..."`.
- याच्या मदतीने मॅनेजर तयार करा `FoundryLocalManager.create({ appName })`, त्यानंतर मॉडेल मिळवा आणि लोड करा `manager.catalog`.
- नेटिव्ह चॅटसाठी वापरा `ChatSession`, `Request` आणि `Item`; वापरा `processStreamingRequest()` यासह `for await` आणि सत्र व मॅनेजर बंद करा.
- Whisper नमुना वापरतो `AudioSession` आणि `Item.audioFromUri()`; परत आलेले तपासा `speechResult` मजकूर.
- OpenAI-सुसंगत HTTP नमुन्यांसाठी, वेब सेवा सुरू करा आणि वापरा `OpenAI` यामधून `"openai"` शोधलेल्या URL सह.
- टॉप-लेव्हल `await` सर्वत्र वापरले आहे.

### C#
- Nullable सक्षम, implicit usings, .NET 10.
- वापरा `FoundryLocalManager.CreateAsync()` आणि `manager.StartWebServiceAsync()` SDK-व्यवस्थापित जीवनचक्रासाठी.
- स्ट्रीमिंग: `CompleteChatStreaming()` यासह `foreach (var update in completionUpdates)`.
- मुख्य `csharp/Program.cs` ही CLI राउटर असून ती स्थिर `RunAsync()` पद्धतींकडे विनंती पाठवते.

### टूल कॉलिंग
- टूल-कॉलिंगचा आधार मॉडेल आणि त्याच्या प्रकारानुसार बदलतो; सध्याचा कॅटलॉग मेटाडेटा तपासा.
- टूल स्कीमा OpenAI फंक्शन-कॉलिंग JSON स्वरूपाचे अनुसरण करतात (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- संभाषणात अनेक टप्प्यांची पद्धत वापरली आहे: वापरकर्ता → सहाय्यक (tool_calls) → टूल (निकाल) → सहाय्यक (अंतिम उत्तर).
- मधील `tool_call_id` टूल निकाल संदेशांमध्ये मॉडेलच्या टूल कॉलमधील `id` शी जुळले पाहिजे.
- नमुने OpenAI-सुसंगत क्लायंट वापरतात; C# याच्या मदतीने टूल्स परिभाषित करते `ChatTool.CreateFunctionTool()`.

### नेटिव्ह SDK क्लायंट्स
- JavaScript SDK 2.5.0 नेटिव्हला समर्थन देते `ChatSession` आणि `AudioSession`. त्याचे जुने थेट `ChatClient` आणि `AudioClient` अप्रचलित आहेत; `completeStreamingChat()` असिंक्रोनस इटरेबल परत करते.
- JavaScript मधील टूल-कॉलिंग नमुन्यात OpenAI-सुसंगत HTTP कायम ठेवले आहे, कारण थेट `ChatClient` संदेश प्रमाणीकरण null-content असलेले assistant tool calls नाकारते.
- नेटिव्ह API आवृत्तीनुसार बदलतात; वापरलेल्या पॅकेजसाठी [सध्याच्या SDK संदर्भातील](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) उदाहरणे वापरा.

### रीझनिंग मॉडेल्स
- रीझनिंग मार्कर मॉडेलनुसार बदलतात. त्यांचे विश्लेषण करण्यापूर्वी निवडलेल्या मॉडेलचे दस्तऐवजीकरण तपासा.

## प्रयोग मार्गदर्शिका

प्रयोग फाइल्स येथे आहेत `labs/` Markdown स्वरूपात. त्यांची रचना सुसंगत आहे:
- लोगोचे शीर्षलेख चित्र
- शीर्षक आणि उद्दिष्टाची ठळक सूचना
- आढावा, शिकण्याची उद्दिष्टे, पूर्वतयारी
- आकृत्यांसह संकल्पनांचे स्पष्टीकरण देणारे विभाग
- कोड ब्लॉक्स आणि अपेक्षित आउटपुटसह क्रमांकित सराव
- सारांश तक्ता, महत्त्वाचे मुद्दे, पुढील वाचन
- पुढील भागाकडे जाणारी नेव्हिगेशन लिंक

प्रयोगातील मजकूर संपादित करताना:
- सध्याची Markdown स्वरूपनशैली आणि विभागांची श्रेणी कायम ठेवा.
- कोड ब्लॉक्समध्ये भाषा नमूद करणे आवश्यक आहे (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- ऑपरेटिंग सिस्टम महत्त्वाची असल्यास शेल कमांडसाठी bash आणि PowerShell या दोन्ही आवृत्त्या द्या.
- वापरा `> **Note:**`, `> **Tip:**`, आणि `> **Troubleshooting:**` सूचना-शैली.
- तक्त्यांमध्ये वापरा `| Header | Header |` पाइप स्वरूप.

## बिल्ड आणि चाचणी कमांड्स

| कृती | कमांड |
|--------|---------|
| **Python नमुने** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS नमुने** | `cd javascript && npm install && node <script>.mjs` |
| **C# नमुने** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (वेब)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (वेब)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **आकृत्या तयार करा** | `npx mmdc -i <input>.mmd -o <output>.svg` (रूट आवश्यक आहे `npm install`) |

## बाह्य अवलंबित्वे

- **Foundry Local CLI** CLI सरावांसाठी वापरले जाते (`winget install Microsoft.FoundryLocal` किंवा `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK ची पर्यायी **Foundry Local वेब सेवा** डायनॅमिक पोर्टवर OpenAI-सुसंगत REST API उपलब्ध करते.
- कोणताही नमुना चालवण्यासाठी क्लाउड सेवा, API की किंवा Azure सदस्यत्वाची आवश्यकता नाही.
- भाग 10 (सानुकूल मॉडेल्स) यासाठी अतिरिक्तपणे आवश्यक आहे `onnxruntime-genai` आणि Hugging Face वरून मॉडेलचे वेट्स डाउनलोड करते.

## कमिट करू नयेत अशा फाइल्स

या `.gitignore` मध्ये वगळल्या पाहिजेत (आणि बहुतेकांसाठी तसे केले आहे):
- `.venv/` — Python व्हर्च्युअल एन्व्हायर्नमेंट्स
- `node_modules/` — npm अवलंबित्वे
- `models/` — संकलित ONNX मॉडेल आउटपुट (मोठ्या बायनरी फाइल्स, भाग 10 मध्ये तयार केलेल्या)
- `cache_dir/` — Hugging Face मॉडेल डाउनलोड कॅशे
- `.olive-cache/` — Microsoft Olive कार्यरत निर्देशिका
- `samples/audio/*.wav` — तयार केलेले ऑडिओ नमुने (पुन्हा तयार केलेले `python samples/audio/generate_samples.py`)
- Python बिल्डची मानक आर्टिफॅक्ट्स (`__pycache__/`, `*.egg-info/`, `dist/`, इत्यादी.)

## परवाना

MIT — येथे पहा `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->