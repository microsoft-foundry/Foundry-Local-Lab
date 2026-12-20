# परिवर्तन विवरण — Foundry Local Workshop

यस कार्यशालाका सबै उल्लेखनीय परिवर्तनहरू तल अभिलेखित छन्।

---

## अप्रकाशित — SDK र कार्यशाला अद्यावधिक

### परिवर्तित
- Python, JavaScript र C# का नमुना र Zava ब्याकएन्डहरूलाई हालका Foundry Local SDK API मा सारियो। यसमा Python Agent Framework कनेक्टर र नेटिभ अडियो सत्रहरू समावेश छन्।
- कार्यशालाका पूर्वापेक्षाहरू Python 3.11–3.14, Node.js 22+ र .NET 10 मा अद्यावधिक गरियो, र JavaScript प्याकेजका इन्जिन आवश्यकताहरूलाई सोहीअनुसार मिलाइयो।
- हालका CLI आदेशहरू, मोडेल क्षमता पत्ता लगाउने प्रक्रिया, SDK जीवनचक्र र अनुकूलित मोडेल दर्ताका लागि अंग्रेजी प्रयोगशाला मार्गदर्शिका र README अद्यावधिक गरियो।
- हालका SDK संस्करण र हार्डवेयरमा अझै प्रमाणीकरण गर्नुपर्ने ऐतिहासिक ज्ञात समस्याहरू स्पष्ट पारियो।
- प्रमाणीकरण प्रतिवेदन थपियो र निर्देशित SDK तथा एजेन्ट अभ्यासहरू पुनःस्थापित गरियो।
- NPU प्रमाणीकरण स्क्रिप्टलाई कुनै खास चेकआउट र हार्डवेयर विवरणमा निर्भर नहुने बनाइयो।
- मुख्य C# परियोजनाका लागि Agent Framework 1.28.0 चयन गरियो र एकल-एजेन्ट प्रयोगशालामा संस्करण उल्लेख गरियो।
- JavaScript SDK लाई 2.5.0 मा अद्यावधिक गरियो र च्याट तथा ट्रान्सक्रिप्सनका लागि नेटिभ सत्रहरू प्रयोग गरियो।

### सुधारिएको
- मूल्याङ्कनका सबै नमुनामा अप्रत्याशित निर्णायक प्रतिक्रियाहरूलाई एकरूप रूपमा सम्हालियो र पूर्वनिर्धारित स्कोरहरू मनगढन्ते बनाइएन।
- उपलब्ध नभएको Olive recipes लिङ्कलाई पहुँचयोग्य Olive दस्तावेजले प्रतिस्थापन गरियो।
- JavaScript वेब सर्भरको साझा Zava UI तर्फको पथ सच्याइयो।
- अपस्ट्रिम एङ्कर परिवर्तन भएपछि प्लेटफर्म जानकारीको लिङ्क अद्यावधिक गरियो।
- नयाँ उत्पन्न भएका नमुना WAV फाइलहरू र स्थानीय वातावरण-फाइलका विभिन्न रूपहरूलाई बेवास्ता गरियो।
- उत्पन्न अडियो फाइलहरू हराएका वा खाली भएमा त्रुटि देखाउने र विद्यमान फाइलहरू छुट्टै गणना गर्ने व्यवस्था गरियो।
- Python नमुना र क्यापस्टोनका lint समस्याहरू समाधान गरियो।
- Python क्यापस्टोनका संशोधन र अन्तिम मूल्याङ्कन घटनाहरूलाई NDJSON को रूपमा सही ढङ्गले फ्रेम गरियो।
- अवैध क्यापस्टोन सम्पादक निर्णयहरूलाई स्वीकृतिका रूपमा लिनुको सट्टा अस्वीकार गरियो।
- JavaScript र C# ट्रान्सक्रिप्सन नमुनाहरूमा विस्तारित वा अतिरिक्त RIFF खण्ड भएका WAV फाइलहरूको PCM अडियो सुरक्षित राखियो।
- नमुना अडियो मार्गदर्शिकाको भाग नम्बर, अवधि र उत्पादन निर्देशनहरू सच्याइयो।

---

## २०२६-०३-११ — भाग १२ र १३, वेब UI, Whisper पुनर्लेखन, WinML/QNN सुधार र प्रमाणीकरण

