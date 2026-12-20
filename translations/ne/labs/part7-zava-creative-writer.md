![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग ७: Zava Creative Writer - समापन अनुप्रयोग

> **लक्ष्य:** Zava Retail DIY का लागि लेखहरू तयार गर्न चार विशेषज्ञ एजेन्टले सहकार्य गर्ने बहु-एजेन्ट अनुप्रयोग अन्वेषण गर्नुहोस्, जसले स्थानीय मोडेल प्रयोग गर्छ।

यो **समापन प्रयोगशाला** कार्यशालाको हो। यसले तपाईंले सिकेका सबै कुरा — SDK एकीकरण (भाग ३), स्थानीय डेटाबाट पुनःप्राप्ति (भाग ४), एजेन्टका व्यक्तित्वहरू (भाग ५), र बहु-एजेन्ट समन्वय (भाग ६) लाई यहाँ उपलब्ध पूर्ण अनुप्रयोगमा समेट्छ: **Python**, **JavaScript**, र **C#**.

---

## तपाईंले के अन्वेषण गर्नुहुनेछ

| अवधारणा | Zava Writer मा कहाँ |
|---------|----------------------------|
| मोडेल तयारी | साझा कन्फिगरेसनले स्थानीय मोडेल चयन, डाउनलोड र लोड गर्छ |
| RAG-शैलीको पुनःप्राप्ति | उत्पादन एजेन्टले स्थानीय क्याटलग खोज्छ |
| एजेन्ट विशेषज्ञता | फरक प्रणाली प्रम्प्ट भएका ४ एजेन्ट |
| स्ट्रिमिङ आउटपुट | Writer ले टोकनहरू वास्तविक समयमा प्रदान गर्छ |
| संरचित हस्तान्तरण | Researcher → JSON, Editor → JSON निर्णय |
| प्रतिक्रिया चक्र | Editor ले बढीमा दुई पटक संशोधन अनुरोध गर्न सक्छ |

---

## वास्तुकला

Zava Creative Writer ले **मूल्याङ्कनकर्ताद्वारा सञ्चालित प्रतिक्रियासहितको क्रमिक पाइपलाइन**. प्रयोग गर्छ। तीनवटै भाषाका कार्यान्वयनले एउटै वास्तुकला अनुसरण गर्छन्:

![Zava Creative Writer वास्तुकला](../../../translated_images/ne/part7-zava-architecture.6abd0d700b667bf6.webp)

### चार एजेन्ट

| एजेन्ट | इनपुट | आउटपुट | उद्देश्य |
|-------|-------|--------|---------|
| **Researcher** | विषय + वैकल्पिक प्रतिक्रिया | `{"web": [{url, name, description}, ...]}` | LLM मार्फत पृष्ठभूमि अनुसन्धान गर्छ |
| **उत्पादन खोज** | उत्पादनको सन्दर्भ स्ट्रिङ | मेल खाने उत्पादनहरूको सूची | LLM-निर्मित खोज प्रश्नहरू + स्थानीय क्याटलगमा किवर्ड खोज |
| **Writer** | अनुसन्धान + उत्पादनहरू + कार्यादेश + प्रतिक्रिया | स्ट्रिम गरिएको लेखको पाठ (मा विभाजित `---`) | वास्तविक समयमा पत्रिकाको स्तरको लेख तयार गर्छ |
| **Editor** | लेख + Writer को आत्म-प्रतिक्रिया | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | गुणस्तर समीक्षा गर्छ, आवश्यक भए पुनःप्रयास गराउँछ |

### पाइपलाइन प्रवाह

1. **Researcher** ले विषय प्राप्त गर्छ र संरचित अनुसन्धान नोटहरू तयार गर्छ (JSON)
2. **उत्पादन खोज** LLM-निर्मित खोज शब्दहरू प्रयोग गरेर स्थानीय उत्पादन क्याटलगमा खोज्छ
3. **Writer** अनुसन्धान + उत्पादनहरू + कार्यादेशलाई स्ट्रिम हुने लेखमा संयोजन गर्छ र त्यसपछि आत्म-प्रतिक्रिया थप्छ `---` विभाजक
4. **Editor** लेख समीक्षा गर्छ र JSON निर्णय फर्काउँछ:
   - `"accept"` → पाइपलाइन पूरा हुन्छ
   - `"revise"` → प्रतिक्रिया Researcher र Writer लाई फिर्ता पठाइन्छ (अधिकतम २ पुनःप्रयास)

> **महत्त्वपूर्ण:** अनुसन्धानकर्ताले मोडेल प्रयोग गरेर नोटहरू तयार गर्छ; यसले वेब खोज्दैन वा स्रोतहरू प्रमाणित गर्दैन। लेख प्रयोग गर्नुअघि सबै तथ्य र उद्धरण जाँच्नुहोस्। Editor को निर्णय पनि मोडेलले तयार गर्छ र यसले गुणस्तरको प्रत्याभूति गर्दैन।

Editor ले अमान्य JSON वा नचिनिएको निर्णय फर्काएमा, लेख स्वीकृत भएको मान्नुको सट्टा पाइपलाइनले त्रुटि जनाउँछ।

---

## पूर्वापेक्षाहरू

- पूरा गर्नुहोस् [भाग ६: बहु-एजेन्ट कार्यप्रवाह](part6-multi-agent-workflows.md)
- समर्थित उपकरण र पर्याप्त डिस्क ठाउँ `phi-3.5-mini` मोडेलका लागि; आवश्यक भए नमुनाहरूले यसलाई डाउनलोड गर्छन्
- Python सेवाका लागि Python 3.11–3.14; JavaScript का लागि Node.js 22 वा पछिल्लो संस्करण; वा C का लागि .NET 10 SDK#

---

## अभ्यासहरू

### अभ्यास १ - Zava Creative Writer चलाउनुहोस्

आफ्नो भाषा छानेर अनुप्रयोग चलाउनुहोस्:

<details>
<summary><strong>🐍 Python - FastAPI वेब सेवा</strong></summary>

Python संस्करण स्थानीय **वेब सेवा** को रूपमा चल्छ र यसमा REST API छ। यो कार्यशालाको उदाहरण हो, उत्पादनमा प्रयोगका लागि कडाइका साथ सुरक्षित गरिएको ब्याकएन्ड होइन।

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

**चलाउनुहोस्:**
```bash
uvicorn main:app --reload
```

**अर्को टर्मिनलबाट परीक्षण गर्नुहोस् (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**अर्को टर्मिनलबाट परीक्षण गर्नुहोस् (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

एन्डपोइन्टले `text/event-stream` घोषणा गर्छ, तर Server-Sent Events को सट्टा नयाँ लाइनले छुट्याइएको JSON पठाउँछ। PowerShell ले प्रतिक्रियालाई बफर गर्न सक्छ। Editor का संशोधन र अन्तिम मूल्याङ्कनका रेकर्डहरू प्रत्येक छुट्टाछुट्टै JSON लाइनमा देखिन्छन्।

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript संस्करण **CLI अनुप्रयोग**, को रूपमा चल्छ र एजेन्टको प्रगति तथा लेख सिधै कन्सोलमा छाप्छ।

**सेटअप:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**चलाउनुहोस्:**
```bash
node main.mjs
```

तपाईंले यी देख्नुहुनेछ:
1. Foundry Local मोडेल डाउनलोड र लोड हुने स्थिति
2. स्थिति सन्देशसहित क्रमशः कार्यान्वयन हुने प्रत्येक एजेन्ट
3. वास्तविक समयमा कन्सोलमा स्ट्रिम हुने लेख
4. Editor को स्वीकृत/वा संशोधन गर्ने निर्णय

</details>

<details>
<summary><strong>💜 C# - .NET कन्सोल एप</strong></summary>

C# संस्करण **.NET कन्सोल अनुप्रयोग** को रूपमा उही पाइपलाइन र स्ट्रिमिङ आउटपुटसहित चल्छ।

**सेटअप:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**चलाउनुहोस्:**
```bash
dotnet run
```

JavaScript संस्करणजस्तै आउटपुट ढाँचा — एजेन्टको स्थिति सन्देश, स्ट्रिम हुने लेख र Editor को निर्णय।

</details>

---

### अभ्यास २ - कोड संरचना अध्ययन गर्नुहोस्

प्रत्येक भाषाको कार्यान्वयनमा उस्तै तार्किक अवयवहरू छन्। संरचनाहरू तुलना गर्नुहोस्:

**Python** (`src/api/`):
| फाइल | उद्देश्य |
|------|---------|
| `foundry_config.py` | साझा Foundry Local व्यवस्थापक, मोडेल र क्लाइन्ट |
| `orchestrator.py` | प्रतिक्रिया चक्रसहितको पाइपलाइन समन्वय |
| `main.py` | FastAPI एन्डपोइन्टहरू (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON आउटपुटसहितको LLM-आधारित अनुसन्धान |
| `agents/product/product.py` | LLM-निर्मित प्रश्नहरू + किवर्ड खोज |
| `agents/writer/writer.py` | स्ट्रिमिङ लेख उत्पादन |
| `agents/editor/editor.py` | JSON-आधारित स्वीकृत/वा संशोधन गर्ने निर्णय |

**JavaScript** (`src/javascript/`):
| फाइल | उद्देश्य |
|------|---------|
| `foundryConfig.mjs` | साझा Foundry Local कन्फिगरेसन र डाउनलोड स्थिति |
| `main.mjs` | अर्केस्ट्रेटर + CLI प्रवेश बिन्दु |
| `researcher.mjs` | LLM-आधारित अनुसन्धान एजेन्ट |
| `product.mjs` | LLM प्रश्न निर्माण + किवर्ड खोज |
| `writer.mjs` | स्ट्रिमिङ लेख उत्पादन (असिंक जेनेरेटर) |
| `editor.mjs` | JSON स्वीकृत/वा संशोधन गर्ने निर्णय |
| `products.mjs` | उत्पादन क्याटलग डेटा |

**C#** (`src/csharp/`):
| फाइल | उद्देश्य |
|------|---------|
| `Program.cs` | पूर्ण पाइपलाइन: मोडेल लोड, एजेन्ट, अर्केस्ट्रेटर, प्रतिक्रिया चक्र |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI प्याकेजसहितको .NET 10 परियोजना |

> **डिजाइन टिप्पणी:** Python ले प्रत्येक एजेन्टलाई आफ्नै फाइलमा राख्छ/डाइरेक्टरी (ठूला टोलीका लागि उपयुक्त)। JavaScript ले प्रत्येक एजेन्टका लागि एउटा मोड्युल प्रयोग गर्छ (मध्यम आकारका परियोजनाका लागि उपयुक्त)। C# ले स्थानीय फङ्सनहरूसहित सबै कुरा एउटै फाइलमा राख्छ (आत्मनिर्भर उदाहरणका लागि उपयुक्त)। उत्पादन प्रणालीमा आफ्नो टोलीका परम्परासँग मेल खाने ढाँचा छान्नुहोस्।

---

### अभ्यास ३ - साझा कन्फिगरेसनको प्रवाह बुझ्नुहोस्

पाइपलाइनका प्रत्येक एजेन्टले एउटै Foundry Local मोडेल क्लाइन्ट साझा गर्छन्। प्रत्येक भाषामा यो कसरी सेटअप गरिएको छ, अध्ययन गर्नुहोस्:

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

यो अंशले उपनाम कसरी लोड गरिएको मोडेल र स्थानीय HTTP क्लाइन्ट बन्छ भन्ने देखाउँछ। सबै एजेन्टले `client` र `model_id`आयात गर्छन्; पूर्ण फाइलले असफल सेटअप व्यवस्थापन गर्छ र बन्द हुँदा क्लाइन्ट, सेवा, मोडेल तथा व्यवस्थापक बन्द गर्छ।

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

यो अंशले सेवा सुरु गर्छ र क्लाइन्ट निर्माण गर्नुअघि मोडेल तयार पार्छ। सबै एजेन्टले `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs को सुरुआती भाग</strong></summary>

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

एजेन्ट फङ्सनहरूले साझा `chatClient` उही फाइलमा प्रयोग गर्छन्। पूर्ण नमुनाले कार्यान्वयन प्रदायकहरू पनि पहिचान गर्छ, जुन हार्डवेयर प्रवेग सक्षम पार्न सक्ने रनटाइम अवयव हुन्।

</details>

> **मुख्य ढाँचा:** मोडेल चयन गर्नुहोस्, आवश्यक भए डाउनलोड गर्नुहोस् र अनुरोध पठाउनुअघि लोड गर्नुहोस्। Python नमुनाले लोड भएपछि आफ्नो वेब सेवा सुरु गर्छ; JavaScript र C# का नमुनाले भने पहिले सेवा सुरु गर्छन्। प्रत्येकले गतिशील रूपमा तोकिएको सेवा URL प्रयोग गर्छ।

---

### अभ्यास ४ - प्रतिक्रिया चक्र बुझ्नुहोस्

प्रतिक्रिया चक्रले यो पाइपलाइनलाई “स्मार्ट” बनाउँछ — Editor ले काम संशोधनका लागि फिर्ता पठाउन सक्छ। तर्कको प्रवाह हेर्नुहोस्:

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

**विचार गर्नुपर्ने प्रश्नहरू:**
- पुनःप्रयासको सीमा २ किन राखिएको छ? यसलाई बढाउँदा के हुन्छ?
- अनुसन्धानकर्ताले किन पाउँछ `researchFeedback` तर लेखकले पाउँछ `editorFeedback`?
- Editor ले सधैँ “संशोधन गर्नुहोस्” भन्यो भने के हुन्छ?

---

### अभ्यास ५ - एजेन्ट परिमार्जन गर्नुहोस्

एउटा एजेन्टको व्यवहार परिवर्तन गरेर पाइपलाइनमा पर्ने प्रभाव हेर्नुहोस्:

| परिमार्जन | के परिवर्तन गर्ने |
|-------------|----------------|
| **अझ कडा Editor** | कम्तीमा एक पटक संशोधन सधैँ अनुरोध गर्ने गरी Editor को प्रणाली प्रम्प्ट बदल्नुहोस् |
| **लामा लेखहरू** | Writer को प्रम्प्टमा “800-1000 words” लाई “1500-2000 words” मा बदल्नुहोस् |
| **फरक उत्पादनहरू** | उत्पादन क्याटलगमा उत्पादन थप्नुहोस् वा परिमार्जन गर्नुहोस् |
| **नयाँ अनुसन्धान विषय** | पूर्वनिर्धारित `researchContext` लाई फरक विषयमा बदल्नुहोस् |
| **JSON-मात्र अनुसन्धानकर्ता** | अनुसन्धानकर्तालाई 3-5 को सट्टा 10 वटा वस्तु फर्काउने बनाउनुहोस् |

> **सुझाव:** तीनवटै भाषाले एउटै वास्तुकला कार्यान्वयन गर्ने भएकाले, तपाईंलाई सबैभन्दा सहज लाग्ने भाषामा यही परिमार्जन गर्न सक्नुहुन्छ।

---

### अभ्यास ६ - पाँचौँ एजेन्ट थप्नुहोस्

नयाँ एजेन्टसहित पाइपलाइन विस्तार गर्नुहोस्। केही विचार:

| एजेन्ट | पाइपलाइनमा स्थान | उद्देश्य |
|-------|-------------------|---------|
| **तथ्य-जाँचकर्ता** | Writer पछि, Editor अघि | अनुसन्धान डेटासँग दाबीहरू जाँच्नुहोस् |
| **SEO अनुकूलक** | Editor ले स्वीकृत गरेपछि | मेटा विवरण, किवर्ड र स्लग थप्नुहोस् |
| **चित्रकार** | Editor ले स्वीकृत गरेपछि | लेखका लागि छवि प्रम्प्टहरू तयार गर्नुहोस् |
| **अनुवादक** | Editor ले स्वीकृत गरेपछि | लेखलाई अर्को भाषामा अनुवाद गर्नुहोस् |

**चरणहरू:**
1. एजेन्टको प्रणाली प्रम्प्ट लेख्नुहोस्
2. एजेन्ट फङ्सन बनाउनुहोस् (आफ्नो भाषामा रहेको विद्यमान ढाँचासँग मिल्ने)
3. अर्केस्ट्रेटरमा उपयुक्त स्थानमा यसलाई समावेश गर्नुहोस्
4. आउटपुट/लगिङ अद्यावधिक गरी नयाँ एजेन्टको योगदान देखाउनुहोस्

---

## Foundry Local र एजेन्टहरूले कसरी मिलेर काम गर्छन्

यो अनुप्रयोगले विशेषज्ञ एजेन्टहरू बनाउन सामान्य च्याट कल र लक्षित प्रम्प्ट प्रयोग गर्छ। समन्वय अनुप्रयोगमै लेखिएको हो, एजेन्ट फ्रेमवर्कले उपलब्ध गराएको होइन:

| तह | अवयव | भूमिका |
|-------|-----------|------|
| **रनटाइम** | Foundry Local | मोडेललाई स्थानीय रूपमा डाउनलोड, व्यवस्थापन र सेवा प्रदान गर्छ |
| **क्लाइन्ट** | OpenAI SDK | स्थानीय एन्डपोइन्टमा च्याट कम्प्लिसन पठाउँछ |
| **एजेन्ट** | प्रणाली प्रम्प्ट + च्याट कल | लक्षित निर्देशनमार्फत विशेषज्ञ व्यवहार |
| **अर्केस्ट्रेटर** | पाइपलाइन समन्वयक | डेटा प्रवाह, क्रम र प्रतिक्रिया चक्र व्यवस्थापन गर्छ |

मुख्य कुरा: स्थानीय एन्डपोइन्टसँग पनि उही व्यापक समन्वयका विचारहरू प्रयोग गर्न सकिन्छ। मोडेलका क्षमता, आउटपुटको गुणस्तर र समर्थित API क्लाउड सेवाभन्दा फरक हुन सक्छन्। छुट्टै फ्रेमवर्कमा आधारित तरिकाका लागि हेर्नुहोस् [Microsoft Agent Framework सँग Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## मुख्य सिकाइहरू

| अवधारणा | तपाईंले के सिक्नुभयो |
|---------|-----------------|
| अनुप्रयोग वास्तुकला | साझा कन्फिगरेसन र छुट्टाछुट्टै एजेन्टसहित बहु-एजेन्ट उदाहरणको संरचना कसरी बनाउने |
| मोडेल तयारी | मोडेल कसरी चयन, क्यास, लोड र जडान गर्ने |
| एजेन्ट विशेषज्ञता | चारमध्ये प्रत्येक एजेन्टका लक्षित निर्देशन र विशिष्ट आउटपुट ढाँचा छन् |
| स्ट्रिमिङ उत्पादन | Writer ले वास्तविक समयमा टोकनहरू प्रदान गर्छ, जसले प्रतिक्रियाशील UI सम्भव बनाउँछ |
| प्रतिक्रिया चक्र | Editor द्वारा सञ्चालित पुनःप्रयासले संशोधन अनुरोध गर्न सक्छ, तर आउटपुटको समीक्षा अझै आवश्यक हुन्छ |
| बहुभाषिक ढाँचाहरू | Python, JavaScript र C मा एउटै वास्तुकला चल्छ# |
| स्थानीय API | Foundry Local ले स्थानीय अनुमानका लागि OpenAI-सँग मिल्दो एन्डपोइन्ट उपलब्ध गराउँछ |

---

## अर्को चरण

जारी राख्नुहोस् [भाग ८: मूल्याङ्कन-निर्देशित विकास](part8-evaluation-led-development.md) आफ्ना एजेन्टका लागि व्यवस्थित मूल्याङ्कन फ्रेमवर्क निर्माण गर्न, जसमा सुनौलो डेटासेट, नियममा आधारित जाँच र LLM-as-judge स्कोरिङ प्रयोग हुन्छ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->