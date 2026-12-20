![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग 5: Agent Framework के साथ AI एजेंट बनाना

> **लक्ष्य:** निर्देशों और निर्धारित भूमिका वाला एक एजेंट बनाएँ, जो स्थानीय Foundry Local मॉडल द्वारा संचालित हो।

## AI एजेंट क्या है?

भाग 3 में आपने मॉडल को एक प्रॉम्प्ट भेजा था। एजेंट उस मॉडल के साथ निर्देश और कार्य चलाने का तरीका जोड़ता है: उदाहरण के लिए, आप उससे मददगार कोड समीक्षक के रूप में काम करने को कह सकते हैं। कुछ एजेंट टूल का उपयोग भी कर सकते हैं या बातचीत का इतिहास बनाए रख सकते हैं, लेकिन इन क्षमताओं को कॉन्फ़िगर करना पड़ता है; केवल “एजेंट” कहने से इनकी गारंटी नहीं मिलती।

इस लैब में आप एजेंट चलाएँगे, उसकी भूमिका बदलेंगे और यह जानेंगे कि अलग-अलग चरणों के बीच संदर्भ कैसे बनाए रखा जाए। जवाब अब भी मॉडल ही तैयार करता है, इसलिए महत्वपूर्ण नतीजों की जाँच करें।

![ChatAgent पैटर्न](../../../translated_images/hi/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) विभिन्न मॉडल प्रदाताओं के लिए एजेंट एब्स्ट्रैक्शन उपलब्ध कराता है। Python में इसका Foundry Local इंटीग्रेशन इस्तेमाल होता है। C# स्थानीय सेवा की ओर निर्देशित एक सामान्य OpenAI-संगत चैट क्लाइंट को रैप करता है; फ़्रेमवर्क की [Foundry Local इंटीग्रेशन गाइड](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) में अभी तक कोई नेटिव .NET प्रदाता सूचीबद्ध नहीं है। इसके बजाय JavaScript उदाहरण एक छोटा-सा **हाथ से लिखा गया** `ChatAgent` OpenAI क्लाइंट के चारों ओर रैपर लागू करता है; यह Agent Framework इंटीग्रेशन नहीं है।

| अवधारणा | इस वर्कशॉप में |
|---------|------------------|
| क्लाइंट | एजेंट को स्थानीय मॉडल से जोड़ता है। |
| निर्देश | भूमिका और अपेक्षित व्यवहार का वर्णन करते हैं। |
| चलाएँ | कार्य भेजता है और जवाब प्राप्त करता है। |
| सेशन या इतिहास | स्पष्ट रूप से दोबारा उपयोग करने पर पिछले चरणों को बनाए रखता है। |

---

## अभ्यास

### अभ्यास 1 - एजेंट पैटर्न समझें

एजेंट, मॉडल क्लाइंट को निर्देशों और एक इनवोकेशन के साथ जोड़ता है। निर्देश, उपयोगकर्ता के संदेश से अलग होते हैं: वे एजेंट की जारी रहने वाली भूमिका का वर्णन करते हैं, जबकि उपयोगकर्ता का संदेश इस बार के लिए उसे कार्य देता है।

कोड समीक्षक के बारे में सोचें। उसके निर्देश रचनात्मक प्रतिक्रिया देने को कह सकते हैं; उपयोगकर्ता का संदेश समीक्षा के लिए कोड देता है। अगर निर्देशों में इसके बजाय छोटा सारांश माँगा जाए, तो जवाब कैसे बदल सकता है?

### अभ्यास 2 - एकल-एजेंट उदाहरण चलाएँ

कोई एक भाषा चुनें। पहली बार चलाने पर मॉडल और एक्ज़ीक्यूशन प्रोवाइडर डाउनलोड हो सकते हैं, इसलिए पर्याप्त समय और डिस्क स्थान रखें। नमूनों में अलग-अलग उपनाम हैं: Python इस्तेमाल करता है `phi-4-mini`; JavaScript और C# इस्तेमाल करते हैं `phi-3.5-mini`। यदि कोई उपनाम उपलब्ध न हो, तो यहाँ से कोई संगत चैट मॉडल चुनें `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Python 3.11–3.14 का उपयोग करें। रिपॉज़िटरी के रूट से वर्कशॉप का वातावरण सेट अप करें:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

macOS या Linux पर:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

पढ़ें [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py)। यह `Agent` को `agent_framework` से `FoundryLocalClient` और `agent_framework.foundry`से इम्पोर्ट करता है, `FoundryLocalClient(model=alias)`बनाता है और उसे `Agent(client=client, ...)`को पास करता है। यह `result.text`प्रिंट करता है, फिर स्ट्रीम किए गए जवाब के लिए `agent.run(..., stream=True)` का उपयोग करता है। क्लाइंट मॉडल और स्थानीय HTTP सेवा तैयार करता है; उदाहरण बंद होते समय अपने क्लाइंट और मैनेजर को बंद कर देता है। देखें [आधिकारिक Foundry Local इंटीग्रेशन](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Node.js 22 या बाद के संस्करण का उपयोग करें। पढ़ें [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` मैनेजर लौटाता है, जो वेब सेवा शुरू करता है। उदाहरण मॉडल लोड करता है और खोजे गए URL तथा `/v1`का उपयोग करके OpenAI क्लाइंट बनाता है। इसका अपना `ChatAgent` निर्देश, सहेजा गया इतिहास और उपयोगकर्ता संदेश भेजता है; यह हर चरण को मेमोरी में मौजूद एक ऐरे में सहेजता है।

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

पढ़ें [`SingleAgent.cs`](../../../csharp/SingleAgent.cs)। उदाहरण एक्ज़ीक्यूशन प्रोवाइडर और मॉडल तैयार करता है, स्थानीय सेवा शुरू करता है और एक OpenAI `ChatClient` क्लाइंट बनाता है, जो खोजे गए URL की ओर निर्देशित होता है। `AsAIAgent()` उस क्लाइंट को Agent Framework `AIAgent`. `RunAsync()` के रूप में रैप करता है और जवाब लौटाता है; `RunStreamingAsync()` अपडेट देता है। प्रोजेक्ट .NET 10 को लक्षित करता है और `Microsoft.Agents.AI.OpenAI` 1.28.0 का संदर्भ देता है। नए संस्करणों के लिए देखें [Agent Framework रिलीज़ नोट्स](https://github.com/microsoft/agent-framework/releases) और [आधिकारिक OpenAI इंटीग्रेशन](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**अपेक्षित परिणाम:** Python और C# एक पूरा चुटकुला और स्ट्रीम किया गया जवाब प्रिंट करते हैं। JavaScript उदाहरण एक पूरा जवाब प्रिंट करता है। शब्दावली मॉडल और हर बार चलाने के अनुसार बदलती है।

> **समस्या-निवारण:** अगर मॉडल नहीं मिलता या लोड नहीं होता, तो भाग 1–2 में उपलब्ध उपनाम और हार्डवेयर जाँचें। पुराने SDK के उदाहरणों को मिलाने के बजाय, चुने हुए प्रोजेक्ट की मैनिफ़ेस्ट फ़ाइल में निर्भरता के संस्करण जाँचें।

### अभ्यास 3 - व्यक्तित्व बदलें

निर्देश एजेंट के जवाब को आकार देने में मदद करते हैं। अपने चुने हुए उदाहरण में `instructions` टेक्स्ट को बदलकर नीचे दी गई भूमिकाओं में से कोई एक आज़माएँ:

| व्यक्तित्व | निर्देशों के उदाहरण |
|---------|----------------------|
| कोड समीक्षक | “पठनीयता और शुद्धता के बारे में रचनात्मक प्रतिक्रिया दें।” |
| यात्रा गाइड | “आगंतुक के लिए गतिविधियाँ सुझाएँ और हर सुझाव को संक्षेप में समझाएँ।” |
| सुकराती शिक्षक | “तुरंत जवाब देने के बजाय सवालों के ज़रिए शिक्षार्थी का मार्गदर्शन करें।” |
| तकनीकी लेखक | “तकनीकी विचारों को स्पष्ट रूप से समझाएँ और एक छोटा उदाहरण शामिल करें।” |

1. भूमिका के अनुरूप उपयोगकर्ता प्रॉम्प्ट बदलें।
2. उदाहरण को फिर से चलाएँ और जवाब की तुलना मूल जवाब से करें।
3. निर्देशों को अधिक विशिष्ट बनाएँ और एक बार फिर आज़माएँ।

**अपेक्षित परिणाम:** जवाब में नई भूमिका झलकनी चाहिए, हालाँकि निर्देशों से सही या नियमों के अनुरूप आउटपुट की गारंटी नहीं मिलती।

### अभ्यास 4 - चरणों के बीच संदर्भ बनाए रखें

एजेंट के निर्देशों का यह अर्थ अपने-आप नहीं होता कि अलग-अलग कॉल एक ही बातचीत साझा करते हैं। एक **सेशन** बातचीत का संदर्भ रखता है; दोनों कॉल के लिए उसका फिर से उपयोग करें। वर्कशॉप के Python और C# एकल-एजेंट नमूने साझा सेशन पास नहीं करते, इसलिए उनकी दो कॉल को मेमोरी के प्रदर्शन के रूप में प्रस्तुत नहीं करना चाहिए। इस अभ्यास के लिए, कॉल बदलने से पहले एजेंट के निर्देशों को “You are a helpful assistant” में बदलें।

Python नमूने में, `agent`बनाने के बाद, `try` के अंदर मौजूद नॉन-स्ट्रीमिंग और स्ट्रीमिंग प्रदर्शन वाले ब्लॉकों को इससे बदलें:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

C# नमूने में, `joker`बनाने के बाद, `var prompt` से लेकर स्ट्रीमिंग आउटपुट तक के कोड को इससे बदलें:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

ये मौजूदा नमूना मेथड के अंदर जोड़े जाने वाले अंश हैं, अलग से चलने वाली फ़ाइलें नहीं। JavaScript में, एकल-एजेंट नमूना पहले से ही `this.history`को बनाए रखता है। उसकी मौजूदा `agent.run()` कॉल और प्रिंट स्टेटमेंट को, क्लीनअप से पहले, इससे बदलें:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

दोनों कॉल एक ही एजेंट इंस्टेंस का उपयोग करती हैं। उसका इतिहास केवल मेमोरी में रहता है और प्रक्रिया समाप्त होने पर खो जाता है।

**अपेक्षित परिणाम:** दूसरे जवाब में पहली बारी का नाम इस्तेमाल हो सकता है। अगर ऐसा न हो, तो संदेशों या सेशन की जाँच करें और फिर प्रयास करें; जनरेट किए गए जवाब नियतात्मक नहीं होते। देखें [Agent Framework बातचीत और मेमोरी](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### अभ्यास 5 - संरचित आउटपुट माँगें

एजेंट से कहें कि वह एक छोटा वाक्य देने वाला JSON ऑब्जेक्ट लौटाए, जिसमें `sentiment` और `summary` फ़ील्ड हों। नीचे दिया गया Python अभ्यास मौजूदा एकल-एजेंट नमूने पर आधारित है: इम्पोर्ट के पास `import json` जोड़ें, एजेंट के निर्देशों को बदलकर `Return only JSON with string fields sentiment and summary.`करें और `try` के अंदर के प्रदर्शन कॉल को इससे बदलें:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

JavaScript या C#में, निर्देशों में भी यही बदलाव करें और नमूने के लौटाए गए टेक्स्ट का उपयोग `JSON.parse` या `System.Text.Json.JsonDocument.Parse`के साथ करें। पार्स त्रुटियों को संभालें और उपयोग करने से पहले जाँचें कि दोनों फ़ील्ड मौजूद हैं और उनमें स्ट्रिंग हैं। उदाहरण को कई बार चलाएँ और अगर सत्यापन विफल हो, तो कच्चे जवाबों की तुलना करें।

**अपेक्षित परिणाम:** आपको उपयोगी JSON ऑब्जेक्ट मिल सकता है, लेकिन केवल निर्देश किसी स्कीमा को लागू नहीं करते और न ही वैध जवाब की गारंटी देते हैं। मॉडल के स्वयं बताए गए विश्वास को कभी भी कैलिब्रेट की गई प्रायिकता न मानें। समर्थित संरचित-आउटपुट विकल्पों के लिए देखें [Agent Framework संरचित आउटपुट गाइड](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## मुख्य बातें

| अवधारणा | आपने क्या सीखा |
|---------|-----------------|
| भूमिका | निर्देश व्यवहार का मार्गदर्शन करते हैं, लेकिन इसकी गारंटी नहीं देते। |
| फ़्रेमवर्क और कस्टम कोड | Python और C# Agent Framework का उपयोग करते हैं; JavaScript अपना रैपर लागू करता है। |
| बातचीत | संदर्भ बनाए रखने के लिए सेशन का फिर से उपयोग करें या इतिहास को स्पष्ट रूप से सुरक्षित रखें। |
| संरचित आउटपुट | मॉडल के आउटपुट को पार्स और सत्यापित करें, भले ही JSON माँगा गया हो। |
| स्थानीय एक्ज़ीक्यूशन | Foundry Local डिवाइस पर मॉडल चलाता है; शुरुआती डाउनलोड के लिए कनेक्टिविटी आवश्यक है। |

## अगले चरण

आगे बढ़ें [भाग 6: मल्टी-एजेंट वर्कफ़्लो](part6-multi-agent-workflows.md) विशिष्ट एजेंटों को एक पाइपलाइन में जोड़ने के लिए।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->