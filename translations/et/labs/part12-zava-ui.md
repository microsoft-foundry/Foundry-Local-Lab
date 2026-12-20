![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 12: Zava Creative Writeri veebiliidese loomine

> **Eesmärk:** Lisage Zava Creative Writerile brauseripõhine kasutajaliides, et saaksite jälgida mitme agendiga töövoo käivitamist reaalajas: agentide olekumärgid ja voogedastatav artikli tekst kuvatakse ühes kohalikus veebiserveris.

Osa [7](part7-zava-creative-writer.md) tutvusite Zava Creative Writeriga kui **CLI-rakendusega** (JavaScript, C#) ja **peata API-ga** (Python). Selles laboris ühendate ühise **tavalise HTML-i/CSS-i/JavaScripti** kasutajaliidese iga taustaprogrammiga, et kasutajad saaksid töövooga suhelda brauseri, mitte terminali kaudu.

---

## Mida õpite

| Eesmärk | Kirjeldus |
|-----------|-------------|
| Staatiliste failide esitamine taustaprogrammist | HTML-i/CSS-i/JS-i kataloogi ühendamine API marsruudi kõrvale |
| NDJSON-voo kasutamine brauseris | Fetch API kasutamine koos `ReadableStream` reavahetustega eraldatud JSON-i lugemiseks |
| Voogedastatavad sõnumid | Taustaprogrammide edenemissõnumite ja teadaolevate erinevuste võrdlemine |
| Kasutajaliidese järkjärguline värskendamine | Agentide olekumärkide värskendamine ja artikli teksti voogedastamine tokenhaaval |
| HTTP-kihi lisamine CLI-rakendusele | Olemasoleva orkestreerimisloogika pakkimine Expressi-laadse serveri sisse (JS) või ASP.NET Core'i minimaalne API (C#) |

---

## Arhitektuur

Kasutajaliides koosneb ühest staatiliste failide komplektist (`index.html`, `style.css`, `app.js`) mida kasutavad kõik kolm taustaprogrammi. Iga taustaprogramm pakub samu kahte marsruuti:

![Zava kasutajaliidese arhitektuur — ühine kasutajaliides kolme taustaprogrammiga](../../../images/part12-architecture.svg)

| Marsruut | Meetod | Eesmärk |
|-------|--------|---------|
| `/` | GET | Esitab staatilise kasutajaliidese |
| `/api/article` | POST | Käivitab mitme agendiga töövoo ja voogedastab edenemissõnumeid |

Kasutajaliides saadab JSON-keha ja loeb vastust reavahetustega eraldatud JSON-ina (NDJSON). See töötleb objektiridu, millel on `type` väli õige paneeli värskendamiseks, ning eirab muid JSON-ridu:

Päringu keha sisaldab `research`, `products`, ja `assignment` string-välju. Kuigi taustaprogrammid määravad vastuse meediatüübiks `text/event-stream`, ei kasuta need Server-Sent Events vormingut (`data:` ridu ja tühjade ridade eraldajaid).

Pythoni taustaprogramm väljastab iga edenemissõnumi ja lõpliku hindamistulemuste massiivi eraldi JSON-reana. Kolme taustaprogrammi käitumise identsust pole kontrollitud.

| Sõnumi tüüp | Tähendus |
|-------------|---------|
| `message` | Olekuvärskendus (nt „Uurija agendi ülesande käivitamine...”) |
| `researcher` | Uurimistulemused on valmis |
| `marketing` | Tooteotsingu tulemused on valmis |
| `writer` | Kirjutaja käivitati või lõpetas (sisaldab `{ start: true }` või `{ complete: true }`) |
| `partial` | Kirjutaja üks voogedastatud token (sisaldab `{ text: "..." }`) |
| `editor` | Toimetaja otsus on valmis |
| `error` | Midagi läks valesti |

![Sõnumitüübi marsruutimine brauseris](../../../images/part12-message-types.svg)

![Voogedastuse järjestus — brauseri ja taustaprogrammi suhtlus](../../../images/part12-streaming-sequence.svg)

---

## Eeltingimused

- Läbitud [Osa 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Toetatud Foundry Locali platvorm: Windows 11, versioon 24H2 (järk 26100) või uuem, või macOS/või toetatud arhitektuuriga Linux. Vaadake [Foundry Local SDK viitedokumentatsiooni](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) platvormide üksikasjade kohta.
- Käivitatava taustaprogrammi käituskeskkond: **Python 3.11–3.14**, **Node.js 22 või uuem**, või **.NET 10 SDK**.
- Internetiühendus ja piisavalt kettaruumi esimeseks käivituseks. Iga taustaprogramm kasutab SDK-d allalaadimiseks `phi-3.5-mini` kui see pole juba vahemällu salvestatud; Foundry Locali CLI installimine ega mudeli eellaadimine pole vajalik.
- Kaasaegne veebibrauser (Chrome, Edge, Firefox või Safari)

---

## Ühine kasutajaliides

Enne taustaprogrammi koodi muutmist uurige veidi kasutajaliidest, mida kasutavad kõigi kolme keele juhised. Failid asuvad kataloogis `zava-creative-writer-local/ui/`:

| Fail | Eesmärk |
|------|---------|
| `index.html` | Lehe paigutus: sisestusvorm, agentide olekumärgid, artikli väljundiala ja ahendatavad üksikasjapaneelid |
| `style.css` | Minimaalne kujundus olekumärgi värvitoimingutega (ootel, käib, valmis, viga) |
| `app.js` | Fetchi kutse, `ReadableStream` ridade lugeja ja DOM-i värskendamise loogika |

> **Nõuanne:** Avage `index.html` otse brauseris, et paigutuse eelvaadet vaadata. Midagi veel ei tööta, kuna taustaprogrammi pole, kuid näete struktuuri.

### Kuidas voo lugeja töötab

Järgnev väljavõte failist `app.js` loeb vastuse keha osade kaupa ja jagab selle reavahetuste kohalt:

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

Iga parsitud sõnum saadetakse funktsioonile `handleMessage()`, mis värskendab asjakohast DOM-i elementi vastavalt väärtusele `msg.type`. Vaadake tervet funktsiooni failis `app.js` et näha, kuidas see käsitleb voo lõppemise järel allesjäänud puhvrit.

---

## Harjutused

### Harjutus 1: käivitage Pythoni taustaprogramm koos kasutajaliidesega

Pythoni (FastAPI) variandil on voogedastusega API lõpp-punkt juba olemas. Ainus muudatus on kataloogi ühendamine staatiliste failidena. `ui/` kausta

**1.1** Liikuge Pythoni API kataloogi ja installige sõltuvused:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Käivitage server:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Avage brauseris aadress `http://localhost:8000`. Näete Zava Creative Writeri kasutajaliidest kolme tekstivälja ja nupuga „Generate Article”.

**1.4** Klõpsake nuppu **Generate Article** vaikeväärtustega. Jälgige agentide oleku muutumist ja artikli teksti väljundpaneelil. Kui toimetaja palub muudatust, käivituvad kirjutaja ja toimetaja uuesti.

Kui toimetaja tagastab vigase JSON-i või tundmatu otsuse, saadab taustaprogramm vea ega eelda, et artikkel on heaks kiidetud.

> **Tõrkeotsing:** Kui lehel kuvatakse kasutajaliidese asemel JSON-vastus, veenduge, et käivitate uuendatud `main.py` versiooni, mis ühendab staatilised failid. Lõpp-punkt `/api/article` töötab endiselt algsel teel; staatiliste failide ühendus esitab kasutajaliidese kõigil muudel marsruutidel.

**Kuidas see töötab:** Uuendatud `main.py` lisab allossa ühe rea:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

See esitab kõik failid kataloogist `zava-creative-writer-local/ui/` staatiliste varadena, kusjuures `index.html` on vaikeleht. Marsruut `/api/article` POST registreeritakse enne staatiliste failide ühendamist, seega on sellel eesõigus.

---

### Harjutus 2: lisage JavaScripti variandile veebiserver

JavaScripti variant on praegu CLI-rakendus (`main.mjs`). Uus fail `server.mjs`pakib samad agendimoodulid HTTP-serveri taha ja esitab ühise kasutajaliidese.

**2.1** Liikuge JavaScripti kataloogi ja installige sõltuvused:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Käivitage veebiserver:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Peaksite nägema:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Avage `http://localhost:3000` brauseris ja klõpsake nuppu **Generate Article**. JavaScripti taustaprogramm esitab sama kasutajaliidese; võrrelge selle olekusõnumeid Pythoni taustaprogrammi omadega.

**Tutvuge koodiga:** Avage `server.mjs` ja pange tähele olulisi mustreid:

- **Staatiliste failide esitamine** kasutab Node.js-i sisseehitatud mooduleid `http`, `fs`, ja `path` mooduleid, ilma et oleks vaja välist raamistikku.
- **Teekondade läbimise kaitse** normaliseerib päringus oleva tee ja kontrollib, et see jääb `ui/` kataloogi piiresse.
- **NDJSON-i voogedastus** kasutab `sendLine()` abifunktsiooni, mis serialiseerib iga objekti, eemaldab sisemised reavahetused ja lisab lõppu reavahetuse.
- **Agentide orkestreerimine** kasutab olemasolevaid `researcher.mjs`, `product.mjs`, `writer.mjs`, ja `editor.mjs` mooduleid muutmata kujul.

<details>
<summary>Oluline väljavõte failist server.mjs</summary>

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

### Harjutus 3: lisage C# variandile minimaalne API

C# variant on praegu konsoolirakendus. Uus projekt `csharp-web`kasutab ASP.NET Core'i minimaalseid API-sid sama töövoo veebiteenusena avaldamiseks.

**3.1** Liikuge C# veebiprojekti ja taastage paketid:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Käivitage veebiserver:

```bash
dotnet run
```

```powershell
dotnet run
```

Peaksite nägema:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Avage `http://localhost:5000` brauseris ja klõpsake nuppu **Generate Article**.

**Tutvuge koodiga:** Avage `Program.cs` kataloogis `csharp-web` ja pange tähele järgmist:

- Projektifail kasutab `Microsoft.NET.Sdk.Web` selle asemel `Microsoft.NET.Sdk`, mis lisab ASP.NET Core'i toe.
- Staatilisi faile esitatakse funktsiooni `UseDefaultFiles` kaudu ning `UseStaticFiles` on suunatud ühisele `ui/` kataloogile.
- Lõpp-punkt `/api/article` kirjutab NDJSON-read otse voogu `HttpContext.Response` ja tühjendab selle pärast iga rida, et tagada reaalajas voogedastus.
- Kogu agentide loogika (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) on sama nagu konsooliversioonis.

<details>
<summary>Oluline väljavõte failist csharp-web/Program.cs</summary>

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

### Harjutus 4: uurige agentide olekumärke

Nüüd, kui olete kasutajaliidesega tutvunud, vaadake, kuidas kasutajaliides olekumärke värskendab. Tegelik edenemine sõltub sellest, kas taustaprogramm, mudel ja voog töötavad edukalt lõpuni.

**4.1** Avage `zava-creative-writer-local/ui/app.js` redaktoris.

**4.2** Leidke funktsioon `handleMessage()` . Pange tähele, kuidas see seostab sõnumitüübid DOM-i värskendustega:

| Sõnumi tüüp | Kasutajaliidese toiming |
|-------------|-----------|
| `message` sisaldab „researcher” | Määrab uurija märgi väärtuseks „Käib” |
| `researcher` | Määrab uurija märgi väärtuseks „Valmis” ja täidab uurimistulemuste paneeli |
| `marketing` | Määrab tooteotsingu märgi väärtuseks „Valmis” ja täidab tootevastete paneeli |
| `writer` koos `data.start` | Määrab kirjutaja märgi väärtuseks „Käib” ja tühjendab artikli väljundi |
| `partial` | Lisab tokeni teksti artikli väljundisse |
| `writer` koos `data.complete` | Määrab kirjutaja märgi väärtuseks „Valmis” |
| `editor` | Määrab toimetaja märgi väärtuseks „Valmis” ja täidab toimetaja tagasiside paneeli |

**4.3** Avage artikli all ahendatavad paneelid „Uurimistulemused”, „Tootevasted” ja „Toimetaja tagasiside”, et uurida iga agendi loodud töötlemata JSON-i.

---

### Harjutus 5: kohandage kasutajaliidest (Lisaväljakutse)

Proovige üht või mitut järgmistest täiendustest:

**5.1 Lisage sõnade arv.** Pärast kirjutaja töö lõpetamist kuvage väljundpaneeli all artikli sõnade arv. Saate selle arvutada funktsioonis `handleMessage` kui `type === "writer"` ja `data.complete` on tõesed:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Lisage korduskatse indikaator.** Kui toimetaja palub muudatust, käivitatakse töövoog uuesti. Kuvage olekupaneelil bänner „Revision 1” või „Revision 2”. Kuulake tüüpi `message` mis sisaldab „Revision”, ja värskendage uut DOM-i elementi.

**5.3 Tume režiim.** Lisage lülitusnupp ja klass `.dark` elemendile `<body>`. Muutke faili `style.css` sees tausta, teksti ja paneelide värve, kasutades `body.dark` valijat.

---

## Kokkuvõte

| Mida tegite | Kuidas |
|-------------|-----|
| Esitasite kasutajaliidese Pythoni taustaprogrammist | Ühendasite kataloogi `ui/` funktsiooniga `StaticFiles` FastAPI-s |
| Lisate JavaScripti variandile HTTP-serveri | Lõite `server.mjs` Node.js-i sisseehitatud moodulit kasutades `http` mooduli |
| Lisati veebi-API C# variandile | Loodi uus `csharp-web` projekt ASP.NET Core’i minimaalsete API-dega |
| Brauseris kasutati voogedastusega NDJSON-i | Kasutati `fetch()` koos `ReadableStream` ja JSON-i reahaaval parsimisega |
| Kasutajaliidest uuendati reaalajas | Sõnumitüübid vastendati DOM-i uuendustega (märgised, tekst ja ahendatavad paneelid) |

---

## Peamised tähelepanekud

1. Ühine **staatiline kasutajaliides** saab töötada mis tahes taustsüsteemiga, mis kasutab sama voogedastusprotokolli, kinnitades OpenAI-ga ühilduva API-mustri väärtust.
2. **Reavahetusega eraldatud JSON (NDJSON)** on lihtne voogvorming, mis töötab brauseri `ReadableStream` API-ga.
3. See **Pythoni variant** vajas kõige vähem muudatusi, sest sellel oli juba FastAPI lõpp-punkt; JavaScripti ja C# variandid vajasid kerget HTTP-ümbrist.
4. Kasutajaliidese hoidmine **puhtas HTML-is/CSS-is/JS-is** väldib ehitustööriistu, raamistikusõltuvusi ja töötoas osalejate jaoks lisakeerukust.
5. Samu agendimooduleid (Uurija, tootejuht, kirjutaja, toimetaja) kasutatakse muutmata kujul; muutub ainult transpordikiht.

---

## Lisalugemist

| Ressurss | Link |
|----------|------|
| MDN: loetavate voogude kasutamine | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI staatilised failid | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core’i staatilised failid | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON-i spetsifikatsioon | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Jätka jaotisega [13. osa: töötuba on lõppenud](part13-workshop-complete.md) et saada kokkuvõte kõigest, mida oled selle töötoa jooksul loonud.

---

[← 11. osa: tööriistade kasutamine](part11-tool-calling.md) | [13. osa: töötuba on lõppenud →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->