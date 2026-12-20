# परिवर्तन लॉग — Foundry Local Workshop

इस वर्कशॉप के सभी उल्लेखनीय बदलाव नीचे दर्ज किए गए हैं।

---

## अप्रकाशित — SDK और वर्कशॉप का रीफ़्रेश

### बदला गया
- Python, JavaScript और C# सैंपलों तथा Zava बैकएंड को वर्तमान Foundry Local SDK API में माइग्रेट किया गया, जिसमें Python Agent Framework कनेक्टर और नेटिव ऑडियो सेशन शामिल हैं।
- वर्कशॉप की पूर्वापेक्षाएँ Python 3.11–3.14, Node.js 22+ और .NET 10 में अपडेट की गईं, और JavaScript पैकेज की इंजन आवश्यकताओं के अनुरूप बनाई गईं।
- वर्तमान CLI कमांड, मॉडल क्षमता खोज, SDK जीवनचक्र और कस्टम-मॉडल पंजीकरण के लिए अंग्रेज़ी लैब गाइड और README को रीफ़्रेश किया गया।
- स्पष्ट किया गया कि ऐतिहासिक ज्ञात समस्याओं में से किनकी वर्तमान SDK संस्करणों और हार्डवेयर के साथ जाँच अभी आवश्यक है।
- सत्यापन रिपोर्ट जोड़ी गई और निर्देशित SDK तथा एजेंट अभ्यास बहाल किए गए।
- NPU सत्यापन स्क्रिप्ट को किसी विशेष चेकआउट और हार्डवेयर विवरण पर निर्भर नहीं रखा गया।
- मुख्य C# प्रोजेक्ट के लिए Agent Framework 1.28.0 चुना गया और एकल-एजेंट लैब में संस्करण का उल्लेख किया गया।
- JavaScript SDK को 2.5.0 पर अपडेट किया गया और चैट तथा ट्रांसक्रिप्शन के लिए नेटिव सेशन इस्तेमाल किए गए।

### ठीक किया गया
- मूल्यांकन सैंपलों में जज के अप्रत्याशित जवाबों को एकसमान ढंग से संभालें, बिना डिफ़ॉल्ट स्कोर गढ़े।
- अनुपलब्ध Olive रेसिपी लिंक को उपलब्ध Olive दस्तावेज़ीकरण से बदला गया।
- JavaScript वेब सर्वर का साझा Zava UI का पाथ ठीक किया गया।
- अपस्ट्रीम एंकर बदलने के बाद प्लेटफ़ॉर्म जानकारी का लिंक अपडेट किया गया।
- नए जनरेट किए गए सैंपल WAV फ़ाइलों और स्थानीय environment फ़ाइल के विभिन्न रूपों को अनदेखा करें।
- अनुपलब्ध या खाली जनरेट की गई ऑडियो फ़ाइलों को त्रुटि के रूप में रिपोर्ट करें और मौजूद फ़ाइलों की अलग से गणना करें।
- Python सैंपल और कैपस्टोन की lint संबंधी समस्याएँ ठीक की गईं।
- Python कैपस्टोन के संशोधन और अंतिम मूल्यांकन इवेंट को सही ढंग से NDJSON के रूप में फ़्रेम करें।
- कैपस्टोन संपादक के अमान्य निर्णयों को स्वीकृति मानने के बजाय अस्वीकार करें।
- JavaScript और C# ट्रांसक्रिप्शन सैंपलों में विस्तारित या अतिरिक्त RIFF चंक्स वाली WAV फ़ाइलों से PCM ऑडियो सुरक्षित रखें।
- सैंपल ऑडियो गाइड का भाग नंबर, अवधि और जनरेशन निर्देश ठीक किए गए।

---

## 2026-03-11 — भाग 12 और 13, वेब UI, Whisper का पुनर्लेखन, WinML/QNN सुधार और सत्यापन

