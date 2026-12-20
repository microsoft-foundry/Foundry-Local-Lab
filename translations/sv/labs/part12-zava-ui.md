![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 12: Bygga ett webbgränssnitt för Zava Creative Writer

> **Mål:** Lägg till ett webbläsarbaserat gränssnitt till Zava Creative Writer så att du kan följa pipelinekörningen med flera agenter i realtid, med statusmärken för agenterna som uppdateras direkt och artikeltext som strömmas, allt från en enda lokal webbserver.

I [Del 7](part7-zava-creative-writer.md) utforskade du Zava Creative Writer som ett **CLI-program** (JavaScript, C#) och ett **headless API** (Python). I den här labben kopplar du ett gemensamt **vanilla HTML/CSS/JavaScript** -gränssnitt till varje backend, så att användarna kan interagera med pipelinen via en webbläsare i stället för en terminal.

---

## Det här får du lära dig

| Mål | Beskrivning |
|-----------|-------------|
| Visa statiska filer från en backend | Montera en HTML/CSS/JS-katalog bredvid API-routen |
| Hantera strömmande NDJSON i webbläsaren | Använd Fetch API med `ReadableStream` för att läsa radavgränsad JSON |
| Strömmande meddelanden | Jämför backend-versionernas förloppsmeddelanden och kända skillnader |
| Progressiva uppdateringar av gränssnittet | Uppdatera agenternas statusmärken och strömma artikeltext token för token |
| Lägg till ett HTTP-lager i ett CLI-program | Omslut befintlig orkestreringslogik med en Express-liknande server (JS) eller ett minimalt API med ASP.NET Core (C#) |

---

## Arkitektur

Gränssnittet består av en uppsättning statiska filer (`index.html`, `style.css`, `app.js`) som delas av alla tre backenderna. Varje backend exponerar samma två routar:

![Zava UI-arkitektur — ett gemensamt gränssnitt med tre backender](../../../images/part12-architecture.svg)

| Route | Metod | Syfte |
|-------|--------|---------|
| `/` | GET | Visar det statiska gränssnittet |
| `/api/article` | POST | Kör pipelinen med flera agenter och strömmar förloppsmeddelanden |

Gränssnittet skickar en JSON-body och läser svaret som radavgränsad JSON (NDJSON). Det bearbetar objekt per rad med ett `type` -fält för att uppdatera rätt panel och ignorerar andra JSON-rader:

Begärans body innehåller `research`, `products`, och `assignment` strängfält. Även om backenderna anger svarstypen `text/event-stream`, använder de inte Server-Sent Events-inramning (`data:` rader och avgränsare med tomma rader).

Python-backenden skickar varje förloppsmeddelande och den slutliga utvärderingsmatrisen på en egen JSON-rad. Det har inte verifierats att de tre backenderna fungerar identiskt.

| Meddelandetyp | Betydelse |
|-------------|---------|
| `message` | Statusuppdatering (t.ex. ”Startar forskaragentens uppgift...”) |
| `researcher` | Forskningsresultaten är klara |
| `marketing` | Produktsökresultaten är klara |
| `writer` | Skribenten har startat eller avslutat (innehåller `{ start: true }` eller `{ complete: true }`) |
| `partial` | En enskild token som strömmas från skribenten (innehåller `{ text: "..." }`) |
| `editor` | Redaktörens bedömning är klar |
| `error` | Något gick fel |

![Routning av meddelandetyper i webbläsaren](../../../images/part12-message-types.svg)

![Strömningssekvens — kommunikation mellan webbläsare och backend](../../../images/part12-streaming-sequence.svg)

---

## Förkunskaper

- Slutför [Del 7: Zava Creative Writer](part7-zava-creative-writer.md)
- En plattform som stöds av Foundry Local: Windows 11, version 24H2 (version 26100) eller senare, eller macOS/Linux på en arkitektur som stöds. Se [Foundry Local SDK-referensen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) för plattformsinformation.
- Körmiljön för den backend du tänker köra: **Python 3.11–3.14**, **Node.js 22 eller senare**, eller **.NET 10 SDK**.
- Internetåtkomst och tillräckligt med diskutrymme för första körningen. Varje backend använder SDK:t för att hämta `phi-3.5-mini` om den inte redan finns i cacheminnet; du behöver inte installera Foundry Local CLI eller hämta modellen i förväg.
- En modern webbläsare (Chrome, Edge, Firefox eller Safari)

---

## Det gemensamma gränssnittet

Innan du ändrar någon backendkod kan du ta en stund och utforska gränssnittet som används i alla tre språkspåren. Filerna finns i `zava-creative-writer-local/ui/`:

| Fil | Syfte |
|------|---------|
| `index.html` | Sidlayout: inmatningsformulär, statusmärken för agenter, artikelutdata och utfällbara detaljpaneler |
| `style.css` | Enkel formatering med färgtillstånd för statusmärken (väntar, körs, klar, fel) |
| `app.js` | Fetch-anrop, `ReadableStream` radläsare och logik för DOM-uppdatering |

> **Tips:** Öppna `index.html` direkt i webbläsaren för att förhandsgranska layouten. Inget fungerar ännu eftersom det inte finns någon backend, men du kan se strukturen.

### Så fungerar strömläsaren

Följande utdrag från `app.js` läser svarskroppen bit för bit och delar upp den vid radbrytningar:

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

Varje tolkade meddelande skickas vidare till `handleMessage()`, som uppdaterar det relevanta DOM-elementet utifrån `msg.type`. Läs hela funktionen i `app.js` för att se hur den hanterar återstående buffert när strömmen avslutas.

---

## Övningar

### Övning 1: Kör Python-backenden med gränssnittet

Python- (FastAPI-) varianten har redan en API-slutpunkt för strömning. Den enda ändringen är att montera `ui/` -mappen som statiska filer.

**1.1** Gå till Python API-katalogen och installera beroenden:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Starta servern:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Öppna `http://localhost:8000`i webbläsaren. Du bör se Zava Creative Writer-gränssnittet med tre textfält och en knapp med texten ”Generate Article”.

**1.4** Klicka på **Generate Article** med standardvärdena. Håll utkik efter statusändringar för agenterna och artikeltext i utmatningspanelen. Om redaktören begär en ändring körs skribenten och redaktören igen.

Om redaktören returnerar ogiltig JSON eller ett beslut som inte känns igen skickar backend ett fel i stället för att anta att artikeln är godkänd.

> **Felsökning:** Om sidan visar ett JSON-svar i stället för gränssnittet ska du kontrollera att du kör den uppdaterade `main.py` som monterar de statiska filerna. Slutpunkten `/api/article` fungerar fortfarande på sin ursprungliga sökväg; den statiska filmontagen visar gränssnittet på alla andra routar.

**Så fungerar det:** Den uppdaterade `main.py` lägger till en enda rad längst ned:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Detta visar varje fil från `zava-creative-writer-local/ui/` som en statisk resurs, med `index.html` som standarddokument. POST- `/api/article` routen registreras före den statiska montagen och har därför företräde.

---

### Övning 2: Lägg till en webbserver i JavaScript-varianten

JavaScript-varianten är för närvarande ett CLI-program (`main.mjs`). En ny fil, `server.mjs`, omsluter samma agentmoduler i en HTTP-server och visar det gemensamma gränssnittet.

**2.1** Gå till JavaScript-katalogen och installera beroenden:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Starta webbservern:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Du bör se:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Öppna `http://localhost:3000` i webbläsaren och klicka på **Generate Article**. JavaScript-backenden visar samma gränssnitt; jämför dess statusmeddelanden med Python-backendens.

**Granska koden:** Öppna `server.mjs` och notera de viktigaste mönstren:

- **Visning av statiska filer** använder Node.js inbyggda `http`, `fs`, och `path` -moduler utan att någon extern ram krävs.
- **Skydd mot sökvägsmanipulering** normaliserar den begärda sökvägen och verifierar att den förblir inom `ui/` -katalogen.
- **NDJSON-strömning** använder en `sendLine()` hjälpfunktion som serialiserar varje objekt, tar bort interna radbrytningar och lägger till en avslutande radbrytning.
- **Agentorkestrering** återanvänder befintliga `researcher.mjs`, `product.mjs`, `writer.mjs`, och `editor.mjs` -moduler oförändrade.

<details>
<summary>Viktigt kodutdrag från server.mjs</summary>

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

### Övning 3: Lägg till ett minimalt API i C# -varianten

C# -varianten är för närvarande ett konsolprogram. Ett nytt projekt, `csharp-web`, använder minimala API:er i ASP.NET Core för att exponera samma pipeline som en webbtjänst.

**3.1** Gå till C# webbprojektet och återställ paketen:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Kör webbservern:

```bash
dotnet run
```

```powershell
dotnet run
```

Du bör se:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Öppna `http://localhost:5000` i webbläsaren och klicka på **Generate Article**.

**Granska koden:** Öppna `Program.cs` i `csharp-web` -katalogen och notera följande:

- Projektfilen använder `Microsoft.NET.Sdk.Web` i stället för `Microsoft.NET.Sdk`, vilket lägger till stöd för ASP.NET Core.
- Statiska filer visas via `UseDefaultFiles` och `UseStaticFiles` pekar på den gemensamma `ui/` -katalogen.
- Slutpunkten `/api/article` skriver NDJSON-rader direkt till `HttpContext.Response` och tömmer bufferten efter varje rad för strömning i realtid.
- All agentlogik (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) är densamma som i konsolversionen.

<details>
<summary>Viktigt kodutdrag från csharp-web/Program.cs</summary>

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

### Övning 4: Utforska agenternas statusmärken

Nu när du har utforskat gränssnittet kan du titta på hur det uppdaterar statusmärkena. Det faktiska förloppet beror på att backend, modellen och strömmen slutförs utan problem.

**4.1** Öppna `zava-creative-writer-local/ui/app.js` i redigeraren.

**4.2** Hitta funktionen `handleMessage()` . Lägg märke till hur den mappar meddelandetyper till DOM-uppdateringar:

| Meddelandetyp | Åtgärd i gränssnittet |
|-------------|-----------|
| `message` som innehåller ”researcher” | Ändrar forskarens statusmärke till ”Körs” |
| `researcher` | Ändrar forskarens statusmärke till ”Klar” och fyller i panelen med forskningsresultat |
| `marketing` | Ändrar produktsökningens statusmärke till ”Klar” och fyller i panelen med produktträffar |
| `writer` med `data.start` | Ändrar skribentens statusmärke till ”Körs” och rensar artikelutdata |
| `partial` | Lägger till tokentexten i artikelutdata |
| `writer` med `data.complete` | Ändrar skribentens statusmärke till ”Klar” |
| `editor` | Ändrar redaktörens statusmärke till ”Klar” och fyller i panelen med redaktörens feedback |

**4.3** Öppna de utfällbara panelerna ”Forskningsresultat”, ”Produktträffar” och ”Redaktörens feedback” under artikeln för att granska rå-JSON:en som varje agent skapade.

---

### Övning 5: Anpassa gränssnittet (Fördjupning)

Prova en eller flera av följande förbättringar:

**5.1 Lägg till en ordräkning.** Visa artikelns ordantal under utmatningspanelen när skribenten är klar. Du kan beräkna det i `handleMessage` när `type === "writer"` och `data.complete` är true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Lägg till en indikator för nya försök.** När redaktören begär en ändring körs pipelinen igen. Visa en banderoll med texten ”Ändring 1” eller ”Ändring 2” i statuspanelen. Lyssna efter en `message` -typ som innehåller ”Revision” och uppdatera ett nytt DOM-element.

**5.3 Mörkt läge.** Lägg till en växlingsknapp och en `.dark` -klass på `<body>`. Åsidosätt bakgrunds-, text- och panelfärger i `style.css` med en `body.dark` -väljare.

---

## Sammanfattning

| Vad du gjorde | Hur |
|-------------|-----|
| Visade gränssnittet från Python-backenden | Monterade `ui/` -mappen med `StaticFiles` i FastAPI |
| Lade till en HTTP-server i JavaScript-varianten | Skapade `server.mjs` med Node.js inbyggda `http` -modul |
| Lade till ett web API till C# varianten | Skapade ett nytt `csharp-web` projekt med ASP.NET Cores minimal-API:er |
| Använde strömmande NDJSON i webbläsaren | Använde `fetch()` med `ReadableStream` och JSON-tolkning rad för rad |
| Uppdaterade gränssnittet i realtid | Mappade meddelandetyper till DOM-uppdateringar (märken, text, expanderbara paneler) |

---

## Viktiga lärdomar

1. En **delad statisk frontend** kan fungera med alla backend-system som använder samma strömningsprotokoll, vilket understryker värdet av det OpenAI-kompatibla API-mönstret.
2. **JSON avgränsad med radbrytningar (NDJSON)** är ett enkelt strömningsformat som fungerar direkt med webbläsarens `ReadableStream` API.
3. Den **Python-varianten** krävde minst ändringar eftersom den redan hade en FastAPI-slutpunkt; JavaScript- och C# varianterna behövde ett tunt HTTP-lager.
4. Att hålla gränssnittet som **vanilla HTML/CSS/JS** undviker byggverktyg, ramverksberoenden och ytterligare komplexitet för deltagare i workshopen.
5. Samma agentmoduler (Researcher, Product, Writer, Editor) återanvänds utan ändringar; endast transportlagret ändras.

---

## Vidare läsning

| Resurs | Länk |
|----------|------|
| MDN: Använda läsbara strömmar | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI: statiska filer | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Statiska filer i ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON-specifikationen | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Fortsätt till [Del 13: Workshopen är klar](part13-workshop-complete.md) för en sammanfattning av allt du har byggt under den här workshopen.

---

[← Del 11: Verktygsanrop](part11-tool-calling.md) | [Del 13: Workshopen är klar →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->