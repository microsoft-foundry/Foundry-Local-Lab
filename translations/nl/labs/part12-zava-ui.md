![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Deel 12: Een webinterface bouwen voor de Zava Creative Writer

> **Doel:** Voeg een browsergebaseerde front-end toe aan de Zava Creative Writer, zodat je de uitvoering van de multi-agentpipeline in realtime kunt volgen, met live statusbadges voor agents en gestreamde artikeltekst, allemaal beschikbaar via één lokale webserver.

In [Deel 7](part7-zava-creative-writer.md) verkende je de Zava Creative Writer als een **CLI-applicatie** (JavaScript, C#) en een **headless API** (Python). In deze lab koppel je een gedeelde **gewone HTML/CSS/JavaScript** front-end aan elke backend, zodat gebruikers via een browser met de pipeline kunnen werken in plaats van via een terminal.

---

## Wat je leert

| Doelstelling | Beschrijving |
|-----------|-------------|
| Statische bestanden aanbieden vanuit een backend | Koppel een map met HTML/CSS/en JS naast je API-route |
| Streaming-NDJSON in de browser verwerken | Gebruik de Fetch API met `ReadableStream` om JSON-regels met scheidingstekens voor nieuwe regels te lezen |
| Streamingberichten | Vergelijk de voortgangsberichten van de backends en de bekende verschillen ertussen |
| Progressieve UI-updates | Werk statusbadges voor agents bij en stream de artikeltekst token voor token |
| Een HTTP-laag toevoegen aan een CLI-app | Bestaande orchestratorlogica in een server in Express-stijl verpakken (JS) of een minimale API in ASP.NET Core (C#) |

---

## Architectuur

De UI bestaat uit één set statische bestanden (`index.html`, `style.css`, `app.js`) die door alle drie de backends wordt gedeeld. Elke backend biedt dezelfde twee routes:

![Zava UI-architectuur — gedeelde front-end met drie backends](../../../images/part12-architecture.svg)

| Route | Methode | Doel |
|-------|--------|---------|
| `/` | GET | Biedt de statische UI aan |
| `/api/article` | POST | Voert de multi-agentpipeline uit en streamt voortgangsberichten |

De front-end verstuurt een JSON-body en leest het antwoord als JSON-regels met scheidingstekens voor nieuwe regels (NDJSON). De front-end verwerkt objectregels met een `type` veld om het juiste paneel bij te werken en negeert andere JSON-regels:

De aanvraagbody bevat `research`, `products`, en `assignment` stringvelden. Hoewel de backends het mediatype van het antwoord instellen op `text/event-stream`, gebruiken ze geen Server-Sent Events-framing (`data:` regels en scheidingstekens voor lege regels).

De Python-backend verstuurt elk voortgangsbericht en de uiteindelijke evaluatiearray op een eigen JSON-regel. Er is niet gecontroleerd of de drie backends zich identiek gedragen.

| Berichttype | Betekenis |
|-------------|---------|
| `message` | Statusupdate (bijv. "Onderzoekstaak van agent wordt gestart...") |
| `researcher` | Onderzoeksresultaten zijn klaar |
| `marketing` | Productzoekresultaten zijn klaar |
| `writer` | Writer is gestart of afgerond (bevat `{ start: true }` of `{ complete: true }`) |
| `partial` | Eén gestreamde token van de Writer (bevat `{ text: "..." }`) |
| `editor` | Oordeel van de Editor is klaar |
| `error` | Er is iets misgegaan |

![Berichttypen routeren in de browser](../../../images/part12-message-types.svg)

![Streamvolgorde — communicatie tussen browser en backend](../../../images/part12-streaming-sequence.svg)

---

## Vereisten

- Voltooi [Deel 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Een ondersteund Foundry Local-platform: Windows 11, versie 24H2 (build 26100) of hoger, of macOS/Linux op een ondersteunde architectuur. Zie de [Foundry Local SDK-referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) voor informatie over platforms.
- De runtime voor de backend die je wilt uitvoeren: **Python 3.11–3.14**, **Node.js 22 of hoger**, of de **..NET 10 SDK**.
- Internettoegang en voldoende schijfruimte voor de eerste keer uitvoeren. Elke backend gebruikt de SDK om te downloaden `phi-3.5-mini` als deze nog niet in de cache staat; de Foundry Local CLI installeren of het model vooraf downloaden is niet nodig.
- Een moderne webbrowser (Chrome, Edge, Firefox of Safari)

---

## De gedeelde UI

Neem voordat je backendcode aanpast even de tijd om de front-end te verkennen die alle drie de taaltrajecten gebruiken. De bestanden staan in `zava-creative-writer-local/ui/`:

| Bestand | Doel |
|------|---------|
| `index.html` | Pagina-indeling: invoerformulier, statusbadges voor agents, uitvoervak voor het artikel en uitklapbare detailpanelen |
| `style.css` | Minimale opmaak met kleurstatussen voor badges (in afwachting, actief, gereed, fout) |
| `app.js` | Fetch-aanroep, `ReadableStream` regelaflezer en DOM-bijwerkingslogica |

> **Tip:** Open `index.html` rechtstreeks in je browser om een voorbeeld van de indeling te bekijken. Er werkt nog niets omdat er geen backend is, maar je kunt de structuur wel zien.

### Hoe de streamaflezer werkt

Het volgende fragment uit `app.js` leest de responsebody stukje voor stukje en splitst die bij nieuwe regels:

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

Elk geparseerd bericht wordt doorgestuurd naar `handleMessage()`, dat het relevante DOM-element bijwerkt op basis van `msg.type`. Bekijk de volledige functie in `app.js` om te zien hoe de resterende buffer wordt verwerkt nadat de stream is beëindigd.

---

## Oefeningen

### Oefening 1: De Python-backend uitvoeren met de UI

De Python- (FastAPI-) variant heeft al een streaming-API-eindpunt. De enige wijziging is dat de `ui/` map als statische bestanden wordt gekoppeld.

**1.1** Ga naar de Python-API-map en installeer de afhankelijkheden:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Start de server:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Open de pagina in je browser op `http://localhost:8000`. Je ziet de Zava Creative Writer-UI met drie tekstvelden en een knop "Generate Article".

**1.4** Klik op **Generate Article** met de standaardwaarden. Let op de statuswijzigingen van agents en de artikeltekst in het uitvoerpaneel. Als de editor om een revisie vraagt, worden de Writer en Editor opnieuw uitgevoerd.

Als de editor ongeldige JSON of een niet-herkende beslissing retourneert, stuurt de backend een foutmelding in plaats van ervan uit te gaan dat het artikel is goedgekeurd.

> **Problemen oplossen:** Als de pagina een JSON-antwoord toont in plaats van de UI, controleer dan of je de bijgewerkte `main.py` uitvoert die de statische bestanden koppelt. Het `/api/article` eindpunt werkt nog steeds op het oorspronkelijke pad; de koppeling van statische bestanden biedt de UI op alle andere routes aan.

**Hoe het werkt:** De bijgewerkte `main.py` voegt onderaan één regel toe:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Hiermee wordt elk bestand uit `zava-creative-writer-local/ui/` als statisch element aangeboden, met `index.html` als standaarddocument. De `/api/article` POST-route wordt vóór de koppeling van de statische bestanden geregistreerd en krijgt dus voorrang.

---

### Oefening 2: Een webserver toevoegen aan de JavaScript-variant

De JavaScript-variant is momenteel een CLI-applicatie (`main.mjs`). Een nieuw bestand, `server.mjs`, plaatst dezelfde agentmodules achter een HTTP-server en biedt de gedeelde UI aan.

**2.1** Ga naar de JavaScript-map en installeer de afhankelijkheden:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Start de webserver:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Je ziet:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Open `http://localhost:3000` in je browser en klik op **Generate Article**. De JavaScript-backend biedt dezelfde UI aan; vergelijk de statusberichten met die van de Python-backend.

**Bestudeer de code:** Open `server.mjs` en let op de belangrijkste patronen:

- **Statische bestanden aanbieden** gebruikt ingebouwde `http`, `fs`van Node.js en `path` modules, zonder dat een extern framework nodig is.
- **Bescherming tegen padtraversal** normaliseert het aangevraagde pad en controleert of het binnen de `ui/` map blijft.
- **NDJSON-streaming** gebruikt een `sendLine()` hulpfunctie die elk object serialiseert, interne nieuwe regels verwijdert en een afsluitende nieuwe regel toevoegt.
- **Agentorkestratie** hergebruikt de bestaande `researcher.mjs`, `product.mjs`, `writer.mjs`, en `editor.mjs` modules ongewijzigd.

<details>
<summary>Belangrijk codefragment uit server.mjs</summary>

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

### Oefening 3: Een minimale API toevoegen aan de C# -variant

De C# -variant is momenteel een consoletoepassing. Een nieuw project, `csharp-web`, gebruikt minimale API's van ASP.NET Core om dezelfde pipeline als webservice aan te bieden.

**3.1** Ga naar het C# -webproject en herstel de pakketten:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Voer de webserver uit:

```bash
dotnet run
```

```powershell
dotnet run
```

Je ziet:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Open `http://localhost:5000` in je browser en klik op **Generate Article**.

**Bestudeer de code:** Open `Program.cs` in de `csharp-web` map en let op het volgende:

- Het projectbestand gebruikt `Microsoft.NET.Sdk.Web` in plaats van `Microsoft.NET.Sdk`, waarmee ondersteuning voor ASP.NET Core wordt toegevoegd.
- Statische bestanden worden aangeboden via `UseDefaultFiles` en `UseStaticFiles` wijzen naar de gedeelde `ui/` map.
- Het `/api/article` eindpunt schrijft NDJSON-regels rechtstreeks naar `HttpContext.Response` en leegt de buffer na elke regel voor streaming in realtime.
- Alle agentlogica (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) is hetzelfde als in de consoleversie.

<details>
<summary>Belangrijk codefragment uit csharp-web/Program.cs</summary>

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

### Oefening 4: De statusbadges voor agents verkennen

Nu je de UI hebt verkend, bekijk je hoe de front-end de statusbadges bijwerkt. De daadwerkelijke voortgang is afhankelijk van de backend en van het succesvol afronden van het model en de stream.

**4.1** Open `zava-creative-writer-local/ui/app.js` in je editor.

**4.2** Zoek de `handleMessage()` functie. Bekijk hoe berichttypen worden gekoppeld aan DOM-updates:

| Berichttype | UI-actie |
|-------------|-----------|
| `message` met "researcher" | Stelt de badge van de Researcher in op "Running" |
| `researcher` | Stelt de badge van de Researcher in op "Done" en vult het paneel Research Results |
| `marketing` | Stelt de badge van Product Search in op "Done" en vult het paneel Product Matches |
| `writer` met `data.start` | Stelt de badge van de Writer in op "Running" en wist de artikeluitvoer |
| `partial` | Voegt de tekst van de token toe aan de artikeluitvoer |
| `writer` met `data.complete` | Stelt de badge van de Writer in op "Done" |
| `editor` | Stelt de badge van de Editor in op "Done" en vult het paneel Editor Feedback |

**4.3** Open de uitklapbare panelen "Research Results", "Product Matches" en "Editor Feedback" onder het artikel om de ruwe JSON te bekijken die elke agent heeft geproduceerd.

---

### Oefening 5: De UI aanpassen (Uitdaging)

Probeer een of meer van deze verbeteringen:

**5.1 Een woordtelling toevoegen.** Geef na afloop van de Writer het aantal woorden van het artikel weer onder het uitvoerpaneel. Je kunt dit berekenen in `handleMessage` wanneer `type === "writer"` en `data.complete` waar is:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Een revisie-indicator toevoegen.** Wanneer de Editor om een revisie vraagt, wordt de pipeline opnieuw uitgevoerd. Toon een banner "Revisie 1" of "Revisie 2" in het statuspaneel. Luister naar een `message` type dat "Revision" bevat en werk een nieuw DOM-element bij.

**5.3 Donkere modus.** Voeg een schakelknop en een `.dark` klasse toe aan de `<body>`. Pas de kleuren van de achtergrond, tekst en panelen aan in `style.css` met een `body.dark` selector.

---

## Samenvatting

| Wat je hebt gedaan | Hoe |
|-------------|-----|
| De UI aangeboden vanuit de Python-backend | De `ui/` map gekoppeld met `StaticFiles` in FastAPI |
| Een HTTP-server toegevoegd aan de JavaScript-variant | Gemaakt `server.mjs` met de ingebouwde `http` module van Node.js |
| Een web-API toegevoegd aan de C-# variant | Een nieuw `csharp-web` project met ASP.NET Core-minimal-API's gemaakt |
| Streaming NDJSON in de browser verwerkt | Gebruikt `fetch()` met `ReadableStream` en JSON regel voor regel geparseerd |
| De gebruikersinterface in realtime bijgewerkt | Berichttypen gekoppeld aan DOM-updates (badges, tekst en inklapbare panelen) |

---

## Belangrijkste inzichten

1. Een **gedeelde statische front-end** kan werken met elke backend die hetzelfde streamingprotocol gebruikt, wat de waarde van het OpenAI-compatibele API-patroon onderstreept.
2. **JSON met scheidingstekens voor nieuwe regels (NDJSON)** is een eenvoudig streamingformaat dat van nature werkt met de browser `ReadableStream` API.
3. De **Python-variant** had de minste aanpassingen nodig omdat er al een FastAPI-endpoint was; voor de JavaScript- en C# varianten was een dunne HTTP-wrapper nodig.
4. Door de UI te houden als **standaard-HTML/CSS/JS** vermijd je buildtools, frameworkafhankelijkheden en extra complexiteit voor deelnemers aan de workshop.
5. Dezelfde agentmodules (Researcher, Product, Writer, Editor) worden ongewijzigd hergebruikt; alleen de transportlaag verandert.

---

## Verder lezen

| Bron | Link |
|----------|------|
| MDN: Readable Streams gebruiken | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI Static Files | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core Static Files | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON Specification | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Ga verder naar [Deel 13: Workshop voltooid](part13-workshop-complete.md) voor een samenvatting van alles wat je tijdens deze workshop hebt gebouwd.

---

[← Deel 11: Toolaanroepen](part11-tool-calling.md) | [Deel 13: Workshop voltooid →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->