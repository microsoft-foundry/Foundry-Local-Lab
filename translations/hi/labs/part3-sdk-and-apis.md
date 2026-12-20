![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग 3: OpenAI के साथ Foundry Local SDK का उपयोग

> **लक्ष्य:** किसी स्थानीय मॉडल से कनेक्ट करें और स्ट्रीमिंग प्रतिक्रिया देखें।

## अवलोकन

भाग 2 में आपने जाना कि Foundry Local SDK मॉडल कैसे तैयार करता है। इस लैब में आप किसी नेटिव सेशन या OpenAI-संगत क्लाइंट के माध्यम से उससे एक प्रश्न पूछेंगे।

SDK इनका प्रबंधन करता है: **नियंत्रण प्लेन**: मॉडल ढूँढ़ना, डाउनलोड करना और लोड करना। **डेटा प्लेन**, के लिए, OpenAI क्लाइंट वैकल्पिक स्थानीय वेब सेवा को चैट अनुरोध भेज सकता है, जबकि नेटिव सेशन प्रक्रिया के भीतर चलता है। Python, JavaScript या C# चुनें#.

![SDK आर्किटेक्चर](../../../translated_images/hi/part3-sdk-architecture.9925e51f20a277e5.webp)

## सीखने के उद्देश्य

इस लैब के अंत तक आप यह कर पाएँगे:

- Foundry Local SDK के साथ मॉडल तैयार करना।
- वैकल्पिक वेब सेवा और उसके स्थानीय URL का वर्णन करना।
- नेटिव सेशन या OpenAI SDK क्लाइंट का उपयोग करके चैट पूर्णता अनुरोध भेजना।
- यह समझाना कि स्ट्रीमिंग, पूरी प्रतिक्रिया प्राप्त करने से कैसे अलग है।
- नेटिव, प्रक्रिया के भीतर चलने वाली चैट की तुलना OpenAI-संगत HTTP से करना।

---

## पूर्वापेक्षाएँ

पूरा करें [भाग 1](part1-getting-started.md) और [भाग 2](part2-foundry-local-sdk.md). अपने चुने हुए ट्रैक के लिए Python 3.11–3.14, Node.js 22 या बाद का संस्करण, अथवा .NET 10 SDK इंस्टॉल करें। Python की यह संस्करण-सीमा वर्कशॉप की आवश्यकताओं में Agent Framework की निर्भरता को भी शामिल करती है।

C## प्रोजेक्ट .NET 10 को लक्षित करता है। देखें [.NET जीवनचक्र](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

पहली बार पैकेज और मॉडल डाउनलोड करने के लिए आपको इंटरनेट कनेक्शन चाहिए। मॉडल की उपलब्धता और हार्डवेयर समर्थन अलग-अलग हो सकते हैं; अपने डिवाइस के लिए उपलब्ध उपनाम देखने हेतु `foundry model list` का उपयोग करें।

---

## लैब अभ्यास

### अभ्यास 1: अपना परिवेश सेट अप करें

अपने चुने हुए नमूने के साथ दी गई निर्भरता सूची का उपयोग करें। इससे इंस्टॉल किया गया API और नमूना एक-दूसरे के अनुरूप रहते हैं और SDK की अलग-अलग पीढ़ियों का मेल नहीं होता।

<details>
<summary><b>🐍 Python</b></summary>

रिपॉज़िटरी के मूल फ़ोल्डर से वर्चुअल परिवेश बनाएँ और सक्रिय करें:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS या Linux पर:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

मौजूदा Foundry पैकेज है `foundry-local-sdk`, जिसे इस नाम से इंपोर्ट किया जाता है `foundry_local_sdk`; `openai` क्लाइंट उपलब्ध कराता है। पुराना `foundry_local` इंपोर्ट और `FoundryLocalManager(alias)` बूटस्ट्रैप पुराने API हैं। देखें [माइग्रेशन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

प्रोजेक्ट इंस्टॉल करता है `foundry-local-sdk` और `openai`। इसका `package.json` SDK संस्करण निर्धारित करता है: किसी अन्य रिलीज़ का उदाहरण इस्तेमाल करने से पहले इसे जाँच लें।

</details>

<details>
<summary><b>💜 C##</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

प्रोजेक्ट Foundry Local और OpenAI NuGet पैकेजों का उपयोग करता है। नए प्रोजेक्ट के लिए, इसका उपयोग करें [वर्तमान SDK प्रोजेक्ट कॉन्फ़िगरेशन](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) और प्लेटफ़ॉर्म-विशिष्ट execution-provider मार्गदर्शन। पुराने प्रोजेक्ट फ़ाइलें, जिनमें `0.9.x` WinML पैकेज का संदर्भ है, पुरानी हैं; माइग्रेशन किए बिना उनकी सेटिंग को मौजूदा SDK निर्देशों के साथ न मिलाएँ।

</details>

### अभ्यास 2: स्ट्रीमिंग चैट पूर्णता चलाएँ

अपने ट्रैक के लिए पूरा नमूना खोलें और उसे चलाने से पहले इन चरणों को देखें:

1. **मैनेजर आरंभ करें** और कैटलॉग से उपनाम के आधार पर मॉडल प्राप्त करें।
2. **मॉडल डाउनलोड और लोड करें** ताकि वह अनुमान के लिए तैयार हो।
3. **अनुरोध का तरीका चुनें:** Python और C## स्थानीय वेब सेवा और OpenAI क्लाइंट का उपयोग करते हैं। JavaScript एक नेटिव `ChatSession`बनाता है, इसलिए यह वेब सेवा शुरू नहीं करता।
4. **चैट पूर्णता भेजें** लोड किए गए मॉडल का उपयोग करके। हर टेक्स्ट खंड आते ही प्रिंट करें, फिर सफ़ाई करें।

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

पढ़ें [`foundry-local.py`](../../../python/foundry-local.py), फिर इसे इस डायरेक्टरी से चलाएँ `python` :

```bash
python foundry-local.py
```

देखें `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, और `model.download()` / `model.load()`। इसके बाद `manager.start_web_service()`, नमूना OpenAI बेस URL बनाता है `manager.urls[0]`से। API कुंजी इस स्थानीय endpoint के लिए एक प्लेसहोल्डर है।

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

पढ़ें [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), फिर इसे इस डायरेक्टरी से चलाएँ `javascript` :

```bash
node foundry-local.mjs
```

मैनेजर, इसका लौटाया गया मान है `FoundryLocalManager.create()`। नमूना मॉडल को इसके माध्यम से प्राप्त और लोड करता है `manager.catalog`, फिर एक `ChatSession` और एक `Request`बनाता है। इसका `for await` लूप, टेक्स्ट आइटम को प्रिंट करता है `processStreamingRequest()`से। सेशन, मॉडल और मैनेजर की सफ़ाई इस फ़ंक्शन में की जाती है `finally`.

</details>

<details>
<summary><b>💜 C# -# - <code>csharp/BasicChat.cs</code></b></summary>

पढ़ें [`BasicChat.cs`](../../../csharp/BasicChat.cs)। रिपॉज़िटरी का राउटर इस नमूने को इस डायरेक्टरी से चलाता है `csharp` :

```bash
dotnet run chat
```

देखें `CreateAsync`, कैटलॉग में खोज, डाउनलोड और लोड करें, फिर OpenAI `ChatClient` कॉल करें। एक और मौजूदा उदाहरण के लिए देखें [आधिकारिक C## वेब-सर्वर नमूना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

आपको सुनहरे अनुपात के बारे में पूछे गए प्रश्न का उत्तर दिखाई देना चाहिए। सटीक शब्द अलग हो सकते हैं। पहली बार चलाने पर मॉडल या execution providers को डाउनलोड करने में समय लग सकता है; यदि कोई उपनाम उपलब्ध न हो, तो कैटलॉग से कोई दूसरा चैट मॉडल चुनें।

> **समस्या निवारण:** यदि OpenAI क्लाइंट कनेक्ट नहीं कर पाता, तो जाँचें कि उसका URL पढ़ने से पहले वेब सेवा शुरू हुई थी और क्लाइंट उस URL का उपयोग इसके साथ करता है `/v1`। अनुमान से कोई पोर्ट न चुनें। मौजूदा सेटअप और provider पंजीकरण के लिए इनकी तुलना करें [आधिकारिक इंटीग्रेशन उदाहरण](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Windows पर, यदि Python का रीडायरेक्ट किया गया आउटपुट यह त्रुटि देता है `UnicodeEncodeError`, तो नमूना चलाने से पहले PowerShell में यह सेट करें `$env:PYTHONIOENCODING = "utf-8"` । मॉडल की प्रतिक्रियाओं में ऐसे अक्षर हो सकते हैं जो टर्मिनल की डिफ़ॉल्ट एन्कोडिंग में शामिल नहीं हैं।

### अभ्यास 3: प्रॉम्प्ट के साथ प्रयोग करें

नमूना चलने के बाद, एक बार में एक चीज़ बदलें और परिणामों की तुलना करें:

1. उपयोगकर्ता का प्रश्न बदलें। इसका उत्तर देने के लिए मॉडल को कौन-सी जानकारी चाहिए?
2. सहायक की भूमिका बताने के लिए एक सिस्टम संदेश जोड़ें, फिर वही उपयोगकर्ता प्रश्न रखें।
3. नॉन-स्ट्रीमिंग पूर्णता आज़माएँ: क्लाइंट, आते ही खंड प्रिंट करने के बजाय पूरा उत्तर लौटाता है। [इंटीग्रेशन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) में अपनी भाषा और इंस्टॉल किए गए SDK के निर्देश देखें।
4. किसी अन्य उपलब्ध चैट मॉडल का उपनाम चुनें। केवल डाउनलोड आकार नहीं, बल्कि प्रतिक्रिया समय और गुणवत्ता की तुलना करें।

उपनाम कैटलॉग में खोज के लिए उपयोग किया जाने वाला संक्षिप्त नाम है; `model.id` चयनित वैरिएंट की पहचान करता है। HTTP क्लाइंट अपने अनुरोधों में इस ID का उपयोग करते हैं, जबकि JavaScript नेटिव सेशन मॉडल ऑब्जेक्ट से बनाया जाता है।

### अभ्यास 4: नेटिव चैट आज़माएँ

ऊपर दिए गए Python और C## उदाहरण स्थानीय HTTP endpoint का उपयोग करते हैं। JavaScript उदाहरण नेटिव चैट का उपयोग करता है, जो प्रक्रिया के भीतर चलता है और उस endpoint को शुरू करने की आवश्यकता नहीं होती। यह तब उपयोगी है जब आपके एप्लिकेशन को किसी बाहरी HTTP क्लाइंट की ज़रूरत न हो।

SDK की पीढ़ी के अनुसार API अलग होते हैं। JavaScript पैकेज 2.5.0, यह सुविधा समर्थित करता है `ChatSession`; इसका पुराना प्रत्यक्ष `ChatClient` अप्रचलित है। [नेटिव चैट गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) नेटिव सेशन के उदाहरण देती है। आपके चुने हुए API से संबंधित पूरा उदाहरण और निर्भरता संस्करण इस्तेमाल करें।

---

## मुख्य निष्कर्ष

| अवधारणा | आपने क्या सीखा |
|---------|------------------|
| नियंत्रण प्लेन | Foundry Local मॉडल तैयार और प्रबंधित करता है। |
| डेटा प्लेन | अनुमान क्लाइंट प्रॉम्प्ट भेजता है और उत्तर प्राप्त करता है। |
| डायनेमिक endpoint | सेवा शुरू होने के बाद उसका URL पढ़ें और इसे इसके साथ उपयोग करें `/v1`. |
| स्ट्रीमिंग | प्रतिक्रिया एक पूरे संदेश के बजाय खंडों में आती है। |
| संगतता | Foundry Local, OpenAI-संगत इंटरफ़ेस का समर्थन करता है; अलग-अलग सुविधाएँ और मॉडल भिन्न हो सकते हैं। |
| नेटिव चैट | प्रक्रिया के भीतर अनुमान, स्थानीय HTTP क्लाइंट का एक विकल्प है। |

## संसाधन

- [वर्तमान SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK माइग्रेशन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI-संगत अनुमान इंटीग्रेशन](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [नेटिव चैट पूर्णताएँ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## अगले चरण

आगे जारी रखें [भाग 4: RAG एप्लिकेशन बनाना](part4-rag-fundamentals.md) यह जानने के लिए कि अपने दस्तावेज़ों के आधार पर स्थानीय मॉडल के उत्तरों को कैसे प्रमाणित करें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->