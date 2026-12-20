![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Deel 7: Zava Creative Writer - afsluitende toepassing

> **Doel:** Verken een toepassing met meerdere agents waarin vier gespecialiseerde agents samenwerken aan artikelen voor Zava Retail DIY met een lokaal model.

Dit is het **afsluitende practicum** van de workshop. Het brengt alles samen wat je hebt geleerd: SDK-integratie (Deel 3), ophalen van lokale gegevens (Deel 4), agentpersona's (Deel 5), en orkestratie van meerdere agents (Deel 6) - in een complete toepassing die beschikbaar is in **Python**, **JavaScript**, en **C#**.

---

## Wat je gaat verkennen

| Concept | Waar in Zava Writer |
|---------|----------------------------|
| Modelvoorbereiding | Een gedeelde configuratie selecteert, downloadt en laadt een lokaal model |
| Ophalen in RAG-stijl | De productagent doorzoekt een lokale catalogus |
| Specialisatie van agents | 4 agents met verschillende systeemprompts |
| Streaminguitvoer | De Writer levert tokens in realtime |
| Gestructureerde overdrachten | Researcher → JSON, Editor → JSON-beslissing |
| Feedbacklussen | De Editor kan maximaal twee revisies aanvragen |

---

## Architectuur

De Zava Creative Writer gebruikt een **sequentiële pijplijn met feedback op basis van evaluatie**. Alle drie taalimplementaties volgen dezelfde architectuur:

![Architectuur van Zava Creative Writer](../../../translated_images/nl/part7-zava-architecture.6abd0d700b667bf6.webp)

### De vier agents

| Agent | Invoer | Uitvoer | Doel |
|-------|-------|--------|---------|
| **Researcher** | Onderwerp + optionele feedback | `{"web": [{url, name, description}, ...]}` | Verzamelt achtergrondinformatie via de LLM |
| **Product Search** | Productcontextstring | Lijst met overeenkomende producten | Door de LLM gegenereerde zoekopdrachten + zoeken op trefwoorden in de lokale catalogus |
| **Writer** | Onderzoek + producten + opdracht + feedback | Gestreamde artikeltekst (gesplitst bij `---`) | Schrijft in realtime een artikel van tijdschriftkwaliteit |
| **Editor** | Artikel + zelfevaluatie van de Writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Beoordeelt de kwaliteit en start zo nodig een nieuwe poging |

### Pijplijnstroom

1. **Researcher** ontvangt het onderwerp en maakt gestructureerde onderzoeksnotities (JSON)
2. **Product Search** doorzoekt de lokale productcatalogus met door de LLM gegenereerde zoektermen
3. **Writer** combineert onderzoek + producten + opdracht tot een gestreamd artikel en voegt zelfevaluatie toe na een `---` scheidingsteken
4. **Editor** beoordeelt het artikel en geeft een JSON-oordeel terug:
   - `"accept"` → pijplijn voltooid
   - `"revise"` → feedback wordt teruggestuurd naar de Researcher en Writer (maximaal 2 nieuwe pogingen)

> **Belangrijk:** De Researcher genereert notities met het model; hij doorzoekt het web niet en verifieert geen bronnen. Controleer alle feiten en citaten voordat je een artikel gebruikt. Ook het oordeel van de Editor wordt door het model gegenereerd en garandeert geen kwaliteit.

Als de Editor ongeldige JSON of een niet-herkende beslissing teruggeeft, meldt de pijplijn een fout in plaats van het artikel als geaccepteerd te behandelen.

---

## Vereisten

- Voltooi [Deel 6: workflows met meerdere agents](part6-multi-agent-workflows.md)
- Een ondersteund apparaat en voldoende schijfruimte voor het `phi-3.5-mini` model, dat de voorbeelden zo nodig downloaden
- Python 3.11–3.14 voor de Python-service; Node.js 22 of hoger voor JavaScript; of de .NET 10 SDK voor C#

---

## Oefeningen

### Oefening 1 - De Zava Creative Writer uitvoeren

Kies je taal en voer de toepassing uit:

<details>
<summary><strong>🐍 Python - FastAPI-webservice</strong></summary>

De Python-versie draait als een lokale **webservice** met een REST API. Het is een workshopvoorbeeld, geen backend die is gehard voor productiegebruik.

**Installatie (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Installatie (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Uitvoeren:**
```bash
uvicorn main:app --reload
```

**Test vanuit een andere terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Test vanuit een andere terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Het endpoint declareert `text/event-stream` maar geeft JSON met één regel per item uit in plaats van Server-Sent Events. PowerShell kan de respons bufferen. Revisies van de Editor en het uiteindelijke evaluatierecord verschijnen elk op een eigen JSON-regel.

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

De JavaScript-versie draait als een **CLI-toepassing**, die de voortgang van agents en het artikel rechtstreeks naar de console afdrukt.

**Installatie:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Uitvoeren:**
```bash
node main.mjs
```

Je ziet het volgende:
1. De download- en laadstatus van het Foundry Local-model
2. Elke agent wordt achtereenvolgens uitgevoerd met statusberichten
3. Het artikel wordt in realtime naar de console gestreamd
4. De acceptatie-/of revisiebeslissing van de Editor

</details>

<details>
<summary><strong>💜 C# - .NET-consoletoepassing</strong></summary>

De C# -versie draait als een **..NET-consoletoepassing** met dezelfde pijplijn en gestreamde uitvoer.

**Installatie:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Uitvoeren:**
```bash
dotnet run
```

Hetzelfde uitvoerpatroon als in de JavaScript-versie: statusberichten van agents, een gestreamd artikel en het oordeel van de Editor.

</details>

---

### Oefening 2 - De codestructuur bestuderen

Elke taalimplementatie heeft dezelfde logische onderdelen. Vergelijk de structuren:

**Python** (`src/api/`):
| Bestand | Doel |
|------|---------|
| `foundry_config.py` | Gedeelde Foundry Local-manager, model en client |
| `orchestrator.py` | Pijplijncoördinatie met feedbacklus |
| `main.py` | FastAPI-endpoints (`POST /api/article`) |
| `agents/researcher/researcher.py` | LLM-gebaseerd onderzoek met JSON-uitvoer |
| `agents/product/product.py` | Door de LLM gegenereerde zoekopdrachten + zoeken op trefwoorden |
| `agents/writer/writer.py` | Gestreamde artikelformulering |
| `agents/editor/editor.py` | JSON-gebaseerde acceptatie-/of revisiebeslissing |

**JavaScript** (`src/javascript/`):
| Bestand | Doel |
|------|---------|
| `foundryConfig.mjs` | Gedeelde Foundry Local-configuratie en downloadstatus |
| `main.mjs` | Orchestrator + CLI-startpunt |
| `researcher.mjs` | LLM-gebaseerde onderzoeksagent |
| `product.mjs` | LLM-zoekopdrachten genereren + zoeken op trefwoorden |
| `writer.mjs` | Gestreamde artikelformulering (asynchrone generator) |
| `editor.mjs` | JSON-acceptatie-/of revisiebeslissing |
| `products.mjs` | Productcatalogusgegevens |

**C#** (`src/csharp/`):
| Bestand | Doel |
|------|---------|
| `Program.cs` | Complete pijplijn: modellen laden, agents, orchestrator, feedbacklus |
| `ZavaCreativeWriter.csproj` | .NET 10-project met Foundry Local- en OpenAI-pakketten |

> **Ontwerpnotitie:** Python zet elke agent in een eigen bestand/map (geschikt voor grotere teams). JavaScript gebruikt één module per agent (geschikt voor middelgrote projecten). C# houdt alles in één bestand met lokale functies (geschikt voor zelfstandige voorbeelden). Kies in productie het patroon dat bij de conventies van je team past.

---

### Oefening 3 - De gedeelde configuratie volgen

Elke agent in de pijplijn deelt één Foundry Local-modelclient. Bestudeer hoe dit in elke taal is ingesteld:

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

Dit fragment laat zien hoe de alias wordt omgezet in een geladen model en een lokale HTTP-client. Alle agents importeren `client` en `model_id`; het volledige bestand verwerkt ook mislukte configuraties en sluit de client, service, het model en de manager af bij het afsluiten.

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

Dit fragment start de service en bereidt een model voor voordat de client wordt gemaakt. Alle agents importeren `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - begin van Program.cs</strong></summary>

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

De agentfuncties gebruiken de gedeelde `chatClient` in hetzelfde bestand. Het volledige voorbeeld zoekt ook uitvoeringsproviders op; dit zijn runtimecomponenten die hardwareversnelling kunnen inschakelen.

</details>

> **Belangrijk patroon:** Selecteer een model, download het indien nodig en laad het voordat je verzoeken verstuurt. Het Python-voorbeeld start de webservice nadat het model is geladen; de JavaScript- en C# -voorbeelden starten de service eerst. Elk voorbeeld gebruikt de dynamisch toegewezen service-URL.

---

### Oefening 4 - De feedbacklus begrijpen

De feedbacklus maakt deze pijplijn 'slim': de Editor kan werk terugsturen voor revisie. Volg de logica:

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

**Vragen om over na te denken:**
- Waarom is de limiet voor nieuwe pogingen ingesteld op 2? Wat gebeurt er als je deze verhoogt?
- Waarom krijgt de Researcher `researchFeedback` maar krijgt de Writer `editorFeedback`?
- Wat zou er gebeuren als de Editor altijd 'reviseren' zegt?

---

### Oefening 5 - Een agent aanpassen

Probeer het gedrag van één agent te wijzigen en bekijk hoe dit de pijplijn beïnvloedt:

| Wijziging | Wat je moet veranderen |
|-------------|----------------|
| **Strengere Editor** | Wijzig de systeemprompt van de Editor zodat deze altijd minstens één revisie aanvraagt |
| **Langere artikelen** | Wijzig de prompt van de Writer van '800-1000 woorden' in '1500-2000 woorden' |
| **Andere producten** | Voeg producten toe aan de productcatalogus of wijzig ze |
| **Nieuw onderzoeksonderwerp** | Wijzig de standaardwaarde `researchContext` in een ander onderwerp |
| **Researcher met alleen JSON** | Laat de Researcher 10 items retourneren in plaats van 3-5 |

> **Tip:** Omdat alle drie talen dezelfde architectuur implementeren, kun je dezelfde wijziging doorvoeren in de taal waarmee je het meest vertrouwd bent.

---

### Oefening 6 - Een vijfde agent toevoegen

Breid de pijplijn uit met een nieuwe agent. Enkele ideeën:

| Agent | Waar in de pijplijn | Doel |
|-------|-------------------|---------|
| **Factchecker** | Na de Writer, vóór de Editor | Controleert beweringen aan de hand van de onderzoeksgegevens |
| **SEO-optimalisator** | Nadat de Editor het artikel accepteert | Voegt een metabeschrijving, trefwoorden en slug toe |
| **Illustrator** | Nadat de Editor het artikel accepteert | Genereert afbeeldingsprompts voor het artikel |
| **Vertaler** | Nadat de Editor het artikel accepteert | Vertaalt het artikel naar een andere taal |

**Stappen:**
1. Schrijf de systeemprompt van de agent
2. Maak de agentfunctie (volgens het bestaande patroon in je taal)
3. Voeg de agent op de juiste plek in de orchestrator in
4. Werk de uitvoer/logging bij zodat de bijdrage van de nieuwe agent zichtbaar is

---

## Hoe Foundry Local en de agents samenwerken

Deze toepassing gebruikt gewone chatverzoeken en gerichte prompts om gespecialiseerde agents te maken. De orkestratie is in de toepassing geschreven en wordt niet geleverd door een agentframework:

| Laag | Component | Rol |
|-------|-----------|------|
| **Runtime** | Foundry Local | Downloadt, beheert en serveert het model lokaal |
| **Client** | OpenAI SDK | Verstuurt chatvoltooiingen naar het lokale endpoint |
| **Agent** | Systeemprompt + chatverzoek | gespecialiseerd gedrag via gerichte instructies |
| **Orchestrator** | Pijplijncoördinator | Beheert gegevensstromen, volgorde en feedbacklussen |

Het belangrijkste inzicht: dezelfde algemene ideeën voor orkestratie kunnen worden gebruikt met een lokaal endpoint. De mogelijkheden van het model, de uitvoerkwaliteit en de ondersteunde API's kunnen verschillen van die van een cloudservice. Zie voor een afzonderlijke aanpak op basis van een framework [Foundry Local met Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Belangrijkste inzichten

| Concept | Wat je hebt geleerd |
|---------|-----------------|
| Toepassingsarchitectuur | Hoe je een voorbeeld met meerdere agents structureert met een gedeelde configuratie en afzonderlijke agents |
| Modelvoorbereiding | Hoe je een model selecteert, in de cache opslaat, laadt en ermee verbinding maakt |
| Specialisatie van agents | Elk van de 4 agents heeft gerichte instructies en een specifieke uitvoerindeling |
| Streaminggeneratie | De Writer levert tokens in realtime, waardoor responsieve gebruikersinterfaces mogelijk zijn |
| Feedbacklussen | Een door de Editor gestarte nieuwe poging kan revisies aanvragen, maar de uitvoer moet nog steeds worden beoordeeld |
| Patronen voor meerdere talen | Dezelfde architectuur werkt in Python, JavaScript en C# |
| Lokale API | Foundry Local biedt een OpenAI-compatibel endpoint voor lokale inferentie |

---

## Volgende stap

Ga verder naar [Deel 8: ontwikkeling op basis van evaluatie](part8-evaluation-led-development.md) om een systematisch evaluatieframework voor je agents te bouwen met gouden datasets, op regels gebaseerde controles en beoordeling door een LLM.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->