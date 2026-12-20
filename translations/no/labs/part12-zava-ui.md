![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 12: Bygg et webgrensesnitt for Zava Creative Writer

> **Mål:** Legg til et nettleserbasert grensesnitt for Zava Creative Writer, slik at du kan følge fleragentpipelinjen i sanntid, med aktive statusmerker for agentene og strømmet artikkeltekst, alt levert fra én lokal webserver.

I [Del 7](part7-zava-creative-writer.md) utforsket du Zava Creative Writer som en **CLI-applikasjon** (JavaScript, C#) og et **hodeløst API** (Python). I denne laben kobler du et felles grensesnitt laget med **vanlig HTML/CSS/JavaScript** til hver backend, slik at brukerne kan samhandle med pipelinen i en nettleser i stedet for en terminal.

---

## Dette lærer du

| Mål | Beskrivelse |
|-----------|-------------|
| Servere statiske filer fra en backend | Montere en HTML-/CSS-/JS-katalog ved siden av API-ruten |
| Behandle strømmende NDJSON i nettleseren | Bruke Fetch API med `ReadableStream` for å lese linjedelt JSON |
| Strømmende meldinger | Sammenligne fremdriftsmeldingene fra backendene og kjente forskjeller mellom dem |
| Trinnvise UI-oppdateringer | Oppdatere statusmerker for agenter og strømme artikkeltekst token for token |
| Legge til et HTTP-lag i en CLI-app | Pakke eksisterende orkestreringslogikk inn i en Express-lignende server (JS) eller et minimalt API i ASP.NET Core (C#) |

---

## Arkitektur

Brukergrensesnittet består av ett sett med statiske filer (`index.html`, `style.css`, `app.js`) som deles av alle tre backendene. Hver backend tilbyr de samme to rutene:

![Zava UI-arkitektur – felles grensesnitt med tre backender](../../../images/part12-architecture.svg)

| Rute | Metode | Formål |
|-------|--------|---------|
| `/` | GET | Serverer det statiske brukergrensesnittet |
| `/api/article` | POST | Kjører fleragentpipelinjen og strømmer fremdriftsmeldinger |

Grensesnittet sender en JSON-forespørsel og leser svaret som linjedelt JSON (NDJSON). Den behandler objektlinjer med et `type` felt for å oppdatere riktig panel og ignorerer andre JSON-linjer:

Forespørselens brødtekst inneholder `research`, `products`, og `assignment` strengfelt. Selv om backendene setter medietypen for svaret til `text/event-stream`, bruker de ikke Server-Sent Events-innramming (`data:` linjer og skilletegn med tomme linjer).

Python-backenden sender ut hver fremdriftsmelding og den endelige evalueringsmatrisen på sin egen JSON-linje. Det er ikke bekreftet at de tre backendene oppfører seg identisk.

| Meldingstype | Betydning |
|-------------|---------|
| `message` | Statusoppdatering (f.eks. «Starter oppgaven til researcher-agenten …») |
| `researcher` | Forskningsresultatene er klare |
| `marketing` | Produktresultatene er klare |
| `writer` | Writer startet eller fullførte (inneholder `{ start: true }` eller `{ complete: true }`) |
| `partial` | Ett enkelt strømmet token fra Writer (inneholder `{ text: "..." }`) |
| `editor` | Editorens vurdering er klar |
| `error` | Noe gikk galt |

![Ruting av meldingstyper i nettleseren](../../../images/part12-message-types.svg)

![Strømmesekvens – kommunikasjon mellom nettleser og backend](../../../images/part12-streaming-sequence.svg)

---

## Forutsetninger

- Fullfør [Del 7: Zava Creative Writer](part7-zava-creative-writer.md)
- En støttet Foundry Local-plattform: Windows 11, versjon 24H2 (bygg 26100) eller nyere, eller macOS/Linux på en støttet arkitektur. Se [Foundry Local SDK-referansen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) for plattformdetaljer.
- Kjøretiden for backend-en du planlegger å kjøre: **Python 3.11–3.14**, **Node.js 22 eller nyere**, eller **.NET 10 SDK**.
- Internett-tilgang og nok diskplass til første kjøring. Hver backend bruker SDK-en til å laste ned `phi-3.5-mini` hvis den ikke allerede er bufret; det er ikke nødvendig å installere Foundry Local CLI eller laste ned modellen på forhånd.
- En moderne nettleser (Chrome, Edge, Firefox eller Safari)

---

## Det delte brukergrensesnittet

Før du endrer kode i noen av backendene, bør du utforske grensesnittet som alle tre språksporene skal bruke. Filene ligger i `zava-creative-writer-local/ui/`:

| Fil | Formål |
|------|---------|
| `index.html` | Sidelayout: inndataskjema, statusmerker for agenter, område for artikkelresultat og sammenleggbare detaljpaneler |
| `style.css` | Enkel stil med fargetilstander for statusmerker (venter, kjører, ferdig, feil) |
| `app.js` | Fetch-kall, `ReadableStream` linjeleser og logikk for DOM-oppdatering |

> **Tips:** Åpne `index.html` direkte i nettleseren for å forhåndsvise oppsettet. Ingenting fungerer ennå fordi det ikke finnes noen backend, men du kan se strukturen.

### Slik fungerer strømmeleseren

Følgende utdrag fra `app.js` leser svarets brødtekst bit for bit og deler den ved linjeskift:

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

Hver analysert melding sendes videre til `handleMessage()`, som oppdaterer det relevante DOM-elementet basert på `msg.type`. Les hele funksjonen i `app.js` for å se hvordan den håndterer resten av bufferen når strømmen avsluttes.

---

## Øvelser

### Øvelse 1: Kjør Python-backenden med brukergrensesnittet

Python- (FastAPI-) varianten har allerede et strømmende API-endepunkt. Den eneste endringen er å montere `ui/` katalogen som statiske filer.

**1.1** Gå til Python API-katalogen og installer avhengighetene:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Start serveren:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Åpne `http://localhost:8000`i nettleseren. Du skal se brukergrensesnittet til Zava Creative Writer med tre tekstfelt og en «Generate Article»-knapp.

**1.4** Klikk på **Generate Article** med standardverdiene. Følg med på statusendringer for agentene og artikkelteksten i resultatpanelet. Hvis editoren ber om en revisjon, kjører writer og editor på nytt.

Hvis editoren returnerer ugyldig JSON eller en ukjent beslutning, sender backend-en en feil i stedet for å anta at artikkelen er godkjent.

> **Feilsøking:** Hvis siden viser et JSON-svar i stedet for brukergrensesnittet, må du kontrollere at du kjører den oppdaterte `main.py` som monterer de statiske filene. Endepunktet `/api/article` fungerer fortsatt på den opprinnelige banen; den statiske filmonteringen serverer brukergrensesnittet på alle andre ruter.

**Slik fungerer det:** Den oppdaterte `main.py` legger til én linje nederst:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Dette serverer hver fil fra `zava-creative-writer-local/ui/` som en statisk ressurs, med `index.html` som standarddokument. Ruten `/api/article` POST registreres før den statiske monteringen og får derfor prioritet.

---

### Øvelse 2: Legg til en webserver i JavaScript-varianten

JavaScript-varianten er for øyeblikket en CLI-applikasjon (`main.mjs`). En ny fil, `server.mjs`, pakker inn de samme agentmodulene bak en HTTP-server og serverer det delte brukergrensesnittet.

**2.1** Gå til JavaScript-katalogen og installer avhengighetene:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Start webserveren:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Du skal se:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Åpne `http://localhost:3000` i nettleseren, og klikk på **Generate Article**. JavaScript-backenden serverer det samme brukergrensesnittet; sammenlign statusmeldingene med dem fra Python-backenden.

**Studer koden:** Åpne `server.mjs` og legg merke til disse mønstrene:

- **Servering av statiske filer** bruker Node.js innebygde `http`, `fs`, og `path` moduler uten behov for et eksternt rammeverk.
- **Beskyttelse mot sti-traversering** normaliserer den forespurte banen og kontrollerer at den forblir innenfor `ui/` katalogen.
- **NDJSON-strømming** bruker en `sendLine()` hjelpefunksjon som serialiserer hvert objekt, fjerner interne linjeskift og legger til et avsluttende linjeskift.
- **Agentorkestrering** gjenbruker de eksisterende `researcher.mjs`, `product.mjs`, `writer.mjs`og `editor.mjs` modulene uendret.

<details>
<summary>Viktig kodeutdrag fra server.mjs</summary>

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

### Øvelse 3: Legg til et minimalt API i C# -varianten

C# -varianten er for øyeblikket en konsollapplikasjon. Et nytt prosjekt, `csharp-web`, bruker minimale API-er i ASP.NET Core for å eksponere den samme pipelinen som en webtjeneste.

**3.1** Gå til C# webprosjektet og gjenopprett pakkene:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Kjør webserveren:

```bash
dotnet run
```

```powershell
dotnet run
```

Du skal se:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Åpne `http://localhost:5000` i nettleseren, og klikk på **Generate Article**.

**Studer koden:** Åpne `Program.cs` i `csharp-web` katalogen, og legg merke til følgende:

- Prosjektfilen bruker `Microsoft.NET.Sdk.Web` i stedet for `Microsoft.NET.Sdk`, noe som legger til støtte for ASP.NET Core.
- Statiske filer serveres via `UseDefaultFiles` og `UseStaticFiles` peker på den delte `ui/` katalogen.
- Endepunktet `/api/article` skriver NDJSON-linjer direkte til `HttpContext.Response` og tømmer bufferen etter hver linje for strømming i sanntid.
- All agentlogikk (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) er den samme som i konsollversjonen.

<details>
<summary>Viktig kodeutdrag fra csharp-web/Program.cs</summary>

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

### Øvelse 4: Utforsk statusmerkene for agenter

Nå som du har utforsket brukergrensesnittet, kan du se nærmere på hvordan grensesnittet oppdaterer statusmerkene. Den faktiske fremdriften avhenger av at backend-en, modellen og strømmen fullføres uten feil.

**4.1** Åpne `zava-creative-writer-local/ui/app.js` i redigeringsprogrammet.

**4.2** Finn funksjonen `handleMessage()` . Legg merke til hvordan den tilordner meldingstyper til DOM-oppdateringer:

| Meldingstype | UI-handling |
|-------------|-----------|
| `message` som inneholder «researcher» | Setter Researcher-merket til «Running» |
| `researcher` | Setter Researcher-merket til «Done» og fyller ut panelet for forskningsresultater |
| `marketing` | Setter Product Search-merket til «Done» og fyller ut panelet for produktresultater |
| `writer` med `data.start` | Setter Writer-merket til «Running» og tømmer artikkelresultatet |
| `partial` | Legger token-teksten til artikkelresultatet |
| `writer` med `data.complete` | Setter Writer-merket til «Done» |
| `editor` | Setter Editor-merket til «Done» og fyller ut panelet med tilbakemeldinger fra editoren |

**4.3** Åpne de sammenleggbare panelene «Research Results», «Product Matches» og «Editor Feedback» under artikkelen for å undersøke rå-JSON-en hver agent produserte.

---

### Øvelse 5: Tilpass brukergrensesnittet (Ekstraoppgave)

Prøv én eller flere av disse forbedringene:

**5.1 Legg til en ordtelling.** Når Writer er ferdig, viser du artikkelens ordtelling under resultatpanelet. Du kan beregne den i `handleMessage` når `type === "writer"` og `data.complete` er sann:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Legg til en revisjonsindikator.** Når Editor ber om en revisjon, kjøres pipelinen på nytt. Vis et «Revision 1»- eller «Revision 2»-banner i statuspanelet. Lytt etter en `message` type som inneholder «Revision», og oppdater et nytt DOM-element.

**5.3 Mørk modus.** Legg til en veksleknapp og en `.dark` klasse i `<body>`. Overstyr bakgrunns-, tekst- og panelfarger i `style.css` med en `body.dark` velger.

---

## Sammendrag

| Dette gjorde du | Slik |
|-------------|-----|
| Serverte brukergrensesnittet fra Python-backenden | Monterte `ui/` katalogen med `StaticFiles` i FastAPI |
| La til en HTTP-server i JavaScript-varianten | Opprettet `server.mjs` med Node.js innebygde `http` modul |
| La til et web-API i C# -varianten | Opprettet et nytt `csharp-web` prosjekt med ASP.NET Core-minimal-API-er |
| Leste NDJSON-strømmer i nettleseren | Brukte `fetch()` med `ReadableStream` og JSON-parsing linje for linje |
| Oppdaterte brukergrensesnittet i sanntid | Koblet meldingstyper til DOM-oppdateringer (merker, tekst, sammenleggbare paneler) |

---

## Viktig å ta med seg

1. En **felles statisk frontend** kan fungere med alle backender som bruker samme strømmeprotokoll, noe som understreker verdien av det OpenAI-kompatible API-mønsteret.
2. **JSON avgrenset med linjeskift (NDJSON)** er et enkelt strømmeformat som fungerer direkte med nettleserens `ReadableStream` API.
3. Den **Python-varianten** trengte minst endring fordi den allerede hadde et FastAPI-endepunkt; JavaScript- og C# -variantene trengte en enkel HTTP-innpakning.
4. Ved å holde brukergrensesnittet som **vanlig HTML/CSS/JS** unngår man byggeverktøy, rammeverksavhengigheter og unødvendig kompleksitet for deltakerne på workshopen.
5. De samme agentmodulene (Researcher, Product, Writer, Editor) brukes på nytt uten endringer; bare transportlaget endres.

---

## Videre lesning

| Ressurs | Lenke |
|----------|------|
| MDN: Bruk av lesbare strømmer | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI Static Files | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core Static Files | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON-spesifikasjonen | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Gå videre til [Del 13: Workshopen er fullført](part13-workshop-complete.md) for å få en oppsummering av alt du har bygget gjennom denne workshopen.

---

[← Del 11: Verktøykall](part11-tool-calling.md) | [Del 13: Workshopen er fullført →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->