# बदलांचा नोंदवही — Foundry Local Workshop

या कार्यशाळेतील सर्व उल्लेखनीय बदल खाली नोंदवले आहेत.

---

## अप्रकाशित — SDK आणि कार्यशाळेचे अद्ययावतीकरण

### बदलले
- Python, JavaScript आणि C# नमुने आणि Zava बॅकएंड सध्याच्या Foundry Local SDK API वर स्थलांतरित केले. यात Python Agent Framework कनेक्टर आणि नेटिव्ह ऑडिओ सत्रांचा समावेश आहे.
- कार्यशाळेच्या पूर्वतयारीच्या आवश्यकता Python 3.11–3.14, Node.js 22+ आणि .NET 10 पर्यंत अद्ययावत केल्या आणि JavaScript पॅकेजच्या इंजिन आवश्यकता त्यानुसार जुळवल्या.
- सध्याच्या CLI कमांड, मॉडेल क्षमता शोध, SDK जीवनचक्र आणि कस्टम-मॉडेल नोंदणीसाठी इंग्रजी प्रयोग मार्गदर्शिका आणि README अद्ययावत केले.
- सध्याच्या SDK आवृत्त्या आणि हार्डवेअरवर कोणत्या ऐतिहासिक ज्ञात समस्यांची पडताळणी अद्याप आवश्यक आहे हे स्पष्ट केले.
- पडताळणी अहवाल जोडला आणि मार्गदर्शित SDK व एजंट सराव पुन्हा समाविष्ट केले.
- NPU पडताळणी स्क्रिप्ट विशिष्ट checkout आणि हार्डवेअर वर्णनावर अवलंबून राहणार नाही अशी केली.
- मुख्य C# प्रकल्पासाठी Agent Framework 1.28.0 निवडले आणि एका एजंटच्या प्रयोगशाळेत आवृत्ती नमूद केली.
- JavaScript SDK 2.5.0 वर अद्ययावत केले आणि चॅट व लिप्यंतरणासाठी नेटिव्ह सत्रे वापरली.

### दुरुस्त केले
- मूल्यांकन नमुन्यांमध्ये अनपेक्षित judge प्रतिसाद सातत्याने हाताळले; डीफॉल्ट गुण बनवून दिले नाहीत.
- उपलब्ध नसलेली Olive recipes लिंक कार्यरत Olive दस्तऐवजांच्या लिंकने बदलली.
- JavaScript वेब सर्व्हरचा सामायिक Zava UI कडे जाणारा मार्ग दुरुस्त केला.
- अपस्ट्रीम अँकर बदलल्यानंतर प्लॅटफॉर्म माहितीची लिंक अद्ययावत केली.
- नव्याने तयार झालेल्या नमुना WAV फाइल्स आणि स्थानिक environment-file प्रकारांकडे दुर्लक्ष करा.
- तयार केलेल्या ऑडिओ फाइल्स नसल्यास किंवा रिकाम्या असल्यास त्रुटी कळवा आणि अस्तित्वात असलेल्या फाइल्सची स्वतंत्रपणे गणना करा.
- Python नमुने आणि capstone मधील lint निष्कर्ष दुरुस्त केले.
- Python capstone मधील revision आणि अंतिम मूल्यांकन इव्हेंट्स योग्यरीत्या NDJSON स्वरूपात ठेवले.
- अवैध capstone editor निर्णय स्वीकारण्याऐवजी नाकारले.
- JavaScript आणि C# लिप्यंतरण नमुन्यांमध्ये विस्तारित किंवा अतिरिक्त RIFF chunks असलेल्या WAV फाइल्समधील PCM ऑडिओ जतन केला.
- नमुना ऑडिओ मार्गदर्शिकेतील भाग क्रमांक, कालावधी आणि निर्मितीच्या सूचना दुरुस्त केल्या.

---

## 2026-03-11 — भाग 12 आणि 13, Web UI, Whisper Rewrite, WinML/QNN दुरुस्ती आणि पडताळणी

