![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग 7: ज़ावा क्रिएटिव राइटर - कैपस्टोन एप्लिकेशन

> **लक्ष्य:** एक बहु-एजेंट एप्लिकेशन देखें, जिसमें चार विशेषीकृत एजेंट स्थानीय मॉडल का उपयोग करके Zava Retail DIY के लिए लेखों का मसौदा तैयार करने में सहयोग करते हैं।

यह कार्यशाला की **कैपस्टोन लैब** है। इसमें आपने जो कुछ सीखा है, वह सब एक साथ आता है - SDK एकीकरण (भाग 3), स्थानीय डेटा से पुनर्प्राप्ति (भाग 4), एजेंट व्यक्तित्व (भाग 5), और बहु-एजेंट ऑर्केस्ट्रेशन (भाग 6) — एक संपूर्ण एप्लिकेशन में, जो उपलब्ध है **Python**, **JavaScript**, और **C#**.

---

## आप क्या जानेंगे

| अवधारणा | Zava Writer में स्थान |
|---------|----------------------------|
| मॉडल की तैयारी | साझा कॉन्फ़िगरेशन स्थानीय मॉडल चुनता, डाउनलोड करता और लोड करता है |
| RAG-शैली पुनर्प्राप्ति | प्रोडक्ट एजेंट स्थानीय कैटलॉग में खोज करता है |
| एजेंट विशेषज्ञता | अलग-अलग सिस्टम प्रॉम्प्ट वाले 4 एजेंट |
| स्ट्रीमिंग आउटपुट | राइटर रीयल टाइम में टोकन देता है |
| संरचित हस्तांतरण | रिसर्चर → JSON, एडिटर → JSON निर्णय |
| फ़ीडबैक लूप | एडिटर अधिकतम दो संशोधन माँग सकता है |

---

## आर्किटेक्चर

Zava Creative Writer एक **मूल्यांकनकर्ता-संचालित फ़ीडबैक वाले क्रमिक पाइपलाइन**. का उपयोग करता है। तीनों भाषा कार्यान्वयन एक ही आर्किटेक्चर का अनुसरण करते हैं:

![Zava Creative Writer आर्किटेक्चर](../../../translated_images/hi/part7-zava-architecture.6abd0d700b667bf6.webp)

### चार एजेंट

| एजेंट | इनपुट | आउटपुट | उद्देश्य |
|-------|-------|--------|---------|
| **रिसर्चर** | विषय + वैकल्पिक फ़ीडबैक | `{"web": [{url, name, description}, ...]}` | LLM के माध्यम से पृष्ठभूमि अनुसंधान जुटाता है |
| **प्रोडक्ट खोज** | प्रोडक्ट संदर्भ स्ट्रिंग | मेल खाते प्रोडक्ट की सूची | LLM द्वारा तैयार क्वेरी + स्थानीय कैटलॉग में कीवर्ड खोज |
| **राइटर** | अनुसंधान + प्रोडक्ट + असाइनमेंट + फ़ीडबैक | स्ट्रीम किया गया लेख-पाठ (यहाँ विभाजित `---`) | रीयल टाइम में पत्रिका-स्तर का लेख तैयार करता है |
| **एडिटर** | लेख + राइटर का स्व-फ़ीडबैक | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | गुणवत्ता की समीक्षा करता है और आवश्यकता पड़ने पर पुनः प्रयास शुरू करता है |

### पाइपलाइन प्रवाह

1. **रिसर्चर** विषय प्राप्त करता है और संरचित अनुसंधान नोट्स तैयार करता है (JSON)
2. **प्रोडक्ट खोज** LLM द्वारा तैयार खोज शब्दों का उपयोग करके स्थानीय प्रोडक्ट कैटलॉग में क्वेरी करता है
3. **राइटर** अनुसंधान + प्रोडक्ट + असाइनमेंट को मिलाकर स्ट्रीमिंग लेख तैयार करता है, और उसके बाद स्व-फ़ीडबैक जोड़ता है `---` विभाजक
4. **एडिटर** लेख की समीक्षा करता है और JSON निर्णय लौटाता है:
   - `"accept"` → पाइपलाइन पूरी होती है
   - `"revise"` → फ़ीडबैक रिसर्चर और राइटर को वापस भेजा जाता है (अधिकतम 2 पुनः प्रयास)

> **महत्वपूर्ण:** रिसर्चर मॉडल का उपयोग करके नोट्स तैयार करता है; यह वेब पर खोज नहीं करता और न ही स्रोतों की पुष्टि करता है। लेख का उपयोग करने से पहले सभी तथ्यों और उद्धरणों की जाँच करें। एडिटर का निर्णय भी मॉडल द्वारा तैयार किया जाता है और गुणवत्ता की गारंटी नहीं देता।

यदि एडिटर अमान्य JSON या अपरिचित निर्णय लौटाता है, तो लेख को स्वीकार करने के बजाय पाइपलाइन त्रुटि बताती है।

---

## पूर्वापेक्षाएँ

- पूरा करें [भाग 6: बहु-एजेंट वर्कफ़्लो](part6-multi-agent-workflows.md)
- एक समर्थित डिवाइस और पर्याप्त डिस्क स्थान, ताकि `phi-3.5-mini` मॉडल रखा जा सके; ज़रूरत पड़ने पर सैंपल इसे डाउनलोड करते हैं
- Python सेवा के लिए Python 3.11–3.14; JavaScript के लिए Node.js 22 या बाद का संस्करण; या C के लिए .NET 10 SDK#

---

## अभ्यास

### अभ्यास 1 - Zava Creative Writer चलाएँ

अपनी भाषा चुनें और एप्लिकेशन चलाएँ:

<details>
<summary><strong>🐍 Python - FastAPI वेब सेवा</strong></summary>

Python संस्करण स्थानीय **वेब सेवा** के रूप में चलता है, जिसमें REST API है। यह कार्यशाला का उदाहरण है, उत्पादन के लिए सुदृढ़ किया गया बैकएंड नहीं।

**सेटअप (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**सेटअप (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**चलाएँ:**
```bash
uvicorn main:app --reload
```

**इसे किसी दूसरे टर्मिनल से जाँचें (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**इसे किसी दूसरे टर्मिनल से जाँचें (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

एंडपॉइंट में `text/event-stream` घोषित है, लेकिन यह Server-Sent Events के बजाय newline-delimited JSON भेजता है। PowerShell प्रतिक्रिया को बफ़र कर सकता है। एडिटर के संशोधन और अंतिम मूल्यांकन रिकॉर्ड, प्रत्येक अपनी अलग JSON पंक्ति पर दिखाई देते हैं।

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript संस्करण **CLI एप्लिकेशन**, के रूप में चलता है और एजेंट की प्रगति तथा लेख सीधे कंसोल पर प्रिंट करता है।

**सेटअप:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**चलाएँ:**
```bash
node main.mjs
```

आपको यह दिखाई देगा:
1. Foundry Local मॉडल डाउनलोड और लोड होने की स्थिति
2. स्थिति संदेशों के साथ प्रत्येक एजेंट क्रम से निष्पादित होता है
3. लेख रीयल टाइम में कंसोल पर स्ट्रीम होता है
4. एडिटर का स्वीकार/संशोधित करने का निर्णय

</details>

<details>
<summary><strong>💜 C# - .NET कंसोल ऐप</strong></summary>

C# संस्करण **.NET कंसोल एप्लिकेशन** के रूप में चलता है और इसमें वही पाइपलाइन तथा स्ट्रीमिंग आउटपुट होता है।

**सेटअप:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**चलाएँ:**
```bash
dotnet run
```

JavaScript संस्करण जैसा ही आउटपुट पैटर्न - एजेंट स्थिति संदेश, स्ट्रीम किया गया लेख और एडिटर का निर्णय।

</details>

---

### अभ्यास 2 - कोड संरचना का अध्ययन करें

हर भाषा कार्यान्वयन में समान तार्किक घटक होते हैं। संरचनाओं की तुलना करें:

**Python** (`src/api/`):
| फ़ाइल | उद्देश्य |
|------|---------|
| `foundry_config.py` | साझा Foundry Local प्रबंधक, मॉडल और क्लाइंट |
| `orchestrator.py` | फ़ीडबैक लूप के साथ पाइपलाइन समन्वय |
| `main.py` | FastAPI एंडपॉइंट (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON आउटपुट वाला LLM-आधारित अनुसंधान |
| `agents/product/product.py` | LLM द्वारा तैयार क्वेरी + कीवर्ड खोज |
| `agents/writer/writer.py` | स्ट्रीमिंग लेख निर्माण |
| `agents/editor/editor.py` | JSON-आधारित स्वीकार/संशोधित करने का निर्णय |

**JavaScript** (`src/javascript/`):
| फ़ाइल | उद्देश्य |
|------|---------|
| `foundryConfig.mjs` | साझा Foundry Local कॉन्फ़िगरेशन और डाउनलोड स्थिति |
| `main.mjs` | ऑर्केस्ट्रेटर + CLI एंट्री पॉइंट |
| `researcher.mjs` | LLM-आधारित अनुसंधान एजेंट |
| `product.mjs` | LLM क्वेरी निर्माण + कीवर्ड खोज |
| `writer.mjs` | स्ट्रीमिंग लेख निर्माण (async जनरेटर) |
| `editor.mjs` | JSON स्वीकार/संशोधित करने का निर्णय |
| `products.mjs` | प्रोडक्ट कैटलॉग डेटा |

**C#** (`src/csharp/`):
| फ़ाइल | उद्देश्य |
|------|---------|
| `Program.cs` | संपूर्ण पाइपलाइन: मॉडल लोड करना, एजेंट, ऑर्केस्ट्रेटर, फ़ीडबैक लूप |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI पैकेज वाला .NET 10 प्रोजेक्ट |

> **डिज़ाइन नोट:** Python प्रत्येक एजेंट को उसकी अपनी फ़ाइल में रखता है/डायरेक्टरी (बड़ी टीमों के लिए उपयुक्त)। JavaScript हर एजेंट के लिए एक मॉड्यूल का उपयोग करता है (मध्यम आकार के प्रोजेक्ट के लिए उपयुक्त)। C# सब कुछ एक ही फ़ाइल में स्थानीय फ़ंक्शन के साथ रखता है (स्व-निहित उदाहरणों के लिए उपयुक्त)। उत्पादन में वह पैटर्न चुनें जो आपकी टीम की परंपराओं के अनुकूल हो।

---

### अभ्यास 3 - साझा कॉन्फ़िगरेशन का पता लगाएँ

पाइपलाइन का हर एजेंट एक ही Foundry Local मॉडल क्लाइंट साझा करता है। देखें कि प्रत्येक भाषा में इसे कैसे सेट किया जाता है:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

यह अंश दिखाता है कि उपनाम कैसे लोड किए गए मॉडल और स्थानीय HTTP क्लाइंट में बदलता है। सभी एजेंट `client` और `model_id`को इम्पोर्ट करते हैं; पूरी फ़ाइल में विफल सेटअप को सँभालना और शटडाउन पर क्लाइंट, सेवा, मॉडल तथा प्रबंधक को बंद करना भी शामिल है।

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

यह अंश क्लाइंट बनाने से पहले सेवा शुरू करता है और मॉडल तैयार करता है। सभी एजेंट `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs का शीर्ष भाग</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

एजेंट फ़ंक्शन साझा `chatClient` का उपयोग उसी फ़ाइल में करते हैं। पूरे सैंपल में निष्पादन प्रदाताओं का पता लगाना भी शामिल है, जो रनटाइम घटक हैं और हार्डवेयर त्वरण सक्षम कर सकते हैं।

</details>

> **मुख्य पैटर्न:** मॉडल चुनें, आवश्यक होने पर डाउनलोड करें और अनुरोध भेजने से पहले लोड करें। Python सैंपल लोडिंग के बाद अपनी वेब सेवा शुरू करता है; JavaScript और C# सैंपल अपनी सेवाएँ पहले शुरू करते हैं। हर सैंपल गतिशील रूप से निर्धारित सेवा URL का उपयोग करता है।

---

### अभ्यास 4 - फ़ीडबैक लूप समझें

फ़ीडबैक लूप ही इस पाइपलाइन को "स्मार्ट" बनाता है - एडिटर संशोधन के लिए काम वापस भेज सकता है। तर्क का पता लगाएँ:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**विचार करने के लिए प्रश्न:**
- पुनः प्रयास की सीमा 2 क्यों है? इसे बढ़ाने पर क्या होगा?
- रिसर्चर को क्यों `researchFeedback` मिलता है, जबकि राइटर को `editorFeedback`?
- क्या होगा यदि एडिटर हमेशा "संशोधित करें" कहे?

---

### अभ्यास 5 - किसी एजेंट में बदलाव करें

एक एजेंट का व्यवहार बदलकर देखें और पाइपलाइन पर उसका प्रभाव देखें:

| बदलाव | क्या बदलें |
|-------------|----------------|
| **अधिक सख़्त एडिटर** | एडिटर का सिस्टम प्रॉम्प्ट बदलें ताकि वह हमेशा कम-से-कम एक संशोधन माँगे |
| **लंबे लेख** | राइटर का प्रॉम्प्ट "800-1000 शब्दों" से बदलकर "1500-2000 शब्दों" का करें |
| **अलग-अलग प्रोडक्ट** | प्रोडक्ट कैटलॉग में प्रोडक्ट जोड़ें या उनमें बदलाव करें |
| **नया अनुसंधान विषय** | डिफ़ॉल्ट `researchContext` को किसी अलग विषय में बदलें |
| **केवल JSON लौटाने वाला रिसर्चर** | रिसर्चर से 3-5 के बजाय 10 आइटम लौटवाएँ |

> **सुझाव:** चूँकि तीनों भाषाओं में एक ही आर्किटेक्चर लागू किया गया है, इसलिए आप अपनी सहज भाषा में वही बदलाव कर सकते हैं।

---

### अभ्यास 6 - पाँचवाँ एजेंट जोड़ें

एक नया एजेंट जोड़कर पाइपलाइन का विस्तार करें। कुछ सुझाव:

| एजेंट | पाइपलाइन में स्थान | उद्देश्य |
|-------|-------------------|---------|
| **तथ्य-जाँचकर्ता** | राइटर के बाद, एडिटर से पहले | अनुसंधान डेटा के आधार पर दावों की पुष्टि करें |
| **SEO अनुकूलक** | एडिटर की स्वीकृति के बाद | मेटा विवरण, कीवर्ड और स्लग जोड़ें |
| **चित्रकार** | एडिटर की स्वीकृति के बाद | लेख के लिए छवि प्रॉम्प्ट बनाएँ |
| **अनुवादक** | एडिटर की स्वीकृति के बाद | लेख का किसी दूसरी भाषा में अनुवाद करें |

**चरण:**
1. एजेंट का सिस्टम प्रॉम्प्ट लिखें
2. एजेंट फ़ंक्शन बनाएँ (जो आपकी भाषा में मौजूदा पैटर्न से मेल खाता हो)
3. ऑर्केस्ट्रेटर में उसे सही जगह जोड़ें
4. आउटपुट लॉगिंग/को अपडेट करें, ताकि नए एजेंट का योगदान दिखाई दे

---

## Foundry Local और एजेंट साथ मिलकर कैसे काम करते हैं

यह एप्लिकेशन विशेषीकृत एजेंट बनाने के लिए सामान्य चैट कॉल और केंद्रित प्रॉम्प्ट का उपयोग करता है। ऑर्केस्ट्रेशन एप्लिकेशन में लिखा गया है, किसी एजेंट फ़्रेमवर्क द्वारा उपलब्ध नहीं कराया गया है:

| परत | घटक | भूमिका |
|-------|-----------|------|
| **रनटाइम** | Foundry Local | मॉडल को स्थानीय रूप से डाउनलोड, प्रबंधित और सर्व करता है |
| **क्लाइंट** | OpenAI SDK | स्थानीय एंडपॉइंट को चैट कम्प्लीशन भेजता है |
| **एजेंट** | सिस्टम प्रॉम्प्ट + चैट कॉल | केंद्रित निर्देशों के माध्यम से विशेषीकृत व्यवहार |
| **ऑर्केस्ट्रेटर** | पाइपलाइन समन्वयक | डेटा प्रवाह, क्रम और फ़ीडबैक लूप प्रबंधित करता है |

मुख्य बात: ऑर्केस्ट्रेशन के इन्हीं व्यापक विचारों का उपयोग स्थानीय एंडपॉइंट के साथ किया जा सकता है। मॉडल की क्षमताएँ, आउटपुट गुणवत्ता और समर्थित API किसी क्लाउड सेवा से भिन्न हो सकते हैं। फ़्रेमवर्क-आधारित अलग तरीके के लिए देखें [Microsoft Agent Framework के साथ Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## मुख्य निष्कर्ष

| अवधारणा | आपने क्या सीखा |
|---------|-----------------|
| एप्लिकेशन आर्किटेक्चर | साझा कॉन्फ़िगरेशन और अलग-अलग एजेंटों वाले बहु-एजेंट उदाहरण की संरचना कैसे करें |
| मॉडल की तैयारी | मॉडल का चयन, कैश, लोड और उससे कनेक्ट कैसे करें |
| एजेंट विशेषज्ञता | चारों एजेंटों में से हर एक के केंद्रित निर्देश और विशिष्ट आउटपुट फ़ॉर्मैट हैं |
| स्ट्रीमिंग जनरेशन | राइटर रीयल टाइम में टोकन देता है, जिससे उत्तरदायी UI बनाना संभव होता है |
| फ़ीडबैक लूप | एडिटर-संचालित पुनः प्रयास संशोधन माँग सकता है, लेकिन आउटपुट की फिर भी समीक्षा आवश्यक है |
| भाषाओं में साझा पैटर्न | Python, JavaScript और C में एक ही आर्किटेक्चर काम करता है# |
| स्थानीय API | Foundry Local स्थानीय इन्फ़रेंस के लिए OpenAI-संगत एंडपॉइंट उपलब्ध कराता है |

---

## अगला चरण

आगे बढ़ें [भाग 8: मूल्यांकन-आधारित विकास](part8-evaluation-led-development.md) ताकि अपने एजेंटों के लिए स्वर्ण-मानक डेटासेट, नियम-आधारित जाँच और LLM-as-judge स्कोरिंग का उपयोग करके एक व्यवस्थित मूल्यांकन फ़्रेमवर्क बनाया जा सके।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->