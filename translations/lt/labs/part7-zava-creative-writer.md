![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 7 dalis: „Zava Creative Writer“ – baigiamasis projektas

> **Tikslas:** Susipažinkite su kelių agentų programa, kurioje keturi specializuoti agentai bendradarbiauja rengdami „Zava Retail DIY“ straipsnius, naudodami vietinį modelį.

Tai yra **baigiamoji praktinė užduotis** šiose dirbtuvėse. Joje sujungiama visa tai, ko išmokote: SDK integravimas (3 dalis), duomenų gavimas iš vietinių duomenų (4 dalis), agentų vaidmenys (5 dalis)ir kelių agentų orkestravimas (6 dalis) į visą programą, kurią galima naudoti su **Python**, **JavaScript**, ir **C#**.

---

## Ką išnagrinėsite

| Sąvoka | Kur naudojama „Zava Writer“ programoje |
|---------|----------------------------|
| Modelio paruošimas | Bendroje konfigūracijoje pasirenkamas, atsisiunčiamas ir įkeliamas vietinis modelis |
| RAG tipo informacijos paieška | Produktų agentas ieško vietiniame kataloge |
| Agentų specializacija | 4 agentai su skirtingais sistemos raginimais |
| Srautinis išvesties generavimas | Rašytojas realiuoju laiku pateikia žetonus |
| Struktūruotas rezultatų perdavimas | Tyrėjas → JSON, redaktorius → JSON sprendimas |
| Grįžtamojo ryšio ciklai | Redaktorius gali paprašyti iki dviejų pataisymų |

---

## Architektūra

„Zava Creative Writer“ naudoja **nuoseklią konvejerio grandinę su vertintojo valdomu grįžtamuoju ryšiu**. Visos trys kalbų realizacijos naudoja tą pačią architektūrą:

![„Zava Creative Writer“ architektūra](../../../translated_images/lt/part7-zava-architecture.6abd0d700b667bf6.webp)

### Keturi agentai

| Agentas | Įvestis | Išvestis | Paskirtis |
|-------|-------|--------|---------|
| **Tyrėjas** | Tema + pasirenkamas grįžtamasis ryšys | `{"web": [{url, name, description}, ...]}` | Naudodamas LLM surenka pagrindinę informaciją |
| **Produktų paieška** | Produktų konteksto eilutė | Atitinkančių produktų sąrašas | LLM sugeneruotos užklausos + paieška pagal raktažodžius vietiniame kataloge |
| **Rašytojas** | Tyrimo medžiaga + produktai + užduotis + grįžtamasis ryšys | Srautu perduodamas straipsnio tekstas (padalytas ties `---`) | Realiuoju laiku rengia žurnalo lygio straipsnį |
| **Redaktorius** | Straipsnis + rašytojo savęs vertinimas | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Įvertina kokybę ir, jei reikia, inicijuoja pakartotinį bandymą |

### Konvejerio eiga

1. **Tyrėjas** gauna temą ir parengia struktūruotas tyrimo pastabas (JSON)
2. **Produktų paieška** ieško vietiniame produktų kataloge pagal LLM sugeneruotus paieškos terminus
3. **Rašytojas** sujungia tyrimo medžiagą + produktus + užduotį į srautu perduodamą straipsnį, o po `---` skyriklio
4. **Redaktorius** įvertina straipsnį ir grąžina JSON formatu pateiktą sprendimą:
   - `"accept"` → konvejerio vykdymas baigiamas
   - `"revise"` → grįžtamasis ryšys siunčiamas tyrėjui ir rašytojui (daugiausia 2 pakartotiniai bandymai)

> **Svarbu:** Tyrėjas generuoja pastabas naudodamas modelį; jis neieško žiniatinklyje ir netikrina šaltinių. Prieš naudodami straipsnį patikrinkite visus faktus ir citatas. Redaktoriaus sprendimą taip pat sugeneruoja modelis, todėl jis negarantuoja kokybės.

Jei redaktorius grąžina netinkamą JSON arba neatpažįstamą sprendimą, konvejeris praneša apie klaidą, o ne laiko straipsnį priimtu.

---

## Būtinosios sąlygos

- Užbaikite [6 dalį: kelių agentų darbo eigos](part6-multi-agent-workflows.md)
- Palaikomas įrenginys ir pakankamai vietos diske `phi-3.5-mini` modeliui, kurį pavyzdžiai prireikus atsisiunčia
- Python 3.11–3.14 Python paslaugai; Node.js 22 arba naujesnė versija JavaScript; arba .NET 10 SDK C#

---

## Praktinės užduotys

### 1 praktinė užduotis – paleiskite „Zava Creative Writer“

Pasirinkite kalbą ir paleiskite programą:

<details>
<summary><strong>🐍 Python – FastAPI žiniatinklio paslauga</strong></summary>

Python versija veikia kaip vietinė **žiniatinklio paslauga** su REST API. Tai dirbtuvių pavyzdys, o ne gamybinėms sistemoms pritaikyta patikima sąsajos dalis.

**Sąranka (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Sąranka (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Paleidimas:**
```bash
uvicorn main:app --reload
```

**Išbandykite kitame terminale (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Išbandykite kitame terminale (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Galinis punktas deklaruoja `text/event-stream` tačiau pateikia nauja eilute atskirtą JSON, o ne Server-Sent Events. „PowerShell“ gali buferizuoti atsakymą. Redaktoriaus pataisymai ir galutinio vertinimo įrašai pateikiami atskirose JSON eilutėse.

</details>

<details>
<summary><strong>📦 JavaScript – Node.js CLI</strong></summary>

JavaScript versija veikia kaip **CLI programa**, kuri tiesiogiai konsolėje rodo agentų eigą ir straipsnį.

**Sąranka:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Paleidimas:**
```bash
node main.mjs
```

Matysite:
1. „Foundry Local“ modelio atsisiuntimo ir įkėlimo būseną
2. Nuosekliai veikiančius agentus ir būsenos pranešimus
3. Straipsnį, srautu realiuoju laiku pateikiamą konsolėje
4. Redaktoriaus sprendimą priimti/arba taisyti

</details>

<details>
<summary><strong>💜 C# – .NET konsolės programa</strong></summary>

C# versija veikia kaip **..NET konsolės programa** su ta pačia konvejerio eiga ir srautine išvestimi.

**Sąranka:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Paleidimas:**
```bash
dotnet run
```

Toks pat išvesties formatas kaip JavaScript versijoje: agentų būsenos pranešimai, srautu pateikiamas straipsnis ir redaktoriaus sprendimas.

</details>

---

### 2 praktinė užduotis – išnagrinėkite kodo struktūrą

Kiekvienos kalbos realizacijoje yra tie patys loginiai komponentai. Palyginkite struktūras:

**Python** (`src/api/`):
| Failas | Paskirtis |
|------|---------|
| `foundry_config.py` | Bendras „Foundry Local“ valdiklis, modelis ir klientas |
| `orchestrator.py` | Konvejerio koordinavimas su grįžtamojo ryšio ciklu |
| `main.py` | FastAPI galiniai punktai (`POST /api/article`) |
| `agents/researcher/researcher.py` | LLM pagrįstas tyrimas su JSON išvestimi |
| `agents/product/product.py` | LLM sugeneruotos užklausos + paieška pagal raktažodžius |
| `agents/writer/writer.py` | Srautinis straipsnio generavimas |
| `agents/editor/editor.py` | JSON pagrįstas sprendimas priimti/arba taisyti |

**JavaScript** (`src/javascript/`):
| Failas | Paskirtis |
|------|---------|
| `foundryConfig.mjs` | Bendra „Foundry Local“ konfigūracija ir atsisiuntimo būsena |
| `main.mjs` | Orkestratorius + CLI įvesties taškas |
| `researcher.mjs` | LLM pagrįstas tyrėjo agentas |
| `product.mjs` | LLM užklausų generavimas + paieška pagal raktažodžius |
| `writer.mjs` | Srautinis straipsnio generavimas (asinchroninis generatorius) |
| `editor.mjs` | JSON sprendimas priimti/arba taisyti |
| `products.mjs` | Produktų katalogo duomenys |

**C#** (`src/csharp/`):
| Failas | Paskirtis |
|------|---------|
| `Program.cs` | Visas konvejeris: modelio įkėlimas, agentai, orkestratorius, grįžtamojo ryšio ciklas |
| `ZavaCreativeWriter.csproj` | .NET 10 projektas su „Foundry Local“ ir OpenAI paketais |

> **Projektavimo pastaba:** Python versijoje kiekvienas agentas yra atskirame faile/kataloge (tinka didesnėms komandoms). JavaScript versijoje kiekvienas agentas yra atskirame modulyje (tinka vidutinio dydžio projektams). C# viskas yra viename faile su vietinėmis funkcijomis (tinka savarankiškiems pavyzdžiams). Gamybinėje aplinkoje rinkitės jūsų komandos susitarimus atitinkantį šabloną.

---

### 3 praktinė užduotis – atsekite bendros konfigūracijos veikimą

Visi konvejerio agentai naudoja tą patį „Foundry Local“ modelio klientą. Išsiaiškinkite, kaip tai nustatoma kiekvienoje kalboje:

<details>
<summary><strong>🐍 Python – foundry_config.py</strong></summary>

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

Šioje ištraukoje parodyta, kaip pseudonimas tampa įkeltu modeliu ir vietiniu HTTP klientu. Visi agentai importuoja `client` ir `model_id`; visas failas taip pat apdoroja nesėkmingą sąranką ir išjungimo metu uždaro klientą, paslaugą, modelį bei valdiklį.

</details>

<details>
<summary><strong>📦 JavaScript – foundryConfig.mjs</strong></summary>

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

Ši ištrauka paleidžia paslaugą ir paruošia modelį prieš kuriant klientą. Visi agentai importuoja `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# – Program.cs pradžia</strong></summary>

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

Agentų funkcijos naudoja bendrą `chatClient` tame pačiame faile. Visas pavyzdys taip pat aptinka vykdymo teikėjus – tai vykdymo aplinkos komponentai, galintys įgalinti aparatinės įrangos spartinimą.

</details>

> **Pagrindinis šablonas:** Pasirinkite modelį, prireikus jį atsisiųskite ir įkelkite prieš siųsdami užklausas. Python pavyzdys paleidžia žiniatinklio paslaugą įkėlęs modelį; JavaScript ir C# pavyzdžiuose paslauga paleidžiama pirmiausia. Kiekviename naudojamas dinamiškai priskirtas paslaugos URL.

---

### 4 praktinė užduotis – supraskite grįžtamojo ryšio ciklą

Grįžtamojo ryšio ciklas suteikia šiam konvejeriui „išmanumo“ – redaktorius gali grąžinti darbą taisyti. Atsekite logiką:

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

**Klausimai apmąstymui:**
- Kodėl pakartojimų skaičius apribotas iki 2? Kas nutiktų jį padidinus?
- Kodėl tyrėjas gauna `researchFeedback` o rašytojas gauna `editorFeedback`?
- Kas nutiktų, jei redaktorius visada nurodytų „taisyti“?

---

### 5 praktinė užduotis – pakeiskite agentą

Pabandykite pakeisti vieno agento veikimą ir stebėkite, kaip tai paveiks konvejerį:

| Pakeitimas | Ką keisti |
|-------------|----------------|
| **Griežtesnis redaktorius** | Pakeiskite redaktoriaus sistemos raginimą taip, kad jis visada prašytų bent vieno pataisymo |
| **Ilgesni straipsniai** | Rašytojo raginime pakeiskite „800–1000 žodžių“ į „1500–2000 žodžių“ |
| **Kiti produktai** | Pridėkite produktų prie produktų katalogo arba juos pakeiskite |
| **Nauja tyrimo tema** | Pakeiskite numatytąją reikšmę `researchContext` kita tema |
| **Tyrėjas, pateikiantis tik JSON** | Nustatykite, kad tyrėjas grąžintų 10 elementų, o ne 3–5 |

> **Patarimas:** Kadangi visose trijose kalbose naudojama ta pati architektūra, tą patį pakeitimą galite atlikti pasirinkę jums patogiausią kalbą.

---

### 6 praktinė užduotis – pridėkite penktą agentą

Išplėskite konvejerį nauju agentu. Keletas idėjų:

| Agentas | Vieta konvejeryje | Paskirtis |
|-------|-------------------|---------|
| **Faktų tikrintojas** | Po rašytojo, prieš redaktorių | Patikrinti teiginius pagal tyrimo duomenis |
| **SEO optimizavimo agentas** | Redaktoriui priėmus straipsnį | Pridėti metaaprašą, raktažodžius ir trumpąjį URL |
| **Iliustratorius** | Redaktoriui priėmus straipsnį | Sugeneruoti straipsnio vaizdų raginimus |
| **Vertėjas** | Redaktoriui priėmus straipsnį | Išversti straipsnį į kitą kalbą |

**Veiksmai:**
1. Parašykite agento sistemos raginimą
2. Sukurkite agento funkciją (atitinkančią esamą jūsų kalbos šabloną)
3. Įterpkite ją į orkestratorių tinkamoje vietoje
4. Atnaujinkite išvesties/registravimą, kad būtų rodoma naujojo agento įtaka

---

## Kaip „Foundry Local“ ir agentai veikia kartu

Ši programa naudoja įprastus pokalbių iškvietimus ir tikslingus raginimus specializuotiems agentams kurti. Orkestravimas aprašytas pačioje programoje, o ne pateiktas agentų sistemos:

| Sluoksnis | Komponentas | Vaidmuo |
|-------|-----------|------|
| **Vykdymo aplinka** | Foundry Local | Atsisiunčia, valdo ir vietoje teikia modelį |
| **Klientas** | OpenAI SDK | Siunčia pokalbių užbaigimo užklausas į vietinį galinį punktą |
| **Agentas** | Sistemos raginimas + pokalbio iškvietimas | specializuotas veikimas, pasitelkiant tikslingas instrukcijas |
| **Orkestratorius** | Konvejerio koordinatorius | Valdo duomenų srautą, veiksmų seką ir grįžtamojo ryšio ciklus |

Svarbiausia įžvalga: tas pačias bendrąsias orkestravimo idėjas galima taikyti ir su vietiniu galiniu punktu. Modelio galimybės, išvesties kokybė ir palaikomos API gali skirtis nuo debesijos paslaugos. Apie kitą, sistema pagrįstą metodą skaitykite [„Foundry Local“ su „Microsoft Agent Framework“](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Svarbiausios išvados

| Sąvoka | Ką išmokote |
|---------|-----------------|
| Programos architektūra | Kaip struktūruoti kelių agentų pavyzdį naudojant bendrą konfigūraciją ir atskirus agentus |
| Modelio paruošimas | Kaip pasirinkti, išsaugoti talpykloje, įkelti modelį ir prie jo prisijungti |
| Agentų specializacija | Kiekvienas iš 4 agentų turi tikslingas instrukcijas ir konkretų išvesties formatą |
| Srautinis generavimas | Rašytojas realiuoju laiku pateikia žetonus, todėl naudotojo sąsajos gali greitai reaguoti |
| Grįžtamojo ryšio ciklai | Redaktoriaus inicijuotas pakartotinis bandymas gali pareikalauti pataisymų, tačiau išvestį vis tiek reikia peržiūrėti |
| Skirtingų kalbų šablonai | Ta pati architektūra veikia su Python, JavaScript ir C# |
| Vietinė API | „Foundry Local“ teikia su OpenAI suderinamą galinį punktą vietinei išvadai atlikti |

---

## Kitas žingsnis

Tęskite į [8 dalį: vertinimu grindžiamas kūrimas](part8-evaluation-led-development.md) ir sukurkite sistemingą agentų vertinimo sistemą, naudodami etaloninius duomenų rinkinius, taisyklėmis pagrįstas patikras ir LLM kaip vertintojo vertinimą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->