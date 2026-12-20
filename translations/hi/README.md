<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local कार्यशाला - डिवाइस पर AI ऐप बनाएँ

अपने कंप्यूटर पर भाषा मॉडल चलाने और इनके साथ बुद्धिमान ऐप बनाने की व्यावहारिक कार्यशाला: [Foundry Local](https://foundrylocal.ai) और [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local क्या है?** Foundry Local एक हल्का रनटाइम है, जिससे आप भाषा मॉडल पूरी तरह अपने हार्डवेयर पर डाउनलोड, प्रबंधित और सर्व कर सकते हैं। यह **OpenAI-संगत API** उपलब्ध कराता है, इसलिए OpenAI के साथ काम करने वाला कोई भी टूल या SDK इससे जुड़ सकता है—क्लाउड खाते की आवश्यकता नहीं।

### 🌐 बहुभाषी समर्थन

#### GitHub Action के ज़रिए समर्थित (स्वचालित और हमेशा नवीनतम)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बल्गेरियाई](../bg/README.md) | [बर्मी (म्यांमार)](../my/README.md) | [चीनी (सरलीकृत)](../zh-CN/README.md) | [चीनी (पारंपरिक, हांगकांग)](../zh-HK/README.md) | [चीनी (पारंपरिक, मकाऊ)](../zh-MO/README.md) | [चीनी (पारंपरिक, ताइवान)](../zh-TW/README.md) | [क्रोएशियाई](../hr/README.md) | [चेक](../cs/README.md) | [डेनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियाई](../et/README.md) | [फ़िनिश](../fi/README.md) | [फ़्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [यूनानी](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](./README.md) | [हंगेरियाई](../hu/README.md) | [इंडोनेशियाई](../id/README.md) | [इतालवी](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड़](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाई](../ko/README.md) | [लिथुआनियाई](../lt/README.md) | [मलय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](../ne/README.md) | [नाइजीरियाई पिजिन](../pcm/README.md) | [नॉर्वेजियन](../no/README.md) | [फ़ारसी (फ़ारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पुर्तगाली (ब्राज़ील)](../pt-BR/README.md) | [पुर्तगाली (पुर्तगाल)](../pt-PT/README.md) | [पंजाबी (गुरमुखी)](../pa/README.md) | [रोमानियाई](../ro/README.md) | [रूसी](../ru/README.md) | [सर्बियाई (सिरिलिक)](../sr/README.md) | [स्लोवाक](../sk/README.md) | [स्लोवेनियाई](../sl/README.md) | [स्पैनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [टैगालोग (फ़िलिपीनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [यूक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [वियतनामी](../vi/README.md)

> **स्थानीय रूप से क्लोन करना पसंद करेंगे?**
>
> इस रिपॉज़िटरी में 50 से अधिक भाषाओं के अनुवाद शामिल हैं, जिससे डाउनलोड का आकार काफ़ी बढ़ जाता है। अनुवादों के बिना क्लोन करने के लिए sparse checkout का उपयोग करें:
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
> इससे आपको पाठ्यक्रम पूरा करने के लिए आवश्यक सब कुछ बहुत तेज़ डाउनलोड के साथ मिल जाएगा।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## अधिगम के उद्देश्य

इस कार्यशाला के अंत तक आप ये कर सकेंगे:

| # | उद्देश्य |
|---|-----------|
| 1 | Foundry Local इंस्टॉल करना और CLI से मॉडल प्रबंधित करना |
| 2 | प्रोग्राम के ज़रिए मॉडल प्रबंधन के लिए Foundry Local SDK API में दक्षता हासिल करना |
| 3 | Python, JavaScript और C का उपयोग करके स्थानीय इन्फ़रेंस सर्वर से जुड़ना# SDKs |
| 4 | Retrieval-Augmented Generation बनाना (RAG) पाइपलाइन, जो आपके अपने डेटा पर आधारित उत्तर देती है |
| 5 | स्थायी निर्देशों और व्यक्तित्व वाले AI एजेंट बनाना |
| 6 | फ़ीडबैक लूप के साथ बहु-एजेंट वर्कफ़्लो का समन्वय करना |
| 7 | प्रोडक्शन के लिए तैयार कैपस्टोन ऐप—Zava Creative Writer—को एक्सप्लोर करना |
| 8 | गोल्डन डेटासेट और LLM-as-judge स्कोरिंग के साथ मूल्यांकन फ़्रेमवर्क बनाना |
| 9 | Whisper से ऑडियो ट्रांसक्राइब करना—Foundry Local SDK का उपयोग करके डिवाइस पर स्पीच-टू-टेक्स्ट |
| 10 | ONNX Runtime GenAI और Foundry Local के साथ कस्टम या Hugging Face मॉडल कंपाइल और चलाना |
| 11 | टूल-कॉलिंग पैटर्न से स्थानीय मॉडल को बाहरी फ़ंक्शन कॉल करने में सक्षम बनाना |
| 12 | रीयल-टाइम स्ट्रीमिंग के साथ Zava Creative Writer के लिए ब्राउज़र-आधारित UI बनाना |

---

## पूर्वापेक्षाएँ

| आवश्यकता | विवरण |
|-------------|---------|
| **हार्डवेयर** | आवश्यकताएँ मॉडल और निष्पादन प्रदाता के अनुसार अलग-अलग होती हैं; चुने गए वेरिएंट के लिए पर्याप्त मेमोरी और डिस्क स्थान रखें। |
| **OS** | Windows, Apple silicon वाले macOS, या समर्थित Linux। देखें [समर्थित प्लेटफ़ॉर्म](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | इंस्टॉल करें `winget install Microsoft.FoundryLocal` (Windows) या `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS)देखें [CLI संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) और [रिलीज़](https://github.com/microsoft/Foundry-Local/releases) इंस्टॉलेशन के विवरण के लिए। |
| **भाषा रनटाइम** | **Python 3.11–3.14**, **.NET 10 SDK**, या **Node.js 22+**, आपके चुने हुए ट्रैक के आधार पर |
| **Git** | इस रिपॉज़िटरी को क्लोन करने के लिए |

---

## शुरू करें

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| भाषा | त्वरित शुरुआत |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## कार्यशाला के भाग

### भाग 1: Foundry Local के साथ शुरुआत

**लैब गाइड:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local क्या है और यह कैसे काम करता है
- Windows और macOS पर CLI इंस्टॉल करना
- मॉडल एक्सप्लोर करना—सूची देखना, डाउनलोड करना, चलाना
- मॉडल उपनाम और डायनामिक पोर्ट समझना

---

### भाग 2: Foundry Local SDK की गहन जानकारी

**लैब गाइड:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- ऐप विकास के लिए CLI के बजाय SDK का उपयोग क्यों करें
- Python, JavaScript और C के लिए मौजूदा SDK पैटर्न#
- सेवा प्रबंधन, कैटलॉग ब्राउज़ करना, मॉडल लाइफ़साइकल (डाउनलोड करना, लोड करना, अनलोड करना)
- त्वरित शुरुआत के पैटर्न: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- मॉडल मेटाडेटा, उपनाम और हार्डवेयर-निर्भर वेरिएंट चयन

---

### भाग 3: SDKs और APIs

**लैब गाइड:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Python, JavaScript और C से Foundry Local से जुड़ना#
- सेवा को प्रोग्राम के ज़रिए प्रबंधित करने के लिए Foundry Local SDK का उपयोग करना
- OpenAI-संगत API के ज़रिए चैट कंप्लीशन स्ट्रीम करना
- हर भाषा के लिए SDK मेथड संदर्भ

**कोड के नमूने:**

| भाषा | फ़ाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local.py` | बुनियादी स्ट्रीमिंग चैट |
| C# | `csharp/BasicChat.cs` | .NET के साथ स्ट्रीमिंग चैट |
| JavaScript | `javascript/foundry-local.mjs` | Node.js के साथ स्ट्रीमिंग चैट |

---

### भाग 4: Retrieval-Augmented Generation (RAG)

**लैब गाइड:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG क्या है और यह क्यों महत्वपूर्ण है
- मेमोरी में नॉलेज बेस बनाना
- स्कोरिंग के साथ कीवर्ड-ओवरलैप रिट्रीवल
- आधारयुक्त सिस्टम प्रॉम्प्ट तैयार करना
- डिवाइस पर पूरी RAG पाइपलाइन चलाना

**कोड के नमूने:**

| भाषा | फ़ाइल |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### भाग 5: AI एजेंट बनाना

**लैब गाइड:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- AI एजेंट क्या है (एक साधारण LLM कॉल की तुलना में)
- पैटर्न और Microsoft Agent Framework `ChatAgent` पैटर्न और Microsoft Agent Framework
- सिस्टम निर्देश, व्यक्तित्व और कई चरणों वाली बातचीत
- संरचित आउटपुट (JSON) एजेंटों से

**कोड के नमूने:**

| भाषा | फ़ाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent Framework के साथ एकल एजेंट |
| C# | `csharp/SingleAgent.cs` | एकल एजेंट (ChatAgent पैटर्न) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | एकल एजेंट (ChatAgent पैटर्न) |

---

### भाग 6: बहु-एजेंट वर्कफ़्लो

**लैब गाइड:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- बहु-एजेंट पाइपलाइन: शोधकर्ता → लेखक → संपादक
- क्रमिक समन्वय और फ़ीडबैक लूप
- साझा कॉन्फ़िगरेशन और संरचित हैंड-ऑफ़
- अपना बहु-एजेंट वर्कफ़्लो डिज़ाइन करना

**कोड के नमूने:**

| भाषा | फ़ाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | तीन-एजेंट पाइपलाइन |
| C# | `csharp/MultiAgent.cs` | तीन-एजेंट पाइपलाइन |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | तीन-एजेंट पाइपलाइन |

---

### भाग 7: Zava Creative Writer - कैपस्टोन ऐप

**लैब गाइड:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- 4 विशिष्ट एजेंटों वाला प्रोडक्शन-शैली का बहु-एजेंट ऐप
- मूल्यांकनकर्ता-संचालित फ़ीडबैक लूप के साथ क्रमिक पाइपलाइन
- स्ट्रीमिंग आउटपुट, उत्पाद कैटलॉग खोज, संरचित JSON हैंड-ऑफ़
- Python में पूर्ण कार्यान्वयन (FastAPI), JavaScript (Node.js CLI)और C# (.NET कंसोल)

**कोड के नमूने:**

| भाषा | डायरेक्टरी | विवरण |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | ऑर्केस्ट्रेटर के साथ FastAPI वेब सेवा |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI ऐप्लिकेशन |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 कंसोल ऐप्लिकेशन |

---

### भाग 8: मूल्यांकन-आधारित विकास

**लैब गाइड:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- गोल्डन डेटासेट का उपयोग करके AI एजेंटों के लिए व्यवस्थित मूल्यांकन फ़्रेमवर्क बनाएँ
- नियम-आधारित जाँच (लंबाई, कीवर्ड कवरेज, निषिद्ध शब्द) + LLM-as-judge स्कोरिंग
- कुल स्कोरकार्ड के साथ प्रॉम्प्ट वेरिएंट की अगल-बगल तुलना
- भाग 7 के Zava Editor एजेंट पैटर्न को ऑफ़लाइन टेस्ट सूट में विस्तारित करता है
- Python, JavaScript और C# ट्रैक

**कोड के नमूने:**

| भाषा | फ़ाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | मूल्यांकन फ़्रेमवर्क |
| C# | `csharp/AgentEvaluation.cs` | मूल्यांकन फ़्रेमवर्क |
| JavaScript | `javascript/foundry-local-eval.mjs` | मूल्यांकन फ़्रेमवर्क |

---

### भाग 9: Whisper से वॉइस ट्रांसक्रिप्शन

**लैब गाइड:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- स्थानीय रूप से चल रहे OpenAI Whisper का उपयोग करके स्पीच-टू-टेक्स्ट ट्रांसक्रिप्शन
- गोपनीयता-प्रथम ऑडियो प्रोसेसिंग—ऑडियो कभी भी आपके डिवाइस से बाहर नहीं जाता
- Python, JavaScript और C# ट्रैक; JavaScript नमूने में नेटिव `AudioSession`
- इसमें अभ्यास के लिए Zava-थीम वाली नमूना ऑडियो फ़ाइलें शामिल हैं

**कोड के नमूने:**

| भाषा | फ़ाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper वॉइस ट्रांसक्रिप्शन |
| C# | `csharp/WhisperTranscription.cs` | Whisper वॉइस ट्रांसक्रिप्शन |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper वॉइस ट्रांसक्रिप्शन |

> **नोट:** इन उदाहरणों में Whisper मॉडल डाउनलोड और लोड करने के लिए Foundry Local SDK का उपयोग किया जाता है, फिर नेटिव ऑडियो सत्रों या क्लाइंट के माध्यम से ट्रांसक्रिप्शन किया जाता है। उपलब्ध Whisper उपनामों के लिए कैटलॉग देखें। मॉडल डाउनलोड करने के लिए इंटरनेट कनेक्शन आवश्यक है; अनुमान स्थानीय रूप से चलता है।

---

### भाग 10: कस्टम या Hugging Face मॉडल का उपयोग

**लैब गाइड:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ONNX Runtime GenAI मॉडल बिल्डर का उपयोग करके Hugging Face मॉडल को अनुकूलित ONNX फ़ॉर्मैट में कंपाइल करना
- हार्डवेयर-विशिष्ट कंपाइलेशन (CPU, NVIDIA GPU, DirectML, WebGPU) और क्वांटाइज़ेशन (int4, fp16, bf16)
- Foundry Local के लिए चैट-टेम्पलेट कॉन्फ़िगरेशन फ़ाइलें बनाना
- कंपाइल किए गए मॉडल को Foundry Local कैश में जोड़ना
- CLI, REST API और OpenAI SDK के ज़रिए कस्टम मॉडल चलाना
- संदर्भ उदाहरण: Qwen को कंपाइल करना/Qwen3-0.6B का शुरू से अंत तक उदाहरण

---

### भाग 11: स्थानीय मॉडलों के साथ टूल कॉलिंग

**लैब गाइड:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- स्थानीय मॉडलों को बाहरी फ़ंक्शन कॉल करने में सक्षम बनाएँ (टूल/फ़ंक्शन कॉलिंग)
- OpenAI फ़ंक्शन-कॉलिंग फ़ॉर्मैट का उपयोग करके टूल स्कीमा परिभाषित करें
- मल्टी-टर्न टूल-कॉलिंग वार्तालाप प्रवाह को संभालें
- टूल कॉल स्थानीय रूप से निष्पादित करें और परिणाम मॉडल को लौटाएँ
- टूल कॉलिंग का उपयोग करने से पहले मॉडल की क्षमताएँ जाँचें
- टूल कॉलिंग के लिए OpenAI-संगत क्लाइंट का उपयोग करें

**कोड नमूने:**

| भाषा | फ़ाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | मौसम और जनसंख्या टूल के साथ टूल कॉलिंग/जनसंख्या टूल |
| C# | `csharp/ToolCalling.cs` | .NET के साथ टूल कॉलिंग |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | OpenAI क्लाइंट के साथ टूल कॉलिंग |

---

### भाग 12: Zava Creative Writer के लिए वेब UI बनाना

**लैब गाइड:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writer में ब्राउज़र-आधारित फ़्रंट एंड जोड़ें
- साझा UI को Python से सर्व करें (FastAPI), JavaScript (Node.js HTTP), और C# (ASP.NET Core)
- Fetch API और ReadableStream के साथ ब्राउज़र में स्ट्रीमिंग NDJSON का उपयोग करें
- लाइव एजेंट स्थिति बैज और लेख के टेक्स्ट की रीयल-टाइम स्ट्रीमिंग

**कोड (साझा UI):**

| फ़ाइल | विवरण |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | पेज लेआउट |
| `zava-creative-writer-local/ui/style.css` | स्टाइलिंग |
| `zava-creative-writer-local/ui/app.js` | स्ट्रीम रीडर और DOM अपडेट लॉजिक |

**बैकएंड में किए गए बदलाव:**

| भाषा | फ़ाइल | विवरण |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | स्टैटिक UI सर्व करने के लिए अपडेट किया गया |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | ऑर्केस्ट्रेटर को रैप करने वाला नया HTTP सर्वर |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | नया ASP.NET Core मिनिमल API प्रोजेक्ट |

---

### भाग 13: वर्कशॉप पूर्ण

**लैब गाइड:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- सभी 12 भागों में आपने जो बनाया, उसका सारांश
- अपने अनुप्रयोगों को विस्तारित करने के लिए आगे के विचार
- संसाधनों और दस्तावेज़ों के लिंक

---

## प्रोजेक्ट संरचना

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

## संसाधन

| संसाधन | लिंक |
|----------|------|
| Foundry Local वेबसाइट | [foundrylocal.ai](https://foundrylocal.ai) |
| मॉडल कैटलॉग | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| शुरुआत करने की गाइड | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK संदर्भ | [Microsoft Learn - SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## लाइसेंस

इस प्रोजेक्ट को निम्नलिखित लाइसेंस के अंतर्गत लाइसेंस दिया गया है [MIT लाइसेंस](../../LICENSE).

---

**बनाते रहें! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->