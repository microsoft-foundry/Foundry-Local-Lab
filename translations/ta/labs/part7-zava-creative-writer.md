![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# பகுதி 7: Zava கிரியேட்டிவ் ரைட்டர் - நிறைவுப் பயன்பாடு

> **நோக்கம்:** Zava Retail DIY-க்கான கட்டுரைகளை உள்ளூர் மாதிரியைப் பயன்படுத்தி உருவாக்க நான்கு சிறப்பு முகவர்கள் இணைந்து செயல்படும் பல-முகவர் பயன்பாட்டை ஆராயுங்கள்.

இது பயிலரங்கின் **நிறைவுப் பயிற்சி** ஆகும். நீங்கள் கற்ற அனைத்தையும் இது ஒன்றிணைக்கிறது — SDK ஒருங்கிணைப்பு (பகுதி 3), உள்ளூர் தரவிலிருந்து மீட்டெடுத்தல் (பகுதி 4), முகவர் ஆளுமைகள் (பகுதி 5), மற்றும் பல-முகவர் ஒருங்கிணைப்பு (பகுதி 6) — இவற்றை முழுமையான பயன்பாடாக **Python**, **JavaScript**, மற்றும் **C#**.

---

## நீங்கள் ஆராயவிருப்பவை

| கருத்து | Zava Writer-இல் இருக்கும் இடம் |
|---------|----------------------------|
| மாதிரி தயாரிப்பு | பகிரப்பட்ட உள்ளமைவு உள்ளூர் மாதிரியைத் தேர்ந்தெடுத்து, பதிவிறக்கி, ஏற்றுகிறது |
| RAG-பாணி மீட்டெடுத்தல் | தயாரிப்பு முகவர் உள்ளூர் பட்டியலில் தேடுகிறது |
| முகவர் சிறப்புத் தன்மை | தனித்துவமான system prompt-களைக் கொண்ட 4 முகவர்கள் |
| ஸ்ட்ரீமிங் வெளியீடு | Writer நிகழ்நேரத்தில் டோக்கன்களை வழங்குகிறது |
| கட்டமைக்கப்பட்ட ஒப்படைப்புகள் | ஆராய்ச்சியாளர் → JSON, Editor → JSON முடிவு |
| பின்னூட்டச் சுழற்சிகள் | Editor அதிகபட்சம் இரண்டு திருத்தங்களைக் கோரலாம் |

---

## கட்டமைப்பு

Zava கிரியேட்டிவ் ரைட்டர் ஒரு **மதிப்பீட்டாளர் வழிநடத்தும் பின்னூட்டத்துடன் கூடிய தொடர் குழாயைப்**. பயன்படுத்துகிறது. மூன்று மொழிகளின் செயலாக்கங்களும் ஒரே கட்டமைப்பைப் பின்பற்றுகின்றன:

![Zava கிரியேட்டிவ் ரைட்டர் கட்டமைப்பு](../../../translated_images/ta/part7-zava-architecture.6abd0d700b667bf6.webp)

### நான்கு முகவர்கள்

| முகவர் | உள்ளீடு | வெளியீடு | நோக்கம் |
|-------|-------|--------|---------|
| **ஆராய்ச்சியாளர்** | தலைப்பு + விருப்பப் பின்னூட்டம் | `{"web": [{url, name, description}, ...]}` | LLM மூலம் பின்னணி ஆய்வைச் சேகரிக்கிறது |
| **தயாரிப்புத் தேடல்** | தயாரிப்புச் சூழல் சரம் | பொருந்தும் தயாரிப்புகளின் பட்டியல் | LLM உருவாக்கிய வினவல்கள் + உள்ளூர் பட்டியலில் முக்கியச் சொல் தேடல் |
| **Writer** | ஆய்வு + தயாரிப்புகள் + பணி + பின்னூட்டம் | ஸ்ட்ரீம் செய்யப்படும் கட்டுரை உரை (பின்வரும் இடத்தில் பிளக்கப்பட்டுள்ளது `---`) | நிகழ்நேரத்தில் இதழ்தரமான கட்டுரையை உருவாக்குகிறது |
| **Editor** | கட்டுரை + எழுத்தாளரின் சுயப்பின்னூட்டம் | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | தரத்தை மதிப்பாய்வு செய்து, தேவைப்பட்டால் மீண்டும் முயற்சிக்கச் செய்கிறது |

### குழாய் ஓட்டம்

1. **ஆராய்ச்சியாளர்** தலைப்பைப் பெற்று, கட்டமைக்கப்பட்ட ஆய்வுக் குறிப்புகளை உருவாக்குகிறார் (JSON)
2. **தயாரிப்புத் தேடல்** LLM உருவாக்கிய தேடல் சொற்களைப் பயன்படுத்தி உள்ளூர் தயாரிப்புப் பட்டியலில் வினவுகிறது
3. **Writer** ஆய்வு + தயாரிப்புகள் + பணியை ஒன்றிணைத்து, ஸ்ட்ரீம் செய்யப்படும் கட்டுரையை எழுதுகிறது; பின்னர் சுயப்பின்னூட்டத்தை `---` பிரிப்பானுக்குப்
4. **Editor** பிறகு சேர்க்கிறது; கட்டுரையை மதிப்பாய்வு செய்து JSON தீர்ப்பை வழங்குகிறது:
   - `"accept"` → குழாய் நிறைவடைகிறது
   - `"revise"` → பின்னூட்டம் ஆராய்ச்சியாளருக்கும் Writer-க்கும் அனுப்பப்படுகிறது (அதிகபட்சம் 2 மறுமுயற்சிகள்)

> **முக்கியம்:** ஆராய்ச்சியாளர் மாதிரியைப் பயன்படுத்திக் குறிப்புகளை உருவாக்குகிறார்; அவர் இணையத்தில் தேடவோ ஆதாரங்களைச் சரிபார்க்கவோ மாட்டார். கட்டுரையைப் பயன்படுத்துவதற்கு முன் அனைத்து உண்மைகளையும் மேற்கோள்களையும் சரிபார்க்கவும். Editor-இன் தீர்ப்பும் மாதிரியால் உருவாக்கப்படுவதே; அது தரத்திற்கு உத்தரவாதமளிக்காது.

Editor தவறான JSON-ஐ அல்லது அடையாளம் காணப்படாத முடிவை வழங்கினால், கட்டுரை ஏற்றுக்கொள்ளப்பட்டதாகக் கருதுவதற்குப் பதிலாகக் குழாய் பிழையைப் புகாரளிக்கும்.

---

## முன்தேவைகள்

- நிறைவு செய்யவும் [பகுதி 6: பல-முகவர் பணிச்சூழல்கள்](part6-multi-agent-workflows.md)
- ஆதரிக்கப்படும் சாதனமும், `phi-3.5-mini` மாதிரிக்குப் போதுமான வட்டு இடமும் தேவை; தேவையெனில் மாதிரிகள் பதிவிறக்கப்படும்
- Python சேவைக்கு Python 3.11–3.14; JavaScript-க்கு Node.js 22 அல்லது அதற்குப் பிந்தைய பதிப்பு; அல்லது C-க்கு .NET 10 SDK#

---

## பயிற்சிகள்

### பயிற்சி 1 - Zava கிரியேட்டிவ் ரைட்டரை இயக்குதல்

உங்கள் மொழியைத் தேர்ந்தெடுத்து பயன்பாட்டை இயக்கவும்:

<details>
<summary><strong>🐍 Python - FastAPI வலைச் சேவை</strong></summary>

Python பதிப்பு உள்ளூர் **வலைச் சேவையாக** REST API-யுடன் இயங்குகிறது. இது பயிலரங்குக்கான எடுத்துக்காட்டு; தயாரிப்பு பயன்பாட்டுக்கான வலுவூட்டப்பட்ட பின்தளமல்ல.

**அமைத்தல் (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**அமைத்தல் (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**இயக்குதல்:**
```bash
uvicorn main:app --reload
```

**மற்றொரு முனையத்திலிருந்து சோதிக்கவும் (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**மற்றொரு முனையத்திலிருந்து சோதிக்கவும் (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

endpoint-இல் `text/event-stream` என்று அறிவிக்கப்பட்டுள்ளது; ஆனால் Server-Sent Events-க்குப் பதிலாக newline-களால் பிரிக்கப்பட்ட JSON வழங்கப்படுகிறது. PowerShell பதிலை இடையகப்படுத்தக்கூடும். Editor திருத்தங்களும் இறுதி மதிப்பீட்டுப் பதிவுகளும் ஒவ்வொன்றும் தனித்தனி JSON வரிகளில் தோன்றும்.

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript பதிப்பு ஒரு **CLI பயன்பாடாக**, இயங்கி, முகவர் முன்னேற்றத்தையும் கட்டுரையையும் நேரடியாக கன்சோலில் அச்சிடுகிறது.

**அமைத்தல்:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**இயக்குதல்:**
```bash
node main.mjs
```

நீங்கள் காண்பது:
1. Foundry Local மாதிரி பதிவிறக்கம் மற்றும் ஏற்றும் நிலை
2. ஒவ்வொரு முகவரும் நிலைச் செய்திகளுடன் வரிசையாகச் செயல்படுவது
3. கட்டுரை நிகழ்நேரத்தில் கன்சோலுக்கு ஸ்ட்ரீம் செய்யப்படுவது
4. Editor-இன் ஏற்றுக்கொள்/திருத்து முடிவு

</details>

<details>
<summary><strong>💜 C# - .NET கன்சோல் பயன்பாடு</strong></summary>

C# பதிப்பு **.NET கன்சோல் பயன்பாடாக** அதே குழாய் மற்றும் ஸ்ட்ரீமிங் வெளியீட்டுடன் இயங்குகிறது.

**அமைத்தல்:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**இயக்குதல்:**
```bash
dotnet run
```

JavaScript பதிப்பைப் போன்ற வெளியீட்டு முறை — முகவர் நிலைச் செய்திகள், ஸ்ட்ரீம் செய்யப்படும் கட்டுரை, மற்றும் Editor-இன் தீர்ப்பு.

</details>

---

### பயிற்சி 2 - குறியீட்டு அமைப்பைப் படித்தல்

ஒவ்வொரு மொழிச் செயலாக்கத்திலும் ஒரே தர்க்கரீதியான கூறுகள் உள்ளன. அமைப்புகளை ஒப்பிடுங்கள்:

**Python** (`src/api/`):
| கோப்பு | நோக்கம் |
|------|---------|
| `foundry_config.py` | பகிரப்பட்ட Foundry Local மேலாளர், மாதிரி, மற்றும் கிளையன்ட் |
| `orchestrator.py` | பின்னூட்டச் சுழற்சியுடன் குழாய் ஒருங்கிணைப்பு |
| `main.py` | FastAPI முனைப்புள்ளிகள் (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON வெளியீட்டுடன் LLM அடிப்படையிலான ஆய்வு |
| `agents/product/product.py` | LLM உருவாக்கிய வினவல்கள் + முக்கியச் சொல் தேடல் |
| `agents/writer/writer.py` | ஸ்ட்ரீமிங் கட்டுரை உருவாக்கம் |
| `agents/editor/editor.py` | JSON அடிப்படையிலான ஏற்றுக்கொள்/திருத்து முடிவு |

**JavaScript** (`src/javascript/`):
| கோப்பு | நோக்கம் |
|------|---------|
| `foundryConfig.mjs` | பகிரப்பட்ட Foundry Local உள்ளமைவு மற்றும் பதிவிறக்க நிலை |
| `main.mjs` | ஒருங்கிணைப்பாளர் + CLI நுழைவுப் புள்ளி |
| `researcher.mjs` | LLM அடிப்படையிலான ஆய்வு முகவர் |
| `product.mjs` | LLM வினவல் உருவாக்கம் + முக்கியச் சொல் தேடல் |
| `writer.mjs` | ஸ்ட்ரீமிங் கட்டுரை உருவாக்கம் (ஒத்திசைவற்ற generator) |
| `editor.mjs` | JSON ஏற்றுக்கொள்/திருத்து முடிவு |
| `products.mjs` | தயாரிப்புப் பட்டியல் தரவு |

**C#** (`src/csharp/`):
| கோப்பு | நோக்கம் |
|------|---------|
| `Program.cs` | முழுமையான குழாய்: மாதிரி ஏற்றுதல், முகவர்கள், ஒருங்கிணைப்பாளர், பின்னூட்டச் சுழற்சி |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI தொகுப்புகளைக் கொண்ட .NET 10 திட்டம் |

> **வடிவமைப்புக் குறிப்பு:** Python ஒவ்வொரு முகவரையும் தனித்தனி கோப்பில் பிரிக்கிறது/அடைவு (பெரிய குழுக்களுக்கு ஏற்றது). JavaScript ஒவ்வொரு முகவருக்கும் ஒரு module-ஐப் பயன்படுத்துகிறது (நடுத்தரத் திட்டங்களுக்கு ஏற்றது). C# உள்ளூர் செயல்பாடுகளுடன் அனைத்தையும் ஒரே கோப்பில் வைத்திருக்கிறது (தன்னிறைவான எடுத்துக்காட்டுகளுக்கு ஏற்றது). தயாரிப்புப் பயன்பாட்டில், உங்கள் குழுவின் நடைமுறைகளுக்குப் பொருந்தும் முறையைத் தேர்ந்தெடுக்கவும்.

---

### பயிற்சி 3 - பகிரப்பட்ட உள்ளமைவைக் கண்டறிதல்

குழாயிலுள்ள ஒவ்வொரு முகவரும் ஒரே Foundry Local மாதிரி கிளையன்டைப் பகிர்கிறது. ஒவ்வொரு மொழியிலும் இது எவ்வாறு அமைக்கப்பட்டுள்ளது என்பதைப் படியுங்கள்:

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

இந்தப் பகுதி alias எவ்வாறு ஏற்றப்பட்ட மாதிரியாகவும் உள்ளூர் HTTP கிளையன்டாகவும் மாறுகிறது என்பதைக் காட்டுகிறது. எல்லா முகவர்களும் `client` மற்றும் `model_id`ஆகியவற்றை import செய்கின்றன; முழுக் கோப்பு தோல்வியுற்ற அமைப்பையும் கையாள்கிறது, மேலும் மூடும்போது கிளையன்ட், சேவை, மாதிரி, மேலாளர் ஆகியவற்றை மூடுகிறது.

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

இந்தப் பகுதி சேவையைத் தொடங்கி, கிளையன்டை உருவாக்குவதற்கு முன் மாதிரியைத் தயாரிக்கிறது. எல்லா முகவர்களும் `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs-இன் தொடக்கப் பகுதி</strong></summary>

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

முகவர் செயல்பாடுகள் பகிரப்பட்ட `chatClient` ஐ அதே கோப்பில் பயன்படுத்துகின்றன. முழு எடுத்துக்காட்டு செயலாக்க வழங்குநர்களையும் கண்டறிகிறது; இவை வன்பொருள் முடுக்கத்தைச் செயல்படுத்தக்கூடிய இயக்கநேரக் கூறுகளாகும்.

</details>

> **முக்கிய முறை:** ஒரு மாதிரியைத் தேர்ந்தெடுத்து, தேவைப்பட்டால் பதிவிறக்கி, கோரிக்கைகளை அனுப்புவதற்கு முன் ஏற்றவும். Python எடுத்துக்காட்டு ஏற்றிய பிறகு தனது வலைச் சேவையைத் தொடங்குகிறது; JavaScript மற்றும் C# எடுத்துக்காட்டுகள் முதலில் சேவையைத் தொடங்குகின்றன. ஒவ்வொன்றும் இயக்கநேரத்தில் ஒதுக்கப்படும் சேவை URL-ஐப் பயன்படுத்துகிறது.

---

### பயிற்சி 4 - பின்னூட்டச் சுழற்சியைப் புரிந்துகொள்ளுதல்

இந்தப் பின்னூட்டச் சுழற்சிதான் குழாயை “புத்திசாலித்தனமாக” ஆக்குகிறது — Editor திருத்தத்திற்காகப் பணியை மீண்டும் அனுப்பலாம். தர்க்கத்தைப் பின்தொடருங்கள்:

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

**கருத்தில் கொள்ள வேண்டிய கேள்விகள்:**
- மறுமுயற்சி வரம்பு ஏன் 2 என அமைக்கப்பட்டுள்ளது? அதை அதிகரித்தால் என்ன நடக்கும்?
- ஆராய்ச்சியாளருக்கு ஏன் `researchFeedback` கொடுக்கப்படுகிறது, ஆனால் Writer-க்கு `editorFeedback`?
- கொடுக்கப்படுகிறது? Editor எப்போதும் “திருத்து” என்று சொன்னால் என்ன நடக்கும்?

---

### பயிற்சி 5 - ஒரு முகவரை மாற்றுதல்

ஒரு முகவரின் நடத்தையை மாற்றி, அது குழாயை எவ்வாறு பாதிக்கிறது என்பதைக் கவனியுங்கள்:

| மாற்றம் | எதை மாற்றுவது |
|-------------|----------------|
| **கடுமையான Editor** | குறைந்தது ஒரு திருத்தத்தையாவது எப்போதும் கோருமாறு Editor-இன் system prompt-ஐ மாற்றவும் |
| **நீளமான கட்டுரைகள்** | Writer-இன் prompt-ஐ “800-1000 words” என்பதிலிருந்து “1500-2000 words” என மாற்றவும் |
| **வேறுபட்ட தயாரிப்புகள்** | தயாரிப்புப் பட்டியலில் தயாரிப்புகளைச் சேர்க்கவும் அல்லது மாற்றவும் |
| **புதிய ஆய்வுத் தலைப்பு** | இயல்புநிலை `researchContext` ஐ வேறொரு தலைப்புக்கு மாற்றவும் |
| **JSON-மட்டும் வழங்கும் ஆராய்ச்சியாளர்** | 3-5 உருப்படிகளுக்குப் பதிலாக 10 உருப்படிகளை வழங்குமாறு ஆராய்ச்சியாளரை மாற்றவும் |

> **உதவிக்குறிப்பு:** மூன்று மொழிகளும் ஒரே கட்டமைப்பைச் செயல்படுத்துவதால், உங்களுக்கு மிகவும் வசதியான மொழியில் ஒரே மாற்றத்தைச் செய்யலாம்.

---

### பயிற்சி 6 - ஐந்தாவது முகவரைச் சேர்த்தல்

புதிய முகவரைச் சேர்த்து குழாயை விரிவாக்குங்கள். சில யோசனைகள்:

| முகவர் | குழாயில் இருக்கும் இடம் | நோக்கம் |
|-------|-------------------|---------|
| **உண்மைச் சரிபார்ப்பாளர்** | Writer-க்குப் பிறகு, Editor-க்கு முன் | ஆய்வுத் தரவுக்கு எதிராகக் கூற்றுகளைச் சரிபார்க்கவும் |
| **SEO மேம்படுத்துநர்** | Editor ஏற்றுக்கொண்ட பிறகு | meta description, keywords, slug ஆகியவற்றைச் சேர்க்கவும் |
| **ஓவியர்** | Editor ஏற்றுக்கொண்ட பிறகு | கட்டுரைக்கான படத் தூண்டுதல்களை உருவாக்கவும் |
| **மொழிபெயர்ப்பாளர்** | Editor ஏற்றுக்கொண்ட பிறகு | கட்டுரையை வேறொரு மொழிக்கு மொழிபெயர்க்கவும் |

**படிகள்:**
1. முகவரின் system prompt-ஐ எழுதவும்
2. முகவர் செயல்பாட்டை உருவாக்கவும் (உங்கள் மொழியில் உள்ள நடப்புச் செயலாக்க முறையைப் பின்பற்றி)
3. சரியான இடத்தில் அதை ஒருங்கிணைப்பாளருக்குள் சேர்க்கவும்
4. வெளியீட்டு/பதிவை மாற்றி, புதிய முகவரின் பங்களிப்பைக் காட்டவும்

---

## Foundry Local மற்றும் முகவர்கள் இணைந்து செயல்படும் விதம்

இந்தப் பயன்பாடு சாதாரண chat அழைப்புகளையும் குறிப்பிட்ட நோக்கமுள்ள prompt-களையும் பயன்படுத்தி சிறப்பு முகவர்களை உருவாக்குகிறது. ஒருங்கிணைப்பு பயன்பாட்டிலேயே எழுதப்பட்டுள்ளது; முகவர் கட்டமைப்பு இதை வழங்குவதில்லை:

| அடுக்கு | கூறு | பங்கு |
|-------|-----------|------|
| **இயக்கநேரம்** | Foundry Local | மாதிரியை உள்ளூரில் பதிவிறக்கி, நிர்வகித்து, வழங்குகிறது |
| **கிளையன்ட்** | OpenAI SDK | உள்ளூர் endpoint-க்கு chat completion-களை அனுப்புகிறது |
| **முகவர்** | System prompt + chat அழைப்பு | குறிப்பிட்ட வழிமுறைகள் மூலம் சிறப்பான நடத்தையை உருவாக்குகிறது |
| **ஒருங்கிணைப்பாளர்** | குழாய் ஒருங்கிணைப்பாளர் | தரவு ஓட்டம், வரிசைப்படுத்தல், மற்றும் பின்னூட்டச் சுழற்சிகளை நிர்வகிக்கிறது |

முக்கியக் கருத்து: உள்ளூர் endpoint-ஐப் பயன்படுத்தியும் இதே பரந்த ஒருங்கிணைப்பு யோசனைகளைப் பயன்படுத்தலாம். மாதிரித் திறன்கள், வெளியீட்டுத் தரம், மற்றும் ஆதரிக்கப்படும் API-கள் மேகச் சேவையிலிருந்து மாறுபடலாம். கட்டமைப்பை அடிப்படையாகக் கொண்ட வேறொரு அணுகுமுறைக்கு, இதைப் பார்க்கவும்: [Microsoft Agent Framework உடன் Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## முக்கியக் குறிப்புகள்

| கருத்து | நீங்கள் கற்றது |
|---------|-----------------|
| பயன்பாட்டுக் கட்டமைப்பு | பகிரப்பட்ட உள்ளமைவும் தனித்தனி முகவர்களும் கொண்ட பல-முகவர் எடுத்துக்காட்டை எவ்வாறு கட்டமைப்பது |
| மாதிரி தயாரிப்பு | ஒரு மாதிரியை எவ்வாறு தேர்ந்தெடுப்பது, தற்காலிகச் சேமிப்பில் வைப்பது, ஏற்றுவது, இணைப்பது |
| முகவர் சிறப்புத் தன்மை | 4 முகவர்களில் ஒவ்வொன்றுக்கும் குறிப்பிட்ட வழிமுறைகளும் தனித்துவமான வெளியீட்டு வடிவமும் உள்ளன |
| ஸ்ட்ரீமிங் உருவாக்கம் | Writer நிகழ்நேரத்தில் டோக்கன்களை வழங்குவதால், பதிலளிக்கக்கூடிய UI-களை உருவாக்க முடிகிறது |
| பின்னூட்டச் சுழற்சிகள் | Editor வழிநடத்தும் மறுமுயற்சி திருத்தங்களைக் கோரலாம்; இருப்பினும் வெளியீட்டை மதிப்பாய்வு செய்ய வேண்டும் |
| மொழிகளுக்கிடையிலான முறைகள் | Python, JavaScript, மற்றும் C ஆகியவற்றில் ஒரே கட்டமைப்பு செயல்படுகிறது# |
| உள்ளூர் API | உள்ளூர் ஊகத்திற்காக Foundry Local, OpenAI-உடன் இணக்கமான endpoint-ஐ வழங்குகிறது |

---

## அடுத்த படி

தொடரவும் [பகுதி 8: மதிப்பீடு வழிநடத்தும் மேம்பாடு](part8-evaluation-led-development.md) தங்கத் தரவுத்தொகுப்புகள், விதி அடிப்படையிலான சரிபார்ப்புகள், மற்றும் LLM-ஐ மதிப்பீட்டாளராகப் பயன்படுத்தும் மதிப்பீடு ஆகியவற்றைக் கொண்டு, உங்கள் முகவர்களுக்கான முறையான மதிப்பீட்டுக் கட்டமைப்பை உருவாக்க.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->