![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग 3: OpenAI सह Foundry Local SDK वापरणे

> **उद्दिष्ट:** स्थानिक मॉडेलशी कनेक्ट व्हा आणि स्ट्रीमिंग प्रतिसाद पाहा.

## आढावा

भाग 2 मध्ये तुम्ही Foundry Local SDK मॉडेल कसे तयार करते हे पाहिले. या प्रयोगशाळेत तुम्ही नेटिव्ह सत्राद्वारे किंवा OpenAI-सुसंगत क्लायंटद्वारे त्याला प्रश्न विचाराल.

SDK व्यवस्थापित करते **कंट्रोल प्लेन**: मॉडेल शोधणे, डाउनलोड करणे आणि लोड करणे. यासाठी **डेटा प्लेन**, OpenAI क्लायंट पर्यायी स्थानिक वेब सेवेला चॅट विनंती पाठवू शकतो, तर नेटिव्ह सत्र प्रक्रियेतच चालते. Python, JavaScript किंवा C# निवडा#.

![SDK आर्किटेक्चर](../../../translated_images/mr/part3-sdk-architecture.9925e51f20a277e5.webp)

## शिकण्याची उद्दिष्टे

या प्रयोगशाळेच्या शेवटी तुम्ही हे करू शकाल:

- Foundry Local SDK वापरून मॉडेल तयार करणे.
- पर्यायी वेब सेवा आणि तिची स्थानिक URL यांचे वर्णन करणे.
- नेटिव्ह सत्र किंवा OpenAI SDK क्लायंट वापरून चॅट पूर्णत्वाची विनंती पाठवणे.
- स्ट्रीमिंग आणि पूर्ण प्रतिसाद मिळवणे यांतील फरक स्पष्ट करणे.
- नेटिव्ह इन-प्रोसेस चॅटची OpenAI-सुसंगत HTTP शी तुलना करणे.

---

## पूर्वतयारी

पूर्ण करा [भाग 1](part1-getting-started.md) आणि [भाग 2](part2-foundry-local-sdk.md). निवडलेल्या ट्रॅकसाठी Python 3.11–3.14, Node.js 22 किंवा त्यानंतरची आवृत्ती, अथवा .NET 10 SDK स्थापित करा. Python ची ही आवृत्ती-मर्यादा कार्यशाळेच्या requirements मधील Agent Framework अवलंबित्वालाही लागू होते.

C## प्रकल्प .NET 10 ला लक्ष्य करतो. पहा [.NET जीवनचक्र](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

पहिल्यांदा पॅकेजेस आणि मॉडेल डाउनलोड करण्यासाठी इंटरनेट प्रवेश आवश्यक आहे. मॉडेलची उपलब्धता आणि हार्डवेअर समर्थन वेगवेगळे असू शकते; तुमच्या डिव्हाइससाठी उपलब्ध aliases पाहण्यासाठी वापरा `foundry model list` हे

---

## प्रयोगशाळेतील सराव

### सराव 1: तुमचे वातावरण सेट करा

तुम्ही निवडलेल्या नमुन्यासोबत दिलेली dependency manifest वापरा. यामुळे SDK च्या वेगवेगळ्या पिढ्या एकत्र मिसळण्याऐवजी स्थापित API आणि नमुना एकाच आवृत्तीचे राहतात.

<details>
<summary><b>🐍 Python</b></summary>

रिपॉझिटरीच्या मूळ फोल्डरमधून virtual environment तयार करा आणि सक्रिय करा:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS किंवा Linux वर:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

सध्याचे Foundry पॅकेज आहे `foundry-local-sdk`, आणि ते असे आयात केले जाते `foundry_local_sdk`; `openai` क्लायंट पुरवते. जुने `foundry_local` आयात आणि `FoundryLocalManager(alias)` bootstrap या legacy API आहेत. पहा [मायग्रेशन मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

प्रकल्प स्थापित करतो `foundry-local-sdk` आणि `openai`. त्याची `package.json` SDK आवृत्ती ठरवते: दुसऱ्या रिलीजमधील उदाहरण वापरण्यापूर्वी ती तपासा.

</details>

<details>
<summary><b>💜 C##</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

प्रकल्प Foundry Local आणि OpenAI NuGet पॅकेजेस वापरतो. नवीन प्रकल्पासाठी वापरा [सध्याचे SDK प्रकल्प कॉन्फिगरेशन](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) आणि त्यासोबत प्लॅटफॉर्मनुसार execution-provider मार्गदर्शन. संदर्भ देणाऱ्या जुन्या प्रकल्प फाइल्स `0.9.x` WinML पॅकेज legacy आहे; स्थलांतर केल्याशिवाय त्यांची सेटिंग्ज सध्याच्या SDK सूचनांसोबत एकत्र वापरू नका.

</details>

### सराव 2: स्ट्रीमिंग चॅट पूर्णत्व चालवा

तुमच्या ट्रॅकसाठी संपूर्ण नमुना उघडा आणि तो चालवण्यापूर्वी या पायऱ्या समजून घ्या:

1. **व्यवस्थापक आरंभित करा** आणि त्याच्या कॅटलॉगमधून alias वापरून मॉडेल मिळवा.
2. **मॉडेल डाउनलोड करा आणि लोड करा** जेणेकरून ते inference साठी तयार होईल.
3. **विनंतीचा मार्ग निवडा:** Python आणि C## स्थानिक वेब सेवा आणि OpenAI क्लायंट वापरतात. JavaScript नेटिव्ह `ChatSession`तयार करते, त्यामुळे ते वेब सेवा सुरू करत नाही.
4. **चॅट पूर्णत्व पाठवा** लोड केलेले मॉडेल वापरून. मजकुराचा प्रत्येक भाग आल्यावर दाखवा, मग साफसफाई करा.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

वाचा [`foundry-local.py`](../../../python/foundry-local.py), मग ते या फोल्डरमधून चालवा `python` डिरेक्टरी:

```bash
python foundry-local.py
```

शोधा `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, आणि `model.download()` / `model.load()`. नंतर `manager.start_web_service()`, नमुना OpenAI base URL तयार करतो `manager.urls[0]`पासून. API key हा या स्थानिक endpoint साठी केवळ placeholder आहे.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

वाचा [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), मग ते या फोल्डरमधून चालवा `javascript` डिरेक्टरी:

```bash
node foundry-local.mjs
```

व्यवस्थापक हा याचा परतावा-मूल्य आहे `FoundryLocalManager.create()`. नमुना याद्वारे मॉडेल मिळवतो आणि लोड करतो `manager.catalog`, मग तयार करतो `ChatSession` आणि `Request`. त्याचा `for await` लूप येथील मजकूर आयटम दाखवतो `processStreamingRequest()`. सत्र, मॉडेल आणि व्यवस्थापक यांची साफसफाई केली जाते `finally`.

</details>

<details>
<summary><b>💜 C## - <code>csharp/BasicChat.cs</code></b></summary>

वाचा [`BasicChat.cs`](../../../csharp/BasicChat.cs). रिपॉझिटरीचा router हा नमुना या फोल्डरमधून चालवतो `csharp` डिरेक्टरी:

```bash
dotnet run chat
```

अनुसरण करा `CreateAsync`, कॅटलॉगमध्ये शोध, डाउनलोड आणि लोड करा, मग OpenAI `ChatClient` कॉल करा. आणखी एका सध्याच्या उदाहरणासाठी पहा [अधिकृत C## वेब-सर्व्हर नमुना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

तुम्हाला सुवर्ण गुणोत्तराबद्दलच्या प्रश्नाचे उत्तर दिसले पाहिजे. नेमके शब्द वेगवेगळे असू शकतात. पहिल्यांदा चालवताना मॉडेल किंवा execution providers डाउनलोड होण्यास वेळ लागू शकतो; एखादा alias उपलब्ध नसल्यास कॅटलॉगमधून दुसरे चॅट मॉडेल निवडा.

> **समस्यानिवारण:** OpenAI क्लायंट कनेक्ट करू शकत नसल्यास, URL वाचण्यापूर्वी वेब सेवा सुरू झाली आहे आणि क्लायंट त्या URL सोबत `/v1`वापरतो याची खात्री करा. अंदाजाने एखादा पोर्ट वापरू नका. सध्याची सेटअप प्रक्रिया आणि provider नोंदणी यांची तुलना करा [अधिकृत इंटिग्रेशन उदाहरणांशी](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Windows वर, Python च्या पुनर्निर्देशित आउटपुटमुळे `UnicodeEncodeError`त्रुटी आली, तर नमुना चालवण्यापूर्वी PowerShell मध्ये सेट करा `$env:PYTHONIOENCODING = "utf-8"` . मॉडेलच्या प्रतिसादांमध्ये टर्मिनलच्या डीफॉल्ट एन्कोडिंगबाहेरील अक्षरे असू शकतात.

### सराव 3: प्रॉम्प्ट्ससह प्रयोग करा

तुमचा नमुना चालू लागल्यावर, एका वेळी एकच गोष्ट बदला आणि परिणामांची तुलना करा:

1. वापरकर्त्याचा प्रश्न बदला. उत्तर देण्यासाठी मॉडेलला कोणती माहिती आवश्यक आहे?
2. सहाय्यकाची भूमिका सांगणारा system message जोडा, आणि वापरकर्त्याचा तोच प्रश्न ठेवा.
3. नॉन-स्ट्रीमिंग पूर्णत्व वापरून पाहा: क्लायंट मजकुराचे भाग आल्यावर दाखवण्याऐवजी संपूर्ण उत्तर परत करतो. तुमच्या भाषेसाठी आणि स्थापित SDK साठीचे अनुसरण करा [इंटिग्रेशन मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) .
4. alias बदलून उपलब्ध असलेले दुसरे चॅट मॉडेल निवडा. केवळ डाउनलोड आकार नव्हे, तर प्रतिसादाचा वेळ आणि गुणवत्ता यांची तुलना करा.

alias हे कॅटलॉगमध्ये शोधण्यासाठी वापरले जाणारे संक्षिप्त नाव आहे; `model.id` निवडलेला variant ओळखतो. HTTP क्लायंट त्यांच्या विनंत्यांमध्ये हा ID वापरतात, तर JavaScript नेटिव्ह सत्र मॉडेल ऑब्जेक्टवरून तयार केले जाते.

### सराव 4: नेटिव्ह चॅट वापरून पाहा

वरील Python आणि C## उदाहरणे स्थानिक HTTP endpoint वापरतात. JavaScript उदाहरण नेटिव्ह चॅट वापरते, जे प्रक्रियेतच चालते आणि तो endpoint सुरू करण्याची गरज नसते. तुमच्या अनुप्रयोगाला बाह्य HTTP क्लायंटची आवश्यकता नसल्यास हे उपयुक्त आहे.

SDK च्या पिढीनुसार API वेगवेगळे असतात. JavaScript पॅकेज 2.5.0 हे समर्थन करते `ChatSession`; त्याचे जुने direct `ChatClient` कालबाह्य झाले आहे. हे [नेटिव्ह चॅट मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) नेटिव्ह सत्रे दाखवते. तुम्ही निवडलेल्या API शी संबंधित संपूर्ण उदाहरण आणि dependency आवृत्त्या वापरा.

---

## मुख्य मुद्दे

| संकल्पना | तुम्ही काय शिकलात |
|---------|------------------|
| कंट्रोल प्लेन | Foundry Local मॉडेल तयार करते आणि त्याचे व्यवस्थापन करते. |
| डेटा प्लेन | Inference क्लायंट प्रॉम्प्ट पाठवतो आणि उत्तर मिळवतो. |
| डायनॅमिक endpoint | सेवा सुरू झाल्यानंतर तिची URL वाचा आणि ती यासोबत वापरा `/v1`. |
| स्ट्रीमिंग | एकाच पूर्ण संदेशाऐवजी प्रतिसादाचे भाग मिळतात. |
| सुसंगतता | Foundry Local OpenAI-सुसंगत इंटरफेसना समर्थन देते; वैयक्तिक वैशिष्ट्ये आणि मॉडेल्स वेगवेगळे असू शकतात. |
| नेटिव्ह चॅट | प्रक्रियेतच होणारे inference हा स्थानिक HTTP क्लायंटचा पर्याय आहे. |

## संसाधने

- [सध्याचा SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK स्थलांतर मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI-सुसंगत inference इंटिग्रेशन](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [नेटिव्ह चॅट पूर्णत्वे](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## पुढील पायऱ्या

पुढे जा [भाग 4: RAG अनुप्रयोग तयार करणे](part4-rag-fundamentals.md) आणि तुमच्या स्वतःच्या दस्तऐवजांतील माहितीच्या आधारे स्थानिक मॉडेलची उत्तरे कशी द्यायची ते जाणून घ्या.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->