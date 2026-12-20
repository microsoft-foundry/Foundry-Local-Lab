![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# பகுதி 12: Zava Creative Writer-க்கான வலை UI உருவாக்குதல்

> **குறிக்கோள்:** Zava Creative Writer-க்கு உலாவி அடிப்படையிலான முன்பக்கத்தைச் சேர்த்து, பல முகவர் செயல்முறை நிகழ்நேரத்தில் இயங்குவதைப் பார்க்கவும்; முகவர்களின் நேரடி நிலைக் குறிச்சொற்களும், கட்டுரை உரை ஸ்ட்ரீமிங்கும் ஒரே உள்ளூர் வலைச் சேவையகத்திலிருந்து வழங்கப்படும்.

இல் [பகுதி 7](part7-zava-creative-writer.md) நீங்கள் Zava Creative Writer-ஐ ஒரு **CLI பயன்பாடாக** (JavaScript, C#) மற்றும் ஒரு **தலைப்பில்லா API ஆக** (Python). இந்த ஆய்வகத்தில், பகிரப்பட்ட **வெண்ணிலா HTML/CSS/JavaScript** முன்பக்கத்தை ஒவ்வொரு பின்பக்கத்துடனும் இணைப்பீர்கள்; இதனால் பயனர்கள் முனையத்திற்குப் பதிலாக உலாவி வழியாகச் செயல்முறையுடன் தொடர்புகொள்ள முடியும்.

---

## நீங்கள் கற்றுக்கொள்வது

| குறிக்கோள் | விளக்கம் |
|-----------|-------------|
| பின்பக்கத்திலிருந்து நிலையான கோப்புகளை வழங்குதல் | ஒரு HTML/CSS/JS கோப்பகத்தை உங்கள் API வழித்தடத்துடன் இணைத்தல் |
| உலாவியில் ஸ்ட்ரீமிங் NDJSON-ஐப் பயன்படுத்துதல் | Fetch API-ஐப் பயன்படுத்தி `ReadableStream` புதிய வரிகளால் பிரிக்கப்பட்ட JSON-ஐ வாசித்தல் |
| ஸ்ட்ரீமிங் செய்திகள் | பின்பக்கங்களின் முன்னேற்றச் செய்திகளையும் அவற்றுக்கிடையிலான அறியப்பட்ட வேறுபாடுகளையும் ஒப்பிடுதல் |
| படிப்படியான UI புதுப்பிப்புகள் | முகவர் நிலைக் குறிச்சொற்களைப் புதுப்பித்து, கட்டுரை உரையை டோக்கன் தோறும் ஸ்ட்ரீம் செய்தல் |
| CLI பயன்பாட்டில் HTTP அடுக்கைச் சேர்த்தல் | ஏற்கனவே உள்ள ஒருங்கிணைப்பாளர் தர்க்கத்தை Express-பாணி சேவையகத்தில் இணைத்தல் (JS) அல்லது ASP.NET Core குறைந்தபட்ச API (C#) |

---

## கட்டமைப்பு

UI என்பது ஒரே தொகுப்பான நிலையான கோப்புகள் (`index.html`, `style.css`, `app.js`) மூன்று பின்பக்கங்களும் பகிர்ந்துகொள்கின்றன. ஒவ்வொரு பின்பக்கமும் ஒரே இரண்டு வழித்தடங்களை வழங்குகிறது:

![Zava UI கட்டமைப்பு — மூன்று பின்பக்கங்களுடன் பகிரப்பட்ட முன்பக்கம்](../../../images/part12-architecture.svg)

| வழித்தடம் | முறை | பயன் |
|-------|--------|---------|
| `/` | GET | நிலையான UI-ஐ வழங்குகிறது |
| `/api/article` | POST | பல முகவர் செயல்முறையை இயக்கி, முன்னேற்றச் செய்திகளை ஸ்ட்ரீம் செய்கிறது |

முன்பக்கம் JSON உடலை அனுப்பி, பதிலை புதிய வரிகளால் பிரிக்கப்பட்ட JSON ஆக வாசிக்கிறது (NDJSON). இது `type` புலம் உள்ள பொருள் வரிகளைச் செயலாக்கி, சரியான பலகையைப் புதுப்பிக்கிறது; மற்ற JSON வரிகளைப் புறக்கணிக்கிறது:

கோரிக்கை உடலில் `research`, `products`உம் `assignment` சரம் புலங்களும் உள்ளன. பின்பக்கங்கள் பதிலின் ஊடக வகையை `text/event-stream`என அமைத்தாலும், அவை Server-Sent Events கட்டமைப்பைப் பயன்படுத்துவதில்லை (`data:` வரிகளையும் வெற்று வரி பிரிப்பான்களையும்).

Python பின்பக்கம் ஒவ்வொரு முன்னேற்றச் செய்தியையும், இறுதி மதிப்பீட்டு வரிசையையும் தனித்த JSON வரியில் வெளியிடுகிறது. மூன்று பின்பக்கங்களும் ஒரே விதமாகச் செயல்படுகின்றனவா என்பது சரிபார்க்கப்படவில்லை.

| செய்தி வகை | பொருள் |
|-------------|---------|
| `message` | நிலைப் புதுப்பிப்பு (எ.கா. "ஆராய்ச்சியாளர் முகவர் பணி தொடங்குகிறது...") |
| `researcher` | ஆராய்ச்சி முடிவுகள் தயாராக உள்ளன |
| `marketing` | தயாரிப்புத் தேடல் முடிவுகள் தயாராக உள்ளன |
| `writer` | எழுத்தாளர் தொடங்கினார் அல்லது முடித்தார் (கொண்டுள்ளது `{ start: true }` அல்லது `{ complete: true }`) |
| `partial` | எழுத்தாளரிடமிருந்து ஸ்ட்ரீம் செய்யப்பட்ட ஒற்றை டோக்கன் (கொண்டுள்ளது `{ text: "..." }`) |
| `editor` | தொகுப்பாளரின் தீர்ப்பு தயாராக உள்ளது |
| `error` | ஏதோ தவறு ஏற்பட்டது |

![உலாவியில் செய்தி வகை வழிப்படுத்தல்](../../../images/part12-message-types.svg)

![ஸ்ட்ரீமிங் வரிசை — உலாவிக்கும் பின்பக்கத்திற்கும் இடையிலான தொடர்பு](../../../images/part12-streaming-sequence.svg)

---

## முன்தேவைகள்

- நிறைவு செய்தல் [பகுதி 7: Zava Creative Writer](part7-zava-creative-writer.md)
- ஆதரிக்கப்படும் Foundry Local தளம்: Windows 11, பதிப்பு 24H2 (கட்டமைப்பு 26100) அல்லது அதற்குப் பிந்தையது, அல்லது macOS/ஆதரிக்கப்படும் கட்டமைப்பில் Linux. தள விவரங்களுக்கு [Foundry Local SDK குறிப்பு ஆவணத்தைப்](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) பார்க்கவும்.
- நீங்கள் இயக்கத் திட்டமிடும் பின்பக்கத்திற்கான இயக்கநேரம்: **Python 3.11–3.14**, **Node.js 22 அல்லது அதற்குப் பிந்தையது**, அல்லது **.NET 10 SDK**.
- இணைய அணுகலும் முதல் இயக்கத்திற்குப் போதுமான வட்டு இடமும். ஒவ்வொரு பின்பக்கமும் SDK-ஐப் பயன்படுத்தி `phi-3.5-mini` ஏற்கெனவே தற்காலிகமாகச் சேமிக்கப்படவில்லை என்றால் பதிவிறக்கும்; Foundry Local CLI-ஐ நிறுவவோ, மாதிரியை முன்கூட்டியே பதிவிறக்கவோ தேவையில்லை.
- நவீன வலை உலாவி (Chrome, Edge, Firefox அல்லது Safari)

---

## பகிரப்பட்ட UI

எந்தப் பின்பக்கக் குறியீட்டையும் மாற்றுவதற்கு முன், மூன்று மொழிப் பாதைகளும் பயன்படுத்தும் முன்பக்கத்தை ஆராய சிறிது நேரம் ஒதுக்குங்கள். கோப்புகள் இங்கே உள்ளன `zava-creative-writer-local/ui/`:

| கோப்பு | பயன் |
|------|---------|
| `index.html` | பக்க அமைப்பு: உள்ளீட்டுப் படிவம், முகவர் நிலைக் குறிச்சொற்கள், கட்டுரை வெளியீட்டுப் பகுதி, விரிக்கக்கூடிய விவரப் பலகைகள் |
| `style.css` | நிலை குறிச்சொற்களுக்கான வண்ண நிலைகளுடன் கூடிய குறைந்தபட்ச பாணியமைப்பு (காத்திருக்கிறது, இயங்குகிறது, முடிந்தது, பிழை) |
| `app.js` | Fetch அழைப்பு, `ReadableStream` வரி வாசிப்பான், மற்றும் DOM புதுப்பிப்பு தர்க்கம் |

> **குறிப்பு:** திறக்கவும் `index.html` அமைப்பை முன்னோட்டமிட நேரடியாக உங்கள் உலாவியில். பின்பக்கம் இல்லாததால் எதுவும் இன்னும் இயங்காது; ஆனால் அமைப்பைப் பார்க்கலாம்.

### ஸ்ட்ரீம் வாசிப்பான் எவ்வாறு செயல்படுகிறது

இதிலுள்ள பின்வரும் பகுதி `app.js` பதில் உடலைத் துண்டு துண்டாக வாசித்து, புதிய வரி எல்லைகளில் பிரிக்கிறது:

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

பகுக்கப்பட்ட ஒவ்வொரு செய்தியும் அனுப்பப்படுவது `handleMessage()`க்கு; இது `msg.type`அடிப்படையில் தொடர்புடைய DOM உறுப்பைப் புதுப்பிக்கிறது. மீதமுள்ள இடையகத்தை ஸ்ட்ரீம் முடிந்த பிறகு இது எவ்வாறு கையாள்கிறது என்பதைப் பார்க்க, முழுச் செயல்பாட்டைப் `app.js` பார்க்கவும்.

---

## பயிற்சிகள்

### பயிற்சி 1: UI உடன் Python பின்பக்கத்தை இயக்குதல்

Python (FastAPI) மாறுபாட்டில் ஏற்கெனவே ஸ்ட்ரீமிங் API முனைப்புள்ளி உள்ளது. ஒரே மாற்றம், `ui/` கோப்பகத்தை நிலையான கோப்புகளாக ஏற்றுவதுதான்.

**1.1** Python API கோப்பகத்திற்குச் சென்று சார்புகளை நிறுவவும்:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** சேவையகத்தைத் தொடங்கவும்:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** உங்கள் உலாவியைத் திறந்து செல்லவும் `http://localhost:8000`. மூன்று உரைப் புலங்களும் "Generate Article" பொத்தானும் கொண்ட Zava Creative Writer UI-ஐக் காண்பீர்கள்.

**1.4** சொடுக்கவும் **Generate Article** இயல்புநிலை மதிப்புகளைப் பயன்படுத்தி. முகவர் நிலை மாற்றங்களையும் வெளியீட்டுப் பலகையில் வரும் கட்டுரை உரையையும் கவனியுங்கள். தொகுப்பாளர் திருத்தம் கோரினால், எழுத்தாளரும் தொகுப்பாளரும் மீண்டும் இயங்குவார்கள்.

தொகுப்பாளர் செல்லாத JSON அல்லது அறியப்படாத முடிவை வழங்கினால், கட்டுரை அங்கீகரிக்கப்பட்டதாகக் கருதுவதற்குப் பதிலாக பின்பக்கம் பிழையை அனுப்பும்.

> **சரிசெய்தல்:** பக்கம் UI-க்குப் பதிலாக JSON பதிலைக் காட்டினால், நிலையான கோப்புகளை ஏற்றும் புதுப்பிக்கப்பட்ட `main.py` ஐ இயக்குகிறீர்கள் என்பதை உறுதிசெய்யவும். அந்த `/api/article` முனைப்புள்ளி அதன் அசல் பாதையில் தொடர்ந்து செயல்படும்; நிலையான கோப்பு ஏற்றம் மற்ற எல்லா வழித்தடங்களிலும் UI-ஐ வழங்கும்.

**இது எவ்வாறு செயல்படுகிறது:** புதுப்பிக்கப்பட்ட `main.py` கீழே ஒரே வரியைச் சேர்க்கிறது:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

இது ஒவ்வொரு கோப்பையும் `zava-creative-writer-local/ui/` இலிருந்து நிலையான சொத்தாக வழங்குகிறது; `index.html` இயல்புநிலை ஆவணமாக இருக்கும். இந்த `/api/article` POST வழித்தடம் நிலையான ஏற்றத்துக்கு முன்பே பதிவு செய்யப்படுவதால், அதற்கே முன்னுரிமை கிடைக்கும்.

---

### பயிற்சி 2: JavaScript மாறுபாட்டில் வலைச் சேவையகத்தைச் சேர்த்தல்

JavaScript மாறுபாடு தற்போது CLI பயன்பாடாக உள்ளது (`main.mjs`). புதிய கோப்பு, `server.mjs`, அதே முகவர் தொகுதிகளை HTTP சேவையகத்துக்குப் பின்னால் இணைத்து, பகிரப்பட்ட UI-ஐ வழங்குகிறது.

**2.1** JavaScript கோப்பகத்திற்குச் சென்று சார்புகளை நிறுவவும்:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** வலைச் சேவையகத்தைத் தொடங்கவும்:

```bash
node server.mjs
```

```powershell
node server.mjs
```

பின்வருவதைப் பார்க்க வேண்டும்:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** திறக்கவும் `http://localhost:3000` உங்கள் உலாவியில், பின்னர் சொடுக்கவும் **Generate Article**. JavaScript பின்பக்கம் அதே UI-ஐ வழங்குகிறது; அதன் நிலைச் செய்திகளை Python பின்பக்கத்துடன் ஒப்பிடுங்கள்.

**குறியீட்டை ஆராயுங்கள்:** திறக்கவும் `server.mjs` முக்கிய வடிவங்களைக் கவனியுங்கள்:

- **நிலையான கோப்பு வழங்கல்** Node.js-இல் உள்ளமைக்கப்பட்ட `http`, `fs`மற்றும் `path` தொகுதிகளைப் பயன்படுத்துகிறது; வெளிப்புற கட்டமைப்பு எதுவும் தேவையில்லை.
- **பாதைத் தாண்டல் பாதுகாப்பு** கோரப்பட்ட பாதையை இயல்பாக்கி, அது `ui/` கோப்பகத்திற்குள்ளேயே இருப்பதைச் சரிபார்க்கிறது.
- **NDJSON ஸ்ட்ரீமிங்** ஒவ்வொரு பொருளையும் தொடர் வடிவமாக்கி, உள்ளக புதிய வரிகளை நீக்கி, இறுதியில் புதிய வரியைச் சேர்க்கும் `sendLine()` உதவிச் செயல்பாட்டைப் பயன்படுத்துகிறது.
- **முகவர் ஒருங்கிணைப்பு** ஏற்கெனவே உள்ள `researcher.mjs`, `product.mjs`, `writer.mjs`மற்றும் `editor.mjs` தொகுதிகளை மாற்றமின்றி மீண்டும் பயன்படுத்துகிறது.

<details>
<summary>server.mjs-இலிருந்து முக்கிய பகுதி</summary>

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

### பயிற்சி 3: C மாறுபாட்டில் குறைந்தபட்ச API-ஐச் சேர்த்தல்# மாறுபாடு

C# மாறுபாடு தற்போது கன்சோல் பயன்பாடாக உள்ளது. புதிய திட்டமான `csharp-web`, அதே செயல்முறையை வலைச் சேவையாக வழங்க ASP.NET Core குறைந்தபட்ச API-களைப் பயன்படுத்துகிறது.

**3.1** C# வலைத் திட்டத்திற்குச் சென்று தொகுப்புகளை மீட்டமைக்கவும்:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** வலைச் சேவையகத்தை இயக்கவும்:

```bash
dotnet run
```

```powershell
dotnet run
```

பின்வருவதைப் பார்க்க வேண்டும்:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** திறக்கவும் `http://localhost:5000` உங்கள் உலாவியில், பின்னர் சொடுக்கவும் **Generate Article**.

**குறியீட்டை ஆராயுங்கள்:** திறக்கவும் `Program.cs` கோப்பகத்தில், பின்வருவனவற்றைக் கவனியுங்கள்: `csharp-web` மேலும் கவனிக்கவும்:

- திட்டக் கோப்பு இதைப் பயன்படுத்துகிறது `Microsoft.NET.Sdk.Web` இதற்குப் பதிலாக `Microsoft.NET.Sdk`, இது ASP.NET Core ஆதரவைச் சேர்க்கிறது.
- நிலையான கோப்புகள் வழங்கப்படுவது `UseDefaultFiles` வழியாக; மேலும் `UseStaticFiles` பகிரப்பட்ட `ui/` கோப்பகத்தைக் குறிக்கிறது.
- இந்த `/api/article` முனைப்புள்ளி NDJSON வரிகளை நேரடியாக `HttpContext.Response` எழுதி, நிகழ்நேர ஸ்ட்ரீமிங்கிற்காக ஒவ்வொரு வரிக்குப் பிறகும் வெளியேற்றுகிறது.
- அனைத்து முகவர் தர்க்கமும் (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) கன்சோல் பதிப்பில் உள்ளதைப் போலவே உள்ளது.

<details>
<summary>csharp-web-இலிருந்து முக்கிய பகுதி/Program.cs</summary>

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

### பயிற்சி 4: முகவர் நிலைக் குறிச்சொற்களை ஆராய்தல்

இப்போது UI-ஐ ஆராய்ந்துவிட்டதால், முன்பக்கம் நிலைக் குறிச்சொற்களை எவ்வாறு புதுப்பிக்கிறது என்பதைப் பாருங்கள். உண்மையான முன்னேற்றம் பின்பக்கம், மாதிரி மற்றும் ஸ்ட்ரீம் வெற்றிகரமாக நிறைவடைவதைப் பொறுத்தது.

**4.1** திறக்கவும் `zava-creative-writer-local/ui/app.js` உங்கள் திருத்தியில்.

**4.2** கண்டறியவும் `handleMessage()` செயல்பாட்டை. செய்தி வகைகளை DOM புதுப்பிப்புகளுடன் அது எவ்வாறு இணைக்கிறது என்பதைக் கவனியுங்கள்:

| செய்தி வகை | UI செயல் |
|-------------|-----------|
| `message` "researcher" உள்ள | ஆராய்ச்சியாளர் குறிச்சொல்லை "இயங்குகிறது" என அமைக்கிறது |
| `researcher` | ஆராய்ச்சியாளர் குறிச்சொல்லை "முடிந்தது" என அமைத்து, ஆராய்ச்சி முடிவுகள் பலகையில் தரவை நிரப்புகிறது |
| `marketing` | தயாரிப்புத் தேடல் குறிச்சொல்லை "முடிந்தது" என அமைத்து, தயாரிப்பு பொருத்தங்கள் பலகையில் தரவை நிரப்புகிறது |
| `writer` உடன் `data.start` | எழுத்தாளர் குறிச்சொல்லை "இயங்குகிறது" என அமைத்து, கட்டுரை வெளியீட்டை அழிக்கிறது |
| `partial` | டோக்கன் உரையை கட்டுரை வெளியீட்டில் சேர்க்கிறது |
| `writer` உடன் `data.complete` | எழுத்தாளர் குறிச்சொல்லை "முடிந்தது" என அமைக்கிறது |
| `editor` | தொகுப்பாளர் குறிச்சொல்லை "முடிந்தது" என அமைத்து, தொகுப்பாளர் கருத்துப் பலகையில் தரவை நிரப்புகிறது |

**4.3** ஒவ்வொரு முகவரும் உருவாக்கிய மூல JSON-ஐப் பார்க்க, கட்டுரைக்குக் கீழே உள்ள "ஆராய்ச்சி முடிவுகள்", "தயாரிப்பு பொருத்தங்கள்" மற்றும் "தொகுப்பாளர் கருத்து" விரிக்கக்கூடிய பலகைகளைத் திறக்கவும்.

---

### பயிற்சி 5: UI-ஐத் தனிப்பயனாக்குதல் (கூடுதல் சவால்)

இந்த மேம்பாடுகளில் ஒன்று அல்லது அதற்கு மேற்பட்டவற்றை முயற்சிக்கவும்:

**5.1 சொல் எண்ணிக்கையைச் சேர்த்தல்.** எழுத்தாளர் முடித்ததும், வெளியீட்டுப் பலகைக்குக் கீழே கட்டுரையின் சொல் எண்ணிக்கையைக் காட்டவும். இதைக் கணக்கிடலாம் `handleMessage` இல் `type === "writer"` மற்றும் `data.complete` உண்மையாக இருக்கும்போது:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 மீண்டும் முயற்சிக்கும் குறியீட்டைச் சேர்த்தல்.** தொகுப்பாளர் திருத்தம் கோரும்போது, செயல்முறை மீண்டும் இயங்கும். நிலைப் பலகையில் "திருத்தம் 1" அல்லது "திருத்தம் 2" பட்டையைக் காட்டவும். பின்வருவதை கவனிக்கவும் `message` "Revision" உள்ள வகை; பின்னர் புதிய DOM உறுப்பைப் புதுப்பிக்கவும்.

**5.3 இருண்ட பயன்முறை.** மாற்றுப் பொத்தானையும் ஒரு `.dark` வகுப்பையும் `<body>`இல் சேர்க்கவும். பின்னணி, உரை, பலகை வண்ணங்களை `style.css` இல், ஒரு `body.dark` தேர்வியுடன் மாற்றியமைக்கவும்.

---

## சுருக்கம்

| நீங்கள் செய்தவை | எப்படி |
|-------------|-----|
| Python பின்பக்கத்திலிருந்து UI-ஐ வழங்கினீர்கள் | ஐ `ui/` கோப்பகத்தை `StaticFiles` உடன் FastAPI-இல் இணைத்தீர்கள் |
| JavaScript மாறுபாட்டில் HTTP சேவையகத்தைச் சேர்த்தீர்கள் | உருவாக்கினீர்கள் `server.mjs` உள்ளமைக்கப்பட்ட Node.js `http` தொகுதியைப் பயன்படுத்தி |
| ஒரு வலை API சேர்க்கப்பட்டது, C# மாறுபாடு | புதிய `csharp-web` ASP.NET Core குறைந்தபட்ச APIகளைக் கொண்ட திட்டம் உருவாக்கப்பட்டது |
| உலாவியில் ஸ்ட்ரீமிங் NDJSON பயன்படுத்தப்பட்டது | பயன்படுத்தப்பட்டது `fetch()` உடன் `ReadableStream` வரிக்கு வரி JSON பாகுபடுத்தலும் |
| பயனர் இடைமுகம் நிகழ்நேரத்தில் புதுப்பிக்கப்பட்டது | செய்தி வகைகளை DOM புதுப்பிப்புகளுடன் இணைத்தது (பேட்ஜ்கள், உரை, சுருக்கி விரிக்கக்கூடிய பேனல்கள்) |

---

## முக்கிய குறிப்புகள்

1. ஒரு **பகிரப்பட்ட நிலையான முன்புறம்** அதே ஸ்ட்ரீமிங் நெறிமுறையைப் பேசும் எந்தப் பின்புறத்துடனும் செயல்படக்கூடும்; இது OpenAI-இணக்கமான API வடிவத்தின் மதிப்பை வலியுறுத்துகிறது.
2. **புதிய வரியால் பிரிக்கப்பட்ட JSON (NDJSON)** உலாவியின் `ReadableStream` API-யுடன் இயல்பாகச் செயல்படும் எளிய ஸ்ட்ரீமிங் வடிவமாகும்.
3. இந்த **Python மாறுபாட்டுக்கு** ஏற்கெனவே FastAPI எண்ட்பாயிண்ட் இருந்ததால் மிகக் குறைந்த மாற்றமே தேவைப்பட்டது; JavaScript மற்றும் C# மாறுபாடுகளுக்கு ஒரு மெல்லிய HTTP ரேப்பர் தேவைப்பட்டது.
4. பயனர் இடைமுகத்தை **வெண்ணிலா HTML/CSS/JS** என வைத்திருப்பதால், பணிமனையில் பங்கேற்பவர்களுக்கு உருவாக்கக் கருவிகள், ஃப்ரேம்வொர்க் சார்புகள் மற்றும் கூடுதல் சிக்கல்கள் தவிர்க்கப்படுகின்றன.
5. அதே ஏஜென்ட் தொகுதிகள் (ஆராய்ச்சியாளர், தயாரிப்பு, எழுத்தாளர், ஆசிரியர்) எந்த மாற்றமுமின்றி மீண்டும் பயன்படுத்தப்படுகின்றன; போக்குவரத்துப் படலம் மட்டுமே மாறுகிறது.

---

## மேலும் படிக்க

| வளம் | இணைப்பு |
|----------|------|
| MDN: வாசிக்கக்கூடிய ஸ்ட்ரீம்களைப் பயன்படுத்துதல் | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI நிலையான கோப்புகள் | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core நிலையான கோப்புகள் | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON விவரக்குறிப்பு | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

தொடரவும் [பகுதி 13: பணிமனை நிறைவு](part13-workshop-complete.md) இந்தப் பணிமனையில் நீங்கள் உருவாக்கிய அனைத்தையும் சுருக்கமாகப் பார்க்க.

---

[← பகுதி 11: கருவியை அழைத்தல்](part11-tool-calling.md) | [பகுதி 13: பணிமனை நிறைவு →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->