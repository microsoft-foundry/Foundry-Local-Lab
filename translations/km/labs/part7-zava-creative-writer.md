![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ផ្នែកទី 7៖ Zava Creative Writer - កម្មវិធីសរុប

> **គោលដៅ:** ស្វែងយល់ពីកម្មវិធីភ្នាក់ងារច្រើន ដែលភ្នាក់ងារឯកទេសចំនួនបួនសហការគ្នា ដើម្បីព្រាងអត្ថបទសម្រាប់ Zava Retail DIY ដោយប្រើម៉ូដែលមូលដ្ឋាន។

នេះគឺជា **លំហាត់មន្ទីរពិសោធន៍បញ្ចប់វគ្គ** នៃសិក្ខាសាលា។ វាប្រមូលផ្តុំអ្វីៗទាំងអស់ដែលអ្នកបានរៀន — ការរួមបញ្ចូល SDK (ផ្នែកទី 3)ការទាញយកព័ត៌មានពីទិន្នន័យមូលដ្ឋាន (ផ្នែកទី 4)បុគ្គលិកលក្ខណៈភ្នាក់ងារ (ផ្នែកទី 5)និងការរៀបចំភ្នាក់ងារច្រើន (ផ្នែកទី 6) — ទៅជាកម្មវិធីពេញលេញដែលមានជា **Python**, **JavaScript**, និង **C#**.

---

## អ្វីដែលអ្នកនឹងស្វែងយល់

| គំនិត | ទីតាំងនៅក្នុង Zava Writer |
|---------|----------------------------|
| ការរៀបចំម៉ូដែល | ការកំណត់រចនាសម្ព័ន្ធរួម ជ្រើសរើស ទាញយក និងផ្ទុកម៉ូដែលមូលដ្ឋាន |
| ការទាញយកព័ត៌មានតាមបែប RAG | ភ្នាក់ងារផលិតផលស្វែងរកកាតាឡុកក្នុងមូលដ្ឋាន |
| ជំនាញឯកទេសរបស់ភ្នាក់ងារ | ភ្នាក់ងារចំនួន 4 ដែលមានប្រអប់បញ្ចូលប្រព័ន្ធខុសៗគ្នា |
| លទ្ធផលបន្តផ្ទាល់ | Writer បញ្ចេញថូខិនតាមពេលជាក់ស្តែង |
| ការប្រគល់ការងារដែលមានរចនាសម្ព័ន្ធ | Researcher → JSON, Editor → ការសម្រេចចិត្តជា JSON |
| រង្វិលជុំមតិកែលម្អ | Editor អាចស្នើសុំការកែសម្រួលបានរហូតដល់ពីរដង |

---

## ស្ថាបត្យកម្ម

Zava Creative Writer ប្រើ **លំហូរការងារតាមលំដាប់ ដែលមានមតិកែលម្អជំរុញដោយអ្នកវាយតម្លៃ**. ការអនុវត្តទាំងបីភាសាអនុវត្តតាមស្ថាបត្យកម្មដូចគ្នា៖

![ស្ថាបត្យកម្ម Zava Creative Writer](../../../translated_images/km/part7-zava-architecture.6abd0d700b667bf6.webp)

### ភ្នាក់ងារទាំងបួន

| ភ្នាក់ងារ | ធាតុបញ្ចូល | លទ្ធផល | គោលបំណង |
|-------|-------|--------|---------|
| **Researcher** | ប្រធានបទ + មតិកែលម្អជាជម្រើស | `{"web": [{url, name, description}, ...]}` | ប្រមូលព័ត៌មានស្រាវជ្រាវផ្ទៃខាងក្រោយតាមរយៈ LLM |
| **ការស្វែងរកផលិតផល** | ខ្សែអក្សរបរិបទផលិតផល | បញ្ជីផលិតផលដែលត្រូវគ្នា | សំណួរដែលបង្កើតដោយ LLM + ការស្វែងរកពាក្យគន្លឹះក្នុងកាតាឡុកមូលដ្ឋាន |
| **Writer** | ការស្រាវជ្រាវ + ផលិតផល + កិច្ចការ + មតិកែលម្អ | អត្ថបទដែលបញ្ជូនជាបន្តបន្ទាប់ (បំបែកនៅត្រង់ `---`) | ព្រាងអត្ថបទគុណភាពដូចទស្សនាវដ្តីតាមពេលជាក់ស្តែង |
| **Editor** | អត្ថបទ + មតិកែលម្អដោយខ្លួនឯងរបស់ Writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | ពិនិត្យគុណភាព និងចាប់ផ្តើមសាកល្បងម្តងទៀតប្រសិនបើចាំបាច់ |

### លំហូរដំណើរការ

1. **Researcher** ទទួលប្រធានបទ ហើយបង្កើតកំណត់ចំណាំស្រាវជ្រាវដែលមានរចនាសម្ព័ន្ធជា (JSON)
2. **ការស្វែងរកផលិតផល** សាកសួរកាតាឡុកផលិតផលក្នុងមូលដ្ឋាន ដោយប្រើពាក្យស្វែងរកដែលបង្កើតដោយ LLM
3. **Writer** បញ្ចូលការស្រាវជ្រាវ + ផលិតផល + កិច្ចការទៅជាអត្ថបទបន្តផ្ទាល់ ហើយបន្ថែមមតិកែលម្អដោយខ្លួនឯងបន្ទាប់ពី `---` សញ្ញាបំបែក
4. **Editor** ពិនិត្យអត្ថបទ ហើយផ្តល់សេចក្តីសម្រេចជា JSON៖
   - `"accept"` → លំហូរការងារបញ្ចប់
   - `"revise"` → មតិកែលម្អត្រូវបានបញ្ជូនត្រឡប់ទៅ Researcher និង Writer (សាកល្បងម្តងទៀតអតិបរមា 2 ដង)

> **សំខាន់:** Researcher បង្កើតកំណត់ចំណាំដោយប្រើម៉ូដែល ប៉ុន្តែមិនស្វែងរកតាមបណ្តាញ ឬផ្ទៀងផ្ទាត់ប្រភពទេ។ សូមពិនិត្យការពិត និងការដកស្រង់ប្រភពទាំងអស់ មុនពេលប្រើអត្ថបទ។ សេចក្តីសម្រេចរបស់ Editor ក៏បង្កើតដោយម៉ូដែលដែរ ហើយមិនធានាគុណភាពឡើយ។

ប្រសិនបើ Editor ត្រឡប់ JSON មិនត្រឹមត្រូវ ឬការសម្រេចដែលមិនស្គាល់ លំហូរការងារនឹងរាយការណ៍កំហុស ជំនួសឱ្យចាត់ទុកថាអត្ថបទត្រូវបានទទួលយក។

---

## តម្រូវការជាមុន

- បញ្ចប់ [ផ្នែកទី 6៖ លំហូរការងារភ្នាក់ងារច្រើន](part6-multi-agent-workflows.md)
- ឧបករណ៍ដែលគាំទ្រ និងទំហំថាសគ្រប់គ្រាន់សម្រាប់ `phi-3.5-mini` ម៉ូដែល ដែលគំរូនឹងទាញយកប្រសិនបើចាំបាច់
- Python 3.11–3.14 សម្រាប់សេវា Python; Node.js 22 ឬថ្មីជាងនេះសម្រាប់ JavaScript; ឬ .NET 10 SDK សម្រាប់ C#

---

## លំហាត់

### លំហាត់ទី 1 - ដំណើរការ Zava Creative Writer

ជ្រើសរើសភាសារបស់អ្នក ហើយដំណើរការកម្មវិធី៖

<details>
<summary><strong>🐍 Python - សេវាបណ្ដាញ FastAPI</strong></summary>

កំណែ Python ដំណើរការជា **សេវាបណ្ដាញ** ដែលមាន REST API។ វាជាឧទាហរណ៍សម្រាប់សិក្ខាសាលា មិនមែនជា backend ដែលបានពង្រឹងសុវត្ថិភាពសម្រាប់ផលិតកម្មទេ។

**ការដំឡើង (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**ការដំឡើង (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**ដំណើរការ:**
```bash
uvicorn main:app --reload
```

**សាកល្បងវាពីស្ថានីយមួយផ្សេងទៀត (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**សាកល្បងវាពីស្ថានីយមួយផ្សេងទៀត (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Endpoint កំណត់ `text/event-stream` ប៉ុន្តែបញ្ចេញ JSON ដែលបំបែកតាមបន្ទាត់ថ្មី ជំនួសឱ្យ Server-Sent Events។ PowerShell អាចរក្សាទុកការឆ្លើយតបក្នុងបណ្ដោះអាសន្ន។ ការកែសម្រួលរបស់ Editor និងកំណត់ត្រាវាយតម្លៃចុងក្រោយនីមួយៗនឹងបង្ហាញនៅលើបន្ទាត់ JSON ដាច់ដោយឡែក។

</details>

<details>
<summary><strong>📦 JavaScript - CLI របស់ Node.js</strong></summary>

កំណែ JavaScript ដំណើរការជា **កម្មវិធី CLI**, ដែលបង្ហាញវឌ្ឍនភាពរបស់ភ្នាក់ងារ និងអត្ថបទដោយផ្ទាល់ទៅកាន់កុងសូល។

**ការដំឡើង:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**ដំណើរការ:**
```bash
node main.mjs
```

អ្នកនឹងឃើញ៖
1. ស្ថានភាពទាញយក និងផ្ទុកម៉ូដែល Foundry Local
2. ភ្នាក់ងារនីមួយៗដំណើរការតាមលំដាប់ ដោយមានសារបង្ហាញស្ថានភាព
3. អត្ថបទបញ្ជូនទៅកុងសូលជាបន្តបន្ទាប់តាមពេលជាក់ស្តែង
4. ការទទួលយករបស់ Editor/សេចក្តីសម្រេចកែសម្រួល

</details>

<details>
<summary><strong>💜 C# - កម្មវិធីកុងសូល .NET</strong></summary>

កំណែ C# ដំណើរការជា **.កម្មវិធីកុងសូល NET** ដែលមានលំហូរការងារ និងលទ្ធផលបន្តផ្ទាល់ដូចគ្នា។

**ការដំឡើង:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**ដំណើរការ:**
```bash
dotnet run
```

លំនាំលទ្ធផលដូចកំណែ JavaScript — សារស្ថានភាពភ្នាក់ងារ អត្ថបទបន្តផ្ទាល់ និងសេចក្តីសម្រេចរបស់ Editor។

</details>

---

### លំហាត់ទី 2 - សិក្សារចនាសម្ព័ន្ធកូដ

ការអនុវត្តនីមួយៗតាមភាសាមានសមាសធាតុតក្កវិជ្ជាដូចគ្នា។ ប្រៀបធៀបរចនាសម្ព័ន្ធ៖

**Python** (`src/api/`):
| ឯកសារ | គោលបំណង |
|------|---------|
| `foundry_config.py` | អ្នកគ្រប់គ្រង Foundry Local ម៉ូដែល និង client រួម |
| `orchestrator.py` | ការសម្របសម្រួលលំហូរការងារជាមួយរង្វិលជុំមតិកែលម្អ |
| `main.py` | ចំណុចបញ្ចប់ FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | ការស្រាវជ្រាវផ្អែកលើ LLM ដែលមានលទ្ធផលជា JSON |
| `agents/product/product.py` | សំណួរដែលបង្កើតដោយ LLM + ការស្វែងរកពាក្យគន្លឹះ |
| `agents/writer/writer.py` | ការបង្កើតអត្ថបទបន្តផ្ទាល់ |
| `agents/editor/editor.py` | ការសម្រេចចិត្តទទួលយក/ឬកែសម្រួលដោយផ្អែកលើ JSON |

**JavaScript** (`src/javascript/`):
| ឯកសារ | គោលបំណង |
|------|---------|
| `foundryConfig.mjs` | ការកំណត់រចនាសម្ព័ន្ធ Foundry Local និងស្ថានភាពទាញយកដែលចែករំលែក |
| `main.mjs` | អ្នកសម្របសម្រួល + ចំណុចចូល CLI |
| `researcher.mjs` | ភ្នាក់ងារស្រាវជ្រាវផ្អែកលើ LLM |
| `product.mjs` | ការបង្កើតសំណួរ LLM + ការស្វែងរកពាក្យគន្លឹះ |
| `writer.mjs` | ការបង្កើតអត្ថបទបន្តផ្ទាល់ (async generator) |
| `editor.mjs` | ការទទួលយកតាម JSON/ឬសេចក្តីសម្រេចកែសម្រួល |
| `products.mjs` | ទិន្នន័យកាតាឡុកផលិតផល |

**C#** (`src/csharp/`):
| ឯកសារ | គោលបំណង |
|------|---------|
| `Program.cs` | លំហូរការងារពេញលេញ៖ ផ្ទុកម៉ូដែល ភ្នាក់ងារ អ្នកសម្របសម្រួល និងរង្វិលជុំមតិកែលម្អ |
| `ZavaCreativeWriter.csproj` | គម្រោង .NET 10 ដែលមានកញ្ចប់ Foundry Local + OpenAI |

> **កំណត់ចំណាំអំពីការរចនា:** Python បំបែកភ្នាក់ងារនីមួយៗទៅជាឯកសារផ្ទាល់ខ្លួន/ថត (សមស្របសម្រាប់ក្រុមធំៗ)។ JavaScript ប្រើម៉ូឌុលមួយសម្រាប់ភ្នាក់ងារមួយ (សមស្របសម្រាប់គម្រោងមធ្យម)។ C# រក្សាអ្វីៗទាំងអស់ក្នុងឯកសារតែមួយ ជាមួយមុខងារក្នុងមូលដ្ឋាន (សមស្របសម្រាប់ឧទាហរណ៍ដែលមានដោយខ្លួនឯង)។ នៅក្នុងផលិតកម្ម សូមជ្រើសរើសលំនាំដែលសមនឹងស្តង់ដាររបស់ក្រុមអ្នក។

---

### លំហាត់ទី 3 - តាមដានការកំណត់រចនាសម្ព័ន្ធរួម

ភ្នាក់ងារទាំងអស់ក្នុងលំហូរការងារប្រើ client ម៉ូដែល Foundry Local រួមតែមួយ។ សិក្សាពីរបៀបកំណត់វាជាភាសានីមួយៗ៖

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

ផ្នែកកូដនេះបង្ហាញពីរបៀបដែលឈ្មោះហៅក្រៅក្លាយជាម៉ូដែលដែលបានផ្ទុក និង client HTTP មូលដ្ឋាន។ ភ្នាក់ងារទាំងអស់នាំចូល `client` និង `model_id`; ឯកសារពេញលេញក៏ដោះស្រាយការដំឡើងដែលបរាជ័យ និងបិទ client សេវា ម៉ូដែល និង manager នៅពេលបិទកម្មវិធីផងដែរ។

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

ផ្នែកកូដនេះចាប់ផ្តើមសេវា និងរៀបចំម៉ូដែល មុនពេលបង្កើត client។ ភ្នាក់ងារទាំងអស់នាំចូល `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - ផ្នែកខាងលើនៃ Program.cs</strong></summary>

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

មុខងារភ្នាក់ងារប្រើ `chatClient` ដែលចែករំលែកក្នុងឯកសារតែមួយ។ គំរូពេញលេញក៏រកឃើញ execution provider ដែលជាសមាសធាតុពេលដំណើរការដែលអាចបើកការបង្កើនល្បឿនផ្នែករឹងផងដែរ។

</details>

> **លំនាំសំខាន់:** ជ្រើសរើសម៉ូដែល ទាញយកវាប្រសិនបើចាំបាច់ ហើយផ្ទុកវាមុនពេលផ្ញើសំណើ។ គំរូ Python ចាប់ផ្តើមសេវាបណ្ដាញបន្ទាប់ពីផ្ទុករួច; ចំណែក JavaScript និង C# ចាប់ផ្តើមសេវារបស់ពួកវាមុន។ ទាំងអស់ប្រើ URL សេវាដែលកំណត់ដោយថាមវន្ត។

---

### លំហាត់ទី 4 - ស្វែងយល់ពីរង្វិលជុំមតិកែលម្អ

រង្វិលជុំមតិកែលម្អធ្វើឱ្យលំហូរការងារនេះ «ឆ្លាត» — Editor អាចបញ្ជូនការងារត្រឡប់ទៅកែសម្រួលវិញ។ តាមដានតក្កវិជ្ជា៖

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

**សំណួរដែលគួរពិចារណា:**
- ហេតុអ្វីបានជាកំណត់ចំនួនសាកល្បងម្តងទៀតត្រឹម 2? តើមានអ្វីកើតឡើងបើអ្នកបង្កើនវា?
- ហេតុអ្វី Researcher ទទួលបាន `researchFeedback` ប៉ុន្តែ Writer ទទួលបាន `editorFeedback`?
- តើនឹងមានអ្វីកើតឡើង ប្រសិនបើ Editor តែងតែនិយាយថា «កែសម្រួល»?

---

### លំហាត់ទី 5 - កែប្រែភ្នាក់ងារ

សាកល្បងផ្លាស់ប្តូរឥរិយាបថរបស់ភ្នាក់ងារមួយ ហើយសង្កេតមើលផលប៉ះពាល់លើលំហូរការងារ៖

| ការកែប្រែ | អ្វីដែលត្រូវផ្លាស់ប្តូរ |
|-------------|----------------|
| **Editor តឹងរ៉ឹងជាងមុន** | ផ្លាស់ប្តូរប្រអប់បញ្ចូលប្រព័ន្ធរបស់ Editor ឱ្យស្នើសុំការកែសម្រួលយ៉ាងតិចម្តងជានិច្ច |
| **អត្ថបទវែងជាងមុន** | ផ្លាស់ប្តូរប្រអប់បញ្ចូលរបស់ Writer ពី «800-1000 ពាក្យ» ទៅជា «1500-2000 ពាក្យ» |
| **ផលិតផលផ្សេងៗ** | បន្ថែម ឬកែប្រែផលិតផលក្នុងកាតាឡុកផលិតផល |
| **ប្រធានបទស្រាវជ្រាវថ្មី** | ផ្លាស់ប្តូរតម្លៃលំនាំដើម `researchContext` ទៅជាប្រធានបទផ្សេង |
| **Researcher ដែលផ្តល់តែ JSON** | កំណត់ឱ្យ Researcher ត្រឡប់ធាតុ 10 ជំនួសឱ្យ 3-5 |

> **គន្លឹះ:** ដោយសារភាសាទាំងបីអនុវត្តស្ថាបត្យកម្មដូចគ្នា អ្នកអាចធ្វើការកែប្រែដូចគ្នានៅក្នុងភាសាណាមួយដែលអ្នកស្រួលប្រើបំផុត។

---

### លំហាត់ទី 6 - បន្ថែមភ្នាក់ងារទីប្រាំ

ពង្រីកលំហូរការងារដោយបន្ថែមភ្នាក់ងារថ្មី។ គំនិតមួយចំនួន៖

| ភ្នាក់ងារ | ទីតាំងក្នុងលំហូរការងារ | គោលបំណង |
|-------|-------------------|---------|
| **អ្នកពិនិត្យការពិត** | បន្ទាប់ពី Writer និងមុន Editor | ផ្ទៀងផ្ទាត់ការអះអាងដោយផ្អែកលើទិន្នន័យស្រាវជ្រាវ |
| **អ្នកបង្កើនប្រសិទ្ធភាព SEO** | បន្ទាប់ពី Editor ទទួលយក | បន្ថែមការពិពណ៌នា meta ពាក្យគន្លឹះ និង slug |
| **អ្នកគូររូប** | បន្ទាប់ពី Editor ទទួលយក | បង្កើតប្រអប់បញ្ចូលរូបភាពសម្រាប់អត្ថបទ |
| **អ្នកបកប្រែ** | បន្ទាប់ពី Editor ទទួលយក | បកប្រែអត្ថបទទៅជាភាសាផ្សេង |

**ជំហាន:**
1. សរសេរប្រអប់បញ្ចូលប្រព័ន្ធរបស់ភ្នាក់ងារ
2. បង្កើតមុខងារភ្នាក់ងារ (ដោយអនុវត្តតាមលំនាំដែលមានស្រាប់ក្នុងភាសារបស់អ្នក)
3. បញ្ចូលវាទៅក្នុងអ្នកសម្របសម្រួល នៅទីតាំងត្រឹមត្រូវ
4. ធ្វើបច្ចុប្បន្នភាព/ការកត់ត្រាលទ្ធផល ដើម្បីបង្ហាញការរួមចំណែករបស់ភ្នាក់ងារថ្មី

---

## របៀបដែល Foundry Local និងភ្នាក់ងារធ្វើការជាមួយគ្នា

កម្មវិធីនេះប្រើការហៅ chat ធម្មតា និងប្រអប់បញ្ចូលដែលផ្តោតជាក់លាក់ ដើម្បីបង្កើតភ្នាក់ងារឯកទេស។ ការរៀបចំលំហូរការងារត្រូវបានសរសេរនៅក្នុងកម្មវិធី មិនមែនផ្តល់ដោយក្របខណ្ឌភ្នាក់ងារទេ៖

| ស្រទាប់ | សមាសធាតុ | តួនាទី |
|-------|-----------|------|
| **បរិស្ថានពេលដំណើរការ** | Foundry Local | ទាញយក គ្រប់គ្រង និងផ្តល់សេវាម៉ូដែលក្នុងមូលដ្ឋាន |
| **Client** | OpenAI SDK | ផ្ញើការបញ្ចប់ chat ទៅកាន់ endpoint មូលដ្ឋាន |
| **ភ្នាក់ងារ** | ប្រអប់បញ្ចូលប្រព័ន្ធ + ការហៅ chat | ឥរិយាបថឯកទេសតាមរយៈសេចក្តីណែនាំដែលផ្តោតជាក់លាក់ |
| **អ្នកសម្របសម្រួល** | អ្នកសម្របសម្រួលលំហូរការងារ | គ្រប់គ្រងលំហូរទិន្នន័យ លំដាប់ដំណើរការ និងរង្វិលជុំមតិកែលម្អ |

ចំណុចសំខាន់៖ គំនិតទូទៅដូចគ្នានៃការរៀបចំលំហូរការងារ អាចប្រើជាមួយ endpoint មូលដ្ឋានបាន។ សមត្ថភាពម៉ូដែល គុណភាពលទ្ធផល និង API ដែលគាំទ្រ អាចខុសពីសេវា cloud។ សម្រាប់វិធីសាស្ត្រផ្សេងដោយផ្អែកលើក្របខណ្ឌ សូមមើល [Foundry Local ជាមួយ Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## ចំណុចសំខាន់ៗដែលបានរៀន

| គំនិត | អ្វីដែលអ្នកបានរៀន |
|---------|-----------------|
| ស្ថាបត្យកម្មកម្មវិធី | របៀបរៀបចំឧទាហរណ៍ភ្នាក់ងារច្រើន ដោយមានការកំណត់រចនាសម្ព័ន្ធរួម និងភ្នាក់ងារដាច់ដោយឡែក |
| ការរៀបចំម៉ូដែល | របៀបជ្រើសរើស រក្សាទុកក្នុងឃ្លាំងសម្ងាត់ ផ្ទុក និងភ្ជាប់ទៅម៉ូដែល |
| ជំនាញឯកទេសរបស់ភ្នាក់ងារ | ភ្នាក់ងារទាំង 4 មានសេចក្តីណែនាំផ្តោតជាក់លាក់ និងទម្រង់លទ្ធផលជាក់លាក់រៀងៗខ្លួន |
| ការបង្កើតបន្តផ្ទាល់ | Writer បញ្ចេញថូខិនតាមពេលជាក់ស្តែង ដែលអនុញ្ញាតឱ្យ UI ឆ្លើយតបបានរហ័ស |
| រង្វិលជុំមតិកែលម្អ | ការសាកល្បងម្តងទៀតដែលជំរុញដោយ Editor អាចស្នើការកែសម្រួល ប៉ុន្តែលទ្ធផលនៅតែត្រូវការការពិនិត្យ |
| លំនាំឆ្លងភាសា | ស្ថាបត្យកម្មដូចគ្នាដំណើរការជាមួយ Python, JavaScript និង C# |
| API មូលដ្ឋាន | Foundry Local ផ្តល់ endpoint ដែលឆបគ្នាជាមួយ OpenAI សម្រាប់ការសន្និដ្ឋានក្នុងមូលដ្ឋាន |

---

## ជំហានបន្ទាប់

បន្តទៅ [ផ្នែកទី 8៖ ការអភិវឌ្ឍន៍ដែលដឹកនាំដោយការវាយតម្លៃ](part8-evaluation-led-development.md) ដើម្បីបង្កើតក្របខណ្ឌវាយតម្លៃជាប្រព័ន្ធសម្រាប់ភ្នាក់ងាររបស់អ្នក ដោយប្រើសំណុំទិន្នន័យគំរូ ការត្រួតពិនិត្យផ្អែកលើច្បាប់ និងការដាក់ពិន្ទុដោយ LLM ជាអ្នកវិនិច្ឆ័យ។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->