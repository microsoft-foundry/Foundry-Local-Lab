![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Časť 7: Zava Creative Writer – záverečná aplikácia

> **Cieľ:** Preskúmajte aplikáciu s viacerými agentmi, v ktorej štyria špecializovaní agenti spolupracujú na tvorbe článkov o domácich projektoch pre Zava Retail pomocou lokálneho modelu.

Toto je **záverečné laboratórne cvičenie** workshopu. Spája všetko, čo ste sa naučili – integráciu so súpravou SDK (v časti 3), vyhľadávanie v lokálnych údajoch (v časti 4), persony agentov (v časti 5)a orchestráciu viacerých agentov (v časti 6) – do kompletnej aplikácie dostupnej v jazykoch **Python**, **JavaScript**, a **C##**.

---

## Čo preskúmate

| Koncept | Kde v aplikácii Zava Writer |
|---------|----------------------------|
| Príprava modelu | Zdieľaná konfigurácia vyberie, stiahne a načíta lokálny model |
| Vyhľadávanie v štýle RAG | Agent produktov vyhľadáva v lokálnom katalógu |
| Špecializácia agentov | 4 agenti s odlišnými systémovými pokynmi |
| Výstup v prúde | Writer priebežne poskytuje tokeny v reálnom čase |
| Štruktúrované odovzdávanie výstupu | Researcher → JSON, Editor → rozhodnutie vo formáte JSON |
| Spätnoväzbové cykly | Editor môže požadovať až dve úpravy |

---

## Architektúra

Aplikácia Zava Creative Writer používa **postupnú sekvenčnú pipeline so spätnou väzbou riadenou hodnotiteľom**. Všetky tri jazykové implementácie majú rovnakú architektúru:

![Architektúra aplikácie Zava Creative Writer](../../../translated_images/sk/part7-zava-architecture.6abd0d700b667bf6.webp)

### Štyria agenti

| Agent | Vstup | Výstup | Účel |
|-------|-------|--------|---------|
| **Researcher** | Téma + voliteľná spätná väzba | `{"web": [{url, name, description}, ...]}` | Zhromažďuje podklady pomocou LLM |
| **Product Search** | Kontextový reťazec o produktoch | Zoznam zodpovedajúcich produktov | Dotazy vytvorené pomocou LLM + vyhľadávanie podľa kľúčových slov v lokálnom katalógu |
| **Writer** | Výskum + produkty + zadanie + spätná väzba | Text článku posielaný v prúde (rozdelený pri `---`) | V reálnom čase tvorí článok v kvalite časopisu |
| **Editor** | Článok + vlastná spätná väzba autora | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Kontroluje kvalitu a v prípade potreby spúšťa opakovanie |

### Priebeh pipeline

1. **Researcher** dostane tému a vytvorí štruktúrované poznámky z výskumu vo formáte (JSON)
2. **Product Search** vyhľadáva v lokálnom katalógu produktov pomocou hľadaných výrazov vytvorených modelom LLM
3. **Writer** spája výskum, produkty a zadanie do článku, ktorý odosiela v prúde, a po `---` oddeľovači
4. **Editor** skontroluje článok a vráti verdikt vo formáte JSON:
   - `"accept"` → pipeline sa dokončí
   - `"revise"` → spätná väzba sa odošle späť agentom Researcher a Writer (najviac 2 opakovania)

> **Dôležité:** Researcher vytvára poznámky pomocou modelu; nevyhľadáva na webe ani neoveruje zdroje. Pred použitím článku skontrolujte všetky fakty a citácie. Verdikt editora tiež vytvára model a nezaručuje kvalitu.

Ak Editor vráti neplatný JSON alebo nerozpoznané rozhodnutie, pipeline nahlási chybu namiesto toho, aby článok považovala za prijatý.

---

## Predpoklady

- Dokončite [Časť 6: Pracovné postupy s viacerými agentmi](part6-multi-agent-workflows.md)
- Podporované zariadenie a dostatok miesta na disku pre `phi-3.5-mini` model, ktorý ukážky v prípade potreby stiahnu
- Python 3.11–3.14 pre službu Python; Node.js 22 alebo novší pre JavaScript; alebo súpravu SDK .NET 10 pre C##

---

## Cvičenia

### Cvičenie 1 – Spustenie aplikácie Zava Creative Writer

Vyberte jazyk a spustite aplikáciu:

<details>
<summary><strong>🐍 Python – webová služba FastAPI</strong></summary>

Verzia v jazyku Python sa spúšťa ako lokálna **webová služba** s rozhraním REST API. Ide o ukážku pre workshop, nie o produkčne zabezpečený backend.

**Nastavenie (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Nastavenie (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Spustenie:**
```bash
uvicorn main:app --reload
```

**Otestujte ju z iného terminálu (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Otestujte ju z iného terminálu (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Koncový bod deklaruje `text/event-stream` no namiesto udalostí odosielaných zo servera (Server-Sent Events) posiela JSON oddelený novými riadkami. PowerShell môže odpoveď ukladať do vyrovnávacej pamäte. Úpravy od editora a záznam záverečného hodnotenia sa zobrazia každý na samostatnom riadku JSON.

</details>

<details>
<summary><strong>📦 JavaScript – CLI Node.js</strong></summary>

Verzia v jazyku JavaScript sa spúšťa ako **aplikácia CLI**, a priebeh práce agentov aj článok vypisuje priamo do konzoly.

**Nastavenie:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Spustenie:**
```bash
node main.mjs
```

Zobrazí sa:
1. Stav sťahovania a načítania modelu Foundry Local
2. Postupné vykonávanie jednotlivých agentov so správami o stave
3. Článok sa v reálnom čase postupne vypisuje do konzoly
4. rozhodnutie editora: prijať/alebo upraviť

</details>

<details>
<summary><strong>💜 C# – konzolová aplikácia .NET</strong></summary>

Verzia v jazyku C# sa spúšťa ako konzolová aplikácia **.NET** s rovnakou pipeline a výstupom v prúde.

**Nastavenie:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Spustenie:**
```bash
dotnet run
```

Rovnaký spôsob výstupu ako vo verzii JavaScript – správy o stave agentov, článok odosielaný v prúde a verdikt editora.

</details>

---

### Cvičenie 2 – Preskúmanie štruktúry kódu

Implementácia v každom jazyku má rovnaké logické súčasti. Porovnajte ich štruktúru:

**Python** (`src/api/`):
| Súbor | Účel |
|------|---------|
| `foundry_config.py` | Zdieľaný správca Foundry Local, model a klient |
| `orchestrator.py` | Koordinácia pipeline so spätnoväzbovým cyklom |
| `main.py` | Koncové body FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Výskum založený na LLM s výstupom JSON |
| `agents/product/product.py` | Dotazy vytvorené pomocou LLM + vyhľadávanie podľa kľúčových slov |
| `agents/writer/writer.py` | Generovanie článku v prúde |
| `agents/editor/editor.py` | Rozhodnutie prijať/alebo upraviť vo formáte JSON |

**JavaScript** (`src/javascript/`):
| Súbor | Účel |
|------|---------|
| `foundryConfig.mjs` | Zdieľaná konfigurácia Foundry Local a stav sťahovania |
| `main.mjs` | Orchestrátor + vstupný bod CLI |
| `researcher.mjs` | Agent výskumu založený na LLM |
| `product.mjs` | Tvorba dotazov pomocou LLM + vyhľadávanie podľa kľúčových slov |
| `writer.mjs` | Generovanie článku v prúde (asynchrónny generátor) |
| `editor.mjs` | Prijatie vo formáte JSON/alebo rozhodnutie o úprave |
| `products.mjs` | Údaje katalógu produktov |

**C##** (`src/csharp/`):
| Súbor | Účel |
|------|---------|
| `Program.cs` | Kompletná pipeline: načítanie modelu, agenti, orchestrátor, spätnoväzbový cyklus |
| `ZavaCreativeWriter.csproj` | Projekt .NET 10 s balíkmi Foundry Local a OpenAI |

> **Poznámka k návrhu:** Python má každého agenta v samostatnom súbore/adresári (vhodné pre väčšie tímy). JavaScript používa jeden modul na agenta (vhodné pre stredne veľké projekty). C## má všetko v jednom súbore s lokálnymi funkciami (vhodné pre samostatné ukážky). V produkcii si vyberte vzor, ktorý zodpovedá zvyklostiam vášho tímu.

---

### Cvičenie 3 – Sledovanie zdieľanej konfigurácie

Všetci agenti v pipeline zdieľajú jediného klienta modelu Foundry Local. Pozrite sa, ako sa nastavuje v jednotlivých jazykoch:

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

Táto ukážka znázorňuje, ako sa alias zmení na načítaný model a lokálneho klienta HTTP. Všetci agenti importujú `client` a `model_id`; celý súbor sa stará aj o neúspešné nastavenie a pri vypínaní zatvára klienta, službu, model aj správcu.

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

Táto ukážka spúšťa službu a pripravuje model ešte pred vytvorením klienta. Všetci agenti importujú `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# – začiatok súboru Program.cs</strong></summary>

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

Funkcie agentov používajú zdieľaný `chatClient` v tom istom súbore. Kompletná ukážka zisťuje aj poskytovateľov vykonávania – komponenty prostredia, ktoré môžu umožniť hardvérovú akceleráciu.

</details>

> **Kľúčový vzor:** Vyberte model, v prípade potreby ho stiahnite a načítajte pred odoslaním požiadaviek. Ukážka v jazyku Python spúšťa webovú službu až po načítaní; ukážky v jazykoch JavaScript a C## ju spúšťajú najprv. Každá používa dynamicky priradenú adresu URL služby.

---

### Cvičenie 4 – Pochopenie spätnoväzbového cyklu

Spätnoväzbový cyklus dodáva tejto pipeline „inteligenciu“ – Editor môže poslať prácu späť na úpravu. Sledujte logiku:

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

**Otázky na zamyslenie:**
- Prečo je limit opakovaní nastavený na 2? Čo sa stane, ak ho zvýšite?
- Prečo Researcher dostáva `researchFeedback` ale Writer dostáva `editorFeedback`?
- Čo by sa stalo, keby Editor vždy povedal „upraviť“?

---

### Cvičenie 5 – Úprava agenta

Skúste zmeniť správanie jedného agenta a pozorujte, ako to ovplyvní pipeline:

| Úprava | Čo zmeniť |
|-------------|----------------|
| **Prísnejší editor** | Zmeňte systémové pokyny editora tak, aby vždy požadoval aspoň jednu úpravu |
| **Dlhšie články** | Zmeňte pokyn pre autora z „800 – 1 000 slov“ na „1 500 – 2 000 slov“ |
| **Iné produkty** | Pridajte alebo upravte produkty v katalógu produktov |
| **Nová téma výskumu** | Zmeňte predvolenú hodnotu `researchContext` na inú tému |
| **Researcher vracajúci iba JSON** | Nastavte Researcher tak, aby vracal 10 položiek namiesto 3 – 5 |

> **Tip:** Keďže všetky tri jazyky používajú rovnakú architektúru, rovnakú úpravu môžete vykonať v jazyku, ktorý vám najviac vyhovuje.

---

### Cvičenie 6 – Pridanie piateho agenta

Rozšírte pipeline o nového agenta. Niekoľko nápadov:

| Agent | Miesto v pipeline | Účel |
|-------|-------------------|---------|
| **Fact-Checker** | Po Writerovi, pred Editorom | Overuje tvrdenia na základe údajov z výskumu |
| **SEO Optimiser** | Po schválení Editorom | Pridáva meta popis, kľúčové slová a slug |
| **Illustrator** | Po schválení Editorom | Vytvára obrazové zadania k článku |
| **Translator** | Po schválení Editorom | Prekladá článok do iného jazyka |

**Postup:**
1. Napíšte systémové pokyny agenta
2. Vytvorte funkciu agenta (podľa existujúceho vzoru vo vašom jazyku)
3. Vložte ho na správne miesto v orchestrátore
4. Aktualizujte výstup/a zaznamenávanie, aby bolo vidieť prínos nového agenta

---

## Ako Foundry Local a agenti spolupracujú

Táto aplikácia používa bežné volania chatu a cielené pokyny na vytváranie špecializovaných agentov. Orchestrácia je napísaná priamo v aplikácii a neposkytuje ju framework agentov:

| Vrstva | Komponent | Úloha |
|-------|-----------|------|
| **Prostredie** | Foundry Local | Sťahuje, spravuje a lokálne poskytuje model |
| **Klient** | OpenAI SDK | Odosiela požiadavky na dokončenie chatu do lokálneho koncového bodu |
| **Agent** | Systémové pokyny + volanie chatu | Špecializované správanie vďaka cieleným pokynom |
| **Orchestrátor** | Koordinátor pipeline | Spravuje tok údajov, poradie krokov a spätnoväzbové cykly |

Kľúčové poznanie: rovnaké všeobecné princípy orchestrácie možno použiť aj s lokálnym koncovým bodom. Schopnosti modelu, kvalita výstupu a podporované rozhrania API sa môžu líšiť od cloudovej služby. Samostatný prístup založený na frameworku nájdete v téme [Foundry Local s Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Kľúčové poznatky

| Koncept | Čo ste sa naučili |
|---------|-----------------|
| Architektúra aplikácie | Ako štruktúrovať ukážku s viacerými agentmi pomocou zdieľanej konfigurácie a samostatných agentov |
| Príprava modelu | Ako vybrať, uložiť do vyrovnávacej pamäte a načítať model a pripojiť sa k nemu |
| Špecializácia agentov | Každý zo 4 agentov má cielené pokyny a konkrétny formát výstupu |
| Generovanie v prúde | Writer poskytuje tokeny v reálnom čase, čo umožňuje pohotové používateľské rozhrania |
| Spätnoväzbové cykly | Opakovanie riadené editorom môže vyžiadať úpravy, výstup však treba aj tak skontrolovať |
| Vzory naprieč jazykmi | Rovnaká architektúra funguje v jazykoch Python, JavaScript a C## |
| Lokálne API | Foundry Local poskytuje koncový bod kompatibilný s OpenAI na lokálne odvodzovanie |

---

## Ďalší krok

Pokračujte na [Časť 8: Vývoj riadený vyhodnocovaním](part8-evaluation-led-development.md) a vytvorte systematický rámec na vyhodnocovanie agentov pomocou referenčných súborov údajov, kontrol založených na pravidlách a bodovania pomocou LLM ako hodnotiteľa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->