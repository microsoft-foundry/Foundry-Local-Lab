![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Část 7: Zava Creative Writer – závěrečná aplikace

> **Cíl:** Prozkoumejte aplikaci s více agenty, ve které čtyři specializovaní agenti spolupracují na tvorbě článků pro Zava Retail DIY pomocí lokálního modelu.

Toto je **závěrečná laboratorní úloha** workshopu. Spojuje vše, co jste se naučili – integraci SDK (část 3), vyhledávání v místních datech (část 4), persony agentů (část 5)a orchestraci více agentů (část 6) – do kompletní aplikace dostupné v jazycích **Pythonu**, **JavaScriptu**, a **C##**.

---

## Co prozkoumáte

| Koncept | Kde v Zava Writeru |
|---------|----------------------------|
| Příprava modelu | Sdílená konfigurace vybírá, stahuje a načítá lokální model |
| Vyhledávání ve stylu RAG | Agent produktů vyhledává v místním katalogu |
| Specializace agentů | 4 agenti s odlišnými systémovými pokyny |
| Výstup v reálném čase | Writer průběžně předává tokeny |
| Strukturované předávání | Researcher → JSON, Editor → rozhodnutí ve formátu JSON |
| Zpětnovazební smyčky | Editor může požadovat až dvě revize |

---

## Architektura

Zava Creative Writer využívá **sekvenční proces s vyhodnocováním a zpětnou vazbou**. Všechny tři jazykové implementace mají stejnou architekturu:

![Architektura Zava Creative Writer](../../../translated_images/cs/part7-zava-architecture.6abd0d700b667bf6.webp)

### Čtyři agenti

| Agent | Vstup | Výstup | Účel |
|-------|-------|--------|---------|
| **Researcher** | Téma + volitelná zpětná vazba | `{"web": [{url, name, description}, ...]}` | Shromažďuje podkladový výzkum pomocí LLM |
| **Product Search** | Kontextový řetězec produktů | Seznam odpovídajících produktů | Dotazy vytvořené LLM + vyhledávání podle klíčových slov v místním katalogu |
| **Writer** | Výzkum + produkty + zadání + zpětná vazba | Text článku předávaný průběžně (rozdělený na `---`) | V reálném čase vytváří článek v kvalitě časopiseckého textu |
| **Editor** | Článek + vlastní zpětná vazba writera | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Kontroluje kvalitu a v případě potřeby spouští opakování |

### Průběh procesu

1. **Researcher** obdrží téma a vytvoří strukturované výzkumné poznámky ve formátu (JSON)
2. **Product Search** prohledá místní katalog produktů pomocí vyhledávacích výrazů vytvořených LLM
3. **Writer** spojí výzkum + produkty + zadání do článku předávaného průběžně a za `---` oddělovač
4. **Editor** zkontroluje článek a vrátí verdikt ve formátu JSON:
   - `"accept"` → proces končí
   - `"revise"` → zpětná vazba se odešle Researcherovi a Writerovi (maximálně 2 opakování)

> **Důležité:** Researcher vytváří poznámky pomocí modelu; nevyhledává na webu ani neověřuje zdroje. Před použitím článku zkontrolujte všechna fakta a citace. Verdikt editoru je také vytvořený modelem a nezaručuje kvalitu.

Pokud Editor vrátí neplatný JSON nebo nerozpoznané rozhodnutí, proces ohlásí chybu, místo aby článek považoval za přijatý.

---

## Předpoklady

- Dokončete [část 6: Práce s více agenty](part6-multi-agent-workflows.md)
- Podporované zařízení a dostatek místa na disku pro `phi-3.5-mini` model, který ukázkové aplikace v případě potřeby stáhnou
- Python 3.11–3.14 pro službu Python; Node.js 22 nebo novější pro JavaScript; nebo SDK .NET 10 pro C##

---

## Cvičení

### Cvičení 1 – Spuštění Zava Creative Writer

Vyberte jazyk a spusťte aplikaci:

<details>
<summary><strong>🐍 Python – webová služba FastAPI</strong></summary>

Verze v Pythonu běží jako místní **webová služba** s rozhraním REST API. Jde o ukázku pro workshop, nikoli o produkčně zabezpečenou backendovou službu.

**Nastavení (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Nastavení (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Spuštění:**
```bash
uvicorn main:app --reload
```

**Otestujte ji z jiného terminálu (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Otestujte ji z jiného terminálu (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Endpoint deklaruje `text/event-stream` ale místo Server-Sent Events odesílá JSON oddělený novými řádky. PowerShell může odpověď ukládat do vyrovnávací paměti. Revize Editoru i záznamy závěrečného vyhodnocení se každý objeví na vlastním řádku JSON.

</details>

<details>
<summary><strong>📦 JavaScript – CLI Node.js</strong></summary>

Verze v JavaScriptu běží jako **aplikace CLI**, která vypisuje průběh práce agentů a článek přímo do konzole.

**Nastavení:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Spuštění:**
```bash
node main.mjs
```

Uvidíte:
1. stav stahování a načítání modelu Foundry Local
2. postupné spouštění jednotlivých agentů se zprávami o stavu
3. článek průběžně vypisovaný do konzole v reálném čase
4. rozhodnutí Editoru přijmout/nebo revidovat

</details>

<details>
<summary><strong>💜 C## – konzolová aplikace .NET</strong></summary>

Verze v C## běží jako konzolová aplikace **..NET** se stejným procesem a průběžným výstupem.

**Nastavení:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Spuštění:**
```bash
dotnet run
```

Stejný typ výstupu jako u verze v JavaScriptu – zprávy o stavu agentů, průběžně vytvářený článek a verdikt Editoru.

</details>

---

### Cvičení 2 – Prozkoumání struktury kódu

Implementace ve všech jazycích mají stejné logické součásti. Porovnejte jejich struktury:

**Python** (`src/api/`):
| Soubor | Účel |
|------|---------|
| `foundry_config.py` | Sdílený správce Foundry Local, model a klient |
| `orchestrator.py` | Koordinace procesu se zpětnovazební smyčkou |
| `main.py` | Endpointy FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Výzkum založený na LLM s výstupem JSON |
| `agents/product/product.py` | Dotazy vytvořené LLM + vyhledávání podle klíčových slov |
| `agents/writer/writer.py` | Průběžné generování článku |
| `agents/editor/editor.py` | Rozhodnutí přijmout/nebo revidovat ve formátu JSON |

**JavaScript** (`src/javascript/`):
| Soubor | Účel |
|------|---------|
| `foundryConfig.mjs` | Sdílená konfigurace Foundry Local a stav stahování |
| `main.mjs` | Orchestrátor + vstupní bod CLI |
| `researcher.mjs` | Výzkumný agent založený na LLM |
| `product.mjs` | Tvorba dotazů pomocí LLM + vyhledávání podle klíčových slov |
| `writer.mjs` | Průběžné generování článku (asynchronní generátor) |
| `editor.mjs` | Přijmout ve formátu JSON/nebo revidovat |
| `products.mjs` | Data katalogu produktů |

**C##** (`src/csharp/`):
| Soubor | Účel |
|------|---------|
| `Program.cs` | Kompletní proces: načítání modelu, agenti, orchestrátor, zpětnovazební smyčka |
| `ZavaCreativeWriter.csproj` | Projekt .NET 10 s balíčky Foundry Local a OpenAI |

> **Poznámka k návrhu:** Python ukládá každého agenta do vlastního souboru/adresáře (vhodné pro větší týmy). JavaScript používá jeden modul na agenta (vhodné pro středně velké projekty). C## uchovává vše v jediném souboru s lokálními funkcemi (vhodné pro samostatné ukázky). V produkci zvolte vzor, který odpovídá zvyklostem vašeho týmu.

---

### Cvičení 3 – Sledování sdílené konfigurace

Všichni agenti v procesu sdílejí jediného klienta modelu Foundry Local. Prozkoumejte nastavení v jednotlivých jazycích:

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

Tato ukázka ukazuje, jak se alias změní na načtený model a místního klienta HTTP. Všichni agenti importují `client` a `model_id`; celý soubor také řeší neúspěšné nastavení a při vypnutí zavírá klienta, službu, model i správce.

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

Tato ukázka spouští službu a připravuje model před vytvořením klienta. Všichni agenti importují `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C## – začátek souboru Program.cs</strong></summary>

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

Funkce agentů používají sdílený `chatClient` ve stejném souboru. Kompletní ukázka také vyhledává poskytovatele provádění, což jsou komponenty běhového prostředí, které mohou umožnit hardwarovou akceleraci.

</details>

> **Klíčový vzor:** Vyberte model, v případě potřeby jej stáhněte a před odesláním požadavků jej načtěte. Ukázka v Pythonu spouští webovou službu až po načtení modelu; ukázky v JavaScriptu a C## ji spouštějí nejprve. Každá používá dynamicky přiřazenou adresu URL služby.

---

### Cvičení 4 – Porozumění zpětnovazební smyčce

Zpětnovazební smyčka dělá tento proces „chytrým“ – Editor může vrátit práci k revizi. Sledujte logiku:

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

**Otázky k zamyšlení:**
- Proč je limit opakování nastaven na 2? Co se stane, když ho zvýšíte?
- Proč Researcher dostává `researchFeedback` ale Writer dostává `editorFeedback`?
- Co by se stalo, kdyby Editor vždy řekl „revidovat“?

---

### Cvičení 5 – Úprava agenta

Zkuste změnit chování jednoho agenta a sledujte, jaký to má vliv na proces:

| Úprava | Co změnit |
|-------------|----------------|
| **Přísnější Editor** | Změňte systémové pokyny Editoru tak, aby vždy požadoval alespoň jednu revizi |
| **Delší články** | Změňte pokyn Writera z „800–1000 slov“ na „1500–2000 slov“ |
| **Jiné produkty** | Přidejte nebo upravte produkty v katalogu produktů |
| **Nové téma výzkumu** | Změňte výchozí hodnotu `researchContext` na jiné téma |
| **Researcher vracející pouze JSON** | Upravte Researchera, aby vracel 10 položek místo 3–5 |

> **Tip:** Protože všechny tři jazyky používají stejnou architekturu, můžete stejnou úpravu provést v jazyce, který vám nejvíce vyhovuje.

---

### Cvičení 6 – Přidání pátého agenta

Rozšiřte proces o nového agenta. Několik nápadů:

| Agent | Umístění v procesu | Účel |
|-------|-------------------|---------|
| **Kontrola faktů** | Po Writerovi, před Editorem | Ověření tvrzení podle výzkumných dat |
| **SEO optimalizátor** | Po přijetí Editorem | Přidání meta popisu, klíčových slov a krátké adresy URL |
| **Ilustrátor** | Po přijetí Editorem | Vytváření zadání pro generování obrázků k článku |
| **Překladatel** | Po přijetí Editorem | Překlad článku do jiného jazyka |

**Postup:**
1. Napište systémové pokyny agenta
2. Vytvořte funkci agenta (podle stávajícího vzoru ve vašem jazyce)
3. Vložte jej do orchestrátoru na správné místo
4. Aktualizujte výstupní/protokolování tak, aby zobrazovalo příspěvek nového agenta

---

## Jak Foundry Local a agenti spolupracují

Tato aplikace používá běžná volání chatu a cílené pokyny k vytvoření specializovaných agentů. Orchestrace je implementována v aplikaci, nikoli poskytována frameworkem pro agenty:

| Vrstva | Komponenta | Role |
|-------|-----------|------|
| **Běhové prostředí** | Foundry Local | Stahuje, spravuje a místně zpřístupňuje model |
| **Klient** | OpenAI SDK | Odesílá požadavky na dokončení chatu do místního endpointu |
| **Agent** | Systémové pokyny + volání chatu | specializované chování díky cíleným pokynům |
| **Orchestrátor** | Koordinátor procesu | Spravuje tok dat, pořadí kroků a zpětnovazební smyčky |

Klíčové poznání: stejné obecné principy orchestrace lze použít i s místním endpointem. Schopnosti modelu, kvalita výstupu a podporovaná rozhraní API se mohou od cloudové služby lišit. Samostatný přístup založený na frameworku najdete v článku [Foundry Local s Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Klíčové poznatky

| Koncept | Co jste se naučili |
|---------|-----------------|
| Architektura aplikace | Jak strukturovat ukázku s více agenty pomocí sdílené konfigurace a samostatných agentů |
| Příprava modelu | Jak vybrat, uložit do mezipaměti, načíst model a připojit se k němu |
| Specializace agentů | Každý ze 4 agentů má cílené pokyny a konkrétní formát výstupu |
| Průběžné generování | Writer předává tokeny v reálném čase, což umožňuje responzivní uživatelská rozhraní |
| Zpětnovazební smyčky | Opakování vyžádané Editorem může požadovat revize, výstup je však stále třeba zkontrolovat |
| Vzory napříč jazyky | Stejná architektura funguje v jazycích Python, JavaScript a C## |
| Místní API | Foundry Local poskytuje endpoint kompatibilní s OpenAI pro místní inferenci |

---

## Další krok

Pokračujte na [část 8: Vývoj řízený vyhodnocováním](part8-evaluation-led-development.md) a vytvořte systematický rámec pro vyhodnocování svých agentů pomocí zlatých datových sad, kontrol založených na pravidlech a hodnocení LLM jako rozhodčího.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->