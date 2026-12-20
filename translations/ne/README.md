<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local कार्यशाला - उपकरणमै AI एपहरू बनाउनुहोस्

आफ्नै मेसिनमा भाषा मोडेलहरू चलाउन र बुद्धिमान एपहरू बनाउनका लागि प्रयोगात्मक कार्यशाला, [Foundry Local](https://foundrylocal.ai) र [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local भनेको के हो?** Foundry Local एउटा हलुका रनटाइम हो, जसले तपाईंलाई भाषा मोडेलहरू पूर्ण रूपमा आफ्नै हार्डवेयरमा डाउनलोड गर्न, व्यवस्थापन गर्न र सेवा दिन अनुमति दिन्छ। यसले **OpenAI-सँग मिल्दो API** उपलब्ध गराउँछ, त्यसैले OpenAI सँग सञ्चार गर्न सक्ने कुनै पनि उपकरण वा SDK जोडिन सक्छ - क्लाउड खाता आवश्यक पर्दैन।

### 🌐 बहुभाषिक समर्थन

#### GitHub Action मार्फत समर्थित (स्वचालित र सधैँ अद्यावधिक)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बङ्गाली](../bn/README.md) | [बुल्गेरियाली](../bg/README.md) | [बर्मेली (म्यान्मार)](../my/README.md) | [चिनियाँ (सरलीकृत)](../zh-CN/README.md) | [चिनियाँ (परम्परागत, हङकङ)](../zh-HK/README.md) | [चिनियाँ (परम्परागत, मकाउ)](../zh-MO/README.md) | [चिनियाँ (परम्परागत, ताइवान)](../zh-TW/README.md) | [क्रोएसियाली](../hr/README.md) | [चेक](../cs/README.md) | [डेनिस](../da/README.md) | [डच](../nl/README.md) | [इस्‍टोनियाली](../et/README.md) | [फिनिस](../fi/README.md) | [फ्रान्सेली](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रु](../he/README.md) | [हिन्दी](../hi/README.md) | [हङ्गेरियाली](../hu/README.md) | [इन्डोनेसियाली](../id/README.md) | [इटालियन](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाली](../ko/README.md) | [लिथुआनियाली](../lt/README.md) | [मलय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](./README.md) | [नाइजेरियाली पिजिन](../pcm/README.md) | [नर्वेजियन](../no/README.md) | [फारसी (फारसी)](../fa/README.md) | [पोलिस](../pl/README.md) | [पोर्चुगाली (ब्राजिल)](../pt-BR/README.md) | [पोर्चुगाली (पोर्चुगल)](../pt-PT/README.md) | [पञ्जाबी (गुरुमुखी)](../pa/README.md) | [रोमानियाली](../ro/README.md) | [रुसी](../ru/README.md) | [सर्बियाली (सिरिलिक)](../sr/README.md) | [स्लोभाक](../sk/README.md) | [स्लोभेनियाली](../sl/README.md) | [स्पेनी](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्विडिस](../sv/README.md) | [टागालोग (फिलिपिनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [टर्किस](../tr/README.md) | [युक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [भियतनामी](../vi/README.md)

> **स्थानीय रूपमा क्लोन गर्न चाहनुहुन्छ??**
>
> यो रिपोजिटरीमा ५० भन्दा बढी भाषाका अनुवादहरू छन्, जसले डाउनलोडको आकार उल्लेख्य रूपमा बढाउँछ। अनुवादहरूबिना क्लोन गर्न sparse checkout प्रयोग गर्नुहोस्:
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
> यसले पाठ्यक्रम पूरा गर्न चाहिने सबै कुरा उपलब्ध गराउँछ र डाउनलोड पनि धेरै छिटो हुन्छ।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## सिकाइका उद्देश्यहरू

यो कार्यशालाको अन्त्यसम्ममा तपाईंले यी काम गर्न सक्नुहुनेछ:

| # | उद्देश्य |
|---|-----------|
| 1 | Foundry Local स्थापना गर्ने र CLI मार्फत मोडेलहरू व्यवस्थापन गर्ने |
| 2 | प्रोग्रामगत रूपमा मोडेल व्यवस्थापन गर्न Foundry Local SDK API मा दक्षता हासिल गर्ने |
| 3 | Python, JavaScript, र C का SDK हरू प्रयोग गरेर स्थानीय इन्फरेन्स सर्भरमा जडान गर्ने# SDK हरू |
| 4 | Retrieval-Augmented Generation (RAG) पाइपलाइन बनाउने, जसले उत्तरहरूलाई तपाईंको आफ्नै डेटामा आधारित बनाउँछ |
| 5 | स्थायी निर्देशन र व्यक्तित्व भएका AI एजेन्टहरू बनाउने |
| 6 | प्रतिक्रिया चक्रसहित बहु-एजेन्ट कार्यप्रवाहहरू सञ्चालन गर्ने |
| 7 | उत्पादन-स्तरको अन्तिम एप - Zava Creative Writer - अन्वेषण गर्ने |
| 8 | गोल्डेन डेटासेट र LLM-as-judge स्कोरिङ प्रयोग गरी मूल्याङ्कन फ्रेमवर्कहरू बनाउने |
| 9 | Whisper प्रयोग गरेर अडियो ट्रान्सक्राइब गर्ने - Foundry Local SDK मार्फत उपकरणमै बोलीलाई पाठमा रूपान्तरण गर्ने |
| 10 | ONNX Runtime GenAI र Foundry Local मार्फत आफूले बनाएका वा Hugging Face मोडेलहरू कम्पाइल र चलाउने |
| 11 | टुल-कलिङ ढाँचा प्रयोग गरी स्थानीय मोडेलहरूलाई बाह्य फङ्सनहरू चलाउन सक्षम बनाउने |
| 12 | वास्तविक समयमा स्ट्रिमिङ हुने Zava Creative Writer का लागि ब्राउजरमा आधारित UI बनाउने |

---

## पूर्वापेक्षाहरू

| आवश्यकता | विवरण |
|-------------|---------|
| **हार्डवेयर** | आवश्यकताहरू मोडेल र कार्यान्वयन प्रदायकअनुसार फरक हुन्छन्; छानिएको भेरियन्टका लागि पर्याप्त मेमोरी र डिस्क ठाउँ राख्नुहोस्। |
| **OS** | Windows, Apple silicon भएको macOS, वा समर्थित Linux। हेर्नुहोस् [समर्थित प्लेटफर्महरू](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | यसरी स्थापना गर्नुहोस् `winget install Microsoft.FoundryLocal` (Windows) वा `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). स्थापना विवरणका लागि हेर्नुहोस् [CLI सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) र [रिलिजहरू](https://github.com/microsoft/Foundry-Local/releases) . |
| **भाषा रनटाइम** | **Python 3.11–3.14**, **.NET 10 SDK**, वा **Node.js 22+**, तपाईंले रोजेको ट्र्याकअनुसार |
| **Git** | यो रिपोजिटरी क्लोन गर्न |

---

## सुरु गर्नुहोस्

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| भाषा | द्रुत सुरुवात |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## कार्यशालाका भागहरू

### भाग १: Foundry Local बाट सुरुवात

**प्रयोगशाला निर्देशिका:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local के हो र यसले कसरी काम गर्छ
- Windows र macOS मा CLI स्थापना गर्ने
- मोडेलहरू अन्वेषण गर्ने - सूची हेर्ने, डाउनलोड गर्ने, चलाउने
- मोडेलका उपनाम र गतिशील पोर्टहरू बुझ्ने

---

### भाग २: Foundry Local SDK को गहन अध्ययन

**प्रयोगशाला निर्देशिका:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- एप विकासका लागि CLI भन्दा SDK किन प्रयोग गर्ने
- Python, JavaScript, र C का हालका SDK ढाँचाहरू#
- सेवा व्यवस्थापन, क्याटलग ब्राउजिङ, मोडेलको जीवनचक्र (डाउनलोड, लोड, अनलोड)
- द्रुत सुरुवातका ढाँचाहरू: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- मोडेल मेटाडेटा, उपनाम, र हार्डवेयरमा निर्भर भेरियन्ट छनोट

---

### भाग ३: SDK र API हरू

**प्रयोगशाला निर्देशिका:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Python, JavaScript, र C बाट Foundry Local मा जडान गर्ने#
- सेवालाई प्रोग्रामगत रूपमा व्यवस्थापन गर्न Foundry Local SDK प्रयोग गर्ने
- OpenAI-सँग मिल्दो API मार्फत च्याट पूरा हुने क्रम स्ट्रिम गर्ने
- प्रत्येक भाषाका SDK विधिहरूको सन्दर्भ

**कोडका नमुनाहरू:**

| भाषा | फाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local.py` | आधारभूत स्ट्रिमिङ च्याट |
| C# | `csharp/BasicChat.cs` | .NET सहित स्ट्रिमिङ च्याट |
| JavaScript | `javascript/foundry-local.mjs` | Node.js सहित स्ट्रिमिङ च्याट |

---

### भाग ४: Retrieval-Augmented Generation (RAG)

**प्रयोगशाला निर्देशिका:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG के हो र यो किन महत्त्वपूर्ण छ
- मेमोरीभित्रको ज्ञान आधार बनाउने
- स्कोरिङसहित किवर्ड मिलानमा आधारित पुनःप्राप्ति
- आधारयुक्त सिस्टम प्रम्प्टहरू संयोजन गर्ने
- उपकरणमै पूर्ण RAG पाइपलाइन चलाउने

**कोडका नमुनाहरू:**

| भाषा | फाइल |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### भाग ५: AI एजेन्टहरू बनाउने

**प्रयोगशाला निर्देशिका:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- AI एजेन्ट भनेको के हो (साधारण LLM कलसँगको तुलना)
- ढाँचा र Microsoft Agent Framework `ChatAgent` ढाँचा र Microsoft Agent Framework
- सिस्टम निर्देशनहरू, व्यक्तित्वहरू, र बहु-टर्न कुराकानीहरू
- संरचित आउटपुट (JSON) एजेन्टहरूबाट

**कोडका नमुनाहरू:**

| भाषा | फाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent Framework सहित एकल एजेन्ट |
| C# | `csharp/SingleAgent.cs` | एकल एजेन्ट (ChatAgent ढाँचा) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | एकल एजेन्ट (ChatAgent ढाँचा) |

---

### भाग ६: बहु-एजेन्ट कार्यप्रवाहहरू

**प्रयोगशाला निर्देशिका:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- बहु-एजेन्ट पाइपलाइनहरू: अनुसन्धानकर्ता → लेखक → सम्पादक
- क्रमिक समन्वय र प्रतिक्रिया चक्रहरू
- साझा कन्फिगरेसन र संरचित हस्तान्तरणहरू
- आफ्नै बहु-एजेन्ट कार्यप्रवाह डिजाइन गर्ने

**कोडका नमुनाहरू:**

| भाषा | फाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | तीन-एजेन्ट पाइपलाइन |
| C# | `csharp/MultiAgent.cs` | तीन-एजेन्ट पाइपलाइन |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | तीन-एजेन्ट पाइपलाइन |

---

### भाग ७: Zava Creative Writer - अन्तिम परियोजना एप

**प्रयोगशाला निर्देशिका:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- ४ वटा विशेषीकृत एजेन्ट भएको उत्पादन-शैलीको बहु-एजेन्ट एप
- मूल्याङ्कनकर्ताद्वारा निर्देशित प्रतिक्रिया चक्रसहितको क्रमिक पाइपलाइन
- स्ट्रिमिङ आउटपुट, उत्पादन क्याटलग खोज, संरचित JSON हस्तान्तरणहरू
- Python मा पूर्ण कार्यान्वयन (FastAPI), JavaScript (Node.js CLI), र C# (.NET कन्सोल)

**कोडका नमुनाहरू:**

| भाषा | निर्देशिका | विवरण |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | समन्वयकर्तासहित FastAPI वेब सेवा |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI एप्लिकेसन |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 कन्सोल एप्लिकेसन |

---

### भाग ८: मूल्याङ्कन-निर्देशित विकास

**प्रयोगशाला निर्देशिका:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- गोल्डेन डेटासेट प्रयोग गरी AI एजेन्टहरूका लागि व्यवस्थित मूल्याङ्कन फ्रेमवर्क बनाउने
- नियममा आधारित जाँचहरू (लम्बाइ, किवर्डको समेटाइ, निषेधित शब्दहरू) + LLM-as-judge स्कोरिङ
- समग्र स्कोरकार्डसहित प्रम्प्टका भेरियन्टहरूको साथ-साथै तुलना
- भाग ७ को Zava Editor एजेन्ट ढाँचालाई अफलाइन परीक्षण सुइटमा विस्तार गर्छ
- Python, JavaScript, र C# ट्र्याकहरू

**कोडका नमुनाहरू:**

| भाषा | फाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | मूल्याङ्कन फ्रेमवर्क |
| C# | `csharp/AgentEvaluation.cs` | मूल्याङ्कन फ्रेमवर्क |
| JavaScript | `javascript/foundry-local-eval.mjs` | मूल्याङ्कन फ्रेमवर्क |

---

### भाग ९: Whisper प्रयोग गरी आवाज ट्रान्सक्रिप्सन

**प्रयोगशाला निर्देशिका:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- स्थानीय रूपमा चलिरहेको OpenAI Whisper प्रयोग गरी बोलीलाई पाठमा रूपान्तरण
- गोपनीयता-प्रथम अडियो प्रशोधन - अडियो तपाईंको उपकरणबाट बाहिर जाँदैन
- Python, JavaScript, र C# ट्र्याकहरू; JavaScript नमुनाले नेटिभ `AudioSession`
- अभ्यासका लागि Zava-थिम भएका नमुना अडियो फाइलहरू समावेश छन्

**कोडका नमुनाहरू:**

| भाषा | फाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper आवाज ट्रान्सक्रिप्सन |
| C# | `csharp/WhisperTranscription.cs` | Whisper आवाजको ट्रान्सक्रिप्सन |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper आवाजको ट्रान्सक्रिप्सन |

> **ध्यान दिनुहोस्:** यी नमुनाहरूले Whisper मोडेल डाउनलोड र लोड गर्न Foundry Local SDK प्रयोग गर्छन्, त्यसपछि नेटिभ अडियो सत्र वा क्लाइन्टहरू प्रयोग गरेर ट्रान्सक्राइब गर्छन्। उपलब्ध Whisper उपनामहरूका लागि क्याटलग हेर्नुहोस्। मोडेल डाउनलोड गर्न इन्टरनेट पहुँच आवश्यक हुन्छ; इन्फरेन्स स्थानीय रूपमा चल्छ।

---

### भाग १०: आफू अनुकूल वा Hugging Face मोडेलहरू प्रयोग गर्ने

**प्रयोगशाला मार्गदर्शिका:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ONNX Runtime GenAI मोडेल बिल्डर प्रयोग गरेर Hugging Face मोडेलहरूलाई अनुकूलित ONNX ढाँचामा कम्पाइल गर्ने
- हार्डवेयरअनुसारको कम्पाइलेसन (CPU, NVIDIA GPU, DirectML, WebGPU) र क्वान्टाइजेसन (int4, fp16, bf16)
- Foundry Local का लागि च्याट-टेम्प्लेट कन्फिगरेसन फाइलहरू सिर्जना गर्ने
- कम्पाइल गरिएका मोडेलहरू Foundry Local क्यासमा थप्ने
- CLI, REST API, र OpenAI SDK मार्फत आफू अनुकूल मोडेलहरू चलाउने
- सन्दर्भ उदाहरण: Qwen कम्पाइल गर्ने/Qwen3-0.6B सुरुदेखि अन्त्यसम्म

---

### भाग ११: स्थानीय मोडेलहरूसँग टुल कलिङ

**प्रयोगशाला मार्गदर्शिका:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- स्थानीय मोडेलहरूलाई बाह्य फङ्सनहरू कल गर्न सक्षम बनाउने (टुल/फङ्सन कलिङ)
- OpenAI फङ्सन-कलिङ ढाँचा प्रयोग गरेर टुल स्किमा परिभाषित गर्ने
- बहु-टर्न टुल-कलिङ संवाद प्रवाह व्यवस्थापन गर्ने
- टुल कलहरू स्थानीय रूपमा कार्यान्वयन गरी नतिजा मोडेललाई फर्काउने
- टुल कलिङ प्रयोग गर्नुअघि मोडेलका क्षमता जाँच्ने
- टुल कलिङका लागि OpenAI-सँग मिल्ने क्लाइन्टहरू प्रयोग गर्ने

**कोडका नमुनाहरू:**

| भाषा | फाइल | विवरण |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | मौसम र जनसङ्ख्या टुलहरूसँग टुल कलिङ/जनसङ्ख्या टुलहरू |
| C# | `csharp/ToolCalling.cs` | .NET सँग टुल कलिङ |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | OpenAI क्लाइन्टसँग टुल कलिङ |

---

### भाग १२: Zava Creative Writer का लागि वेब UI बनाउने

**प्रयोगशाला मार्गदर्शिका:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writer मा ब्राउजरमा आधारित फ्रन्ट एन्ड थप्ने
- Python बाट साझा UI सेवा गर्ने (FastAPI), JavaScript (Node.js HTTP), र C# (ASP.NET Core)
- Fetch API र ReadableStream प्रयोग गरेर ब्राउजरमा स्ट्रिमिङ NDJSON उपभोग गर्ने
- लाइभ एजेन्ट स्थिति ब्याज र लेखको पाठको वास्तविक-समय स्ट्रिमिङ

**कोड (साझा UI):**

| फाइल | विवरण |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | पृष्ठको लेआउट |
| `zava-creative-writer-local/ui/style.css` | स्टाइलिङ |
| `zava-creative-writer-local/ui/app.js` | स्ट्रिम रिडर र DOM अद्यावधिक गर्ने तर्क |

**ब्याकएन्डमा थपिएका कुराहरू:**

| भाषा | फाइल | विवरण |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | स्थिर UI सेवा गर्न अद्यावधिक गरिएको |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | अर्केस्ट्रेटरलाई र्‍याप गर्ने नयाँ HTTP सर्भर |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | नयाँ ASP.NET Core मिनिमल API परियोजना |

---

### भाग १३: कार्यशाला सम्पन्न

**प्रयोगशाला मार्गदर्शिका:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- सबै १२ भागमा तपाईंले बनाएका कुराहरूको सारांश
- आफ्ना अनुप्रयोगहरू विस्तार गर्ने थप विचारहरू
- स्रोत र कागजातका लिङ्कहरू

---

## परियोजनाको संरचना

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

## स्रोतहरू

| स्रोत | लिङ्क |
|----------|------|
| Foundry Local वेबसाइट | [foundrylocal.ai](https://foundrylocal.ai) |
| मोडेल क्याटलग | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| सुरुवातसम्बन्धी मार्गदर्शिका | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK सन्दर्भ | [Microsoft Learn - SDK सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## इजाजतपत्र

यो परियोजना निम्न इजाजतपत्रअन्तर्गत इजाजतप्राप्त छ: [MIT इजाजतपत्र](../../LICENSE).

---

**निर्माणको आनन्द लिनुहोस्! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->