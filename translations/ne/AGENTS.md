# कोडिङ एजेन्टका निर्देशनहरू

यस फाइलले AI कोडिङ एजेन्टहरूका लागि सन्दर्भ प्रदान गर्छ (GitHub Copilot, Copilot Workspace, Codex आदि) यस रिपोजिटरीमा काम गर्दा।

## परियोजनाको अवलोकन

यो **व्यावहारिक कार्यशाला** यसमा AI अनुप्रयोगहरू निर्माण गर्ने [Foundry Local](https://foundrylocal.ai) — OpenAI-सँग मिल्दो API मार्फत भाषा मोडेलहरू पूर्ण रूपमा उपकरणमै डाउनलोड गर्ने, व्यवस्थापन गर्ने र उपलब्ध गराउने हलुका रनटाइम। कार्यशालामा Python, JavaScript र C मा चरणबद्ध प्रयोगशाला मार्गदर्शिकाहरू र चलाउन मिल्ने कोड नमुनाहरू समावेश छन्।#.

## रिपोजिटरीको संरचना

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

## भाषा र फ्रेमवर्कका विवरण

### Python
- **स्थान:** `python/`, `zava-creative-writer-local/src/api/`
- **निर्भरताहरू:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **मुख्य प्याकेजहरू:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **कार्यशालाले समर्थन गर्ने दायरा:** Python 3.11–3.14 (Agent Framework कनेक्टरको आवश्यकता)
- **चलाउने तरिका:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **स्थान:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **निर्भरताहरू:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **मुख्य प्याकेजहरू:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** दुवै JavaScript मेनिफेस्टले यो संस्करण तोकेका छन् `foundry-local-sdk` 2.5.0.
- **मोड्युल प्रणाली:** ES मोड्युलहरू (`.mjs` फाइलहरू `"type": "module"`)
- **न्यूनतम संस्करण:** Node.js 22+
- **चलाउने तरिका:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **स्थान:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **परियोजना फाइलहरू:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **मुख्य प्याकेजहरू:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **लक्ष्य:** .NET 10.0 (ससर्त TFM: `net10.0-windows10.0.26100` Windows मा `net10.0` अन्यत्र)
- **चलाउने तरिका:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## कोडिङसम्बन्धी परिपाटीहरू

### सामान्य
- सबै कोड नमुनाहरू **आफैँमा पूर्ण, एकल-फाइलका उदाहरणहरू हुन्** — साझा उपयोगिता लाइब्रेरी वा अमूर्तीकरण छैनन्।
- आफ्नै निर्भरताहरू स्थापना गरेपछि प्रत्येक नमुना स्वतन्त्र रूपमा चल्छ।
- API कुञ्जीहरू स्पष्ट रूपमा नक्कली प्लेसहोल्डर हुन्, जस्तै `"foundry-local"` वा `"not-required"`.
- गतिशील स्थानीय सेवा URL रनटाइममै पत्ता लगाउनुहोस् (`manager.urls[0]` Python र JavaScript मा)त्यसपछि OpenAI क्लाइन्टका लागि `/v1` थप्नुहोस्।
- Foundry Local SDK ले सेवा सुरु गर्ने र एन्डपोइन्ट पत्ता लगाउने काम गर्छ; हार्ड-कोड गरिएका पोर्टभन्दा SDK का ढाँचाहरूलाई प्राथमिकता दिनुहोस्।

### Python
- प्रयोग गर्नुहोस् `openai` सँगको SDK `OpenAI(base_url=..., api_key="not-required")`.
- सुरु गर्नुहोस् `FoundryLocalManager` प्रयोग गरेर `Configuration` बाट `foundry_local_sdk`त्यसपछि SDK-व्यवस्थित जीवनचक्रका लागि `FoundryLocalManager.instance` प्रयोग गर्नुहोस्।
- स्ट्रिमिङ: `stream` वस्तुमा `for chunk in stream:`.
- नमुना फाइलहरूमा प्रकार एनोटेसनहरू छैनन् (कार्यशालाका सहभागीहरूका लागि नमुनाहरू संक्षिप्त राख्नुहोस्).

### JavaScript
- ES मोड्युल सिन्ट्याक्स: `import ... from "..."`.
- यो प्रयोग गरेर म्यानेजर सिर्जना गर्नुहोस् `FoundryLocalManager.create({ appName })`त्यसपछि मार्फत मोडेल प्राप्त गरी लोड गर्नुहोस् `manager.catalog`.
- नेटिभ च्याटका लागि, प्रयोग गर्नुहोस् `ChatSession`, `Request` र `Item`; यसलाई प्रयोग गर्नुहोस् `processStreamingRequest()` सँग `for await` र सत्र तथा म्यानेजर बन्द गर्नुहोस्।
- Whisper नमुनाले प्रयोग गर्छ `AudioSession` र `Item.audioFromUri()`; फर्काइएको `speechResult` पाठ जाँच्नुहोस्।
- OpenAI-सँग मिल्दो HTTP नमुनाहरूका लागि, वेब सेवा सुरु गर्नुहोस् र प्रयोग गर्नुहोस् `OpenAI` बाट `"openai"` पत्ता लागेको URL सँग।
- शीर्ष-स्तरको `await` सबैतिर प्रयोग गरिएको छ।

### C#
- Nullable सक्षम गरिएको छ, implicit usings र .NET 10।
- प्रयोग गर्नुहोस् `FoundryLocalManager.CreateAsync()` र `manager.StartWebServiceAsync()` SDK-व्यवस्थित जीवनचक्रका लागि।
- स्ट्रिमिङ: `CompleteChatStreaming()` सँग `foreach (var update in completionUpdates)`.
- मुख्य `csharp/Program.cs` स्थिर `RunAsync()` विधिहरूमा पठाउने CLI राउटर हो।

### टुल कलिङ
- टुल कलिङको समर्थन मोडेल र भेरियन्टअनुसार फरक हुन्छ; हालको क्याटलग मेटाडेटा जाँच्नुहोस्।
- टुल स्किमाले OpenAI function-calling JSON ढाँचा अपनाउँछन् (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- संवादले बहु-चरण ढाँचा अपनाउँछ: प्रयोगकर्ता → सहायक (tool_calls) → टुल (नतिजाहरू) → सहायक (अन्तिम जवाफ).
- टुल नतिजा सन्देशहरूमा भएको `tool_call_id` मोडेलको टुल कलमा भएको `id` सँग मेल खानुपर्छ।
- नमुनाहरूले OpenAI-सँग मिल्ने क्लाइन्टहरू प्रयोग गर्छन्; C# ले यसरी टुलहरू परिभाषित गर्छ `ChatTool.CreateFunctionTool()`.

### नेटिभ SDK क्लाइन्टहरू
- JavaScript SDK 2.5.0 ले नेटिभलाई समर्थन गर्छ `ChatSession` र `AudioSession`। यसको पुरानो प्रत्यक्ष `ChatClient` र `AudioClient` बहिष्कृत गरिएका छन्; `completeStreamingChat()` ले async iterable फर्काउँछ।
- JavaScript को टुल कलिङ नमुनाले OpenAI-सँग मिल्ने HTTP प्रयोग गर्छ, किनकि प्रत्यक्ष `ChatClient` सन्देश प्रमाणीकरणले null-content भएका सहायक टुल कलहरू अस्वीकार गर्छ।
- नेटिभ API हरू SDK संस्करणअनुसार फरक हुन्छन्; [हालको SDK सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) मा भएको स्थापित प्याकेजका उदाहरणहरू प्रयोग गर्नुहोस्।

### तर्क गर्ने मोडेलहरू
- तर्कका मार्करहरू मोडेलअनुसार फरक हुन्छन्। तिनलाई पार्स गर्नुअघि छानिएको मोडेलको दस्तावेज जाँच्नुहोस्।

## प्रयोगशाला मार्गदर्शिकाहरू

प्रयोगशाला फाइलहरू `labs/` मा Markdown का रूपमा छन्। तिनको संरचना एकरूप छ:
- लोगो भएको हेडर छवि
- शीर्षक र लक्ष्य बताउने कलआउट
- अवलोकन, सिकाइका उद्देश्यहरू, पूर्वापेक्षाहरू
- चित्रसहितका अवधारणा व्याख्या खण्डहरू
- कोड ब्लक र अपेक्षित नतिजासहितका क्रमाङ्कित अभ्यासहरू
- सारांश तालिका, मुख्य निष्कर्षहरू, थप अध्ययन
- अर्को भागमा जाने नेभिगेसन लिङ्क

प्रयोगशाला सामग्री सम्पादन गर्दा:
- अवस्थित Markdown ढाँचा शैली र खण्डहरूको पदानुक्रम कायम राख्नुहोस्।
- कोड ब्लकमा भाषा निर्दिष्ट गर्नुपर्छ (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- अपरेटिङ सिस्टमअनुसार फरक पर्ने शेल आदेशहरूका लागि bash र PowerShell दुवै संस्करण दिनुहोस्।
- प्रयोग गर्नुहोस् `> **Note:**`, `> **Tip:**`र `> **Troubleshooting:**` कलआउट शैलीहरू।
- तालिकाहरूमा `| Header | Header |` पाइप ढाँचा प्रयोग गर्नुहोस्।

## बिल्ड र परीक्षण आदेशहरू

| कार्य | आदेश |
|--------|---------|
| **Python नमुनाहरू** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS नमुनाहरू** | `cd javascript && npm install && node <script>.mjs` |
| **C# नमुनाहरू** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (वेब)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (वेब)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **चित्रहरू सिर्जना गर्ने** | `npx mmdc -i <input>.mmd -o <output>.svg` (रूट आवश्यक पर्छ `npm install`) |

## बाह्य निर्भरताहरू

- **Foundry Local CLI** CLI अभ्यासहरूका लागि प्रयोग गरिन्छ (`winget install Microsoft.FoundryLocal` वा `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK को वैकल्पिक **Foundry Local वेब सेवा** ले गतिशील पोर्टमा OpenAI-सँग मिल्ने REST API उपलब्ध गराउँछ।
- कुनै पनि नमुना चलाउन क्लाउड सेवा, API कुञ्जी वा Azure सदस्यता आवश्यक पर्दैन।
- भाग १० (अनुकूलन मोडेलहरू) थप रूपमा आवश्यक पर्छ `onnxruntime-genai` र Hugging Face बाट मोडेलका तौलहरू डाउनलोड गर्छ।

## कमिट गर्नु नहुने फाइलहरू

ले `.gitignore` बहिष्कृत गर्नुपर्छ (र धेरैजसोका लागि गर्छ):
- `.venv/` — Python भर्चुअल वातावरणहरू
- `node_modules/` — npm निर्भरताहरू
- `models/` — कम्पाइल गरिएका ONNX मोडेलका आउटपुटहरू (— भाग १० ले सिर्जना गरेका ठूला बाइनरी फाइलहरू)
- `cache_dir/` — Hugging Face मोडेल डाउनलोड क्यास
- `.olive-cache/` — Microsoft Olive कार्यनिर्देशिका
- `samples/audio/*.wav` — सिर्जना गरिएका अडियो नमुनाहरू (मार्फत पुनः सिर्जना गरिन्छ `python samples/audio/generate_samples.py`)
- मानक Python बिल्ड आर्टिफ्याक्टहरू (`__pycache__/`, `*.egg-info/`, `dist/`आदि)

## इजाजतपत्र

MIT — हेर्नुहोस् `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->