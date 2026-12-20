![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# భాగం 12: Zava Creative Writer కోసం వెబ్ UI నిర్మించడం

> **లక్ష్యం:** Zava Creative Writer‌కు బ్రౌజర్ ఆధారిత ఫ్రంట్ ఎండ్‌ను జోడించండి. దీని ద్వారా బహుళ-ఏజెంట్ పైప్‌లైన్ నిజ సమయంలో ఎలా నడుస్తుందో చూడవచ్చు; ఏజెంట్ స్థితి బ్యాడ్జ్‌లు, స్ట్రీమ్ అయ్యే కథన పాఠ్యంతో సహా అన్నీ ఒకే స్థానిక వెబ్ సర్వర్ నుంచి అందించబడతాయి.

లో [భాగం 7](part7-zava-creative-writer.md) మీరు Zava Creative Writer‌ను ఒక **CLI అప్లికేషన్‌గా** (JavaScript, C#) మరియు ఒక **హెడ్‌లెస్ APIగా** (Python)భాగస్వామ్య **సాధారణ HTML/CSS/JavaScript** ఫ్రంట్ ఎండ్‌ను ప్రతి బ్యాకెండ్‌కు అనుసంధానిస్తారు. తద్వారా వినియోగదారులు టెర్మినల్‌కు బదులుగా బ్రౌజర్ ద్వారా పైప్‌లైన్‌తో పరస్పరం పనిచేయగలరు.

---

## మీరు నేర్చుకునేవి

| లక్ష్యం | వివరణ |
|-----------|-------------|
| బ్యాకెండ్ నుంచి స్టాటిక్ ఫైళ్లను అందించడం | మీ API రూట్ పక్కనే HTML/CSS/JS డైరెక్టరీని మౌంట్ చేయడం |
| బ్రౌజర్‌లో స్ట్రీమింగ్ NDJSON‌ను వినియోగించడం | దీనితో Fetch APIని ఉపయోగించి `ReadableStream` న్యూలైన్‌తో వేరు చేసిన JSON‌ను చదవడం |
| స్ట్రీమింగ్ సందేశాలు | బ్యాకెండ్‌ల ప్రోగ్రెస్ సందేశాలను, వాటి తెలిసిన తేడాలను పోల్చడం |
| క్రమంగా మారే UI అప్‌డేట్‌లు | ఏజెంట్ స్థితి బ్యాడ్జ్‌లను నవీకరించి, కథన పాఠ్యాన్ని టోకెన్ వారీగా స్ట్రీమ్ చేయడం |
| CLI యాప్‌కు HTTP లేయర్‌ను జోడించడం | ఇప్పటికే ఉన్న ఆర్కెస్ట్రేటర్ లాజిక్‌ను Express-శైలి సర్వర్‌లో చుట్టడం (JS) లేదా ASP.NET Core మినిమల్ API (C#) |

---

## ఆర్కిటెక్చర్

UI అనేది ఒకే సెట్ స్టాటిక్ ఫైళ్లు (`index.html`, `style.css`, `app.js`) మూడు బ్యాకెండ్‌లూ పంచుకుంటాయి. ప్రతి బ్యాకెండ్ ఒకే రెండు రూట్‌లను అందిస్తుంది:

![Zava UI ఆర్కిటెక్చర్ — మూడు బ్యాకెండ్‌లతో భాగస్వామ్య ఫ్రంట్ ఎండ్](../../../images/part12-architecture.svg)

| రూట్ | పద్ధతి | ఉద్దేశ్యం |
|-------|--------|---------|
| `/` | GET | స్టాటిక్ UIని అందిస్తుంది |
| `/api/article` | POST | బహుళ-ఏజెంట్ పైప్‌లైన్‌ను నడిపి ప్రోగ్రెస్ సందేశాలను స్ట్రీమ్ చేస్తుంది |

ఫ్రంట్ ఎండ్ JSON బాడీని పంపి, ప్రతిస్పందనను న్యూలైన్‌తో వేరు చేసిన JSONగా చదువుతుంది (NDJSON)ఇది ఆబ్జెక్ట్ లైన్‌లను ప్రాసెస్ చేసి, ఒక `type` ఫీల్డ్‌ను ఉపయోగించి సరైన ప్యానెల్‌ను నవీకరిస్తుంది; ఇతర JSON లైన్‌లను పట్టించుకోదు:

అభ్యర్థన బాడీలో `research`, `products`మరియు `assignment` స్ట్రింగ్ ఫీల్డ్‌లు ఉంటాయి. బ్యాకెండ్‌లు ప్రతిస్పందన మీడియా రకాన్ని `text/event-stream`గా సెట్ చేసినప్పటికీ, అవి Server-Sent Events ఫ్రేమింగ్‌ను ఉపయోగించవు (`data:` లైన్‌లు, ఖాళీ-లైన్ విభాజకాలు).

Python బ్యాకెండ్ ప్రతి ప్రోగ్రెస్ సందేశాన్ని, తుది మూల్యాంకన శ్రేణిని ఒక్కో JSON లైన్‌లో పంపుతుంది. మూడు బ్యాకెండ్‌లు ఒకేలా ప్రవర్తిస్తాయని నిర్ధారించలేదు.

| సందేశ రకం | అర్థం |
|-------------|---------|
| `message` | స్థితి నవీకరణ (ఉదా., “పరిశోధక ఏజెంట్ పనిని ప్రారంభిస్తోంది...”) |
| `researcher` | పరిశోధన ఫలితాలు సిద్ధంగా ఉన్నాయి |
| `marketing` | ఉత్పత్తి శోధన ఫలితాలు సిద్ధంగా ఉన్నాయి |
| `writer` | రచయిత ప్రారంభమయ్యారు లేదా పూర్తిచేశారు (లో `{ start: true }` లేదా `{ complete: true }`) |
| `partial` | రచయిత నుంచి వచ్చిన ఒక స్ట్రీమ్ టోకెన్ (లో `{ text: "..." }`) |
| `editor` | ఎడిటర్ తీర్పు సిద్ధంగా ఉంది |
| `error` | ఏదో తప్పు జరిగింది |

![బ్రౌజర్‌లో సందేశ రకం రూటింగ్](../../../images/part12-message-types.svg)

![స్ట్రీమింగ్ క్రమం — బ్రౌజర్ నుంచి బ్యాకెండ్‌కు కమ్యూనికేషన్](../../../images/part12-streaming-sequence.svg)

---

## ముందస్తు అవసరాలు

- పూర్తి చేయండి [భాగం 7: Zava Creative Writer](part7-zava-creative-writer.md)
- మద్దతు ఉన్న Foundry Local ప్లాట్‌ఫారమ్: Windows 11, వెర్షన్ 24H2 (బిల్డ్ 26100) లేదా ఆ తర్వాతి వెర్షన్, లేదా macOS/మద్దతు ఉన్న ఆర్కిటెక్చర్‌పై Linux. ప్లాట్‌ఫారమ్ వివరాల కోసం [Foundry Local SDK రిఫరెన్స్‌ను](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) చూడండి.
- మీరు అమలు చేయాలనుకుంటున్న బ్యాకెండ్‌కు అవసరమైన రన్‌టైమ్: **Python 3.11–3.14**, **Node.js 22 లేదా తదుపరి వెర్షన్**, లేదా **.NET 10 SDK**.
- ఇంటర్నెట్ యాక్సెస్, మొదటి రన్‌కు సరిపడా డిస్క్ స్థలం. ప్రతి బ్యాకెండ్ SDKని ఉపయోగించి `phi-3.5-mini` మోడల్ ఇప్పటికే క్యాష్‌లో లేకపోతే దాన్ని డౌన్‌లోడ్ చేస్తుంది; Foundry Local CLIని ఇన్‌స్టాల్ చేయడం లేదా మోడల్‌ను ముందుగానే డౌన్‌లోడ్ చేయడం అవసరం లేదు.
- ఆధునిక వెబ్ బ్రౌజర్ (Chrome, Edge, Firefox లేదా Safari)

---

## భాగస్వామ్య UI

ఏ బ్యాకెండ్ కోడ్‌నైనా మార్చే ముందు, మూడు భాషా ట్రాక్‌లూ ఉపయోగించే ఫ్రంట్ ఎండ్‌ను పరిశీలించండి. ఫైళ్లు ఇక్కడ ఉన్నాయి: `zava-creative-writer-local/ui/`:

| ఫైల్ | ఉద్దేశ్యం |
|------|---------|
| `index.html` | పేజీ లేఅవుట్: ఇన్‌పుట్ ఫారమ్, ఏజెంట్ స్థితి బ్యాడ్జ్‌లు, కథన అవుట్‌పుట్ ప్రాంతం, విస్తరించగల వివరాల ప్యానెల్‌లు |
| `style.css` | స్థితి బ్యాడ్జ్ రంగు స్థితులతో కూడిన కనిష్ఠ స్టైలింగ్ (వేచి ఉంది, నడుస్తోంది, పూర్తయింది, లోపం) |
| `app.js` | Fetch కాల్, `ReadableStream` లైన్ రీడర్, DOM నవీకరణ లాజిక్ |

> **చిట్కా:** దీన్ని `index.html` లేఅవుట్‌ను ముందుగా చూడటానికి నేరుగా మీ బ్రౌజర్‌లో తెరవండి. ఇంకా బ్యాకెండ్ లేనందున ఏదీ పనిచేయదు, కానీ నిర్మాణాన్ని చూడవచ్చు.

### స్ట్రీమ్ రీడర్ ఎలా పనిచేస్తుంది

దీనిలోని క్రింది భాగం `app.js` ప్రతిస్పందన బాడీని ఒక్కో చంక్‌గా చదివి, న్యూలైన్ సరిహద్దుల వద్ద విభజిస్తుంది:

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

ప్రతి పార్స్ చేసిన సందేశం `handleMessage()`కు పంపబడుతుంది. ఇది సంబంధిత DOM ఎలిమెంట్‌ను దీని ఆధారంగా నవీకరిస్తుంది: `msg.type`. మిగిలిన బఫర్‌ను స్ట్రీమ్ ముగిసిన తర్వాత ఎలా నిర్వహిస్తుందో తెలుసుకోవడానికి `app.js` లోని పూర్తి ఫంక్షన్‌ను చూడండి.

---

## అభ్యాసాలు

### అభ్యాసం 1: Python బ్యాకెండ్‌ను UIతో అమలు చేయండి

Python (FastAPI) వేరియంట్‌లో ఇప్పటికే స్ట్రీమింగ్ API ఎండ్‌పాయింట్ ఉంది. చేయాల్సిన ఏకైక మార్పు `ui/` ఫోల్డర్‌ను స్టాటిక్ ఫైళ్లుగా మౌంట్ చేయడం.

**1.1** Python API డైరెక్టరీకి వెళ్లి డిపెండెన్సీలను ఇన్‌స్టాల్ చేయండి:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** సర్వర్‌ను ప్రారంభించండి:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** మీ బ్రౌజర్‌లో ఈ చిరునామాను `http://localhost:8000`తెరవండి. మూడు టెక్స్ట్ ఫీల్డ్‌లు, “కథనాన్ని రూపొందించు” ബട്ടన్ എന്നിവతో కూడిన Zava Creative Writer UI കാണాలి.

**1.4** క్లిక్ చేయండి **కథనాన్ని రూపొందించు** డిఫాల్ట్ విలువలతో. ఏజెంట్ స్థితి మార్పులు, అవుట్‌పుట్ ప్యానెల్‌లోని కథన పాఠ్యాన్ని గమనించండి. ఎడిటర్ సవరణ కోరితే, రచయిత మరియు ఎడిటర్ మళ్లీ నడుస్తారు.

ఎడిటర్ చెల్లని JSON లేదా గుర్తించని నిర్ణయాన్ని ఇచ్చినప్పుడు, కథనం ఆమోదించబడిందని ఊహించకుండా బ్యాకెండ్ లోపాన్ని పంపుతుంది.

> **సమస్య పరిష్కారం:** పేజీలో UIకి బదులుగా JSON ప్రతిస్పందన కనిపిస్తే, స్టాటిక్ ఫైళ్లను మౌంట్ చేసే నవీకరించిన `main.py` సర్వర్‌ను నడుపుతున్నారని నిర్ధారించుకోండి. ఆ `/api/article` ఎండ్‌పాయింట్ ఇప్పటికీ దాని అసలు పాత్‌లో పనిచేస్తుంది; స్టాటిక్ ఫైల్ మౌంట్ మిగతా అన్ని రూట్‌లలో UIని అందిస్తుంది.

**ఇది ఎలా పనిచేస్తుంది:** నవీకరించిన `main.py` దిగువన ఒకే లైన్‌ను జోడిస్తుంది:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

ఇది ప్రతి ఫైల్‌ను `zava-creative-writer-local/ui/` నుంచి స్టాటిక్ ఆస్తిగా అందిస్తుంది; డిఫాల్ట్ డాక్యుమెంట్‌గా `index.html` ను ఉపయోగిస్తుంది. `/api/article` POST రూట్ స్టాటిక్ మౌంట్‌కు ముందే నమోదు చేయబడుతుంది, కాబట్టి దానికి ప్రాధాన్యత ఉంటుంది.

---

### అభ్యాసం 2: JavaScript వేరియంట్‌కు వెబ్ సర్వర్‌ను జోడించండి

JavaScript వేరియంట్ ప్రస్తుతం CLI అప్లికేషన్ (`main.mjs`)గా ఉంది. ఒక కొత్త ఫైల్, `server.mjs`అదే ఏజెంట్ మాడ్యూల్‌లను HTTP సర్వర్ వెనుక అమర్చి, భాగస్వామ్య UIని అందిస్తుంది.

**2.1** JavaScript డైరెక్టరీకి వెళ్లి డిపెండెన్సీలను ఇన్‌స్టాల్ చేయండి:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** వెబ్ సర్వర్‌ను ప్రారంభించండి:

```bash
node server.mjs
```

```powershell
node server.mjs
```

మీకు ఇలా కనిపించాలి:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** మీ బ్రౌజర్‌లో `http://localhost:3000` తెరిచి, క్లిక్ చేయండి **కథనాన్ని రూపొందించు**. JavaScript బ్యాకెండ్ అదే UIని అందిస్తుంది; దాని స్థితి సందేశాలను Python బ్యాకెండ్‌తో పోల్చండి.

**కోడ్‌ను అధ్యయనం చేయండి:** తెరిచి `server.mjs` ముఖ్యమైన నమూనాలను గమనించండి:

- **స్టాటిక్ ఫైల్‌లను అందించడం** Node.js అంతర్నిర్మిత `http`, `fs`ను, అలాగే `path` మాడ్యూల్‌లను ఉపయోగిస్తుంది; బాహ్య ఫ్రేమ్‌వర్క్ అవసరం లేదు.
- **పాత్-ట్రావర్సల్ రక్షణ** అభ్యర్థించిన పాత్‌ను సాధారణీకరించి, అది `ui/` డైరెక్టరీ పరిధిలోనే ఉందని నిర్ధారిస్తుంది.
- **NDJSON స్ట్రీమింగ్** ఒక `sendLine()` సహాయక ఫంక్షన్‌ను ఉపయోగిస్తుంది. ఇది ప్రతి ఆబ్జెక్ట్‌ను సీరియలైజ్ చేసి, అంతర్గత న్యూలైన్‌లను తొలగించి, చివర్లో న్యూలైన్‌ను జతచేస్తుంది.
- **ఏజెంట్ ఆర్కెస్ట్రేషన్** ఇప్పటికే ఉన్న `researcher.mjs`, `product.mjs`, `writer.mjs`మరియు `editor.mjs` మాడ్యూల్‌లను మార్పు లేకుండా మళ్లీ ఉపయోగిస్తుంది.

<details>
<summary>server.mjs నుంచి ముఖ్యమైన కోడ్ భాగం</summary>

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

### అభ్యాసం 3: C# వేరియంట్‌కు మినిమల్ APIని జోడించండి

C# వేరియంట్ ప్రస్తుతం కన్సోల్ అప్లికేషన్‌గా ఉంది. ఒక కొత్త ప్రాజెక్ట్, `csharp-web`అదే పైప్‌లైన్‌ను వెబ్ సర్వీస్‌గా అందించడానికి ASP.NET Core మినిమల్ APIలను ఉపయోగిస్తుంది.

**3.1** C# వెబ్ ప్రాజెక్ట్‌కు వెళ్లి ప్యాకేజీలను పునరుద్ధరించండి:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** వెబ్ సర్వర్‌ను అమలు చేయండి:

```bash
dotnet run
```

```powershell
dotnet run
```

మీకు ఇలా కనిపించాలి:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** మీ బ్రౌజర్‌లో `http://localhost:5000` తెరిచి, క్లిక్ చేయండి **కథనాన్ని రూపొందించు**.

**కోడ్‌ను అధ్యయనం చేయండి:** తెరవండి `Program.cs` డైరెక్టరీలో, ఈ అంశాలను గమనించండి: `csharp-web` లో గమనించండి:

- ప్రాజెక్ట్ ఫైల్‌లో `Microsoft.NET.Sdk.Web` కు బదులుగా `Microsoft.NET.Sdk`ఉపయోగించబడింది; ఇది ASP.NET Core మద్దతును జోడిస్తుంది.
- స్టాటిక్ ఫైళ్లు `UseDefaultFiles` ద్వారా అందించబడతాయి; `UseStaticFiles` భాగస్వామ్య `ui/` డైరెక్టరీని సూచిస్తాయి.
- ది `/api/article` ఎండ్‌పాయింట్ NDJSON లైన్‌లను నేరుగా `HttpContext.Response` కు వ్రాసి, నిజ-సమయ స్ట్రీమింగ్ కోసం ప్రతి లైన్ తర్వాత ఫ్లష్ చేస్తుంది.
- ఏజెంట్ లాజిక్ అంతా (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) కన్సోల్ వెర్షన్‌లో ఉన్నదే.

<details>
<summary>csharp-web నుంచి ముఖ్యమైన కోడ్ భాగం/Program.cs</summary>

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

### అభ్యాసం 4: ఏజెంట్ స్థితి బ్యాడ్జ్‌లను పరిశీలించండి

ఇప్పుడు UIని పరిశీలించినందున, ఫ్రంట్ ఎండ్ స్థితి బ్యాడ్జ్‌లను ఎలా నవీకరిస్తుందో చూడండి. నిజమైన ప్రోగ్రెస్ అనేది బ్యాకెండ్, మోడల్, స్ట్రీమ్ విజయవంతంగా పూర్తవడంపై ఆధారపడి ఉంటుంది.

**4.1** మీ ఎడిటర్‌లో `zava-creative-writer-local/ui/app.js` తెరవండి.

**4.2** ఫంక్షన్‌ను `handleMessage()` కనుగొనండి. సందేశ రకాలను DOM నవీకరణలకు ఇది ఎలా మ్యాప్ చేస్తుందో గమనించండి:

| సందేశ రకం | UI చర్య |
|-------------|-----------|
| `message` “researcher” ఉన్న | Researcher బ్యాడ్జ్‌ను “నడుస్తోంది”గా సెట్ చేస్తుంది |
| `researcher` | Researcher బ్యాడ్జ్‌ను “పూర్తయింది”గా సెట్ చేసి, Research Results ప్యానెల్‌లో ఫలితాలను నింపుతుంది |
| `marketing` | Product Search బ్యాడ్జ్‌ను “పూర్తయింది”గా సెట్ చేసి, Product Matches ప్యానెల్‌లో ఫలితాలను నింపుతుంది |
| `writer` తో `data.start` | Writer బ్యాడ్జ్‌ను “నడుస్తోంది”గా సెట్ చేసి, కథన అవుట్‌పుట్‌ను క్లియర్ చేస్తుంది |
| `partial` | టోకెన్ పాఠ్యాన్ని కథన అవుట్‌పుట్‌కు జతచేస్తుంది |
| `writer` తో `data.complete` | Writer బ్యాడ్జ్‌ను “పూర్తయింది”గా సెట్ చేస్తుంది |
| `editor` | Editor బ్యాడ్జ్‌ను “పూర్తయింది”గా సెట్ చేసి, Editor Feedback ప్యానెల్‌లో ఫలితాలను నింపుతుంది |

**4.3** ఏజెంట్ రూపొందించిన ముడి JSONను పరిశీలించడానికి, కథనం కింద ఉన్న “Research Results”, “Product Matches”, “Editor Feedback” విస్తరించగల ప్యానెల్‌లను తెరవండి.

---

### అభ్యాసం 5: UIని అనుకూలీకరించండి (అదనపు సవాలు)

ఈ మెరుగుదలల్లో ఒకటి లేదా అంతకంటే ఎక్కువ ప్రయత్నించండి:

**5.1 పదాల సంఖ్యను జోడించండి.** రచయిత పని పూర్తిచేసిన తర్వాత, అవుట్‌పుట్ ప్యానెల్ కింద కథనంలోని పదాల సంఖ్యను చూపండి. దీన్ని `handleMessage` లో, `type === "writer"` మరియు `data.complete` నిజం అయినప్పుడు లెక్కించవచ్చు:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 మళ్లీ ప్రయత్నించే సూచికను జోడించండి.** ఎడిటర్ సవరణ కోరినప్పుడు, పైప్‌లైన్ మళ్లీ నడుస్తుంది. స్థితి ప్యానెల్‌లో “సవరణ 1” లేదా “సవరణ 2” బ్యానర్‌ను చూపండి. ఈ `message` రకం “Revision”ను కలిగి ఉన్నప్పుడు గమనించి, కొత్త DOM ఎలిమెంట్‌ను నవీకరించండి.

**5.3 డార్క్ మోడ్.** ఒక టాగుల్ బటన్, అలాగే `.dark` క్లాస్‌ను `<body>`కు జోడించండి. `style.css` లో నేపథ్యం, పాఠ్యం, ప్యానెల్ రంగులను `body.dark` సెలెక్టర్‌తో మార్చండి.

---

## సారాంశం

| మీరు చేసినది | ఎలా |
|-------------|-----|
| Python బ్యాకెండ్ నుంచి UIని అందించారు | దీనిని మౌంట్ చేశారు `ui/` ఫోల్డర్‌ను `StaticFiles` తో FastAPIలో |
| JavaScript వేరియంట్‌కు HTTP సర్వర్‌ను జోడించారు | దీన్ని సృష్టించారు `server.mjs` అంతర్నిర్మిత Node.js `http` మాడ్యూల్‌ను ఉపయోగించి |
| Cకి వెబ్ APIని జోడించారు# # వేరియంట్‌కు | కొత్త `csharp-web` ప్రాజెక్ట్‌ను ASP.NET Core minimal APIsతో రూపొందించారు |
| బ్రౌజర్‌లో స్ట్రీమింగ్ NDJSONను ఉపయోగించారు | ఉపయోగించారు `fetch()` తో `ReadableStream` మరియు ప్రతి లైన్‌ వారీ JSON పార్సింగ్‌తో |
| UIని నిజ సమయంలో నవీకరించారు | సందేశ రకాలను DOM నవీకరణలకు మ్యాప్ చేశారు (బ్యాడ్జ్‌లు, వచనం, మడతపెట్టగల ప్యానెల్‌లు) |

---

## ముఖ్యాంశాలు

1. ఒక **భాగస్వామ్య స్థిర ఫ్రంట్ ఎండ్** అదే స్ట్రీమింగ్ ప్రోటోకాల్‌ను ఉపయోగించే ఏ బ్యాకెండ్‌తోనైనా పనిచేయగలదు; OpenAI-అనుకూల API నమూనా విలువను ఇది మరింత బలపరుస్తుంది.
2. **న్యూలైన్‌తో వేరు చేసిన JSON (NDJSON)** బ్రౌజర్‌లో సహజంగా పనిచేసే సరళమైన స్ట్రీమింగ్ ఫార్మాట్ `ReadableStream` API.
3. ఈ **Python వేరియంట్‌కు** ఇప్పటికే FastAPI ఎండ్‌పాయింట్ ఉండటంతో అతి తక్కువ మార్పులే అవసరమయ్యాయి; JavaScript మరియు C# # వేరియంట్‌లకు పలుచని HTTP ర్యాపర్ అవసరమైంది.
4. UIని ఇలా ఉంచడం **వెనిల్లా HTML/CSS/JS** బిల్డ్ టూల్స్, ఫ్రేమ్‌వర్క్ డిపెండెన్సీలు, వర్క్‌షాప్ అభ్యాసకుల కోసం అదనపు సంక్లిష్టతను నివారిస్తుంది.
5. అదే ఏజెంట్ మాడ్యూల్‌లు (Researcher, Product, Writer, Editor) ఎలాంటి మార్పులు లేకుండా మళ్లీ ఉపయోగించబడతాయి; మారేది ట్రాన్స్‌పోర్ట్ లేయర్ మాత్రమే.

---

## మరింత చదవండి

| వనరు | లింక్ |
|----------|------|
| MDN: రీడబుల్ స్ట్రీమ్‌లను ఉపయోగించడం | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI స్టాటిక్ ఫైళ్లు | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core స్టాటిక్ ఫైళ్లు | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON స్పెసిఫికేషన్ | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

కొనసాగించండి: [భాగం 13: వర్క్‌షాప్ పూర్తయింది](part13-workshop-complete.md) ఈ వర్క్‌షాప్‌లో మీరు రూపొందించిన ప్రతిదాని సారాంశం కోసం.

---

[← భాగం 11: టూల్ కాలింగ్](part11-tool-calling.md) | [భాగం 13: వర్క్‌షాప్ పూర్తయింది →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->