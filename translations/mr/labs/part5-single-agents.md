![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग ५: Agent Framework वापरून AI एजंट तयार करणे

> **उद्दिष्ट:** सूचना आणि निश्चित भूमिका असलेला, स्थानिक Foundry Local मॉडेलद्वारे चालणारा एजंट तयार करा.

## AI एजंट म्हणजे काय?

भाग ३ मध्ये तुम्ही मॉडेलला प्रॉम्प्ट पाठवला. एजंटमध्ये त्या मॉडेलभोवती सूचना आणि कार्ये चालवण्याची पद्धत जोडली जाते: उदाहरणार्थ, तुम्ही त्याला मदत करणाऱ्या कोड समीक्षकाप्रमाणे काम करण्यास सांगू शकता. काही एजंट साधने वापरू शकतात किंवा संभाषणाचा इतिहास जतन करू शकतात, पण या क्षमता कॉन्फिगर कराव्या लागतात; “एजंट” या शब्दामुळे त्या आपोआप मिळत नाहीत.

या प्रयोगशाळेत तुम्ही एजंट चालवाल, त्याची भूमिका बदलाल आणि वेगवेगळ्या टर्नमध्ये संदर्भ कसा पुढे नेता येतो ते पाहाल. उत्तर अजूनही मॉडेलच तयार करते, त्यामुळे महत्त्वाचे निकाल तपासा.

![ChatAgent पॅटर्न](../../../translated_images/mr/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) वेगवेगळ्या मॉडेल प्रदात्यांसाठी एजंट अॅब्स्ट्रॅक्शन पुरवते. Python मध्ये त्याचे Foundry Local इंटिग्रेशन वापरले जाते. C# स्थानिक सेवेकडे निर्देशित केलेला सर्वसाधारण OpenAI-सुसंगत चॅट क्लायंट वापरते; फ्रेमवर्कच्या [Foundry Local इंटिग्रेशन मार्गदर्शिकेत](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) सध्या नेटिव्ह .NET प्रदात्याची नोंद नाही. JavaScript उदाहरण त्याऐवजी OpenAI क्लायंटभोवती एक लहान **हाताने लिहिलेला रॅपर** `ChatAgent` तयार करते; हे Agent Framework इंटिग्रेशन नाही.

| संकल्पना | या कार्यशाळेत |
|---------|------------------|
| क्लायंट | एजंटला स्थानिक मॉडेलशी जोडतो. |
| सूचना | भूमिका आणि अपेक्षित वर्तन वर्णन करतात. |
| चालवणे | कार्य पाठवते आणि प्रतिसाद मिळवते. |
| सत्र किंवा इतिहास | पुन्हा वापरल्यास मागील टर्नचा संदर्भ पुढे नेतो. |

---

## सराव

### सराव १ - एजंट पॅटर्न समजून घ्या

एजंटमध्ये मॉडेल क्लायंट, सूचना आणि आवाहन यांचा समावेश असतो. सूचना वापरकर्त्याच्या संदेशापेक्षा वेगळ्या असतात: त्या एजंटची सातत्यपूर्ण भूमिका सांगतात, तर वापरकर्त्याचा संदेश त्या रनसाठीचे कार्य देतो.

कोड समीक्षकाचा विचार करा. त्याच्या सूचनांमध्ये विधायक अभिप्राय देण्यास सांगितले जाऊ शकते; वापरकर्त्याचा संदेश समीक्षणासाठीचा कोड देतो. त्याऐवजी सूचनांमध्ये छोटा सारांश मागितला असता, तर उत्तर कसे बदलले असते?

### सराव २ - एकल-एजंट उदाहरण चालवा

एक भाषा निवडा. पहिल्या रनमध्ये मॉडेल आणि एक्झिक्यूशन प्रदाते डाउनलोड होऊ शकतात, त्यामुळे पुरेसा वेळ आणि डिस्क स्पेस ठेवा. नमुन्यांमध्ये वेगवेगळी उपनावे वापरली आहेत: Python मध्ये `phi-4-mini`; JavaScript आणि C# वापरतात `phi-3.5-mini`. एखादे उपनाव उपलब्ध नसल्यास, येथून सुसंगत चॅट मॉडेल निवडा `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Python 3.11–3.14 वापरा. रिपॉझिटरीच्या मूळ फोल्डरमधून कार्यशाळेचे वातावरण तयार करा:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

macOS किंवा Linux वर:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

वाचा [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). हे `Agent` येथून इम्पोर्ट करते `agent_framework` आणि `FoundryLocalClient` येथून `agent_framework.foundry`तयार करते `FoundryLocalClient(model=alias)`आणि ते `Agent(client=client, ...)`कडे देते. हे `result.text`मुद्रित करते, त्यानंतर स्ट्रीम केलेल्या प्रतिसादासाठी `agent.run(..., stream=True)` वापरते. क्लायंट मॉडेल आणि स्थानिक HTTP सेवा तयार करतो; नमुना बंद होताना क्लायंट आणि मॅनेजर बंद करतो. अधिक माहितीसाठी पहा [अधिकृत Foundry Local इंटिग्रेशन](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Node.js 22 किंवा त्यानंतरची आवृत्ती वापरा. वाचा [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` मॅनेजर परत करते, जो वेब सेवा सुरू करतो. नमुना मॉडेल लोड करतो आणि शोधलेल्या URL सोबत `/v1`वापरून OpenAI क्लायंट तयार करतो. त्याचा `ChatAgent` सूचना, जतन केलेला इतिहास आणि वापरकर्त्याचा संदेश पाठवतो; प्रत्येक टर्न इन-मेमरी अॅरेमध्ये जतन करतो.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

वाचा [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). नमुना एक्झिक्यूशन प्रदाते आणि मॉडेल तयार करतो, स्थानिक सेवा सुरू करतो आणि शोधलेल्या URL कडे निर्देशित केलेला OpenAI `ChatClient` तयार करतो. `AsAIAgent()` त्या क्लायंटला Agent Framework `AIAgent`. `RunAsync()` म्हणून गुंडाळतो. तो प्रतिसाद परत करतो; `RunStreamingAsync()` अपडेट्स देतो. प्रकल्प .NET 10 ला लक्ष्य करतो आणि `Microsoft.Agents.AI.OpenAI` 1.28.0 चा संदर्भ घेतो. नवीन आवृत्त्यांसाठी तपासा [Agent Framework च्या रिलीझ नोट्स](https://github.com/microsoft/agent-framework/releases) आणि [अधिकृत OpenAI इंटिग्रेशन](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**अपेक्षित परिणाम:** Python आणि C# पूर्ण विनोद आणि स्ट्रीम केलेला प्रतिसाद मुद्रित करतात. JavaScript उदाहरण एक पूर्ण प्रतिसाद मुद्रित करते. शब्दरचना मॉडेल आणि रननुसार बदलते.

> **समस्यानिवारण:** मॉडेल सापडत नसेल किंवा लोड होत नसेल, तर भाग १–२ मधील उपलब्ध उपनावे आणि हार्डवेअर तपासा. जुन्या SDK मधील उदाहरणे एकत्र वापरण्याऐवजी निवडलेल्या प्रकल्पाच्या मॅनिफेस्टमधील अवलंबित्वांच्या आवृत्त्या तपासा.

### सराव ३ - व्यक्तिमत्त्व बदला

सूचना एजंटचा प्रतिसाद घडवण्यास मदत करतात. तुमच्या निवडलेल्या नमुन्यातील `instructions` मजकूर बदलून खालीलपैकी एखादी भूमिका वापरून पाहा:

| व्यक्तिमत्त्व | सूचनांचे उदाहरण |
|---------|----------------------|
| कोड समीक्षक | “वाचनीयता आणि अचूकतेबद्दल विधायक अभिप्राय द्या.” |
| प्रवास मार्गदर्शक | “प्रवाशांसाठी उपक्रम सुचवा आणि प्रत्येक निवडीचे थोडक्यात स्पष्टीकरण द्या.” |
| सोक्रेटिक शिक्षक | “लगेच उत्तर देण्याऐवजी प्रश्न विचारून शिकणाऱ्याला मार्गदर्शन करा.” |
| तांत्रिक लेखक | “तांत्रिक कल्पना स्पष्टपणे समजावून सांगा आणि एक छोटे उदाहरण द्या.” |

1. भूमिकेला साजेसा वापरकर्ता प्रॉम्प्ट बदला.
2. उदाहरण पुन्हा चालवून उत्तराची मूळ उत्तराशी तुलना करा.
3. सूचना अधिक विशिष्ट करा आणि पुन्हा एकदा प्रयत्न करा.

**अपेक्षित परिणाम:** प्रतिसादात नवीन भूमिका दिसली पाहिजे; मात्र सूचनांमुळे अचूक किंवा नियमांनुसार आउटपुट मिळण्याची हमी नसते.

### सराव ४ - टर्नदरम्यान संदर्भ पुढे न्या

एजंटच्या सूचनांचा अर्थ स्वतंत्र कॉलमध्ये संभाषण आपोआप सामायिक होते असा नाही. एक **सत्र** संभाषणाचा संदर्भ ठेवते; दोन्ही कॉलसाठी तेच पुन्हा वापरा. कार्यशाळेतील Python आणि C# एकल-एजंट नमुने सामायिक सत्र देत नाहीत, त्यामुळे त्यांचे दोन कॉल मेमरीचे प्रात्यक्षिक म्हणून दाखवू नयेत. या सरावासाठी, कॉल बदलण्यापूर्वी एजंटच्या सूचना “तुम्ही मदत करणारे सहाय्यक आहात” अशा बदला.

Python नमुन्यात, `agent`तयार केल्यानंतर, मधील नॉन-स्ट्रीमिंग आणि स्ट्रीमिंग प्रात्यक्षिक ब्लॉक्स `try` याने बदला:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

C# नमुन्यात, `joker`तयार केल्यानंतर, `var prompt` स्ट्रीमिंग आउटपुटपर्यंतचा कोड याने बदला:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

हे विद्यमान नमुना पद्धतींमधील भर आहेत, स्वतंत्र फाइल्स नाहीत. JavaScript एकल-एजंट नमुना आधीच `this.history`जतन करतो. त्यातील विद्यमान `agent.run()` कॉल आणि प्रिंट स्टेटमेंट, क्लीनअप करण्यापूर्वी, याने बदला:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

दोन्ही कॉलमध्ये तोच एजंट इन्स्टन्स वापरला आहे. त्याचा इतिहास फक्त मेमरीमध्ये असतो आणि प्रक्रिया संपल्यावर नाहीसा होतो.

**अपेक्षित परिणाम:** दुसऱ्या प्रतिसादात पहिल्या टर्नमधील नाव वापरले जाऊ शकते. तसे न झाल्यास, संदेश किंवा सत्र तपासून पुन्हा प्रयत्न करा; तयार केलेली उत्तरे निर्धारक नसतात. पहा [Agent Framework संभाषणे आणि मेमरी](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### सराव ५ - संरचित आउटपुट मागवा

एजंटला `sentiment` आणि `summary` फील्ड असलेला JSON ऑब्जेक्ट परत करण्यास सांगा. पुढील Python सराव विद्यमान एकल-एजंट नमुन्यावर आधारित आहे: इम्पोर्टजवळ `import json` जोडा, एजंटच्या सूचना `Return only JSON with string fields sentiment and summary.`अशा बदला आणि मधील प्रात्यक्षिक कॉल `try` याने बदला:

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

JavaScript किंवा C#मध्ये, सूचनांमध्ये हाच बदल करा आणि नमुन्याचा परत केलेला मजकूर अनुक्रमे `JSON.parse` किंवा `System.Text.Json.JsonDocument.Parse`यासोबत वापरा. पार्स त्रुटी हाताळा आणि वापरण्यापूर्वी दोन्ही फील्ड अस्तित्वात आहेत व त्यांत स्ट्रिंग्स आहेत याची खात्री करा. उदाहरण अनेकदा चालवा आणि प्रमाणीकरण अयशस्वी झाल्यास मूळ प्रतिसादांची तुलना करा.

**अपेक्षित परिणाम:** तुम्हाला उपयुक्त JSON ऑब्जेक्ट मिळू शकतो, पण केवळ सूचनांमुळे स्कीमा लागू होत नाही किंवा वैध प्रतिसादाची हमी मिळत नाही. मॉडेलने स्वतः सांगितलेल्या आत्मविश्वासाला कॅलिब्रेट केलेली संभाव्यता समजू नका. समर्थित संरचित-आउटपुट पर्यायांसाठी पहा [Agent Framework संरचित आउटपुट मार्गदर्शक](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## मुख्य मुद्दे

| संकल्पना | तुम्ही काय शिकलात |
|---------|-----------------|
| भूमिका | सूचना वर्तनाला दिशा देतात, पण त्याची हमी देत नाहीत. |
| फ्रेमवर्क आणि स्वतःचा कोड | Python आणि C# मध्ये Agent Framework वापरले जाते; JavaScript स्वतःचा रॅपर तयार करते. |
| संभाषण | संदर्भ पुढे नेण्यासाठी सत्र पुन्हा वापरा किंवा इतिहास स्पष्टपणे जतन करा. |
| संरचित आउटपुट | JSON मागितले असले तरी मॉडेलचे आउटपुट पार्स करा आणि त्याची पडताळणी करा. |
| स्थानिक एक्झिक्यूशन | Foundry Local मॉडेल डिव्हाइसवर चालवते; सुरुवातीच्या डाउनलोडसाठी इंटरनेट कनेक्टिव्हिटी आवश्यक आहे. |

## पुढील पायऱ्या

पुढे सुरू ठेवा [भाग ६: बहु-एजंट वर्कफ्लोज](part6-multi-agent-workflows.md) विशेषीकृत एजंट्सना पाइपलाइनमध्ये जोडण्यासाठी.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->