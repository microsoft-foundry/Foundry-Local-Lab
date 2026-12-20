![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# အပိုင်း ၇: Zava Creative Writer - Capstone အက်ပလီကေးရှင်း

> **ရည်မှန်းချက်:** Zava Retail DIY အတွက် ဆောင်းပါးများရေးသားရန် အထူးပြု agent လေးခု ပူးပေါင်းလုပ်ဆောင်သည့် multi-agent အက်ပလီကေးရှင်းကို လေ့လာပါ။ ၎င်းသည် local model ကို အသုံးပြုသည်။

ဤသည်မှာ **နောက်ဆုံးအဆင့် လက်တွေ့ခန်း** ဖြစ်သည်။ အလုပ်ရုံဆွေးနွေးပွဲတွင် သင်လေ့လာခဲ့သမျှကို ပေါင်းစပ်ထားသည် - SDK ပေါင်းစည်းမှု (အပိုင်း ၃)၊ local data မှ ရှာဖွေထုတ်ယူခြင်း (အပိုင်း ၄)၊ agent တစ်ခုချင်းစီ၏ ကိုယ်ပိုင်အခန်းကဏ္ဍ (အပိုင်း ၅)၊ နှင့် multi-agent orchestration (အပိုင်း ၆) တို့ကို ပေါင်းစပ်ပြီး အောက်ပါဘာသာစကားများဖြင့် ရရှိနိုင်သော အက်ပလီကေးရှင်းတစ်ခုအဖြစ် ဖန်တီးထားသည် - **Python**, **JavaScript**, နှင့် **C#**.

---

## သင်လေ့လာရမည့်အရာများ

| အယူအဆ | Zava Writer တွင် တည်နေရာ |
|---------|----------------------------|
| Model ပြင်ဆင်ခြင်း | မျှဝေသုံး configuration သည် local model ကို ရွေးချယ်၊ ဒေါင်းလုဒ်လုပ်ပြီး တင်ပေးသည် |
| RAG ပုံစံ ရှာဖွေထုတ်ယူခြင်း | Product agent သည် local catalog ကို ရှာဖွေသည် |
| Agent အထူးပြုမှု | system prompt ကွဲပြားသော agent ၄ ခု |
| Streaming output | Writer သည် token များကို အချိန်နှင့်တပြေးညီ ထုတ်ပေးသည် |
| ဖွဲ့စည်းပုံပါ လွှဲပြောင်းမှုများ | Researcher → JSON၊ Editor → JSON ဆုံးဖြတ်ချက် |
| တုံ့ပြန်ချက် လည်ပတ်မှုများ | Editor သည် ပြန်လည်ပြင်ဆင်မှု နှစ်ကြိမ်အထိ တောင်းဆိုနိုင်သည် |

---

## ဖွဲ့စည်းပုံ

Zava Creative Writer သည် **အကဲဖြတ်သူ၏ တုံ့ပြန်ချက်ဖြင့် လမ်းညွှန်သော အဆင့်ဆင့် pipeline**. ကို အသုံးပြုသည်။ ဘာသာစကားသုံးမျိုးစလုံး၏ အကောင်အထည်ဖော်မှုများသည် တူညီသောဖွဲ့စည်းပုံကို လိုက်နာသည် -

![Zava Creative Writer ဖွဲ့စည်းပုံ](../../../translated_images/my/part7-zava-architecture.6abd0d700b667bf6.webp)

### Agent လေးခု

| Agent | ထည့်သွင်းချက် | အထွက် | ရည်ရွယ်ချက် |
|-------|-------|--------|---------|
| **Researcher** | ခေါင်းစဉ် + ရွေးချယ်နိုင်သော တုံ့ပြန်ချက် | `{"web": [{url, name, description}, ...]}` | LLM မှတစ်ဆင့် နောက်ခံသုတေသန အချက်အလက်များ စုဆောင်းသည် |
| **Product Search** | Product အကြောင်းအရာ string | ကိုက်ညီသော product များစာရင်း | LLM ဖန်တီးထားသော query များ + local catalog တွင် keyword ရှာဖွေခြင်း |
| **Writer** | သုတေသန + product များ + တာဝန်ပေးချက် + တုံ့ပြန်ချက် | stream လုပ်ထားသော ဆောင်းပါးစာသား (တွင် ခွဲထားသည် `---`) | မဂ္ဂဇင်းအရည်အသွေးရှိသော ဆောင်းပါးကို အချိန်နှင့်တပြေးညီ ရေးဆွဲသည် |
| **Editor** | ဆောင်းပါး + Writer ၏ ကိုယ်တိုင်တုံ့ပြန်ချက် | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | အရည်အသွေးကို စစ်ဆေးပြီး လိုအပ်ပါက ပြန်လည်လုပ်ဆောင်စေသည် |

### Pipeline လုပ်ဆောင်စီးဆင်းပုံ

1. **Researcher** သည် ခေါင်းစဉ်ကို လက်ခံပြီး ဖွဲ့စည်းပုံပါ သုတေသနမှတ်စုများကို ထုတ်ပေးသည် (JSON)
2. **Product Search** LLM ဖန်တီးထားသော ရှာဖွေရေးစကားလုံးများကို အသုံးပြု၍ local product catalog ကို ရှာဖွေသည်
3. **Writer** သုတေသန + product များ + တာဝန်ပေးချက်ကို ပေါင်းစပ်ပြီး stream လုပ်ထားသော ဆောင်းပါးတစ်ပုဒ် ဖန်တီးကာ ကိုယ်တိုင်တုံ့ပြန်ချက်ကို `---` ခြားနားချက်အမှတ်အသား
4. **Editor** သည် ဆောင်းပါးကို စစ်ဆေးပြီး JSON ဆုံးဖြတ်ချက်တစ်ခု ပြန်ပေးသည် -
   - `"accept"` → pipeline ပြီးဆုံးသည်
   - `"revise"` → တုံ့ပြန်ချက်ကို Researcher နှင့် Writer ထံ ပြန်ပို့သည် (အများဆုံး ၂ ကြိမ် ပြန်ကြိုးစားနိုင်သည်)

> **အရေးကြီး:** Researcher သည် model ကို အသုံးပြုပြီး မှတ်စုများ ဖန်တီးသည်။ ဝဘ်ကို ရှာဖွေခြင်း သို့မဟုတ် အရင်းအမြစ်များကို အတည်ပြုခြင်း မပြုပါ။ ဆောင်းပါးတစ်ပုဒ်ကို အသုံးမပြုမီ အချက်အလက်နှင့် ကိုးကားချက်အားလုံးကို စစ်ဆေးပါ။ Editor ၏ ဆုံးဖြတ်ချက်ကိုလည်း model က ဖန်တီးထားသဖြင့် အရည်အသွေးကို အာမခံမပေးပါ။

Editor က မမှန်ကန်သော JSON သို့မဟုတ် အသိအမှတ်မပြုနိုင်သော ဆုံးဖြတ်ချက်တစ်ခု ပြန်ပေးပါက pipeline သည် ဆောင်းပါးကို လက်ခံသည်ဟု သတ်မှတ်မည့်အစား အမှားတစ်ခုကို ဖော်ပြသည်။

---

## ကြိုတင်လိုအပ်ချက်များ

- ပြီးမြောက်ထားရန် [အပိုင်း ၆: Multi-Agent Workflow များ](part6-multi-agent-workflows.md)
- ပံ့ပိုးထားသော စက်တစ်လုံးနှင့် `phi-3.5-mini` လိုအပ်ပါက နမူနာများက ဒေါင်းလုဒ်လုပ်ပေးမည့် model အတွက် disk နေရာ လုံလောက်စွာရှိရန်
- Python service အတွက် Python 3.11–3.14၊ JavaScript အတွက် Node.js 22 နှင့်အထက်၊ သို့မဟုတ် C အတွက် .NET 10 SDK#

---

## လေ့ကျင့်ခန်းများ

### လေ့ကျင့်ခန်း ၁ - Zava Creative Writer ကို လုပ်ဆောင်ခြင်း

သင့်ဘာသာစကားကို ရွေးချယ်ပြီး အက်ပလီကေးရှင်းကို လုပ်ဆောင်ပါ -

<details>
<summary><strong>🐍 Python - FastAPI ဝဘ်ဝန်ဆောင်မှု</strong></summary>

Python ဗားရှင်းကို local **ဝဘ်ဝန်ဆောင်မှု** အဖြစ် လုပ်ဆောင်ပြီး REST API ပါရှိသည်။ ၎င်းသည် အလုပ်ရုံဆွေးနွေးပွဲအတွက် နမူနာဖြစ်ပြီး ထုတ်လုပ်ရေးအသုံးပြုရန် လုံခြုံခိုင်မာအောင် ပြုလုပ်ထားသော backend မဟုတ်ပါ။

**ပြင်ဆင်သတ်မှတ်ခြင်း (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**ပြင်ဆင်သတ်မှတ်ခြင်း (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**လုပ်ဆောင်ရန်:**
```bash
uvicorn main:app --reload
```

**အခြား terminal တစ်ခုမှ စမ်းသပ်ရန် (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**အခြား terminal တစ်ခုမှ စမ်းသပ်ရန် (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Endpoint တွင် `text/event-stream` ကို သတ်မှတ်ထားသော်လည်း Server-Sent Events အစား newline ဖြင့် ခွဲထားသော JSON ကို ထုတ်ပေးသည်။ PowerShell သည် တုံ့ပြန်မှုကို ကြားခံထားနိုင်သည်။ Editor ပြင်ဆင်မှုများနှင့် နောက်ဆုံးအကဲဖြတ်မှုမှတ်တမ်းတို့သည် သီးခြား JSON လိုင်းများအဖြစ် ပေါ်လာသည်။

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript ဗားရှင်းသည် **CLI အက်ပလီကေးရှင်း**, အဖြစ် လုပ်ဆောင်ပြီး agent ၏ လုပ်ဆောင်မှုအခြေအနေနှင့် ဆောင်းပါးကို console သို့ တိုက်ရိုက်ထုတ်ပေးသည်။

**ပြင်ဆင်သတ်မှတ်ခြင်း:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**လုပ်ဆောင်ရန်:**
```bash
node main.mjs
```

အောက်ပါတို့ကို မြင်ရမည် -
1. Foundry Local model ဒေါင်းလုဒ်လုပ်ခြင်းနှင့် တင်ခြင်း အခြေအနေ
2. အခြေအနေစာတိုများနှင့်အတူ agent တစ်ခုချင်းစီ အစဉ်လိုက် လုပ်ဆောင်ခြင်း
3. ဆောင်းပါးကို console သို့ အချိန်နှင့်တပြေးညီ stream လုပ်၍ ထုတ်ပေးခြင်း
4. Editor ၏ လက်ခံရန်/ပြင်ဆင်ရန် ဆုံးဖြတ်ချက်

</details>

<details>
<summary><strong>💜 C# - .NET Console App</strong></summary>

C# ဗားရှင်းသည် **..NET console အက်ပလီကေးရှင်း** အဖြစ် လုပ်ဆောင်ပြီး တူညီသော pipeline နှင့် streaming output ကို အသုံးပြုသည်။

**ပြင်ဆင်သတ်မှတ်ခြင်း:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**လုပ်ဆောင်ရန်:**
```bash
dotnet run
```

JavaScript ဗားရှင်းနှင့် တူညီသော output ပုံစံ - agent အခြေအနေစာတိုများ၊ stream လုပ်ထားသော ဆောင်းပါးနှင့် Editor ၏ ဆုံးဖြတ်ချက်။

</details>

---

### လေ့ကျင့်ခန်း ၂ - Code ဖွဲ့စည်းပုံကို လေ့လာခြင်း

ဘာသာစကားတစ်မျိုးစီ၏ အကောင်အထည်ဖော်မှုတွင် တူညီသော ယုတ္တိပိုင်းဆိုင်ရာ အစိတ်အပိုင်းများ ပါဝင်သည်။ ဖွဲ့စည်းပုံများကို နှိုင်းယှဉ်ပါ -

**Python** (`src/api/`):
| ဖိုင် | ရည်ရွယ်ချက် |
|------|---------|
| `foundry_config.py` | မျှဝေသုံး Foundry Local manager၊ model နှင့် client |
| `orchestrator.py` | တုံ့ပြန်ချက်လည်ပတ်မှုပါသော pipeline ညှိနှိုင်းဆောင်ရွက်မှု |
| `main.py` | FastAPI endpoint များ (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON output ပါဝင်သော LLM အခြေပြု သုတေသန |
| `agents/product/product.py` | LLM ဖန်တီးထားသော query များ + keyword ရှာဖွေမှု |
| `agents/writer/writer.py` | ဆောင်းပါးကို streaming ဖြင့် ဖန်တီးခြင်း |
| `agents/editor/editor.py` | JSON အခြေပြု လက်ခံရန်/ပြင်ဆင်ရန် ဆုံးဖြတ်ချက် |

**JavaScript** (`src/javascript/`):
| ဖိုင် | ရည်ရွယ်ချက် |
|------|---------|
| `foundryConfig.mjs` | မျှဝေသုံး Foundry Local configuration နှင့် ဒေါင်းလုဒ်အခြေအနေ |
| `main.mjs` | Orchestrator + CLI စတင်ဝင်ပေါက် |
| `researcher.mjs` | LLM အခြေပြု သုတေသန agent |
| `product.mjs` | LLM query ဖန်တီးခြင်း + keyword ရှာဖွေမှု |
| `writer.mjs` | ဆောင်းပါးကို streaming ဖြင့် ဖန်တီးခြင်း (async generator) |
| `editor.mjs` | JSON လက်ခံရန်/ပြင်ဆင်ရန် ဆုံးဖြတ်ချက် |
| `products.mjs` | Product catalog ဒေတာ |

**C#** (`src/csharp/`):
| ဖိုင် | ရည်ရွယ်ချက် |
|------|---------|
| `Program.cs` | အပြည့်အစုံသော pipeline: model တင်ခြင်း၊ agent များ၊ orchestrator၊ တုံ့ပြန်ချက်လည်ပတ်မှု |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI package များပါသော .NET 10 ပရောဂျက် |

> **ဒီဇိုင်းမှတ်ချက်:** Python သည် agent တစ်ခုစီကို သီးခြားဖိုင်တစ်ခုစီတွင် ခွဲထားသည်/လမ်းညွှန် (အဖွဲ့ကြီးများအတွက် သင့်တော်သည်)။ JavaScript သည် agent တစ်ခုစီအတွက် module တစ်ခုစီ သုံးသည် (အလတ်စား ပရောဂျက်များအတွက် သင့်တော်သည်)။ C# သည် local function များနှင့်အတူ အရာအားလုံးကို ဖိုင်တစ်ခုတည်းတွင် ထည့်ထားသည် (ကိုယ်တိုင်ပါဝင်ပြီး သီးခြားသုံးနိုင်သော နမူနာများအတွက် သင့်တော်သည်)။ ထုတ်လုပ်ရေးတွင် သင့်အဖွဲ့၏ လုပ်ထုံးလုပ်နည်းနှင့် ကိုက်ညီသော ပုံစံကို ရွေးချယ်ပါ။

---

### လေ့ကျင့်ခန်း ၃ - မျှဝေသုံး Configuration ကို ခြေရာခံခြင်း

Pipeline အတွင်းရှိ agent အားလုံးသည် Foundry Local model client တစ်ခုတည်းကို မျှဝေသုံးကြသည်။ ဘာသာစကားတစ်မျိုးစီတွင် ၎င်းကို မည်သို့တည်ဆောက်ထားသည်ကို လေ့လာပါ -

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

ဤကောက်နုတ်ချက်တွင် alias ကို loaded model နှင့် local HTTP client အဖြစ် မည်သို့ပြောင်းလဲသည်ကို ပြထားသည်။ Agent အားလုံးက `client` နှင့် `model_id`ကို import လုပ်ကြသည်။ ဖိုင်အပြည့်အစုံတွင် setup မအောင်မြင်ခြင်းကို ကိုင်တွယ်ခြင်းနှင့် ပိတ်ချိန်တွင် client၊ service၊ model နှင့် manager ကို ပိတ်သိမ်းခြင်းတို့လည်း ပါဝင်သည်။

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

ဤကောက်နုတ်ချက်သည် service ကို စတင်ပြီး client ကို တည်ဆောက်မီ model ကို ပြင်ဆင်ပေးသည်။ Agent အားလုံးက `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs ၏ အစပိုင်း</strong></summary>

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

Agent function များသည် မျှဝေသုံး `chatClient` ကို တူညီသောဖိုင်အတွင်း အသုံးပြုကြသည်။ နမူနာအပြည့်အစုံတွင် hardware acceleration ကို ဖွင့်ပေးနိုင်သော runtime အစိတ်အပိုင်းများဖြစ်သည့် execution provider များကိုလည်း ရှာဖွေသတ်မှတ်သည်။

</details>

> **အဓိကပုံစံ:** Model တစ်ခုကို ရွေးချယ်ပါ၊ လိုအပ်ပါက ဒေါင်းလုဒ်လုပ်ပါ၊ ထို့နောက် request များ မပို့မီ တင်ပါ။ Python နမူနာသည် model တင်ပြီးနောက် ၎င်း၏ web service ကို စတင်သည်။ JavaScript နှင့် C# နမူနာများကမူ service ကို အရင်စတင်သည်။ အားလုံးသည် သတ်မှတ်ပေးထားသော service URL ကို အသုံးပြုသည်။

---

### လေ့ကျင့်ခန်း ၄ - တုံ့ပြန်ချက်လည်ပတ်မှုကို နားလည်ခြင်း

တုံ့ပြန်ချက်လည်ပတ်မှုကြောင့် ဤ pipeline သည် "စမတ်" ဖြစ်သည် - Editor သည် ပြင်ဆင်ရန်အတွက် အလုပ်ကို ပြန်ပို့နိုင်သည်။ ယုတ္တိကို ခြေရာခံပါ -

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

**စဉ်းစားရန် မေးခွန်းများ:**
- ပြန်ကြိုးစားမှု ကန့်သတ်ချက်ကို ၂ ဟု အဘယ်ကြောင့် သတ်မှတ်ထားသနည်း။ တိုးမြှင့်လျှင် ဘာဖြစ်မည်နည်း။
- Researcher က ဘာကြောင့် ရရှိသနည်း `researchFeedback` သို့သော် Writer က ဘာကြောင့် ရရှိသနည်း `editorFeedback`?
- Editor က အမြဲတမ်း "ပြင်ဆင်ရန်" ဟု ပြောပါက ဘာဖြစ်မည်နည်း။

---

### လေ့ကျင့်ခန်း ၅ - Agent တစ်ခုကို ပြင်ဆင်ခြင်း

Agent တစ်ခု၏ အပြုအမူကို ပြောင်းလဲပြီး pipeline အပေါ် မည်သို့သက်ရောက်သည်ကို လေ့လာကြည့်ပါ -

| ပြုပြင်မွမ်းမံမှု | ပြောင်းလဲရန် |
|-------------|----------------|
| **ပိုမိုတင်းကျပ်သော Editor** | အနည်းဆုံး တစ်ကြိမ် ပြင်ဆင်ရန် အမြဲတမ်းတောင်းဆိုစေဖို့ Editor ၏ system prompt ကို ပြောင်းပါ |
| **ပိုရှည်သော ဆောင်းပါးများ** | Writer ၏ prompt ကို "စကားလုံး ၈၀၀-၁၀၀၀" မှ "စကားလုံး ၁၅၀၀-၂၀၀၀" သို့ ပြောင်းပါ |
| **မတူညီသော product များ** | Product catalog တွင် product များ ထည့်ပါ သို့မဟုတ် ပြင်ဆင်ပါ |
| **သုတေသန ခေါင်းစဉ်အသစ်** | မူလသတ်မှတ်ထားသော `researchContext` ကို အခြားအကြောင်းအရာတစ်ခုသို့ ပြောင်းပါ |
| **JSON သာထုတ်ပေးသော Researcher** | Researcher ကို ၃-၅ ခုအစား အချက် ၁၀ ခု ပြန်ပေးစေပါ |

> **အကြံပြုချက်:** ဘာသာစကားသုံးမျိုးစလုံးတွင် တူညီသောဖွဲ့စည်းပုံကို အကောင်အထည်ဖော်ထားသောကြောင့် သင်ပိုမိုကျွမ်းကျင်သော ဘာသာစကားဖြင့် တူညီသည့် ပြုပြင်မွမ်းမံမှုကို ပြုလုပ်နိုင်သည်။

---

### လေ့ကျင့်ခန်း ၆ - ပဉ္စမမြောက် Agent ထည့်ခြင်း

Pipeline ကို agent အသစ်တစ်ခုဖြင့် တိုးချဲ့ပါ။ စိတ်ကူးအချို့ -

| Agent | Pipeline အတွင်း နေရာ | ရည်ရွယ်ချက် |
|-------|-------------------|---------|
| **အချက်အလက်စစ်ဆေးသူ** | Writer ပြီးနောက်၊ Editor မတိုင်မီ | သုတေသနဒေတာနှင့် နှိုင်းယှဉ်၍ အဆိုအမိန့်များကို အတည်ပြုပါ |
| **SEO ပိုမိုကောင်းမွန်အောင်ပြုလုပ်သူ** | Editor လက်ခံပြီးနောက် | Meta description၊ keyword နှင့် slug ထည့်ပါ |
| **သရုပ်ဖော်သူ** | Editor လက်ခံပြီးနောက် | ဆောင်းပါးအတွက် ပုံဖန်တီးရန် prompt များ ထုတ်ပေးပါ |
| **ဘာသာပြန်သူ** | Editor လက်ခံပြီးနောက် | ဆောင်းပါးကို အခြားဘာသာစကားသို့ ဘာသာပြန်ပါ |

**အဆင့်များ:**
1. Agent ၏ system prompt ကို ရေးပါ
2. Agent function ကို ဖန်တီးပါ (သင့်ဘာသာစကားရှိ လက်ရှိပုံစံနှင့် ကိုက်ညီအောင်)
3. သင့်တော်သောနေရာတွင် orchestrator ထဲသို့ ထည့်ပါ
4. Output/အသစ်ထည့်ထားသော agent ၏ ပါဝင်မှုကို ပြသရန် မှတ်တမ်းတင်ခြင်းကို အပ်ဒိတ်လုပ်ပါ

---

## Foundry Local နှင့် Agent များ အတူတကွ အလုပ်လုပ်ပုံ

ဤအက်ပလီကေးရှင်းသည် အထူးပြု agent များ ဖန်တီးရန် ပုံမှန် chat ခေါ်ဆိုမှုများနှင့် သတ်မှတ်ထားသော prompt များကို အသုံးပြုသည်။ Orchestration ကို အက်ပလီကေးရှင်းအတွင်း ရေးသားထားပြီး agent framework တစ်ခုက ပံ့ပိုးပေးထားခြင်း မဟုတ်ပါ -

| အလွှာ | အစိတ်အပိုင်း | အခန်းကဏ္ဍ |
|-------|-----------|------|
| **Runtime** | Foundry Local | Model ကို local တွင် ဒေါင်းလုဒ်လုပ်၊ စီမံခန့်ခွဲပြီး ဝန်ဆောင်မှုပေးသည် |
| **Client** | OpenAI SDK | Local endpoint သို့ chat completion များ ပို့သည် |
| **Agent** | System prompt + chat ခေါ်ဆိုမှု | သတ်မှတ်ထားသော ညွှန်ကြားချက်များဖြင့် အထူးပြုအပြုအမူကို ဖန်တီးသည် |
| **Orchestrator** | Pipeline ညှိနှိုင်းသူ | ဒေတာစီးဆင်းမှု၊ အစီအစဉ်နှင့် တုံ့ပြန်ချက်လည်ပတ်မှုများကို စီမံခန့်ခွဲသည် |

အဓိကသိမြင်ချက်မှာ တူညီသော အထွေထွေ orchestration အယူအဆများကို local endpoint နှင့်လည်း အသုံးပြုနိုင်ခြင်းဖြစ်သည်။ Model စွမ်းရည်၊ output အရည်အသွေးနှင့် ပံ့ပိုးသော API များသည် cloud service နှင့် ကွဲပြားနိုင်သည်။ Framework ကို အခြေခံသည့် သီးခြားနည်းလမ်းအတွက် [Microsoft Agent Framework နှင့် Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## အဓိက မှတ်သားရန်အချက်များ

| အယူအဆ | သင်လေ့လာခဲ့သည့်အရာ |
|---------|-----------------|
| အက်ပလီကေးရှင်းဖွဲ့စည်းပုံ | မျှဝေသုံး configuration နှင့် သီးခြား agent များပါသော multi-agent နမူနာကို မည်သို့ဖွဲ့စည်းရမည် |
| Model ပြင်ဆင်ခြင်း | Model တစ်ခုကို မည်သို့ရွေးချယ်၊ cache လုပ်၊ တင်ပြီး ချိတ်ဆက်ရမည် |
| Agent အထူးပြုမှု | Agent ၄ ခုစီတွင် သတ်မှတ်ထားသော ညွှန်ကြားချက်များနှင့် သီးခြား output ပုံစံတစ်ခုစီ ရှိသည် |
| Streaming ဖြင့် ဖန်တီးခြင်း | Writer သည် token များကို အချိန်နှင့်တပြေးညီ ထုတ်ပေး၍ တုံ့ပြန်မှုမြန်သော UI များကို ဖန်တီးနိုင်သည် |
| တုံ့ပြန်ချက်လည်ပတ်မှုများ | Editor က ဦးဆောင်သော ပြန်ကြိုးစားမှုက ပြင်ဆင်ချက်များ တောင်းဆိုနိုင်သော်လည်း output ကို ပြန်လည်စစ်ဆေးရန် လိုအပ်နေဆဲဖြစ်သည် |
| ဘာသာစကားအနှံ့ အသုံးပြုနိုင်သော ပုံစံများ | တူညီသောဖွဲ့စည်းပုံကို Python၊ JavaScript နှင့် C တို့တွင် အသုံးပြုနိုင်သည်# |
| Local API | Foundry Local သည် local inference အတွက် OpenAI နှင့် ကိုက်ညီသော endpoint ကို ပံ့ပိုးပေးသည် |

---

## နောက်တစ်ဆင့်

ဆက်လက်သွားရန် [အပိုင်း ၈: အကဲဖြတ်မှုဦးဆောင်သော ဖွံ့ဖြိုးတိုးတက်မှု](part8-evaluation-led-development.md) သင်၏ agent များအတွက် golden dataset များ၊ စည်းမျဉ်းအခြေပြု စစ်ဆေးမှုများနှင့် LLM-as-judge အမှတ်ပေးမှုကို အသုံးပြု၍ စနစ်တကျ အကဲဖြတ်မှု framework တစ်ခု တည်ဆောက်ရန်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->