![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग ७: Zava Creative Writer - अंतिम प्रकल्प अनुप्रयोग

> **उद्दिष्ट:** Zava Retail DIY साठी लेखांचा मसुदा तयार करण्यासाठी चार विशेषीकृत एजंट एकत्र काम करतात असा बहु-एजंट अनुप्रयोग एक्सप्लोर करा; यात स्थानिक मॉडेल वापरले आहे.

हा **अंतिम प्रकल्प प्रयोग** कार्यशाळेचा भाग आहे. यात तुम्ही शिकलेल्या सर्व गोष्टी एकत्र येतात—SDK एकत्रीकरण (भाग ३), स्थानिक डेटामधून माहिती मिळवणे (भाग ४), एजंट व्यक्तिमत्त्वे (भाग ५), आणि बहु-एजंट समन्वय (भाग ६) —आणि हे सर्व एका संपूर्ण अनुप्रयोगात उपलब्ध आहे: **Python**, **JavaScript**, आणि **C#**.

---

## तुम्ही काय शिकाल

| संकल्पना | Zava Writer मधील स्थान |
|---------|----------------------------|
| मॉडेलची तयारी | सामायिक कॉन्फिगरेशन स्थानिक मॉडेल निवडते, डाउनलोड करते आणि लोड करते |
| RAG-शैलीतील माहिती पुनर्प्राप्ती | उत्पादन एजंट स्थानिक कॅटलॉगमध्ये शोध घेतो |
| एजंटचे विशेषीकरण | वेगवेगळ्या system prompts असलेले ४ एजंट |
| स्ट्रीमिंग आउटपुट | लेखक रिअल टाइममध्ये टोकन्स देतो |
| संरचित हस्तांतरण | संशोधक → JSON, संपादक → JSON निर्णय |
| प्रतिसाद चक्र | संपादक जास्तीत जास्त दोन सुधारणा मागू शकतो |

---

## आर्किटेक्चर

Zava Creative Writer मध्ये **मूल्यमापनकर्त्याच्या अभिप्रायावर आधारित सुधारणा असलेली अनुक्रमिक पाइपलाइन वापरली आहे**. तिन्ही भाषा अंमलबजावण्यांमध्ये समान आर्किटेक्चर आहे:

![Zava Creative Writer आर्किटेक्चर](../../../translated_images/mr/part7-zava-architecture.6abd0d700b667bf6.webp)

### चार एजंट

| एजंट | इनपुट | आउटपुट | उद्देश |
|-------|-------|--------|---------|
| **संशोधक** | विषय + ऐच्छिक अभिप्राय | `{"web": [{url, name, description}, ...]}` | LLM द्वारे पार्श्वभूमी संशोधन गोळा करतो |
| **उत्पादन शोध** | उत्पादन संदर्भ स्ट्रिंग | जुळणाऱ्या उत्पादनांची यादी | LLM-निर्मित शोध आणि स्थानिक कॅटलॉगमधील कीवर्ड शोध |
| **लेखक** | संशोधन + उत्पादने + नेमणूक + अभिप्राय | स्ट्रीम केलेला लेख मजकूर (इथे विभागलेला `---`) | नियतकालिकाच्या दर्जाचा लेख रिअल टाइममध्ये लिहितो |
| **संपादक** | लेख + लेखकाचा स्व-अभिप्राय | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | गुणवत्तेचे पुनरावलोकन करतो; गरज पडल्यास पुन्हा प्रयत्न सुरू करतो |

### पाइपलाइनचा प्रवाह

1. **संशोधक** विषय स्वीकारतो आणि संरचित संशोधन टिपणे तयार करतो (JSON)
2. **उत्पादन शोध** LLM-निर्मित शोध संज्ञा वापरून स्थानिक उत्पादन कॅटलॉगमध्ये शोध घेतो
3. **लेखक** संशोधन + उत्पादने + नेमणूक एकत्र करून स्ट्रीमिंग लेख तयार करतो आणि स्व-अभिप्राय जोडतो `---` विभाजकानंतर
4. **संपादक** लेखाचे पुनरावलोकन करून JSON निर्णय देतो:
   - `"accept"` → पाइपलाइन पूर्ण होते
   - `"revise"` → अभिप्राय संशोधक आणि लेखकाकडे परत पाठवला जातो (जास्तीत जास्त २ पुनर्प्रयत्न)

> **महत्त्वाचे:** संशोधक मॉडेल वापरून टिपणे तयार करतो; तो वेबवर शोध घेत नाही किंवा स्रोतांची पडताळणी करत नाही. लेख वापरण्यापूर्वी सर्व तथ्ये आणि संदर्भ तपासा. संपादकाचा निर्णयही मॉडेलद्वारे तयार केला जातो आणि गुणवत्तेची हमी देत नाही.

संपादकाने अवैध JSON किंवा अपरिचित निर्णय दिल्यास, लेख स्वीकारण्याऐवजी पाइपलाइन त्रुटी नोंदवते.

---

## पूर्वतयारी

- पूर्ण करा [भाग ६: बहु-एजंट कार्यप्रवाह](part6-multi-agent-workflows.md)
- समर्थित डिव्हाइस आणि `phi-3.5-mini` मॉडेलसाठी पुरेशी डिस्क जागा; नमुना प्रोग्रामना आवश्यक असल्यास ते डाउनलोड करतात
- Python सेवेसाठी Python 3.11–3.14; JavaScript साठी Node.js 22 किंवा त्यानंतरची आवृत्ती; किंवा C साठी .NET 10 SDK#

---

## सराव

### सराव १ - Zava Creative Writer चालवा

तुमची भाषा निवडा आणि अनुप्रयोग चालवा:

<details>
<summary><strong>🐍 Python - FastAPI वेब सेवा</strong></summary>

Python आवृत्ती स्थानिक **वेब सेवा** म्हणून चालते आणि REST API उपलब्ध करते. हे कार्यशाळेसाठीचे उदाहरण आहे; उत्पादनासाठी कठोर सुरक्षा उपाय केलेला बॅकएंड नाही.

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

**चालवा:**
```bash
uvicorn main:app --reload
```

**दुसऱ्या टर्मिनलमधून चाचणी करा (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**दुसऱ्या टर्मिनलमधून चाचणी करा (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

एंडपॉइंटमध्ये `text/event-stream` अशी घोषणा आहे, परंतु तो Server-Sent Events ऐवजी newline-delimited JSON पाठवतो. PowerShell प्रतिसाद बफर करू शकतो. संपादकाच्या सुधारणा आणि अंतिम मूल्यमापनाच्या नोंदी प्रत्येकी स्वतंत्र JSON ओळीवर दिसतात.

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript आवृत्ती **CLI अनुप्रयोग**, म्हणून चालते आणि एजंटची प्रगती व लेख थेट कन्सोलवर छापते.

**सेटअप:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**चालवा:**
```bash
node main.mjs
```

तुम्हाला पुढील गोष्टी दिसतील:
1. Foundry Local मॉडेल डाउनलोड व लोड करण्याची स्थिती
2. प्रत्येक एजंट स्थिती संदेशांसह क्रमाने कार्यरत
3. लेख रिअल टाइममध्ये कन्सोलवर स्ट्रीम होतो
4. संपादकाचा स्वीकार/किंवा सुधारणा निर्णय

</details>

<details>
<summary><strong>💜 C# - .NET कन्सोल अॅप</strong></summary>

C# आवृत्ती **.NET कन्सोल अनुप्रयोग** म्हणून चालते; पाइपलाइन आणि स्ट्रीमिंग आउटपुट समान आहेत.

**सेटअप:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**चालवा:**
```bash
dotnet run
```

JavaScript आवृत्तीप्रमाणेच आउटपुट पद्धत—एजंट स्थिती संदेश, स्ट्रीम केलेला लेख आणि संपादकाचा निर्णय.

</details>

---

### सराव २ - कोडची रचना अभ्यासा

प्रत्येक भाषा अंमलबजावणीत समान तार्किक घटक आहेत. त्यांच्या रचनांची तुलना करा:

**Python** (`src/api/`):
| फाइल | उद्देश |
|------|---------|
| `foundry_config.py` | सामायिक Foundry Local व्यवस्थापक, मॉडेल आणि क्लायंट |
| `orchestrator.py` | अभिप्राय चक्रासह पाइपलाइन समन्वय |
| `main.py` | FastAPI एंडपॉइंट्स (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON आउटपुटसह LLM-आधारित संशोधन |
| `agents/product/product.py` | LLM-निर्मित शोध + कीवर्ड शोध |
| `agents/writer/writer.py` | स्ट्रीमिंग लेख निर्मिती |
| `agents/editor/editor.py` | JSON-आधारित स्वीकार// सुधारणा निर्णय |

**JavaScript** (`src/javascript/`):
| फाइल | उद्देश |
|------|---------|
| `foundryConfig.mjs` | सामायिक Foundry Local कॉन्फिगरेशन आणि डाउनलोड स्थिती |
| `main.mjs` | ऑर्केस्ट्रेटर + CLI एंट्री पॉइंट |
| `researcher.mjs` | LLM-आधारित संशोधन एजंट |
| `product.mjs` | LLM क्वेरी निर्मिती + कीवर्ड शोध |
| `writer.mjs` | स्ट्रीमिंग लेख निर्मिती (async जनरेटर) |
| `editor.mjs` | JSON स्वीकार// सुधारणा निर्णय |
| `products.mjs` | उत्पादन कॅटलॉग डेटा |

**C#** (`src/csharp/`):
| फाइल | उद्देश |
|------|---------|
| `Program.cs` | संपूर्ण पाइपलाइन: मॉडेल लोडिंग, एजंट, ऑर्केस्ट्रेटर, अभिप्राय चक्र |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI पॅकेजेस असलेला .NET 10 प्रकल्प |

> **रचना टिप:** Python मध्ये प्रत्येक एजंट स्वतंत्र फाइलमध्ये ठेवला आहे/डिरेक्टरी (मोठ्या टीमसाठी उपयुक्त). JavaScript मध्ये प्रत्येक एजंटसाठी एक मॉड्यूल आहे (मध्यम आकाराच्या प्रकल्पांसाठी उपयुक्त). C# सर्व काही स्थानिक फंक्शन्ससह एकाच फाइलमध्ये ठेवते (स्वयंपूर्ण उदाहरणांसाठी उपयुक्त). उत्पादनासाठी, तुमच्या टीमच्या पद्धतींना अनुरूप नमुना निवडा.

---

### सराव ३ - सामायिक कॉन्फिगरेशनचा मागोवा घ्या

पाइपलाइनमधील प्रत्येक एजंट एकच Foundry Local मॉडेल क्लायंट सामायिक करतो. प्रत्येक भाषेत हे कसे सेट केले आहे ते अभ्यासा:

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

या उताऱ्यात alias चे लोड केलेल्या मॉडेलमध्ये आणि स्थानिक HTTP क्लायंटमध्ये रूपांतर कसे होते ते दाखवले आहे. सर्व एजंट `client` आणि `model_id`आयात करतात; संपूर्ण फाइलमध्ये अयशस्वी सेटअप हाताळणे आणि बंद होताना क्लायंट, सेवा, मॉडेल व व्यवस्थापक बंद करणेही समाविष्ट आहे.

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

हा उतारा सेवा सुरू करून क्लायंट तयार करण्यापूर्वी मॉडेल सज्ज करतो. सर्व एजंट `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs ची सुरुवात</strong></summary>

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

एजंट फंक्शन्स सामायिक `chatClient` त्याच फाइलमधील वापरतात. संपूर्ण नमुना execution providers देखील शोधतो; हे हार्डवेअर प्रवेग सक्षम करू शकणारे रनटाइम घटक आहेत.

</details>

> **मुख्य पद्धत:** मॉडेल निवडा, गरज असल्यास डाउनलोड करा आणि विनंत्या पाठवण्यापूर्वी लोड करा. Python नमुना मॉडेल लोड केल्यानंतर वेब सेवा सुरू करतो; JavaScript आणि C# नमुने आधी सेवा सुरू करतात. प्रत्येक नमुना गतिमानरीत्या नेमून दिलेला सेवा URL वापरतो.

---

### सराव ४ - अभिप्राय चक्र समजून घ्या

अभिप्राय चक्रामुळे ही पाइपलाइन "स्मार्ट" बनते—संपादक काम सुधारण्यासाठी परत पाठवू शकतो. या तर्काचा मागोवा घ्या:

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

**विचार करण्यासाठी प्रश्न:**
- पुनर्प्रयत्नांची मर्यादा २ का आहे? ती वाढवल्यास काय होईल?
- संशोधकाला का मिळते `researchFeedback` पण लेखकाला मिळते `editorFeedback`?
- संपादक नेहमी "सुधारणा करा" असे म्हणाला तर काय होईल?

---

### सराव ५ - एजंटमध्ये बदल करा

एका एजंटचे वर्तन बदलून पाहा आणि त्याचा पाइपलाइनवर होणारा परिणाम निरीक्षण करा:

| बदल | काय बदलायचे |
|-------------|----------------|
| **अधिक कठोर संपादक** | किमान एक सुधारणा नेहमी मागण्यासाठी संपादकाचा system prompt बदला |
| **अधिक लांब लेख** | लेखकाचा prompt "800-1000 words" वरून "1500-2000 words" असा बदला |
| **वेगळी उत्पादने** | उत्पादन कॅटलॉगमध्ये उत्पादने जोडा किंवा बदला |
| **नवा संशोधन विषय** | डीफॉल्ट `researchContext` वेगळ्या विषयात बदला |
| **फक्त JSON देणारा संशोधक** | संशोधकाला ३-५ ऐवजी १० घटक परत देण्यास सांगा |

> **टीप:** तिन्ही भाषा समान आर्किटेक्चर लागू करत असल्यामुळे, तुम्हाला सर्वाधिक सोयीच्या भाषेत तोच बदल करू शकता.

---

### सराव ६ - पाचवा एजंट जोडा

नवीन एजंटसह पाइपलाइन वाढवा. काही कल्पना:

| एजंट | पाइपलाइनमधील स्थान | उद्देश |
|-------|-------------------|---------|
| **तथ्य पडताळक** | लेखकानंतर, संपादकापूर्वी | संशोधन डेटाच्या आधारे दाव्यांची पडताळणी करणे |
| **SEO ऑप्टिमायझर** | संपादकाने स्वीकारल्यानंतर | मेटा वर्णन, कीवर्ड आणि स्लग जोडणे |
| **चित्रकार** | संपादकाने स्वीकारल्यानंतर | लेखासाठी प्रतिमा प्रॉम्प्ट तयार करणे |
| **अनुवादक** | संपादकाने स्वीकारल्यानंतर | लेख दुसऱ्या भाषेत अनुवादित करणे |

**पायऱ्या:**
1. एजंटचा system prompt लिहा
2. एजंट फंक्शन तयार करा (तुमच्या भाषेतील विद्यमान पद्धतीशी जुळणारे)
3. योग्य ठिकाणी ऑर्केस्ट्रेटरमध्ये त्याचा समावेश करा
4. आउटपुट लॉगिंग/नवीन एजंटचे योगदान दिसण्यासाठी अद्ययावत करा

---

## Foundry Local आणि एजंट एकत्र कसे काम करतात

हा अनुप्रयोग विशेषीकृत एजंट तयार करण्यासाठी सामान्य chat calls आणि केंद्रित prompts वापरतो. ऑर्केस्ट्रेशन अनुप्रयोगात लिहिलेले आहे; ते agent framework कडून पुरवले जात नाही:

| स्तर | घटक | भूमिका |
|-------|-----------|------|
| **रनटाइम** | Foundry Local | मॉडेल स्थानिकरीत्या डाउनलोड, व्यवस्थापित आणि उपलब्ध करून देते |
| **क्लायंट** | OpenAI SDK | स्थानिक एंडपॉइंटवर chat completions पाठवते |
| **एजंट** | System prompt + chat call | केंद्रित सूचनांद्वारे विशेषीकृत वर्तन |
| **ऑर्केस्ट्रेटर** | पाइपलाइन समन्वयक | डेटा प्रवाह, क्रम आणि अभिप्राय चक्र व्यवस्थापित करतो |

मुख्य निष्कर्ष: व्यापक ऑर्केस्ट्रेशन कल्पना स्थानिक एंडपॉइंटसहही वापरता येतात. मॉडेलची क्षमता, आउटपुट गुणवत्ता आणि समर्थित API क्लाउड सेवांपेक्षा वेगळी असू शकतात. वेगळ्या framework-आधारित पद्धतीसाठी पहा [Microsoft Agent Framework सह Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## मुख्य मुद्दे

| संकल्पना | तुम्ही काय शिकलात |
|---------|-----------------|
| अनुप्रयोग आर्किटेक्चर | सामायिक कॉन्फिगरेशन आणि स्वतंत्र एजंट वापरून बहु-एजंट उदाहरणाची रचना कशी करावी |
| मॉडेलची तयारी | मॉडेल कसे निवडावे, कॅशे करावे, लोड करावे आणि त्याला कसे जोडावे |
| एजंटचे विशेषीकरण | चारही एजंटना केंद्रित सूचना आणि विशिष्ट आउटपुट स्वरूप दिले आहे |
| स्ट्रीमिंग निर्मिती | लेखक रिअल टाइममध्ये टोकन्स देतो, त्यामुळे प्रतिसादक्षम UI तयार करता येतात |
| अभिप्राय चक्र | संपादकाच्या सूचनेनुसार पुन्हा प्रयत्न करून सुधारणा मागता येतात; तरीही आउटपुटचे पुनरावलोकन आवश्यक आहे |
| बहुभाषिक नमुने | Python, JavaScript आणि C मध्ये समान आर्किटेक्चर कार्य करते# |
| स्थानिक API | Foundry Local स्थानिक inference साठी OpenAI-सुसंगत एंडपॉइंट उपलब्ध करून देते |

---

## पुढील पायरी

पुढे जा [भाग ८: मूल्यमापन-केंद्रित विकास](part8-evaluation-led-development.md) आणि golden datasets, नियम-आधारित तपासण्या व LLM-as-judge गुणांकन वापरून तुमच्या एजंटसाठी पद्धतशीर मूल्यमापन फ्रेमवर्क तयार करा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->