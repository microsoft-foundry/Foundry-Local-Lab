![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagi 7: Zava Creative Writer - Panghuling Aplikasyon

> **Layunin:** Siyasatin ang isang multi-agent na application kung saan nagtutulungan ang apat na espesyalisadong agent sa pagsulat ng mga artikulo para sa Zava Retail DIY gamit ang lokal na modelo.

Ito ang **panghuling lab** ng workshop. Pinagsasama nito ang lahat ng natutuhan mo - integrasyon ng SDK (Bahagi 3), pagkuha mula sa lokal na data (Bahagi 4), mga persona ng agent (Bahagi 5), at orkestrasyon ng maraming agent (Bahagi 6) - sa isang kumpletong application na magagamit sa **Python**, **JavaScript**, at **C#**.

---

## Mga Tatalakayin Mo

| Konsepto | Bahagi ng Zava Writer |
|---------|----------------------------|
| Paghahanda ng modelo | Pumipili, nagda-download, at naglo-load ng lokal na modelo ang nakabahaging configuration |
| Pagkuha ng impormasyong tulad ng RAG | Naghahanap ang product agent sa lokal na katalogo |
| Pagpapakadalubhasa ng Agent | 4 na agent na may natatanging system prompt |
| Pag-stream ng output | Naglalabas ng mga token ang Writer nang real time |
| Pagpasa ng nakaayos na data | Researcher → JSON, Editor → desisyong JSON |
| Mga feedback loop | Maaaring humiling ang Editor ng hanggang dalawang rebisyon |

---

## Arkitektura

Gumagamit ang Zava Creative Writer ng **sunod-sunod na pipeline na may feedback na hinihimok ng evaluator**. Sinusunod ng mga implementasyon sa tatlong wika ang iisang arkitektura:

![Arkitektura ng Zava Creative Writer](../../../translated_images/tl/part7-zava-architecture.6abd0d700b667bf6.webp)

### Ang Apat na Agent

| Agent | Input | Output | Layunin |
|-------|-------|--------|---------|
| **Researcher** | Paksa + opsyonal na feedback | `{"web": [{url, name, description}, ...]}` | Nangalap ng pananaliksik sa background gamit ang LLM |
| **Product Search** | String ng konteksto ng produkto | Listahan ng mga katugmang produkto | Mga query na binuo ng LLM + paghahanap ayon sa keyword sa lokal na katalogo |
| **Writer** | Pananaliksik + mga produkto + takdang-aralin + feedback | Na-stream na teksto ng artikulo (hinahati sa `---`) | Nagsusulat ng artikulong pangmagasin na de-kalidad nang real time |
| **Editor** | Artikulo + sariling feedback ng Writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Sinusuri ang kalidad at nagsisimula ng muling pagsubok kung kinakailangan |

### Daloy ng Pipeline

1. **Researcher** tumatanggap ng paksa at gumagawa ng nakaayos na mga tala sa pananaliksik (JSON)
2. **Product Search** nagtatanong sa lokal na katalogo ng produkto gamit ang mga termino sa paghahanap na binuo ng LLM
3. **Writer** pinagsasama ang pananaliksik + mga produkto + takdang-aralin bilang artikulong ini-stream, at idinadagdag ang sariling feedback pagkatapos ng `---` separator
4. **Editor** sinusuri ang artikulo at nagbabalik ng hatol na JSON:
   - `"accept"` → kumukumpleto ang pipeline
   - `"revise"` → ibinabalik ang feedback sa Researcher at Writer (pinakamarami: 2 muling pagsubok)

> **Mahalaga:** Gumagawa ng mga tala ang researcher gamit ang modelo; hindi ito naghahanap sa web o nagbeberipika ng mga source. Suriin ang lahat ng katotohanan at pagsipi bago gamitin ang artikulo. Binuo rin ng modelo ang hatol ng editor at hindi nito ginagarantiyahan ang kalidad.

Kung magbalik ang editor ng di-wastong JSON o hindi kinikilalang desisyon, mag-uulat ng error ang pipeline sa halip na ituring na tinanggap ang artikulo.

---

## Mga Kinakailangan

- Kumpletuhin ang [Bahagi 6: Mga Workflow na Multi-Agent](part6-multi-agent-workflows.md)
- Isang suportadong device at sapat na espasyo sa disk para sa `phi-3.5-mini` modelo, na dina-download ng mga sample kung kinakailangan
- Python 3.11–3.14 para sa Python service; Node.js 22 o mas bago para sa JavaScript; o .NET 10 SDK para sa C#

---

## Mga Ehersisyo

### Ehersisyo 1 - Patakbuhin ang Zava Creative Writer

Piliin ang wika mo at patakbuhin ang application:

<details>
<summary><strong>🐍 Python - FastAPI Web Service</strong></summary>

Tumatakbo ang Python na bersyon bilang lokal na **web service** na may REST API. Halimbawa ito para sa workshop, hindi isang backend na pinatibay para sa produksyon.

**Pag-setup (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Pag-setup (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Patakbuhin:**
```bash
uvicorn main:app --reload
```

**Subukan ito mula sa ibang terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Subukan ito mula sa ibang terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Idinedeklara ng endpoint ang `text/event-stream` ngunit naglalabas ito ng JSON na pinaghihiwalay ng mga bagong linya sa halip na Server-Sent Events. Maaaring i-buffer ng PowerShell ang tugon. Lumilitaw ang mga rebisyon ng Editor at ang pinal na tala ng pagsusuri sa magkakahiwalay na linya ng JSON.

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

Tumatakbo ang JavaScript na bersyon bilang **CLI application**, na direktang nagpi-print ng progreso ng mga agent at ng artikulo sa console.

**Pag-setup:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Patakbuhin:**
```bash
node main.mjs
```

Makikita mo ang:
1. Katayuan ng pag-download at paglo-load ng modelo ng Foundry Local
2. Sunod-sunod na pagpapatakbo ng bawat agent na may mga mensahe ng katayuan
3. Pag-stream ng artikulo sa console nang real time
4. desisyong tanggapin/o rebisahin ng editor

</details>

<details>
<summary><strong>💜 C# - .NET Console App</strong></summary>

Ang bersyon ng C# ay tumatakbo bilang isang **.NET console application** na may kaparehong pipeline at streaming output.

**Pag-setup:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Patakbuhin:**
```bash
dotnet run
```

Kapareho ng pattern ng output sa JavaScript na bersyon - mga mensahe ng katayuan ng agent, na-stream na artikulo, at hatol ng editor.

</details>

---

### Ehersisyo 2 - Suriin ang Istruktura ng Code

Magkakapareho ang mga lohikal na bahagi ng implementasyon sa bawat wika. Paghambingin ang mga istruktura:

**Python** (`src/api/`):
| File | Layunin |
|------|---------|
| `foundry_config.py` | Pinagsasaluhang Foundry Local manager, modelo, at client |
| `orchestrator.py` | Koordinasyon ng pipeline na may feedback loop |
| `main.py` | Mga FastAPI endpoint (`POST /api/article`) |
| `agents/researcher/researcher.py` | Pananaliksik na batay sa LLM na may JSON output |
| `agents/product/product.py` | Mga query na binuo ng LLM + paghahanap ayon sa keyword |
| `agents/writer/writer.py` | Pagbuo ng artikulo sa pamamagitan ng streaming |
| `agents/editor/editor.py` | Desisyong JSON na tanggapin/o rebisahin |

**JavaScript** (`src/javascript/`):
| File | Layunin |
|------|---------|
| `foundryConfig.mjs` | Pinagsasaluhang configuration at katayuan ng pag-download ng Foundry Local |
| `main.mjs` | Orchestrator + entry point ng CLI |
| `researcher.mjs` | Research agent na batay sa LLM |
| `product.mjs` | Pagbuo ng query gamit ang LLM + paghahanap ayon sa keyword |
| `writer.mjs` | Pagbuo ng artikulo sa pamamagitan ng streaming (async generator) |
| `editor.mjs` | JSON na pagtanggap/o rebisyon |
| `products.mjs` | Data ng katalogo ng produkto |

**C#** (`src/csharp/`):
| File | Layunin |
|------|---------|
| `Program.cs` | Kumpletong pipeline: paglo-load ng modelo, mga agent, orchestrator, feedback loop |
| `ZavaCreativeWriter.csproj` | Proyektong .NET 10 na may mga package ng Foundry Local + OpenAI |

> **Tala sa disenyo:** Inihihiwalay ng Python ang bawat agent sa sarili nitong file/direktoryo (mainam para sa malalaking team). Gumagamit ang JavaScript ng isang module bawat agent (mainam para sa katamtamang laki ng mga proyekto). Pinananatili ng C# ang lahat sa iisang file gamit ang mga lokal na function (mainam para sa mga halimbawang magkakabukod). Sa produksyon, piliin ang pattern na angkop sa mga kumbensiyon ng team mo.

---

### Ehersisyo 3 - Sundan ang Nakabahaging Configuration

Iisang client ng modelo ng Foundry Local ang ginagamit ng bawat agent sa pipeline. Suriin kung paano ito ise-setup sa bawat wika:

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

Ipinapakita ng siping ito kung paano nagiging na-load na modelo at lokal na HTTP client ang alias. Ini-import ng lahat ng agent ang `client` at `model_id`; inaasikaso rin ng buong file ang mga bigong pag-setup at isinasara nito ang client, service, modelo, at manager sa oras ng pag-shutdown.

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

Sinisimulan ng siping ito ang service at inihahanda ang modelo bago buuin ang client. Ini-import ng lahat ng agent ang `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - unang bahagi ng Program.cs</strong></summary>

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

Ginagamit ng mga function ng agent ang nakabahaging `chatClient` sa iisang file. Tinutuklas din ng kumpletong sample ang mga execution provider, na mga bahagi sa runtime na maaaring magpaandar ng hardware acceleration.

</details>

> **Pangunahing pattern:** Pumili ng modelo, i-download ito kung kinakailangan, at i-load bago magpadala ng mga kahilingan. Sinisimulan ng Python sample ang web service pagkatapos mag-load; una naman itong sinisimulan ng mga JavaScript at C# sample. Ginagamit ng bawat isa ang URL ng service na itinalaga nang dinamiko.

---

### Ehersisyo 4 - Unawain ang Feedback Loop

Ang feedback loop ang nagpapatalino sa pipeline na ito - maaaring ibalik ng Editor ang gawa para rebisahin. Sundan ang lohika:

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

**Mga Tanong na Dapat Pag-isipan:**
- Bakit nakatakda sa 2 ang limitasyon sa muling pagsubok? Ano ang mangyayari kung dagdagan mo ito?
- Bakit tumatanggap ang researcher ng `researchFeedback` samantalang tumatanggap ang writer ng `editorFeedback`?
- Ano ang mangyayari kung palaging nagsasabing "rebisahin" ang editor?

---

### Ehersisyo 5 - Baguhin ang Isang Agent

Subukang baguhin ang gawi ng isang agent at obserbahan kung paano nito naaapektuhan ang pipeline:

| Pagbabago | Ano ang babaguhin |
|-------------|----------------|
| **Mas mahigpit na editor** | Baguhin ang system prompt ng editor para palagi itong humiling ng kahit isang rebisyon |
| **Mas mahahabang artikulo** | Palitan ang prompt ng writer mula sa "800-1000 salita" tungo sa "1500-2000 salita" |
| **Iba't ibang produkto** | Magdagdag o magbago ng mga produkto sa katalogo ng produkto |
| **Bagong paksa ng pananaliksik** | Palitan ang default na `researchContext` ng ibang paksa |
| **Researcher na JSON lang ang output** | Ibalik sa researcher ang 10 item sa halip na 3-5 |

> **Tip:** Dahil iisa ang arkitekturang ipinapatupad ng tatlong wika, maaari mong gawin ang parehong pagbabago sa wikang pinakakomportable kang gamitin.

---

### Ehersisyo 6 - Magdagdag ng Ikalimang Agent

Palawakin ang pipeline sa pamamagitan ng bagong agent. Narito ang ilang ideya:

| Agent | Bahagi sa pipeline | Layunin |
|-------|-------------------|---------|
| **Fact-Checker** | Pagkatapos ng Writer, bago ang Editor | Beripikahin ang mga pahayag batay sa data ng pananaliksik |
| **SEO Optimiser** | Pagkatapos tanggapin ng Editor | Magdagdag ng meta description, mga keyword, at slug |
| **Illustrator** | Pagkatapos tanggapin ng Editor | Bumuo ng mga prompt para sa larawan ng artikulo |
| **Translator** | Pagkatapos tanggapin ng Editor | Isalin ang artikulo sa ibang wika |

**Mga Hakbang:**
1. Isulat ang system prompt ng agent
2. Gumawa ng function ng agent (na sumusunod sa umiiral na pattern sa wika mo)
3. Ipasok ito sa orchestrator sa tamang bahagi
4. I-update ang pag-log ng/output para ipakita ang ambag ng bagong agent

---

## Paano Nagtutulungan ang Foundry Local at ang mga Agent

Gumagamit ang application na ito ng karaniwang mga chat call at nakatuong prompt upang lumikha ng mga espesyalisadong agent. Isinusulat ang orkestrasyon sa application; hindi ito ibinibigay ng isang agent framework:

| Layer | Bahagi | Gampanin |
|-------|-----------|------|
| **Runtime** | Foundry Local | Nagda-download, namamahala, at lokal na naghahatid ng modelo |
| **Client** | OpenAI SDK | Nagpapadala ng mga pagkumpleto ng chat sa lokal na endpoint |
| **Agent** | System prompt + chat call | espesyalisadong gawi sa pamamagitan ng nakatuong mga tagubilin |
| **Orchestrator** | Tagapag-ugnay ng pipeline | Namamahala sa daloy ng data, pagkakasunod-sunod, at mga feedback loop |

Ang mahalagang punto: magagamit ang parehong malawakang ideya ng orkestrasyon sa isang lokal na endpoint. Maaaring magkaiba sa cloud service ang mga kakayahan ng modelo, kalidad ng output, at mga suportadong API. Para sa hiwalay na paraang nakabatay sa framework, tingnan ang [Foundry Local kasama ang Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Mahahalagang Punto

| Konsepto | Mga Natutuhan Mo |
|---------|-----------------|
| Arkitektura ng application | Paano buuin ang isang halimbawang multi-agent na may nakabahaging configuration at magkakahiwalay na agent |
| Paghahanda ng modelo | Paano pumili, mag-cache, mag-load, at kumonekta sa isang modelo |
| Pagpapakadalubhasa ng Agent | May nakatuong mga tagubilin at partikular na format ng output ang bawat isa sa 4 na agent |
| Pagbuo sa pamamagitan ng streaming | Naglalabas ang Writer ng mga token nang real time, kaya tumutugon agad ang mga UI |
| Mga feedback loop | Maaaring humiling ng mga rebisyon ang muling pagsubok na pinamamahalaan ng Editor, ngunit kailangan pa ring suriin ang output |
| Mga pattern sa iba't ibang wika | Gumagana ang iisang arkitektura sa Python, JavaScript, at C# |
| Lokal na API | Nagbibigay ang Foundry Local ng endpoint na katugma ng OpenAI para sa lokal na inference |

---

## Susunod na Hakbang

Magpatuloy sa [Bahagi 8: Pagbuo na Pinangungunahan ng Pagsusuri](part8-evaluation-led-development.md) upang bumuo ng sistematikong framework ng pagsusuri para sa mga agent mo gamit ang mga golden dataset, mga pagsusuring batay sa panuntunan, at pagmamarka ng LLM bilang hukom.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->