### जोड़ा गया
- **भाग 12: Zava Creative Writer के लिए वेब UI बनाना** — नई लैब गाइड (`labs/part12-zava-ui.md`) जिसमें स्ट्रीमिंग NDJSON, ब्राउज़र `ReadableStream`, लाइव एजेंट स्थिति बैज और रीयल-टाइम लेख टेक्स्ट स्ट्रीमिंग के अभ्यास शामिल हैं
- **भाग 13: वर्कशॉप पूर्ण** — नई सारांश लैब (`labs/part13-workshop-complete.md`) जिसमें सभी 12 भागों की पुनरावृत्ति, आगे के विचार और संसाधन लिंक शामिल हैं
- **Zava UI फ़्रंट एंड:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — साझा वेनिला HTML/CSS/JS ब्राउज़र इंटरफ़ेस, जिसे तीनों बैकएंड इस्तेमाल करते हैं
- **JavaScript HTTP सर्वर:** `zava-creative-writer-local/src/javascript/server.mjs` — ब्राउज़र-आधारित पहुँच के लिए ऑर्केस्ट्रेटर को समेटने वाला नया Express-शैली का HTTP सर्वर
- **C# ASP.NET Core बैकएंड:** `zava-creative-writer-local/src/csharp-web/Program.cs` और `ZavaCreativeWriterWeb.csproj` — UI उपलब्ध कराने और NDJSON स्ट्रीम करने वाला नया मिनिमल API प्रोजेक्ट
- **ऑडियो सैंपल जनरेटर:** `samples/audio/generate_samples.py` — ऑफ़लाइन TTS स्क्रिप्ट, जो `pyttsx3` का इस्तेमाल करके भाग 9 के लिए Zava-थीम वाली WAV फ़ाइलें बनाती है
- **ऑडियो सैंपल:** `samples/audio/zava-full-project-walkthrough.wav` — ट्रांसक्रिप्शन परीक्षण के लिए नया, अधिक लंबा ऑडियो सैंपल
- **सत्यापन स्क्रिप्ट:** `validate-npu-workaround.ps1` — NPU/QNN समाधान को सभी C# सैंपलों में सत्यापित करने वाली स्वचालित PowerShell स्क्रिप्ट
- **Mermaid डायग्राम SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML क्रॉस-प्लेटफ़ॉर्म सहायता:** सभी 3 C# `.csproj` फ़ाइलें (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) अब क्रॉस-प्लेटफ़ॉर्म सहायता के लिए सशर्त TFM और परस्पर अनन्य पैकेज संदर्भों का इस्तेमाल करती हैं। Windows पर: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (QNN EP प्लगइन शामिल करने वाला सुपरसैट). गैर-Windows पर: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (बेस SDK). Zava प्रोजेक्ट में हार्डकोड किया गया `win-arm64` RID अब ऑटो-डिटेक्ट से बदल दिया गया। एक ट्रांज़िटिव निर्भरता समाधान, `Microsoft.ML.OnnxRuntime.Gpu.Linux` से नेटिव एसेट हटाता है, जिसमें win-arm64 का टूटा हुआ संदर्भ है। पहले इस्तेमाल किया जाने वाला try/catch NPU समाधान सभी 7 C# फ़ाइलों से हटा दिया गया है।

### बदला गया
- **भाग 9 (Whisper):** बड़ा पुनर्लेखन — JavaScript अब मैन्युअल ONNX Runtime inference के बजाय SDK के अंतर्निर्मित `AudioClient` (`model.createAudioClient()`) का इस्तेमाल करता है; JS/C# `AudioClient` विधि और Python ONNX Runtime विधि को दर्शाने के लिए आर्किटेक्चर विवरण, तुलना तालिकाएँ और पाइपलाइन डायग्राम अपडेट किए गए
- **भाग 11:** नेविगेशन लिंक अपडेट किए गए (अब भाग 12 पर ले जाते हैं); टूल-कॉलिंग फ़्लो और सीक्वेंस के रेंडर किए गए SVG डायग्राम जोड़े गए
- **भाग 10:** वर्कशॉप के अंत पर जाने के बजाय भाग 12 से होकर जाने के लिए नेविगेशन अपडेट किया गया
- **Python Whisper (`foundry-local-whisper.py`):** अतिरिक्त ऑडियो सैंपल और बेहतर त्रुटि प्रबंधन के साथ विस्तारित
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** इस्तेमाल करने के लिए फिर से लिखा गया `model.createAudioClient()` के साथ `audioClient.transcribe()` मैन्युअल ONNX Runtime सेशन के बजाय
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** API के साथ स्थिर UI फ़ाइलें भी उपलब्ध कराने के लिए अपडेट किया गया
- **Zava C# कंसोल (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU समाधान हटाया गया (अब WinML पैकेज द्वारा संभाला जाता है)
- **README.md:** कोड सैंपल तालिकाओं और बैकएंड परिवर्धनों के साथ भाग 12 अनुभाग जोड़ा गया; भाग 13 अनुभाग जोड़ा गया; सीखने के उद्देश्य और प्रोजेक्ट संरचना अपडेट की गई
- **KNOWN-ISSUES.md:** सुलझी हुई समस्या हटाई गई #7 (C# SDK NPU मॉडल वेरिएंट — अब WinML पैकेज द्वारा संभाला जाता है). बाकी समस्याओं की नंबरिंग बदलकर #1–#6 की गई। .NET SDK 10.0.104 के साथ पर्यावरण विवरण अपडेट किए गए
- **AGENTS.md:** नई `zava-creative-writer-local` प्रविष्टियों के साथ प्रोजेक्ट संरचना ट्री अपडेट किया गया (`ui/`, `csharp-web/`, `server.mjs`); C# मुख्य पैकेज और सशर्त TFM विवरण अपडेट किए गए
- **लैब/part2-foundry-local-sdk.md:** अपडेट किया गया `.csproj` उदाहरण, जिसमें सशर्त TFM, परस्पर अनन्य पैकेज संदर्भों और व्याख्यात्मक टिप्पणी वाला पूरा क्रॉस-प्लेटफ़ॉर्म पैटर्न दिखाया गया है

