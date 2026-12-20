<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local कार्यशाळा - डिव्हाइसवर AI अॅप्स तयार करा

तुमच्या स्वतःच्या मशीनवर भाषा मॉडेल्स चालवण्यासाठी आणि यांसह बुद्धिमान अॅप्लिकेशन्स तयार करण्यासाठीची प्रत्यक्ष कार्यशाळा [Foundry Local](https://foundrylocal.ai) आणि [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local म्हणजे काय?** Foundry Local हे एक हलके रनटाइम आहे, जे तुम्हाला भाषा मॉडेल्स पूर्णपणे तुमच्या हार्डवेअरवर डाउनलोड, व्यवस्थापित आणि सर्व्ह करू देते. ते **OpenAI-सुसंगत API** उपलब्ध करून देते, त्यामुळे OpenAI शी संवाद साधणारे कोणतेही टूल किंवा SDK कनेक्ट होऊ शकते - क्लाउड खात्याची आवश्यकता नाही.

### 🌐 बहुभाषिक समर्थन

#### GitHub Action द्वारे समर्थित (स्वयंचलित आणि नेहमी अद्ययावत)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बल्गेरियन](../bg/README.md) | [बर्मी (म्यानमार)](../my/README.md) | [चिनी (सरलीकृत)](../zh-CN/README.md) | [चिनी (पारंपरिक, हाँगकाँग)](../zh-HK/README.md) | [चिनी (पारंपरिक, मकाओ)](../zh-MO/README.md) | [चिनी (पारंपरिक, तैवान)](../zh-TW/README.md) | [क्रोएशियन](../hr/README.md) | [चेक](../cs/README.md) | [डॅनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियन](../et/README.md) | [फिनिश](../fi/README.md) | [फ्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](../hi/README.md) | [हंगेरियन](../hu/README.md) | [इंडोनेशियन](../id/README.md) | [इटालियन](../it/README.md) | [जपानी](../ja/README.md) | [कन्नड](../kn/README.md) | [ख्मेर](../km/README.md) | [कोरियन](../ko/README.md) | [लिथुआनियन](../lt/README.md) | [मलय](../ms/README.md) | [मल्याळम](../ml/README.md) | [मराठी](./README.md) | [नेपाळी](../ne/README.md) | [नायजेरियन पिड्जिन](../pcm/README.md) | [नॉर्वेजियन](../no/README.md) | [फारसी (फारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पोर्तुगीज (ब्राझील)](../pt-BR/README.md) | [पोर्तुगीज (पोर्तुगाल)](../pt-PT/README.md) | [पंजाबी (गुरुमुखी)](../pa/README.md) | [रोमानियन](../ro/README.md) | [रशियन](../ru/README.md) | [सर्बियन (सिरिलिक)](../sr/README.md) | [स्लोव्हाक](../sk/README.md) | [स्लोव्हेनियन](../sl/README.md) | [स्पॅनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [टागालॉग (फिलिपिनो)](../tl/README.md) | [तमिळ](../ta/README.md) | [तेलुगू](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [युक्रेनियन](../uk/README.md) | [उर्दू](../ur/README.md) | [व्हिएतनामी](../vi/README.md)

> **स्थानिक क्लोन करणे पसंत आहे?**
>
> या रिपॉझिटरीमध्ये 50 हून अधिक भाषांतील भाषांतरे आहेत, ज्यामुळे डाउनलोडचा आकार लक्षणीयरीत्या वाढतो. भाषांतरांशिवाय क्लोन करण्यासाठी sparse checkout वापरा:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> यामुळे अभ्यासक्रम पूर्ण करण्यासाठी आवश्यक असलेल्या सर्व गोष्टी मिळतात आणि डाउनलोडही खूप जलद होते.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## अध्ययनाची उद्दिष्टे

या कार्यशाळेच्या अखेरीस तुम्ही हे करू शकाल:

| # | उद्दिष्ट |
|---|-----------|
| 1 | Foundry Local स्थापित करणे आणि CLI वापरून मॉडेल्स व्यवस्थापित करणे |
| 2 | प्रोग्रामद्वारे मॉडेल्स व्यवस्थापित करण्यासाठी Foundry Local SDK API मध्ये प्रावीण्य मिळवणे |
| 3 | Python, JavaScript आणि C वापरून स्थानिक इन्फरन्स सर्व्हरशी कनेक्ट करणे# SDKs |
| 4 | Retrieval-Augmented Generation (RAG) पाइपलाइन तयार करणे, जी उत्तरांना तुमच्या स्वतःच्या डेटाचा आधार देते |
| 5 | कायमस्वरूपी सूचना आणि व्यक्तिमत्त्वांसह AI एजंट तयार करणे |
| 6 | फीडबॅक लूप्ससह बहु-एजंट कार्यप्रवाहांचे संयोजन करणे |
| 7 | उत्पादन-स्तरावरील कॅपस्टोन अॅप - Zava Creative Writer - पाहणे |
| 8 | गोल्डन डेटासेट्स आणि LLM-as-judge स्कोअरिंग वापरून मूल्यमापन फ्रेमवर्क तयार करणे |
| 9 | Whisper वापरून ऑडिओचे लिप्यंतरण करणे - Foundry Local SDK वापरून डिव्हाइसवरच भाषणाचे मजकुरात रूपांतर |
| 10 | ONNX Runtime GenAI आणि Foundry Local वापरून सानुकूल किंवा Hugging Face मॉडेल्स कंपाइल करून चालवणे |
| 11 | टूल-कॉलिंग पॅटर्न वापरून स्थानिक मॉडेल्सना बाह्य फंक्शन्स कॉल करण्याची सुविधा देणे |
| 12 | रिअल-टाइम स्ट्रीमिंगसह Zava Creative Writer साठी ब्राउझर-आधारित UI तयार करणे |

---

## पूर्वतयारी

| आवश्यकता | तपशील |
|-------------|---------|
| **हार्डवेअर** | मॉडेल आणि एक्झिक्युशन प्रोव्हायडरनुसार आवश्यकता बदलतात; निवडलेल्या प्रकारासाठी पुरेशी मेमरी आणि डिस्क जागा ठेवा. |
| **OS** | Windows, Apple silicon वरील macOS किंवा समर्थित Linux. पहा [समर्थित प्लॅटफॉर्म्स](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | याद्वारे स्थापित करा `winget install Microsoft.FoundryLocal` (Windows) किंवा `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). स्थापना तपशीलांसाठी पहा [CLI संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) आणि [रिलीजेस](https://github.com/microsoft/Foundry-Local/releases) . |
| **भाषा रनटाइम** | **Python 3.11–3.14**, **.NET 10 SDK**, किंवा **Node.js 22+**, तुम्ही निवडलेल्या ट्रॅकनुसार |
| **Git** | ही रिपॉझिटरी क्लोन करण्यासाठी |

---

## सुरुवात करणे

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| भाषा | जलद प्रारंभ |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## कार्यशाळेचे भाग

### भाग 1: Foundry Local ची सुरुवात

**प्रयोगशाळा मार्गदर्शक:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local म्हणजे काय आणि ते कसे कार्य करते
- Windows आणि macOS वर CLI स्थापित करणे
- मॉडेल्स पाहणे - यादी करणे, डाउनलोड करणे, चालवणे
- मॉडेल उपनामे आणि डायनॅमिक पोर्ट्स समजून घेणे

---

### भाग 2: Foundry Local SDK चा सखोल अभ्यास

**प्रयोगशाळा मार्गदर्शक:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- अॅप्लिकेशन विकासासाठी CLI ऐवजी SDK का वापरावे
- Python, JavaScript आणि C साठी सध्याचे SDK पॅटर्न्स#
- सेवा व्यवस्थापन, कॅटलॉग ब्राउझिंग, मॉडेल लाइफसायकल (डाउनलोड, लोड, अनलोड)
- जलद प्रारंभाचे पॅटर्न्स: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- मॉडेल मेटाडेटा, उपनामे आणि हार्डवेअरवर अवलंबून प्रकार निवड

---

### भाग 3: SDKs आणि APIs

**प्रयोगशाळा मार्गदर्शक:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Python, JavaScript आणि C मधून Foundry Local शी कनेक्ट करणे#
- प्रोग्रामद्वारे सेवा व्यवस्थापित करण्यासाठी Foundry Local SDK वापरणे
- OpenAI-सुसंगत API द्वारे चॅट पूर्णत्वांचे स्ट्रीमिंग
- प्रत्येक भाषेसाठी SDK मेथड संदर्भ

**कोड नमुने:**

| भाषा | फाइल | वर्णन |
|----------|------|-------------|
| Python | `python/foundry-local.py` | मूलभूत स्ट्रीमिंग चॅट |
| C# | `csharp/BasicChat.cs` | .NET सह स्ट्रीमिंग चॅट |
| JavaScript | `javascript/foundry-local.mjs` | Node.js सह स्ट्रीमिंग चॅट |

---

### भाग 4: Retrieval-Augmented Generation (RAG)

**प्रयोगशाळा मार्गदर्शक:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG म्हणजे काय आणि ते महत्त्वाचे का आहे
- मेमरीमधील नॉलेज बेस तयार करणे
- स्कोअरिंगसह कीवर्ड-ओव्हरलॅप पुनर्प्राप्ती
- आधारयुक्त सिस्टम प्रॉम्प्ट्स तयार करणे
- डिव्हाइसवर संपूर्ण RAG पाइपलाइन चालवणे

**कोड नमुने:**

| भाषा | फाइल |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### भाग 5: AI एजंट तयार करणे

**प्रयोगशाळा मार्गदर्शक:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- AI एजंट म्हणजे काय (कच्च्या LLM कॉलच्या तुलनेत)
- पॅटर्न आणि Microsoft Agent Framework `ChatAgent` पॅटर्न आणि Microsoft Agent Framework
- सिस्टम सूचना, व्यक्तिमत्त्वे आणि अनेक टप्प्यांतील संभाषणे
- संरचित आउटपुट (JSON) एजंट्सकडून

**कोड नमुने:**

| भाषा | फाइल | वर्णन |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent Framework सह एकल एजंट |
| C# | `csharp/SingleAgent.cs` | एकल एजंट (ChatAgent पॅटर्न) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | एकल एजंट (ChatAgent पॅटर्न) |

---

### भाग 6: बहु-एजंट कार्यप्रवाह

**प्रयोगशाळा मार्गदर्शक:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- बहु-एजंट पाइपलाइन्स: संशोधक → लेखक → संपादक
- अनुक्रमिक संयोजन आणि फीडबॅक लूप्स
- सामायिक कॉन्फिगरेशन आणि संरचित हस्तांतरण
- तुमचा स्वतःचा बहु-एजंट कार्यप्रवाह तयार करणे

**कोड नमुने:**

| भाषा | फाइल | वर्णन |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | तीन-एजंट पाइपलाइन |
| C# | `csharp/MultiAgent.cs` | तीन-एजंट पाइपलाइन |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | तीन-एजंट पाइपलाइन |

---

### भाग 7: Zava Creative Writer - कॅपस्टोन अॅप्लिकेशन

**प्रयोगशाळा मार्गदर्शक:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- 4 विशेषीकृत एजंट्स असलेले उत्पादन-शैलीतील बहु-एजंट अॅप
- मूल्यमापक-चालित फीडबॅक लूप्ससह अनुक्रमिक पाइपलाइन
- स्ट्रीमिंग आउटपुट, उत्पादन कॅटलॉग शोध, संरचित JSON हस्तांतरण
- Python मधील संपूर्ण अंमलबजावणी (FastAPI), JavaScript (Node.js CLI), आणि C# (.NET कन्सोल)

**कोड नमुने:**

| भाषा | डिरेक्टरी | वर्णन |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | ऑर्केस्ट्रेटरसह FastAPI वेब सेवा |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI अॅप्लिकेशन |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 कन्सोल अॅप्लिकेशन |

---

### भाग 8: मूल्यमापन-आधारित विकास

**प्रयोगशाळा मार्गदर्शक:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- गोल्डन डेटासेट्स वापरून AI एजंट्ससाठी पद्धतशीर मूल्यमापन फ्रेमवर्क तयार करा
- नियम-आधारित तपासण्या (लांबी, कीवर्ड कव्हरेज, प्रतिबंधित संज्ञा) + LLM-as-judge स्कोअरिंग
- एकत्रित स्कोअरकार्ड्ससह प्रॉम्प्ट प्रकारांची शेजारी-शेजारी तुलना
- भाग 7 मधील Zava Editor एजंट पॅटर्नचा विस्तार करून ऑफलाइन चाचणी संच तयार करते
- Python, JavaScript आणि C# ट्रॅक्स

**कोड नमुने:**

| भाषा | फाइल | वर्णन |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | मूल्यमापन फ्रेमवर्क |
| C# | `csharp/AgentEvaluation.cs` | मूल्यमापन फ्रेमवर्क |
| JavaScript | `javascript/foundry-local-eval.mjs` | मूल्यमापन फ्रेमवर्क |

---

### भाग 9: Whisper वापरून आवाजाचे लिप्यंतरण

**प्रयोगशाळा मार्गदर्शक:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- स्थानिक पातळीवर चालणाऱ्या OpenAI Whisper चा वापर करून भाषणाचे मजकुरात लिप्यंतरण
- गोपनीयतेला प्राधान्य देणारी ऑडिओ प्रक्रिया - ऑडिओ कधीही तुमचे डिव्हाइस सोडत नाही
- Python, JavaScript आणि C# ट्रॅक्स; JavaScript नमुन्यात नेटिव्ह `AudioSession`
- प्रत्यक्ष सरावासाठी Zava-थीम असलेल्या नमुना ऑडिओ फाइल्स समाविष्ट आहेत

**कोड नमुने:**

| भाषा | फाइल | वर्णन |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper आवाज लिप्यंतरण |
| C# | `csharp/WhisperTranscription.cs` | Whisper आवाज प्रतिलेखन |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper आवाज प्रतिलेखन |

> **टीप:** या नमुन्यांमध्ये Whisper मॉडेल डाउनलोड आणि लोड करण्यासाठी Foundry Local SDK वापरले आहे, त्यानंतर नेटिव्ह ऑडिओ सत्रे किंवा क्लायंट वापरून प्रतिलेखन केले आहे. उपलब्ध Whisper उपनावे पाहण्यासाठी कॅटलॉग तपासा. मॉडेल डाउनलोडसाठी इंटरनेट कनेक्शन आवश्यक आहे; अनुमान स्थानिक पातळीवर चालते.

---

### भाग 10: कस्टम किंवा Hugging Face मॉडेल वापरणे

**लॅब मार्गदर्शिका:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ONNX Runtime GenAI model builder वापरून Hugging Face मॉडेलचे ऑप्टिमाइझ केलेल्या ONNX स्वरूपात संकलन
- हार्डवेअर-विशिष्ट संकलन (CPU, NVIDIA GPU, DirectML, WebGPU) आणि क्वांटायझेशन (int4, fp16, bf16)
- Foundry Local साठी chat-template कॉन्फिगरेशन फाइल तयार करणे
- संकलित मॉडेल Foundry Local कॅशमध्ये जोडणे
- CLI, REST API आणि OpenAI SDK द्वारे कस्टम मॉडेल चालवणे
- संदर्भ उदाहरण: Qwen चे संकलन/Qwen3-0.6B सुरुवातीपासून शेवटपर्यंत

---

### भाग 11: स्थानिक मॉडेलसह टूल कॉलिंग

**लॅब मार्गदर्शिका:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- स्थानिक मॉडेलना बाह्य फंक्शन कॉल करण्याची सुविधा द्या (टूल/फंक्शन कॉलिंग)
- OpenAI फंक्शन-कॉलिंग स्वरूप वापरून टूल स्कीमा परिभाषित करा
- अनेक टप्प्यांतील टूल-कॉलिंग संभाषणाचा प्रवाह हाताळा
- टूल कॉल स्थानिक पातळीवर कार्यान्वित करा आणि परिणाम मॉडेलला परत द्या
- टूल कॉलिंग वापरण्यापूर्वी मॉडेलची क्षमता तपासा
- टूल कॉलिंगसाठी OpenAI-सुसंगत क्लायंट वापरा

**कोड नमुने:**

| भाषा | फाइल | वर्णन |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | हवामान साधनांसह टूल कॉलिंग/लोकसंख्या साधने |
| C# | `csharp/ToolCalling.cs` | .NET सह टूल कॉलिंग |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | OpenAI क्लायंटसह टूल कॉलिंग |

---

### भाग 12: Zava Creative Writer साठी वेब UI तयार करणे

**लॅब मार्गदर्शिका:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writer मध्ये ब्राउझर-आधारित फ्रंट एंड जोडा
- Python वापरून सामायिक UI सर्व्ह करा (FastAPI), JavaScript (Node.js HTTP), आणि C# (ASP.NET Core)
- Fetch API आणि ReadableStream वापरून ब्राउझरमध्ये स्ट्रीमिंग NDJSON वापरा
- थेट एजंट-स्थिती बॅज आणि लेखाचा मजकूर रिअल टाइममध्ये स्ट्रीम करणे

**कोड (सामायिक UI):**

| फाइल | वर्णन |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | पृष्ठ मांडणी |
| `zava-creative-writer-local/ui/style.css` | स्टाइलिंग |
| `zava-creative-writer-local/ui/app.js` | स्ट्रीम रीडर आणि DOM अपडेट लॉजिक |

**बॅकएंडमधील भर:**

| भाषा | फाइल | वर्णन |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | स्थिर UI सर्व्ह करण्यासाठी अद्ययावत केले |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | ऑर्केस्ट्रेटरभोवती नवीन HTTP सर्व्हर |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | नवीन ASP.NET Core मिनिमल API प्रोजेक्ट |

---

### भाग 13: कार्यशाळा पूर्ण

**लॅब मार्गदर्शिका:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- तुम्ही सर्व 12 भागांमध्ये तयार केलेल्या गोष्टींचा सारांश
- तुमचे अनुप्रयोग अधिक विस्तारित करण्यासाठी पुढील कल्पना
- संसाधने आणि दस्तऐवजीकरणाच्या लिंक्स

---

## प्रोजेक्टची रचना

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## संसाधने

| संसाधन | लिंक |
|----------|------|
| Foundry Local वेबसाइट | [foundrylocal.ai](https://foundrylocal.ai) |
| मॉडेल कॅटलॉग | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| सुरुवात करण्यासाठी मार्गदर्शिका | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK संदर्भ | [Microsoft Learn - SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## परवाना

या प्रोजेक्टचा परवाना [MIT परवाना](../../LICENSE).

---

**आनंदाने तयार करा! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->