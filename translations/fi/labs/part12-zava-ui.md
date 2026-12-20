![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 12: Verkkokäyttöliittymän rakentaminen Zava Creative Writerille

> **Tavoite:** Lisää Zava Creative Writeriin selainpohjainen käyttöliittymä, jotta voit seurata moniagenttiputken toimintaa reaaliajassa. Näet agenttien tilamerkit ja artikkelin tekstin suoratoistona, ja kaikki tarjotaan yhdeltä paikalliselta verkkopalvelimelta.

Osassa [7](part7-zava-creative-writer.md) tutustuit Zava Creative Writeriin **komentorivisovelluksena** (JavaScript, C#) ja **käyttöliittymättömänä API-rajapintana** (Python). Tässä harjoituksessa yhdistät kaikille taustajärjestelmille yhteisen **tavallisen HTML:n/CSS:n/JavaScriptin** käyttöliittymän, jotta käyttäjät voivat käyttää putkea selaimella päätteen sijaan.

---

## Mitä opit

| Tavoite | Kuvaus |
|-----------|-------------|
| Staattisten tiedostojen tarjoaminen taustajärjestelmästä | Liitä API-reitin rinnalle/HTML-/CSS- ja JS-hakemisto |
| NDJSON-suoratoiston käsittely selaimessa | Fetch API:n käyttäminen `ReadableStream` rivinvaihdolla erotetun JSONin lukemiseen |
| Suoratoistoviestit | Taustajärjestelmien edistymisviestien ja tunnettujen erojen vertailu |
| Käyttöliittymän asteittaiset päivitykset | Agenttien tilamerkkien päivittäminen ja artikkelin tekstin suoratoisto tunnus kerrallaan |
| HTTP-kerroksen lisääminen komentorivisovellukseen | Olemassa olevan orkestrointilogiikan kääriminen Express-tyyliseen palvelimeen (JS) tai ASP.NET Coren minimaaliseen API:in (C#) |

---

## Arkkitehtuuri

Käyttöliittymä koostuu yhdestä staattisten tiedostojen kokonaisuudesta, (`index.html`, `style.css`, `app.js`) jota kaikki kolme taustajärjestelmää käyttävät. Kukin taustajärjestelmä tarjoaa samat kaksi reittiä:

![Zava-käyttöliittymän arkkitehtuuri — yhteinen käyttöliittymä ja kolme taustajärjestelmää](../../../images/part12-architecture.svg)

| Reitti | Menetelmä | Tarkoitus |
|-------|--------|---------|
| `/` | GET | Tarjoaa staattisen käyttöliittymän |
| `/api/article` | POST | Suorittaa moniagenttiputken ja suoratoistaa edistymisviestejä |

Käyttöliittymä lähettää JSON-rungon ja lukee vastauksen rivinvaihdolla erotettuna JSONina (NDJSON). Se käsittelee oliorivit, joissa on `type` kenttä oikean paneelin päivittämistä varten, ja ohittaa muut JSON-rivit:

Pyynnön runko sisältää kentät `research`, `products`ja `assignment` . Vaikka taustajärjestelmät asettavat vastauksen mediatyypiksi `text/event-stream`, ne eivät käytä Server-Sent Events -kehystystä (`data:` rivejä ja tyhjän rivin erottimia).

Python-taustajärjestelmä lähettää jokaisen edistymisviestin ja lopullisen arviointitaulukon omalla JSON-rivillään. Kolmen taustajärjestelmän ei ole varmistettu toimivan keskenään identtisesti.

| Viestin tyyppi | Merkitys |
|-------------|---------|
| `message` | Tilapäivitys (esim. ”Käynnistetään tutkija-agentin tehtävä...”) |
| `researcher` | Tutkimustulokset ovat valmiit |
| `marketing` | Tuotehaun tulokset ovat valmiit |
| `writer` | Kirjoittaja aloitti tai lopetti (sisältää `{ start: true }` tai `{ complete: true }`) |
| `partial` | Kirjoittajan yksittäinen suoratoistettu tunnus (sisältää `{ text: "..." }`) |
| `editor` | Toimittajan arvio on valmis |
| `error` | Jokin meni pieleen |

![Viestityyppien reititys selaimessa](../../../images/part12-message-types.svg)

![Suoratoiston vaiheet — selaimen ja taustajärjestelmän välinen viestintä](../../../images/part12-streaming-sequence.svg)

---

## Edellytykset

- Suorita [Osa 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Tuettu Foundry Local -alusta: Windows 11, versio 24H2 (koontiversio 26100) tai uudempi, tai macOS/Linux tuetulla arkkitehtuurilla. Katso [Foundry Local SDK -viitteestä](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) lisätietoja alustoista.
- Ajonaikainen ympäristö taustajärjestelmälle, jota aiot käyttää: **Python 3.11–3.14**, **Node.js 22 tai uudempi**, tai **.NET 10 SDK**.
- Internet-yhteys ja riittävästi levytilaa ensimmäistä suoritusta varten. Kukin taustajärjestelmä käyttää SDK:ta lataamaan `phi-3.5-mini` mallin, jos sitä ei ole jo välimuistissa. Foundry Local CLI:n asentamista tai mallin ennakkolataamista ei vaadita.
- Nykyaikainen verkkoselain (Chrome, Edge, Firefox tai Safari)

---

## Yhteinen käyttöliittymä

Ennen kuin kosket minkään taustajärjestelmän koodiin, tutustu hetki käyttöliittymään, jota kaikissa kolmessa kieliversiossa käytetään. Tiedostot sijaitsevat hakemistossa `zava-creative-writer-local/ui/`:

| Tiedosto | Tarkoitus |
|------|---------|
| `index.html` | Sivun asettelu: syöttölomake, agenttien tilamerkit, artikkelin tulosalue ja avattavat tietopaneelit |
| `style.css` | Yksinkertainen tyylitys tilamerkkien väritiloilla (odottaa, käynnissä, valmis, virhe) |
| `app.js` | Fetch-kutsu, `ReadableStream` rivien lukija ja DOM-päivityslogiikka |

> **Vinkki:** Avaa `index.html` suoraan selaimessasi esikatsellaksesi asettelua. Mikään ei vielä toimi, koska taustajärjestelmää ei ole, mutta näet käyttöliittymän rakenteen.

### Miten suoratoiston lukija toimii

Seuraava ote tiedostosta `app.js` lukee vastausrungon paloittain ja jakaa sen rivinvaihtojen kohdalta:

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

Jokainen jäsennetty viesti välitetään funktiolle `handleMessage()`, joka päivittää oikean DOM-elementin kohteen perusteella `msg.type`. Lue koko funktio tiedostosta `app.js` nähdäksesi, miten se käsittelee jäljellä olevan puskurin suoratoiston päätyttyä.

---

## Harjoitukset

### Harjoitus 1: Python-taustajärjestelmän käyttöliittymän käynnistäminen

Pythonin (FastAPI) versiossa on jo suoratoistoa käyttävä API-päätepiste. Ainoa muutos on `ui/` hakemiston liittäminen staattisiksi tiedostoiksi.

**1.1** Siirry Python API -hakemistoon ja asenna riippuvuudet:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Käynnistä palvelin:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Avaa selaimessasi osoite `http://localhost:8000`. Näet Zava Creative Writer -käyttöliittymän, jossa on kolme tekstikenttää ja ”Luo artikkeli” -painike.

**1.4** Napsauta **Luo artikkeli** käyttäen oletusarvoja. Seuraa agenttien tilamuutoksia ja artikkelin tekstiä tulospaneelissa. Jos toimittaja pyytää korjausta, kirjoittaja ja toimittaja suorittavat tehtävän uudelleen.

Jos toimittaja palauttaa virheellistä JSONia tai tunnistamattoman päätöksen, taustajärjestelmä lähettää virheen sen sijaan, että olettaisi artikkelin olevan hyväksytty.

> **Vianmääritys:** Jos sivulla näkyy käyttöliittymän sijasta JSON-vastaus, varmista, että käytössäsi on päivitetty `main.py` , joka liittää staattiset tiedostot. Myös `/api/article` päätepiste toimii edelleen alkuperäisessä polussaan; staattisten tiedostojen liitos tarjoaa käyttöliittymän kaikilla muilla reiteillä.

**Miten se toimii:** Päivitetty `main.py` lisää loppuun yhden rivin:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Tämä tarjoaa kaikki tiedostot hakemistosta `zava-creative-writer-local/ui/` staattisina resursseina, ja oletussivuna käytetään tiedostoa `index.html` . `/api/article` POST-reitti rekisteröidään ennen staattisten tiedostojen liitosta, joten se on etusijalla.

---

### Harjoitus 2: Verkkopalvelimen lisääminen JavaScript-versioon

JavaScript-versio on tällä hetkellä komentorivisovellus (`main.mjs`). Uusi tiedosto `server.mjs`käärii samat agenttimoduulit HTTP-palvelimen taakse ja tarjoaa yhteisen käyttöliittymän.

**2.1** Siirry JavaScript-hakemistoon ja asenna riippuvuudet:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Käynnistä verkkopalvelin:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Näet seuraavan:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Avaa `http://localhost:3000` selaimessasi ja napsauta painiketta **Luo artikkeli**. JavaScript-taustajärjestelmä tarjoaa saman käyttöliittymän; vertaa sen tilaviestejä Python-taustajärjestelmän viesteihin.

**Tutustu koodiin:** Avaa `server.mjs` ja pane merkille keskeiset toimintamallit:

- **Staattisten tiedostojen tarjoaminen** käyttää Node.js:n sisäänrakennettuja `http`, `fs`ja `path` moduuleja ilman ulkoista kehystä.
- **Polun läpikulkuhyökkäysten torjunta** normalisoi pyydetyn polun ja varmistaa, että se pysyy hakemiston `ui/` sisällä.
- **NDJSON-suoratoisto** käyttää apufunktiota `sendLine()` , joka sarjallistaa kunkin olion, poistaa sisäiset rivinvaihdot ja lisää loppuun rivinvaihdon.
- **Agenttien orkestrointi** käyttää uudelleen olemassa olevia `researcher.mjs`, `product.mjs`, `writer.mjs`- ja `editor.mjs` moduuleja muuttamattomina.

<details>
<summary>Keskeinen ote tiedostosta server.mjs</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### Harjoitus 3: Minimaalisen API:n lisääminen C# -versioon

C# versio on tällä hetkellä konsolisovellus. Uusi projekti `csharp-web`käyttää ASP.NET Coren minimaalisia API-rajapintoja saman putken tarjoamiseen verkkopalveluna.

**3.1** Siirry C# verkkoprojektiin ja palauta paketit:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Käynnistä verkkopalvelin:

```bash
dotnet run
```

```powershell
dotnet run
```

Näet seuraavan:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Avaa `http://localhost:5000` selaimessasi ja napsauta painiketta **Luo artikkeli**.

**Tutustu koodiin:** Avaa `Program.cs` hakemistossa `csharp-web` ja pane merkille seuraavat asiat:

- Projektitiedosto käyttää `Microsoft.NET.Sdk.Web` sijasta `Microsoft.NET.Sdk`, mikä lisää ASP.NET Core -tuen.
- Staattiset tiedostot tarjotaan käyttämällä `UseDefaultFiles` -toimintoa, ja `UseStaticFiles` osoittaa yhteiseen `ui/` hakemistoon.
- -päätepiste kirjoittaa NDJSON-rivit suoraan kohteeseen `/api/article` ja tyhjentää puskurin jokaisen rivin jälkeen reaaliaikaista suoratoistoa varten. `HttpContext.Response` Kaikki agenttien logiikka
- on sama kuin konsoliversiossa. (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) Keskeinen ote

<details>
<summary>hakemiston tiedostosta csharp-web/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### Harjoitus 4: Tutustu agenttien tilamerkkeihin

Nyt kun olet tutustunut käyttöliittymään, katso, miten käyttöliittymä päivittää tilamerkkejä. Todellinen edistyminen riippuu siitä, että taustajärjestelmä ja malli toimivat ja suoratoisto päättyy onnistuneesti.

**4.1** Avaa tiedosto `zava-creative-writer-local/ui/app.js` editorissasi.

**4.2** Etsi `handleMessage()` funktio. Huomaa, miten se yhdistää viestityypit DOM-päivityksiin:

| Viestin tyyppi | Käyttöliittymän toiminto |
|-------------|-----------|
| `message` sisältää sanan ”researcher” | Asettaa tutkijan tilamerkiksi ”Käynnissä” |
| `researcher` | Asettaa tutkijan tilamerkiksi ”Valmis” ja täyttää tutkimustulospaneelin |
| `marketing` | Asettaa tuotehaun tilamerkiksi ”Valmis” ja täyttää tuoteosumien paneelin |
| `writer` ja `data.start` | asettaa kirjoittajan tilamerkiksi ”Käynnissä” ja tyhjentää artikkelin tulosteen |
| `partial` | Lisää tunnuksen tekstin artikkelin tulosteeseen |
| `writer` ja `data.complete` | asettaa kirjoittajan tilamerkiksi ”Valmis” |
| `editor` | Asettaa toimittajan tilamerkiksi ”Valmis” ja täyttää toimittajan palautepaneelin |

**4.3** Avaa artikkelin alapuolelta avattavat ”Tutkimustulokset”-, ”Tuoteosumat”- ja ”Toimittajan palaute” -paneelit ja tarkastele kunkin agentin tuottamaa raakaa JSONia.

---

### Harjoitus 5: Mukauta käyttöliittymää (Lisätehtävä)

Kokeile yhtä tai useampaa seuraavista parannuksista:

**5.1 Lisää sanamäärä.** Kun kirjoittaja on valmis, näytä artikkelin sanamäärä tulospaneelin alla. Voit laskea sen tiedostossa `handleMessage` kun `type === "writer"` ja `data.complete` on tosi:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Lisää korjausilmaisin.** Kun toimittaja pyytää korjausta, putki suoritetaan uudelleen. Näytä tilapaneelissa ilmoitus ”Korjaus 1” tai ”Korjaus 2”. Kuuntele `message` tyyppiä, joka sisältää sanan ”Revision”, ja päivitä uusi DOM-elementti.

**5.3 Tumma tila.** Lisää vaihtopainike ja `.dark` luokka tiedostoon `<body>`. Määritä tausta-, teksti- ja paneelivärit uudelleen tiedostossa `style.css` käyttäen `body.dark` valitsinta.

---

## Yhteenveto

| Mitä teit | Miten |
|-------------|-----|
| Tarjosit käyttöliittymän Python-taustajärjestelmästä | Liitit `ui/` hakemiston käyttämällä `StaticFiles` FastAPIssa |
| Lisäsit JavaScript-versioon HTTP-palvelimen | Loit `server.mjs` käyttäen Node.js:n sisäänrakennettua `http` moduulia |
| Lisätty verkkosovellusliittymä C-# varianttiin | Luotu uusi `csharp-web` projekti ASP.NET Coren minimaalisilla API-rajapinnoilla |
| Käytetty selaimessa suoratoistettavaa NDJSON-dataa | Käytetty `fetch()` sekä `ReadableStream` rivi riviltä tehtävää JSON-jäsennystä |
| Käyttöliittymä päivitetty reaaliajassa | Yhdistetty viestityypit DOM-päivityksiin (tunnisteet, teksti, kutistettavat paneelit) |

---

## Keskeiset huomiot

1. Jaettu **staattinen käyttöliittymä** voi toimia minkä tahansa saman suoratoistoprotokollan kanssa keskustelevan taustajärjestelmän kanssa, mikä korostaa OpenAI-yhteensopivan API-mallin arvoa.
2. **Rivinvaihdolla eroteltu JSON (NDJSON)** on suoratoistoon sopiva yksinkertainen muoto, jota selain tukee natiivisti `ReadableStream` API:a.
3. Python- **variantti** vaati vähiten muutoksia, koska siinä oli jo FastAPI-päätepiste; JavaScript- ja C-# variantit tarvitsivat ohuen HTTP-kääreen.
4. Käyttöliittymän pitäminen **pelkkänä HTML:nä/CSS:nä/ja JS:nä** välttää koontityökalut, kehysriippuvuudet ja työpajan osallistujille aiheutuvan lisämonimutkaisuuden.
5. Samoja agenttimoduuleja (Tutkija, tuotevastaava, kirjoittaja, toimittaja) käytetään uudelleen muuttamattomina; vain siirtokerros vaihtuu.

---

## Lisälukemista

| Resurssi | Linkki |
|----------|------|
| MDN: luettavien virtojen käyttö | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI:n staattiset tiedostot | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Coren staattiset tiedostot | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON-määritys | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Jatka kohtaan [Osa 13: työpaja valmis](part13-workshop-complete.md) yhteenveto kaikesta, mitä olet rakentanut tämän työpajan aikana.

---

[← Osa 11: työkalujen kutsuminen](part11-tool-calling.md) | [Osa 13: työpaja valmis →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->