### सत्यापित
- सभी 3 C# प्रोजेक्ट (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) Windows ARM64 पर सफलतापूर्वक बिल्ड होते हैं
- चैट सैंपल (`dotnet run chat`): मॉडल इस रूप में लोड होता है `phi-3.5-mini-instruct-qnn-npu:1` WinML के ज़रिए/QNN — NPU वेरिएंट सीधे लोड होता है, CPU फ़ॉलबैक के बिना
- एजेंट सैंपल (`dotnet run agent`): कई टर्न वाली बातचीत के साथ शुरू से अंत तक चलता है, एक्ज़िट कोड 0
- Foundry Local CLI v0.8.117 और .NET SDK 9.0.312 पर SDK v0.9.0

---

## 2026-03-11 — कोड सुधार, मॉडल सफ़ाई, Mermaid डायग्राम और सत्यापन

### ठीक किया गया
- **सभी 21 कोड सैंपल (7 Python, 7 JavaScript, 7 C#):** मेमोरी लीक की OGA चेतावनी ठीक करने के लिए बाहर निकलते समय सफ़ाई जोड़ी गई `model.unload()` / `unload_model()` / `model.UnloadAsync()` ज्ञात समस्या (csharp #4)
- **WhisperTranscription.cs/कमज़ोर:** सापेक्ष पाथ को `AppContext.BaseDirectory` से बदला गया `FindSamplesDirectory()` जो ढूँढ़ने के लिए डायरेक्टरी स्तरों में ऊपर जाती है `samples/audio` विश्वसनीय रूप से (ज्ञात समस्या #7)
- **csharp/csharp.csproj:** हार्डकोड किए गए `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` को ऑटो-डिटेक्ट फ़ॉलबैक से बदला गया, जो `$(NETCoreSdkRuntimeIdentifier)` का इस्तेमाल करता है, ताकि `dotnet run` किसी भी प्लेटफ़ॉर्म पर बिना `-r` फ़्लैग के काम करे ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### बदला गया
- **भाग 8:** ASCII बॉक्स डायग्राम के eval-आधारित पुनरावृत्ति लूप को रेंडर की गई SVG छवि में बदला गया
- **भाग 10:** ASCII तीरों वाले कंपाइलेशन पाइपलाइन डायग्राम को रेंडर की गई SVG छवि में बदला गया
- **भाग 11:** टूल-कॉलिंग फ़्लो और सीक्वेंस डायग्राम को रेंडर किए गए SVG चित्रों में बदला गया
- **भाग 10:** "वर्कशॉप पूर्ण!" अनुभाग को भाग 11 में ले जाया गया (अंतिम लैब); इसकी जगह "अगले चरण" लिंक जोड़ा गया
- **KNOWN-ISSUES.md:** CLI v0.8.117 के अनुसार सभी समस्याओं का पूर्ण पुनःसत्यापन। सुलझी हुई समस्याएँ हटाईं: OGA मेमोरी लीक (सफ़ाई जोड़ी गई), Whisper पाथ (FindSamplesDirectory), HTTP 500 के साथ लगातार inference (दोहराया नहीं जा सका, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice सीमाएँ (अब इनके साथ काम करती हैं `"required"` और qwen2.5-0.5b पर विशिष्ट फ़ंक्शन लक्ष्यीकरण). JS Whisper समस्या अपडेट की गई — अब सभी फ़ाइलें खाली/बाइनरी आउटपुट लौटाती हैं (v0.9.x से प्रतिगमन, गंभीरता बढ़ाकर Major की गई). अपडेट किया गया #4 C# RID को ऑटो-डिटेक्ट समाधान से बदलकर और [#497](https://github.com/microsoft/Foundry-Local/issues/497) लिंक जोड़ा गया। 7 खुली समस्याएँ बाकी हैं।
- **javascript/foundry-local-whisper.mjs:** सफ़ाई वेरिएबल का नाम ठीक किया गया (`whisperModel` → `model`)

### सत्यापित
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — सफ़ाई के साथ सफलतापूर्वक चला
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — सफ़ाई के साथ सफलतापूर्वक चला
- C#: `dotnet build` 0 चेतावनियों और 0 त्रुटियों के साथ सफल हुआ (net9.0 लक्ष्य)
- सभी 7 Python फ़ाइलें पास करती हैं `py_compile` सिंटैक्स जाँच
- सभी 7 JavaScript फ़ाइलें पास करती हैं `node --check` सिंटैक्स सत्यापन

---

## 2026-03-10 — भाग 11: टूल कॉलिंग, SDK API विस्तार और मॉडल कवरेज

### जोड़ा गया
- **भाग 11: स्थानीय मॉडलों के साथ टूल कॉलिंग** — नई लैब गाइड (`labs/part11-tool-calling.md`) जिसमें टूल स्कीमा, मल्टी-टर्न फ़्लो, कई टूल कॉल, कस्टम टूल, ChatClient टूल कॉलिंग और `tool_choice`
- **Python सैंपल:** `python/foundry-local-tool-calling.py` — टूल कॉलिंग के लिए `get_weather`/`get_population` OpenAI SDK का इस्तेमाल करके टूल
- **JavaScript सैंपल:** `javascript/foundry-local-tool-calling.mjs` — SDK के नेटिव `ChatClient` (`model.createChatClient()`)
- **C# सैंपल:** `csharp/ToolCalling.cs` — टूल कॉलिंग के लिए `ChatTool.CreateFunctionTool()` OpenAI C के साथ# SDK का इस्तेमाल
- **भाग 2, अभ्यास 7:** नेटिव `ChatClient` — `model.createChatClient()` (JS) और `model.GetChatClientAsync()` (C#) OpenAI SDK के विकल्प के रूप में
- **भाग 2, अभ्यास 8:** मॉडल वेरिएंट और हार्डवेयर चयन — `selectVariant()`, `variants`, NPU वेरिएंट तालिका (7 मॉडल)
- **भाग 2, अभ्यास 9:** मॉडल अपग्रेड और कैटलॉग रीफ़्रेश — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **भाग 2, अभ्यास 10:** रीज़निंग मॉडल — `phi-4-mini-reasoning` के साथ `<think>` टैग पार्सिंग के उदाहरण
- **भाग 3, अभ्यास 4:** `createChatClient` OpenAI SDK के विकल्प के रूप में, स्ट्रीमिंग कॉलबैक पैटर्न के दस्तावेज़ीकरण सहित
- **AGENTS.md:** टूल कॉलिंग, ChatClient और रीज़निंग मॉडल के कोडिंग नियम जोड़े गए

### बदला गया
- **भाग 1:** मॉडल कैटलॉग का विस्तार — phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo जोड़े गए
- **भाग 2:** API संदर्भ तालिकाओं का विस्तार — जोड़े गए `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **भाग 2:** नए अभ्यासों के लिए जगह बनाने हेतु अभ्यास 7-9 की नंबरिंग बदलकर 10-13 की गई
- **भाग 3:** नेटिव ChatClient शामिल करने के लिए मुख्य निष्कर्ष तालिका अपडेट की गई
- **README.md:** कोड सैंपल तालिका के साथ भाग 11 अनुभाग जोड़ा गया; सीखने का उद्देश्य जोड़ा गया #11; प्रोजेक्ट संरचना ट्री अपडेट किया गया
- **csharp/Program.cs:** जोड़ा गया `toolcall` CLI राउटर में केस और सहायता टेक्स्ट अपडेट किया गया

---

## 2026-03-09 — SDK v0.9.0 अपडेट, ब्रिटिश अंग्रेज़ी और सत्यापन चरण

### बदला गया
- **सभी कोड सैंपल (Python, JavaScript, C#):** Foundry Local SDK v0.9.0 API में अपडेट किए गए — ठीक किया गया `await catalog.getModel()` (अनुपस्थित था `await`), अपडेट किया गया `FoundryLocalManager` init पैटर्न, एंडपॉइंट खोज ठीक की गई
- **सभी लैब गाइड (भाग 1-10):** ब्रिटिश अंग्रेज़ी में रूपांतरित (colour, catalogue, optimised आदि।)
- **सभी लैब मार्गदर्शिकाएँ:** v0.9.0 API के अनुरूप SDK कोड उदाहरण अपडेट किए
- **सभी लैब मार्गदर्शिकाएँ:** API संदर्भ तालिकाएँ और अभ्यास के कोड ब्लॉक अपडेट किए
- **JavaScript की गंभीर समस्या का समाधान:** छूटा हुआ जोड़ा `await` पर `catalog.getModel()` — ने एक `Promise` न कि एक `Model` वस्तु लौटाई, जिससे आगे चलकर बिना किसी सूचना के विफलताएँ हुईं

### सत्यापित
- Python के सभी नमूने Foundry Local सेवा के साथ सफलतापूर्वक चलते हैं
- JavaScript के सभी नमूने सफलतापूर्वक चलते हैं (Node.js 18+)
- C# प्रोजेक्ट .NET 9.0 पर बनता और चलता है (net8.0 SDK असेंबली से आगे के संस्करणों के साथ संगत)
- कार्यशाला में 29 फ़ाइलों को संशोधित और सत्यापित किया गया

---

## फ़ाइल अनुक्रमणिका

| फ़ाइल | अंतिम अपडेट | विवरण |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | मॉडल सूची का विस्तार किया |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | नए अभ्यास 7–10, API तालिकाओं का विस्तार |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | नया अभ्यास 4 (ChatClient), मुख्य निष्कर्ष अपडेट किए |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश अंग्रेज़ी |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश अंग्रेज़ी |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश अंग्रेज़ी |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश अंग्रेज़ी |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid आरेख |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश अंग्रेज़ी |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid आरेख, Workshop Complete को भाग 11 में स्थानांतरित किया |
| `labs/part11-tool-calling.md` | 2026-03-11 | नई लैब, Mermaid आरेख, Workshop Complete अनुभाग |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | नया: टूल कॉलिंग का नमूना |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | नया: टूल कॉलिंग का नमूना |
| `csharp/ToolCalling.cs` | 2026-03-10 | नया: टूल कॉलिंग का नमूना |
| `csharp/Program.cs` | 2026-03-10 | जोड़ा गया `toolcall` CLI कमांड |
| `README.md` | 2026-03-10 | भाग 11, प्रोजेक्ट संरचना |
| `AGENTS.md` | 2026-03-10 | टूल कॉलिंग + ChatClient के प्रचलन |
| `KNOWN-ISSUES.md` | 2026-03-11 | सुलझी हुई समस्या हटाई #7, 6 खुली समस्याएँ शेष हैं |
| `csharp/csharp.csproj` | 2026-03-11 | क्रॉस-प्लेटफ़ॉर्म TFM, WinML/आधार SDK की सशर्त refs |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | क्रॉस-प्लेटफ़ॉर्म TFM, RID का स्वतः पता लगाना |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | क्रॉस-प्लेटफ़ॉर्म TFM, RID का स्वतः पता लगाना |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU try हटाया/catch वैकल्पिक उपाय |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU try हटाया/catch वैकल्पिक उपाय |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU try हटाया/catch वैकल्पिक उपाय |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU try हटाया/catch वैकल्पिक उपाय |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU try हटाया/catch वैकल्पिक उपाय |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | क्रॉस-प्लेटफ़ॉर्म .csproj उदाहरण |
| `AGENTS.md` | 2026-03-11 | अपडेट किए गए C# पैकेज और TFM विवरण |
| `CHANGELOG.md` | 2026-03-11 | यह फ़ाइल |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->