![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 7. osa: Zava loovkirjutaja – lõpp-projekt

> **Eesmärk:** Tutvu mitme agendiga rakendusega, kus neli eriotstarbelist agenti teevad koostööd, et koostada Zava Retail DIY jaoks artikleid kohaliku mudeli abil.

See on töötoa **lõpp-projekt** . See koondab kõik õpitu: SDK integreerimise (3. osa), kohalike andmete otsingu (4. osa), agentide rollikirjeldused (5. osa)ja mitme agendi orkestreerimise (6. osa) – terviklikuks rakenduseks, mis on saadaval keeltes **Python**, **JavaScript**, ja **C##**.

---

## Mida uurid

| Mõiste | Zava Writeri asukoht |
|---------|----------------------------|
| Mudeli ettevalmistamine | Ühine konfiguratsioon valib, laadib alla ja laadib kohaliku mudeli |
| RAG-laadne otsing | Tooteagent otsib kohalikust kataloogist |
| Agentide spetsialiseerumine | 4 eri süsteemiviibaga agenti |
| Vooedastus | Kirjutaja edastab tokeneid reaalajas |
| Struktureeritud üleandmised | Uurija → JSON, toimetaja → JSON-otsus |
| Tagasisideahelad | Toimetaja saab taotleda kuni kahte parandust |

---

## Arhitektuur

Zava loovkirjutaja kasutab **järjestikust töövoogu hindaja juhitud tagasisidega**. Kõigi kolme keele teostused järgivad sama arhitektuuri:

![Zava loovkirjutaja arhitektuur](../../../translated_images/et/part7-zava-architecture.6abd0d700b667bf6.webp)

### Neli agenti

| Agent | Sisend | Väljund | Eesmärk |
|-------|-------|--------|---------|
| **Uurija** | Teema + valikuline tagasiside | `{"web": [{url, name, description}, ...]}` | Kogub taustateavet LLM-i abil |
| **Tooteotsing** | Toote konteksti string | Sobivate toodete loend | LLM-i loodud päringud + märksõnaotsing kohaliku kataloogi põhjal |
| **Kirjutaja** | Uurimistöö + tooted + ülesanne + tagasiside | Voo kaudu edastatav artikli tekst (tükeldatakse kohas `---`) | Koostab reaalajas ajakirjandusliku kvaliteediga artikli |
| **Toimetaja** | Artikkel + kirjutaja enesetagasiside | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Hindab kvaliteeti ja käivitab vajaduse korral uue katse |

### Töövoog

1. **Uurija** saab teema ja koostab struktureeritud uurimismärkmed (JSON-vormingus)
2. **Tooteotsing** otsib kohalikust tootekataloogist LLM-i loodud otsinguterminite abil
3. **Kirjutaja** ühendab uurimistöö, tooted ja ülesande voogedastusega artikliks ning lisab enesetagasiside pärast `---` eraldajat
4. **Toimetaja** vaatab artikli üle ja tagastab JSON-vormingus otsuse:
   - `"accept"` → töövoog lõpeb
   - `"revise"` → tagasiside saadetakse tagasi uurijale ja kirjutajale (kuni 2 korduskatset)

> **Tähtis:** Uurija koostab märkmed mudeli abil; see ei otsi veebist ega kontrolli allikaid. Enne artikli kasutamist kontrolli kõiki fakte ja viiteid. Ka toimetaja otsus on mudeli loodud ega taga kvaliteeti.

Kui toimetaja tagastab vigase JSON-i või tundmatu otsuse, annab töövoog veast teada, selle asemel et käsitleda artiklit heakskiidetuna.

---

## Eeltingimused

- Läbi [6. osa: mitme agendi töövood](part6-multi-agent-workflows.md)
- Toetatud seade ja piisavalt kettaruumi `phi-3.5-mini` mudeli jaoks; näidised laadivad mudeli vajaduse korral alla
- Pythoni teenuse jaoks Python 3.11–3.14; JavaScripti jaoks Node.js 22 või uuem; C# jaoks .NET 10 SDK#

---

## Harjutused

### Harjutus 1 – käivita Zava loovkirjutaja

Vali keel ja käivita rakendus:

<details>
<summary><strong>🐍 Python – FastAPI veebiteenus</strong></summary>

Pythoni versioon töötab kohaliku **veebiteenusena** ja pakub REST API-t. See on töötoa näide, mitte tootmiskeskkonna jaoks karastatud taustateenus.

**Seadistamine (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Seadistamine (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Käivitamine:**
```bash
uvicorn main:app --reload
```

**Testi seda teisest terminalist (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Testi seda teisest terminalist (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Lõpp-punkti deklaratsioonis on `text/event-stream` kuid see väljastab Server-Sent Eventsi asemel reavahetustega eraldatud JSON-i. PowerShell võib vastuse puhverdamisega viivitada. Toimetaja parandused ja lõplik hindamiskirje väljastatakse kumbki eraldi JSON-reana.

</details>

<details>
<summary><strong>📦 JavaScript – Node.js-i CLI</strong></summary>

JavaScripti versioon töötab **CLI-rakendusena**, ning prindib agentide edenemise ja artikli otse konsooli.

**Seadistamine:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Käivitamine:**
```bash
node main.mjs
```

Näed järgmist:
1. Foundry Locali mudeli allalaadimise ja laadimise olek
2. Iga järjestikku töötav agent koos olekuteadetega
3. Artikkel edastatakse konsooli reaalajas
4. Toimetaja heakskiidu/või parandamise otsus

</details>

<details>
<summary><strong>💜 C# – .NET-i konsoolirakendus</strong></summary>

C#-i# versioon töötab **..NET-i konsoolirakendusena** ning kasutab sama töövoogu ja vooedastusega väljundit.

**Seadistamine:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Käivitamine:**
```bash
dotnet run
```

Väljund on sama mustriga nagu JavaScripti versioonis: agentide olekuteated, vooedastusega artikkel ja toimetaja otsus.

</details>

---

### Harjutus 2 – tutvu koodi struktuuriga

Kõigi keelte teostustes on samad loogilised komponendid. Võrdle struktuure:

**Python** (`src/api/`):
| Fail | Eesmärk |
|------|---------|
| `foundry_config.py` | Ühine Foundry Locali haldur, mudel ja klient |
| `orchestrator.py` | Töövoo koordineerimine tagasisideahelaga |
| `main.py` | FastAPI lõpp-punktid (`POST /api/article`) |
| `agents/researcher/researcher.py` | LLM-põhine uurimistöö JSON-väljundiga |
| `agents/product/product.py` | LLM-i loodud päringud + märksõnaotsing |
| `agents/writer/writer.py` | Artikli vooedastusega genereerimine |
| `agents/editor/editor.py` | JSON-põhine heakskiidu/või parandamise otsus |

**JavaScript** (`src/javascript/`):
| Fail | Eesmärk |
|------|---------|
| `foundryConfig.mjs` | Ühine Foundry Locali konfiguratsioon ja allalaadimise olek |
| `main.mjs` | Orkestreerija + CLI sisenemispunkt |
| `researcher.mjs` | LLM-põhine uurimisagent |
| `product.mjs` | LLM-i päringute genereerimine + märksõnaotsing |
| `writer.mjs` | Artikli vooedastusega genereerimine (asünkroonne generaator) |
| `editor.mjs` | JSON-põhine heakskiidu/või parandamise otsus |
| `products.mjs` | Tootekataloogi andmed |

**C##** (`src/csharp/`):
| Fail | Eesmärk |
|------|---------|
| `Program.cs` | Täielik töövoog: mudeli laadimine, agendid, orkestreerija, tagasisideahel |
| `ZavaCreativeWriter.csproj` | .NET 10 projekt Foundry Locali ja OpenAI pakettidega |

> **Märkus kujunduse kohta:** Pythonis on iga agent eraldi failis/kataloogis (sobib suurematele tiimidele). JavaScriptis on iga agent eraldi moodulis (sobib keskmise suurusega projektidele). C#-is# on kõik ühes failis kohalike funktsioonidena (sobib iseseisvatele näidetele). Tootmiskeskkonnas vali muster, mis sobib sinu tiimi tavadega.

---

### Harjutus 3 – jälgi ühist konfiguratsiooni

Kõik töövoo agendid kasutavad üht ja sama Foundry Locali mudeliklienti. Uuri, kuidas see igas keeles seadistatakse:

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

See väljavõte näitab, kuidas aliasest saab laaditud mudel ja kohalik HTTP-klient. Kõik agendid impordivad `client` ja `model_id`; kogu fail käsitleb ka seadistamise nurjumist ning sulgeb sulgemisel kliendi, teenuse, mudeli ja halduri.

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

See väljavõte käivitab teenuse ja valmistab mudeli ette enne kliendi loomist. Kõik agendid impordivad `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# – Program.cs-i algus</strong></summary>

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

Agendifunktsioonid kasutavad jagatud `chatClient` samas failis. Täielik näidis leiab ka käitusaja komponente ehk täitmise pakkujaid, mis võivad riistvaralist kiirendust võimaldada.

</details>

> **Põhimuster:** Vali mudel, laadi see vajaduse korral alla ja laadi enne päringute saatmist. Pythoni näidis käivitab veebiteenuse pärast laadimist; JavaScripti ja C#-i# näidised käivitavad teenuse esmalt. Igaüks kasutab dünaamiliselt määratud teenuse URL-i.

---

### Harjutus 4 – mõista tagasisideahelat

Tagasisideahel teeb selle töövoo „nutikaks“ – toimetaja saab saata töö parandamiseks tagasi. Jälgi loogikat:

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

**Mõtisklusküsimused:**
- Miks on korduskatsete piiriks määratud 2? Mis juhtub, kui seda suurendada?
- Miks saab uurija `researchFeedback` aga kirjutaja saab `editorFeedback`?
- Mis juhtuks, kui toimetaja ütleks alati „paranda“?

---

### Harjutus 5 – muuda agenti

Proovi muuta ühe agendi käitumist ja jälgi, kuidas see töövoogu mõjutab:

| Muudatus | Mida muuta |
|-------------|----------------|
| **Rangem toimetaja** | Muuda toimetaja süsteemiviipa nii, et see taotleks alati vähemalt üht parandust |
| **Pikemad artiklid** | Muuda kirjutaja viip „800–1000 sõna“ väärtuseks „1500–2000 sõna“ |
| **Teised tooted** | Lisa tootekataloogi tooteid või muuda neid |
| **Uus uurimisteema** | Muuda vaikeväärtus `researchContext` teistsuguseks teemaks |
| **Ainult JSON-i tagastav uurija** | Pane uurija tagastama 10 üksuse asemel 3–5 |

> **Nõuanne:** Kuna kõigis kolmes keeles on sama arhitektuur, saad teha sama muudatuse keeles, mida kõige paremini tunned.

---

### Harjutus 6 – lisa viies agent

Laienda töövoogu uue agendiga. Mõned ideed:

| Agent | Asukoht töövoos | Eesmärk |
|-------|-------------------|---------|
| **Faktikontrollija** | Pärast kirjutajat, enne toimetajat | Kontrollib väiteid uurimisandmete põhjal |
| **SEO-optimeerija** | Pärast toimetaja heakskiitu | Lisab metakirjelduse, märksõnad ja URL-i lühinime |
| **Illustraator** | Pärast toimetaja heakskiitu | Loob artikli jaoks pildipäringuid |
| **Tõlkija** | Pärast toimetaja heakskiitu | Tõlgib artikli teise keelde |

**Sammud:**
1. Kirjuta agendi süsteemiviip
2. Loo agendifunktsioon (järgides oma keeles olemasolevat mustrit)
3. Lisa see õigesse kohta orkestreerijas
4. Uuenda väljundi/logimist, et näidata uue agendi panust

---

## Kuidas Foundry Local ja agendid koos töötavad

See rakendus kasutab spetsialiseeritud agentide loomiseks tavalisi vestluskutseid ja sihipäraseid viipasid. Orkestreerimine on kirjutatud rakenduses, seda ei paku agendiraamistik:

| Kiht | Komponent | Roll |
|-------|-----------|------|
| **Käituskeskkond** | Foundry Local | Laadib mudeli alla, haldab seda ja pakub seda kohalikult kasutamiseks |
| **Klient** | OpenAI SDK | Saadab vestluse lõpetamise päringud kohalikku lõpp-punkti |
| **Agent** | Süsteemiviip + vestluskutse | spetsialiseeritud käitumine sihipäraste juhiste abil |
| **Orkestreerija** | Töövoo koordineerija | Haldab andmevoogu, järjestust ja tagasisideahelaid |

Oluline järeldus: samu üldisi orkestreerimise põhimõtteid saab kasutada ka kohaliku lõpp-punktiga. Mudeli võimekus, väljundi kvaliteet ja toetatud API-d võivad pilveteenusest erineda. Eraldi raamistikupõhise lähenemise kohta vt [Foundry Local koos Microsoft Agent Frameworkiga](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Peamised järeldused

| Mõiste | Mida õppisid |
|---------|-----------------|
| Rakenduse arhitektuur | Kuidas korraldada mitme agendiga näidet, kasutades ühist konfiguratsiooni ja eraldi agente |
| Mudeli ettevalmistamine | Kuidas mudelit valida, vahemällu salvestada, laadida ja sellega ühenduda |
| Agentide spetsialiseerumine | Igal neljast agendist on sihipärased juhised ja kindel väljundvorming |
| Vooedastusega genereerimine | Kirjutaja väljastab tokeneid reaalajas, võimaldades tundlikke kasutajaliideseid |
| Tagasisideahelad | Toimetaja juhitud korduskatse võib parandusi taotleda, kuid väljund vajab siiski ülevaatamist |
| Keelteülesed mustrid | Sama arhitektuur töötab Pythonis, JavaScriptis ja C#-is# |
| Kohalik API | Foundry Local pakub kohalikuks järeldamiseks OpenAI-ga ühilduvat lõpp-punkti |

---

## Järgmine samm

Jätka teemaga [8. osa: hindamispõhine arendus](part8-evaluation-led-development.md) et luua oma agentidele süsteemne hindamisraamistik, kasutades kuldstandardiga andmekogumeid, reeglipõhiseid kontrolle ja LLM-i kohtuniku hinnanguid.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->