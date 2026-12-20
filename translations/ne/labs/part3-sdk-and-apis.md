![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग ३: OpenAI सँग Foundry Local SDK प्रयोग गर्दै

> **लक्ष्य:** स्थानीय मोडेलमा जडान गर्नुहोस् र स्ट्रिमिङ प्रतिक्रियालाई अवलोकन गर्नुहोस्।

## अवलोकन

भाग २ मा तपाईंले Foundry Local SDK ले मोडेल कसरी तयार गर्छ भन्ने कुरा जान्नुभयो। यस प्रयोगशालामा तपाईंले नेटिभ सत्र वा OpenAI-सँग मिल्ने क्लाइन्टमार्फत यसलाई प्रश्न सोध्नुहुनेछ।

SDK ले **नियन्त्रण तह**: मोडेल खोज्ने, डाउनलोड गर्ने र लोड गर्ने काम व्यवस्थापन गर्छ। **डाटा तह**, का लागि, OpenAI क्लाइन्टले वैकल्पिक स्थानीय वेब सेवामा च्याट अनुरोध पठाउन सक्छ, जबकि नेटिभ सत्र प्रक्रियाभित्रै चल्छ। Python, JavaScript वा C#.

![SDK संरचना](../../../translated_images/ne/part3-sdk-architecture.9925e51f20a277e5.webp)

## सिकाइका उद्देश्यहरू

यो प्रयोगशाला पूरा गरेपछि तपाईंले यी काम गर्न सक्नुहुनेछ:

- Foundry Local SDK प्रयोग गरेर मोडेल तयार गर्नुहोस्।
- वैकल्पिक वेब सेवा र यसको स्थानीय URL वर्णन गर्नुहोस्।
- नेटिभ सत्र वा OpenAI SDK क्लाइन्ट प्रयोग गरेर च्याट पूरा गर्ने अनुरोध पठाउनुहोस्।
- स्ट्रिमिङ र पूरा प्रतिक्रिया प्राप्त गर्ने प्रक्रियाबीचको भिन्नता व्याख्या गर्नुहोस्।
- प्रक्रियाभित्रको नेटिभ च्याट र OpenAI-सँग मिल्ने HTTP तुलना गर्नुहोस्।

---

## पूर्वापेक्षाहरू

पूरा गर्नुहोस् [भाग १](part1-getting-started.md) र [भाग २](part2-foundry-local-sdk.md)। आफ्नो ट्र्याकका लागि Python 3.11–3.14, Node.js 22 वा सोभन्दा नयाँ संस्करण, अथवा .NET 10 SDK स्थापना गर्नुहोस्। Python को यो दायराले कार्यशालाका आवश्यकताहरूमा रहेको Agent Framework निर्भरतालाई पनि समेट्छ।

यो C# परियोजना .NET 10 लाई लक्ष्य गर्छ। हेर्नुहोस् [.NET जीवनचक्र](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

पहिलो पटक प्याकेज र मोडेल डाउनलोड गर्न तपाईंलाई इन्टरनेट पहुँच चाहिन्छ। मोडेलको उपलब्धता र हार्डवेयर समर्थन फरक हुन सक्छ; आफ्नो यन्त्रमा उपलब्ध उपनामहरू हेर्न `foundry model list` प्रयोग गर्नुहोस्।

---

## प्रयोगशालाका अभ्यासहरू

### अभ्यास १: आफ्नो परिवेश सेटअप गर्नुहोस्

आफूले छानेको नमुनासँग आउने निर्भरता मेनिफेस्ट प्रयोग गर्नुहोस्। यसले फरक SDK पुस्ताका संस्करणहरू मिसाउनुको सट्टा स्थापित API र नमुनालाई एकैसाथ राख्छ।

<details>
<summary><b>🐍 Python</b></summary>

रिपोजिटरीको मूलबाट भर्चुअल परिवेश सिर्जना गरी सक्रिय गर्नुहोस्:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS वा Linux मा:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

हालको Foundry प्याकेज हो `foundry-local-sdk`, जसलाई यसरी आयात गरिन्छ `foundry_local_sdk`; `openai` क्लाइन्ट उपलब्ध गराउँछ। पुरानो `foundry_local` आयात र `FoundryLocalManager(alias)` बुटस्ट्र्याप पुराना API हुन्। हेर्नुहोस् [माइग्रेसन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

परियोजनाले स्थापना गर्छ `foundry-local-sdk` र `openai`। यसको `package.json` ले SDK संस्करण निर्धारण गर्छ: अर्को रिलिजको उदाहरण प्रयोग गर्नुअघि यसलाई जाँच गर्नुहोस्।

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

परियोजनाले Foundry Local र OpenAI NuGet प्याकेजहरू प्रयोग गर्छ। नयाँ परियोजनाका लागि प्रयोग गर्नुहोस् [हालको SDK परियोजना कन्फिगरेसन](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) र यससँग सम्बन्धित प्लेटफर्म-विशिष्ट कार्यान्वयन-प्रदायक निर्देशनहरू। पुराना परियोजना फाइलहरूमा उल्लेख भएको `0.9.x` WinML प्याकेज पुरानो हो; माइग्रेट नगरी यसको सेटिङलाई हालको SDK निर्देशनसँग नमिसाउनुहोस्।

</details>

### अभ्यास २: स्ट्रिमिङ च्याट पूरा गर्ने प्रक्रिया चलाउनुहोस्

आफ्नो ट्र्याकका लागि पूरा नमुना खोल्नुहोस् र चलाउनुअघि यी चरणहरू पछ्याउनुहोस्:

1. **म्यानेजर प्रारम्भ गर्नुहोस्** र यसको क्याटलगबाट उपनाम प्रयोग गरेर मोडेल प्राप्त गर्नुहोस्।
2. **मोडेल डाउनलोड र लोड गर्नुहोस्** ताकि यो इन्फरेन्सका लागि तयार होस्।
3. **अनुरोधको बाटो छान्नुहोस्:** Python र C# ले स्थानीय वेब सेवा र OpenAI क्लाइन्ट प्रयोग गर्छन्। JavaScript ले नेटिभ `ChatSession`सिर्जना गर्छ, त्यसैले यसले वेब सेवा सुरु गर्दैन।
4. **च्याट पूरा गर्ने अनुरोध पठाउनुहोस्** लोड गरिएको मोडेल प्रयोग गरेर। प्रत्येक टेक्स्ट खण्ड आइपुग्नेबित्तिकै छाप्नुहोस्, त्यसपछि सफाइ गर्नुहोस्।

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

पढ्नुहोस् [`foundry-local.py`](../../../python/foundry-local.py), त्यसपछि यसलाई `python` डाइरेक्टरीबाट चलाउनुहोस्:

```bash
python foundry-local.py
```

हेर्नुहोस् `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, र `model.download()` / `model.load()`। `manager.start_web_service()`पछि, नमुनाले OpenAI आधार URL बनाउँछ `manager.urls[0]`बाट। API key यो स्थानीय endpoint का लागि प्लेसहोल्डर हो।

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

पढ्नुहोस् [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), त्यसपछि यसलाई `javascript` डाइरेक्टरीबाट चलाउनुहोस्:

```bash
node foundry-local.mjs
```

म्यानेजर यसको फर्काइएको मान हो `FoundryLocalManager.create()`को। नमुनाले मोडेल प्राप्त र लोड गर्छ `manager.catalog`मार्फत, त्यसपछि एउटा `ChatSession` र एउटा `Request`सिर्जना गर्छ। यसको `for await` लूपले पाठका वस्तुहरू छाप्छ `processStreamingRequest()`बाट। सत्र, मोडेल र म्यानेजरको सफाइ गरिन्छ `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

पढ्नुहोस् [`BasicChat.cs`](../../../csharp/BasicChat.cs)। रिपोजिटरीको राउटरले यो नमुना यहाँबाट चलाउँछ `csharp` डाइरेक्टरी:

```bash
dotnet run chat
```

पछ्याउनुहोस् `CreateAsync`, क्याटलगबाट खोजी, डाउनलोड र लोड गर्ने काम, त्यसपछि OpenAI `ChatClient` कल। अर्को हालको उदाहरणका लागि हेर्नुहोस् [आधिकारिक C# वेब-सर्भर नमुना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

तपाईंले स्वर्ण अनुपातबारे सोधिएको प्रश्नको जवाफ देख्नुपर्छ। ठ्याक्कै शब्दावली फरक हुन सक्छ। पहिलो पटक चलाउँदा मोडेल वा कार्यान्वयन प्रदायकहरू डाउनलोड हुन समय लाग्न सक्छ; कुनै उपनाम उपलब्ध नभएमा क्याटलगबाट अर्को च्याट मोडेल छान्नुहोस्।

> **समस्या निवारण:** यदि OpenAI क्लाइन्ट जडान हुन सकेन भने, यसको URL पढ्नुअघि वेब सेवा सुरु भएको छ र क्लाइन्टले त्यो URL प्रयोग गरेको छ भनी जाँच गर्नुहोस् `/v1`सँग। अनुमान गरेको पोर्ट प्रयोग नगर्नुहोस्। हालको सेटअप र प्रदायक दर्ताका लागि तुलना गर्नुहोस् [आधिकारिक एकीकरणका उदाहरणहरू](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Windows मा, यदि Python को रिडाइरेक्ट गरिएको आउटपुटले `UnicodeEncodeError`त्रुटि देखायो भने, नमुना चलाउनुअघि PowerShell मा `$env:PYTHONIOENCODING = "utf-8"` सेट गर्नुहोस्। मोडेलका प्रतिक्रियाहरूमा टर्मिनलको पूर्वनिर्धारित इन्कोडिङबाहिरका अक्षरहरू हुन सक्छन्।

### अभ्यास ३: प्रम्प्टहरूमा प्रयोग गर्नुहोस्

तपाईंको नमुना चलिसकेपछि, एक पटकमा एउटा कुरा परिवर्तन गर्नुहोस् र नतिजाहरू तुलना गर्नुहोस्:

1. प्रयोगकर्ताको प्रश्न बदल्नुहोस्। त्यसको जवाफ दिन मोडेललाई कुन जानकारी चाहिन्छ?
2. सहायकको भूमिका वर्णन गर्न प्रणाली सन्देश थप्नुहोस्, त्यसपछि प्रयोगकर्ताको उही प्रश्न राख्नुहोस्।
3. नन-स्ट्रिमिङ completion प्रयास गर्नुहोस्: क्लाइन्टले आइपुग्नेबित्तिकै खण्डहरू छाप्नुको सट्टा पूरा जवाफ फर्काउँछ। [एकीकरण गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) आफ्नो भाषा र स्थापित SDK का लागि पालना गर्नुहोस्।
4. उपनामलाई अर्को उपलब्ध च्याट मोडेलमा बदल्नुहोस्। डाउनलोड आकार मात्रै होइन, प्रतिक्रिया समय र गुणस्तर पनि तुलना गर्नुहोस्।

उपनाम क्याटलगबाट मोडेल खोज्न प्रयोग गरिने छोटो नाम हो; `model.id` ले छानिएको भेरियन्ट पहिचान गर्छ। HTTP क्लाइन्टहरूले अनुरोधमा त्यो ID प्रयोग गर्छन्, जबकि JavaScript नेटिभ सत्र मोडेल वस्तुबाट सिर्जना गरिन्छ।

### अभ्यास ४: नेटिभ च्याट प्रयास गर्नुहोस्

माथिका Python र C# का उदाहरणहरूले स्थानीय HTTP endpoint प्रयोग गर्छन्। JavaScript उदाहरणले नेटिभ च्याट प्रयोग गर्छ, जुन प्रक्रियाभित्रै चल्छ र उक्त endpoint सुरु गर्न आवश्यक पर्दैन। तपाईंको अनुप्रयोगलाई बाह्य HTTP क्लाइन्ट चाहिँदैन भने यो उपयोगी हुन्छ।

SDK पुस्ताअनुसार API फरक हुन्छन्। JavaScript प्याकेज 2.5.0 ले समर्थन गर्छ `ChatSession`; यसको पुरानो प्रत्यक्ष `ChatClient` बहिष्कृत गरिएको छ। [नेटिभ च्याट गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ले नेटिभ सत्रहरू देखाउँछ। आफूले रोजेको API सँग मिल्ने पूरा उदाहरण र निर्भरता संस्करणहरू प्रयोग गर्नुहोस्।

---

## मुख्य निष्कर्षहरू

| अवधारणा | तपाईंले के सिक्नुभयो |
|---------|------------------|
| नियन्त्रण तह | Foundry Local ले मोडेल तयार गर्छ र व्यवस्थापन गर्छ। |
| डाटा तह | इन्फरेन्स क्लाइन्टले प्रम्प्ट पठाउँछ र जवाफ प्राप्त गर्छ। |
| गतिशील endpoint | सेवा सुरु भएपछि यसको URL पढ्नुहोस् र यसलाई प्रयोग गर्नुहोस् `/v1`. |
| स्ट्रिमिङ | एउटै पूरा सन्देशको सट्टा प्रतिक्रिया खण्डखण्डमा आउँछ। |
| अनुकूलता | Foundry Local ले OpenAI-सँग मिल्ने इन्टरफेसहरू समर्थन गर्छ; व्यक्तिगत सुविधा र मोडेल फरक हुन सक्छन्। |
| नेटिभ च्याट | प्रक्रियाभित्रको इन्फरेन्स स्थानीय HTTP क्लाइन्टको विकल्प हो। |

## स्रोतहरू

- [हालको SDK सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK माइग्रेसन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI-सँग मिल्ने इन्फरेन्स एकीकरण](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [नेटिभ च्याट completions](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## अर्का चरणहरू

अगाडि बढ्नुहोस् [भाग ४: RAG अनुप्रयोग निर्माण](part4-rag-fundamentals.md) तपाईंका आफ्नै कागजातहरूमा आधारित भएर स्थानीय मोडेलका जवाफहरू कसरी तयार गर्ने भन्ने जान्न।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->