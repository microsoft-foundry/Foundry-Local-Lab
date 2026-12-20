![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partea 7: Zava Creative Writer - aplicație de sinteză

> **Obiectiv:** Explorați o aplicație cu mai mulți agenți, în care patru agenți specializați colaborează pentru a redacta articole pentru Zava Retail DIY folosind un model local.

Acesta este **laboratorul de sinteză** al atelierului. Reunește tot ce ați învățat - integrarea SDK-ului (Partea 3), regăsirea din date locale (Partea 4), personalitățile agenților (Partea 5)și orchestrarea cu mai mulți agenți (Partea 6) - într-o aplicație completă disponibilă în **Python**, **JavaScript**, și **C#**.

---

## Ce veți explora

| Concept | Unde se regăsește în Zava Writer |
|---------|----------------------------|
| Pregătirea modelului | Configurația partajată selectează, descarcă și încarcă un model local |
| Regăsire de tip RAG | Agentul de produse caută într-un catalog local |
| Specializarea agenților | 4 agenți cu prompturi de sistem distincte |
| Ieșire în flux | Writer emite tokenuri în timp real |
| Predare structurată | Researcher → JSON, Editor → decizie JSON |
| Bucle de feedback | Editorul poate solicita până la două revizuiri |

---

## Arhitectură

Zava Creative Writer folosește o **conductă secvențială cu feedback ghidat de un evaluator**. Toate cele trei implementări lingvistice urmează aceeași arhitectură:

![Arhitectura Zava Creative Writer](../../../translated_images/ro/part7-zava-architecture.6abd0d700b667bf6.webp)

### Cei patru agenți

| Agent | Intrare | Ieșire | Scop |
|-------|-------|--------|---------|
| **Researcher** | Subiect + feedback opțional | `{"web": [{url, name, description}, ...]}` | Adună informații de context folosind LLM-ul |
| **Product Search** | Șir de context despre produse | Listă de produse potrivite | Interogări generate de LLM + căutare după cuvinte-cheie în catalogul local |
| **Writer** | Cercetare + produse + cerință + feedback | Textul articolului transmis în flux (împărțit la `---`) | Redactează în timp real un articol de calitate pentru o revistă |
| **Editor** | Articol + feedbackul propriu al writer-ului | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Evaluează calitatea și declanșează o nouă încercare dacă este necesar |

### Fluxul conductei

1. **Researcher** primește subiectul și produce note de cercetare structurate (JSON)
2. **Product Search** interoghează catalogul local de produse folosind termeni de căutare generați de LLM
3. **Writer** combină cercetarea + produsele + cerința într-un articol transmis în flux, adăugând feedbackul propriu după un `---` separator
4. **Editor** evaluează articolul și returnează un verdict JSON:
   - `"accept"` → conducta se încheie
   - `"revise"` → feedbackul este trimis înapoi către Researcher și Writer (maximum 2 reîncercări)

> **Important:** Researcher generează note folosind modelul; nu caută pe web și nu verifică sursele. Verificați toate informațiile și citările înainte de a folosi un articol. Verdictul editorului este, de asemenea, generat de model și nu garantează calitatea.

Dacă editorul returnează un JSON nevalid sau o decizie nerecunoscută, conducta raportează o eroare în loc să considere articolul acceptat.

---

## Cerințe preliminare

- Parcurgeți [Partea 6: Fluxuri de lucru cu mai mulți agenți](part6-multi-agent-workflows.md)
- Un dispozitiv acceptat și suficient spațiu pe disc pentru `phi-3.5-mini` model, pe care exemplele îl descarcă dacă este necesar
- Python 3.11–3.14 pentru serviciul Python; Node.js 22 sau o versiune ulterioară pentru JavaScript; sau .NET 10 SDK pentru C#

---

## Exerciții

### Exercițiul 1 - Rulați Zava Creative Writer

Alegeți limbajul și rulați aplicația:

<details>
<summary><strong>🐍 Python - serviciu web FastAPI</strong></summary>

Versiunea Python rulează ca un **serviciu web** cu un API REST. Este un exemplu pentru atelier, nu un backend securizat pentru producție.

**Configurare (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Configurare (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Rulare:**
```bash
uvicorn main:app --reload
```

**Testați-l dintr-un alt terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Testați-l dintr-un alt terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Punctul final declară `text/event-stream` dar emite JSON delimitat prin linii noi, nu Server-Sent Events. PowerShell poate memora în tampon răspunsul. Reviziile editorului și înregistrările evaluării finale apar fiecare pe câte o linie JSON.

</details>

<details>
<summary><strong>📦 JavaScript - CLI Node.js</strong></summary>

Versiunea JavaScript rulează ca o **aplicație CLI**, care afișează progresul agenților și articolul direct în consolă.

**Configurare:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Rulare:**
```bash
node main.mjs
```

Veți vedea:
1. Starea descărcării și încărcării modelului Foundry Local
2. Fiecare agent se execută pe rând, cu mesaje de stare
3. Articolul transmis în flux către consolă în timp real
4. decizia de acceptare/sau revizuire a editorului

</details>

<details>
<summary><strong>💜 C# - aplicație de consolă .NET</strong></summary>

Versiunea C# rulează ca o aplicație de consolă **.NET** cu aceeași conductă și aceeași ieșire în flux.

**Configurare:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Rulare:**
```bash
dotnet run
```

Același tipar de ieșire ca în versiunea JavaScript - mesaje de stare ale agenților, articol transmis în flux și verdictul editorului.

</details>

---

### Exercițiul 2 - Studiați structura codului

Fiecare implementare lingvistică are aceleași componente logice. Comparați structurile:

**Python** (`src/api/`):
| Fișier | Scop |
|------|---------|
| `foundry_config.py` | Manager Foundry Local partajat, model și client |
| `orchestrator.py` | Coordonarea conductei cu bucla de feedback |
| `main.py` | Puncte finale FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Cercetare bazată pe LLM cu ieșire JSON |
| `agents/product/product.py` | Interogări generate de LLM + căutare după cuvinte-cheie |
| `agents/writer/writer.py` | Generarea articolului în flux |
| `agents/editor/editor.py` | Decizie JSON de acceptare/sau revizuire |

**JavaScript** (`src/javascript/`):
| Fișier | Scop |
|------|---------|
| `foundryConfig.mjs` | Configurație Foundry Local partajată și stare de descărcare |
| `main.mjs` | Orchestrator + punct de intrare CLI |
| `researcher.mjs` | Agent de cercetare bazat pe LLM |
| `product.mjs` | Generarea interogărilor LLM + căutare după cuvinte-cheie |
| `writer.mjs` | Generarea articolului în flux (generator asincron) |
| `editor.mjs` | Acceptare JSON/sau revizuire |
| `products.mjs` | Datele catalogului de produse |

**C#** (`src/csharp/`):
| Fișier | Scop |
|------|---------|
| `Program.cs` | Conductă completă: încărcarea modelului, agenți, orchestrator, buclă de feedback |
| `ZavaCreativeWriter.csproj` | Proiect .NET 10 cu pachetele Foundry Local + OpenAI |

> **Notă de proiectare:** Python separă fiecare agent în propriul fișier/director (potrivit pentru echipe mai mari). JavaScript folosește câte un modul pentru fiecare agent (potrivit pentru proiecte medii). C# păstrează totul într-un singur fișier cu funcții locale (potrivit pentru exemple autonome). În producție, alegeți tiparul care se potrivește convențiilor echipei.

---

### Exercițiul 3 - Urmăriți configurația partajată

Fiecare agent din conductă folosește un singur client de model Foundry Local partajat. Studiați configurarea acestuia în fiecare limbaj:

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

Acest fragment arată cum aliasul devine un model încărcat și un client HTTP local. Toți agenții importă `client` și `model_id`; fișierul complet gestionează și eșecurile de configurare și închide clientul, serviciul, modelul și managerul la oprire.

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

Acest fragment pornește serviciul și pregătește un model înainte de a crea clientul. Toți agenții importă `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - începutul fișierului Program.cs</strong></summary>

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

Funcțiile agenților folosesc elementul partajat `chatClient` din același fișier. Exemplul complet descoperă și furnizorii de execuție, componente de runtime care pot activa accelerarea hardware.

</details>

> **Tipar esențial:** Selectați un model, descărcați-l dacă este necesar și încărcați-l înainte de a trimite solicitări. Exemplul Python pornește serviciul web după încărcare; exemplele JavaScript și C# îl pornesc mai întâi. Fiecare folosește URL-ul serviciului atribuit dinamic.

---

### Exercițiul 4 - Înțelegeți bucla de feedback

Bucla de feedback este ceea ce face această conductă „inteligentă” - Editorul poate trimite conținutul înapoi pentru revizuire. Urmăriți logica:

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

**Întrebări de analizat:**
- De ce este limita de reîncercări setată la 2? Ce se întâmplă dacă o măriți?
- De ce primește Researcher `researchFeedback` dar Writer primește `editorFeedback`?
- Ce s-ar întâmpla dacă editorul ar spune mereu „revizuire”?

---

### Exercițiul 5 - Modificați un agent

Încercați să schimbați comportamentul unui agent și observați efectul asupra conductei:

| Modificare | Ce trebuie schimbat |
|-------------|----------------|
| **Editor mai strict** | Schimbați promptul de sistem al editorului astfel încât să solicite întotdeauna cel puțin o revizuire |
| **Articole mai lungi** | Schimbați promptul writer-ului din „800-1000 de cuvinte” în „1500-2000 de cuvinte” |
| **Alte produse** | Adăugați sau modificați produse în catalogul de produse |
| **Subiect de cercetare nou** | Schimbați valoarea implicită `researchContext` cu un subiect diferit |
| **Researcher doar cu JSON** | Setați Researcher să returneze 10 elemente în loc de 3-5 |

> **Sfat:** Deoarece toate cele trei limbaje implementează aceeași arhitectură, puteți face aceeași modificare în limbajul cu care sunteți cel mai familiarizat.

---

### Exercițiul 6 - Adăugați un al cincilea agent

Extindeți conducta cu un agent nou. Câteva idei:

| Agent | Poziție în conductă | Scop |
|-------|-------------------|---------|
| **Verificator de informații** | După Writer, înainte de Editor | Verifică afirmațiile folosind datele cercetării |
| **Optimizator SEO** | După ce Editorul acceptă | Adaugă metadescriere, cuvinte-cheie, slug |
| **Ilustrator** | După ce Editorul acceptă | Generează prompturi pentru imagini destinate articolului |
| **Traducător** | După ce Editorul acceptă | Traduce articolul într-o altă limbă |

**Pași:**
1. Scrieți promptul de sistem al agentului
2. Creați funcția agentului (urmând tiparul existent în limbajul dvs.)
3. Inserați agentul în orchestrator în poziția potrivită
4. Actualizați înregistrarea/rezultatelor pentru a evidenția contribuția noului agent

---

## Cum lucrează împreună Foundry Local și agenții

Această aplicație folosește apeluri obișnuite de chat și prompturi specifice pentru a crea agenți specializați. Orchestrarea este implementată în aplicație, nu oferită de un cadru de agenți:

| Strat | Componentă | Rol |
|-------|-----------|------|
| **Runtime** | Foundry Local | Descarcă, gestionează și furnizează modelul local |
| **Client** | OpenAI SDK | Trimite completări de chat către punctul final local |
| **Agent** | Prompt de sistem + apel de chat | comportament specializat prin instrucțiuni specifice |
| **Orchestrator** | Coordonatorul conductei | Gestionează fluxul de date, secvențierea și buclele de feedback |

Ideea esențială: aceleași idei generale de orchestrare pot fi folosite cu un punct final local. Capacitățile modelului, calitatea ieșirii și API-urile acceptate pot diferi față de un serviciu cloud. Pentru o abordare separată, bazată pe un cadru, consultați [Foundry Local cu Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Concluzii esențiale

| Concept | Ce ați învățat |
|---------|-----------------|
| Arhitectura aplicației | Cum să structurați un exemplu cu mai mulți agenți, configurație partajată și agenți separați |
| Pregătirea modelului | Cum să selectați, să memorați în cache, să încărcați și să vă conectați la un model |
| Specializarea agenților | Fiecare dintre cei 4 agenți are instrucțiuni specifice și un format de ieșire dedicat |
| Generare în flux | Writer emite tokenuri în timp real, permițând interfețe receptive |
| Bucle de feedback | Reîncercarea controlată de Editor poate solicita revizuiri, însă ieșirea trebuie în continuare verificată |
| Tipare între limbaje | Aceeași arhitectură funcționează în Python, JavaScript și C# |
| API local | Foundry Local oferă un punct final compatibil cu OpenAI pentru inferență locală |

---

## Pasul următor

Continuați la [Partea 8: Dezvoltare ghidată de evaluare](part8-evaluation-led-development.md) pentru a construi un cadru sistematic de evaluare pentru agenții dvs., folosind seturi de date de referință, verificări bazate pe reguli și evaluare de tip LLM-as-judge.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->