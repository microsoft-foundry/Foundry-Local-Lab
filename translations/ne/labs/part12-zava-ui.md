![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग १२: Zava Creative Writer का लागि वेब UI निर्माण

> **लक्ष्य:** Zava Creative Writer मा ब्राउजरमा आधारित फ्रन्ट एन्ड थप्नुहोस्, ताकि लाइभ एजेन्ट स्थिति ब्याज र स्ट्रिम हुँदै आउने लेख पाठसहित बहु-एजेन्ट पाइपलाइन वास्तविक समयमा चलिरहेको हेर्न सकियोस्; यी सबै एउटै स्थानीय वेब सर्भरबाट उपलब्ध हुनेछन्।

मा [भाग ७](part7-zava-creative-writer.md) तपाईंले Zava Creative Writer लाई **CLI अनुप्रयोग** (JavaScript, C#) र **हेडलेस API** (Python)को रूपमा अन्वेषण गर्नुभयो। यस अभ्यासमा तपाईंले साझा **सादा HTML/CSS/JavaScript** फ्रन्ट एन्डलाई प्रत्येक ब्याकएन्डसँग जोड्नुहुनेछ, ताकि प्रयोगकर्ताहरूले टर्मिनलको सट्टा ब्राउजरमार्फत पाइपलाइनसँग अन्तरक्रिया गर्न सकून्।

---

## तपाईंले के सिक्नुहुनेछ

| उद्देश्य | विवरण |
|-----------|-------------|
| ब्याकएन्डबाट स्थिर फाइलहरू सर्भ गर्नुहोस् | तपाईंको API रुटसँगै HTML/CSS/JS डाइरेक्टरी माउन्ट गर्नुहोस् |
| ब्राउजरमा स्ट्रिम हुने NDJSON प्रयोग गर्नुहोस् | Fetch API प्रयोग गरी `ReadableStream` नयाँ लाइनले छुट्याइएको JSON पढ्नुहोस् |
| स्ट्रिम हुने सन्देशहरू | ब्याकएन्डका प्रगति सन्देशहरू र तिनका ज्ञात भिन्नताहरू तुलना गर्नुहोस् |
| क्रमिक UI अद्यावधिकहरू | एजेन्ट स्थिति ब्याज अद्यावधिक गर्नुहोस् र लेखको पाठ टोकनअनुसार स्ट्रिम गर्नुहोस् |
| CLI एपमा HTTP तह थप्नुहोस् | अवस्थित orchestrator तर्कलाई Express-शैलीको सर्भरमा समेट्नुहोस् (JS) वा ASP.NET Core minimal API (C#) |

---

## आर्किटेक्चर

UI स्थिर फाइलहरूको एउटै सेट हो (`index.html`, `style.css`, `app.js`) जुन तीनवटै ब्याकएन्डले साझा गर्छन्। प्रत्येक ब्याकएन्डले उही दुईवटा रुट उपलब्ध गराउँछ:

![Zava UI आर्किटेक्चर — तीनवटा ब्याकएन्डसँग साझा फ्रन्ट एन्ड](../../../images/part12-architecture.svg)

| रुट | विधि | प्रयोजन |
|-------|--------|---------|
| `/` | GET | स्थिर UI सर्भ गर्छ |
| `/api/article` | POST | बहु-एजेन्ट पाइपलाइन चलाउँछ र प्रगति सन्देशहरू स्ट्रिम गर्छ |

फ्रन्ट एन्डले JSON बडी पठाउँछ र प्रतिक्रियालाई नयाँ लाइनले छुट्याइएको JSON (NDJSON)को रूपमा पढ्छ। यसले `type` फिल्ड भएको वस्तुका लाइनहरू प्रशोधन गरी सही प्यानल अद्यावधिक गर्छ र अन्य JSON लाइनहरू बेवास्ता गर्छ:

अनुरोधको बडीमा `research`, `products`र `assignment` स्ट्रिङ फिल्डहरू हुन्छन्। ब्याकएन्डहरूले प्रतिक्रियाको मिडिया प्रकार `text/event-stream`मा सेट गरे पनि, तिनले Server-Sent Events को फ्रेमिङ प्रयोग गर्दैनन् (`data:` लाइनहरू र खाली-लाइन डिलिमिटरहरू).

Python ब्याकएन्डले प्रत्येक प्रगति सन्देश र अन्तिम मूल्याङ्कन एरेलाई छुट्टाछुट्टै JSON लाइनमा पठाउँछ। तीनवटै ब्याकएन्डले समान व्यवहार गर्छन् भनेर प्रमाणित गरिएको छैन।

| सन्देशको प्रकार | अर्थ |
|-------------|---------|
| `message` | स्थिति अद्यावधिक (उदाहरण: "अनुसन्धानकर्ता एजेन्टको कार्य सुरु हुँदैछ...") |
| `researcher` | अनुसन्धानका नतिजा तयार छन् |
| `marketing` | उत्पादन खोजका नतिजा तयार छन् |
| `writer` | लेखक सुरु भयो वा सकियो (मा `{ start: true }` वा `{ complete: true }`) |
| `partial` | लेखकबाट आएको एउटै स्ट्रिम हुने टोकन (मा `{ text: "..." }`) |
| `editor` | सम्पादकको निर्णय तयार छ |
| `error` | केही गडबड भयो |

![ब्राउजरमा सन्देशको प्रकारअनुसार रुटिङ](../../../images/part12-message-types.svg)

![स्ट्रिमको क्रम — ब्राउजर र ब्याकएन्डबीचको सञ्चार](../../../images/part12-streaming-sequence.svg)

---

## पूर्वापेक्षाहरू

- पूरा गर्नुहोस् [भाग ७: Zava Creative Writer](part7-zava-creative-writer.md)
- समर्थित Foundry Local प्लेटफर्म: Windows 11, संस्करण 24H2 (बिल्ड 26100) वा पछिल्लो संस्करण, अथवा macOS/समर्थित आर्किटेक्चरमा Linux। प्लेटफर्मसम्बन्धी विवरणका लागि हेर्नुहोस् [Foundry Local SDK सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .
- तपाईंले चलाउने योजना बनाएको ब्याकएन्डका लागि रनटाइम: **Python 3.11–3.14**, **Node.js 22 वा पछिल्लो संस्करण**, वा **.NET 10 SDK**.
- इन्टरनेट पहुँच र पहिलो पटक चलाउन पर्याप्त डिस्क स्थान। प्रत्येक ब्याकएन्डले SDK प्रयोग गरेर डाउनलोड गर्छ `phi-3.5-mini` यदि यो पहिले नै क्यास गरिएको छैन भने; Foundry Local CLI स्थापना गर्न वा मोडेल पहिले नै डाउनलोड गर्न आवश्यक छैन।
- आधुनिक वेब ब्राउजर (Chrome, Edge, Firefox वा Safari)

---

## साझा UI

कुनै पनि ब्याकएन्डको कोड छुनुअघि, तीनवटै भाषा ट्र्याकले प्रयोग गर्ने फ्रन्ट एन्ड अन्वेषण गर्न केही समय निकाल्नुहोस्। फाइलहरू यहाँ छन् `zava-creative-writer-local/ui/`:

| फाइल | प्रयोजन |
|------|---------|
| `index.html` | पृष्ठको लेआउट: इनपुट फारम, एजेन्ट स्थिति ब्याज, लेख आउटपुट क्षेत्र र खुम्च्याउन मिल्ने विवरण प्यानलहरू |
| `style.css` | स्थिति-ब्याजका रङ अवस्थासहितको न्यूनतम स्टाइलिङ (प्रतीक्षामा, चलिरहेको, पूरा र त्रुटि) |
| `app.js` | Fetch कल, `ReadableStream` लाइन रिडर र DOM अद्यावधिक तर्क |

> **सुझाव:** खोल्नुहोस् `index.html` लेआउटको पूर्वावलोकन गर्न सीधै आफ्नो ब्राउजरमा। ब्याकएन्ड नभएकाले अहिले केही पनि चल्ने छैन, तर तपाईंले यसको संरचना देख्न सक्नुहुन्छ।

### स्ट्रिम रिडरले कसरी काम गर्छ

बाट निम्न अंशले `app.js` प्रतिक्रियाको बडीलाई टुक्रा-टुक्रामा पढ्छ र नयाँ लाइनका सीमामा विभाजन गर्छ:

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

प्रत्येक पार्स गरिएको सन्देश पठाइन्छ `handleMessage()`मा, जसले यसका आधारमा सम्बन्धित DOM एलिमेन्ट अद्यावधिक गर्छ `msg.type`. बाँकी बफर स्ट्रिम सकिएपछि कसरी सम्हालिन्छ हेर्न, पूरा फङ्सन पढ्नुहोस् `app.js` .

---

## अभ्यासहरू

### अभ्यास १: UI सहित Python ब्याकएन्ड चलाउनुहोस्

Python (FastAPI) भेरियन्टमा पहिले नै स्ट्रिमिङ API endpoint छ। एउटै परिवर्तन भनेको `ui/` फोल्डरलाई स्थिर फाइलका रूपमा माउन्ट गर्नु हो।

**1.1** Python API डाइरेक्टरीमा जानुहोस् र निर्भरताहरू स्थापना गर्नुहोस्:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** सर्भर सुरु गर्नुहोस्:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** आफ्नो ब्राउजरमा खोल्नुहोस् `http://localhost:8000`. तपाईंले तीनवटा पाठ फिल्ड र "लेख तयार गर्नुहोस्" बटनसहितको Zava Creative Writer UI देख्नुपर्छ।

**1.4** थिच्नुहोस् **लेख तयार गर्नुहोस्** पूर्वनिर्धारित मानहरू प्रयोग गरेर। आउटपुट प्यानलमा एजेन्टको स्थिति परिवर्तन र लेखको पाठ हेर्नुहोस्। यदि सम्पादकले संशोधन मागेमा, लेखक र सम्पादक फेरि चल्छन्।

यदि सम्पादकले अमान्य JSON वा नचिनिएको निर्णय फर्काएमा, लेख स्वीकृत भएको मान्नुको सट्टा ब्याकएन्डले त्रुटि पठाउँछ।

> **समस्या निवारण:** यदि पृष्ठमा UI को सट्टा JSON प्रतिक्रिया देखिएमा, स्थिर फाइलहरू माउन्ट गर्ने अद्यावधिक गरिएको `main.py` चलाइरहनुभएको छ भन्ने सुनिश्चित गर्नुहोस्। `/api/article` endpoint अझै पनि आफ्नो मूल पथमा काम गर्छ; स्थिर फाइल माउन्टले अन्य सबै रुटमा UI सर्भ गर्छ।

**यसले कसरी काम गर्छ:** अद्यावधिक गरिएको `main.py` तल एउटै लाइन थप्छ:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

यसले प्रत्येक फाइललाई स्थिर सम्पत्तिका रूपमा सर्भ गर्छ `zava-creative-writer-local/ui/` लाई `index.html` पूर्वनिर्धारित कागजातका रूपमा राखेर। `/api/article` POST रुट स्थिर माउन्टभन्दा पहिले दर्ता गरिएकाले यसले प्राथमिकता पाउँछ।

---

### अभ्यास २: JavaScript भेरियन्टमा वेब सर्भर थप्नुहोस्

JavaScript भेरियन्ट हाल CLI अनुप्रयोग हो (`main.mjs`). नयाँ फाइल, `server.mjs`, ले उही एजेन्ट मोड्युलहरूलाई HTTP सर्भरको पछाडि समेट्छ र साझा UI सर्भ गर्छ।

**2.1** JavaScript डाइरेक्टरीमा जानुहोस् र निर्भरताहरू स्थापना गर्नुहोस्:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** वेब सर्भर सुरु गर्नुहोस्:

```bash
node server.mjs
```

```powershell
node server.mjs
```

तपाईंले यो देख्नुपर्छ:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** खोल्नुहोस् `http://localhost:3000` आफ्नो ब्राउजरमा र थिच्नुहोस् **लेख तयार गर्नुहोस्**. JavaScript ब्याकएन्डले उही UI सर्भ गर्छ; यसका स्थिति सन्देशहरू Python ब्याकएन्डका सन्देशसँग तुलना गर्नुहोस्।

**कोड अध्ययन गर्नुहोस्:** खोल्नुहोस् `server.mjs` र मुख्य ढाँचाहरू टिपोट गर्नुहोस्:

- **स्थिर फाइल सर्भिङ** ले Node.js का अन्तर्निर्मित `http`, `fs`, र `path` मोड्युलहरू प्रयोग गर्छ, त्यसैले बाह्य फ्रेमवर्क आवश्यक पर्दैन।
- **पथ-ट्राभर्सलबाट सुरक्षा** अनुरोध गरिएको पथलाई सामान्यीकरण गर्छ र यो `ui/` डाइरेक्टरीभित्रै रहन्छ भन्ने पुष्टि गर्छ।
- **NDJSON स्ट्रिमिङ** ले `sendLine()` सहायक प्रयोग गर्छ, जसले प्रत्येक वस्तुलाई क्रमबद्ध गर्छ, आन्तरिक नयाँ लाइनहरू हटाउँछ र अन्त्यमा नयाँ लाइन थप्छ।
- **एजेन्ट संयोजन** अवस्थित `researcher.mjs`, `product.mjs`, `writer.mjs`, र `editor.mjs` मोड्युलहरूलाई कुनै परिवर्तन नगरी पुनः प्रयोग गर्छ।

<details>
<summary>server.mjs बाट मुख्य अंश</summary>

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

### अभ्यास ३: C# भेरियन्टमा Minimal API थप्नुहोस्

C# भेरियन्ट हाल कन्सोल अनुप्रयोग हो। नयाँ प्रोजेक्ट, `csharp-web`, ले उही पाइपलाइनलाई वेब सेवाका रूपमा उपलब्ध गराउन ASP.NET Core minimal API प्रयोग गर्छ।

**3.1** C# वेब प्रोजेक्ट डाइरेक्टरीमा जानुहोस् र प्याकेजहरू पुनःस्थापना गर्नुहोस्:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** वेब सर्भर चलाउनुहोस्:

```bash
dotnet run
```

```powershell
dotnet run
```

तपाईंले यो देख्नुपर्छ:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** खोल्नुहोस् `http://localhost:5000` आफ्नो ब्राउजरमा र थिच्नुहोस् **लेख तयार गर्नुहोस्**.

**कोड अध्ययन गर्नुहोस्:** खोल्नुहोस् `Program.cs` डाइरेक्टरीमा `csharp-web` र यी कुरा टिपोट गर्नुहोस्:

- प्रोजेक्ट फाइलले प्रयोग गर्छ `Microsoft.NET.Sdk.Web` को सट्टा `Microsoft.NET.Sdk`, जसले ASP.NET Core समर्थन थप्छ।
- स्थिर फाइलहरू सर्भ गरिन्छन् `UseDefaultFiles` मार्फत, र `UseStaticFiles` साझा `ui/` डाइरेक्टरीमा पोइन्ट गरिएको छ।
- ले `/api/article` endpoint बाट सीधै NDJSON लाइनहरू लेख्छ `HttpContext.Response` र वास्तविक-समय स्ट्रिमिङका लागि प्रत्येक लाइनपछि flush गर्छ।
- सबै एजेन्ट तर्क (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) कन्सोल संस्करणकै जस्तै छ।

<details>
<summary>csharp-web बाट मुख्य अंश/Program.cs</summary>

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

### अभ्यास ४: एजेन्ट स्थिति ब्याजहरू अन्वेषण गर्नुहोस्

अब तपाईंले UI अन्वेषण गरिसक्नुभएको छ, फ्रन्ट एन्डले स्थिति ब्याजहरू कसरी अद्यावधिक गर्छ हेर्नुहोस्। वास्तविक प्रगति ब्याकएन्ड, मोडेल र स्ट्रिम सफलतापूर्वक पूरा हुने कुरामा निर्भर हुन्छ।

**4.1** खोल्नुहोस् `zava-creative-writer-local/ui/app.js` आफ्नो सम्पादकमा।

**4.2** खोज्नुहोस् `handleMessage()` फङ्सन। यसले सन्देशका प्रकारलाई DOM अद्यावधिकसँग कसरी जोड्छ ध्यान दिनुहोस्:

| सन्देशको प्रकार | UI कार्य |
|-------------|-----------|
| `message` "researcher" समावेश भएको | अनुसन्धानकर्ता ब्याजलाई "चलिरहेको" मा सेट गर्छ |
| `researcher` | अनुसन्धानकर्ता ब्याजलाई "पूरा" मा सेट गर्छ र अनुसन्धान नतिजा प्यानलमा नतिजाहरू भर्छ |
| `marketing` | उत्पादन खोज ब्याजलाई "पूरा" मा सेट गर्छ र उत्पादन मिलान प्यानलमा नतिजाहरू भर्छ |
| `writer` सहित `data.start` | लेखक ब्याजलाई "चलिरहेको" मा सेट गर्छ र लेख आउटपुट खाली गर्छ |
| `partial` | लेख आउटपुटमा टोकनको पाठ थप्छ |
| `writer` सहित `data.complete` | लेखक ब्याजलाई "पूरा" मा सेट गर्छ |
| `editor` | सम्पादक ब्याजलाई "पूरा" मा सेट गर्छ र सम्पादक प्रतिक्रिया प्यानलमा नतिजाहरू भर्छ |

**4.3** एजेन्टले तयार पारेको कच्चा JSON हेर्न लेखमुनिका खुम्च्याउन मिल्ने "अनुसन्धान नतिजा", "उत्पादन मिलान" र "सम्पादक प्रतिक्रिया" प्यानलहरू खोल्नुहोस्।

---

### अभ्यास ५: UI अनुकूलित गर्नुहोस् (थप चुनौती)

यीमध्ये एक वा बढी सुधार गर्ने प्रयास गर्नुहोस्:

**५.१ शब्द गणना थप्नुहोस्.** लेखकले काम सकाएपछि, आउटपुट प्यानलमुनि लेखका शब्दहरूको संख्या देखाउनुहोस्। तपाईं यसको गणना गर्न सक्नुहुन्छ `handleMessage` जब `type === "writer"` र `data.complete` सत्य हुन्छ:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**५.२ पुनःप्रयास सूचक थप्नुहोस्.** सम्पादकले संशोधन माग्दा पाइपलाइन फेरि चल्छ। स्थिति प्यानलमा "संशोधन १" वा "संशोधन २" ब्यानर देखाउनुहोस्। यस्तो `message` प्रकार सुन्नुहोस् जसमा "Revision" हुन्छ, र नयाँ DOM एलिमेन्ट अद्यावधिक गर्नुहोस्।

**५.३ डार्क मोड.** टगल बटन र एउटा `.dark` क्लास थप्नुहोस् `<body>`. पृष्ठभूमि, पाठ र प्यानलका रङहरू यहाँ ओभरराइड गर्नुहोस् `style.css` एउटा `body.dark` सेलेक्टरसहित।

---

## सारांश

| तपाईंले के गर्नुभयो | कसरी |
|-------------|-----|
| Python ब्याकएन्डबाट UI सर्भ गर्नुभयो | माउन्ट गर्नुभयो `ui/` फोल्डरलाई `StaticFiles` FastAPI मा |
| JavaScript भेरियन्टमा HTTP सर्भर थप्नुभयो | बनाउनुभयो `server.mjs` Node.js को अन्तर्निर्मित `http` मोड्युल प्रयोग गरेर |
| C मा वेब API थपियो# भेरियन्ट | नयाँ `csharp-web` ASP.NET Core minimal APIs भएको परियोजना बनाइयो |
| ब्राउजरमा स्ट्रिमिङ NDJSON प्रयोग गरियो | प्रयोग गरियो `fetch()` सँग `ReadableStream` र लाइन-दर-लाइन JSON पार्सिङ |
| UI लाई वास्तविक समयमा अद्यावधिक गरियो | सन्देशका प्रकारहरूलाई DOM अद्यावधिकमा रूपान्तरण गरियो (ब्याज, पाठ, सङ्कुचन गर्न मिल्ने प्यानलहरू) |

---

## मुख्य निष्कर्षहरू

1. एउटा **साझा स्थिर फ्रन्टएन्ड** उही स्ट्रिमिङ प्रोटोकल बोल्ने कुनै पनि ब्याकएन्डसँग काम गर्न सक्छ, जसले OpenAI-compatible API ढाँचाको महत्त्वलाई पुनः पुष्टि गर्छ।
2. **नयाँ लाइनद्वारा छुट्याइएको JSON (NDJSON)** ब्राउजरको `ReadableStream` API सँग स्वाभाविक रूपमा काम गर्ने सरल स्ट्रिमिङ ढाँचा हो।
3. यो **Python भेरियन्ट** लाई सबैभन्दा कम परिवर्तन आवश्यक पर्‍यो, किनभने यसमा पहिले नै FastAPI endpoint थियो; JavaScript र C# भेरियन्टहरूलाई पातलो HTTP wrapper आवश्यक पर्‍यो।
4. UI लाई **साधारण HTML/CSS/JS** का रूपमा राख्दा build tools, framework निर्भरता र कार्यशालाका सहभागीहरूका लागि थप जटिलता आवश्यक पर्दैन।
5. उही agent मोड्युलहरू (Researcher, Product, Writer, Editor) बिना परिवर्तन पुनः प्रयोग गरिन्छन्; केवल transport तह परिवर्तन हुन्छ।

---

## थप अध्ययन

| स्रोत | लिङ्क |
|----------|------|
| MDN: Readable Streams प्रयोग गर्ने तरिका | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI स्थिर फाइलहरू | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core स्थिर फाइलहरू | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON विशिष्टता | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

अगाडि बढ्नुहोस्: [भाग १३: कार्यशाला सम्पन्न](part13-workshop-complete.md) यस कार्यशालाभरि तपाईंले निर्माण गर्नुभएको सबै कुराको सारांशका लागि।

---

[← भाग ११: Tool Calling](part11-tool-calling.md) | [भाग १३: कार्यशाला सम्पन्न →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->