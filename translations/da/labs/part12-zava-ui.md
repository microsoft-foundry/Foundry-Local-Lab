![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 12: Bygning af en webgrænseflade til Zava Creative Writer

> **Mål:** Tilføj en browserbaseret grænseflade til Zava Creative Writer, så du kan følge pipelineforløbet med flere agenter i realtid, med live-statusmærker for agenter og streamet artikeltekst, alt sammen leveret fra én lokal webserver.

I [del 7](part7-zava-creative-writer.md) undersøgte du Zava Creative Writer som en **CLI-applikation** (JavaScript, C#) og et **headless API** (Python). I denne øvelse forbinder du en fælles **vanilla HTML/CSS/JavaScript** brugergrænseflade til hver backend, så brugerne kan interagere med pipelinen via en browser i stedet for en terminal.

---

## Det lærer du

| Mål | Beskrivelse |
|-----------|-------------|
| Servering af statiske filer fra en backend | Montér en HTML/CSS/JS-mappe sammen med din API-rute |
| Behandling af streamet NDJSON i browseren | Brug Fetch API med `ReadableStream` til at læse linjeafgrænset JSON |
| Streamede meddelelser | Sammenlign backendernes statusmeddelelser og deres kendte forskelle |
| Trinvise UI-opdateringer | Opdatér agenternes statusmærker, og stream artikelteksten token for token |
| Tilføj et HTTP-lag til en CLI-app | Pak den eksisterende orkestreringslogik ind i en Express-lignende server (JS) eller ASP.NET Core minimal API (C#) |

---

## Arkitektur

Brugergrænsefladen består af ét sæt statiske filer (`index.html`, `style.css`, `app.js`) som deles af alle tre backends. Hver backend eksponerer de samme to ruter:

![Zava UI-arkitektur — fælles brugergrænseflade med tre backends](../../../images/part12-architecture.svg)

| Rute | Metode | Formål |
|-------|--------|---------|
| `/` | GET | Serverer den statiske brugergrænseflade |
| `/api/article` | POST | Kører pipelinen med flere agenter og streamer statusmeddelelser |

Brugergrænsefladen sender en JSON-forespørgsel og læser svaret som linjeafgrænset JSON (NDJSON). Den behandler objektlinjer med et `type` felt for at opdatere det korrekte panel og ignorerer andre JSON-linjer:

Forespørgslens indhold omfatter `research`, `products`, og `assignment` strengfelter. Selvom backenderne angiver svartypen som `text/event-stream`, bruger de ikke Server-Sent Events-indramning (`data:` linjer og skilletegn for tomme linjer).

Python-backenden udsender hver statusmeddelelse og det endelige evalueringsarray på sin egen JSON-linje. Det er ikke blevet verificeret, at de tre backends opfører sig identisk.

| Meddelelsestype | Betydning |
|-------------|---------|
| `message` | Statusopdatering (f.eks. "Starter researcher-agentens opgave...") |
| `researcher` | Forskningsresultaterne er klar |
| `marketing` | Produktsøgeresultaterne er klar |
| `writer` | Writer er startet eller afsluttet (indeholder `{ start: true }` eller `{ complete: true }`) |
| `partial` | Et enkelt streamet token fra Writer (indeholder `{ text: "..." }`) |
| `editor` | Editors vurdering er klar |
| `error` | Noget gik galt |

![Meddelelsestype-routing i browseren](../../../images/part12-message-types.svg)

![Streamsekvens — kommunikation mellem browser og backend](../../../images/part12-streaming-sequence.svg)

---

## Forudsætninger

- Gennemfør [del 7: Zava Creative Writer](part7-zava-creative-writer.md)
- En understøttet Foundry Local-platform: Windows 11, version 24H2 (build 26100) eller nyere, eller macOS/Linux på en understøttet arkitektur. Se [Foundry Local SDK-referencen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) for oplysninger om platforme.
- Det runtime-miljø, der kræves af den backend, du vil køre: **Python 3.11–3.14**, **Node.js 22 eller nyere**, eller **.NET 10 SDK**.
- Internetadgang og tilstrækkelig diskplads til første kørsel. Hver backend bruger SDK'et til at downloade `phi-3.5-mini` hvis den ikke allerede er i cachen; det er ikke nødvendigt at installere Foundry Local CLI eller hente modellen på forhånd.
- En moderne webbrowser (Chrome, Edge, Firefox eller Safari)

---

## Den fælles brugergrænseflade

Brug et øjeblik på at udforske den brugergrænseflade, som alle tre sprogspor bruger, før du ændrer backend-kode. Filerne ligger i `zava-creative-writer-local/ui/`:

| Fil | Formål |
|------|---------|
| `index.html` | Sidelayout: inputformular, statusmærker for agenter, område til artikeloutput og sammenklappelige detaljepaneler |
| `style.css` | Minimal styling med farvetilstande for statusmærker (venter, kører, færdig, fejl) |
| `app.js` | Fetch-kald, `ReadableStream` linjelæser og DOM-opdateringslogik |

> **Tip:** Åbn `index.html` direkte i browseren for at få vist layoutet. Intet fungerer endnu, fordi der ikke er nogen backend, men du kan se strukturen.

### Sådan fungerer streamlæseren

Det følgende uddrag fra `app.js` læser svarindholdet stykke for stykke og opdeler det ved linjeskift:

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

Hver fortolket meddelelse sendes videre til `handleMessage()`, som opdaterer det relevante DOM-element ud fra `msg.type`. Læs hele funktionen i `app.js` for at se, hvordan den håndterer den resterende buffer, når streamen slutter.

---

## Øvelser

### Øvelse 1: Kør Python-backenden med brugergrænsefladen

Python-varianten med (FastAPI) har allerede et API-endpoint til streaming. Den eneste ændring er at montere `ui/` mappen som statiske filer.

**1.1** Gå til Python API-mappen, og installér afhængighederne:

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

**1.3** Åbn `http://localhost:8000`i browseren. Du bør se Zava Creative Writer-brugergrænsefladen med tre tekstfelter og en knap med teksten "Generate Article".

**1.4** Klik på **Generate Article** med standardværdierne. Hold øje med ændringer i agenternes status og artikelteksten i outputpanelet. Hvis editoren anmoder om en revision, kører Writer og Editor igen.

Hvis editoren returnerer ugyldig JSON eller en ukendt beslutning, sender backenden en fejl i stedet for at antage, at artiklen er godkendt.

> **Fejlfinding:** Hvis siden viser et JSON-svar i stedet for brugergrænsefladen, skal du sikre dig, at du kører den opdaterede `main.py` der monterer de statiske filer. Ruten `/api/article` fungerer stadig på sin oprindelige sti; monteringen af statiske filer leverer brugergrænsefladen på alle andre ruter.

**Sådan fungerer det:** Den opdaterede `main.py` tilføjer én enkelt linje nederst:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Dette serverer alle filer fra `zava-creative-writer-local/ui/` som statiske aktiver med `index.html` som standarddokument. Ruten `/api/article` POST registreres før monteringen af statiske filer og har derfor forrang.

---

### Øvelse 2: Tilføj en webserver til JavaScript-varianten

JavaScript-varianten er i øjeblikket en CLI-applikation (`main.mjs`). En ny fil, `server.mjs`, pakker de samme agentmoduler ind bag en HTTP-server og serverer den fælles brugergrænseflade.

**2.1** Gå til JavaScript-mappen, og installér afhængighederne:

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

Du bør se:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Åbn `http://localhost:3000` i browseren, og klik på **Generate Article**. JavaScript-backenden serverer den samme brugergrænseflade; sammenlign dens statusmeddelelser med Python-backendens.

**Gennemgå koden:** Åbn `server.mjs` og læg mærke til de vigtigste mønstre:

- **Servering af statiske filer** bruger Node.js' indbyggede `http`, `fs`, og `path` moduler uden behov for et eksternt framework.
- **Beskyttelse mod sti-traversering** normaliserer den anmodede sti og kontrollerer, at den forbliver inden for `ui/` mappen.
- **NDJSON-streaming** bruger en `sendLine()` hjælpefunktion, der serialiserer hvert objekt, fjerner interne linjeskift og tilføjer et afsluttende linjeskift.
- **Agentorkestrering** genbruger de eksisterende `researcher.mjs`, `product.mjs`, `writer.mjs`, og `editor.mjs` moduler uændret.

<details>
<summary>Vigtigt kodeuddrag fra server.mjs</summary>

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

### Øvelse 3: Tilføj en minimal API til C# -varianten

C# -varianten er i øjeblikket en konsolapplikation. Et nyt projekt, `csharp-web`, bruger ASP.NET Core minimal APIs til at eksponere den samme pipeline som en webtjeneste.

**3.1** Gå til C# webprojektet, og gendan pakkerne:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Kør webserveren:

```bash
dotnet run
```

```powershell
dotnet run
```

Du bør se:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Åbn `http://localhost:5000` i browseren, og klik på **Generate Article**.

**Gennemgå koden:** Åbn `Program.cs` i `csharp-web` mappen, og læg mærke til følgende:

- Projektfilen bruger `Microsoft.NET.Sdk.Web` i stedet for `Microsoft.NET.Sdk`, hvilket tilføjer understøttelse af ASP.NET Core.
- Statiske filer serveres via `UseDefaultFiles` og `UseStaticFiles` peger på den fælles `ui/` mappe.
- Ruten `/api/article` skriver NDJSON-linjer direkte til `HttpContext.Response` og tømmer bufferen efter hver linje for at sikre streaming i realtid.
- Al agentlogik (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) er den samme som i konsolversionen.

<details>
<summary>Vigtigt kodeuddrag fra csharp-web/Program.cs</summary>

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

### Øvelse 4: Undersøg agenternes statusmærker

Nu hvor du har udforsket brugergrænsefladen, kan du se på, hvordan den opdaterer statusmærkerne. Det faktiske forløb afhænger af, at backenden og modellen gennemfører arbejdet, og at streamen fuldføres uden fejl.

**4.1** Åbn `zava-creative-writer-local/ui/app.js` i din editor.

**4.2** Find `handleMessage()` funktionen. Læg mærke til, hvordan den kobler meddelelsestyper til DOM-opdateringer:

| Meddelelsestype | Handling i brugergrænsefladen |
|-------------|-----------|
| `message` der indeholder "researcher" | Indstiller Researcher-mærket til "Running" |
| `researcher` | Indstiller Researcher-mærket til "Done" og udfylder panelet med forskningsresultater |
| `marketing` | Indstiller Product Search-mærket til "Done" og udfylder panelet med produktmatch |
| `writer` med `data.start` | Indstiller Writer-mærket til "Running" og rydder artikeloutputtet |
| `partial` | Føjer tokenteksten til artikeloutputtet |
| `writer` med `data.complete` | Indstiller Writer-mærket til "Done" |
| `editor` | Indstiller Editor-mærket til "Done" og udfylder panelet med editorfeedback |

**4.3** Åbn de sammenklappelige paneler "Research Results", "Product Matches" og "Editor Feedback" under artiklen for at undersøge den rå JSON, som hver agent producerede.

---

### Øvelse 5: Tilpas brugergrænsefladen (Ekstra udfordring)

Prøv en eller flere af disse forbedringer:

**5.1 Tilføj en ordtælling.** Vis artikelens ordtal under outputpanelet, når Writer er færdig. Du kan beregne det i `handleMessage` når `type === "writer"` og `data.complete` er true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Tilføj en revisionsindikator.** Når Editor anmoder om en revision, køres pipelinen igen. Vis et banner med teksten "Revision 1" eller "Revision 2" i statuspanelet. Lyt efter en `message` type, der indeholder "Revision", og opdatér et nyt DOM-element.

**5.3 Mørk tilstand.** Tilføj en skifteknap og en `.dark` klasse til `<body>`. Tilsidesæt baggrunds-, tekst- og panelfarver i `style.css` med en `body.dark` selektor.

---

## Opsummering

| Det gjorde du | Sådan |
|-------------|-----|
| Serverede brugergrænsefladen fra Python-backenden | Monterede mappen `ui/` med `StaticFiles` i FastAPI |
| Tilføjede en HTTP-server til JavaScript-varianten | Oprettede `server.mjs` med Node.js' indbyggede `http` modul |
| Tilføjede et web-API til C# -variant | Oprettede et nyt `csharp-web` projekt med ASP.NET Core-minimal-API'er |
| Brugte NDJSON-streaming i browseren | Brugte `fetch()` med `ReadableStream` og JSON-parsing linje for linje |
| Opdaterede brugergrænsefladen i realtid | Knyttede meddelelsestyper til DOM-opdateringer (badges, tekst, sammenklappelige paneler) |

---

## Vigtigste pointer

1. En **fælles statisk frontend** kan fungere med enhver backend, der bruger den samme streamingprotokol, hvilket understreger værdien af det OpenAI-kompatible API-mønster.
2. **Linjeafgrænset JSON (NDJSON)** er et ligetil streamingformat, der fungerer direkte med browserens `ReadableStream` API.
3. Den **Python-variant** krævede færrest ændringer, fordi den allerede havde et FastAPI-slutpunkt; JavaScript- og C# -varianterne krævede en tynd HTTP-wrapper.
4. Hvis brugergrænsefladen holdes som **almindelig HTML/CSS/JS** undgår man byggeværktøjer, framework-afhængigheder og unødig kompleksitet for workshopdeltagerne.
5. De samme agentmoduler (Researcher, Product, Writer, Editor) genbruges uden ændringer; kun transportlaget ændres.

---

## Yderligere læsning

| Ressource | Link |
|----------|------|
| MDN: Brug af læsbare streams | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI-statiske filer | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core-statiske filer | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON-specifikation | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Fortsæt til [Del 13: Workshoppen er færdig](part13-workshop-complete.md) for at få et overblik over alt det, du har bygget i løbet af denne workshop.

---

[← Del 11: Værktøjskald](part11-tool-calling.md) | [Del 13: Workshoppen er færdig →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->