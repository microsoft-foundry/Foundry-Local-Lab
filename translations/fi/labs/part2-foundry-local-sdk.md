![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 2: Foundry Local SDK:n syväsukellus

> **Tavoite:** Käytä Foundry Local SDK:ta paikallisten mallien etsimiseen ja hallintaan sekä selvitä, milloin kannattaa käyttää paikallista verkkopalvelua.

## Yleiskatsaus

Osassa 1 käytit Foundry Localin komentorivikäyttöliittymää (CLI) mallien tutkimiseen. Nyt voit tehdä saman sovelluksesta ohjelmistokehityspaketin avulla (SDK). Ajattele SDK:ta sovelluksesi osana, joka valmistelee mallin; sen jälkeen keskustelukoodisi voi käyttää mallia kysymyksiin vastaamiseen.

Tutustut mallin elinkaareen Pythonilla, JavaScriptillä tai C#. Valitse yksi kieli ja tee harjoitukset omaan tahtiisi. Täydellinen API-dokumentaatio löytyy [nykyisestä SDK-viitedokumentaatiosta](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .

## Oppimistavoitteet

Tämän harjoituksen päätteeksi osaat:

- Selittää CLI:n ja SDK:n erot.
- Alustaa hallintaolion ja etsiä malleja sen luettelosta.
- Kuvailla mallin lataamisen, käyttöönoton ja vapauttamisen erot.
- Selittää aliakset, laitteistovariantit ja suorituspalveluntarjoajat.
- Valita natiivin päättelyn ja valinnaisen paikallisen verkkopalvelun välillä.

---

## Edellytykset

Suorita ensin [Osa 1](part1-getting-started.md). Käytä työpajan esimerkeissä Python-versiota 3.11–3.14, Node.js-versiota 22 tai uudempaa tai .NET 10 SDK:ta. Pythonin versioväli huomioi myös myöhemmissä harjoituksissa käytettävän Agent Framework -riippuvuuden.

CLI on hyödyllinen luettelon tutkimiseen, mutta nykyinen SDK ei edellytä CLI:n asentamista sovelluksen loppukäyttäjän laitteelle. Tarvitset internetyhteyden ensimmäisten pakettien, mallien ja mahdollisesti suorituspalveluntarjoajien lataamiseen.

> **Huomautus:** Työpajan C# projekti kohdistuu .NET 10:een, joka on pitkäaikaisen tuen versio. .NET 9:n tuki päättyi 10. marraskuuta 2026; katso [.NETin elinkaari](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Käsite: SDK ja CLI

Molemmat työkalut hallitsevat paikallisia malleja, mutta ne palvelevat eri tarpeita. Käytä CLI:tä vuorovaikutteisesti; käytä SDK:ta, kun ohjelmasi tarvitsee hallita malleja itse.

| Tehtävä | CLI | SDK |
|------|-----|-----|
| Etsi malleja | `foundry model list` | Selaa hallintaolion luetteloa |
| Lataa malli | `foundry model download <alias>` | Lataa malli malliolion kautta |
| Tarkastele palvelinta | `foundry server status` | Käynnistä valinnainen verkkopalvelu ja lue sen URL-osoitteet |
| Suorita päättely | CLI-komennot | Natiivi, prosessin sisäinen päättely tai paikallinen OpenAI-yhteensopiva päätepiste |

Ohjaustaso **valmistelee mallin: etsii sen, lataa sen ja ottaa sen käyttöön tai vapauttaa sen. Tiedonsiirtotaso** hoitaa päättelyn: lähettää kehotteen ja vastaanottaa tuotetun vastauksen. Natiivi päättely ei tarvitse HTTP-palvelinta; ulkoinen päättely-SDK käyttää valinnaista paikallista verkkopalvelua. **tiedonsiirtotaso** hoitaa päättelyn: lähettää kehotteen ja vastaanottaa tuotetun vastauksen. Natiivi päättely ei tarvitse HTTP-palvelinta; ulkoinen päättely-SDK käyttää valinnaista paikallista verkkopalvelua.

---

## Laboratorioharjoitukset

### Harjoitus 1: Asenna SDK

Käytä työpajaprojektin riippuvuustiedostoa sen sijaan, että yhdistäisit eri SDK-sukupolvien koodia. Tarkista työkopiosi tiedostoista, mitä versioita siihen on asennettu.

<details>
<summary><h3>🐍 Python</h3></summary>

Luo virtuaaliympäristö ja aktivoi se repositorion juuresta:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Käytä macOS:ssä tai Linuxissa seuraavaa:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Nykyinen paketti on `foundry-local-sdk`, joka tuodaan nimellä `foundry_local_sdk`. Vanhaan SDK:hon kuuluvat vanhat `foundry_local` tuonti ja alustava konstruktori; katso [siirto-opas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Työpajan `package.json` lukitsee version `foundry-local-sdk` 2.5.0. JavaScriptin v2-lähdekoodi on hakemistossa [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); vanhempi `sdk/js` hakemisto kuvaa vanhaa toteutusta. Älä sekoita eri pääversioiden esimerkkejä.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Uudessa projektissa [nykyinen SDK-viitedokumentaatio](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) käyttää `Microsoft.AI.Foundry.Local`. Alustakohtaiset projektiasetukset, suoritustunniste ja valinnaiset Linuxin GPU-riippuvuudet ovat tärkeitä: noudata kyseistä dokumentaatiota ja [virallista verkkopalveluprojektia](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)sen sijaan, että kopioisit vanhan WinML-pakettiversioalueen. Sivulla [NuGet-paketin tiedot](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) luetellaan julkaistut versiot.

> **Huomautus:** Virallisen esimerkin projektimääritys saattaa itse kohdistua .NET 9:ään. Tarkista kohdeversio ja muokkaa se tuettuun kehykseen ennen projektin käyttämistä uutena projektina; varmista toiminta omalla alustallasi.

</details>

### Harjoitus 2: Tutki luetteloa

Luettelo **sisältää SDK:n käytettävissä olevat mallit; se ei tarkoita, että kaikki mallit olisi ladattu. Aloita kielesi lyhyestä pikaoppaasta** nykyisessä SDK-viitedokumentaatiossa [nykyisessä SDK-viitedokumentaatiossa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Se luo hallintaolion ja luettelee mallit ottamatta yhtäkään käyttöön.

| Kieli | Alustus ja luettelo |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, sitten `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, sitten `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, sitten `FoundryLocalManager.Instance.GetCatalogAsync()` ja `ListModelsAsync()` |

Pythonin singleton-olion käyttö on osa nykyistä Python-API:a. JavaScriptin versiossa 2.5.0 käytä hallintaoliota, jonka palauttaa `create()` ja vapauta se, kun olet valmis.

<details>
<summary><h3>🐍 Python</h3></summary>

Tallenna tämä esimerkki nimellä `inspect_catalog.py` sijaintiin `python`, ja suorita sitten `python inspect_catalog.py` kyseisestä hakemistosta:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**Odotettu tulos:** Näkyviin tulevat lukumäärä ja enintään kymmenen aliasta. Tämä luettelointi ei lataa yhtäkään mallia. Hallintaolio suljetaan, vaikka luettelointi epäonnistuisi.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Kokeile tätä kokonaista JavaScript 2.5.0 -esimerkkiä asennettuasi työpajan riippuvuudet. Tallenna se nimellä `inspect-catalog.mjs` sijaintiin `javascript`, ja suorita sitten `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**Odotettu tulos:** Näet aliasten lukumäärän, valitun tunnuksen sekä kyseisen aliaksen varianttien tunnukset ja saatavilla olevat metatiedot. Lukumäärä ja kentät vaihtelevat laitteen ja luettelon mukaan. Jos alias puuttuu, valitse jokin luettelosta `foundry model list`. Luettelon tarkastelu ei lataa mallia. Tämä esimerkki noudattaa [versioitua JavaScriptin malli-API:a](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) ja [metatietotyyppejä](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Tiedostossa [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)lisää seuraava heti kohdan `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Suorita `dotnet run chat` jälkeen `csharp`. **Odotettu tulos:** Lukumäärä ja enintään kymmenen aliasta näkyvät ennen kuin esimerkki jatkaa valitun mallin lataamiseen ja käyttöönottoon. Tämä koodikatkelma lisätään olemassa olevaan metodiin; se ei ole itsenäinen ohjelma.

</details>

Voit tarkastella eri raitojen metatietoja käyttämällä `foundry model info phi-3.5-mini` ja `foundry model list --variants` sen sijaan, että käyttäisit vanhan `FoundryModelInfo` API:n kenttiä.

### Harjoitus 3: Lataa, ota käyttöön ja vapauta

Seuraa nyt mallin matkaa. Välimuisti **on levyllä olevaa tallennustilaa; käyttöönotto siirtää valitun mallin ajonaikaiseen ympäristöön päättelyä varten. Vapauttaminen poistaa mallin muistista, mutta ei poista välimuistiin ladattua kopiota.** on levyllä olevaa tallennustilaa; käyttöönotto siirtää valitun mallin ajonaikaiseen ympäristöön päättelyä varten. Vapauttaminen poistaa mallin muistista, mutta ei poista välimuistiin ladattua kopiota.

1. Valitse alias kohteesta `foundry model list` tai SDK:n luettelosta. Malli **alias** on lyhyt nimi, kuten `phi-4-mini`, `phi-3.5-mini`, tai `qwen2.5-0.5b`.
2. Hae malliolio käyttämällä `manager.catalog.get_model(alias)` Pythonissa, `await manager.catalog.getModel(alias)` JavaScriptissä tai `await catalog.GetModelAsync(alias)` C#.
3. Varmista, että haku onnistui. Lataa malli tarvittaessa ja ota se sitten käyttöön. Vapauta se käytön jälkeen ja siivoa resurssit.

Lue kokonainen keskusteluesimerkki vastaavasta työpajan esimerkistä: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)tai [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Osa 3 opastaa sen suorittamisessa. Python- ja JavaScript-esimerkit käyttävät siivoukseen `finally` ; C# -esimerkki vapauttaa mallin normaalissa suorituksessa, joten lisää virhetilanteet huomioiva siivous, kun muokkaat sitä.

| Vaihe | Python | JavaScript | C# |
|------|--------|------------|----|
| Lataa | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Ota käyttöön | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Vapauta | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Nämä ovat yksittäisiä toimintoja vaiheessa 2 hankitulle mallioliolle, eivät itsenäisiä ohjelmia. Ladattu kopio säilyy välimuistissa vapauttamisen jälkeen, joten sen voi ottaa uudelleen käyttöön myöhemmällä suorituskerralla.

Kokeile ensin koko elinkaarta CLI:llä; vaihda alias, jos se ei ole käytettävissä:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Odotettu tulos:** Malli näkyy välimuistissa myös vapauttamisen jälkeen. Ensimmäinen lataus voi kestää jonkin aikaa. Nämä komennot hallitsevat CLI:n taustapalvelua; SDK-sovellukset hallitsevat omaa prosessinsisäistä ajonaikaista ympäristöään, ja niiden asetukset tai välimuistin sijainnit voivat olla erilaiset. Älä oleta, että taustapalvelun ladattujen mallien luettelo on sama kuin SDK-sovelluksen luettelo. Katso [CLI-viitedokumentaatio](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Voit tarkastella samaa elinkaarta SDK:lla käyttämällä alla olevan harjoituksen 5 kokonaista JavaScript-esimerkkiä. Se tarkistaa välimuistissa olevat ja käyttöön otetut mallit oman hallintaolionsa kautta ennen toimintoa ja sen jälkeen.

> **Vinkki:** Ensimmäinen lataus voi kestää useita minuutteja ja vaatia huomattavasti levytilaa. Saatavuus, mallien koko ja yhteensopiva laitteisto voivat muuttua, joten tarkista ajantasainen luettelo sen sijaan, että luottaisit kiinteään listaan. Ylävirran [projekti](https://github.com/microsoft/Foundry-Local) kuvailee malliperheitä, kuten GPT-OSS, Qwen, DeepSeek, Mistral ja Phi; kaikki mallit tai variantit eivät ole saatavilla kaikilla laitteilla.

### Harjoitus 4: Ymmärrä variantit ja laitteisto

Variantti **on tiettyä ajonaikaista ympäristöä tai laitetta varten valmisteltu malli. Suorituspalveluntarjoaja** yhdistää päättelyn laitteistoon, kuten suorittimeen, näytönohjaimeen tai NPU:hun. Alias antaa SDK:n valita sopivan saatavilla olevan variantin; se ei takaa tiettyä laitetta tai parasta suorituskykyä kaikissa kokoonpanoissa. **suorituspalveluntarjoaja** (EP) yhdistää päättelyn laitteistoon, kuten suorittimeen, näytönohjaimeen tai NPU:hun. Alias antaa SDK:n valita sopivan saatavilla olevan variantin; se ei takaa tiettyä laitetta tai parasta suorituskykyä kaikissa kokoonpanoissa.

Suorita `foundry model list --variants` ja `foundry model info <alias>` tarkastellaksesi saatavilla olevia vaihtoehtoja. SDK-kohtaiset metatiedot ja valintamenetelmät löytyvät asennetun version viitedokumentaatiosta.

Metatietojen avulla voit vertailla mallin tehtävää, kokoa, lisenssiä ja saatavilla olevia variantteja ennen lataamista. Tarkista nämä tiedot ajantasaisesta luettelosta; keskusteluun sopiva malli ei välttämättä sovellu puheen litterointiin tai työkalujen kutsumiseen.

Nykyinen [päättelyn integrointiopas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) sisältää esimerkeissään suorituspalveluntarjoajien rekisteröinnin. Laitteistotuki ja käyttöönotto vaihtelevat alustan ja pakettiversion mukaan. Älä oleta, että erillinen WinML-paketti tarvitaan tai että tietty NPU-palveluntarjoaja on käytettävissä: tarkista virallisen projektin määritys ja laitteesi saatavilla olevat palveluntarjoajat.

### Harjoitus 5: Natiivi päättely vai paikallinen HTTP?

Natiivi päättely suoritetaan sovellusprosessissa. Se on hyvä lähtökohta, kun vain kyseinen sovellus tarvitsee mallia. Opas [natiivista keskustelusta](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) sisältää ajantasaiset kokonaiset esimerkit kaikille kielille.

Paikallinen verkkopalvelu tarjoaa OpenAI-yhteensopivan REST-päätepisteen. Käytä sitä, kun OpenAI SDK:n tai muun HTTP-asiakasohjelman täytyy kutsua mallia. Käynnistä palvelu ennen sille määritetyn URL-osoitteen lukemista ja lisää loppuun `/v1` OpenAI-asiakasohjelmaa varten osassa 3 esitetyllä tavalla. Dynaamisesti määritetty portti estää olettamasta, että tietty kiinteä portti olisi vapaa.

> **Huomautus:** JavaScript SDK 2.5.0 käyttää natiivissa esimerkissä alla `ChatSession` . Sen vanhempi suora `ChatClient` on vanhentunut, ja sen vastausmuoto on erilainen. Katso [natiivisen keskustelun opas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Kokeile natiivia suoratoistoa ja SDK:n elinkaaren tarkastelua yhdessä. Tallenna tämä kokonainen JavaScript 2.5.0 -esimerkki nimellä `native-lifecycle.mjs` sijaintiin `javascript` ja suorita `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**Odotettu tulos:** Teksti saapuu osissa. Vapauttamisen jälkeen malli ei enää näy tämän hallintaolion käyttöön otettujen mallien joukossa, mutta se säilyy välimuistissa. Luetteloissa voi näkyä myös muita malleja. Tämä esimerkki ei käynnistä verkkopalvelua. Jos laitteesi tarvitsee suorituspalveluntarjoajan lisämäärityksiä, katso [virallinen integrointiopas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Vianmääritys:** Natiivin generoinnin mallin kontekstivälimuisti voi vaatia huomattavasti muistia. Jos muistin varaaminen epäonnistuu, sulje muita paljon muistia käyttäviä sovelluksia tai kokeile pienempää mallia, kuten `qwen2.5-0.5b`, vaihtamalla aliasta. Tulokset ja muistivaatimukset vaihtelevat mallin ja laitteen mukaan.

Python ja C# oppijat voivat seurata täydellisiä esimerkkejä oppaassa [natiivin chatin opas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), ja verrata sitten tuloksia osan 3 HTTP-esimerkkiin.

### Harjoitus 6: Tarkista malliversiot ja luettelon päivitykset

Saatavilla olevien mallien luettelo muuttuu ajan mittaan. Lisää JavaScript 2.5.0:n luetteloharjoituksessa seuraava koodi sen jälkeen, kun olet hakenut `model` verrataksesi valittua versiota luettelon uusimpaan vastaavaan versioon:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Odotettu tulos:** Tunnukset voivat olla samat tai erilaiset. Näin tarkistetaan SDK:n luettelon metatiedot; se ei pakota päivittämään luetteloa, lataamaan tai ottamaan mallia käyttöön eikä päivittämään sitä uudempaan versioon. Tarkista versio, koko, lisenssi ja yhteensopivuus laitteiston kanssa, ennen kuin valitset toisen version. Menetelmä on dokumentoitu lähteessä [versioitu luettelo](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Vanha Pythonin `refresh_catalog()`, `is_model_upgradeable()`, ja `upgrade_model()` esimerkit koskevat vanhentunutta rajapintaa. Tarkista asennetun version [nykyinen viiteopas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ja siirtymisopas, ennen kuin yrität päivittää luettelon tai mallin nimenomaisesti; tässä harjoituksessa ei väitetä vastaavan julkisen toiminnon olevan käytettävissä ilman varmennettua rajapintaa.

### Harjoitus 7: Vertaa päättelymallia

Kokeile toista laitteellasi saatavilla olevaa chat-mallin aliasta. Jos luettelossa on `phi-4-mini-reasoning` laitteistollesi sopiva malli, vertaa sitä toiseen saatavilla olevaan chat-malliin käyttämällä samaa matematiikkakysymystä. Microsoftin [mallikortissa](https://huggingface.co/microsoft/Phi-4-mini-reasoning) kuvataan sen painottavan matemaattista päättelyä.

Tarkistettuasi esimerkiksi aliakset kohteessa `foundry model list`, suorita seuraava erikseen:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Odotettu tulos:** Vertaa vastauksia lukuun 391 ja tarkkaile vastausaikaa sekä tulosteen pituutta. Mallit voivat antaa erilaisia tai virheellisiä vastauksia. Päättelymalli voi sisältää mallikohtaisia merkkejä; älä oleta, että kaikki mallit tuovat päättelyn esiin tai käyttävät samoja tunnisteita. Jos päättelymallin alias ei ole käytettävissä, vertaa sen sijaan kahta saatavilla olevaa chat-mallia.

Jos mallia ei löydy tai se ei lataudu, luettele mallit uudelleen ja kokeile yhteensopivaa versiota. Tarkista [CLI-viiteopas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) sekä asennetun versiosi SDK-viiteopas ennen laitteistoasetusten muuttamista.

---

## Keskeiset opit

| Käsite | Mitä opit |
|---------|------------------|
| Luettelo ja välimuisti | Saatavilla olevat mallit ja ladatut mallit ovat eri luetteloita. |
| Elinkaari | Etsi → lataa → ota käyttöön → käytä → poista muistista. |
| Aliakset | Lyhyiden nimien avulla on helppo valita sopiva, laitteella saatavilla oleva versio. |
| Natiivi ja REST | Prosessin sisäinen päättely ei vaadi verkkopalvelua; OpenAI-yhteensopivat asiakkaat käyttävät valinnaista paikallista päätepistettä. |
| Versiot | SDK:n eri sukupolvissa on erilaiset rajapinnat; käytä asennettua pakettiasi vastaavia esimerkkejä. |

## Resurssit

- [SDK:n nykyinen viiteopas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK:n siirtymisopas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Inference SDK -integrointi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Natiivin chatin täydennykset](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Seuraavat vaiheet

Jatka osaan [Osa 3: SDK:n käyttö OpenAI:n kanssa](part3-sdk-and-apis.md) yhdistääksesi OpenAI-asiakkaan paikalliseen malliin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->