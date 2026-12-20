![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 7: Zava Creative Writer – afsluttende applikation

> **Formål:** Udforsk en applikation med flere agenter, hvor fire specialiserede agenter samarbejder om at skrive artikler til Zava Retail DIY ved hjælp af en lokal model.

Dette er **den afsluttende øvelse** på workshoppen. Den samler alt det, du har lært – SDK-integration (Del 3), hentning fra lokale data (Del 4), agentpersonaer (Del 5), og orkestrering af flere agenter (Del 6) – i en komplet applikation, der findes i **Python**, **JavaScript**, og **C#**.

---

## Det skal du udforske

| Koncept | Hvor i Zava Writer |
|---------|----------------------------|
| Klargøring af model | Delt konfiguration vælger, downloader og indlæser en lokal model |
| Hentning i RAG-stil | Produktagenten søger i et lokalt katalog |
| Specialisering af agenter | 4 agenter med forskellige systemprompter |
| Streamingoutput | Writer leverer tokens i realtid |
| Strukturerede overdragelser | Researcher → JSON, Editor → JSON-beslutning |
| Feedbacksløjfer | Editor kan anmode om op til to revisioner |

---

## Arkitektur

Zava Creative Writer bruger en **sekventiel pipeline med evaluatorstyret feedback**. Alle tre sprogimplementeringer følger den samme arkitektur:

![Zava Creative Writer-arkitektur](../../../translated_images/da/part7-zava-architecture.6abd0d700b667bf6.webp)

### De fire agenter

| Agent | Input | Output | Formål |
|-------|-------|--------|---------|
| **Researcher** | Emne + valgfri feedback | `{"web": [{url, name, description}, ...]}` | Indsamler baggrundsresearch via LLM |
| **Produktsøgning** | Produktkontekststreng | Liste over matchende produkter | LLM-genererede søgninger + søgning efter nøgleord i det lokale katalog |
| **Writer** | Research + produkter + opgave + feedback | Streamet artikeltekst (opdelt ved `---`) | Skriver en artikel i magasinkvalitet i realtid |
| **Editor** | Artikel + Writers egen feedback | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Vurderer kvaliteten og udløser en ny gennemgang, hvis det er nødvendigt |

### Pipelineforløb

1. **Researcher** modtager emnet og udarbejder strukturerede researchnoter (JSON)
2. **Produktsøgning** forespørger i det lokale produktkatalog ved hjælp af LLM-genererede søgetermer
3. **Writer** kombinerer research + produkter + opgave til en streamet artikel og tilføjer selvfeedback efter en `---` separator
4. **Editor** gennemgår artiklen og returnerer en JSON-vurdering:
   - `"accept"` → pipelinen afsluttes
   - `"revise"` → feedback sendes tilbage til Researcher og Writer (maks. 2 nye forsøg)

> **Vigtigt:** Researcher genererer noter ved hjælp af modellen; den søger ikke på nettet og verificerer ikke kilder. Kontrollér alle fakta og kildehenvisninger, før du bruger en artikel. Editors vurdering er også genereret af modellen og garanterer ikke kvalitet.

Hvis Editor returnerer ugyldig JSON eller en ukendt beslutning, rapporterer pipelinen en fejl i stedet for at behandle artiklen som godkendt.

---

## Forudsætninger

- Gennemfør [Del 6: Arbejdsgange med flere agenter](part6-multi-agent-workflows.md)
- En understøttet enhed og tilstrækkelig diskplads til `phi-3.5-mini` modellen, som eksemplerne downloader efter behov
- Python 3.11–3.14 til Python-tjenesten; Node.js 22 eller nyere til JavaScript; eller .NET 10 SDK til C#

---

## Øvelser

### Øvelse 1 – Kør Zava Creative Writer

Vælg dit sprog, og kør applikationen:

<details>
<summary><strong>🐍 Python – FastAPI-webtjeneste</strong></summary>

Python-versionen kører som en lokal **webtjeneste** med en REST API. Det er et eksempel til en workshop, ikke en produktionsklar backend.

**Opsætning (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Opsætning (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Kør:**
```bash
uvicorn main:app --reload
```

**Test den fra en anden terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Test den fra en anden terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Endepunktet angiver `text/event-stream` men udsender JSON afgrænset af linjeskift i stedet for Server-Sent Events. PowerShell kan derfor bufferlagre svaret. Editors revisioner og den endelige evalueringspost vises hver på sin egen JSON-linje.

</details>

<details>
<summary><strong>📦 JavaScript – Node.js CLI</strong></summary>

JavaScript-versionen kører som en **CLI-applikation**, der udskriver agenternes status og artiklen direkte i konsollen.

**Opsætning:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Kør:**
```bash
node main.mjs
```

Du vil se:
1. Status for download og indlæsning af Foundry Local-modellen
2. Hver agent udføres i rækkefølge med statusmeddelelser
3. Artiklen streames til konsollen i realtid
4. Editors beslutning om at godkende/eller revidere

</details>

<details>
<summary><strong>💜 C# - .NET-konsolapp</strong></summary>

C# versionen kører som en **.NET-konsolapplikation** med samme pipeline og streamingoutput.

**Opsætning:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Kør:**
```bash
dotnet run
```

Samme outputmønster som JavaScript-versionen – agentstatusmeddelelser, streamet artikel og Editors vurdering.

</details>

---

### Øvelse 2 – Undersøg kodestrukturen

Hver sprogimplementering har de samme logiske komponenter. Sammenlign strukturerne:

**Python** (`src/api/`):
| Fil | Formål |
|------|---------|
| `foundry_config.py` | Delt Foundry Local-manager, model og klient |
| `orchestrator.py` | Pipelinekoordinering med feedbacksløjfe |
| `main.py` | FastAPI-endepunkter (`POST /api/article`) |
| `agents/researcher/researcher.py` | LLM-baseret research med JSON-output |
| `agents/product/product.py` | LLM-genererede søgninger + søgning efter nøgleord |
| `agents/writer/writer.py` | Streaminggenerering af artikler |
| `agents/editor/editor.py` | JSON-baseret beslutning om at godkende/eller revidere |

**JavaScript** (`src/javascript/`):
| Fil | Formål |
|------|---------|
| `foundryConfig.mjs` | Delt Foundry Local-konfiguration og downloadstatus |
| `main.mjs` | Orkestrator + CLI-indgangspunkt |
| `researcher.mjs` | LLM-baseret researchagent |
| `product.mjs` | LLM-generering af søgninger + søgning efter nøgleord |
| `writer.mjs` | Streaminggenerering af artikler (asynkron generator) |
| `editor.mjs` | JSON-baseret godkendelse/eller revision |
| `products.mjs` | Produktkatalogdata |

**C#** (`src/csharp/`):
| Fil | Formål |
|------|---------|
| `Program.cs` | Komplet pipeline: modelindlæsning, agenter, orkestrator, feedbacksløjfe |
| `ZavaCreativeWriter.csproj` | .NET 10-projekt med Foundry Local- og OpenAI-pakker |

> **Designnote:** Python placerer hver agent i sin egen fil/mappe (velegnet til større teams). JavaScript bruger ét modul pr. agent (velegnet til mellemstore projekter). C# samler det hele i én fil med lokale funktioner (velegnet til selvstændige eksempler). I produktion skal du vælge det mønster, der passer til dit teams konventioner.

---

### Øvelse 3 – Følg den delte konfiguration

Alle agenter i pipelinen deler én Foundry Local-modelklient. Undersøg, hvordan den konfigureres på hvert sprog:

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

Dette uddrag viser, hvordan aliaset bliver til en indlæst model og en lokal HTTP-klient. Alle agenter importerer `client` og `model_id`; den fulde fil håndterer også mislykket opsætning og lukker klienten, tjenesten, modellen og manageren ved nedlukning.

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

Dette uddrag starter tjenesten og klargør en model, før klienten oprettes. Alle agenter importerer `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# – øverst i Program.cs</strong></summary>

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

Agentfunktionerne bruger den delte `chatClient` i samme fil. Det fulde eksempel finder også eksekveringsudbydere, som er runtimekomponenter, der kan aktivere hardwareacceleration.

</details>

> **Vigtigt mønster:** Vælg en model, download den efter behov, og indlæs den, før du sender forespørgsler. Python-eksemplet starter webtjenesten efter indlæsning; JavaScript- og C# eksemplerne starter deres tjeneste først. Alle bruger den dynamisk tildelte tjeneste-URL.

---

### Øvelse 4 – Forstå feedbacksløjfen

Feedbacksløjfen er det, der gør denne pipeline »intelligent« – Editor kan sende arbejdet tilbage til revision. Følg logikken:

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

**Overvej følgende spørgsmål:**
- Hvorfor er grænsen for nye forsøg sat til 2? Hvad sker der, hvis du øger den?
- Hvorfor får Researcher `researchFeedback` mens Writer får `editorFeedback`?
- Hvad ville der ske, hvis Editor altid siger »revidér«?

---

### Øvelse 5 – Rediger en agent

Prøv at ændre en agents adfærd, og se, hvordan det påvirker pipelinen:

| Ændring | Hvad skal ændres |
|-------------|----------------|
| **Strengere Editor** | Rediger Editors systemprompt, så den altid anmoder om mindst én revision |
| **Længere artikler** | Rediger Writers prompt fra »800-1000 ord« til »1500-2000 ord« |
| **Andre produkter** | Tilføj eller rediger produkter i produktkataloget |
| **Nyt researchemne** | Skift standardværdien `researchContext` til et andet emne |
| **Researcher, der kun returnerer JSON** | Få Researcher til at returnere 10 elementer i stedet for 3-5 |

> **Tip:** Da alle tre sprog implementerer den samme arkitektur, kan du foretage den samme ændring på det sprog, du er mest fortrolig med.

---

### Øvelse 6 – Tilføj en femte agent

Udvid pipelinen med en ny agent. Her er nogle idéer:

| Agent | Placering i pipelinen | Formål |
|-------|-------------------|---------|
| **Faktatjekker** | Efter Writer, før Editor | Verificerer påstande i forhold til researchdataene |
| **SEO-optimering** | Efter Editors godkendelse | Tilføjer metabeskrivelse, nøgleord og slug |
| **Illustrator** | Efter Editors godkendelse | Genererer billedprompter til artiklen |
| **Oversætter** | Efter Editors godkendelse | Oversætter artiklen til et andet sprog |

**Trin:**
1. Skriv agentens systemprompt
2. Opret agentfunktionen (efter det eksisterende mønster på dit sprog)
3. Indsæt den i orkestratoren på det rette sted
4. Opdater output/logning, så den nye agents bidrag vises

---

## Sådan arbejder Foundry Local og agenterne sammen

Denne applikation bruger almindelige chatkald og målrettede prompter til at oprette specialiserede agenter. Orkestreringen er skrevet i applikationen og leveres ikke af et agentframework:

| Lag | Komponent | Rolle |
|-------|-----------|------|
| **Runtime** | Foundry Local | Downloader, administrerer og leverer modellen lokalt |
| **Klient** | OpenAI SDK | Sender chatfuldførelser til det lokale endepunkt |
| **Agent** | Systemprompt + chatkald | specialiseret adfærd via målrettede instruktioner |
| **Orkestrator** | Pipelinekoordinator | Administrerer dataflow, rækkefølge og feedbacksløjfer |

Den vigtigste pointe: De samme overordnede orkestreringsidéer kan bruges med et lokalt endepunkt. Modellens funktioner, outputkvalitet og understøttede API'er kan være anderledes end i en cloudtjeneste. Se en separat frameworkbaseret fremgangsmåde i [Foundry Local med Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Vigtigste pointer

| Koncept | Det har du lært |
|---------|-----------------|
| Applikationsarkitektur | Sådan strukturerer du et eksempel med flere agenter, delt konfiguration og separate agenter |
| Klargøring af model | Sådan vælger, cachelagrer og indlæser du en model og opretter forbindelse til den |
| Specialisering af agenter | Hver af de 4 agenter har målrettede instruktioner og et bestemt outputformat |
| Streaminggenerering | Writer leverer tokens i realtid, så brugergrænseflader kan reagere hurtigt |
| Feedbacksløjfer | Editorstyrede nye forsøg kan anmode om revisioner, men outputtet skal stadig gennemgås |
| Mønstre på tværs af sprog | Den samme arkitektur fungerer i Python, JavaScript og C# |
| Lokal API | Foundry Local leverer et OpenAI-kompatibelt endepunkt til lokal inferens |

---

## Næste trin

Fortsæt til [Del 8: Evalueringsdrevet udvikling](part8-evaluation-led-development.md) for at opbygge et systematisk evalueringsframework til dine agenter med gulddatasæt, regelbaserede kontroller og LLM-som-dommer-scoring.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->