### थपियो
- **भाग १२: Zava Creative Writer का लागि वेब UI निर्माण** — नयाँ प्रयोगशाला मार्गदर्शिका (`labs/part12-zava-ui.md`) NDJSON स्ट्रिमिङ, ब्राउजर `ReadableStream`मा प्रत्यक्ष एजेन्ट स्थिति ब्याज र वास्तविक-समय लेख पाठ स्ट्रिमिङ समेट्ने अभ्यासहरू सहित
- **भाग १३: कार्यशाला पूरा** — नयाँ सारांश प्रयोगशाला (`labs/part13-workshop-complete.md`) सबै १२ भागको पुनरावलोकन, थप विचार र स्रोत लिङ्कहरू सहित
- **Zava UI फ्रन्टएन्ड:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — साझा vanilla HTML/CSS/JS ब्राउजर इन्टरफेस, जुन तीनै ब्याकएन्डले प्रयोग गर्छन्
- **JavaScript HTTP सर्भर:** `zava-creative-writer-local/src/javascript/server.mjs` — ब्राउजरमार्फत पहुँचका लागि orchestrator समेट्ने नयाँ Express-जस्तो HTTP सर्भर
- **C# ASP.NET Core ब्याकएन्ड:** `zava-creative-writer-local/src/csharp-web/Program.cs` र `ZavaCreativeWriterWeb.csproj` — UI उपलब्ध गराउने र NDJSON स्ट्रिम गर्ने नयाँ न्यूनतम API परियोजना
- **अडियो नमुना जनरेटर:** `samples/audio/generate_samples.py` — अफलाइन TTS स्क्रिप्ट, जसले `pyttsx3` प्रयोग गरी भाग ९ का लागि Zava-थीमयुक्त WAV फाइलहरू बनाउँछ
- **अडियो नमुना:** `samples/audio/zava-full-project-walkthrough.wav` — ट्रान्सक्रिप्सन परीक्षणका लागि नयाँ लामो अडियो नमुना
- **प्रमाणीकरण स्क्रिप्ट:** `validate-npu-workaround.ps1` — NPU/QNN समाधानलाई सबै C# नमुनामा प्रमाणीकरण गर्ने स्वचालित PowerShell स्क्रिप्ट
- **Mermaid रेखाचित्रका SVG हरू:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML को क्रस-प्लेटफर्म समर्थन:** तीनवटै C# `.csproj` फाइलहरूले (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) अब क्रस-प्लेटफर्म समर्थनका लागि ससर्त TFM र परस्पर बहिष्कृत प्याकेज सन्दर्भहरू प्रयोग गर्छन्। Windows मा: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (QNN EP प्लगइन समावेश गर्ने सुपरसेट)। Windows बाहेकका प्लेटफर्ममा: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (आधार SDK)। Zava परियोजनाहरूमा हार्डकोड गरिएको `win-arm64` RID लाई स्वतः पत्ता लगाउने व्यवस्थाले प्रतिस्थापन गरियो। बिग्रिएको win-arm64 सन्दर्भ भएको `Microsoft.ML.OnnxRuntime.Gpu.Linux` बाट नेटिभ एसेटहरू हटाउन ट्रान्जिटिभ निर्भरता समाधान थपियो। पहिलेको try/catch NPU समाधान सबै ७ C# फाइलबाट हटाइयो।

