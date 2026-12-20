![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Sehemu ya 12: Kujenga Kiolesura cha Wavuti cha Zava Creative Writer

> **Lengo:** Ongeza sehemu ya mbele inayotumia kivinjari kwa Zava Creative Writer ili uweze kutazama mchakato wa mawakala wengi ukiendelea kwa wakati halisi, ukiwa na beji za hali ya mawakala zinazosasishwa moja kwa moja na maandishi ya makala yanayotiririshwa, yote yakihudumiwa na seva moja ya ndani ya wavuti.

Katika [Sehemu ya 7](part7-zava-creative-writer.md) ulichunguza Zava Creative Writer kama programu ya **CLI** (JavaScript, C#) na **API isiyo na kiolesura** (Python). Katika maabara hii utaunganisha sehemu ya mbele ya pamoja ya **HTML ya kawaida/CSS/JavaScript** na kila huduma ya nyuma ili watumiaji waweze kuingiliana na mchakato kupitia kivinjari badala ya terminal.

---

## Mambo Utakayojifunza

| Lengo | Maelezo |
|-----------|-------------|
| Kuhudumia faili tuli kutoka kwa huduma ya nyuma | Ambatisha saraka ya HTML/CSS/na JS sambamba na njia ya API yako |
| Tumia NDJSON inayotiririshwa katika kivinjari | Tumia Fetch API pamoja na `ReadableStream` kusoma JSON iliyotenganishwa kwa mistari mipya |
| Ujumbe unaotiririshwa | Linganisha ujumbe wa maendeleo wa huduma za nyuma na tofauti zake zinazojulikana |
| Masasisho ya kiolesura ya hatua kwa hatua | Sasisha beji za hali ya mawakala na utiririshe maandishi ya makala tokeni baada ya tokeni |
| Ongeza safu ya HTTP kwenye programu ya CLI | Funga mantiki iliyopo ya orchestrator ndani ya seva ya mtindo wa Express (JS) au API ndogo ya ASP.NET Core (C#) |

---

## Muundo

Kiolesura ni seti moja ya faili tuli (`index.html`, `style.css`, `app.js`) inayotumiwa kwa pamoja na huduma zote tatu za nyuma. Kila huduma ya nyuma hutoa njia mbili zilezile:

![Muundo wa Zava UI — sehemu ya mbele ya pamoja yenye huduma tatu za nyuma](../../../images/part12-architecture.svg)

| Njia | Mbinu | Madhumuni |
|-------|--------|---------|
| `/` | GET | Huhudumia UI tuli |
| `/api/article` | POST | Huendesha mchakato wa mawakala wengi na kutiririsha ujumbe wa maendeleo |

Sehemu ya mbele hutuma mwili wa JSON na kusoma jibu kama JSON iliyotenganishwa kwa mistari mipya (NDJSON). Huchakata mistari ya objekti iliyo na sehemu ya `type` ili kusasisha paneli sahihi na kupuuza mistari mingine ya JSON:

Mwili wa ombi una sehemu za `research`, `products`, na `assignment` za aina ya string. Ingawa huduma za nyuma huweka aina ya midia ya jibu kuwa `text/event-stream`, hazitumii uumbizaji wa Server-Sent Events (`data:` mistari na vitenganishi vya mistari mitupu).

Huduma ya nyuma ya Python hutoa kila ujumbe wa maendeleo na safu ya mwisho ya tathmini kwenye mstari wake wa JSON. Huduma hizo tatu za nyuma hazijathibitishwa kuwa zinafanya kazi kwa namna inayofanana kabisa.

| Aina ya ujumbe | Maana |
|-------------|---------|
| `message` | Sasisho la hali (k.m. "Inaanza kazi ya wakala mtafiti...") |
| `researcher` | Matokeo ya utafiti yako tayari |
| `marketing` | Matokeo ya utafutaji wa bidhaa yako tayari |
| `writer` | Mwandishi ameanza au amemaliza (ina `{ start: true }` au `{ complete: true }`) |
| `partial` | Tokeni moja inayotiririshwa kutoka kwa Mwandishi (ina `{ text: "..." }`) |
| `editor` | Uamuzi wa Mhariri uko tayari |
| `error` | Hitilafu imetokea |

![Uelekezaji wa aina za ujumbe kwenye kivinjari](../../../images/part12-message-types.svg)

![Mfuatano wa utiririshaji — Mawasiliano kati ya kivinjari na huduma ya nyuma](../../../images/part12-streaming-sequence.svg)

---

## Mahitaji ya Awali

- Kamilisha [Sehemu ya 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Mfumo unaotumika wa Foundry Local: Windows 11, toleo la 24H2 (muundo wa 26100) au toleo jipya zaidi, au macOS/Linux kwenye usanifu unaotumika. Tazama [marejeleo ya Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) kwa maelezo ya mifumo inayotumika.
- Mazingira ya utekelezaji ya huduma ya nyuma unayopanga kuendesha: **Python 3.11–3.14**, **Node.js 22 au toleo jipya zaidi**, au **.NET 10 SDK**.
- Ufikiaji wa intaneti na nafasi ya kutosha kwenye diski kwa uendeshaji wa kwanza. Kila huduma ya nyuma hutumia SDK kupakua `phi-3.5-mini` ikiwa haijahifadhiwa tayari kwenye akiba; si lazima kusakinisha Foundry Local CLI au kupakua modeli mapema.
- Kivinjari cha kisasa cha wavuti (Chrome, Edge, Firefox, au Safari)

---

## UI ya Pamoja

Kabla ya kugusa msimbo wowote wa huduma ya nyuma, chukua muda kuchunguza sehemu ya mbele ambayo nyimbo zote tatu za lugha zitatumia. Faili ziko katika `zava-creative-writer-local/ui/`:

| Faili | Madhumuni |
|------|---------|
| `index.html` | Muundo wa ukurasa: fomu ya kuingiza, beji za hali ya mawakala, eneo la matokeo ya makala, paneli za maelezo zinazoweza kukunjwa |
| `style.css` | Mitindo ya msingi yenye hali za rangi za beji za hali (inasubiri, inaendelea, imekamilika, hitilafu) |
| `app.js` | Mwito wa Fetch, `ReadableStream` kisomaji cha mistari, na mantiki ya kusasisha DOM |

> **Kidokezo:** Fungua `index.html` moja kwa moja kwenye kivinjari chako ili kuona mwonekano wa ukurasa. Bado hakuna kitakachofanya kazi kwa sababu hakuna huduma ya nyuma, lakini unaweza kuona muundo wake.

### Jinsi Kisomaji cha Mtiririko Kinavyofanya Kazi

Sehemu ifuatayo ya msimbo kutoka `app.js` husoma mwili wa jibu kipande baada ya kipande na kugawanya kwenye mipaka ya mistari mipya:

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

Kila ujumbe uliochanganuliwa hutumwa kwa `handleMessage()`, ambayo husasisha kipengele husika cha DOM kulingana na `msg.type`. Soma utendakazi mzima katika `app.js` ili kuona jinsi unavyoshughulikia akiba iliyobaki baada ya mtiririko kuisha.

---

## Mazoezi

### Zoezi la 1: Endesha Huduma ya Nyuma ya Python kwa UI

Toleo la Python la (FastAPI) tayari lina sehemu ya mwisho ya API inayotiririsha data. Mabadiliko pekee ni kupachika `ui/` saraka kama faili tuli.

**1.1** Nenda kwenye saraka ya API ya Python na usakinishe vitegemezi:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Anzisha seva:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Fungua kivinjari chako kwenye `http://localhost:8000`. Unapaswa kuona UI ya Zava Creative Writer ikiwa na sehemu tatu za maandishi na kitufe cha "Tengeneza Makala".

**1.4** Bofya **Tengeneza Makala** ukitumia thamani chaguomsingi. Angalia mabadiliko ya hali ya mawakala na maandishi ya makala kwenye paneli ya matokeo. Mhariri akiomba marekebisho, mwandishi na mhariri wataendesha tena.

Mhariri akirudisha JSON batili au uamuzi usiotambulika, huduma ya nyuma hutuma hitilafu badala ya kudhani kuwa makala imeidhinishwa.

> **Utatuzi wa Matatizo:** Ikiwa ukurasa unaonyesha jibu la JSON badala ya UI, hakikisha unaendesha toleo lililosasishwa la `main.py` linalopachika faili tuli. Sehemu ya mwisho ya `/api/article` bado inafanya kazi kwenye njia yake ya awali; kupachika faili tuli huhudumia UI kwenye njia nyingine zote.

**Jinsi inavyofanya kazi:** Toleo lililosasishwa la `main.py` huongeza mstari mmoja chini kabisa:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Hii huhudumia kila faili kutoka `zava-creative-writer-local/ui/` kama rasilimali tuli, huku `index.html` ikiwa hati chaguomsingi. Njia ya `/api/article` POST husajiliwa kabla ya kupachika faili tuli, kwa hiyo hupewa kipaumbele.

---

### Zoezi la 2: Ongeza Seva ya Wavuti kwenye Toleo la JavaScript

Toleo la JavaScript kwa sasa ni programu ya CLI (`main.mjs`). Faili mpya, `server.mjs`, hufunga moduli zilezile za mawakala nyuma ya seva ya HTTP na kuhudumia UI ya pamoja.

**2.1** Nenda kwenye saraka ya JavaScript na usakinishe vitegemezi:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Anzisha seva ya wavuti:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Unapaswa kuona:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Fungua `http://localhost:3000` kwenye kivinjari chako na ubofye **Tengeneza Makala**. Huduma ya nyuma ya JavaScript huhudumia UI ileile; linganisha ujumbe wake wa hali na ule wa huduma ya nyuma ya Python.

**Chunguza msimbo:** Fungua `server.mjs` na zingatia mifumo muhimu:

- **Kuhudumia faili tuli** hutumia `http`, `fs`na `path` moduli zilizojengewa ndani za Node.js bila kuhitaji mfumo wa nje.
- **Ulinzi dhidi ya kupita nje ya njia** husawazisha njia iliyoombwa na kuthibitisha kuwa inabaki ndani ya saraka ya `ui/` .
- **Utiririshaji wa NDJSON** hutumia msaidizi wa `sendLine()` ambaye husimba kila objekti, huondoa mistari mipya ya ndani, na kuongeza mstari mpya mwishoni.
- **Uratibu wa mawakala** hutumia tena moduli zilizopo za `researcher.mjs`, `product.mjs`, `writer.mjs`, na `editor.mjs` bila kuzibadilisha.

<details>
<summary>Sehemu muhimu ya msimbo kutoka server.mjs</summary>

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

### Zoezi la 3: Ongeza API Ndogo kwenye Toleo la C# Toleo

la C# kwa sasa ni programu ya koni. Mradi mpya, `csharp-web`, hutumia API ndogo za ASP.NET Core kufichua mchakato huohuo kama huduma ya wavuti.

**3.1** Nenda kwenye mradi wa wavuti wa C# na urejeshe vifurushi:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Endesha seva ya wavuti:

```bash
dotnet run
```

```powershell
dotnet run
```

Unapaswa kuona:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Fungua `http://localhost:5000` kwenye kivinjari chako na ubofye **Tengeneza Makala**.

**Chunguza msimbo:** Fungua `Program.cs` katika saraka ya `csharp-web` na uzingatie:

- Faili ya mradi hutumia `Microsoft.NET.Sdk.Web` badala ya `Microsoft.NET.Sdk`, jambo linaloongeza usaidizi wa ASP.NET Core.
- Faili tuli huhudumiwa kupitia `UseDefaultFiles` na `UseStaticFiles` huelekezwa kwenye saraka ya pamoja ya `ui/` .
- Sehemu ya mwisho ya `/api/article` huandika mistari ya NDJSON moja kwa moja kwenye `HttpContext.Response` na kutoa data baada ya kila mstari kwa ajili ya utiririshaji wa wakati halisi.
- Mantiki yote ya mawakala (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) ni sawa na ile ya toleo la koni.

<details>
<summary>Sehemu muhimu ya msimbo kutoka csharp-web/Program.cs</summary>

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

### Zoezi la 4: Chunguza Beji za Hali za Mawakala

Sasa kwa kuwa umechunguza UI, angalia jinsi sehemu ya mbele inavyosasisha beji za hali. Maendeleo halisi hutegemea huduma ya nyuma, modeli na mtiririko kukamilika kwa mafanikio.

**4.1** Fungua `zava-creative-writer-local/ui/app.js` katika kihariri chako.

**4.2** Tafuta utendakazi wa `handleMessage()` . Angalia jinsi unavyohusisha aina za ujumbe na masasisho ya DOM:

| Aina ya ujumbe | Kitendo cha UI |
|-------------|-----------|
| `message` iliyo na "researcher" | Huweka beji ya Mtafiti kuwa "Inaendelea" |
| `researcher` | Huweka beji ya Mtafiti kuwa "Imekamilika" na kujaza paneli ya Matokeo ya Utafiti |
| `marketing` | Huweka beji ya Utafutaji wa Bidhaa kuwa "Imekamilika" na kujaza paneli ya Bidhaa Zinazolingana |
| `writer` yenye `data.start` | Huweka beji ya Mwandishi kuwa "Inaendelea" na kufuta matokeo ya makala |
| `partial` | Huongeza maandishi ya tokeni kwenye matokeo ya makala |
| `writer` yenye `data.complete` | Huweka beji ya Mwandishi kuwa "Imekamilika" |
| `editor` | Huweka beji ya Mhariri kuwa "Imekamilika" na kujaza paneli ya Maoni ya Mhariri |

**4.3** Fungua paneli zinazoweza kukunjwa za "Matokeo ya Utafiti", "Bidhaa Zinazolingana", na "Maoni ya Mhariri" zilizo chini ya makala ili kuchunguza JSON ghafi iliyotolewa na kila wakala.

---

### Zoezi la 5: Binafsisha UI (Changamoto ya ziada)

Jaribu mojawapo au zaidi ya maboresho haya:

**5.1 Ongeza hesabu ya maneno.** Baada ya Mwandishi kumaliza, onyesha hesabu ya maneno ya makala chini ya paneli ya matokeo. Unaweza kuhesabu haya katika `handleMessage` wakati `type === "writer"` na `data.complete` ni kweli:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Ongeza kiashirio cha jaribio tena.** Mhariri anapoomba marekebisho, mchakato huendeshwa tena. Onyesha bango la "Marekebisho 1" au "Marekebisho 2" kwenye paneli ya hali. Sikiliza `message` yenye aina iliyo na "Marekebisho" na usasishe kipengele kipya cha DOM.

**5.3 Hali ya giza.** Ongeza kitufe cha kugeuza na darasa la `.dark` kwenye `<body>`. Batilisha rangi za mandharinyuma, maandishi na paneli katika `style.css` kwa kutumia kiteuzi cha `body.dark` .

---

## Muhtasari

| Ulichofanya | Jinsi |
|-------------|-----|
| Ulihudumia UI kutoka kwa huduma ya nyuma ya Python | Ulipachika saraka ya `ui/` kwa kutumia `StaticFiles` katika FastAPI |
| Uliongeza seva ya HTTP kwenye toleo la JavaScript | Uliunda `server.mjs` kwa kutumia moduli ya `http` Node.js iliyojengewa ndani |
| Iliongeza API ya wavuti kwenye C# lahaja | Iliunda `csharp-web` mradi mpya kwa kutumia API ndogo za ASP.NET Core |
| Ilitumia NDJSON ya utiririshaji kwenye kivinjari | Ilitumia `fetch()` kwa `ReadableStream` na uchanganuzi wa JSON mstari kwa mstari |
| Ilisasisha UI kwa wakati halisi | Ilipanga aina za ujumbe ziwe masasisho ya DOM (beji, maandishi, paneli zinazoweza kukunjwa) |

---

## Mambo Muhimu ya Kukumbuka

1. Kiolesura cha **mbele tuli kinachoshirikiwa** kinaweza kufanya kazi na backend yoyote inayotumia itifaki ileile ya utiririshaji, na hivyo kusisitiza thamani ya muundo wa API unaooana na OpenAI.
2. **JSON iliyotenganishwa kwa mistari (NDJSON)** ni umbizo rahisi la utiririshaji linalofanya kazi moja kwa moja na API ya kivinjari `ReadableStream` API.
3. Toleo **la Python** lilihitaji mabadiliko machache zaidi kwa sababu tayari lilikuwa na endpoint ya FastAPI; JavaScript na C# lahaja zilihitaji kifuniko chepesi cha HTTP.
4. Kuweka UI kama **HTML ya kawaida/CSS/JS** huepusha zana za ujenzi, vitegemezi vya mifumo ya uundaji, na utata wa ziada kwa washiriki wa warsha.
5. Moduli zilezile za mawakala (Mtafiti, Msimamizi wa Bidhaa, Mwandishi, Mhariri) zinatumika tena bila marekebisho; ni safu ya usafirishaji pekee inayobadilika.

---

## Usomaji Zaidi

| Nyenzo | Kiungo |
|----------|------|
| MDN: Kutumia Readable Streams | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI Static Files | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core Static Files | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Vipimo vya NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Endelea hadi [Sehemu ya 13: Warsha Imekamilika](part13-workshop-complete.md) kwa muhtasari wa kila kitu ulichojenga katika warsha hii.

---

[← Sehemu ya 11: Kuita Zana](part11-tool-calling.md) | [Sehemu ya 13: Warsha Imekamilika →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->