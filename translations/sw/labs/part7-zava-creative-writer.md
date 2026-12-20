![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Sehemu ya 7: Zava Creative Writer - Programu ya Kuhitimisha

> **Lengo:** Chunguza programu ya mawakala wengi ambapo mawakala wanne waliobobea hushirikiana kuandika makala za Zava Retail DIY kwa kutumia modeli ya ndani.

Hii ndiyo **zoezi la kuhitimisha** la warsha. Linajumuisha kila kitu ulichojifunza - ujumuishaji wa SDK (Sehemu ya 3), urejeshaji kutoka kwa data ya ndani (Sehemu ya 4), haiba za mawakala (Sehemu ya 5), na upangaji wa mawakala wengi (Sehemu ya 6) - katika programu kamili inayopatikana kwa **Python**, **JavaScript**, na **C#**.

---

## Mambo Utakayochunguza

| Dhana | Mahali katika Zava Writer |
|---------|----------------------------|
| Maandalizi ya modeli | Usanidi wa pamoja huchagua, kupakua na kupakia modeli ya ndani |
| Urejeshaji wa mtindo wa RAG | Wakala wa bidhaa hutafuta katika katalogi ya ndani |
| Utaalamu wa Mawakala | Mawakala 4 wenye vidokezo tofauti vya mfumo |
| Matokeo ya mtiririko | Writer hutoa tokeni kwa wakati halisi |
| Makabidhiano yaliyopangwa | Researcher → JSON, Editor → uamuzi wa JSON |
| Mizunguko ya maoni | Editor anaweza kuomba marekebisho yasiyozidi mawili |

---

## Muundo

Zava Creative Writer hutumia **mchakato wa hatua kwa hatua wenye maoni yanayoongozwa na mkaguzi**. Utekelezaji katika lugha zote tatu hufuata muundo uleule:

![Muundo wa Zava Creative Writer](../../../translated_images/sw/part7-zava-architecture.6abd0d700b667bf6.webp)

### Mawakala Wanne

| Wakala | Ingizo | Matokeo | Lengo |
|-------|-------|--------|---------|
| **Researcher** | Mada + maoni ya hiari | `{"web": [{url, name, description}, ...]}` | Hukusanya utafiti wa usuli kupitia LLM |
| **Utafutaji wa Bidhaa** | Mfuatano wa muktadha wa bidhaa | Orodha ya bidhaa zinazolingana | Hoja za utafutaji zilizozalishwa na LLM + utafutaji wa maneno muhimu katika katalogi ya ndani |
| **Writer** | Utafiti + bidhaa + kazi + maoni | Maandishi ya makala yanayotiririshwa (iliyogawanywa kwenye `---`) | Huandika makala ya ubora wa jarida kwa wakati halisi |
| **Editor** | Makala + maoni binafsi ya writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Hukagua ubora, huanzisha jaribio jipya inapohitajika |

### Mtiririko wa Mchakato

1. **Researcher** hupokea mada na kutoa madokezo ya utafiti yaliyopangwa (JSON)
2. **Utafutaji wa Bidhaa** hutafuta kwenye katalogi ya bidhaa za ndani kwa kutumia maneno ya utafutaji yaliyotolewa na LLM
3. **Writer** huchanganya utafiti + bidhaa + kazi na kuwa makala inayotiririshwa, kisha huongeza maoni binafsi baada ya `---` kitenganishi
4. **Editor** hukagua makala na kurudisha uamuzi wa JSON:
   - `"accept"` → mchakato hukamilika
   - `"revise"` → maoni hutumwa tena kwa Researcher na Writer (majaribio mapya yasiyozidi 2)

> **Muhimu:** Researcher huzalisha madokezo kwa kutumia modeli; hatafuti kwenye wavuti wala kuthibitisha vyanzo. Kagua ukweli wote na marejeo kabla ya kutumia makala. Uamuzi wa Editor pia huzalishwa na modeli na hauhakikishi ubora.

Ikiwa Editor atarudisha JSON batili au uamuzi usiotambulika, mchakato huripoti hitilafu badala ya kukubali makala.

---

## Masharti ya Awali

- Kamilisha [Sehemu ya 6: Mitiririko ya Kazi ya Mawakala Wengi](part6-multi-agent-workflows.md)
- Kifaa kinachotumika na nafasi ya kutosha kwenye diski kwa ajili ya `phi-3.5-mini` modeli, ambayo sampuli hupakua ikihitajika
- Python 3.11–3.14 kwa huduma ya Python; Node.js 22 au toleo la baadaye kwa JavaScript; au .NET 10 SDK kwa C##

---

## Mazoezi

### Zoezi la 1 - Endesha Zava Creative Writer

Chagua lugha yako na uendeshe programu:

<details>
<summary><strong>🐍 Python - Huduma ya Wavuti ya FastAPI</strong></summary>

Toleo la Python huendeshwa kama **huduma ya wavuti** yenye API ya REST. Ni mfano wa warsha, si mfumo wa nyuma ulioimarishwa kwa matumizi ya uzalishaji.

**Usanidi (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Usanidi (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Endesha:**
```bash
uvicorn main:app --reload
```

**Ijaribu kutoka kwenye terminal nyingine (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Ijaribu kutoka kwenye terminal nyingine (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Kiolesura hutangaza `text/event-stream` lakini hutoa JSON iliyotenganishwa kwa mistari mipya badala ya Server-Sent Events. PowerShell inaweza kuhifadhi majibu kabla ya kuyaonyesha. Marekebisho ya Editor na rekodi za tathmini ya mwisho huonekana kila moja kwenye mstari wake wa JSON.

</details>

<details>
<summary><strong>📦 JavaScript - CLI ya Node.js</strong></summary>

Toleo la JavaScript huendeshwa kama **programu ya CLI**, inayoonyesha maendeleo ya mawakala na makala moja kwa moja kwenye koni.

**Usanidi:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Endesha:**
```bash
node main.mjs
```

Utaona:
1. Hali ya upakuaji na upakiaji wa modeli ya Foundry Local
2. Kila wakala akitekelezwa kwa mfuatano pamoja na ujumbe wa hali
3. Makala ikitiririshwa kwenye koni kwa wakati halisi
4. uamuzi wa kukubali/au kurekebisha wa Editor

</details>

<details>
<summary><strong>💜 C# - Programu ya Koni ya .NET</strong></summary>

Toleo la C# huendeshwa kama programu ya koni ya **.NET** yenye mchakato na matokeo ya mtiririko yaleyale.

**Usanidi:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Endesha:**
```bash
dotnet run
```

Muundo uleule wa matokeo kama toleo la JavaScript - ujumbe wa hali ya mawakala, makala inayotiririshwa na uamuzi wa Editor.

</details>

---

### Zoezi la 2 - Chunguza Muundo wa Msimbo

Utekelezaji katika kila lugha una vipengele vilevile vya kimantiki. Linganisha miundo:

**Python** (`src/api/`):
| Faili | Lengo |
|------|---------|
| `foundry_config.py` | Kidhibiti cha pamoja cha Foundry Local, modeli na mteja |
| `orchestrator.py` | Uratibu wa mchakato wenye mzunguko wa maoni |
| `main.py` | Miisho ya FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Utafiti unaotegemea LLM wenye matokeo ya JSON |
| `agents/product/product.py` | Hoja za utafutaji zilizozalishwa na LLM + utafutaji wa maneno muhimu |
| `agents/writer/writer.py` | Uzalishaji wa makala kwa mtiririko |
| `agents/editor/editor.py` | Uamuzi wa kukubali/au kurekebisha unaotumia JSON |

**JavaScript** (`src/javascript/`):
| Faili | Lengo |
|------|---------|
| `foundryConfig.mjs` | Usanidi wa pamoja wa Foundry Local na hali ya upakuaji |
| `main.mjs` | Kiratibu + sehemu ya kuingilia ya CLI |
| `researcher.mjs` | Wakala wa utafiti unaotegemea LLM |
| `product.mjs` | Uzalishaji wa hoja za LLM + utafutaji wa maneno muhimu |
| `writer.mjs` | Uzalishaji wa makala kwa mtiririko (generator isiyosawazishwa) |
| `editor.mjs` | Uamuzi wa kukubali wa JSON/au kurekebisha |
| `products.mjs` | Data ya katalogi ya bidhaa |

**C#** (`src/csharp/`):
| Faili | Lengo |
|------|---------|
| `Program.cs` | Mchakato kamili: upakiaji wa modeli, mawakala, kiratibu, mzunguko wa maoni |
| `ZavaCreativeWriter.csproj` | Mradi wa .NET 10 wenye vifurushi vya Foundry Local + OpenAI |

> **Dokezo la usanifu:** Python hutenganisha kila wakala katika faili yake/saraka (inafaa kwa timu kubwa). JavaScript hutumia moduli moja kwa kila wakala (inafaa kwa miradi ya ukubwa wa kati). C# huweka kila kitu katika faili moja na kutumia vitendaji vya ndani (inafaa kwa mifano inayojitosheleza). Katika uzalishaji, chagua muundo unaolingana na desturi za timu yako.

---

### Zoezi la 3 - Fuatilia Usanidi wa Pamoja

Kila wakala katika mchakato hutumia mteja mmoja wa modeli ya Foundry Local. Chunguza jinsi hili linavyosanidiwa katika kila lugha:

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

Dondoo hili linaonyesha jinsi jina la utani linavyogeuka kuwa modeli iliyopakiwa na mteja wa ndani wa HTTP. Mawakala wote huingiza `client` na `model_id`; faili kamili pia hushughulikia usanidi ulioshindwa na hufunga mteja, huduma, modeli na kidhibiti wakati wa kuzima.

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

Dondoo hili huanzisha huduma na kuandaa modeli kabla ya kuunda mteja. Mawakala wote huingiza `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - mwanzo wa Program.cs</strong></summary>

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

Vitendaji vya mawakala hutumia `chatClient` ya pamoja katika faili hilohilo. Sampuli kamili pia hutambua watoa huduma za utekelezaji, ambao ni vipengele vya wakati wa utekelezaji vinavyoweza kuwezesha kuongeza kasi kwa kutumia maunzi.

</details>

> **Mwelekeo Muhimu:** Chagua modeli, ipakue ikihitajika, kisha ipakie kabla ya kutuma maombi. Sampuli ya Python huanzisha huduma yake ya wavuti baada ya kupakia modeli; sampuli za JavaScript na C# huanzisha huduma zao kwanza. Kila moja hutumia URL ya huduma iliyokabidhiwa kwa nguvu.

---

### Zoezi la 4 - Elewa Mzunguko wa Maoni

Mzunguko wa maoni ndio unaoufanya mchakato huu uwe "mahiri" - Editor anaweza kurudisha kazi ili irekebishwe. Fuatilia mantiki:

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

**Maswali ya kuzingatia:**
- Kwa nini kikomo cha majaribio mapya kimewekwa kuwa 2? Nini kitatokea ukikiongeza?
- Kwa nini Researcher hupokea `researchFeedback` lakini Writer hupokea `editorFeedback`?
- Nini kitatokea ikiwa Editor atasema "rekebisha" kila mara?

---

### Zoezi la 5 - Rekebisha Wakala

Jaribu kubadilisha tabia ya wakala mmoja na uangalie jinsi inavyoathiri mchakato:

| Marekebisho | Cha kubadilisha |
|-------------|----------------|
| **Editor mkali zaidi** | Badilisha kidokezo cha mfumo cha Editor ili kila mara aombe angalau marekebisho moja |
| **Makala ndefu zaidi** | Badilisha kidokezo cha Writer kutoka "maneno 800-1000" hadi "maneno 1500-2000" |
| **Bidhaa tofauti** | Ongeza au rekebisha bidhaa katika katalogi ya bidhaa |
| **Mada mpya ya utafiti** | Badilisha chaguomsingi `researchContext` kuwa mada tofauti |
| **Researcher anayetoa JSON pekee** | Fanya Researcher arudishe vipengee 10 badala ya 3-5 |

> **Kidokezo:** Kwa kuwa lugha zote tatu hutekeleza usanifu uleule, unaweza kufanya marekebisho yale yale katika lugha unayoimudu zaidi.

---

### Zoezi la 6 - Ongeza Wakala wa Tano

Panua mchakato kwa kuongeza wakala mpya. Baadhi ya mawazo:

| Wakala | Mahali katika mchakato | Lengo |
|-------|-------------------|---------|
| **Mkaguzi wa Ukweli** | Baada ya Writer, kabla ya Editor | Thibitisha madai kwa kutumia data ya utafiti |
| **Kiboresha SEO** | Baada ya Editor kukubali | Ongeza maelezo ya meta, maneno muhimu na slug |
| **Mchoraji** | Baada ya Editor kukubali | Tengeneza vidokezo vya picha za makala |
| **Mtafsiri** | Baada ya Editor kukubali | Tafsiri makala katika lugha nyingine |

**Hatua:**
1. Andika kidokezo cha mfumo cha wakala
2. Unda kitendaji cha wakala (kinacholingana na muundo uliopo katika lugha yako)
3. Kiweke kwenye kiratibu mahali panapofaa
4. Sasisha/kumbukumbu za matokeo ili zionyeshe mchango wa wakala mpya

---

## Jinsi Foundry Local na Mawakala Wanavyofanya Kazi Pamoja

Programu hii hutumia miito ya kawaida ya chat na vidokezo mahususi kuunda mawakala waliobobea. Upangaji huratibiwa ndani ya programu, hautolewi na mfumo wa mawakala:

| Tabaka | Kipengele | Jukumu |
|-------|-----------|------|
| **Mazingira ya utekelezaji** | Foundry Local | Hupakua, hudhibiti na kutoa modeli ndani ya kifaa |
| **Mteja** | OpenAI SDK | Hutuma ukamilishaji wa chat kwenye kiolesura cha ndani |
| **Wakala** | Kidokezo cha mfumo + mwito wa chat | tabia maalum kupitia maagizo mahususi |
| **Kiratibu** | Mratibu wa mchakato | Hudhibiti mtiririko wa data, mpangilio na mizunguko ya maoni |

Jambo kuu la kuelewa: mawazo yale yale mapana ya uratibu yanaweza kutumiwa na kiolesura cha ndani. Uwezo wa modeli, ubora wa matokeo na API zinazotumika vinaweza kutofautiana na huduma ya wingu. Kwa mbinu tofauti inayotumia mfumo wa mawakala, tazama [Foundry Local pamoja na Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Mambo Muhimu ya Kukumbuka

| Dhana | Ulichojifunza |
|---------|-----------------|
| Usanifu wa programu | Jinsi ya kupanga mfano wa mawakala wengi wenye usanidi wa pamoja na mawakala tofauti |
| Maandalizi ya modeli | Jinsi ya kuchagua, kuweka akiba, kupakia na kuunganisha kwenye modeli |
| Utaalamu wa Mawakala | Kila mmoja wa mawakala 4 ana maagizo mahususi na umbizo maalum la matokeo |
| Uzalishaji wa mtiririko | Writer hutoa tokeni kwa wakati halisi, hivyo kuwezesha violesura vinavyojibu haraka |
| Mizunguko ya maoni | Jaribio jipya linaloanzishwa na Editor linaweza kuomba marekebisho, lakini matokeo bado yanahitaji kukaguliwa |
| Miundo ya lugha mbalimbali | Muundo uleule hufanya kazi katika Python, JavaScript na C# |
| API ya ndani | Foundry Local hutoa kiolesura kinachooana na OpenAI kwa uelekezaji wa modeli ndani ya kifaa |

---

## Hatua Inayofuata

Endelea hadi [Sehemu ya 8: Uendelezaji Unaoongozwa na Tathmini](part8-evaluation-led-development.md) ili kujenga mfumo wa tathmini wa kimfumo kwa mawakala wako, kwa kutumia seti za data za marejeo, ukaguzi unaotegemea kanuni na ukadiriaji wa LLM kama mwamuzi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->