### परिवर्तित
- **भाग ९ (Whisper):** ठूलो पुनर्लेखन — JavaScript ले अब म्यानुअल ONNX Runtime अनुमानको सट्टा SDK को अन्तर्निर्मित `AudioClient` (`model.createAudioClient()`) प्रयोग गर्छ; JS/C# `AudioClient` को दृष्टिकोण र Python ONNX Runtime को दृष्टिकोण देखाउन संरचना विवरण, तुलना तालिका र पाइपलाइन रेखाचित्र अद्यावधिक गरिए
- **भाग ११:** नेभिगेसन लिङ्कहरू अद्यावधिक गरिए (अब भाग १२ मा जान्छन्); टुल-कॉलिङ प्रवाह र क्रमका लागि रेन्डर गरिएका SVG रेखाचित्र थपिए
- **भाग १०:** कार्यशालाको अन्त्यमा रोकिनुको सट्टा भाग १२ हुँदै जाने गरी नेभिगेसन अद्यावधिक गरियो
- **Python Whisper (`foundry-local-whisper.py`):** थप अडियो नमुना र सुधारिएको त्रुटि व्यवस्थापनसहित विस्तार गरियो
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** प्रयोग गर्ने गरी पुनर्लेखन गरियो `model.createAudioClient()` सहित `audioClient.transcribe()` म्यानुअल ONNX Runtime सत्रहरूको सट्टा
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** API सँगै स्थिर UI फाइलहरू उपलब्ध गराउने गरी अद्यावधिक गरियो
- **Zava C# कन्सोल (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU समाधान हटाइयो (अब WinML प्याकेजले सम्हाल्छ)
- **README.md:** कोड नमुना तालिका र ब्याकएन्ड थपसहित भाग १२ को खण्ड थपियो; भाग १३ को खण्ड थपियो; सिकाइका उद्देश्य र परियोजना संरचना अद्यावधिक गरियो
- **KNOWN-ISSUES.md:** समाधान भइसकेको समस्या हटाइयो #7 (C# SDK NPU मोडेल भेरियन्ट — अब WinML प्याकेजले सम्हाल्छ)। बाँकी समस्याहरूलाई पुनः नम्बर दिई #1–#६ सम्म पुर्‍याइयो। वातावरण विवरण .NET SDK 10.0.104 सहित अद्यावधिक गरियो
- **AGENTS.md:** नयाँ `zava-creative-writer-local` प्रविष्टिहरू सहित परियोजना संरचना रूख अद्यावधिक गरियो (`ui/`, `csharp-web/`, `server.mjs`); C# का मुख्य प्याकेज र ससर्त TFM विवरण अद्यावधिक गरियो
- **प्रयोगशालाहरू/part2-foundry-local-sdk.md:** अद्यावधिक गरियो `.csproj` ससर्त TFM, परस्पर बहिष्कृत प्याकेज सन्दर्भ र व्याख्यात्मक टिप्पणीसहितको पूर्ण क्रस-प्लेटफर्म ढाँचा देखाउने उदाहरण

### प्रमाणीकरण गरियो
- तीनवटै C# परियोजनाहरू (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) Windows ARM64 मा सफलतापूर्वक बिल्ड हुन्छन्
- च्याट नमुना (`dotnet run chat`): मोडेल `phi-3.5-mini-instruct-qnn-npu:1` का रूपमा लोड हुन्छ/WinML मार्फत — QNN NPU भेरियन्ट CPU फलब्याकबिना सीधै लोड हुन्छ
- एजेन्ट नमुना (`dotnet run agent`): धेरै चरणको संवादसहित सुरुदेखि अन्त्यसम्म चल्छ, एक्जिट कोड ०
- .NET SDK 9.0.312 मा Foundry Local CLI v0.8.117 र SDK v0.9.0

---

## २०२६-०३-११ — कोड सुधार, मोडेल सफाइ, Mermaid रेखाचित्र र प्रमाणीकरण

