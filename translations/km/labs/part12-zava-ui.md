![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ផ្នែកទី 12៖ បង្កើត Web UI សម្រាប់ Zava Creative Writer

> **គោលដៅ:** បន្ថែម front end ដែលផ្អែកលើកម្មវិធីរុករកទៅក្នុង Zava Creative Writer ដើម្បីឱ្យអ្នកអាចមើលដំណើរការរបស់ multi-agent pipeline ក្នុងពេលជាក់ស្តែង ជាមួយស្លាកស្ថានភាព agent ដែលធ្វើបច្ចុប្បន្នភាពផ្ទាល់ និងអត្ថបទអត្ថបទដែលបញ្ជូនជាបន្តបន្ទាប់ ដោយបម្រើទាំងអស់ពី web server ក្នុងតំបន់តែមួយ។

នៅក្នុង [ផ្នែកទី 7](part7-zava-creative-writer.md) អ្នកបានស្វែងយល់ពី Zava Creative Writer ជា **កម្មវិធី CLI** (JavaScript, C#) និងជា **API ដែលមិនមាន UI** (Python). ក្នុងមន្ទីរពិសោធន៍នេះ អ្នកនឹងភ្ជាប់ front end រួមមួយដែលប្រើ **HTML ធម្មតា/CSS/JavaScript** ទៅ backend នីមួយៗ ដើម្បីឱ្យអ្នកប្រើអាចធ្វើអន្តរកម្មជាមួយ pipeline តាមរយៈកម្មវិធីរុករក ជាជាងស្ថានីយ។

---

## អ្វីដែលអ្នកនឹងរៀន

| គោលបំណង | ការពិពណ៌នា |
|-----------|-------------|
| បម្រើឯកសារឋិតិវន្តពី backend | ភ្ជាប់ថត HTML/CSS/JS នៅជាប់នឹង route API របស់អ្នក |
| ប្រើ NDJSON ដែលបញ្ជូនជាបន្តបន្ទាប់ក្នុងកម្មវិធីរុករក | ប្រើ Fetch API ជាមួយ `ReadableStream` ដើម្បីអាន JSON ដែលបំបែកដោយបន្ទាត់ថ្មី |
| សារដែលបញ្ជូនជាបន្តបន្ទាប់ | ប្រៀបធៀបសារវឌ្ឍនភាពរបស់ backend នីមួយៗ និងភាពខុសគ្នាដែលគេដឹង |
| ការធ្វើបច្ចុប្បន្នភាព UI ជាបន្តបន្ទាប់ | ធ្វើបច្ចុប្បន្នភាពស្លាកស្ថានភាព agent និងបញ្ជូនអត្ថបទអត្ថបទម្តងមួយ token |
| បន្ថែមស្រទាប់ HTTP ទៅកម្មវិធី CLI | រុំតក្កវិជ្ជា orchestrator ដែលមានស្រាប់ជាមួយ server រចនាប័ទ្ម Express (JS) ឬ ASP.NET Core minimal API (C#) |

---

## ស្ថាបត្យកម្ម

UI គឺជាសំណុំឯកសារឋិតិវន្តតែមួយ (`index.html`, `style.css`, `app.js`) ដែល backend ទាំងបីប្រើរួមគ្នា។ Backend នីមួយៗបង្ហាញ route ដូចគ្នាពីរ៖

![ស្ថាបត្យកម្ម Zava UI — front end រួមជាមួយ backend បី](../../../images/part12-architecture.svg)

| Route | វិធីសាស្ត្រ | គោលបំណង |
|-------|--------|---------|
| `/` | GET | បម្រើ UI ឋិតិវន្ត |
| `/api/article` | POST | ដំណើរការ multi-agent pipeline ហើយបញ្ជូនសារវឌ្ឍនភាពជាបន្តបន្ទាប់ |

Front end ផ្ញើ JSON body ហើយអានការឆ្លើយតបជា JSON ដែលបំបែកដោយបន្ទាត់ថ្មី (NDJSON). វាដំណើរការបន្ទាត់វត្ថុដោយប្រើ `type` field ដើម្បីធ្វើបច្ចុប្បន្នភាពផ្ទាំងត្រឹមត្រូវ ហើយមិនអើពើបន្ទាត់ JSON ផ្សេងទៀត៖

Request body មាន `research`, `products`, និង `assignment` field ជា string។ ទោះបី backend កំណត់ប្រភេទមេឌៀនៃការឆ្លើយតបជា `text/event-stream`ក៏ដោយ ពួកវាមិនប្រើទម្រង់ស៊ុម Server-Sent Events ទេ (`data:` បន្ទាត់ និងសញ្ញាកំណត់បន្ទាត់ទទេ).

Python backend បញ្ចេញសារវឌ្ឍនភាពនីមួយៗ និងអារេវាយតម្លៃចុងក្រោយនៅលើបន្ទាត់ JSON ដាច់ដោយឡែកពីគ្នា។ មិនទាន់បានផ្ទៀងផ្ទាត់ថា backend ទាំងបីមានឥរិយាបថដូចគ្នាទាំងស្រុងទេ។

| ប្រភេទសារ | អត្ថន័យ |
|-------------|---------|
| `message` | ការធ្វើបច្ចុប្បន្នភាពស្ថានភាព (ឧ. "កំពុងចាប់ផ្ដើមកិច្ចការរបស់ researcher agent...") |
| `researcher` | លទ្ធផលស្រាវជ្រាវរួចរាល់ហើយ |
| `marketing` | លទ្ធផលស្វែងរកផលិតផលរួចរាល់ហើយ |
| `writer` | Writer បានចាប់ផ្ដើម ឬបញ្ចប់ (មាន `{ start: true }` ឬ `{ complete: true }`) |
| `partial` | token មួយដែលបានបញ្ជូនជាបន្តបន្ទាប់ពី Writer (មាន `{ text: "..." }`) |
| `editor` | សាលក្រមរបស់ Editor រួចរាល់ហើយ |
| `error` | មានអ្វីមួយមិនប្រក្រតី |

![ការបញ្ជូនប្រភេទសារទៅកាន់ទីតាំងត្រឹមត្រូវក្នុងកម្មវិធីរុករក](../../../images/part12-message-types.svg)

![លំដាប់នៃការបញ្ជូនជាបន្តបន្ទាប់ — ការទំនាក់ទំនងរវាងកម្មវិធីរុករក និង Backend](../../../images/part12-streaming-sequence.svg)

---

## តម្រូវការជាមុន

- បញ្ចប់ [ផ្នែកទី 7៖ Zava Creative Writer](part7-zava-creative-writer.md)
- វេទិកា Foundry Local ដែលគាំទ្រ៖ Windows 11, កំណែ 24H2 (build 26100) ឬថ្មីជាងនេះ ឬ macOS/Linux លើស្ថាបត្យកម្មដែលគាំទ្រ។ សូមមើល [ឯកសារយោង Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) សម្រាប់ព័ត៌មានលម្អិតអំពីវេទិកា។
- runtime សម្រាប់ backend ដែលអ្នកមានគម្រោងដំណើរការ៖ **Python 3.11–3.14**, **Node.js 22 ឬថ្មីជាងនេះ**, ឬ **.NET 10 SDK**.
- ការចូលប្រើអ៊ីនធឺណិត និងទំហំថាសគ្រប់គ្រាន់សម្រាប់ការដំណើរការលើកដំបូង។ Backend នីមួយៗប្រើ SDK ដើម្បីទាញយក `phi-3.5-mini` ប្រសិនបើវាមិនទាន់មានក្នុងឃ្លាំងសម្ងាត់ទេ។ មិនចាំបាច់ដំឡើង Foundry Local CLI ឬទាញយកម៉ូដែលជាមុនឡើយ។
- កម្មវិធីរុករកទំនើប (Chrome, Edge, Firefox ឬ Safari)

---

## UI រួម

មុនពេលកែប្រែកូដ backend ណាមួយ សូមចំណាយពេលបន្តិចស្វែងយល់ពី front end ដែល track ភាសាទាំងបីនឹងប្រើរួមគ្នា។ ឯកសារទាំងនេះស្ថិតនៅក្នុង `zava-creative-writer-local/ui/`:

| ឯកសារ | គោលបំណង |
|------|---------|
| `index.html` | ប្លង់ទំព័រ៖ ទម្រង់បញ្ចូល ស្លាកស្ថានភាព agent តំបន់បង្ហាញលទ្ធផលអត្ថបទ និងផ្ទាំងព័ត៌មានលម្អិតដែលអាចបត់បង្ហាញបាន |
| `style.css` | ការកំណត់រចនាប័ទ្មសាមញ្ញ ជាមួយស្ថានភាពពណ៌សម្រាប់ស្លាកស្ថានភាព (កំពុងរង់ចាំ កំពុងដំណើរការ រួចរាល់ មានកំហុស) |
| `app.js` | ការហៅ Fetch `ReadableStream` កម្មវិធីអានបន្ទាត់ និងតក្កវិជ្ជាធ្វើបច្ចុប្បន្នភាព DOM |

> **គន្លឹះ:** បើក `index.html` ដោយផ្ទាល់ក្នុងកម្មវិធីរុករករបស់អ្នក ដើម្បីមើលប្លង់ជាមុន។ មុខងារណាមួយមិនទាន់ដំណើរការទេ ព្រោះមិនទាន់មាន backend ប៉ុន្តែអ្នកអាចមើលឃើញរចនាសម្ព័ន្ធ។

### របៀបដំណើរការរបស់កម្មវិធីអានស្ទ្រីម

អត្ថបទដកស្រង់ខាងក្រោមពី `app.js` អាន body នៃការឆ្លើយតបជាបំណែកៗ ហើយបំបែកតាមព្រំដែនបន្ទាត់ថ្មី៖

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

សារដែលបានញែកនីមួយៗត្រូវបានបញ្ជូនទៅ `handleMessage()`, ដែលធ្វើបច្ចុប្បន្នភាពធាតុ DOM ដែលពាក់ព័ន្ធ ដោយផ្អែកលើ `msg.type`. អានមុខងារទាំងមូលក្នុង `app.js` ដើម្បីមើលរបៀបដែលវាដោះស្រាយទិន្នន័យដែលនៅសល់ក្នុង buffer បន្ទាប់ពីបញ្ចប់ស្ទ្រីម។

---

## លំហាត់

### លំហាត់ទី 1៖ ដំណើរការ Python Backend ជាមួយ UI

Python (FastAPI) ជំនាន់នេះមាន endpoint API សម្រាប់បញ្ជូនជាបន្តបន្ទាប់រួចហើយ។ ការផ្លាស់ប្តូរតែមួយគត់គឺភ្ជាប់ `ui/` ថតជាឯកសារឋិតិវន្ត។

**1.1** ចូលទៅកាន់ថត Python API ហើយដំឡើង dependencies៖

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** ចាប់ផ្ដើម server៖

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** បើកកម្មវិធីរុករករបស់អ្នកទៅកាន់ `http://localhost:8000`. អ្នកគួរតែឃើញ UI របស់ Zava Creative Writer ដែលមានប្រអប់អត្ថបទបី និងប៊ូតុង "Generate Article"។

**1.4** ចុច **Generate Article** ដោយប្រើតម្លៃលំនាំដើម។ មើលការផ្លាស់ប្តូរស្ថានភាព agent និងអត្ថបទអត្ថបទនៅក្នុងផ្ទាំងលទ្ធផល។ ប្រសិនបើ editor ស្នើឱ្យកែសម្រួល writer និង editor នឹងដំណើរការម្ដងទៀត។

ប្រសិនបើ editor ត្រឡប់មកវិញនូវ JSON មិនត្រឹមត្រូវ ឬការសម្រេចចិត្តដែលមិនស្គាល់ backend នឹងផ្ញើកំហុស ជាជាងសន្មតថាអត្ថបទត្រូវបានអនុម័ត។

> **ដោះស្រាយបញ្ហា:** ប្រសិនបើទំព័របង្ហាញការឆ្លើយតបជា JSON ជំនួស UI សូមប្រាកដថាអ្នកកំពុងដំណើរការ `main.py` ដែលបានធ្វើបច្ចុប្បន្នភាព និងភ្ជាប់ឯកសារឋិតិវន្ត។ `/api/article` endpoint នៅតែដំណើរការតាមផ្លូវដើមរបស់វា។ ការភ្ជាប់ឯកសារឋិតិវន្តបម្រើ UI នៅគ្រប់ route ផ្សេងទៀត។

**របៀបដំណើរការ:** ដែលបានធ្វើបច្ចុប្បន្នភាព `main.py` បន្ថែមបន្ទាត់តែមួយនៅខាងក្រោម៖

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

វាបម្រើឯកសារទាំងអស់ពី `zava-creative-writer-local/ui/` ជាទ្រព្យសកម្មឋិតិវន្ត ដោយប្រើ `index.html` ជាឯកសារលំនាំដើម។ `/api/article` POST route ត្រូវបានចុះឈ្មោះមុនការភ្ជាប់ឯកសារឋិតិវន្ត ដូច្នេះវាមានអាទិភាព។

---

### លំហាត់ទី 2៖ បន្ថែម Web Server ទៅក្នុងជំនាន់ JavaScript

ជំនាន់ JavaScript បច្ចុប្បន្នជាកម្មវិធី CLI (`main.mjs`). ឯកសារថ្មីមួយ `server.mjs`រុំម៉ូឌុល agent ដដែលនៅពីក្រោយ HTTP server ហើយបម្រើ UI រួម។

**2.1** ចូលទៅកាន់ថត JavaScript ហើយដំឡើង dependencies៖

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** ចាប់ផ្ដើម web server៖

```bash
node server.mjs
```

```powershell
node server.mjs
```

អ្នកគួរតែឃើញ៖

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** បើក `http://localhost:3000` ក្នុងកម្មវិធីរុករករបស់អ្នក ហើយចុច **Generate Article**. JavaScript backend បម្រើ UI ដូចគ្នា។ ប្រៀបធៀបសារស្ថានភាពរបស់វាជាមួយ Python backend។

**សិក្សាកូដ:** បើក `server.mjs` ហើយកត់សម្គាល់លំនាំសំខាន់ៗ៖

- **ការបម្រើឯកសារឋិតិវន្ត** ប្រើ `http`, `fs`ដែលមានស្រាប់ក្នុង Node.js និង `path` ម៉ូឌុល ដោយមិនត្រូវការក្របខណ្ឌខាងក្រៅទេ។
- **ការការពារផ្លូវឆ្លងកាត់ថត** ធ្វើឱ្យផ្លូវដែលបានស្នើមានទម្រង់ស្តង់ដារ ហើយផ្ទៀងផ្ទាត់ថាវាស្ថិតនៅក្នុង `ui/` ថត។
- **ការបញ្ជូន NDJSON ជាបន្តបន្ទាប់** ប្រើ helper `sendLine()` ដែល serialize វត្ថុនីមួយៗ ដកបន្ទាត់ថ្មីខាងក្នុងចេញ ហើយបន្ថែមបន្ទាត់ថ្មីនៅចុងក្រោយ។
- **ការរៀបចំដំណើរការ Agent** ប្រើ `researcher.mjs`, `product.mjs`, `writer.mjs`និង `editor.mjs` ម៉ូឌុលដែលមានស្រាប់ ដោយមិនកែប្រែ។

<details>
<summary>អត្ថបទដកស្រង់សំខាន់ពី server.mjs</summary>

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

### លំហាត់ទី 3៖ បន្ថែម Minimal API ទៅក្នុង C# ជំនាន់

ជំនាន់ C# បច្ចុប្បន្នជាកម្មវិធីកុងសូល។ គម្រោងថ្មីមួយ `csharp-web`ប្រើ ASP.NET Core minimal APIs ដើម្បីបង្ហាញ pipeline ដដែលជាសេវាកម្មបណ្ដាញ។

**3.1** ចូលទៅកាន់គម្រោងបណ្ដាញ C# ហើយស្ដារកញ្ចប់៖

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** ដំណើរការ web server៖

```bash
dotnet run
```

```powershell
dotnet run
```

អ្នកគួរតែឃើញ៖

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** បើក `http://localhost:5000` ក្នុងកម្មវិធីរុករករបស់អ្នក ហើយចុច **Generate Article**.

**សិក្សាកូដ:** បើក `Program.cs` ក្នុងថត `csharp-web` ហើយកត់សម្គាល់៖

- ឯកសារគម្រោងប្រើ `Microsoft.NET.Sdk.Web` ជំនួសឱ្យ `Microsoft.NET.Sdk`, ដែលបន្ថែមការគាំទ្រ ASP.NET Core។
- ឯកសារឋិតិវន្តត្រូវបានបម្រើតាមរយៈ `UseDefaultFiles` ហើយ `UseStaticFiles` ត្រូវបានកំណត់ឱ្យប្រើថត `ui/` រួម។
- endpoint `/api/article` សរសេរបន្ទាត់ NDJSON ដោយផ្ទាល់ទៅក្នុង `HttpContext.Response` ហើយធ្វើ flush បន្ទាប់ពីបន្ទាត់នីមួយៗ ដើម្បីបញ្ជូនជាបន្តបន្ទាប់ក្នុងពេលជាក់ស្តែង។
- តក្កវិជ្ជា agent ទាំងអស់ (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) ដូចគ្នានឹងកំណែកុងសូល។

<details>
<summary>អត្ថបទដកស្រង់សំខាន់ពី csharp-web/Program.cs</summary>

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

### លំហាត់ទី 4៖ ស្វែងយល់ពីស្លាកស្ថានភាព Agent

ឥឡូវនេះអ្នកបានស្វែងយល់ពី UI ហើយ សូមពិនិត្យមើលរបៀបដែល front end ធ្វើបច្ចុប្បន្នភាពស្លាកស្ថានភាព។ វឌ្ឍនភាពពិតប្រាកដអាស្រ័យលើ backend ម៉ូដែល និងការបញ្ចប់ស្ទ្រីមដោយជោគជ័យ។

**4.1** បើក `zava-creative-writer-local/ui/app.js` ក្នុងកម្មវិធីកែសម្រួលរបស់អ្នក។

**4.2** ស្វែងរកមុខងារ `handleMessage()` . សង្កេតមើលរបៀបដែលវាផ្គូផ្គងប្រភេទសារទៅនឹងការធ្វើបច្ចុប្បន្នភាព DOM៖

| ប្រភេទសារ | សកម្មភាព UI |
|-------------|-----------|
| `message` ដែលមាន "researcher" | កំណត់ស្លាក Researcher ទៅជា "កំពុងដំណើរការ" |
| `researcher` | កំណត់ស្លាក Researcher ទៅជា "រួចរាល់" ហើយបំពេញផ្ទាំង Research Results |
| `marketing` | កំណត់ស្លាក Product Search ទៅជា "រួចរាល់" ហើយបំពេញផ្ទាំង Product Matches |
| `writer` ជាមួយ `data.start` | កំណត់ស្លាក Writer ទៅជា "កំពុងដំណើរការ" ហើយសម្អាតលទ្ធផលអត្ថបទ |
| `partial` | បន្ថែមអត្ថបទ token ទៅក្នុងលទ្ធផលអត្ថបទ |
| `writer` ជាមួយ `data.complete` | កំណត់ស្លាក Writer ទៅជា "រួចរាល់" |
| `editor` | កំណត់ស្លាក Editor ទៅជា "រួចរាល់" ហើយបំពេញផ្ទាំង Editor Feedback |

**4.3** បើកផ្ទាំង "Research Results", "Product Matches" និង "Editor Feedback" ដែលអាចបត់បង្ហាញបាន នៅក្រោមអត្ថបទ ដើម្បីពិនិត្យ JSON ដើមដែល agent នីមួយៗបានបង្កើត។

---

### លំហាត់ទី 5៖ ប្ដូរតាមបំណង UI (លំហាត់បន្ថែម)

សាកល្បងការកែលម្អមួយ ឬច្រើនក្នុងចំណោមនេះ៖

**5.1 បន្ថែមចំនួនពាក្យ.** បន្ទាប់ពី Writer បញ្ចប់ សូមបង្ហាញចំនួនពាក្យនៃអត្ថបទនៅក្រោមផ្ទាំងលទ្ធផល។ អ្នកអាចគណនាវានៅក្នុង `handleMessage` នៅពេល `type === "writer"` និង `data.complete` មានតម្លៃ true៖

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 បន្ថែមសូចនាករព្យាយាមម្ដងទៀត.** នៅពេល Editor ស្នើឱ្យកែសម្រួល pipeline នឹងដំណើរការម្ដងទៀត។ បង្ហាញបដា "Revision 1" ឬ "Revision 2" នៅក្នុងផ្ទាំងស្ថានភាព។ ស្ដាប់រកប្រភេទ `message` ដែលមាន "Revision" ហើយធ្វើបច្ចុប្បន្នភាពធាតុ DOM ថ្មីមួយ។

**5.3 របៀបងងឹត.** បន្ថែមប៊ូតុងបិទបើក និង class `.dark` ទៅកាន់ `<body>`. ប្ដូរពណ៌ផ្ទៃខាងក្រោយ អត្ថបទ និងផ្ទាំងនៅក្នុង `style.css` ដោយប្រើ selector `body.dark` .

---

## សេចក្ដីសង្ខេប

| អ្វីដែលអ្នកបានធ្វើ | របៀប |
|-------------|-----|
| បម្រើ UI ពី Python backend | បានភ្ជាប់ថត `ui/` ដោយប្រើ `StaticFiles` ក្នុង FastAPI |
| បានបន្ថែម HTTP server ទៅក្នុងជំនាន់ JavaScript | បានបង្កើត `server.mjs` ដោយប្រើ `http` ម៉ូឌុលដែលមានស្រាប់ក្នុង Node.js |
| បានបន្ថែម Web API ទៅក្នុង C# វ៉ារ្យ៉ង់ | បានបង្កើត `csharp-web` គម្រោងថ្មីមួយដោយប្រើ ASP.NET Core minimal APIs |
| បានប្រើ NDJSON ជាទម្រង់ស្ទ្រីមនៅក្នុងកម្មវិធីរុករក | បានប្រើ `fetch()` ជាមួយ `ReadableStream` និងការញែក JSON ម្តងមួយបន្ទាត់ |
| បានធ្វើបច្ចុប្បន្នភាព UI ក្នុងពេលជាក់ស្តែង | បានផ្គូផ្គងប្រភេទសារទៅនឹងការធ្វើបច្ចុប្បន្នភាព DOM (ផ្លាកសញ្ញា អត្ថបទ បន្ទះដែលអាចបង្រួមបាន) |

---

## ចំណុចសំខាន់ៗដែលទទួលបាន

1. ផ្នែក **ផ្នែកខាងមុខឋិតិវន្តដែលប្រើរួមគ្នា** អាចដំណើរការជាមួយ backend ណាមួយដែលប្រើពិធីការស្ទ្រីមដូចគ្នា ដោយបញ្ជាក់ពីតម្លៃនៃលំនាំ API ដែលត្រូវគ្នាជាមួយ OpenAI។
2. **JSON បំបែកដោយបន្ទាត់ថ្មី (NDJSON)** គឺជាទម្រង់ស្ទ្រីមដ៏សាមញ្ញ ដែលដំណើរការដោយផ្ទាល់ជាមួយ API របស់កម្មវិធីរុករក `ReadableStream` ។
3. ចំណែកឯ **វ៉ារ្យ៉ង់ Python** ត្រូវការការកែប្រែតិចបំផុត ព្រោះវាមាន endpoint FastAPI រួចហើយ។ វ៉ារ្យ៉ង់ JavaScript និង C# ត្រូវការរុំ HTTP ស្រទាប់ស្តើងមួយ។
4. ការរក្សា UI ជា **HTML សុទ្ធ/CSS/JS** ជួយជៀសវាងឧបករណ៍ build ភាពអាស្រ័យលើ framework និងភាពស្មុគស្មាញបន្ថែមសម្រាប់អ្នកសិក្សាក្នុងសិក្ខាសាលា។
5. ម៉ូឌុល agent ដដែលៗ (Researcher, Product, Writer, Editor) ត្រូវបានប្រើឡើងវិញដោយមិនកែប្រែឡើយ។ មានតែស្រទាប់ដឹកជញ្ជូនប៉ុណ្ណោះដែលផ្លាស់ប្តូរ។

---

## ឯកសារអានបន្ថែម

| ធនធាន | តំណភ្ជាប់ |
|----------|------|
| MDN៖ ការប្រើ Readable Streams | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| ឯកសារឋិតិវន្តរបស់ FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ឯកសារឋិតិវន្តរបស់ ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| លក្ខណៈបច្ចេកទេស NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

បន្តទៅ [ផ្នែកទី 13៖ បញ្ចប់សិក្ខាសាលា](part13-workshop-complete.md) ដើម្បីមើលសេចក្តីសង្ខេបនៃអ្វីៗទាំងអស់ដែលអ្នកបានបង្កើតក្នុងសិក្ខាសាលានេះ។

---

[← ផ្នែកទី 11៖ ការហៅឧបករណ៍](part11-tool-calling.md) | [ផ្នែកទី 13៖ បញ្ចប់សិក្ខាសាលា →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->