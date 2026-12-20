![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 7. rész: Zava Creative Writer – záróalkalmazás

> **Cél:** Ismerj meg egy többügynökös alkalmazást, amelyben négy specializált ügynök együttműködve készít cikkeket a Zava Retail DIY számára egy helyi modell használatával.

Ez a **záró laborfeladat** a workshopon. Összefogja mindazt, amit eddig megtanultál: az SDK-integrációt (3. rész), a helyi adatokból történő keresést (4. rész), az ügynökök szerepköreit (5. rész)és a többügynökös vezénylést (6. rész) — mindezt egy teljes alkalmazásban, amely elérhető **Pythonban**, **JavaScriptben**, és **C#**.

---

## Amit megismerhetsz

| Fogalom | Hol található a Zava Writerben |
|---------|----------------------------|
| Modell előkészítése | A megosztott konfiguráció kiválasztja, letölti és betölti a helyi modellt |
| RAG-jellegű keresés | A Product agent keres a helyi katalógusban |
| Ügynökök specializálása | 4 ügynök, különböző rendszerszintű utasításokkal |
| Folyamatos kimenet | A Writer valós időben bocsát ki tokeneket |
| Strukturált átadások | Researcher → JSON, Editor → JSON-értékelés |
| Visszacsatolási ciklusok | Az Editor legfeljebb két javítást kérhet |

---

## Architektúra

A Zava Creative Writer egy **értékelő által vezérelt visszajelzéssel működő szekvenciális folyamatot használ**. Mindhárom nyelvi megvalósítás ugyanazt az architektúrát követi:

![A Zava Creative Writer architektúrája](../../../translated_images/hu/part7-zava-architecture.6abd0d700b667bf6.webp)

### A négy ügynök

| Ügynök | Bemenet | Kimenet | Feladat |
|-------|-------|--------|---------|
| **Researcher** | Téma + opcionális visszajelzés | `{"web": [{url, name, description}, ...]}` | Háttérkutatást végez LLM használatával |
| **Product Search** | Termékkörnyezetet leíró szöveg | A találó termékek listája | LLM által generált lekérdezések + kulcsszavas keresés a helyi katalógusban |
| **Writer** | Kutatás + termékek + megbízás + visszajelzés | Folyamatosan érkező cikkszöveg (itt felosztva: `---`) | Valós időben készít magazinminőségű cikket |
| **Editor** | Cikk + az író önértékelése | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Ellenőrzi a minőséget, és szükség esetén újrapróbálkozást indít |

### A folyamat lépései

1. **Researcher** megkapja a témát, és strukturált kutatási jegyzeteket készít (JSON formátumban)
2. **Product Search** LLM által generált keresőkifejezésekkel keres a helyi termékkatalógusban
3. **Writer** a kutatást, a termékeket és a megbízást egy folyamatosan készülő cikké dolgozza össze, majd önértékelést fűz hozzá egy `---` elválasztó után
4. **Editor** ellenőrzi a cikket, és JSON-formátumú döntést ad vissza:
   - `"accept"` → a folyamat befejeződik
   - `"revise"` → a visszajelzés visszakerül a Researcherhez és a Writerhez (legfeljebb 2 újrapróbálkozás)

> **Fontos:** A Researcher a modell segítségével készít jegyzeteket; nem keres az interneten, és nem ellenőrzi a forrásokat. A cikk felhasználása előtt ellenőrizd az összes tényt és hivatkozást. Az Editor értékelését is a modell állítja elő, ezért nem garantálja a minőséget.

Ha az Editor érvénytelen JSON-t vagy ismeretlen döntést ad vissza, a folyamat hibát jelez, nem pedig elfogadottnak tekinti a cikket.

---

## Előfeltételek

- Végezd el a következőt: [6. rész: Többügynökös munkafolyamatok](part6-multi-agent-workflows.md)
- Egy támogatott eszköz, valamint elegendő lemezterület a `phi-3.5-mini` modell számára, amelyet a példák szükség esetén letöltenek
- Python 3.11–3.14 a Python-szolgáltatáshoz; Node.js 22 vagy újabb a JavaScripthez; vagy a .NET 10 SDK a C-hez#

---

## Gyakorlatok

### 1. gyakorlat – A Zava Creative Writer futtatása

Válaszd ki a nyelvet, és futtasd az alkalmazást:

<details>
<summary><strong>🐍 Python – FastAPI webszolgáltatás</strong></summary>

A Python-verzió helyi **webszolgáltatásként** fut REST API-val. Ez workshop-példa, nem éles használatra megerősített háttérrendszer.

**Beállítás (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Beállítás (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Futtatás:**
```bash
uvicorn main:app --reload
```

**Teszteld egy másik terminálból (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Teszteld egy másik terminálból (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

A végpont deklarálja a `text/event-stream` típust, de Server-Sent Events helyett újsorokkal elválasztott JSON-t bocsát ki. A PowerShell pufferelheti a választ. Az Editor javításai és a végső értékelési rekordok külön JSON-sorokban jelennek meg.

</details>

<details>
<summary><strong>📦 JavaScript – Node.js CLI</strong></summary>

A JavaScript-verzió **CLI-alkalmazásként**, fut, és közvetlenül a konzolra írja ki az ügynökök előrehaladását és a cikket.

**Beállítás:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Futtatás:**
```bash
node main.mjs
```

A következők jelennek meg:
1. A Foundry Local-modell letöltésének és betöltésének állapota
2. Az egyes ügynökök egymás utáni végrehajtása állapotüzenetekkel
3. A cikk valós időben, folyamatosan jelenik meg a konzolon
4. Az Editor elfogadásra vagy/javításra vonatkozó döntése

</details>

<details>
<summary><strong>💜 C# – .NET konzolalkalmazás</strong></summary>

A C# verziója **..NET-konzolalkalmazásként** fut, ugyanazzal a folyamattal és folyamatos kimenettel.

**Beállítás:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Futtatás:**
```bash
dotnet run
```

A JavaScript-verzióéhoz hasonló kimenet: ügynökállapot-üzenetek, folyamatosan érkező cikk és az Editor értékelése.

</details>

---

### 2. gyakorlat – A kód felépítésének megismerése

Mindegyik nyelvi megvalósítás ugyanazokból a logikai összetevőkből áll. Hasonlítsd össze a felépítésüket:

**Python** (`src/api/`):
| Fájl | Feladat |
|------|---------|
| `foundry_config.py` | Megosztott Foundry Local-kezelő, modell és kliens |
| `orchestrator.py` | A folyamat koordinálása visszacsatolási ciklussal |
| `main.py` | FastAPI-végpontok (`POST /api/article`) |
| `agents/researcher/researcher.py` | LLM-alapú kutatás JSON-kimenettel |
| `agents/product/product.py` | LLM által generált lekérdezések + kulcsszavas keresés |
| `agents/writer/writer.py` | Cikk folyamatos generálása |
| `agents/editor/editor.py` | JSON-alapú elfogadási/vagy javítási döntés |

**JavaScript** (`src/javascript/`):
| Fájl | Feladat |
|------|---------|
| `foundryConfig.mjs` | Megosztott Foundry Local-konfiguráció és letöltési állapot |
| `main.mjs` | Vezénylő + CLI-belépési pont |
| `researcher.mjs` | LLM-alapú kutatóügynök |
| `product.mjs` | LLM-lekérdezések generálása + kulcsszavas keresés |
| `writer.mjs` | Cikk folyamatos generálása (aszimron generátor) |
| `editor.mjs` | JSON-alapú elfogadási/vagy javítási döntés |
| `products.mjs` | Termékkatalógus adatai |

**C#** (`src/csharp/`):
| Fájl | Feladat |
|------|---------|
| `Program.cs` | Teljes folyamat: modellbetöltés, ügynökök, vezénylő, visszacsatolási ciklus |
| `ZavaCreativeWriter.csproj` | .NET 10-projekt Foundry Local- és OpenAI-csomagokkal |

> **Tervezési megjegyzés:** A Python külön fájlba helyezi az egyes ügynököket/könyvtárban (nagyobb csapatokhoz ideális). A JavaScript ügynökönként külön modult használ (közepes méretű projektekhez ideális). A C# mindent egyetlen fájlban, helyi függvényekkel old meg (önálló példákhoz ideális). Éles környezetben válaszd a csapatod konvencióinak megfelelő mintát.

---

### 3. gyakorlat – A megosztott konfiguráció nyomon követése

A folyamat összes ügynöke egyetlen Foundry Local-modellklienst használ. Nézd meg, hogyan történik a beállítás az egyes nyelveken:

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

Ez a részlet megmutatja, hogyan lesz az aliasból betöltött modell és helyi HTTP-kliens. Minden ügynök importálja a `client` és a `model_id`modult; a teljes fájl a sikertelen beállítást is kezeli, leállításkor pedig lezárja a klienst, a szolgáltatást, a modellt és a kezelőt.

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

Ez a részlet elindítja a szolgáltatást, és előkészít egy modellt a kliens létrehozása előtt. Minden ügynök importálja a `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# – a Program.cs eleje</strong></summary>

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

Az ügynökfüggvények ugyanazt a megosztott `chatClient` használják ugyanabban a fájlban. A teljes példa a végrehajtási szolgáltatókat is felderíti; ezek futásidejű összetevők, amelyek hardveres gyorsítást tehetnek lehetővé.

</details>

> **Alapvető minta:** Válassz ki egy modellt, szükség esetén töltsd le, majd töltsd be a kérések elküldése előtt. A Python-példa a betöltés után indítja el a webszolgáltatását, a JavaScript- és C# példa viszont előbb indítja el a szolgáltatást. Mindegyik dinamikusan hozzárendelt szolgáltatás-URL-t használ.

---

### 4. gyakorlat – A visszacsatolási ciklus megértése

A visszacsatolási ciklustól válik „okossá” ez a folyamat – az Editor visszaküldheti a munkát javításra. Kövesd nyomon a logikát:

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

**Megfontolandó kérdések:**
- Miért 2 az újrapróbálkozások korlátja? Mi történik, ha növeled?
- Miért kap a Researcher `researchFeedback` de a Writer miért kap `editorFeedback`?
- Mi történne, ha az Editor mindig azt mondaná: „javítsd”?

---

### 5. gyakorlat – Egy ügynök módosítása

Próbáld meg megváltoztatni egy ügynök viselkedését, és figyeld meg, hogyan hat ez a folyamatra:

| Módosítás | Mit változtass meg |
|-------------|----------------|
| **Szigorúbb Editor** | Módosítsd az Editor rendszerszintű utasítását úgy, hogy mindig kérjen legalább egy javítást |
| **Hosszabb cikkek** | Módosítsd a Writer utasításában a „800–1000 szót” „1500–2000 szóra” |
| **Eltérő termékek** | Adj hozzá termékeket a termékkatalógushoz, vagy módosítsd a meglévőket |
| **Új kutatási téma** | Módosítsd az alapértelmezett `researchContext` értéket egy másik témára |
| **Kizárólag JSON-t adó Researcher** | Állítsd be a Researchert úgy, hogy 3–5 helyett 10 elemet adjon vissza |

> **Tipp:** Mivel mindhárom nyelv ugyanazt az architektúrát valósítja meg, a módosítást azon a nyelven is elvégezheted, amelyikben a legkényelmesebben dolgozol.

---

### 6. gyakorlat – Ötödik ügynök hozzáadása

Bővítsd a folyamatot egy új ügynökkel. Néhány ötlet:

| Ügynök | Helye a folyamatban | Feladat |
|-------|-------------------|---------|
| **Tényellenőr** | A Writer után, az Editor előtt | Ellenőrzi az állításokat a kutatási adatok alapján |
| **SEO-optimalizáló** | Miután az Editor elfogadta a cikket | Meta leírás, kulcsszavak és slug hozzáadása |
| **Illusztrátor** | Miután az Editor elfogadta a cikket | Képpromptok készítése a cikkhez |
| **Fordító** | Miután az Editor elfogadta a cikket | A cikk lefordítása egy másik nyelvre |

**Lépések:**
1. Írd meg az ügynök rendszerszintű utasítását
2. Hozd létre az ügynökfüggvényt (a nyelveden meglévő mintát követve)
3. Illeszd be a vezénylőbe a megfelelő helyre
4. Frissítsd a kimenet/naplózását, hogy látható legyen az új ügynök hozzájárulása

---

## A Foundry Local és az ügynökök együttműködése

Ez az alkalmazás hagyományos csevegési hívásokat és célzott utasításokat használ specializált ügynökök létrehozására. A vezénylés az alkalmazásban van megírva, nem egy ügynökkeretrendszer biztosítja:

| Réteg | Összetevő | Szerep |
|-------|-----------|------|
| **Futtatókörnyezet** | Foundry Local | Helyben tölti le, kezeli és szolgálja ki a modellt |
| **Kliens** | OpenAI SDK | Csevegési kiegészítéseket küld a helyi végpontnak |
| **Ügynök** | Rendszerszintű utasítás + csevegési hívás | specializált viselkedés célzott utasításokkal |
| **Vezénylő** | Folyamatkoordinátor | Kezeli az adatáramlást, a sorrendet és a visszacsatolási ciklusokat |

A legfontosabb felismerés: ugyanezek az általános vezénylési ötletek helyi végponttal is használhatók. A modell képességei, a kimenet minősége és a támogatott API-k eltérhetnek a felhőszolgáltatásokétól. Egy különálló, keretrendszer-alapú megközelítésért lásd: [Foundry Local a Microsoft Agent Frameworkkel](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Legfontosabb tudnivalók

| Fogalom | Amit megtanultál |
|---------|-----------------|
| Alkalmazásarchitektúra | Hogyan építs fel egy többügynökös példát megosztott konfigurációval és különálló ügynökökkel |
| Modell előkészítése | Hogyan válassz ki, gyorsítótárazz, tölts be és csatlakoztass egy modellt |
| Ügynökök specializálása | Mind a 4 ügynök célzott utasításokkal és meghatározott kimeneti formátummal rendelkezik |
| Folyamatos generálás | A Writer valós időben bocsát ki tokeneket, így a felhasználói felületek gyorsan reagálhatnak |
| Visszacsatolási ciklusok | Az Editor által kezdeményezett újrapróbálkozás javításokat kérhet, de a kimenetet továbbra is ellenőrizni kell |
| Több nyelven alkalmazható minták | Ugyanaz az architektúra működik Pythonban, JavaScriptben és C-ben# |
| Helyi API | A Foundry Local OpenAI-kompatibilis végpontot biztosít a helyi következtetéshez |

---

## Következő lépés

Folytasd a [8. résszel: Értékelésvezérelt fejlesztés](part8-evaluation-led-development.md) részben, ahol aranyadatkészletek, szabályalapú ellenőrzések és LLM-bírói pontozás használatával szisztematikus értékelési keretrendszert építhetsz az ügynökeidhez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->