### सुधारियो
- **सबै २१ कोड नमुना (७ Python, ७ JavaScript, ७ C#):** OGA मेमोरी लिक चेतावनी हटाउन बन्द गर्दा सफाइ थपियो `model.unload()` / `unload_model()` / `model.UnloadAsync()` ज्ञात समस्या (csharp #4)
- **WhisperTranscription.cs/कमजोर:** सापेक्ष पथलाई प्रतिस्थापन गरी `AppContext.BaseDirectory` निर्देशिकाहरू माथितिर खोज्दै `FindSamplesDirectory()` पत्ता लगाउने व्यवस्था गरियो `samples/audio` विश्वसनीय रूपमा (ज्ञात समस्या #7)
- **csharp/csharp.csproj:** हार्डकोड गरिएको `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` लाई स्वतः पत्ता लगाउने फलब्याकले प्रतिस्थापन गरियो, जसमा `$(NETCoreSdkRuntimeIdentifier)` प्रयोग हुन्छ ताकि `dotnet run` कुनै पनि प्लेटफर्ममा `-r` फ्ल्यागबिना काम गर्छ ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### परिवर्तित
- **भाग ८:** मूल्याङ्कनमा आधारित पुनरावृत्ति लूपको ASCII बाकस रेखाचित्रलाई रेन्डर गरिएको SVG तस्बिरमा रूपान्तरण गरियो
- **भाग १०:** कम्पाइलेसन पाइपलाइन रेखाचित्रका ASCII तीरहरूलाई रेन्डर गरिएको SVG तस्बिरमा रूपान्तरण गरियो
- **भाग ११:** टुल-कॉलिङ प्रवाह र क्रमका रेखाचित्रहरूलाई रेन्डर गरिएका SVG तस्बिरमा रूपान्तरण गरियो
- **भाग १०:** “कार्यशाला पूरा!” खण्डलाई भाग ११ मा सारियो (अन्तिम प्रयोगशाला); यसको सट्टा “अर्का चरणहरू” लिङ्क राखियो
- **KNOWN-ISSUES.md:** CLI v0.8.117 सँग सबै समस्याको पूर्ण पुनःप्रमाणीकरण गरियो। समाधान भइसकेका समस्याहरू हटाइए: OGA मेमोरी लिक (सफाइ थपियो), Whisper पथ (FindSamplesDirectory), HTTP 500 निरन्तर अनुमान (पुनःउत्पादन गर्न सकिएन, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice सीमितताहरू (अब `"required"` र qwen2.5-0.5b मा खास प्रकार्य लक्ष्यीकरणसँग काम गर्छ). JS Whisper समस्या अद्यावधिक गरियो — अब सबै फाइलले खाली/बाइनरी आउटपुट दिन्छन् (v0.9.x बाट आएको प्रतिगमन, गम्भीरता Major मा बढाइयो). अद्यावधिक गरियो #४ वटा C# RID लाई स्वतः पत्ता लगाउने समाधानसहित र [#497](https://github.com/microsoft/Foundry-Local/issues/497) लिङ्क। ७ खुला समस्या बाँकी छन्।
- **javascript/foundry-local-whisper.mjs:** सफाइसम्बन्धी भेरिएबलको नाम सच्याइयो (`whisperModel` → `model`)

### प्रमाणीकरण गरियो
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — सफाइसहित सफलतापूर्वक चल्यो
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — सफाइसहित सफलतापूर्वक चल्यो
- C#: `dotnet build` ० चेतावनी र ० त्रुटिसहित सफल हुन्छ (net9.0 लक्ष्य)
- सबै ७ Python फाइलले `py_compile` सिन्ट्याक्स जाँच पास गर्छन्
- सबै ७ JavaScript फाइलले `node --check` सिन्ट्याक्स प्रमाणीकरण पास गर्छन्

---

## २०२६-०३-१० — भाग ११: टुल कलिङ, विस्तारित SDK API र मोडेल समेटाइ

### थपियो
- **भाग ११: स्थानीय मोडेलसँग टुल कलिङ** — नयाँ प्रयोगशाला मार्गदर्शिका (`labs/part11-tool-calling.md`) टुल स्किमा, बहु-चरण प्रवाह, धेरै टुल कल, अनुकूलित टुल, ChatClient टुल कलिङ र `tool_choice`
- **समेट्ने ८ अभ्याससहितको नयाँ प्रयोगशाला मार्गदर्शिका:** `python/foundry-local-tool-calling.py` Python नमुना `get_weather`/`get_population` OpenAI SDK प्रयोग गरी टुल कलिङ गर्ने
- **JavaScript नमुना:** `javascript/foundry-local-tool-calling.mjs` SDK को नेटिभ `ChatClient` (`model.createChatClient()`)
- **C# नमुना:** `csharp/ToolCalling.cs` प्रयोग गरी टुल कलिङ गर्ने `ChatTool.CreateFunctionTool()` OpenAI C# SDK सहित
- **भाग २, अभ्यास ७:** नेटिभ `ChatClient` — `model.createChatClient()` (JS) र `model.GetChatClientAsync()` (C#) OpenAI SDK का विकल्पका रूपमा
- **भाग २, अभ्यास ८:** मोडेल भेरियन्ट र हार्डवेयर छनोट — `selectVariant()`, `variants`, NPU भेरियन्ट तालिका (७ मोडेल)
- **भाग २, अभ्यास ९:** मोडेल अपग्रेड र क्याटलग अद्यावधिक — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **भाग २, अभ्यास १०:** तर्क गर्ने मोडेलहरू — `phi-4-mini-reasoning` सहित `<think>` ट्याग पार्सिङका उदाहरणहरू
- **भाग ३, अभ्यास ४:** `createChatClient` OpenAI SDK को विकल्पका रूपमा, स्ट्रिमिङ कलब्याक ढाँचाको दस्तावेजसहित
- **AGENTS.md:** टुल कलिङ, ChatClient र तर्क गर्ने मोडेलका कोडिङ परम्पराहरू थपियो

### परिवर्तित
- **भाग १:** मोडेल क्याटलग विस्तार गरियो — phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo थपिए
- **भाग २:** API सन्दर्भ तालिकाहरू विस्तार गरियो — थपियो `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **भाग २:** नयाँ अभ्यासहरू समेट्न अभ्यास ७–९ लाई १०–१३ मा पुनः नम्बर दिइयो
- **भाग ३:** नेटिभ ChatClient समावेश हुने गरी मुख्य सिकाइ तालिका अद्यावधिक गरियो
- **README.md:** कोड नमुना तालिकासहित भाग ११ को खण्ड थपियो; सिकाइ उद्देश्य थपियो #११; परियोजना संरचना रूख अद्यावधिक गरियो
- **csharp/Program.cs:** थपियो `toolcall` CLI राउटरमा केस र मद्दत पाठ अद्यावधिक गरियो

---

## २०२६-०३-०९ — SDK v0.9.0 अद्यावधिक, ब्रिटिस अङ्ग्रेजी र प्रमाणीकरण चरण

### परिवर्तित
- **सबै कोड नमुना (Python, JavaScript, C#):** Foundry Local SDK v0.9.0 API मा अद्यावधिक गरियो — सच्याइयो `await catalog.getModel()` (छुटेको थियो `await`), अद्यावधिक गरियो `FoundryLocalManager` init ढाँचाहरू, endpoint पत्ता लगाउने प्रक्रिया सच्याइयो
- **सबै प्रयोगशाला मार्गदर्शिका (भाग १–१०):** ब्रिटिस अङ्ग्रेजीमा रूपान्तरण गरियो (colour, catalogue, optimised आदि)
- **सबै प्रयोगशाला मार्गदर्शिकाहरू:** v0.9.0 API सतहसँग मेल खाने गरी SDK कोड उदाहरणहरू अद्यावधिक गरियो
- **सबै प्रयोगशाला मार्गदर्शिकाहरू:** API सन्दर्भ तालिका र अभ्यासका कोड ब्लकहरू अद्यावधिक गरियो
- **JavaScript को महत्त्वपूर्ण सुधार:** छुटेको अंश थपियो `await` मा `catalog.getModel()` — ले एउटा फर्कायो `Promise` होइन, एउटा `Model` अवजेक्ट, जसले पछिका प्रक्रियाहरूमा त्रुटि नदेखाई विफलता निम्त्यायो

### प्रमाणित
- सबै Python नमुनाहरू Foundry Local सेवासँग सफलतापूर्वक चल्छन्
- सबै JavaScript नमुनाहरू सफलतापूर्वक चल्छन् (Node.js 18+)
- C# परियोजना .NET 9.0 मा निर्माण हुन्छ र चल्छ (net8.0 SDK assembly सँग अग्रगामी अनुकूलता)
- कार्यशालाभरिका २९ फाइलहरू परिमार्जन र प्रमाणित गरिए

---

## फाइल सूची

| फाइल | अन्तिम अद्यावधिक | विवरण |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | मोडेल सूची विस्तार गरियो |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | नयाँ अभ्यासहरू ७–१०, API तालिकाहरू विस्तार गरियो |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | नयाँ अभ्यास ४ (ChatClient), मुख्य बुँदाहरू अद्यावधिक गरियो |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश अंग्रेजी |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश अंग्रेजी |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश अंग्रेजी |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश अंग्रेजी |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid रेखाचित्र |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश अंग्रेजी |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid रेखाचित्र, Workshop Complete लाई भाग ११ मा सारियो |
| `labs/part11-tool-calling.md` | 2026-03-11 | नयाँ प्रयोगशाला, Mermaid रेखाचित्रहरू, Workshop Complete खण्ड |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | नयाँ: tool calling नमुना |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | नयाँ: tool calling नमुना |
| `csharp/ToolCalling.cs` | 2026-03-10 | नयाँ: tool calling नमुना |
| `csharp/Program.cs` | 2026-03-10 | थपियो `toolcall` CLI आदेश |
| `README.md` | 2026-03-10 | भाग ११, परियोजना संरचना |
| `AGENTS.md` | 2026-03-10 | Tool calling + ChatClient का प्रचलनहरू |
| `KNOWN-ISSUES.md` | 2026-03-11 | समाधान गरिएको Issue हटाइयो #७, ६ वटा खुला समस्या बाँकी छन् |
| `csharp/csharp.csproj` | 2026-03-11 | बहु-प्लेटफर्म TFM, WinML/आधार SDK का सर्तसहितका refs |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | बहु-प्लेटफर्म TFM, RID स्वतः पत्ता लगाउने |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | बहु-प्लेटफर्म TFM, RID स्वतः पत्ता लगाउने |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU try हटाइयो/catch workaround |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU try हटाइयो/catch workaround |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU try हटाइयो/catch workaround |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU try हटाइयो/catch workaround |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU try हटाइयो/catch workaround |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | बहु-प्लेटफर्म .csproj उदाहरण |
| `AGENTS.md` | 2026-03-11 | C प्याकेजहरू# प्याकेज र TFM विवरणहरू अद्यावधिक गरियो |
| `CHANGELOG.md` | 2026-03-11 | यो फाइल |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->