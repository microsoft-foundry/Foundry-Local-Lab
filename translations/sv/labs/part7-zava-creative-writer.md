![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 7: Zava Creative Writer – slutprojekt

> **Mål:** Utforska ett program med flera agenter där fyra specialiserade agenter samarbetar för att skriva artiklar för Zava Retail DIY med en lokal modell.

Det här är **slutprojektlaborationen** i workshopen. Den sammanför allt du har lärt dig – SDK-integrering (del 3), hämtning från lokala data (del 4), agentpersonligheter (del 5)och orkestrering av flera agenter (del 6) – till ett komplett program som finns tillgängligt i **Python**, **JavaScript**, och **C#**.

---

## Det här får du utforska

| Begrepp | Var i Zava Writer |
|---------|----------------------------|
| Modellförberedelse | Delad konfiguration väljer, hämtar och läser in en lokal modell |
| Hämtning av RAG-typ | Produktagenten söker i en lokal katalog |
| Agentspecialisering | 4 agenter med olika systemprompter |
| Direktuppspelning av utdata | Writer skickar ut token i realtid |
| Strukturerade överlämningar | Researcher → JSON, Editor → JSON-beslut |
| Återkopplingsloopar | Editor kan begära upp till två revisioner |

---

## Arkitektur

Zava Creative Writer använder en **sekventiell pipeline med utvärderarstyrd återkoppling**. Alla tre språkimplementationer följer samma arkitektur:

![Arkitektur för Zava Creative Writer](../../../translated_images/sv/part7-zava-architecture.6abd0d700b667bf6.webp)

### De fyra agenterna

| Agent | Indata | Utdata | Syfte |
|-------|-------|--------|---------|
| **Researcher** | Ämne + valfri återkoppling | `{"web": [{url, name, description}, ...]}` | Samlar in bakgrundsinformation med hjälp av en LLM |
| **Produktsökning** | Produktkontextsträng | Lista över matchande produkter | LLM-genererade sökfrågor + nyckelordssökning i den lokala katalogen |
| **Writer** | Research + produkter + uppgift + återkoppling | Direktuppspelad artikeltext (uppdelad vid `---`) | Skriver en artikel i magasin kvalitet i realtid |
| **Editor** | Artikel + skribentens egen återkoppling | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Granskar kvaliteten och utlöser ett nytt försök vid behov |

### Pipelinen i korthet

1. **Researcher** tar emot ämnet och skapar strukturerade forskningsanteckningar (JSON)
2. **Produktsökning** söker i den lokala produktkatalogen med LLM-genererade söktermer
3. **Writer** kombinerar research + produkter + uppgift till en artikel som strömmas ut och lägger till egen återkoppling efter en `---` avskiljare
4. **Editor** granskar artikeln och returnerar ett JSON-utlåtande:
   - `"accept"` → pipelinen slutförs
   - `"revise"` → återkoppling skickas tillbaka till Researcher och Writer (högst 2 nya försök)

> **Viktigt:** Researcher genererar anteckningar med hjälp av modellen; den söker inte på webben och verifierar inte källor. Kontrollera alla fakta och källhänvisningar innan du använder en artikel. Editors utlåtande genereras också av modellen och garanterar inte kvaliteten.

Om Editor returnerar ogiltig JSON eller ett beslut som inte känns igen rapporterar pipelinen ett fel i stället för att behandla artikeln som godkänd.

---

## Förkunskaper

- Slutför [Del 6: Arbetsflöden med flera agenter](part6-multi-agent-workflows.md)
- En enhet som stöds och tillräckligt med diskutrymme för `phi-3.5-mini` modellen, som exemplen hämtar vid behov
- Python 3.11–3.14 för Python-tjänsten, Node.js 22 eller senare för JavaScript eller .NET 10 SDK för C#

---

## Övningar

### Övning 1 – Kör Zava Creative Writer

Välj språk och kör programmet:

<details>
<summary><strong>🐍 Python – FastAPI-webbtjänst</strong></summary>

Python-versionen körs som en lokal **webbtjänst** med ett REST API. Det är ett exempel för workshopen, inte en produktionssäkrad backend.

**Konfigurera (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Konfigurera (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Kör:**
```bash
uvicorn main:app --reload
```

**Testa från en annan terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Testa från en annan terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Slutpunkten deklarerar `text/event-stream` men skickar ut JSON avgränsad med radbrytningar i stället för Server-Sent Events. PowerShell kan buffra svaret. Editors revisioner och den slutliga utvärderingsposten visas var och en på egna JSON-rader.

</details>

<details>
<summary><strong>📦 JavaScript – Node.js CLI</strong></summary>

JavaScript-versionen körs som ett **CLI-program**, som skriver agenternas förlopp och artikeln direkt till konsolen.

**Konfigurera:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Kör:**
```bash
node main.mjs
```

Du kommer att se:
1. Status för hämtning och inläsning av Foundry Local-modellen
2. Varje agent körs i tur och ordning med statusmeddelanden
3. Artikeln strömmas till konsolen i realtid
4. Editors beslut om att godkänna/eller revidera

</details>

<details>
<summary><strong>💜 C# – .NET-konsolprogram</strong></summary>

C# versionen körs som ett **..NET-konsolprogram** med samma pipeline och direktuppspelade utdata.

**Konfigurera:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Kör:**
```bash
dotnet run
```

Samma utdataformat som JavaScript-versionen – agenternas statusmeddelanden, den strömmade artikeln och Editors utlåtande.

</details>

---

### Övning 2 – Studera kodstrukturen

Varje språkimplementation har samma logiska komponenter. Jämför strukturerna:

**Python** (`src/api/`):
| Fil | Syfte |
|------|---------|
| `foundry_config.py` | Delad Foundry Local-hanterare, modell och klient |
| `orchestrator.py` | Pipelineorkestrering med återkopplingsloop |
| `main.py` | FastAPI-slutpunkter (`POST /api/article`) |
| `agents/researcher/researcher.py` | LLM-baserad research med JSON-utdata |
| `agents/product/product.py` | LLM-genererade sökfrågor + nyckelordssökning |
| `agents/writer/writer.py` | Generering av strömmad artikel |
| `agents/editor/editor.py` | JSON-baserat beslut om att godkänna/eller revidera |

**JavaScript** (`src/javascript/`):
| Fil | Syfte |
|------|---------|
| `foundryConfig.mjs` | Delad Foundry Local-konfiguration och status för hämtning |
| `main.mjs` | Orkestrerare + CLI-startpunkt |
| `researcher.mjs` | LLM-baserad researchagent |
| `product.mjs` | LLM-generering av sökfrågor + nyckelordssökning |
| `writer.mjs` | Generering av strömmad artikel (asynkron generator) |
| `editor.mjs` | JSON-beslut om att godkänna/eller revidera |
| `products.mjs` | Produktkatalogdata |

**C#** (`src/csharp/`):
| Fil | Syfte |
|------|---------|
| `Program.cs` | Fullständig pipeline: modellinläsning, agenter, orkestrerare, återkopplingsloop |
| `ZavaCreativeWriter.csproj` | .NET 10-projekt med Foundry Local- och OpenAI-paket |

> **Designtips:** Python har varje agent i en egen fil/katalog (lämpligt för större team). JavaScript använder en modul per agent (lämpligt för medelstora projekt). C# samlar allt i en enda fil med lokala funktioner (lämpligt för fristående exempel). I produktion väljer du det mönster som passar teamets konventioner.

---

### Övning 3 – Följ den delade konfigurationen

Varje agent i pipelinen delar en enda Foundry Local-modellklient. Studera hur detta konfigureras i varje språk:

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

Det här utdraget visar hur aliaset blir en inläst modell och en lokal HTTP-klient. Alla agenter importerar `client` och `model_id`; hela filen hanterar även misslyckad konfiguration och stänger klienten, tjänsten, modellen och hanteraren vid avstängning.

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

Det här utdraget startar tjänsten och förbereder en modell innan klienten skapas. Alla agenter importerar `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# – början av Program.cs</strong></summary>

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

Agentfunktionerna använder den delade `chatClient` i samma fil. Det fullständiga exemplet identifierar även körningsleverantörer, det vill säga körningskomponenter som kan aktivera maskinvaruacceleration.

</details>

> **Viktigt mönster:** Välj en modell, hämta den om det behövs och läs in den innan förfrågningar skickas. Python-exemplet startar webbtjänsten efter inläsningen, medan JavaScript- och C# -exemplen startar den först. Alla använder tjänstens dynamiskt tilldelade URL.

---

### Övning 4 – Förstå återkopplingsloopen

Återkopplingsloopen gör pipelinen ”smart” – Editor kan skicka tillbaka arbetet för revidering. Följ logiken:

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

**Frågor att fundera över:**
- Varför är gränsen för nya försök satt till 2? Vad händer om du ökar den?
- Varför får Researcher `researchFeedback` men Writer får `editorFeedback`?
- Vad skulle hända om Editor alltid sa ”revidera”?

---

### Övning 5 – Ändra en agent

Prova att ändra en agents beteende och se hur det påverkar pipelinen:

| Ändring | Vad du ska ändra |
|-------------|----------------|
| **Strängare Editor** | Ändra Editors systemprompt så att den alltid begär minst en revision |
| **Längre artiklar** | Ändra Writers prompt från ”800–1000 ord” till ”1500–2000 ord” |
| **Andra produkter** | Lägg till eller ändra produkter i produktkatalogen |
| **Nytt forskningstema** | Ändra standardvärdet för `researchContext` till ett annat ämne |
| **Researcher med enbart JSON** | Ändra så att Researcher returnerar 10 objekt i stället för 3–5 |

> **Tips:** Eftersom alla tre språk implementerar samma arkitektur kan du göra samma ändring på det språk du känner dig mest bekväm med.

---

### Övning 6 – Lägg till en femte agent

Utöka pipelinen med en ny agent. Här är några idéer:

| Agent | Plats i pipelinen | Syfte |
|-------|-------------------|---------|
| **Faktagranskare** | Efter Writer, före Editor | Verifiera påståenden mot forskningsdata |
| **SEO-optimerare** | Efter att Editor har godkänt | Lägg till metabeskrivning, nyckelord och slug |
| **Illustratör** | Efter att Editor har godkänt | Skapa bildprompter för artikeln |
| **Översättare** | Efter att Editor har godkänt | Översätt artikeln till ett annat språk |

**Steg:**
1. Skriv agentens systemprompt
2. Skapa agentfunktionen (enligt det befintliga mönstret i ditt språk)
3. Infoga den på rätt plats i orkestreraren
4. Uppdatera utdata/loggningen så att den visar den nya agentens bidrag

---

## Så här fungerar Foundry Local och agenterna tillsammans

Programmet använder vanliga chattanrop och fokuserade prompter för att skapa specialiserade agenter. Orkestreringen skrivs i programmet och tillhandahålls inte av ett agentramverk:

| Lager | Komponent | Roll |
|-------|-----------|------|
| **Körmiljö** | Foundry Local | Hämtar, hanterar och tillhandahåller modellen lokalt |
| **Klient** | OpenAI SDK | Skickar chattkompletteringar till den lokala slutpunkten |
| **Agent** | Systemprompt + chattanrop | specialiserat beteende genom fokuserade instruktioner |
| **Orkestrerare** | Pipelinekoordinator | Hanterar dataflöde, sekvensering och återkopplingsloopar |

Det viktigaste är att samma övergripande orkestreringsidéer kan användas med en lokal slutpunkt. Modellens förmågor, utdatakvaliteten och de API:er som stöds kan skilja sig från en molntjänst. Mer information om ett separat ramverksbaserat tillvägagångssätt finns i [Foundry Local med Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Viktiga lärdomar

| Begrepp | Det här har du lärt dig |
|---------|-----------------|
| Programarkitektur | Så strukturerar du ett exempel med flera agenter, delad konfiguration och separata agenter |
| Modellförberedelse | Så väljer, cachelagrar och läser du in en modell och ansluter till den |
| Agentspecialisering | Var och en av de 4 agenterna har fokuserade instruktioner och ett specifikt utdataformat |
| Strömmad generering | Writer skickar ut token i realtid, vilket möjliggör responsiva användargränssnitt |
| Återkopplingsloopar | Editor-styrda nya försök kan begära revisioner, men utdata behöver fortfarande granskas |
| Mönster mellan språk | Samma arkitektur fungerar i Python, JavaScript och C# |
| Lokalt API | Foundry Local tillhandahåller en OpenAI-kompatibel slutpunkt för lokal inferens |

---

## Nästa steg

Fortsätt till [Del 8: Utvärderingsdriven utveckling](part8-evaluation-led-development.md) för att skapa ett systematiskt utvärderingsramverk för dina agenter med hjälp av referensdataset, regelbaserade kontroller och bedömning med en LLM som domare.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->