### जोडले
- **भाग 12: Zava Creative Writer साठी Web UI तयार करणे** — नवीन प्रयोग मार्गदर्शिका (`labs/part12-zava-ui.md`) ज्यात streaming NDJSON, ब्राउझर `ReadableStream`, थेट एजंट स्थिती बॅज आणि रिअल-टाइम लेख मजकूर स्ट्रीमिंग यांचा समावेश असलेले सराव आहेत
- **भाग 13: कार्यशाळा पूर्ण** — नवीन सारांश प्रयोगशाळा (`labs/part13-workshop-complete.md`) ज्यात सर्व 12 भागांचा आढावा, पुढील कल्पना आणि संसाधनांच्या लिंक आहेत
- **Zava UI फ्रंट एंड:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — सामायिक vanilla HTML/CSS/JS ब्राउझर इंटरफेस, जो तिन्ही बॅकएंड वापरतात
- **JavaScript HTTP सर्व्हर:** `zava-creative-writer-local/src/javascript/server.mjs` — ब्राउझरद्वारे प्रवेशासाठी ऑर्केस्ट्रेटरभोवती तयार केलेला नवीन Express-शैलीचा HTTP सर्व्हर
- **C# ASP.NET Core बॅकएंड:** `zava-creative-writer-local/src/csharp-web/Program.cs` आणि `ZavaCreativeWriterWeb.csproj` — UI उपलब्ध करून देणारा आणि NDJSON स्ट्रीम करणारा नवीन minimal API प्रकल्प
- **ऑडिओ नमुना जनरेटर:** `samples/audio/generate_samples.py` — ऑफलाइन TTS स्क्रिप्ट, जी वापरते `pyttsx3` भाग 9 साठी Zava-थीम असलेल्या WAV फाइल्स तयार करण्यासाठी
- **ऑडिओ नमुना:** `samples/audio/zava-full-project-walkthrough.wav` — लिप्यंतरण चाचणीसाठी नवीन, अधिक लांब ऑडिओ नमुना
- **पडताळणी स्क्रिप्ट:** `validate-npu-workaround.ps1` — NPU पडताळण्यासाठी स्वयंचलित PowerShell स्क्रिप्ट/सर्व C नमुन्यांमधील QNN उपाय# नमुने
- **Mermaid आकृत्यांच्या SVG फाइल्स:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML चे क्रॉस-प्लॅटफॉर्म समर्थन:** तिन्ही C# `.csproj` फाइल्स (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) आता क्रॉस-प्लॅटफॉर्म समर्थनासाठी conditional TFM आणि परस्पर-वर्ज्य पॅकेज संदर्भ वापरतात. Windows वर: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (QNN EP प्लगइन समाविष्ट करणारा superset). Windows व्यतिरिक्त इतर प्रणालींवर: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (मूळ SDK). Zava प्रकल्पांमधील hardcoded `win-arm64` RID ऐवजी स्वयंचलित शोध वापरला. win-arm64 चा संदर्भ चुकीचा असलेल्या `Microsoft.ML.OnnxRuntime.Gpu.Linux` मधून नेटिव्ह assets वगळण्यासाठी transitive dependency उपाय केला. आधीचा try/catch NPU उपाय सर्व 7 C# फाइल्समधून काढून टाकला.

### बदलले
- **भाग 9 (Whisper):** मोठ्या प्रमाणात पुनर्लेखन — JavaScript आता मॅन्युअल ONNX Runtime inference ऐवजी SDK मध्येच समाविष्ट असलेले `AudioClient` (`model.createAudioClient()`) वापरते; JS/C# `AudioClient` पद्धत विरुद्ध Python ONNX Runtime पद्धत दाखवण्यासाठी आर्किटेक्चरचे वर्णन, तुलना तक्ते आणि पाइपलाइन आकृत्या अद्ययावत केल्या
- **भाग 11:** नेव्हिगेशन लिंक अद्ययावत केल्या (आता भाग 12 कडे निर्देशित करते); tool-calling flow आणि sequence साठी रेंडर केलेल्या SVG आकृत्या जोडल्या
- **भाग 10:** कार्यशाळेच्या शेवटी थांबण्याऐवजी भाग 12 मधून पुढे जाण्यासाठी नेव्हिगेशन अद्ययावत केले
- **Python Whisper (`foundry-local-whisper.py`):** अतिरिक्त ऑडिओ नमुने आणि सुधारित त्रुटी हाताळणीसह विस्तारले
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** वापरण्यासाठी पुन्हा लिहिले `model.createAudioClient()` सह `audioClient.transcribe()` मॅन्युअल ONNX Runtime सत्रांऐवजी
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** API सोबत स्थिर UI फाइल्सही उपलब्ध करून देण्यासाठी अद्ययावत केले
- **Zava C# कन्सोल (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU उपाय काढून टाकला (आता WinML पॅकेजद्वारे हाताळले जाते)
- **README.md:** कोड नमुना तक्ते आणि बॅकएंड जोडण्यांसह भाग 12 विभाग जोडला; भाग 13 विभाग जोडला; शिकण्याची उद्दिष्टे आणि प्रकल्प संरचना अद्ययावत केली
- **KNOWN-ISSUES.md:** सोडवलेली समस्या काढून टाकली #7 (C# SDK NPU मॉडेल प्रकार — आता WinML पॅकेजद्वारे हाताळला जातो). उर्वरित समस्यांचे क्रमांक #1–#6 असे केले. .NET SDK 10.0.104 सह पर्यावरण तपशील अद्ययावत केले
- **AGENTS.md:** नवीन `zava-creative-writer-local` नोंदींसह प्रकल्प संरचना वृक्ष अद्ययावत केला (`ui/`, `csharp-web/`, `server.mjs`); C# मुख्य पॅकेजेस आणि conditional TFM तपशील अद्ययावत केले
- **प्रयोगशाळा/part2-foundry-local-sdk.md:** अद्ययावत केलेले `.csproj` उदाहरण conditional TFM, परस्पर-वर्ज्य पॅकेज संदर्भ आणि स्पष्टीकरणात्मक टिपेसह संपूर्ण क्रॉस-प्लॅटफॉर्म पद्धत दाखवते

