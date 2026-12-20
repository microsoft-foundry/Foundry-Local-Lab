![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 7: Zava Creative Writer – huipentumasovellus

> **Tavoite:** Tutustu usean agentin sovellukseen, jossa neljä erikoistunutta agenttia tekee yhteistyötä Zava Retailin tee-se-itse-artikkelien luonnostelemiseksi paikallisen mallin avulla.

Tämä on työpajan **huipentumalaboratorio** . Se kokoaa yhteen kaiken oppimasi – SDK-integraation (osassa 3), paikallisten tietojen haun (osassa 4), agenttien persoonat (osassa 5)ja usean agentin orkestroinnin (osassa 6) – kokonaiseksi sovellukseksi, joka on saatavilla kielillä **Python**, **JavaScript**, ja **C#**.

---

## Mihin tutustut

| Käsite | Missä Zava Writerissä |
|---------|----------------------------|
| Mallin valmistelu | Jaettu määritys valitsee, lataa ja ottaa käyttöön paikallisen mallin |
| RAG-tyylinen haku | Tuoteagentti hakee paikallisesta luettelosta |
| Agenttien erikoistuminen | 4 agenttia, joilla on erilliset järjestelmäkehotteet |
| Tulosten suoratoisto | Kirjoittaja tuottaa tunnisteita reaaliajassa |
| Rakenteiset siirrot | Tutkija → JSON, muokkaaja → JSON-päätös |
| Palautesilmukat | Muokkaaja voi pyytää enintään kahta korjauskierrosta |

---

## Arkkitehtuuri

Zava Creative Writer käyttää **peräkkäistä työnkulkua, jossa arvioija ohjaa palautetta**. Kaikissa kolmessa kielitoteutuksessa noudatetaan samaa arkkitehtuuria:

![Zava Creative Writerin arkkitehtuuri](../../../translated_images/fi/part7-zava-architecture.6abd0d700b667bf6.webp)

### Neljä agenttia

| Agentti | Syöte | Tuloste | Tarkoitus |
|-------|-------|--------|---------|
| **Tutkija** | Aihe + valinnainen palaute | `{"web": [{url, name, description}, ...]}` | Kerää taustatutkimusta LLM:n avulla |
| **Tuotehaku** | Tuotekontekstimerkkijono | Luettelo sopivista tuotteista | LLM:n luomat hakulausekkeet + avainsanahaku paikallisesta luettelosta |
| **Kirjoittaja** | Tutkimus + tuotteet + tehtävänanto + palaute | Suoratoistettu artikkeliteksti (jaettuna kohdasta `---`) | Laatii reaaliajassa aikakauslehtitasoisen artikkelin |
| **Muokkaaja** | Artikkeli + kirjoittajan itsearviointi | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Arvioi laatua ja käynnistää tarvittaessa uuden yrityksen |

### Työnkulun vaiheet

1. **Tutkija** saa aiheen ja tuottaa rakenteiset tutkimusmuistiinpanot (JSON-muodossa)
2. **Tuotehaku** hakee paikallisesta tuoteluettelosta LLM:n luomilla hakutermeillä
3. **Kirjoittaja** yhdistää tutkimuksen, tuotteet ja tehtävänannon suoratoistettavaksi artikkeliksi ja lisää itsearvioinnin `---` erottimen jälkeen
4. **Muokkaaja** tarkistaa artikkelin ja palauttaa JSON-muotoisen arvion:
   - `"accept"` → työnkulku päättyy
   - `"revise"` → palaute lähetetään takaisin tutkijalle ja kirjoittajalle (enintään 2 uusintayritystä)

> **Tärkeää:** Tutkija laatii muistiinpanot mallin avulla; se ei hae verkosta eikä tarkista lähteitä. Tarkista kaikki faktat ja viittaukset ennen artikkelin käyttöä. Myös muokkaajan arvio on mallin tuottama eikä takaa laatua.

Jos muokkaaja palauttaa virheellistä JSON-dataa tai tunnistamattoman päätöksen, työnkulku ilmoittaa virheestä sen sijaan, että artikkeli hyväksyttäisiin.

---

## Edellytykset

- Suorita ensin [Osa 6: Usean agentin työnkulut](part6-multi-agent-workflows.md)
- Tuettu laite ja riittävästi levytilaa `phi-3.5-mini` mallille; esimerkit lataavat mallin tarvittaessa
- Python 3.11–3.14 Python-palvelua varten; Node.js 22 tai uudempi JavaScriptiä varten; tai .NET 10 SDK C:tä varten#

---

## Harjoitukset

### Harjoitus 1 – Suorita Zava Creative Writer

Valitse kieli ja suorita sovellus:

<details>
<summary><strong>🐍 Python – FastAPI-verkkopalvelu</strong></summary>

Python-versio toimii paikallisena **verkkopalveluna** jossa on REST-rajapinta. Se on työpajaesimerkki, ei tuotantokäyttöön kovennettu taustajärjestelmä.

**Asennus (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Asennus (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Suoritus:**
```bash
uvicorn main:app --reload
```

**Testaa toisesta pääteikkunasta (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Testaa toisesta pääteikkunasta (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Päätepiste määrittää `text/event-stream` mutta lähettää rivinvaihdolla eroteltua JSON-dataa Server-Sent Events -tapahtumien sijaan. PowerShell saattaa puskuroida vastauksen. Muokkaajan korjaukset ja lopulliset arviointitietueet näkyvät kukin omilla JSON-riveillään.

</details>

<details>
<summary><strong>📦 JavaScript – Node.js CLI</strong></summary>

JavaScript-versio toimii **CLI-sovelluksena**, ja tulostaa agenttien edistymisen ja artikkelin suoraan konsoliin.

**Asennus:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Suoritus:**
```bash
node main.mjs
```

Näet seuraavaa:
1. Foundry Local -mallin latauksen ja käyttöönoton tila
2. Kukin agentti suoritetaan vuorollaan tilaviestien kanssa
3. Artikkeli suoratoistetaan konsoliin reaaliajassa
4. muokkaajan hyväksymis-/tai korjauspäätös

</details>

<details>
<summary><strong>💜 C# – .NET-konsolisovellus</strong></summary>

C# versio toimii **..NET-konsolisovelluksena** ja käyttää samaa työnkulkua sekä tulosten suoratoistoa.

**Asennus:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Suoritus:**
```bash
dotnet run
```

Tuloste noudattaa samaa kaavaa kuin JavaScript-versiossa: agenttien tilaviestit, suoratoistettava artikkeli ja muokkaajan arvio.

</details>

---

### Harjoitus 2 – Tutustu koodin rakenteeseen

Kaikissa kielitoteutuksissa on samat loogiset osat. Vertaa rakenteita:

**Python** (`src/api/`):
| Tiedosto | Tarkoitus |
|------|---------|
| `foundry_config.py` | Jaettu Foundry Local -hallinta, malli ja asiakasohjelma |
| `orchestrator.py` | Työnkulun koordinointi palautesilmukalla |
| `main.py` | FastAPI-päätepisteet (`POST /api/article`) |
| `agents/researcher/researcher.py` | LLM-pohjainen tutkimus JSON-tulosteella |
| `agents/product/product.py` | LLM:n luomat hakulausekkeet + avainsanahaku |
| `agents/writer/writer.py` | Artikkelin suoratoistettu luonti |
| `agents/editor/editor.py` | JSON-pohjainen hyväksymis-/tai korjauspäätös |

**JavaScript** (`src/javascript/`):
| Tiedosto | Tarkoitus |
|------|---------|
| `foundryConfig.mjs` | Jaettu Foundry Local -määritys ja latauksen tila |
| `main.mjs` | Orkestroija + CLI:n käynnistyspiste |
| `researcher.mjs` | LLM-pohjainen tutkija-agentti |
| `product.mjs` | LLM:n hakulausekkeiden luonti + avainsanahaku |
| `writer.mjs` | Artikkelin suoratoistettu luonti (asynkroninen generaattori) |
| `editor.mjs` | JSON-muotoinen hyväksymis-/tai korjauspäätös |
| `products.mjs` | Tuoteluettelon tiedot |

**C#** (`src/csharp/`):
| Tiedosto | Tarkoitus |
|------|---------|
| `Program.cs` | Koko työnkulku: mallin käyttöönotto, agentit, orkestroija ja palautesilmukka |
| `ZavaCreativeWriter.csproj` | .NET 10 -projekti, jossa on Foundry Local- ja OpenAI-paketit |

> **Suunnitteluhuomautus:** Pythonissa kukin agentti on omassa tiedostossaan/hakemistossa (sopii suurille tiimeille). JavaScriptissä on yksi moduuli agenttia kohti (sopii keskikokoisiin projekteihin). C# koko toteutus on yhdessä tiedostossa paikallisine funktioineen (sopii itsenäisiin esimerkkeihin). Tuotannossa valitse tiimisi käytäntöihin sopiva malli.

---

### Harjoitus 3 – Jäljitä jaettu määritys

Kaikilla työnkulun agenteilla on yhteinen Foundry Local -malliasiakas. Tutki, miten se määritetään kussakin kielessä:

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

Tämä ote näyttää, miten aliaksesta muodostetaan ladattu malli ja paikallinen HTTP-asiakas. Kaikki agentit tuovat moduulit `client` ja `model_id`; koko tiedosto käsittelee myös määrityksen epäonnistumista ja sulkee asiakkaan, palvelun, mallin ja hallinnan sammutuksen yhteydessä.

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

Tämä ote käynnistää palvelun ja valmistelee mallin ennen asiakkaan muodostamista. Kaikki agentit tuovat moduulin `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# – Program.cs-tiedoston alku</strong></summary>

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

Agenttifunktiot käyttävät samaa `chatClient` samassa tiedostossa. Koko esimerkki myös selvittää suoritusympäristön tarjoajat, jotka ovat laitteistokiihdytyksen mahdollistavia ajonaikaisia komponentteja.

</details>

> **Keskeinen toimintamalli:** Valitse malli, lataa se tarvittaessa ja ota se käyttöön ennen pyyntöjen lähettämistä. Python-esimerkki käynnistää verkkopalvelunsa lataamisen jälkeen; JavaScript- ja C# -esimerkit käynnistävät palvelunsa ensin. Kaikki käyttävät dynaamisesti määritettyä palvelun URL-osoitetta.

---

### Harjoitus 4 – Ymmärrä palautesilmukka

Palautesilmukka tekee tästä työnkulusta ”älykkään” – muokkaaja voi lähettää työn takaisin korjattavaksi. Jäljitä logiikkaa:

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

**Pohdittavaa:**
- Miksi uusintayritysten rajaksi on asetettu 2? Mitä tapahtuu, jos kasvatat sitä?
- Miksi tutkija saa `researchFeedback` mutta kirjoittaja saa `editorFeedback`?
- Mitä tapahtuisi, jos muokkaaja sanoisi aina ”korjaa”?

---

### Harjoitus 5 – Muokkaa agenttia

Kokeile muuttaa yhden agentin toimintaa ja tarkkaile, miten se vaikuttaa työnkulkuun:

| Muutos | Mitä muutetaan |
|-------------|----------------|
| **Tiukempi muokkaaja** | Muuta muokkaajan järjestelmäkehotetta niin, että se pyytää aina vähintään yhtä korjauskierrosta |
| **Pidemmät artikkelit** | Muuta kirjoittajan kehotteen sanamäärä ”800–1000 sanasta” muotoon ”1500–2000 sanaa” |
| **Eri tuotteet** | Lisää tuotteita tuoteluetteloon tai muokkaa niitä |
| **Uusi tutkimusaihe** | Muuta oletusarvoinen `researchContext` toiseksi aiheeksi |
| **Vain JSON-dataa palauttava tutkija** | Muuta tutkija palauttamaan 10 kohdetta 3–5 kohteen sijaan |

> **Vinkki:** Koska kaikissa kolmessa kielessä käytetään samaa arkkitehtuuria, voit tehdä saman muutoksen sillä kielellä, jota osaat parhaiten.

---

### Harjoitus 6 – Lisää viides agentti

Laajenna työnkulkua uudella agentilla. Tässä muutamia ideoita:

| Agentti | Kohta työnkulussa | Tarkoitus |
|-------|-------------------|---------|
| **Faktojen tarkistaja** | Kirjoittajan jälkeen, ennen muokkaajaa | Tarkista väitteet tutkimustietojen perusteella |
| **Hakukoneoptimoinnin asiantuntija** | Muokkaajan hyväksynnän jälkeen | Lisää metakuvaus, avainsanat ja URL-tunniste |
| **Kuvittaja** | Muokkaajan hyväksynnän jälkeen | Luo artikkelia varten kuvakehotteita |
| **Kääntäjä** | Muokkaajan hyväksynnän jälkeen | Käännä artikkeli toiselle kielelle |

**Vaiheet:**
1. Kirjoita agentin järjestelmäkehote
2. Luo agenttifunktio (noudattaen kielesi nykyistä toteutustapaa)
3. Lisää se orkestroijaan oikeaan kohtaan
4. Päivitä tulosteen/kirjaus niin, että uuden agentin osuus näkyy

---

## Foundry Localin ja agenttien yhteistyö

Tässä sovelluksessa käytetään tavallisia chat-kutsuja ja kohdennettuja kehotteita erikoistuneiden agenttien luomiseen. Orkestrointi toteutetaan sovelluksessa, eikä sitä tarjoa agenttikehys:

| Taso | Komponentti | Rooli |
|-------|-----------|------|
| **Suoritusympäristö** | Foundry Local | Lataa, hallinnoi ja tarjoaa mallin paikallisesti |
| **Asiakasohjelma** | OpenAI SDK | Lähettää chat completion -pyynnöt paikalliseen päätepisteeseen |
| **Agentti** | Järjestelmäkehote + chat-kutsu | kohdennettujen ohjeiden avulla toteutettu erikoistunut toiminta |
| **Orkestroija** | Työnkulun koordinaattori | Hallinnoi tietovirtaa, järjestystä ja palautesilmukoita |

Keskeinen oivallus: samoja yleisiä orkestrointi-ideoita voidaan käyttää paikallisen päätepisteen kanssa. Mallin ominaisuudet, tulosten laatu ja tuetut rajapinnat voivat poiketa pilvipalvelusta. Erillinen kehysperustainen lähestymistapa esitellään tässä: [Foundry Local ja Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Keskeiset opit

| Käsite | Mitä opit |
|---------|-----------------|
| Sovelluksen arkkitehtuuri | Miten rakennetaan usean agentin esimerkki, jossa on jaettu määritys ja erilliset agentit |
| Mallin valmistelu | Miten malli valitaan, tallennetaan välimuistiin, otetaan käyttöön ja siihen yhdistetään |
| Agenttien erikoistuminen | Jokaisella neljästä agentista on kohdennetut ohjeet ja tietty tulostemuoto |
| Suoratoistettu generointi | Kirjoittaja tuottaa tunnisteita reaaliajassa, mikä mahdollistaa responsiiviset käyttöliittymät |
| Palautesilmukat | Muokkaajan käynnistämä uusintayritys voi pyytää korjauksia, mutta tulos on silti tarkistettava |
| Eri kielten yhteiset mallit | Sama arkkitehtuuri toimii Pythonilla, JavaScriptillä ja C:llä# |
| Paikallinen API | Foundry Local tarjoaa paikallista päättelyä varten OpenAI-yhteensopivan päätepisteen |

---

## Seuraava vaihe

Siirry seuraavaksi osaan [Osa 8: Arviointilähtöinen kehitys](part8-evaluation-led-development.md) ja rakenna agenteillesi järjestelmällinen arviointikehys, jossa käytetään kultaisia tietojoukkoja, sääntöpohjaisia tarkistuksia ja LLM-tuomarin pisteytystä.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->