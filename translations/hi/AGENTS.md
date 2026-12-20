# कोडिंग एजेंटों के लिए निर्देश

यह फ़ाइल AI कोडिंग एजेंटों के लिए संदर्भ प्रदान करती है (GitHub Copilot, Copilot Workspace, Codex आदि) जो इस रिपॉज़िटरी में काम कर रहे हैं।

## प्रोजेक्ट का अवलोकन

यह एक **व्यावहारिक कार्यशाला** के साथ AI एप्लिकेशन बनाने के लिए है [Foundry Local](https://foundrylocal.ai) — एक हल्का रनटाइम, जो भाषा मॉडल को पूरी तरह डिवाइस पर डाउनलोड, प्रबंधित और OpenAI-संगत API के माध्यम से उपलब्ध कराता है। इस कार्यशाला में चरण-दर-चरण लैब गाइड और Python, JavaScript तथा C में चलाए जा सकने वाले कोड नमूने शामिल हैं।#.

## रिपॉज़िटरी की संरचना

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

## भाषा और फ़्रेमवर्क का विवरण

### Python
- **स्थान:** `python/`, `zava-creative-writer-local/src/api/`
- **निर्भरताएँ:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **मुख्य पैकेज:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **समर्थित कार्यशाला सीमा:** Python 3.11–3.14 (Agent Framework कनेक्टर की आवश्यकता)
- **चलाएँ:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **स्थान:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **निर्भरताएँ:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **मुख्य पैकेज:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** दोनों JavaScript मेनिफ़ेस्ट में यह संस्करण निर्धारित है `foundry-local-sdk` 2.5.0.
- **मॉड्यूल सिस्टम:** ES मॉड्यूल (`.mjs` फ़ाइलें, `"type": "module"`)
- **न्यूनतम संस्करण:** Node.js 22+
- **चलाएँ:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **स्थान:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **प्रोजेक्ट फ़ाइलें:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **मुख्य पैकेज:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **लक्ष्य:** .NET 10.0 (सशर्त TFM: `net10.0-windows10.0.26100` Windows पर, `net10.0` अन्य जगहों पर)
- **चलाएँ:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## कोडिंग परंपराएँ

### सामान्य
- सभी कोड नमूने **स्वयं-पूर्ण, एकल-फ़ाइल उदाहरण** हैं—इनमें साझा यूटिलिटी लाइब्रेरी या अमूर्तन नहीं हैं।
- अपनी निर्भरताएँ इंस्टॉल करने के बाद प्रत्येक नमूना स्वतंत्र रूप से चलता है।
- API कुंजियाँ स्पष्ट रूप से नकली प्लेसहोल्डर हैं, जैसे `"foundry-local"` या `"not-required"`.
- रनटाइम पर डायनामिक स्थानीय सेवा URL खोजें (`manager.urls[0]` Python और JavaScript में)और फिर जोड़ें `/v1` OpenAI क्लाइंट के लिए।
- Foundry Local SDK सेवा शुरू करने और एंडपॉइंट खोजने का काम संभालता है; हार्ड-कोड किए गए पोर्ट के बजाय SDK पैटर्न को प्राथमिकता दें।

### Python
- उपयोग करें `openai` SDK के साथ `OpenAI(base_url=..., api_key="not-required")`.
- आरंभ करें `FoundryLocalManager` के साथ `Configuration` से `foundry_local_sdk`फिर उपयोग करें `FoundryLocalManager.instance` SDK-प्रबंधित जीवनचक्र के लिए।
- स्ट्रीमिंग: इस पर पुनरावृति करें `stream` ऑब्जेक्ट, जिसके साथ `for chunk in stream:`.
- नमूना फ़ाइलों में प्रकार एनोटेशन नहीं हैं (ताकि कार्यशाला के शिक्षार्थियों के लिए नमूने संक्षिप्त रहें).

### JavaScript
- ES मॉड्यूल सिंटैक्स: `import ... from "..."`.
- मैनेजर बनाएँ `FoundryLocalManager.create({ appName })`फिर इसके ज़रिए मॉडल प्राप्त करें और लोड करें `manager.catalog`.
- नेटिव चैट के लिए, उपयोग करें `ChatSession`, `Request` और `Item`; इसका उपयोग करें `processStreamingRequest()` के साथ `for await` और सत्र तथा मैनेजर को डिस्पोज़ करें।
- Whisper नमूना उपयोग करता है `AudioSession` और `Item.audioFromUri()`; लौटाए गए `speechResult` टेक्स्ट का निरीक्षण करें।
- OpenAI-संगत HTTP नमूनों के लिए, वेब सेवा शुरू करें और उपयोग करें `OpenAI` से `"openai"` खोजे गए URL के साथ।
- शीर्ष-स्तरीय `await` का उपयोग पूरे कोड में किया गया है।

### C#
- Nullable सक्षम, implicit usings, .NET 10।
- उपयोग करें `FoundryLocalManager.CreateAsync()` और `manager.StartWebServiceAsync()` SDK-प्रबंधित जीवनचक्र के लिए।
- स्ट्रीमिंग: `CompleteChatStreaming()` के साथ `foreach (var update in completionUpdates)`.
- मुख्य `csharp/Program.cs` एक CLI राउटर है, जो स्टैटिक `RunAsync()` मेथड पर अनुरोध भेजता है।

### टूल कॉलिंग
- टूल-कॉलिंग का समर्थन मॉडल और वैरिएंट के अनुसार अलग होता है; मौजूदा कैटलॉग मेटाडेटा देखें।
- टूल स्कीमा OpenAI फ़ंक्शन-कॉलिंग JSON फ़ॉर्मैट का पालन करते हैं (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- वार्तालाप में कई टर्न का पैटर्न उपयोग होता है: उपयोगकर्ता → असिस्टेंट (tool_calls) → टूल (के परिणाम) → असिस्टेंट का (अंतिम उत्तर).
- टूल परिणाम संदेशों में `tool_call_id` का मान मॉडल के टूल कॉल में मौजूद `id` से मेल खाना चाहिए।
- नमूनों में OpenAI-संगत क्लाइंट उपयोग किए जाते हैं; C# टूल को इस तरह परिभाषित करता है `ChatTool.CreateFunctionTool()`.

### नेटिव SDK क्लाइंट
- JavaScript SDK 2.5.0 नेटिव का समर्थन करता है `ChatSession` और `AudioSession`। इसका पुराना डायरेक्ट `ChatClient` और `AudioClient` अब अप्रचलित हैं; `completeStreamingChat()` एक async iterable लौटाता है।
- JavaScript का टूल-कॉलिंग नमूना OpenAI-संगत HTTP का उपयोग जारी रखता है, क्योंकि डायरेक्ट `ChatClient` मैसेज वैलिडेशन null-कंटेंट वाले असिस्टेंट टूल कॉल को अस्वीकार करता है।
- नेटिव API, SDK संस्करण के अनुसार अलग होते हैं; इंस्टॉल किए गए पैकेज के लिए [मौजूदा SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) से उदाहरणों का उपयोग करें।

### रीज़निंग मॉडल
- रीज़निंग मार्कर मॉडल-विशिष्ट होते हैं। उन्हें पार्स करने से पहले चुने गए मॉडल का दस्तावेज़ देखें।

## लैब गाइड

लैब फ़ाइलें Markdown के रूप में यहाँ मौजूद हैं `labs/` । उनकी संरचना एक जैसी है:
- लोगो वाला हेडर चित्र
- शीर्षक और लक्ष्य कॉलआउट
- अवलोकन, सीखने के उद्देश्य, पूर्वापेक्षाएँ
- आरेखों सहित अवधारणा-व्याख्या अनुभाग
- कोड ब्लॉक और अपेक्षित आउटपुट वाले क्रमांकित अभ्यास
- सारांश तालिका, मुख्य निष्कर्ष, आगे पढ़ें
- अगले भाग का नेविगेशन लिंक

लैब सामग्री संपादित करते समय:
- मौजूदा Markdown फ़ॉर्मैटिंग शैली और अनुभागों का पदानुक्रम बनाए रखें।
- कोड ब्लॉक में भाषा निर्दिष्ट होनी चाहिए (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- जहाँ ऑपरेटिंग सिस्टम के अनुसार अंतर हो, वहाँ शेल कमांड के bash और PowerShell दोनों वैरिएंट दें।
- उपयोग करें `> **Note:**`, `> **Tip:**`, और `> **Troubleshooting:**` कॉलआउट शैलियाँ।
- तालिकाओं में `| Header | Header |` पाइप फ़ॉर्मैट का उपयोग करें।

## बिल्ड और टेस्ट कमांड

| कार्रवाई | कमांड |
|--------|---------|
| **Python नमूने** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS नमूने** | `cd javascript && npm install && node <script>.mjs` |
| **C# नमूने** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (वेब)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (वेब)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **आरेख जनरेट करें** | `npx mmdc -i <input>.mmd -o <output>.svg` (के लिए रूट आवश्यक है `npm install`) |

## बाहरी निर्भरताएँ

- **Foundry Local CLI** CLI अभ्यासों के लिए उपयोग किया जाता है (`winget install Microsoft.FoundryLocal` या `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK की वैकल्पिक **Foundry Local वेब सेवा** डायनामिक पोर्ट पर OpenAI-संगत REST API उपलब्ध कराती है।
- किसी भी नमूने को चलाने के लिए क्लाउड सेवाओं, API कुंजियों या Azure सदस्यता की आवश्यकता नहीं है।
- भाग 10 (कस्टम मॉडल) के लिए अतिरिक्त रूप से आवश्यक है `onnxruntime-genai` और Hugging Face से मॉडल वेट डाउनलोड करता है।

## वे फ़ाइलें जिन्हें कमिट नहीं करना चाहिए

इस `.gitignore` को अनदेखा करना चाहिए (और अधिकांश के लिए ऐसा करता भी है):
- `.venv/` — Python वर्चुअल एनवायरनमेंट
- `node_modules/` — npm निर्भरताएँ
- `models/` — संकलित ONNX मॉडल आउटपुट (— बड़ी बाइनरी फ़ाइलें, जो भाग 10 द्वारा जनरेट की जाती हैं)
- `cache_dir/` — Hugging Face मॉडल डाउनलोड कैश
- `.olive-cache/` — Microsoft Olive की कार्यशील डायरेक्टरी
- `samples/audio/*.wav` — जनरेट किए गए ऑडियो नमूने (जिन्हें इसके ज़रिए फिर से जनरेट किया जाता है `python samples/audio/generate_samples.py`)
- Python के मानक बिल्ड आर्टिफ़ैक्ट (`__pycache__/`, `*.egg-info/`, `dist/`, आदि।)

## लाइसेंस

MIT — देखें `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->