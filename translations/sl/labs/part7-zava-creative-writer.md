![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 7. del: Zava Creative Writer – zaključna aplikacija

> **Cilj:** Raziščite večagentno aplikacijo, v kateri štirje specializirani agenti sodelujejo pri pripravi člankov za Zava Retail DIY z lokalnim modelom.

To je **zaključna vaja** delavnice. Združuje vse, kar ste se naučili – integracijo SDK (3. del), pridobivanje podatkov iz lokalnih virov (4. del), persone agentov (5. del)in orkestracijo več agentov (6. del) – v popolno aplikacijo, ki je na voljo v jezikih **Python**, **JavaScript**, in **C#**.

---

## Kaj boste raziskali

| Koncept | Kje v Zava Writerju |
|---------|----------------------------|
| Priprava modela | Skupna konfiguracija izbere, prenese in naloži lokalni model |
| Pridobivanje v slogu RAG | Agent za izdelke išče po lokalnem katalogu |
| Specializacija agentov | 4 agenti z različnimi sistemskimi pozivi |
| Pretakanje izhoda | Writer sproti izpisuje žetone |
| Strukturirane predaje | Researcher → JSON, Editor → odločitev v JSON |
| Povratne zanke | Editor lahko zahteva največ dve reviziji |

---

## Arhitektura

Zava Creative Writer uporablja **zaporedni cevovod s povratnimi informacijami na podlagi ocenjevalca**. Vse tri jezikovne izvedbe sledijo isti arhitekturi:

![Arhitektura Zava Creative Writer](../../../translated_images/sl/part7-zava-architecture.6abd0d700b667bf6.webp)

### Štirje agenti

| Agent | Vhod | Izhod | Namen |
|-------|-------|--------|---------|
| **Researcher** | Tema + neobvezne povratne informacije | `{"web": [{url, name, description}, ...]}` | Zbira osnovne raziskovalne podatke z LLM |
| **Iskanje izdelkov** | Niz s kontekstom izdelkov | Seznam ustreznih izdelkov | Poizvedbe, ustvarjene z LLM, + iskanje po ključnih besedah v lokalnem katalogu |
| **Writer** | Raziskava + izdelki + naloga + povratne informacije | Pretakano besedilo članka (razdeljeno pri `---`) | Sproti pripravlja članek v kakovosti revijalnega članka |
| **Editor** | Članek + povratne informacije avtorja o lastnem delu | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Pregleda kakovost in po potrebi sproži ponovni poskus |

### Potek cevovoda

1. **Researcher** prejme temo in pripravi strukturirane raziskovalne zapiske (JSON)
2. **Iskanje izdelkov** poizveduje po lokalnem katalogu izdelkov z iskalnimi izrazi, ki jih ustvari LLM
3. **Writer** združi raziskavo + izdelke + nalogo v članek, ki se pretaka, in za `---` ločilnikom
4. **Editor** pregleda članek in vrne presojo v JSON:
   - `"accept"` → cevovod se zaključi
   - `"revise"` → povratne informacije se pošljejo nazaj agentoma Researcher in Writer (največ 2 ponovna poskusa)

> **Pomembno:** Researcher z modelom ustvari zapiske; ne išče po spletu in ne preverja virov. Pred uporabo članka preverite vsa dejstva in navedke. Tudi presojo agenta Editor ustvari model, zato kakovost ni zagotovljena.

Če Editor vrne neveljaven JSON ali neprepoznano odločitev, cevovod sporoči napako, namesto da bi članek obravnaval kot sprejetega.

---

## Predpogoji

- Dokončajte [6. del: Večagentski poteki dela](part6-multi-agent-workflows.md)
- Podprta naprava in dovolj prostora na disku za `phi-3.5-mini` model, ki ga vzorčne aplikacije po potrebi prenesejo
- Python 3.11–3.14 za storitev Python; Node.js 22 ali novejši za JavaScript; ali SDK .NET 10 za C#

---

## Vaje

### Vaja 1 – Zaženite Zava Creative Writer

Izberite jezik in zaženite aplikacijo:

<details>
<summary><strong>🐍 Python – spletna storitev FastAPI</strong></summary>

Različica za Python deluje kot lokalna **spletna storitev** z REST API-jem. Gre za primer za delavnico, ne za zaledno storitev, utrjeno za produkcijsko uporabo.

**Nastavitev (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Nastavitev (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Zagon:**
```bash
uvicorn main:app --reload
```

**Preizkusite jo v drugem terminalu (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Preizkusite jo v drugem terminalu (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Končna točka je deklarirana kot `text/event-stream` vendar namesto dogodkov, poslanih s strežnika, oddaja JSON z ločili za novo vrstico. PowerShell lahko medpomni odgovor. Revizije agenta Editor in končni zapisi ocene se prikažejo vsak v svoji vrstici JSON.

</details>

<details>
<summary><strong>📦 JavaScript – CLI Node.js</strong></summary>

Različica za JavaScript deluje kot **aplikacija CLI**, ki neposredno v konzolo izpisuje napredek agentov in članek.

**Nastavitev:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Zagon:**
```bash
node main.mjs
```

Videli boste:
1. Stanje prenosa in nalaganja modela Foundry Local
2. Zaporedno izvajanje vsakega agenta s sporočili o stanju
3. Članek se sproti pretaka v konzolo
4. odločitev agenta Editor: sprejmi/ali popravi

</details>

<details>
<summary><strong>💜 C# – konzolna aplikacija .NET</strong></summary>

Različica za C# deluje kot konzolna aplikacija za **.NET** z enakim cevovodom in pretakanim izhodom.

**Nastavitev:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Zagon:**
```bash
dotnet run
```

Enak vzorec izhoda kot pri različici za JavaScript – sporočila o stanju agentov, pretakanje članka in presoja agenta Editor.

</details>

---

### Vaja 2 – Preučite strukturo kode

Izvedbe v vseh jezikih imajo enake logične komponente. Primerjajte strukture:

**Python** (`src/api/`):
| Datoteka | Namen |
|------|---------|
| `foundry_config.py` | Skupni upravljalnik Foundry Local, model in odjemalec |
| `orchestrator.py` | Koordinacija cevovoda s povratno zanko |
| `main.py` | Končne točke FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Raziskava z LLM in izhodom JSON |
| `agents/product/product.py` | Poizvedbe, ustvarjene z LLM, + iskanje po ključnih besedah |
| `agents/writer/writer.py` | Ustvarjanje članka s pretakanjem |
| `agents/editor/editor.py` | Odločitev JSON: sprejmi/ali popravi |

**JavaScript** (`src/javascript/`):
| Datoteka | Namen |
|------|---------|
| `foundryConfig.mjs` | Skupna konfiguracija Foundry Local in stanje prenosa |
| `main.mjs` | Orkestrator + vstopna točka CLI |
| `researcher.mjs` | Raziskovalni agent na podlagi LLM |
| `product.mjs` | Ustvarjanje poizvedb z LLM + iskanje po ključnih besedah |
| `writer.mjs` | Ustvarjanje članka s pretakanjem (asinhroni generator) |
| `editor.mjs` | sprejmi v JSON/ali popravi |
| `products.mjs` | Podatki kataloga izdelkov |

**C#** (`src/csharp/`):
| Datoteka | Namen |
|------|---------|
| `Program.cs` | Celoten cevovod: nalaganje modela, agenti, orkestrator, povratna zanka |
| `ZavaCreativeWriter.csproj` | Projekt .NET 10 s paketi Foundry Local in OpenAI |

> **Opomba o zasnovi:** Python vsakega agenta loči v svojo datoteko/imenik (primerno za večje ekipe). JavaScript uporablja en modul za vsakega agenta (primerno za srednje velike projekte). C# vse združi v eni datoteki z lokalnimi funkcijami (primerno za samostojne primere). V produkciji izberite vzorec, ki ustreza dogovorom vaše ekipe.

---

### Vaja 3 – Sledite skupni konfiguraciji

Vsi agenti v cevovodu uporabljajo isti odjemalec modela Foundry Local. Preučite nastavitev v posameznih jezikih:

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

Ta izsek prikazuje, kako se vzdevek pretvori v naložen model in lokalnega odjemalca HTTP. Vsi agenti uvozijo `client` in `model_id`; celotna datoteka obravnava tudi neuspešno nastavitev ter ob zaustavitvi zapre odjemalca, storitev, model in upravljalnik.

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

Ta izsek zažene storitev in pripravi model, preden ustvari odjemalca. Vsi agenti uvozijo `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# – vrh datoteke Program.cs</strong></summary>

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

Funkcije agentov uporabljajo skupni `chatClient` v isti datoteki. Celoten vzorec poišče tudi ponudnike izvajanja, ki so komponente izvajalnega okolja in lahko omogočijo strojno pospeševanje.

</details>

> **Ključni vzorec:** Izberite model, ga po potrebi prenesite in naložite, preden pošljete zahteve. Vzorec za Python zažene spletno storitev po nalaganju; vzorca za JavaScript in C# pa jo zaženeta najprej. Vsi uporabljajo dinamično dodeljeni URL storitve.

---

### Vaja 4 – Razumite povratno zanko

Povratna zanka daje cevovodu »pamet« – Editor lahko delo pošlje nazaj v popravek. Sledite logiki:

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

**Vprašanja za razmislek:**
- Zakaj je omejitev ponovnih poskusov nastavljena na 2? Kaj se zgodi, če jo povečate?
- Zakaj Researcher prejme `researchFeedback` Writer pa prejme `editorFeedback`?
- Kaj bi se zgodilo, če bi Editor vedno izbral »popravi«?

---

### Vaja 5 – Spremenite agenta

Poskusite spremeniti vedenje enega agenta in opazujte, kako to vpliva na cevovod:

| Sprememba | Kaj spremeniti |
|-------------|----------------|
| **Strožji Editor** | Spremenite sistemski poziv agenta Editor tako, da vedno zahteva vsaj en popravek |
| **Daljši članki** | V pozivu agenta Writer spremenite »800–1000 besed« v »1500–2000 besed« |
| **Drugi izdelki** | Dodajte izdelke v katalog izdelkov ali jih spremenite |
| **Nova raziskovalna tema** | Spremenite privzeto vrednost `researchContext` v drugo temo |
| **Researcher, ki vrača samo JSON** | Nastavite Researcher, da vrne 10 elementov namesto 3–5 |

> **Namig:** Ker imajo vse tri jezikovne izvedbe enako arhitekturo, lahko enako spremembo izvedete v jeziku, ki vam najbolj ustreza.

---

### Vaja 6 – Dodajte petega agenta

Razširite cevovod z novim agentom. Nekaj predlogov:

| Agent | Mesto v cevovodu | Namen |
|-------|-------------------|---------|
| **Preverjevalnik dejstev** | Za Writerjem, pred Editorjem | Preveri trditve glede na raziskovalne podatke |
| **SEO-optimiser** | Ko Editor odobri članek | Doda metaopis, ključne besede in polž URL-ja |
| **Ilustrator** | Ko Editor odobri članek | Ustvari pozive za slike članka |
| **Prevajalnik** | Ko Editor odobri članek | Prevede članek v drug jezik |

**Koraki:**
1. Napišite sistemski poziv agenta
2. Ustvarite funkcijo agenta (po vzoru obstoječe izvedbe v izbranem jeziku)
3. Vstavite ga na ustrezno mesto v orkestratorju
4. Posodobite izpis/stanja, da bo prikazan prispevek novega agenta

---

## Kako Foundry Local in agenti delujejo skupaj

Ta aplikacija uporablja običajne klice klepeta in ciljno usmerjene pozive za ustvarjanje specializiranih agentov. Orkestracija je zapisana v aplikaciji in je ne zagotavlja ogrodje za agente:

| Plast | Komponenta | Vloga |
|-------|-----------|------|
| **Izvajalno okolje** | Foundry Local | Lokalno prenese, upravlja in streže model |
| **Odjemalec** | OpenAI SDK | Pošilja zaključke klepeta lokalni končni točki |
| **Agent** | Sistemski poziv + klic klepeta | specializirano vedenje z usmerjenimi navodili |
| **Orkestrator** | Koordinator cevovoda | Upravlja pretok podatkov, zaporedje in povratne zanke |

Ključna ugotovitev: enake splošne zamisli o orkestraciji je mogoče uporabiti tudi z lokalno končno točko. Zmogljivosti modela, kakovost izhoda in podprti API-ji se lahko razlikujejo od storitve v oblaku. Za drugačen pristop, ki temelji na ogrodju, glejte [Foundry Local z ogrodjem Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Ključne ugotovitve

| Koncept | Kaj ste se naučili |
|---------|-----------------|
| Arhitektura aplikacije | Kako zasnovati primer z več agenti, skupno konfiguracijo in ločenimi agenti |
| Priprava modela | Kako izbrati, predpomniti, naložiti in vzpostaviti povezavo z modelom |
| Specializacija agentov | Vsak od 4 agentov ima ciljno usmerjena navodila in določeno obliko izhoda |
| Ustvarjanje s pretakanjem | Writer sproti izpisuje žetone, kar omogoča odzivne uporabniške vmesnike |
| Povratne zanke | Editor lahko s ponovnim poskusom zahteva popravke, vendar je treba izhod še vedno pregledati |
| Večjezični vzorci | Enaka arhitektura deluje v jezikih Python, JavaScript in C# |
| Lokalni API | Foundry Local zagotavlja končno točko, združljivo z OpenAI, za lokalno izvajanje sklepanja |

---

## Naslednji korak

Nadaljujte na [8. del: Razvoj na podlagi vrednotenja](part8-evaluation-led-development.md) in zgradite sistematičen okvir za vrednotenje svojih agentov z uporabo zlatih naborov podatkov, preverjanj na podlagi pravil in ocenjevanja z LLM kot presojevalcem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->