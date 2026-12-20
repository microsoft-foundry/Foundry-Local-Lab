![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 7. dio: Zava Creative Writer – završna aplikacija

> **Cilj:** Istražite aplikaciju s više agenata u kojoj četiri specijalizirana agenta surađuju na izradi članaka za Zava Retail DIY pomoću lokalnog modela.

Ovo je **završna vježba** radionice. Objedinjuje sve što ste naučili – integraciju SDK-a (3. dio), dohvaćanje iz lokalnih podataka (4. dio), persone agenata (5. dio), i orkestraciju više agenata (6. dio) – u potpunu aplikaciju dostupnu u **Pythonu**, **JavaScriptu**, i **C#**.

---

## Što ćete istražiti

| Koncept | Gdje se primjenjuje u aplikaciji Zava Writer |
|---------|----------------------------|
| Priprema modela | Zajednička konfiguracija odabire, preuzima i učitava lokalni model |
| Dohvaćanje nalik na RAG | Agent za proizvode pretražuje lokalni katalog |
| Specijalizacija agenata | 4 agenta s različitim sistemskim uputama |
| Tok izlaza | Writer isporučuje tokene u stvarnom vremenu |
| Strukturirana predaja | Researcher → JSON, Editor → JSON odluka |
| Povratne petlje | Editor može zatražiti do dvije revizije |

---

## Arhitektura

Zava Creative Writer koristi **sekvencijski cjevovod s povratnim informacijama koje pokreće evaluator**. Sve tri jezične implementacije slijede istu arhitekturu:

![Arhitektura aplikacije Zava Creative Writer](../../../translated_images/hr/part7-zava-architecture.6abd0d700b667bf6.webp)

### Četiri agenta

| Agent | Ulaz | Izlaz | Namjena |
|-------|-------|--------|---------|
| **Researcher** | Tema + neobavezne povratne informacije | `{"web": [{url, name, description}, ...]}` | Prikuplja pozadinske informacije putem LLM-a |
| **Product Search** | Niz konteksta o proizvodima | Popis odgovarajućih proizvoda | Upiti koje generira LLM + pretraživanje lokalnog kataloga po ključnim riječima |
| **Writer** | Istraživanje + proizvodi + zadatak + povratne informacije | Tekst članka u toku (razdvojen na `---`) | U stvarnom vremenu izrađuje članak kvalitete časopisa |
| **Editor** | Članak + Writerove povratne informacije o vlastitom radu | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Procjenjuje kvalitetu i po potrebi pokreće ponovni pokušaj |

### Tijek cjevovoda

1. **Researcher** prima temu i izrađuje strukturirane bilješke o istraživanju (JSON)
2. **Product Search** pretražuje lokalni katalog proizvoda pomoću pojmova za pretraživanje koje je generirao LLM
3. **Writer** objedinjuje istraživanje + proizvode + zadatak u članak koji se ispisuje u toku, a nakon `---` razdjelnika
4. **Editor** pregledava članak i vraća JSON presudu:
   - `"accept"` → cjevovod završava
   - `"revise"` → povratne informacije šalju se Researcheru i Writeru (najviše 2 ponovna pokušaja)

> **Važno:** Researcher generira bilješke pomoću modela; ne pretražuje web niti provjerava izvore. Prije upotrebe članka provjerite sve činjenice i citate. I Editorova presuda generira se modelom i ne jamči kvalitetu.

Ako Editor vrati nevaljani JSON ili neprepoznatu odluku, cjevovod prijavljuje pogrešku umjesto da članak smatra prihvaćenim.

---

## Preduvjeti

- Dovršite [6. dio: tijekovi rada s više agenata](part6-multi-agent-workflows.md)
- Podržani uređaj i dovoljno prostora na disku za `phi-3.5-mini` model, koji primjeri po potrebi preuzimaju
- Python 3.11–3.14 za uslugu Python; Node.js 22 ili noviji za JavaScript; ili .NET 10 SDK za C#

---

## Vježbe

### Vježba 1 – Pokretanje aplikacije Zava Creative Writer

Odaberite jezik i pokrenite aplikaciju:

<details>
<summary><strong>🐍 Python – web-usluga FastAPI</strong></summary>

Pythonova verzija izvodi se kao lokalna **web-usluga** s REST API-jem. Ovo je primjer za radionicu, a ne produkcijski ojačana pozadinska usluga.

**Postavljanje (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Postavljanje (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Pokretanje:**
```bash
uvicorn main:app --reload
```

**Testirajte je iz drugog terminala (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Testirajte je iz drugog terminala (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Krajnja točka deklarira `text/event-stream` ali umjesto Server-Sent Events emitira JSON razdvojen novim redovima. PowerShell može međuspremiti odgovor. Revizije Editora i završni zapisi evaluacije pojavljuju se svaki u zasebnom JSON retku.

</details>

<details>
<summary><strong>📦 JavaScript – CLI za Node.js</strong></summary>

JavaScriptova verzija izvodi se kao **CLI aplikacija**, koja izravno ispisuje napredak agenata i članak u konzolu.

**Postavljanje:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Pokretanje:**
```bash
node main.mjs
```

Vidjet ćete:
1. Status preuzimanja i učitavanja modela Foundry Local
2. Uzastopno izvršavanje svakog agenta uz poruke o statusu
3. Članak se u stvarnom vremenu ispisuje u konzolu
4. Editorovu odluku o prihvaćanju/ili reviziji

</details>

<details>
<summary><strong>💜 C# – konzolna aplikacija za .NET</strong></summary>

Verzija C# izvodi se kao **.konzolna aplikacija za .NET** s istim cjevovodom i izlazom u toku.

**Postavljanje:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Pokretanje:**
```bash
dotnet run
```

Isti obrazac izlaza kao u JavaScriptovoj verziji – poruke o statusu agenata, članak u toku i Editorova presuda.

</details>

---

### Vježba 2 – Proučite strukturu koda

Implementacija svakog jezika ima iste logičke komponente. Usporedite strukture:

**Python** (`src/api/`):
| Datoteka | Namjena |
|------|---------|
| `foundry_config.py` | Zajednički upravitelj Foundry Local, model i klijent |
| `orchestrator.py` | Koordinacija cjevovoda s povratnom petljom |
| `main.py` | Krajnje točke FastAPI-ja (`POST /api/article`) |
| `agents/researcher/researcher.py` | Istraživanje temeljeno na LLM-u s JSON izlazom |
| `agents/product/product.py` | Upiti koje generira LLM + pretraživanje po ključnim riječima |
| `agents/writer/writer.py` | Generiranje članka u toku |
| `agents/editor/editor.py` | JSON odluka o prihvaćanju/ili reviziji |

**JavaScript** (`src/javascript/`):
| Datoteka | Namjena |
|------|---------|
| `foundryConfig.mjs` | Zajednička konfiguracija Foundry Local i status preuzimanja |
| `main.mjs` | Orkestrator + ulazna točka CLI-ja |
| `researcher.mjs` | Agent za istraživanje temeljen na LLM-u |
| `product.mjs` | Generiranje upita pomoću LLM-a + pretraživanje po ključnim riječima |
| `writer.mjs` | Generiranje članka u toku (asinkroni generator) |
| `editor.mjs` | JSON prihvaćanje/ili revizija |
| `products.mjs` | Podaci kataloga proizvoda |

**C#** (`src/csharp/`):
| Datoteka | Namjena |
|------|---------|
| `Program.cs` | Potpuni cjevovod: učitavanje modela, agenti, orkestrator, povratna petlja |
| `ZavaCreativeWriter.csproj` | .NET 10 projekt s paketima Foundry Local + OpenAI |

> **Napomena o dizajnu:** Python smješta svakog agenta u vlastitu datoteku/direktoriju (prikladno za veće timove). JavaScript koristi po jedan modul za svakog agenta (prikladno za srednje velike projekte). C# sadrži sve u jednoj datoteci s lokalnim funkcijama (prikladno za samostalne primjere). U produkciji odaberite obrazac koji odgovara konvencijama vašeg tima.

---

### Vježba 3 – Pratite zajedničku konfiguraciju

Svaki agent u cjevovodu dijeli jedan klijent modela Foundry Local. Proučite kako je to postavljeno u svakom jeziku:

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

Ovaj isječak prikazuje kako se alias pretvara u učitani model i lokalni HTTP klijent. Svi agenti uvoze `client` i `model_id`; puna datoteka obrađuje i neuspjelo postavljanje te pri isključivanju zatvara klijent, uslugu, model i upravitelj.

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

Ovaj isječak pokreće uslugu i priprema model prije sastavljanja klijenta. Svi agenti uvoze `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# – početak datoteke Program.cs</strong></summary>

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

Funkcije agenata koriste zajednički `chatClient` u istoj datoteci. Potpuni primjer otkriva i pružatelje izvršavanja, odnosno komponente tijekom izvođenja koje mogu omogućiti hardversko ubrzanje.

</details>

> **Ključni obrazac:** Odaberite model, po potrebi ga preuzmite i učitajte prije slanja zahtjeva. Pythonov primjer pokreće web-uslugu nakon učitavanja; JavaScriptovi i C# primjeri prvo pokreću uslugu. Svaki koristi dinamički dodijeljeni URL usluge.

---

### Vježba 4 – Razumijevanje povratne petlje

Povratna petlja čini ovaj cjevovod „pametnim” – Editor može poslati rad na doradu. Pratite logiku:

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

**Pitanja za razmatranje:**
- Zašto je ograničenje ponovnih pokušaja postavljeno na 2? Što se događa ako ga povećate?
- Zašto Researcher dobiva `researchFeedback` a Writer dobiva `editorFeedback`?
- Što bi se dogodilo kad bi Editor uvijek zatražio „reviziju”?

---

### Vježba 5 – Izmjena agenta

Pokušajte promijeniti ponašanje jednog agenta i promatrajte kako to utječe na cjevovod:

| Izmjena | Što promijeniti |
|-------------|----------------|
| **Stroži Editor** | Promijenite sistemsku uputu Editora tako da uvijek zatraži barem jednu reviziju |
| **Dulji članci** | Promijenite Writerovu uputu s „800–1000 riječi” na „1500–2000 riječi” |
| **Drugačiji proizvodi** | Dodajte ili izmijenite proizvode u katalogu proizvoda |
| **Nova istraživačka tema** | Promijenite zadanu vrijednost `researchContext` u drugu temu |
| **Researcher koji vraća samo JSON** | Neka Researcher vrati 10 stavki umjesto 3–5 |

> **Savjet:** Budući da sve tri jezične implementacije koriste istu arhitekturu, istu izmjenu možete napraviti u jeziku koji vam najviše odgovara.

---

### Vježba 6 – Dodavanje petog agenta

Proširite cjevovod novim agentom. Nekoliko ideja:

| Agent | Mjesto u cjevovodu | Namjena |
|-------|-------------------|---------|
| **Fact-Checker** | Nakon Writera, prije Editora | Provjera tvrdnji u odnosu na podatke istraživanja |
| **SEO optimizator** | Nakon što Editor prihvati | Dodavanje metaopisa, ključnih riječi i slug-a |
| **Ilustrator** | Nakon što Editor prihvati | Generiranje upita za slike u članku |
| **Prevoditelj** | Nakon što Editor prihvati | Prevođenje članka na drugi jezik |

**Koraci:**
1. Napišite sistemsku uputu agenta
2. Izradite funkciju agenta (prema postojećem obrascu u svojem jeziku)
3. Umetnite je na odgovarajuće mjesto u orkestratoru
4. Ažurirajte bilježenje/izlaza kako bi se prikazao doprinos novog agenta

---

## Kako Foundry Local i agenti surađuju

Ova aplikacija koristi uobičajene pozive za razgovor i ciljane upute za stvaranje specijaliziranih agenata. Orkestracija je implementirana u aplikaciji, a ne omogućuje je okvir za agente:

| Sloj | Komponenta | Uloga |
|-------|-----------|------|
| **Okruženje izvođenja** | Foundry Local | Preuzima, upravlja modelom i poslužuje ga lokalno |
| **Klijent** | OpenAI SDK | Šalje dovršetke razgovora lokalnoj krajnjoj točki |
| **Agent** | Sistemska uputa + poziv za razgovor | specijalizirano ponašanje putem ciljanih uputa |
| **Orkestrator** | Koordinator cjevovoda | Upravlja protokom podataka, redoslijedom i povratnim petljama |

Ključna spoznaja: iste općenite ideje orkestracije mogu se primijeniti i s lokalnom krajnjom točkom. Mogućnosti modela, kvaliteta izlaza i podržani API-ji mogu se razlikovati od usluge u oblaku. Za zaseban pristup temeljen na okviru pogledajte [Foundry Local s Microsoft Agent Frameworkom](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Ključne pouke

| Koncept | Što ste naučili |
|---------|-----------------|
| Arhitektura aplikacije | Kako strukturirati primjer s više agenata uz zajedničku konfiguraciju i zasebne agente |
| Priprema modela | Kako odabrati, spremiti u predmemoriju, učitati i povezati se s modelom |
| Specijalizacija agenata | Svaki od 4 agenta ima ciljane upute i određeni izlazni format |
| Generiranje u toku | Writer isporučuje tokene u stvarnom vremenu, što omogućuje responzivna korisnička sučelja |
| Povratne petlje | Ponovni pokušaj na zahtjev Editora može zatražiti dorade, ali izlaz je i dalje potrebno pregledati |
| Obrasci za više jezika | Ista arhitektura funkcionira u Pythonu, JavaScriptu i C# |
| Lokalni API | Foundry Local pruža krajnju točku kompatibilnu s OpenAI-jem za lokalno zaključivanje |

---

## Sljedeći korak

Nastavite na [8. dio: razvoj vođen evaluacijom](part8-evaluation-led-development.md) kako biste izradili sustavan okvir za evaluaciju agenata pomoću zlatnih skupova podataka, provjera temeljenih na pravilima i ocjenjivanja LLM-a kao suca.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->