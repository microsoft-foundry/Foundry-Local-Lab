![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 7: Zava Creative Writer – avsluttende applikasjon

> **Mål:** Utforsk en applikasjon med flere agenter, der fire spesialiserte agenter samarbeider om å skrive artikler for Zava Retail DIY ved hjelp av en lokal modell.

Dette er **avslutningslabben** i workshopen. Den samler alt du har lært – SDK-integrasjon (Del 3), henting fra lokale data (Del 4), agentpersonaer (Del 5), og orkestrering av flere agenter (Del 6) – til en komplett applikasjon tilgjengelig i **Python**, **JavaScript**, og **C#**.

---

## Dette skal du utforske

| Konsept | Hvor i Zava Writer |
|---------|----------------------------|
| Klargjøring av modell | Delt konfigurasjon velger, laster ned og laster inn en lokal modell |
| RAG-lignende henting | Produktagenten søker i en lokal katalog |
| Agentspesialisering | 4 agenter med ulike systeminstruksjoner |
| Strømming av utdata | Writer sender ut tokener i sanntid |
| Strukturerte overleveringer | Researcher → JSON, Editor → JSON-beslutning |
| Tilbakemeldingssløyfer | Editor kan be om opptil to revisjoner |

---

## Arkitektur

Zava Creative Writer bruker en **sekvensiell pipeline med tilbakemeldinger styrt av en evaluator**. Alle tre språkimplementasjonene følger samme arkitektur:

![Zava Creative Writer-arkitektur](../../../translated_images/no/part7-zava-architecture.6abd0d700b667bf6.webp)

### De fire agentene

| Agent | Inndata | Utdata | Formål |
|-------|-------|--------|---------|
| **Researcher** | Emne + valgfri tilbakemelding | `{"web": [{url, name, description}, ...]}` | Samler bakgrunnsinformasjon ved hjelp av en LLM |
| **Produktsøk** | Produktkontekststreng | Liste over samsvarende produkter | LLM-genererte søk + nøkkelordsøk i den lokale katalogen |
| **Writer** | Research + produkter + oppgave + tilbakemelding | Artikkeltekst i strømming (delt ved `---`) | Skriver en artikkel i magasinkvalitet i sanntid |
| **Editor** | Artikkel + Writers egen tilbakemelding | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Vurderer kvaliteten og utløser et nytt forsøk ved behov |

### Pipelineflyt

1. **Researcher** mottar emnet og lager strukturerte forskningsnotater (JSON)
2. **Produktsøk** søker i den lokale produktkatalogen ved hjelp av LLM-genererte søkeord
3. **Writer** kombinerer research + produkter + oppgave til en artikkel i strømming, og legger til egen tilbakemelding etter en `---` separator
4. **Editor** vurderer artikkelen og returnerer en JSON-vurdering:
   - `"accept"` → pipelinen fullføres
   - `"revise"` → tilbakemeldingen sendes tilbake til Researcher og Writer (maks. 2 nye forsøk)

> **Viktig:** Researcher genererer notater ved hjelp av modellen; den søker ikke på nettet eller verifiserer kilder. Kontroller alle fakta og kildehenvisninger før du bruker en artikkel. Editors vurdering er også generert av modellen og garanterer ikke kvalitet.

Hvis Editor returnerer ugyldig JSON eller en ukjent beslutning, rapporterer pipelinen en feil i stedet for å godta artikkelen.

---

## Forutsetninger

- Fullfør [Del 6: Arbeidsflyter med flere agenter](part6-multi-agent-workflows.md)
- En støttet enhet og nok diskplass til `phi-3.5-mini` modellen, som eksemplene laster ned ved behov
- Python 3.11–3.14 for Python-tjenesten; Node.js 22 eller nyere for JavaScript; eller .NET 10 SDK for C#

---

## Øvelser

### Øvelse 1 – Kjør Zava Creative Writer

Velg språk og kjør applikasjonen:

<details>
<summary><strong>🐍 Python – FastAPI-nettjeneste</strong></summary>

Python-versjonen kjøres som en lokal **netttjeneste** med et REST API. Dette er et eksempel for en workshop, ikke en produksjonsherdet backend.

**Oppsett (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Oppsett (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Kjør:**
```bash
uvicorn main:app --reload
```

**Test det fra en annen terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Test det fra en annen terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Endepunktet deklarerer `text/event-stream` men sender ut JSON avgrenset med linjeskift, ikke Server-Sent Events. PowerShell kan bufre svaret. Editor-revisjoner og den endelige evalueringen vises hver på sine egne JSON-linjer.

</details>

<details>
<summary><strong>📦 JavaScript – Node.js CLI</strong></summary>

JavaScript-versjonen kjøres som en **CLI-applikasjon**, som skriver agentenes fremdrift og artikkelen direkte til konsollen.

**Oppsett:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Kjør:**
```bash
node main.mjs
```

Du vil se:
1. Status for nedlasting og innlasting av Foundry Local-modellen
2. Hver agent kjøres i rekkefølge med statusmeldinger
3. Artikkelen strømmes til konsollen i sanntid
4. Editors godta-/eller revider-beslutning

</details>

<details>
<summary><strong>💜 C# – .NET-konsollapp</strong></summary>

C## -versjonen kjøres som en **..NET-konsollapplikasjon** med samme pipeline og utdata i strømming.

**Oppsett:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Kjør:**
```bash
dotnet run
```

Samme utdataformat som JavaScript-versjonen – statusmeldinger fra agentene, artikkel i strømming og vurdering fra Editor.

</details>

---

### Øvelse 2 – Studer kodestrukturen

Implementasjonen i hvert språk har de samme logiske komponentene. Sammenlign strukturene:

**Python** (`src/api/`):
| Fil | Formål |
|------|---------|
| `foundry_config.py` | Delt Foundry Local-administrator, modell og klient |
| `orchestrator.py` | Koordinering av pipeline med tilbakemeldingssløyfe |
| `main.py` | FastAPI-endepunkter (`POST /api/article`) |
| `agents/researcher/researcher.py` | LLM-basert research med JSON-utdata |
| `agents/product/product.py` | LLM-genererte søk + nøkkelordsøk |
| `agents/writer/writer.py` | Generering av artikkel i strømming |
| `agents/editor/editor.py` | JSON-basert godta-/eller revider-beslutning |

**JavaScript** (`src/javascript/`):
| Fil | Formål |
|------|---------|
| `foundryConfig.mjs` | Delt Foundry Local-konfigurasjon og nedlastingsstatus |
| `main.mjs` | Orkestrator + CLI-inngangspunkt |
| `researcher.mjs` | LLM-basert researchagent |
| `product.mjs` | LLM-generering av søk + nøkkelordsøk |
| `writer.mjs` | Generering av artikkel i strømming (async-generator) |
| `editor.mjs` | JSON-basert godta-/eller revider-beslutning |
| `products.mjs` | Produktkatalogdata |

**C#** (`src/csharp/`):
| Fil | Formål |
|------|---------|
| `Program.cs` | Komplett pipeline: innlasting av modell, agenter, orkestrator, tilbakemeldingssløyfe |
| `ZavaCreativeWriter.csproj` | .NET 10-prosjekt med Foundry Local- og OpenAI-pakker |

> **Designtips:** Python har hver agent i sin egen fil/katalog (egnet for større team). JavaScript bruker én modul per agent (egnet for mellomstore prosjekter). C# samler alt i én fil med lokale funksjoner (egnet for selvstendige eksempler). I produksjon bør du velge mønsteret som passer teamets konvensjoner.

---

### Øvelse 3 – Følg den delte konfigurasjonen

Alle agentene i pipelinen deler én Foundry Local-modellklient. Undersøk hvordan dette settes opp i hvert språk:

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

Dette utdraget viser hvordan aliaset blir til en innlastet modell og en lokal HTTP-klient. Alle agentene importerer `client` og `model_id`; hele filen håndterer også mislykket oppsett og lukker klienten, tjenesten, modellen og administratoren ved avslutning.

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

Dette utdraget starter tjenesten og klargjør en modell før klienten opprettes. Alle agentene importerer `{ client, modelId } from "./foundryConfig.mjs"`.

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

Agentfunksjonene bruker den delte `chatClient` i samme fil. Det fullstendige eksemplet finner også kjøringsleverandører, som er kjøretidskomponenter som kan aktivere maskinvareakselerasjon.

</details>

> **Viktig mønster:** Velg en modell, last den ned om nødvendig, og last den inn før du sender forespørsler. Python-eksemplet starter nettjenesten etter innlasting; JavaScript- og C# eksemplene starter tjenestene først. Alle bruker tjeneste-URL-en som tildeles dynamisk.

---

### Øvelse 4 – Forstå tilbakemeldingssløyfen

Tilbakemeldingssløyfen gjør denne pipelinen «smart» – Editor kan sende arbeidet tilbake for revisjon. Følg logikken:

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

**Spørsmål til vurdering:**
- Hvorfor er grensen for nye forsøk satt til 2? Hva skjer hvis du øker den?
- Hvorfor får Researcher `researchFeedback` mens Writer får `editorFeedback`?
- Hva ville skjedd hvis Editor alltid sa «revider»?

---

### Øvelse 5 – Endre en agent

Prøv å endre atferden til én agent, og se hvordan det påvirker pipelinen:

| Endring | Hva skal endres |
|-------------|----------------|
| **Strengere Editor** | Endre Editors systeminstruksjon slik at den alltid ber om minst én revisjon |
| **Lengre artikler** | Endre Writers instruksjon fra «800–1000 ord» til «1500–2000 ord» |
| **Andre produkter** | Legg til eller endre produkter i produktkatalogen |
| **Nytt forskningsemne** | Endre standardverdien `researchContext` til et annet emne |
| **Researcher som bare returnerer JSON** | Få Researcher til å returnere 10 elementer i stedet for 3–5 |

> **Tips:** Siden alle tre språkene implementerer den samme arkitekturen, kan du gjøre den samme endringen i språket du er mest komfortabel med.

---

### Øvelse 6 – Legg til en femte agent

Utvid pipelinen med en ny agent. Her er noen forslag:

| Agent | Plassering i pipelinen | Formål |
|-------|-------------------|---------|
| **Faktasjekker** | Etter Writer, før Editor | Verifiser påstander mot forskningsdataene |
| **SEO-optimaliserer** | Etter at Editor har godkjent | Legg til metabeskrivelse, nøkkelord og slug |
| **Illustratør** | Etter at Editor har godkjent | Generer bildeinstruksjoner til artikkelen |
| **Oversetter** | Etter at Editor har godkjent | Oversett artikkelen til et annet språk |

**Trinn:**
1. Skriv agentens systeminstruksjon
2. Opprett agentfunksjonen (i tråd med det eksisterende mønsteret i språket ditt)
3. Sett den inn i orkestratoren på riktig sted
4. Oppdater/loggingen slik at den viser den nye agentens bidrag

---

## Slik fungerer Foundry Local og agentene sammen

Denne applikasjonen bruker vanlige chat-kall og målrettede instruksjoner for å opprette spesialiserte agenter. Orkestreringen er skrevet i applikasjonen og leveres ikke av et agentrammeverk:

| Lag | Komponent | Rolle |
|-------|-----------|------|
| **Kjøretid** | Foundry Local | Laster ned, administrerer og leverer modellen lokalt |
| **Klient** | OpenAI SDK | Sender chat completion-forespørsler til det lokale endepunktet |
| **Agent** | Systeminstruksjon + chat-kall | spesialisert atferd gjennom målrettede instruksjoner |
| **Orkestrator** | Pipelinekoordinator | Administrerer dataflyt, rekkefølge og tilbakemeldingssløyfer |

Hovedpoenget: De samme overordnede orkestreringsidéene kan brukes med et lokalt endepunkt. Modellens egenskaper, utdatakvalitet og støttede API-er kan være annerledes enn i en skytjeneste. Hvis du vil se en alternativ tilnærming basert på et rammeverk, kan du lese [Foundry Local med Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Viktig å ta med seg

| Konsept | Dette har du lært |
|---------|-----------------|
| Applikasjonsarkitektur | Hvordan strukturere et eksempel med flere agenter, delt konfigurasjon og separate agenter |
| Klargjøring av modell | Hvordan velge, mellomlagre, laste inn og koble til en modell |
| Agentspesialisering | Hver av de fire agentene har målrettede instruksjoner og et bestemt utdataformat |
| Generering i strømming | Writer sender ut tokener i sanntid, noe som gir responsive brukergrensesnitt |
| Tilbakemeldingssløyfer | En ny vurdering initiert av Editor kan be om revisjoner, men utdataene må fortsatt gjennomgås |
| Mønstre på tvers av språk | Den samme arkitekturen fungerer i Python, JavaScript og C# |
| Lokalt API | Foundry Local tilbyr et OpenAI-kompatibelt endepunkt for lokal inferens |

---

## Neste steg

Fortsett til [Del 8: Utvikling styrt av evaluering](part8-evaluation-led-development.md) for å bygge et systematisk evalueringsrammeverk for agentene dine ved hjelp av fasitdatasett, regelbaserte kontroller og vurdering fra en LLM som dommer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->