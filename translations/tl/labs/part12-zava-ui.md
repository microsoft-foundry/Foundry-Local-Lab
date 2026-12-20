![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagi 12: Pagbuo ng Web UI para sa Zava Creative Writer

> **Layunin:** Magdagdag ng browser-based na front end sa Zava Creative Writer para mapanood mo nang real time ang pagtakbo ng multi-agent pipeline, kasama ang mga live na badge ng status ng agent at nag-i-stream na teksto ng artikulo, na ihinahatid lahat mula sa iisang lokal na web server.

Sa [Bahagi 7](part7-zava-creative-writer.md) ginalugad mo ang Zava Creative Writer bilang isang **CLI application** (JavaScript, C#) at isang **headless API** (Python). Sa lab na ito, ikokonekta mo ang isang pinagsasaluhang **vanilla HTML/CSS/JavaScript** na front end sa bawat backend para makipag-ugnayan ang mga user sa pipeline sa pamamagitan ng browser sa halip na terminal.

---

## Mga Matututuhan Mo

| Layunin | Paglalarawan |
|-----------|-------------|
| Maghatid ng mga static file mula sa backend | I-mount ang isang HTML/CSS/JS directory kasabay ng iyong API route |
| Gumamit ng streaming NDJSON sa browser | Gamitin ang Fetch API kasama ang `ReadableStream` para magbasa ng JSON na pinaghihiwalay ng newline |
| Mga mensaheng ini-stream | Paghambingin ang mga mensahe ng progreso ng mga backend at ang mga kilalang pagkakaiba ng mga ito |
| Mga unti-unting pag-update ng UI | I-update ang mga badge ng status ng agent at i-stream ang teksto ng artikulo, token kada token |
| Magdagdag ng HTTP layer sa isang CLI app | Balutin ang kasalukuyang lohika ng orchestrator sa isang server na tulad ng Express (JS) o ASP.NET Core minimal API (C#) |

---

## Arkitektura

Iisang set ng mga static file ang UI (`index.html`, `style.css`, `app.js`) na pinagsasaluhan ng tatlong backend. Inilalantad ng bawat backend ang parehong dalawang route:

![Arkitektura ng Zava UI — iisang front end para sa tatlong backend](../../../images/part12-architecture.svg)

| Route | Paraan | Layunin |
|-------|--------|---------|
| `/` | GET | Naghahatid ng static UI |
| `/api/article` | POST | Pinapatakbo ang multi-agent pipeline at ini-stream ang mga mensahe ng progreso |

Nagpapadala ang front end ng JSON body at binabasa ang tugon bilang JSON na pinaghihiwalay ng newline (NDJSON). Pinoproseso nito ang mga linyang object na may `type` field para ma-update ang tamang panel at hindi pinapansin ang iba pang linya ng JSON:

Naglalaman ang request body ng `research`, `products`, at mga `assignment` string field. Bagama't itinatakda ng mga backend ang response media type sa `text/event-stream`, hindi nila ginagamit ang framing ng Server-Sent Events (`data:` mga linya at delimiter na walang laman na linya).

Naglalabas ang Python backend ng bawat mensahe ng progreso at ng huling evaluation array sa magkakahiwalay na linya ng JSON. Hindi pa nabeberipikang magkapareho ang kilos ng tatlong backend.

| Uri ng mensahe | Kahulugan |
|-------------|---------|
| `message` | Update ng status (hal. "Sinisimulan ang gawain ng researcher agent...") |
| `researcher` | Handa na ang mga resulta ng pananaliksik |
| `marketing` | Handa na ang mga resulta ng paghahanap ng produkto |
| `writer` | Nagsimula o natapos ang Writer (naglalaman ng `{ start: true }` o `{ complete: true }`) |
| `partial` | Iisang naka-stream na token mula sa Writer (naglalaman ng `{ text: "..." }`) |
| `editor` | Handa na ang hatol ng Editor |
| `error` | May nangyaring mali |

![Pagruruta ng uri ng mensahe sa browser](../../../images/part12-message-types.svg)

![Pagkakasunod-sunod ng streaming — komunikasyon ng Browser at Backend](../../../images/part12-streaming-sequence.svg)

---

## Mga Kinakailangan

- Kumpletuhin ang [Bahagi 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Isang sinusuportahang platform ng Foundry Local: Windows 11, bersyon 24H2 (build 26100) o mas bago, o macOS/Linux sa isang sinusuportahang arkitektura. Tingnan ang [Sanggunian ng Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) para sa mga detalye ng platform.
- Ang runtime para sa backend na balak mong patakbuhin: **Python 3.11–3.14**, **Node.js 22 o mas bago**, o ang **.NET 10 SDK**.
- Internet access at sapat na espasyo sa disk para sa unang pagtakbo. Ginagamit ng bawat backend ang SDK para mag-download ng `phi-3.5-mini` kung wala pa ito sa cache; hindi kailangang i-install ang Foundry Local CLI o paunang i-download ang modelo.
- Isang modernong web browser (Chrome, Edge, Firefox, o Safari)

---

## Ang Pinagsasaluhang UI

Bago galawin ang anumang code ng backend, maglaan ng sandali para tuklasin ang front end na gagamitin sa tatlong language track. Nasa `zava-creative-writer-local/ui/`:

| File | Layunin |
|------|---------|
| `index.html` | Layout ng page: form ng input, mga badge ng status ng agent, lugar ng output ng artikulo, at mga panel ng detalye na maaaring tiklupin |
| `style.css` | Payak na estilo na may mga kulay ng status badge (naghihintay, tumatakbo, tapos, error) |
| `app.js` | Fetch call, `ReadableStream` line reader, at lohika sa pag-update ng DOM |

> **Tip:** Buksan ang `index.html` nang direkta sa browser mo para silipin ang layout. Wala pang gagana dahil wala pang backend, pero makikita mo ang istruktura.

### Paano Gumagana ang Stream Reader

Ang sumusunod na sipi mula sa `app.js` ay nagbabasa sa response body nang paisa-isang chunk at naghahati nito sa mga hangganan ng newline:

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

Ipinapasa ang bawat na-parse na mensahe sa `handleMessage()`, na nag-a-update ng kaugnay na elemento ng DOM batay sa `msg.type`. Basahin ang buong function sa `app.js` para makita kung paano nito pinangangasiwaan ang natitirang buffer pagkatapos matapos ang stream.

---

## Mga Ehersisyo

### Ehersisyo 1: Patakbuhin ang Python Backend kasama ang UI

Ang Python (FastAPI) variant ay mayroon nang streaming API endpoint. Ang tanging pagbabago ay i-mount ang `ui/` folder bilang mga static file.

**1.1** Pumunta sa direktoryo ng Python API at i-install ang mga dependency:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Simulan ang server:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Buksan ang browser mo sa `http://localhost:8000`. Dapat makita mo ang UI ng Zava Creative Writer na may tatlong text field at button na "Generate Article".

**1.4** I-click ang **Generate Article** gamit ang mga default na value. Panoorin ang mga pagbabago sa status ng agent at ang teksto ng artikulo sa output panel. Kung hihiling ng rebisyon ang editor, tatakbo muli ang writer at editor.

Kung magbalik ang editor ng di-wastong JSON o hindi kinikilalang desisyon, magpapadala ng error ang backend sa halip na ipagpalagay na aprubado ang artikulo.

> **Pag-troubleshoot:** Kung JSON response ang ipinapakita ng page sa halip na UI, tiyaking pinapatakbo mo ang na-update na `main.py` na nagmi-mount sa mga static file. Gumagana pa rin ang `/api/article` endpoint sa orihinal nitong path; inihahatid ng static file mount ang UI sa lahat ng iba pang route.

**Paano ito gumagana:** Ang na-update na `main.py` ay nagdaragdag ng iisang linya sa dulo:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Inihahatid nito ang bawat file mula sa `zava-creative-writer-local/ui/` bilang static asset, kung saan ang `index.html` ang default na dokumento. Inirerehistro ang `/api/article` POST route bago ang static mount kaya ito ang inuuna.

---

### Ehersisyo 2: Magdagdag ng Web Server sa JavaScript Variant

Kasalukuyang CLI application ang JavaScript variant (`main.mjs`). Isang bagong file, `server.mjs`, ang bumabalot sa parehong agent module sa likod ng isang HTTP server at naghahatid ng pinagsasaluhang UI.

**2.1** Pumunta sa direktoryo ng JavaScript at i-install ang mga dependency:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Simulan ang web server:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Dapat mong makita ang:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Buksan ang `http://localhost:3000` sa browser mo at i-click ang **Generate Article**. Inihahatid ng JavaScript backend ang parehong UI; ihambing ang mga mensahe ng status nito sa Python backend.

**Pag-aralan ang code:** Buksan ang `server.mjs` at tandaan ang mahahalagang pattern:

- **Paghahatid ng mga static file** Gumagamit ng built-in na `http`, `fs`ng Node.js, at mga `path` module nang hindi nangangailangan ng panlabas na framework.
- **Proteksyon laban sa path traversal** ino-normalize ang hinihinging path at tinitiyak na nananatili ito sa loob ng `ui/` direktoryo.
- **NDJSON streaming** gumagamit ng isang `sendLine()` helper na nagseseryalisa sa bawat object, nag-aalis ng mga panloob na newline, at nagdaragdag ng newline sa dulo.
- **Orkestrasyon ng agent** muling gumagamit ng mga kasalukuyang `researcher.mjs`, `product.mjs`, `writer.mjs`, at `editor.mjs` module nang walang pagbabago.

<details>
<summary>Mahalagang sipi mula sa server.mjs</summary>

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

### Ehersisyo 3: Magdagdag ng Minimal API sa C# Variant

Kasalukuyang console application ang C# variant. Gumagamit ang isang bagong proyekto, `csharp-web`, ng ASP.NET Core minimal API para ilantad ang parehong pipeline bilang isang web service.

**3.1** Pumunta sa C# web project at i-restore ang mga package:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Patakbuhin ang web server:

```bash
dotnet run
```

```powershell
dotnet run
```

Dapat mong makita ang:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Buksan ang `http://localhost:5000` sa browser mo at i-click ang **Generate Article**.

**Pag-aralan ang code:** Buksan ang `Program.cs` sa `csharp-web` direktoryo at tandaan ang mga sumusunod:

- Gumagamit ang project file ng `Microsoft.NET.Sdk.Web` sa halip na `Microsoft.NET.Sdk`, na nagdaragdag ng suporta para sa ASP.NET Core.
- Inihahatid ang mga static file sa pamamagitan ng `UseDefaultFiles` at `UseStaticFiles` na nakaturo sa pinagsasaluhang `ui/` direktoryo.
- Ang `/api/article` endpoint ay direktang nagsusulat ng mga linya ng NDJSON sa `HttpContext.Response` at nagfa-flush pagkatapos ng bawat linya para sa real-time na streaming.
- Pareho ang lahat ng lohika ng agent (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) sa bersyon ng console.

<details>
<summary>Mahalagang sipi mula sa csharp-web/Program.cs</summary>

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

### Ehersisyo 4: Suriin ang mga Badge ng Status ng Agent

Ngayong nasuri mo na ang UI, tingnan kung paano ina-update ng front end ang mga badge ng status. Nakadepende ang aktuwal na progreso sa backend, modelo, at matagumpay na pagkumpleto ng stream.

**4.1** Buksan ang `zava-creative-writer-local/ui/app.js` sa editor mo.

**4.2** Hanapin ang `handleMessage()` function. Pansinin kung paano nito itinatapat ang mga uri ng mensahe sa mga update ng DOM:

| Uri ng mensahe | Aksyon ng UI |
|-------------|-----------|
| `message` na naglalaman ng "researcher" | Itinatakda ang badge ng Researcher sa "Running" |
| `researcher` | Itinatakda ang badge ng Researcher sa "Done" at pinupunan ang panel ng Research Results |
| `marketing` | Itinatakda ang badge ng Product Search sa "Done" at pinupunan ang panel ng Product Matches |
| `writer` na may `data.start` | Itinatakda ang badge ng Writer sa "Running" at nililinis ang output ng artikulo |
| `partial` | Idinaragdag ang teksto ng token sa output ng artikulo |
| `writer` na may `data.complete` | Itinatakda ang badge ng Writer sa "Done" |
| `editor` | Itinatakda ang badge ng Editor sa "Done" at pinupunan ang panel ng Editor Feedback |

**4.3** Buksan ang mga panel na maaaring tiklupin na "Research Results", "Product Matches", at "Editor Feedback" sa ibaba ng artikulo para siyasatin ang raw JSON na ginawa ng bawat agent.

---

### Ehersisyo 5: Ipasadya ang UI (Dagdag na hamon)

Subukan ang isa o higit pa sa mga pagpapahusay na ito:

**5.1 Magdagdag ng bilang ng salita.** Pagkatapos ng Writer, ipakita ang bilang ng mga salita sa artikulo sa ibaba ng output panel. Maaari mo itong kalkulahin sa `handleMessage` kapag `type === "writer"` at `data.complete` ay true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Magdagdag ng tagapagpahiwatig ng muling pagsubok.** Kapag humiling ng rebisyon ang Editor, tatakbo muli ang pipeline. Magpakita ng banner na "Revision 1" o "Revision 2" sa panel ng status. Makinig sa isang `message` uri na naglalaman ng "Revision" at mag-update ng bagong elemento ng DOM.

**5.3 Dark mode.** Magdagdag ng toggle button at isang `.dark` class sa `<body>`. I-override ang mga kulay ng background, teksto, at panel sa `style.css` gamit ang isang `body.dark` selector.

---

## Buod

| Mga ginawa mo | Paano |
|-------------|-----|
| Inihatid ang UI mula sa Python backend | In-mount ang `ui/` folder gamit ang `StaticFiles` sa FastAPI |
| Nagdagdag ng HTTP server sa JavaScript variant | Gumawa ng `server.mjs` gamit ang built-in na Node.js `http` module |
| Nagdagdag ng web API sa C# bersyon | Gumawa ng bagong `csharp-web` proyekto gamit ang mga minimal API ng ASP.NET Core |
| Gumamit ng streaming NDJSON sa browser | Gumamit ng `fetch()` kasama ng `ReadableStream` at pag-parse ng JSON kada linya |
| In-update ang UI nang real time | Ini-map ang mga uri ng mensahe sa mga update ng DOM (mga badge, teksto, at napapalawak na panel) |

---

## Mahahalagang Punto

1. Ang **iisang static na front end** ay maaaring gumana sa anumang backend na gumagamit ng parehong streaming protocol, na muling nagpapatibay sa halaga ng pattern ng API na katugma ng OpenAI.
2. **JSON na nililimitahan ng bagong linya (NDJSON)** ay isang tuwirang format ng streaming na likas na sinusuportahan ng browser `ReadableStream` API.
3. Ang **bersyon ng Python** ay nangangailangan ng pinakamaliit na pagbabago dahil mayroon na itong endpoint ng FastAPI; ang mga bersyon ng JavaScript at C# ay nangangailangan ng manipis na HTTP wrapper.
4. Ang pagpapanatili sa UI bilang **vanilla HTML/CSS/JS** ay umiiwas sa mga build tool, dependency sa framework, at karagdagang komplikasyon para sa mga kalahok sa workshop.
5. Ang parehong mga module ng ahente (Researcher, Product, Writer, Editor) ay muling ginagamit nang walang pagbabago; transport layer lamang ang nagbabago.

---

## Karagdagang Babasahin

| Sanggunian | Link |
|----------|------|
| MDN: Paggamit ng Readable Streams | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Mga Static File ng FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Mga Static File ng ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Espesipikasyon ng NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Magpatuloy sa [Bahagi 13: Tapos na ang Workshop](part13-workshop-complete.md) para sa buod ng lahat ng ginawa mo sa buong workshop na ito.

---

[← Bahagi 11: Pagtawag sa Tool](part11-tool-calling.md) | [Bahagi 13: Tapos na ang Workshop →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->