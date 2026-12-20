![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# భాగం 7: Zava Creative Writer - క్యాప్‌స్టోన్ అప్లికేషన్

> **లక్ష్యం:** స్థానిక మోడల్‌ను ఉపయోగించి Zava Retail DIY కోసం కథనాలను రూపొందించడానికి నాలుగు ప్రత్యేక ఏజెంట్లు కలిసి పనిచేసే బహుళ-ఏజెంట్ అప్లికేషన్‌ను అన్వేషించండి.

ఇది వర్క్‌షాప్‌లోని **క్యాప్‌స్టోన్ ల్యాబ్** భాగం. మీరు నేర్చుకున్న ప్రతిదాన్ని ఇది ఒకచోట చేర్చుతుంది - SDK ఇంటిగ్రేషన్ (భాగం 3), స్థానిక డేటా నుంచి సమాచారాన్ని తిరిగి పొందడం (భాగం 4), ఏజెంట్ పర్సోనాలు (భాగం 5), మరియు బహుళ-ఏజెంట్ ఆర్కెస్ట్రేషన్ (భాగం 6) - వీటన్నింటినీ అందుబాటులో ఉన్న పూర్తి అప్లికేషన్‌గా **Python**, **JavaScript**, మరియు **C#**.

---

## మీరు అన్వేషించబోయేవి

| భావన | Zava Writerలో స్థానం |
|---------|----------------------------|
| మోడల్ సిద్ధం చేయడం | భాగస్వామ్య కాన్ఫిగరేషన్ స్థానిక మోడల్‌ను ఎంచుకుని, డౌన్‌లోడ్ చేసి, లోడ్ చేస్తుంది |
| RAG-శైలి సమాచార పునరుద్ధరణ | ఉత్పత్తుల ఏజెంట్ స్థానిక కేటలాగ్‌లో శోధిస్తుంది |
| ఏజెంట్ ప్రత్యేకీకరణ | విభిన్న సిస్టమ్ ప్రాంప్ట్‌లతో 4 ఏజెంట్లు |
| స్ట్రీమింగ్ అవుట్‌పుట్ | రచయిత నిజ సమయంలో టోకెన్‌లను అందిస్తుంది |
| నిర్మిత హ్యాండాఫ్‌లు | పరిశోధకుడు → JSON, ఎడిటర్ → JSON నిర్ణయం |
| ఫీడ్‌బ్యాక్ లూప్‌లు | ఎడిటర్ గరిష్ఠంగా రెండు సవరణలను కోరవచ్చు |

---

## ఆర్కిటెక్చర్

Zava Creative Writer ఒక **మూల్యాంకనకర్త ఆధారిత ఫీడ్‌బ్యాక్‌తో కూడిన వరుస పైప్‌లైన్‌ను ఉపయోగిస్తుంది**. మూడు భాషల అమలులూ ఒకే ఆర్కిటెక్చర్‌ను అనుసరిస్తాయి:

![Zava Creative Writer ఆర్కిటెక్చర్](../../../translated_images/te/part7-zava-architecture.6abd0d700b667bf6.webp)

### నాలుగు ఏజెంట్లు

| ఏజెంట్ | ఇన్‌పుట్ | అవుట్‌పుట్ | ఉద్దేశ్యం |
|-------|-------|--------|---------|
| **పరిశోధకుడు** | విషయం + ఐచ్ఛిక ఫీడ్‌బ్యాక్ | `{"web": [{url, name, description}, ...]}` | LLM ద్వారా నేపథ్య పరిశోధనను సేకరిస్తుంది |
| **ఉత్పత్తుల శోధన** | ఉత్పత్తి సందర్భ స్ట్రింగ్ | సరిపోలే ఉత్పత్తుల జాబితా | LLM రూపొందించిన ప్రశ్నలు + స్థానిక కేటలాగ్‌లో కీవర్డ్ శోధన |
| **రచయిత** | పరిశోధన + ఉత్పత్తులు + అప్పగింత + ఫీడ్‌బ్యాక్ | స్ట్రీమ్ చేసిన కథన పాఠ్యం (వద్ద విభజించబడుతుంది `---`) | నిజ సమయంలో పత్రికా-నాణ్యత గల కథనాన్ని రూపొందిస్తుంది |
| **ఎడిటర్** | కథనం + రచయిత స్వీయ-ఫీడ్‌బ్యాక్ | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | నాణ్యతను సమీక్షిస్తుంది; అవసరమైతే మళ్లీ ప్రయత్నిస్తుంది |

### పైప్‌లైన్ ప్రవాహం

1. **పరిశోధకుడు** విషయాన్ని స్వీకరించి, నిర్మిత పరిశోధన గమనికలను రూపొందిస్తుంది (JSON)
2. **ఉత్పత్తుల శోధన** LLM రూపొందించిన శోధన పదాలను ఉపయోగించి స్థానిక ఉత్పత్తుల కేటలాగ్‌లో ప్రశ్నిస్తుంది
3. **రచయిత** పరిశోధన + ఉత్పత్తులు + అప్పగింతలను కలిపి స్ట్రీమింగ్ కథనంగా రూపొందిస్తుంది; దాని తర్వాత స్వీయ-ఫీడ్‌బ్యాక్‌ను జోడిస్తుంది `---` విభజకం
4. **ఎడిటర్** కథనాన్ని సమీక్షించి JSON తీర్పును అందిస్తుంది:
   - `"accept"` → పైప్‌లైన్ పూర్తవుతుంది
   - `"revise"` → ఫీడ్‌బ్యాక్‌ను పరిశోధకుడు మరియు రచయితకు తిరిగి పంపుతుంది (గరిష్ఠంగా 2 మళ్లీ ప్రయత్నాలు)

> **ముఖ్యమైనది:** పరిశోధకుడు మోడల్‌ను ఉపయోగించి గమనికలను రూపొందిస్తాడు; అది వెబ్‌లో శోధించదు లేదా మూలాలను ధృవీకరించదు. కథనాన్ని ఉపయోగించే ముందు అన్ని వాస్తవాలు, సూచనలను తనిఖీ చేయండి. ఎడిటర్ తీర్పు కూడా మోడల్ రూపొందించిందే; అది నాణ్యతకు హామీ ఇవ్వదు.

ఎడిటర్ చెల్లని JSONను లేదా గుర్తించని నిర్ణయాన్ని అందిస్తే, కథనాన్ని ఆమోదించినట్లుగా పరిగణించకుండా పైప్‌లైన్ లోపాన్ని నివేదిస్తుంది.

---

## ముందస్తు అవసరాలు

- పూర్తి చేయండి [భాగం 6: బహుళ-ఏజెంట్ వర్క్‌ఫ్లోలు](part6-multi-agent-workflows.md)
- మద్దతు ఉన్న పరికరం మరియు దీనికి తగినంత డిస్క్ స్థలం `phi-3.5-mini` మోడల్; అవసరమైతే నమూనాలు దాన్ని డౌన్‌లోడ్ చేస్తాయి
- Python సేవ కోసం Python 3.11–3.14; JavaScript కోసం Node.js 22 లేదా తదుపరిది; లేదా C కోసం .NET 10 SDK#

---

## వ్యాయామాలు

### వ్యాయామం 1 - Zava Creative Writerను అమలు చేయండి

మీ భాషను ఎంచుకుని అప్లికేషన్‌ను అమలు చేయండి:

<details>
<summary><strong>🐍 Python - FastAPI వెబ్ సేవ</strong></summary>

Python సంస్కరణ స్థానిక **వెబ్ సేవగా** REST APIతో అమలవుతుంది. ఇది వర్క్‌షాప్ ఉదాహరణ మాత్రమే; ప్రొడక్షన్ వినియోగానికి బలోపేతం చేసిన బ్యాకెండ్ కాదు.

**సెటప్ (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**సెటప్ (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**అమలు చేయండి:**
```bash
uvicorn main:app --reload
```

**మరొక టెర్మినల్ నుంచి పరీక్షించండి (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**మరొక టెర్మినల్ నుంచి పరీక్షించండి (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

ఎండ్‌పాయింట్ `text/event-stream` ను ప్రకటిస్తుంది; అయితే Server-Sent Eventsకు బదులుగా న్యూలైన్‌తో వేరు చేసిన JSONను పంపిస్తుంది. PowerShell ప్రతిస్పందనను బఫర్ చేయవచ్చు. ఎడిటర్ సవరణలు, తుది మూల్యాంకన రికార్డులు ఒక్కొక్కటి తమ తమ JSON లైన్‌లో కనిపిస్తాయి.

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript సంస్కరణ **CLI అప్లికేషన్‌గా**, అమలవుతుంది; ఏజెంట్ పురోగతి, కథనాన్ని నేరుగా కన్సోల్‌లో ముద్రిస్తుంది.

**సెటప్:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**అమలు చేయండి:**
```bash
node main.mjs
```

మీకు ఇవి కనిపిస్తాయి:
1. Foundry Local మోడల్ డౌన్‌లోడ్, లోడ్ స్థితి
2. స్థితి సందేశాలతో వరుసగా అమలయ్యే ప్రతి ఏజెంట్
3. నిజ సమయంలో కన్సోల్‌కు స్ట్రీమ్ అయ్యే కథనం
4. ఎడిటర్ ఆమోదించు/సవరించు నిర్ణయం

</details>

<details>
<summary><strong>💜 C# - .NET కన్సోల్ యాప్</strong></summary>

C# సంస్కరణ **.NET కన్సోల్ అప్లికేషన్‌గా** అదే పైప్‌లైన్, స్ట్రీమింగ్ అవుట్‌పుట్‌తో అమలవుతుంది.

**సెటప్:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**అమలు చేయండి:**
```bash
dotnet run
```

JavaScript సంస్కరణలో ఉన్నట్లే అవుట్‌పుట్ నమూనా - ఏజెంట్ స్థితి సందేశాలు, స్ట్రీమ్ అయ్యే కథనం, ఎడిటర్ తీర్పు.

</details>

---

### వ్యాయామం 2 - కోడ్ నిర్మాణాన్ని పరిశీలించండి

ప్రతి భాషా అమలులో ఒకే తార్కిక భాగాలు ఉంటాయి. నిర్మాణాలను పోల్చండి:

**Python** (`src/api/`):
| ఫైల్ | ఉద్దేశ్యం |
|------|---------|
| `foundry_config.py` | భాగస్వామ్య Foundry Local మేనేజర్, మోడల్, క్లయింట్ |
| `orchestrator.py` | ఫీడ్‌బ్యాక్ లూప్‌తో పైప్‌లైన్ సమన్వయం |
| `main.py` | FastAPI ఎండ్‌పాయింట్లు (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON అవుట్‌పుట్‌తో LLM-ఆధారిత పరిశోధన |
| `agents/product/product.py` | LLM రూపొందించిన ప్రశ్నలు + కీవర్డ్ శోధన |
| `agents/writer/writer.py` | స్ట్రీమింగ్ కథన నిర్మాణం |
| `agents/editor/editor.py` | JSON ఆధారిత ఆమోదించు/సవరించు నిర్ణయం |

**JavaScript** (`src/javascript/`):
| ఫైల్ | ఉద్దేశ్యం |
|------|---------|
| `foundryConfig.mjs` | భాగస్వామ్య Foundry Local కాన్ఫిగరేషన్, డౌన్‌లోడ్ స్థితి |
| `main.mjs` | ఆర్కెస్ట్రేటర్ + CLI ఎంట్రీ పాయింట్ |
| `researcher.mjs` | LLM-ఆధారిత పరిశోధనా ఏజెంట్ |
| `product.mjs` | LLM ప్రశ్నల రూపకల్పన + కీవర్డ్ శోధన |
| `writer.mjs` | స్ట్రీమింగ్ కథన నిర్మాణం (అసింక్ జనరేటర్) |
| `editor.mjs` | JSON ఆమోదించు/సవరించు నిర్ణయం |
| `products.mjs` | ఉత్పత్తుల కేటలాగ్ డేటా |

**C#** (`src/csharp/`):
| ఫైల్ | ఉద్దేశ్యం |
|------|---------|
| `Program.cs` | పూర్తి పైప్‌లైన్: మోడల్ లోడింగ్, ఏజెంట్లు, ఆర్కెస్ట్రేటర్, ఫీడ్‌బ్యాక్ లూప్ |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI ప్యాకేజీలతో .NET 10 ప్రాజెక్ట్ |

> **డిజైన్ గమనిక:** Python ప్రతి ఏజెంట్‌ను దాని స్వంత ఫైల్‌లో ఉంచుతుంది/డైరెక్టరీ (పెద్ద బృందాలకు అనుకూలం). JavaScript ప్రతి ఏజెంట్‌కు ఒక మాడ్యూల్‌ను ఉపయోగిస్తుంది (మధ్యస్థ ప్రాజెక్టులకు అనుకూలం). C# స్థానిక ఫంక్షన్‌లతో ప్రతిదీ ఒకే ఫైల్‌లో ఉంచుతుంది (స్వయం-సమగ్ర ఉదాహరణలకు అనుకూలం). ప్రొడక్షన్‌లో, మీ బృందం విధానాలకు సరిపోయే నమూనాను ఎంచుకోండి.

---

### వ్యాయామం 3 - భాగస్వామ్య కాన్ఫిగరేషన్‌ను అనుసరించండి

పైప్‌లైన్‌లోని ప్రతి ఏజెంట్ ఒకే Foundry Local మోడల్ క్లయింట్‌ను పంచుకుంటుంది. ప్రతి భాషలో దీన్ని ఎలా సెటప్ చేశారో పరిశీలించండి:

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

ఈ కోడ్ భాగం అలియాస్ లోడ్ చేసిన మోడల్‌గా, స్థానిక HTTP క్లయింట్‌గా ఎలా మారుతుందో చూపిస్తుంది. అన్ని ఏజెంట్లూ `client` మరియు `model_id`ను దిగుమతి చేసుకుంటాయి; పూర్తి ఫైల్‌లో సెటప్ విఫలమైనప్పుడు దాన్ని నిర్వహించడం, షట్‌డౌన్ సమయంలో క్లయింట్, సేవ, మోడల్, మేనేజర్‌లను మూసివేయడం కూడా ఉంది.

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

ఈ కోడ్ భాగం సేవను ప్రారంభించి, క్లయింట్‌ను రూపొందించే ముందు మోడల్‌ను సిద్ధం చేస్తుంది. అన్ని ఏజెంట్లూ `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs పైభాగం</strong></summary>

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

ఏజెంట్ ఫంక్షన్‌లు అదే ఫైల్‌లోని భాగస్వామ్య `chatClient` ను ఉపయోగిస్తాయి. పూర్తి నమూనా ఎగ్జిక్యూషన్ ప్రొవైడర్‌లను కూడా కనుగొంటుంది; ఇవి హార్డ్‌వేర్ వేగవంతానికి తోడ్పడే రన్‌టైమ్ భాగాలు.

</details>

> **ముఖ్యమైన నమూనా:** మోడల్‌ను ఎంచుకుని, అవసరమైతే డౌన్‌లోడ్ చేసి, అభ్యర్థనలు పంపే ముందు లోడ్ చేయండి. Python నమూనా లోడ్ చేసిన తర్వాత తన వెబ్ సేవను ప్రారంభిస్తుంది; JavaScript, C# నమూనాలు ముందుగా తమ సేవలను ప్రారంభిస్తాయి. ప్రతి ఒక్కటీ డైనమిక్‌గా కేటాయించిన సేవ URLను ఉపయోగిస్తుంది.

---

### వ్యాయామం 4 - ఫీడ్‌బ్యాక్ లూప్‌ను అర్థం చేసుకోండి

ఈ ఫీడ్‌బ్యాక్ లూప్ వల్లే పైప్‌లైన్ “తెలివైనది” అవుతుంది - సవరణ కోసం ఎడిటర్ పనిని తిరిగి పంపగలదు. తర్కాన్ని అనుసరించండి:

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

**పరిశీలించాల్సిన ప్రశ్నలు:**
- మళ్లీ ప్రయత్నించే పరిమితి 2గా ఎందుకు ఉంది? దాన్ని పెంచితే ఏమవుతుంది?
- పరిశోధకుడికి ఎందుకు `researchFeedback` అందుతాయి, కానీ రచయితకు ఎందుకు `editorFeedback`?
- ఎడిటర్ ఎప్పుడూ “సవరించు” అని చెబితే ఏమవుతుంది?

---

### వ్యాయామం 5 - ఒక ఏజెంట్‌ను మార్చండి

ఒక ఏజెంట్ ప్రవర్తనను మార్చి, అది పైప్‌లైన్‌పై చూపే ప్రభావాన్ని గమనించండి:

| మార్పు | ఏమి మార్చాలి |
|-------------|----------------|
| **మరింత కఠినమైన ఎడిటర్** | కనీసం ఒక్క సవరణనైనా ఎప్పుడూ కోరేలా ఎడిటర్ సిస్టమ్ ప్రాంప్ట్‌ను మార్చండి |
| **పొడవైన కథనాలు** | రచయిత ప్రాంప్ట్‌లోని “800-1000 పదాలు”ను “1500-2000 పదాలు”గా మార్చండి |
| **విభిన్న ఉత్పత్తులు** | ఉత్పత్తుల కేటలాగ్‌లో ఉత్పత్తులను జోడించండి లేదా మార్చండి |
| **కొత్త పరిశోధనా అంశం** | డిఫాల్ట్ `researchContext` ను వేరే అంశంగా మార్చండి |
| **JSON మాత్రమే అందించే పరిశోధకుడు** | 3-5కు బదులుగా 10 అంశాలను అందించేలా పరిశోధకుడిని మార్చండి |

> **చిట్కా:** మూడు భాషలూ ఒకే ఆర్కిటెక్చర్‌ను అమలు చేస్తున్నందున, మీకు అత్యంత సౌకర్యంగా ఉన్న భాషలోనే ఈ మార్పును చేయవచ్చు.

---

### వ్యాయామం 6 - ఐదవ ఏజెంట్‌ను జోడించండి

కొత్త ఏజెంట్‌తో పైప్‌లైన్‌ను విస్తరించండి. కొన్ని ఆలోచనలు:

| ఏజెంట్ | పైప్‌లైన్‌లో స్థానం | ఉద్దేశ్యం |
|-------|-------------------|---------|
| **వాస్తవాల తనిఖీదారు** | రచయిత తర్వాత, ఎడిటర్‌కు ముందు | పరిశోధన డేటాతో వాదనలను ధృవీకరించండి |
| **SEO మెరుగుదారుడు** | ఎడిటర్ ఆమోదించిన తర్వాత | మెటా వివరణ, కీవర్డ్‌లు, స్లగ్‌ను జోడించండి |
| **చిత్రకారుడు** | ఎడిటర్ ఆమోదించిన తర్వాత | కథనం కోసం చిత్ర ప్రాంప్ట్‌లను రూపొందించండి |
| **అనువాదకుడు** | ఎడిటర్ ఆమోదించిన తర్వాత | కథనాన్ని మరో భాషలోకి అనువదించండి |

**చర్యలు:**
1. ఏజెంట్ సిస్టమ్ ప్రాంప్ట్‌ను రాయండి
2. ఏజెంట్ ఫంక్షన్‌ను సృష్టించండి (మీ భాషలో ఇప్పటికే ఉన్న నమూనాను అనుసరించి)
3. సరైన స్థానంలో ఆర్కెస్ట్రేటర్‌లో దాన్ని చేర్చండి
4. అవుట్‌పుట్/కొత్త ఏజెంట్ చేసిన సహకారాన్ని చూపేలా లాగింగ్‌ను నవీకరించండి

---

## Foundry Local, ఏజెంట్లు కలిసి ఎలా పనిచేస్తాయి

ఈ అప్లికేషన్ ప్రత్యేక ఏజెంట్లను సృష్టించడానికి సాధారణ చాట్ కాల్‌లు, కేంద్రీకృత ప్రాంప్ట్‌లను ఉపయోగిస్తుంది. ఆర్కెస్ట్రేషన్ అప్లికేషన్‌లోనే రాయబడుతుంది; ఏజెంట్ ఫ్రేమ్‌వర్క్ అందించదు:

| లేయర్ | భాగం | పాత్ర |
|-------|-----------|------|
| **రన్‌టైమ్** | Foundry Local | మోడల్‌ను స్థానికంగా డౌన్‌లోడ్ చేసి, నిర్వహించి, అందిస్తుంది |
| **క్లయింట్** | OpenAI SDK | స్థానిక ఎండ్‌పాయింట్‌కు చాట్ కంప్లీషన్‌లను పంపుతుంది |
| **ఏజెంట్** | సిస్టమ్ ప్రాంప్ట్ + చాట్ కాల్ | కేంద్రీకృత సూచనల ద్వారా ప్రత్యేక ప్రవర్తన |
| **ఆర్కెస్ట్రేటర్** | పైప్‌లైన్ సమన్వయకర్త | డేటా ప్రవాహం, క్రమం, ఫీడ్‌బ్యాక్ లూప్‌లను నిర్వహిస్తుంది |

ముఖ్యమైన విషయం: స్థానిక ఎండ్‌పాయింట్‌తోనూ అదే విస్తృత ఆర్కెస్ట్రేషన్ ఆలోచనలను ఉపయోగించవచ్చు. మోడల్ సామర్థ్యాలు, అవుట్‌పుట్ నాణ్యత, మద్దతు ఉన్న APIలు క్లౌడ్ సేవతో పోలిస్తే భిన్నంగా ఉండవచ్చు. వేరే ఫ్రేమ్‌వర్క్-ఆధారిత విధానం కోసం, చూడండి [Microsoft Agent Frameworkతో Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## ముఖ్యాంశాలు

| భావన | మీరు నేర్చుకున్నది |
|---------|-----------------|
| అప్లికేషన్ ఆర్కిటెక్చర్ | భాగస్వామ్య కాన్ఫిగరేషన్, వేర్వేరు ఏజెంట్లతో బహుళ-ఏజెంట్ ఉదాహరణను ఎలా నిర్మించాలో |
| మోడల్ సిద్ధం చేయడం | మోడల్‌ను ఎలా ఎంచుకోవాలి, క్యాష్ చేయాలి, లోడ్ చేయాలి, దానికి ఎలా కనెక్ట్ కావాలి |
| ఏజెంట్ ప్రత్యేకీకరణ | 4 ఏజెంట్లలో ప్రతి ఒక్కటికీ కేంద్రీకృత సూచనలు, నిర్దిష్ట అవుట్‌పుట్ ఫార్మాట్ ఉంటాయి |
| స్ట్రీమింగ్ జనరేషన్ | రచయిత నిజ సమయంలో టోకెన్‌లను అందించడం వల్ల స్పందనాత్మక UIలు సాధ్యమవుతాయి |
| ఫీడ్‌బ్యాక్ లూప్‌లు | ఎడిటర్ ఆధారిత మళ్లీ ప్రయత్నం సవరణలను కోరవచ్చు; అయినా అవుట్‌పుట్‌ను సమీక్షించాలి |
| భాషల మధ్య నమూనాలు | Python, JavaScript, Cలో ఒకే ఆర్కిటెక్చర్ పనిచేస్తుంది# |
| స్థానిక API | స్థానిక ఇన్‌ఫరెన్స్ కోసం Foundry Local OpenAI-అనుకూల ఎండ్‌పాయింట్‌ను అందిస్తుంది |

---

## తదుపరి దశ

కొనసాగండి [భాగం 8: మూల్యాంకన-ఆధారిత అభివృద్ధి](part8-evaluation-led-development.md) గోల్డెన్ డేటాసెట్‌లు, నియమ-ఆధారిత తనిఖీలు, LLM-న్యాయనిర్ణేత స్కోరింగ్ ఉపయోగించి మీ ఏజెంట్ల కోసం క్రమబద్ధమైన మూల్యాంకన ఫ్రేమ్‌వర్క్‌ను రూపొందించడానికి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->