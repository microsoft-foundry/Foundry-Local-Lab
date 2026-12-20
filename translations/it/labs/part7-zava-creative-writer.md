![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 7: Zava Creative Writer - Applicazione finale

> **Obiettivo:** Esplorare un'applicazione multi-agente in cui quattro agenti specializzati collaborano alla stesura di articoli per Zava Retail DIY usando un modello locale.

Questo è il **laboratorio finale** del workshop. Riunisce tutto ciò che hai imparato: integrazione dell'SDK (Parte 3), recupero da dati locali (Parte 4), personaggi degli agenti (Parte 5), e orchestrazione multi-agente (Parte 6) — in un'applicazione completa disponibile in **Python**, **JavaScript**, e **C#**.

---

## Cosa esplorerai

| Concetto | Dove si trova in Zava Writer |
|---------|----------------------------|
| Preparazione del modello | La configurazione condivisa seleziona, scarica e carica un modello locale |
| Recupero in stile RAG | L'agente Prodotti cerca in un catalogo locale |
| Specializzazione degli agenti | 4 agenti con prompt di sistema distinti |
| Output in streaming | Writer restituisce token in tempo reale |
| Passaggi strutturati | Researcher → JSON, Editor → decisione JSON |
| Cicli di feedback | Editor può richiedere fino a due revisioni |

---

## Architettura

Zava Creative Writer utilizza una **pipeline sequenziale con feedback guidato da un valutatore**. Tutte e tre le implementazioni linguistiche seguono la stessa architettura:

![Architettura di Zava Creative Writer](../../../translated_images/it/part7-zava-architecture.6abd0d700b667bf6.webp)

### I quattro agenti

| Agente | Input | Output | Scopo |
|-------|-------|--------|---------|
| **Researcher** | Argomento + feedback facoltativo | `{"web": [{url, name, description}, ...]}` | Raccoglie informazioni di contesto tramite LLM |
| **Ricerca prodotti** | Stringa di contesto del prodotto | Elenco dei prodotti corrispondenti | Query generate dall'LLM + ricerca per parole chiave nel catalogo locale |
| **Writer** | Ricerca + prodotti + incarico + feedback | Testo dell'articolo trasmesso in streaming (suddiviso in corrispondenza di `---`) | Redige in tempo reale un articolo di qualità editoriale |
| **Editor** | Articolo + autovalutazione di Writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Valuta la qualità e avvia un nuovo tentativo se necessario |

### Flusso della pipeline

1. **Researcher** riceve l'argomento e produce note di ricerca strutturate (JSON)
2. **Ricerca prodotti** interroga il catalogo prodotti locale usando termini di ricerca generati dall'LLM
3. **Writer** combina ricerca + prodotti + incarico in un articolo in streaming, aggiungendo l'autovalutazione dopo un `---` separatore
4. **Editor** esamina l'articolo e restituisce un verdetto JSON:
   - `"accept"` → la pipeline termina
   - `"revise"` → il feedback viene rinviato a Researcher e Writer (massimo 2 nuovi tentativi)

> **Importante:** Researcher genera note usando il modello; non effettua ricerche sul Web né verifica le fonti. Controlla tutti i fatti e le citazioni prima di usare un articolo. Anche il verdetto di Editor è generato dal modello e non garantisce la qualità.

Se Editor restituisce JSON non valido o una decisione non riconosciuta, la pipeline segnala un errore invece di considerare l'articolo accettato.

---

## Prerequisiti

- Completa [Parte 6: Flussi di lavoro multi-agente](part6-multi-agent-workflows.md)
- Un dispositivo supportato e spazio su disco sufficiente per il `phi-3.5-mini` modello, che gli esempi scaricano se necessario
- Python 3.11–3.14 per il servizio Python; Node.js 22 o versione successiva per JavaScript; oppure .NET 10 SDK per C#

---

## Esercizi

### Esercizio 1 - Esegui Zava Creative Writer

Scegli il linguaggio ed esegui l'applicazione:

<details>
<summary><strong>🐍 Python - Servizio Web FastAPI</strong></summary>

La versione Python viene eseguita come **servizio Web** locale con un'API REST. È un esempio per il workshop, non un backend rinforzato per l'uso in produzione.

**Configurazione (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Configurazione (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Esecuzione:**
```bash
uvicorn main:app --reload
```

**Provalo da un altro terminale (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Provalo da un altro terminale (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

L'endpoint dichiara `text/event-stream` ma emette JSON delimitato da nuove righe anziché Server-Sent Events. PowerShell potrebbe bufferizzare la risposta. Le revisioni di Editor e i record della valutazione finale compaiono ciascuno su una propria riga JSON.

</details>

<details>
<summary><strong>📦 JavaScript - CLI Node.js</strong></summary>

La versione JavaScript viene eseguita come **applicazione CLI**, e stampa direttamente sulla console l'avanzamento degli agenti e l'articolo.

**Configurazione:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Esecuzione:**
```bash
node main.mjs
```

Vedrai:
1. Lo stato di download e caricamento del modello Foundry Local
2. L'esecuzione sequenziale di ciascun agente con messaggi di stato
3. L'articolo trasmesso in streaming sulla console in tempo reale
4. La decisione di Editor: accetta/o richiedi una revisione

</details>

<details>
<summary><strong>💜 C# - App console .NET</strong></summary>

La versione# C **.è un'applicazione console .NET** con la stessa pipeline e output in streaming.

**Configurazione:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Esecuzione:**
```bash
dotnet run
```

Stesso schema di output della versione JavaScript: messaggi di stato degli agenti, articolo in streaming e verdetto di Editor.

</details>

---

### Esercizio 2 - Esamina la struttura del codice

Ogni implementazione linguistica presenta gli stessi componenti logici. Confronta le strutture:

**Python** (`src/api/`):
| File | Scopo |
|------|---------|
| `foundry_config.py` | Gestore, modello e client Foundry Local condivisi |
| `orchestrator.py` | Coordinamento della pipeline con ciclo di feedback |
| `main.py` | Endpoint FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Ricerca basata su LLM con output JSON |
| `agents/product/product.py` | Query generate dall'LLM + ricerca per parole chiave |
| `agents/writer/writer.py` | Generazione dell'articolo in streaming |
| `agents/editor/editor.py` | Decisione accetta/o richiedi una revisione basata su JSON |

**JavaScript** (`src/javascript/`):
| File | Scopo |
|------|---------|
| `foundryConfig.mjs` | Configurazione Foundry Local condivisa e stato del download |
| `main.mjs` | Orchestratore + punto di ingresso CLI |
| `researcher.mjs` | Agente di ricerca basato su LLM |
| `product.mjs` | Generazione di query tramite LLM + ricerca per parole chiave |
| `writer.mjs` | Generazione dell'articolo in streaming (generatore asincrono) |
| `editor.mjs` | Decisione JSON: accetta/o richiedi una revisione |
| `products.mjs` | Dati del catalogo prodotti |

**C#** (`src/csharp/`):
| File | Scopo |
|------|---------|
| `Program.cs` | Pipeline completa: caricamento del modello, agenti, orchestratore, ciclo di feedback |
| `ZavaCreativeWriter.csproj` | Progetto .NET 10 con pacchetti Foundry Local + OpenAI |

> **Nota di progettazione:** Python assegna ciascun agente a un file/separato (adatto a team più grandi). JavaScript usa un modulo per agente (adatto a progetti di medie dimensioni). C# mantiene tutto in un unico file con funzioni locali (adatto a esempi autonomi). In produzione, scegli il modello che si adatta alle convenzioni del tuo team.

---

### Esercizio 3 - Segui la configurazione condivisa

Tutti gli agenti della pipeline condividono un unico client del modello Foundry Local. Esamina come viene configurato in ciascun linguaggio:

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

Questo estratto mostra come l'alias diventa un modello caricato e un client HTTP locale. Tutti gli agenti importano `client` e `model_id`; il file completo gestisce anche gli errori di configurazione e chiude il client, il servizio, il modello e il gestore all'arresto.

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

Questo estratto avvia il servizio e prepara un modello prima di creare il client. Tutti gli agenti importano `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - inizio di Program.cs</strong></summary>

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

Le funzioni degli agenti usano il `chatClient` condiviso nello stesso file. L'esempio completo individua anche i provider di esecuzione, componenti runtime che possono abilitare l'accelerazione hardware.

</details>

> **Schema fondamentale:** Seleziona un modello, scaricalo se necessario e caricalo prima di inviare richieste. L'esempio Python avvia il servizio Web dopo il caricamento; quelli JavaScript e C# lo avviano prima. Ciascuno usa l'URL del servizio assegnato dinamicamente.

---

### Esercizio 4 - Comprendi il ciclo di feedback

Il ciclo di feedback è ciò che rende questa pipeline "intelligente": Editor può rimandare il lavoro per una revisione. Segui la logica:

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

**Domande da considerare:**
- Perché il limite di nuovi tentativi è impostato a 2? Cosa succede se lo aumenti?
- Perché Researcher riceve `researchFeedback` ma Writer riceve `editorFeedback`?
- Cosa succederebbe se Editor dicesse sempre "richiedi una revisione"?

---

### Esercizio 5 - Modifica un agente

Prova a modificare il comportamento di un agente e osserva come influisce sulla pipeline:

| Modifica | Cosa modificare |
|-------------|----------------|
| **Editor più severo** | Modifica il prompt di sistema di Editor affinché richieda sempre almeno una revisione |
| **Articoli più lunghi** | Modifica il prompt di Writer da "800-1000 parole" a "1500-2000 parole" |
| **Prodotti diversi** | Aggiungi o modifica prodotti nel catalogo prodotti |
| **Nuovo argomento di ricerca** | Modifica il valore predefinito `researchContext` per un argomento diverso |
| **Researcher solo JSON** | Fai in modo che Researcher restituisca 10 elementi invece di 3-5 |

> **Suggerimento:** Poiché tutti e tre i linguaggi implementano la stessa architettura, puoi apportare la stessa modifica nel linguaggio con cui hai più familiarità.

---

### Esercizio 6 - Aggiungi un quinto agente

Estendi la pipeline con un nuovo agente. Ecco alcune idee:

| Agente | Posizione nella pipeline | Scopo |
|-------|-------------------|---------|
| **Verificatore dei fatti** | Dopo Writer, prima di Editor | Verifica le affermazioni confrontandole con i dati di ricerca |
| **Ottimizzatore SEO** | Dopo l'accettazione da parte di Editor | Aggiunge meta descrizione, parole chiave e slug |
| **Illustratore** | Dopo l'accettazione da parte di Editor | Genera prompt per immagini per l'articolo |
| **Traduttore** | Dopo l'accettazione da parte di Editor | Traduce l'articolo in un'altra lingua |

**Passaggi:**
1. Scrivi il prompt di sistema dell'agente
2. Crea la funzione dell'agente (seguendo il modello esistente nel tuo linguaggio)
3. Inseriscilo nell'orchestratore al punto giusto
4. Aggiorna la registrazione/dell'output per mostrare il contributo del nuovo agente

---

## Come collaborano Foundry Local e gli agenti

Questa applicazione usa normali chiamate chat e prompt mirati per creare agenti specializzati. L'orchestrazione è scritta nell'applicazione, non viene fornita da un framework per agenti:

| Livello | Componente | Ruolo |
|-------|-----------|------|
| **Runtime** | Foundry Local | Scarica, gestisce e fornisce il modello localmente |
| **Client** | OpenAI SDK | Invia completamenti chat all'endpoint locale |
| **Agente** | Prompt di sistema + chiamata chat | Comportamento specializzato tramite istruzioni mirate |
| **Orchestratore** | Coordinatore della pipeline | Gestisce il flusso dei dati, la sequenza e i cicli di feedback |

Il punto fondamentale: le stesse idee generali di orchestrazione possono essere usate con un endpoint locale. Le capacità del modello, la qualità dell'output e le API supportate possono differire da un servizio cloud. Per un approccio separato basato su framework, consulta [Foundry Local con Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Punti chiave

| Concetto | Cosa hai imparato |
|---------|-----------------|
| Architettura dell'applicazione | Come strutturare un esempio multi-agente con configurazione condivisa e agenti separati |
| Preparazione del modello | Come selezionare, memorizzare nella cache, caricare e connettersi a un modello |
| Specializzazione degli agenti | Ciascuno dei 4 agenti ha istruzioni mirate e un formato di output specifico |
| Generazione in streaming | Writer restituisce token in tempo reale, consentendo interfacce utente reattive |
| Cicli di feedback | I nuovi tentativi richiesti da Editor possono richiedere revisioni, ma l'output deve comunque essere esaminato |
| Modelli multipiattaforma | La stessa architettura funziona in Python, JavaScript e C# |
| API locale | Foundry Local fornisce un endpoint compatibile con OpenAI per l'inferenza locale |

---

## Prossimo passo

Continua con [Parte 8: Sviluppo guidato dalla valutazione](part8-evaluation-led-development.md) per creare un framework sistematico di valutazione per i tuoi agenti, usando dataset di riferimento, controlli basati su regole e valutazioni LLM come giudice.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->