### पडताळणी केली
- तिन्ही C# प्रकल्प (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) Windows ARM64 वर यशस्वीपणे build होतात
- चॅट नमुना (`dotnet run chat`): मॉडेल खालीलप्रमाणे लोड होते `phi-3.5-mini-instruct-qnn-npu:1` WinML द्वारे/QNN — NPU प्रकार CPU fallback शिवाय थेट लोड होतो
- एजंट नमुना (`dotnet run agent`): बहु-टप्प्यांच्या संभाषणासह सुरुवातीपासून शेवटपर्यंत चालतो; exit code 0
- Foundry Local CLI v0.8.117 आणि .NET SDK 9.0.312 वरील SDK v0.9.0

---

## 2026-03-11 — कोड दुरुस्त्या, मॉडेल स्वच्छता, Mermaid आकृत्या आणि पडताळणी

### दुरुस्त केले
- **सर्व 21 कोड नमुने (7 Python, 7 JavaScript, 7 C#):** बाहेर पडताना OGA मेमरी लीकच्या सूचना दूर करण्यासाठी cleanup जोडले `model.unload()` / `unload_model()` / `model.UnloadAsync()` ज्ञात समस्या (csharp #4)
- **WhisperTranscription.cs/अस्थिर:** सापेक्ष मार्गाऐवजी `AppContext.BaseDirectory` निर्देशिका वरच्या दिशेने तपासून शोधणारा मार्ग वापरला `FindSamplesDirectory()` विश्वसनीयपणे `samples/audio` ज्ञात समस्या (csharp #7)
- **csharp.csproj/hardcoded:** स्वयंचलित शोधाच्या fallback ने बदलले; त्यासाठी `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` वापरले, ज्यामुळे `$(NETCoreSdkRuntimeIdentifier)` आता कोणत्याही प्लॅटफॉर्मवर `dotnet run` फ्लॅगशिवाय कार्य करते `-r` Foundry-Local ([बदलले#497](https://github.com/microsoft/Foundry-Local/issues/497))

### भाग 8
- **eval-चालित पुनरावृत्ती लूप ASCII बॉक्स आकृतीऐवजी रेंडर केलेल्या SVG प्रतिमेत रूपांतरित केला:** भाग 10
- **कंपायलेशन पाइपलाइन आकृती ASCII बाणांऐवजी रेंडर केलेल्या SVG प्रतिमेत रूपांतरित केली:** भाग 11
- **tool-calling flow आणि sequence आकृत्या रेंडर केलेल्या SVG प्रतिमांमध्ये रूपांतरित केल्या:** भाग 10
- **"कार्यशाळा पूर्ण":** विभाग भाग 11 मध्ये हलवला!अंतिम प्रयोगशाळा (; त्याऐवजी "पुढील पायऱ्या" लिंक दिली)KNOWN-ISSUES.md
- **CLI v0.8.117 नुसार सर्व समस्यांची पूर्ण पुनर्पडताळणी. सोडवलेल्या समस्या काढल्या: OGA मेमरी लीक:** cleanup जोडले (, Whisper मार्ग)FindSamplesDirectory (, HTTP 500 सतत inference)पुन्हा निर्माण करता आली नाही, (मर्यादा [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice आता यासह कार्य करते (आणि qwen2.5-0.5b वर विशिष्ट function targeting `"required"` . JS Whisper समस्या अद्ययावत केली — आता सर्व फाइल्स रिकामा)बायनरी आउटपुट देतात/v0.9.x मधील regression; तीव्रता Major केली (. अद्ययावत केले)4 C #RID साठी स्वयंचलित शोधाचा उपाय आणि# लिंक. 7 समस्या अद्याप खुल्या आहेत. [#497](https://github.com/microsoft/Foundry-Local/issues/497) javascript
- **foundry-local-whisper.mjs/cleanup व्हेरिएबलचे नाव दुरुस्त केले:** पडताळणी केली (`whisperModel` → `model`)

### Python:
- — cleanup सह यशस्वीपणे चालवले `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` JavaScript:
- — cleanup सह यशस्वीपणे चालवले `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` C
- 0 सूचना आणि 0 त्रुटींसह यशस्वी होते#: `dotnet build` net9.0 लक्ष्य (सर्व 7 Python फाइल्स syntax तपासणीत उत्तीर्ण)
- syntax check `py_compile` सर्व 7 JavaScript फाइल्स syntax पडताळणीत उत्तीर्ण
- syntax validation `node --check` 2026-03-10 — भाग 11: Tool Calling, SDK API विस्तार आणि मॉडेल व्याप्ती

---

## जोडले

### भाग 11: स्थानिक मॉडेल्ससह Tool Calling
- **— नवीन प्रयोग मार्गदर्शिका** ज्यात tool schema, बहु-टप्प्यांचा प्रवाह, अनेक tool calls, custom tools, ChatClient tool calling आणि (`labs/part11-tool-calling.md`) यांचा समावेश असलेले 8 सराव आहेत `tool_choice`
- **Python नमुना:** `python/foundry-local-tool-calling.py` — यासह tool calling `get_weather`/`get_population` OpenAI SDK वापरून tools
- **JavaScript नमुना:** `javascript/foundry-local-tool-calling.mjs` — SDK मधील नेटिव्ह `ChatClient` (`model.createChatClient()`)
- **C# नमुना:** `csharp/ToolCalling.cs` — वापरून tool calling `ChatTool.CreateFunctionTool()` OpenAI C# SDK सह
- **भाग 2, सराव 7:** नेटिव्ह `ChatClient` — `model.createChatClient()` (JS) आणि `model.GetChatClientAsync()` (C#) हे OpenAI SDK चे पर्याय म्हणून
- **भाग 2, सराव 8:** मॉडेल प्रकार आणि हार्डवेअर निवड — `selectVariant()`, `variants`, NPU प्रकारांचा तक्ता (7 मॉडेल्स)
- **भाग 2, सराव 9:** मॉडेल अपग्रेड आणि कॅटलॉग अद्ययावतीकरण — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **भाग 2, सराव 10:** तर्कशक्ती मॉडेल्स — `phi-4-mini-reasoning` सह `<think>` tag parsing ची उदाहरणे
- **भाग 3, सराव 4:** `createChatClient` OpenAI SDK चा पर्याय म्हणून; streaming callback पॅटर्नचे दस्तऐवजीकरण समाविष्ट
- **AGENTS.md:** Tool Calling, ChatClient आणि Reasoning Models साठी कोडिंग नियम जोडले

### बदलले
- **भाग 1:** मॉडेल कॅटलॉग विस्तारला — phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b आणि whisper-large-v3-turbo जोडले
- **भाग 2:** API संदर्भ तक्ते विस्तारले — जोडले `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **भाग 2:** नवीन सरावांसाठी जागा करण्यासाठी सराव 7-9 चे क्रमांक 10-13 केले
- **भाग 3:** नेटिव्ह ChatClient समाविष्ट करण्यासाठी Key Takeaways तक्ता अद्ययावत केला
- **README.md:** कोड नमुन्यांच्या तक्त्यासह भाग 11 विभाग जोडला; शिकण्याचे उद्दिष्ट जोडले #11; प्रकल्प संरचना वृक्ष अद्ययावत केला
- **csharp/Program.cs:** CLI router मध्ये case जोडला आणि मदत मजकूर अद्ययावत केला `toolcall` 2026-03-09 — SDK v0.9.0 अद्ययावतीकरण, ब्रिटिश इंग्रजी आणि पडताळणी

---

## बदलले

### सर्व कोड नमुने
- **Python, JavaScript, C (Foundry Local SDK v0.9.0 API वर अद्ययावत केले — दुरुस्त केले#):** गहाळ होते `await catalog.getModel()` (, अद्ययावत केले `await`)init पद्धती; endpoint शोध दुरुस्त केला `FoundryLocalManager` सर्व प्रयोग मार्गदर्शिका
- **भाग 1-10 (ब्रिटिश इंग्रजीत रूपांतरित केले):** colour, catalogue, optimised इत्यादी. (सर्व प्रयोग मार्गदर्शिका)
- **सर्व प्रयोगशाळा मार्गदर्शिका:** v0.9.0 API पृष्ठभागाशी जुळण्यासाठी SDK कोड उदाहरणे अद्ययावत केली
- **सर्व प्रयोगशाळा मार्गदर्शिका:** API संदर्भातील तक्ते आणि सरावाचे कोड ब्लॉक्स अद्ययावत केले
- **JavaScript मधील महत्त्वाची दुरुस्ती:** गहाळ `await` वर `catalog.getModel()` — एक `Promise` नसून `Model` ऑब्जेक्ट परत केला, ज्यामुळे पुढील प्रक्रियेत कोणतीही सूचना न देता अपयश आले

### प्रमाणित
- सर्व Python नमुने Foundry Local सेवेसह यशस्वीरीत्या चालतात
- सर्व JavaScript नमुने यशस्वीरीत्या चालतात (Node.js 18+)
- C# .NET 9.0 वर प्रकल्प बिल्ड होतो आणि चालतो (net8.0 SDK असेंब्लीमधून पुढील आवृत्त्यांशी सुसंगत)
- कार्यशाळेतील 29 फाइल्समध्ये बदल करून त्यांची पडताळणी केली

---

## फाइल अनुक्रमणिका

| फाइल | शेवटचे अद्यतन | वर्णन |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | मॉडेलची विस्तारित सूची |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | नवीन सराव 7–10, विस्तारित API तक्ते |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | नवीन सराव 4 (ChatClient), अद्ययावत निष्कर्ष |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश इंग्रजी |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश इंग्रजी |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश इंग्रजी |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश इंग्रजी |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid आकृती |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + ब्रिटिश इंग्रजी |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid आकृती, कार्यशाळा पूर्ण विभाग भाग 11 मध्ये हलवला |
| `labs/part11-tool-calling.md` | 2026-03-11 | नवीन प्रयोगशाळा, Mermaid आकृत्या, कार्यशाळा पूर्ण विभाग |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | नवीन: टूल कॉलिंग नमुना |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | नवीन: टूल कॉलिंग नमुना |
| `csharp/ToolCalling.cs` | 2026-03-10 | नवीन: टूल कॉलिंग नमुना |
| `csharp/Program.cs` | 2026-03-10 | जोडली `toolcall` CLI कमांड |
| `README.md` | 2026-03-10 | भाग 11, प्रकल्पाची रचना |
| `AGENTS.md` | 2026-03-10 | टूल कॉलिंग + ChatClient पद्धती |
| `KNOWN-ISSUES.md` | 2026-03-11 | निराकरण झालेली समस्या काढून टाकली #7, 6 उघड्या समस्या शिल्लक |
| `csharp/csharp.csproj` | 2026-03-11 | क्रॉस-प्लॅटफॉर्म TFM, WinML/बेस SDK सशर्त संदर्भ |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | क्रॉस-प्लॅटफॉर्म TFM, RID स्वयंशोध |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | क्रॉस-प्लॅटफॉर्म TFM, RID स्वयंशोध |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU try काढून टाकले/catch पर्यायी उपाय |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU try काढून टाकले/catch पर्यायी उपाय |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU try काढून टाकले/catch पर्यायी उपाय |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU try काढून टाकले/catch पर्यायी उपाय |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU try काढून टाकले/catch पर्यायी उपाय |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | क्रॉस-प्लॅटफॉर्म .csproj उदाहरण |
| `AGENTS.md` | 2026-03-11 | अद्ययावत C# पॅकेजेस आणि TFM तपशील |
| `CHANGELOG.md` | 2026-03-11 | ही फाइल |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->