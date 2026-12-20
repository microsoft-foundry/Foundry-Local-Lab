![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग १२: Zava Creative Writer साठी वेब UI तयार करणे

> **उद्दिष्ट:** Zava Creative Writer मध्ये ब्राउझर-आधारित फ्रंट एंड जोडा, ज्यामुळे लाइव्ह एजंट स्टेटस बॅज आणि प्रवाहित होणारा लेख मजकूर यांसह मल्टी-एजंट पाइपलाइन रिअल टाइममध्ये पाहता येईल; हे सर्व एका स्थानिक वेब सर्व्हरवरून उपलब्ध होईल.

भाग [७](part7-zava-creative-writer.md) मध्ये तुम्ही Zava Creative Writer चा **CLI अनुप्रयोग** (JavaScript, C#) आणि **हेडलेस API** (Python)म्हणून अभ्यास केला. या प्रयोगात, तुम्ही प्रत्येक बॅकएंडला सामायिक **व्हॅनिला HTML/CSS/JavaScript** फ्रंट एंडशी जोडाल, जेणेकरून वापरकर्ते टर्मिनलऐवजी ब्राउझरद्वारे पाइपलाइनशी संवाद साधू शकतील.

---

## तुम्ही काय शिकाल

| उद्दिष्ट | वर्णन |
|-----------|-------------|
| बॅकएंडवरून स्थिर फाइल्स उपलब्ध करून देणे | API मार्गाशेजारी HTML/CSS/JS निर्देशिका जोडणे |
| ब्राउझरमध्ये स्ट्रीमिंग NDJSON वापरणे | Fetch API वापरून `ReadableStream` नवीन ओळींनी विभाजित केलेले JSON वाचणे |
| स्ट्रीमिंग संदेश | बॅकएंडचे प्रगती संदेश आणि त्यांमधील ज्ञात फरक यांची तुलना करणे |
| टप्प्याटप्प्याने अद्ययावत होणारा UI | एजंट स्टेटस बॅज अद्ययावत करणे आणि लेखाचा मजकूर टोकननुसार स्ट्रीम करणे |
| CLI अॅपमध्ये HTTP स्तर जोडणे | विद्यमान ऑर्केस्ट्रेटर लॉजिकला Express-शैलीतील सर्व्हरमध्ये गुंडाळणे (JS) किंवा ASP.NET Core minimal API (C#) |

---

## आर्किटेक्चर

UI हा स्थिर फाइल्सचा एकच संच आहे (`index.html`, `style.css`, `app.js`) जो तिन्ही बॅकएंडसाठी सामायिक आहे. प्रत्येक बॅकएंड तेच दोन मार्ग उपलब्ध करून देतो:

![Zava UI आर्किटेक्चर — तीन बॅकएंडसह सामायिक फ्रंट एंड](../../../images/part12-architecture.svg)

| मार्ग | पद्धत | उद्देश |
|-------|--------|---------|
| `/` | GET | स्थिर UI उपलब्ध करून देतो |
| `/api/article` | POST | मल्टी-एजंट पाइपलाइन चालवतो आणि प्रगती संदेश स्ट्रीम करतो |

फ्रंट एंड JSON बॉडी पाठवतो आणि प्रतिसाद नवीन ओळींनी विभाजित JSON म्हणून वाचतो (NDJSON). तो ऑब्जेक्ट असलेल्या ओळींवर प्रक्रिया करतो; त्यांतील `type` फील्डचा वापर योग्य पॅनेल अद्ययावत करण्यासाठी करतो आणि इतर JSON ओळींकडे दुर्लक्ष करतो:

विनंतीच्या बॉडीमध्ये `research`, `products`आणि `assignment` स्ट्रिंग फील्ड असतात. बॅकएंड प्रतिसादाचा मीडिया प्रकार `text/event-stream`असा सेट करत असले तरी, ते Server-Sent Events फ्रेमिंग वापरत नाहीत (`data:` ओळी आणि रिकाम्या ओळींचे विभाजक).

Python बॅकएंड प्रत्येक प्रगती संदेश आणि अंतिम मूल्यांकन अ‍ॅरे स्वतंत्र JSON ओळीवर पाठवतो. तिन्ही बॅकएंड एकसारखे वागतात याची पडताळणी झालेली नाही.

| संदेशाचा प्रकार | अर्थ |
|-------------|---------|
| `message` | स्थिती अद्ययावत (उदा. "संशोधक एजंटचे कार्य सुरू करत आहे...") |
| `researcher` | संशोधनाचे निष्कर्ष तयार आहेत |
| `marketing` | उत्पादन शोधाचे निष्कर्ष तयार आहेत |
| `writer` | लेखकाने काम सुरू केले किंवा पूर्ण केले (यात `{ start: true }` किंवा `{ complete: true }`) |
| `partial` | Writer कडून स्ट्रीम झालेला एकच टोकन (यात `{ text: "..." }`) |
| `editor` | संपादकाचा निर्णय तयार आहे |
| `error` | काहीतरी चूक झाली |

![ब्राउझरमधील संदेश प्रकारांचे रूटिंग](../../../images/part12-message-types.svg)

![स्ट्रीमिंग क्रम — ब्राउझर आणि बॅकएंडमधील संवाद](../../../images/part12-streaming-sequence.svg)

---

## पूर्वतयारी

- पूर्ण करा [भाग ७: Zava Creative Writer](part7-zava-creative-writer.md)
- समर्थित Foundry Local प्लॅटफॉर्म: Windows 11, आवृत्ती 24H2 (बिल्ड 26100) किंवा त्यानंतरची आवृत्ती, किंवा macOS/समर्थित आर्किटेक्चरवरील Linux. प्लॅटफॉर्मविषयी तपशीलांसाठी [Foundry Local SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) पहा.
- तुम्ही चालवण्याची योजना असलेल्या बॅकएंडसाठीचा रनटाइम: **Python 3.11–3.14**, **Node.js 22 किंवा नंतरची आवृत्ती**, किंवा **.NET 10 SDK**.
- इंटरनेट कनेक्शन आणि पहिल्या रनसाठी पुरेशी डिस्क जागा. प्रत्येक बॅकएंड SDK वापरून डाउनलोड करतो `phi-3.5-mini` आधीच कॅश केलेले नसल्यास; Foundry Local CLI स्थापित करणे किंवा मॉडेल आधीच डाउनलोड करणे आवश्यक नाही.
- आधुनिक वेब ब्राउझर (Chrome, Edge, Firefox किंवा Safari)

---

## सामायिक UI

कोणत्याही बॅकएंड कोडला हात लावण्यापूर्वी, तिन्ही भाषा ट्रॅकसाठी वापरल्या जाणाऱ्या फ्रंट एंडचा थोडा अभ्यास करा. फाइल्स येथे आहेत `zava-creative-writer-local/ui/`:

| फाइल | उद्देश |
|------|---------|
| `index.html` | पृष्ठाची मांडणी: इनपुट फॉर्म, एजंट स्टेटस बॅज, लेखाचा आउटपुट भाग आणि उघड-बंद करता येणारी तपशील पॅनेल |
| `style.css` | स्टेटस-बॅज रंगस्थितींसह किमान शैलीकरण (प्रतीक्षेत, चालू, पूर्ण, त्रुटी) |
| `app.js` | Fetch कॉल, `ReadableStream` ओळ वाचक आणि DOM अद्ययावत करण्याचे लॉजिक |

> **टीप:** उघडा `index.html` लेआउट पाहण्यासाठी थेट ब्राउझरमध्ये. अद्याप काहीही कार्य करणार नाही, कारण बॅकएंड नाही; पण तुम्हाला त्याची रचना दिसेल.

### स्ट्रीम रीडर कसे कार्य करते

खालील उतारा `app.js` मधून प्रतिसादाची बॉडी तुकड्या-तुकड्याने वाचतो आणि नवीन ओळींच्या ठिकाणी विभाजित करतो:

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

प्रत्येक पार्स केलेला संदेश येथे पाठवला जातो `handleMessage()`, जे त्यानुसार संबंधित DOM घटक अद्ययावत करते `msg.type`. उरलेल्या बफरचे स्ट्रीम संपल्यानंतर कसे व्यवस्थापन केले जाते, हे पाहण्यासाठी संपूर्ण फंक्शन वाचा `app.js` .

---

## सराव

### सराव १: UI सह Python बॅकएंड चालवा

Python (FastAPI) प्रकारामध्ये आधीपासून स्ट्रीमिंग API एंडपॉइंट आहे. फक्त `ui/` फोल्डरला स्थिर फाइल्स म्हणून जोडायचे आहे.

**1.1** Python API निर्देशिकेत जा आणि अवलंबित्वे स्थापित करा:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** सर्व्हर सुरू करा:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** तुमच्या ब्राउझरमध्ये येथे जा `http://localhost:8000`. तुम्हाला तीन मजकूर फील्ड आणि "Generate Article" बटण असलेला Zava Creative Writer UI दिसेल.

**1.4** क्लिक करा **Generate Article** आणि डीफॉल्ट मूल्ये वापरा. आउटपुट पॅनेलमधील एजंट स्थितीतील बदल आणि लेखाचा मजकूर पाहा. संपादकाने सुधारणा मागितल्यास, लेखक आणि संपादक पुन्हा चालतात.

संपादकाने अवैध JSON किंवा ओळखता न येणारा निर्णय परत केल्यास, लेख मंजूर झाला असे गृहीत धरण्याऐवजी बॅकएंड त्रुटी पाठवतो.

> **समस्या निवारण:** पृष्ठावर UI ऐवजी JSON प्रतिसाद दिसत असल्यास, स्थिर फाइल्स जोडणारे अद्ययावत `main.py` चालवत असल्याची खात्री करा. मूळ मार्गावर `/api/article` एंडपॉइंट अजूनही कार्यरत असतो; स्थिर फाइल माउंट इतर सर्व मार्गांवर UI उपलब्ध करून देतो.

**हे कसे कार्य करते:** अद्ययावत `main.py` खाली एकच ओळ जोडते:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

यामुळे येथील प्रत्येक फाइल `zava-creative-writer-local/ui/` स्थिर अ‍ॅसेट म्हणून उपलब्ध होते आणि `index.html` डीफॉल्ट दस्तऐवज असतो. त्यानंतर `/api/article` POST मार्ग स्थिर माउंटच्या आधी नोंदवला जातो, त्यामुळे त्याला प्राधान्य मिळते.

---

### सराव २: JavaScript प्रकारात वेब सर्व्हर जोडा

JavaScript प्रकार सध्या CLI अनुप्रयोग आहे (`main.mjs`). नवीन फाइल, `server.mjs`, त्याच एजंट मॉड्यूल्सना HTTP सर्व्हरमागे गुंडाळते आणि सामायिक UI उपलब्ध करून देते.

**2.1** JavaScript निर्देशिकेत जा आणि अवलंबित्वे स्थापित करा:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** वेब सर्व्हर सुरू करा:

```bash
node server.mjs
```

```powershell
node server.mjs
```

तुम्हाला हे दिसेल:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** उघडा `http://localhost:3000` ब्राउझरमध्ये आणि क्लिक करा **Generate Article**. JavaScript बॅकएंड तोच UI उपलब्ध करून देतो; त्याच्या स्थिती संदेशांची Python बॅकएंडशी तुलना करा.

**कोडचा अभ्यास करा:** उघडा `server.mjs` आणि महत्त्वाच्या पद्धती नोंदवा:

- **स्थिर फाइल्स उपलब्ध करून देणे** Node.js मधील अंगभूत `http`, `fs`आणि `path` मॉड्यूल्स वापरते; बाह्य फ्रेमवर्कची आवश्यकता नाही.
- **पाथ-ट्रॅव्हर्सलपासून संरक्षण** विनंती केलेला मार्ग सामान्यीकृत करते आणि तो `ui/` निर्देशिकेच्या आतच राहतो याची खात्री करते.
- **NDJSON स्ट्रीमिंग** एक `sendLine()` हेल्पर वापरते, जो प्रत्येक ऑब्जेक्टचे सिरियलायझेशन करतो, अंतर्गत नवीन ओळी काढून टाकतो आणि शेवटी नवीन ओळ जोडतो.
- **एजंट ऑर्केस्ट्रेशन** विद्यमान `researcher.mjs`, `product.mjs`, `writer.mjs`, आणि `editor.mjs` मॉड्यूल्समध्ये बदल न करता पुन्हा वापरते.

<details>
<summary>server.mjs मधील महत्त्वाचा उतारा</summary>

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

### सराव ३: C# प्रकारात Minimal API जोडा

C# प्रकार सध्या कन्सोल अनुप्रयोग आहे. नवीन प्रकल्प, `csharp-web`, ASP.NET Core minimal APIs वापरून तीच पाइपलाइन वेब सेवेसारखी उपलब्ध करतो.

**3.1** C# वेब प्रकल्पाच्या निर्देशिकेत जा आणि पॅकेजेस पुनर्संचयित करा:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** वेब सर्व्हर चालवा:

```bash
dotnet run
```

```powershell
dotnet run
```

तुम्हाला हे दिसेल:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** उघडा `http://localhost:5000` ब्राउझरमध्ये आणि क्लिक करा **Generate Article**.

**कोडचा अभ्यास करा:** उघडा `Program.cs` या `csharp-web` निर्देशिकेत आणि या गोष्टी नोंदवा:

- प्रकल्प फाइलमध्ये `Microsoft.NET.Sdk.Web` ऐवजी `Microsoft.NET.Sdk`वापरले आहे, ज्यामुळे ASP.NET Core समर्थन जोडले जाते.
- स्थिर फाइल्स येथे सर्व्ह केल्या जातात `UseDefaultFiles` आणि `UseStaticFiles` सामायिक `ui/` निर्देशिकेकडे निर्देशित केले आहेत.
- हा `/api/article` एंडपॉइंट NDJSON ओळी थेट येथे लिहितो `HttpContext.Response` आणि रिअल-टाइम स्ट्रीमिंगसाठी प्रत्येक ओळीनंतर फ्लश करतो.
- सर्व एजंट लॉजिक (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) कन्सोल आवृत्तीप्रमाणेच आहे.

<details>
<summary>csharp-web मधील महत्त्वाचा उतारा/Program.cs</summary>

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

### सराव ४: एजंट स्टेटस बॅजचा अभ्यास करा

आता UI चा अभ्यास केल्यानंतर, फ्रंट एंड स्टेटस बॅज कसे अद्ययावत करतो ते पाहा. प्रत्यक्ष प्रगती बॅकएंड, मॉडेल आणि स्ट्रीम यशस्वीरीत्या पूर्ण होण्यावर अवलंबून असते.

**4.1** उघडा `zava-creative-writer-local/ui/app.js` तुमच्या एडिटरमध्ये.

**4.2** शोधा `handleMessage()` फंक्शन. ते संदेश प्रकारांचे DOM अद्ययावत करण्याच्या क्रियांशी कसे मॅप करते ते पाहा:

| संदेशाचा प्रकार | UI क्रिया |
|-------------|-----------|
| `message` ज्यात "researcher" आहे | Researcher बॅज "Running" वर सेट करते |
| `researcher` | Researcher बॅज "Done" वर सेट करते आणि Research Results पॅनेलमध्ये माहिती भरते |
| `marketing` | Product Search बॅज "Done" वर सेट करते आणि Product Matches पॅनेलमध्ये माहिती भरते |
| `writer` सह `data.start` | Writer बॅज "Running" वर सेट करते आणि लेखाचा आउटपुट रिकामा करते |
| `partial` | लेखाच्या आउटपुटमध्ये टोकनचा मजकूर जोडते |
| `writer` सह `data.complete` | Writer बॅज "Done" वर सेट करते |
| `editor` | Editor बॅज "Done" वर सेट करते आणि Editor Feedback पॅनेलमध्ये माहिती भरते |

**4.3** प्रत्येक एजंटने तयार केलेला मूळ JSON पाहण्यासाठी लेखाखालील "Research Results", "Product Matches" आणि "Editor Feedback" पॅनेल उघडा.

---

### सराव ५: UI सानुकूलित करा (अधिकचे आव्हान)

यांपैकी एक किंवा अधिक सुधारणा करून पाहा:

**५.१ शब्दसंख्या जोडा.** Writer चे काम पूर्ण झाल्यावर, आउटपुट पॅनेलखाली लेखाची शब्दसंख्या दाखवा. तुम्ही ती येथे मोजू शकता `handleMessage` जेव्हा `type === "writer"` आणि `data.complete` true असेल:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**५.२ पुनःप्रयत्न निर्देशक जोडा.** Editor ने सुधारणा मागितल्यावर पाइपलाइन पुन्हा चालते. स्टेटस पॅनेलमध्ये "Revision 1" किंवा "Revision 2" बॅनर दाखवा. असा `message` प्रकार ऐका ज्यात "Revision" आहे आणि नवीन DOM घटक अद्ययावत करा.

**५.३ डार्क मोड.** टॉगल बटण आणि `.dark` क्लास `<body>`मध्ये जोडा. पार्श्वभूमी, मजकूर आणि पॅनेलचे रंग येथे बदला `style.css` आणि `body.dark` सिलेक्टर वापरून.

---

## सारांश

| तुम्ही काय केले | कसे |
|-------------|-----|
| Python बॅकएंडवरून UI उपलब्ध करून दिला | येथील `ui/` फोल्डरला `StaticFiles` सह FastAPI मध्ये माउंट केले |
| JavaScript प्रकारात HTTP सर्व्हर जोडला | अंगभूत Node.js `server.mjs` वापरून `http` मॉड्यूल तयार केले |
| C साठी वेब API जोडले# प्रकार | नवीन `csharp-web` ASP.NET Core minimal APIs असलेला प्रकल्प |
| ब्राउझरमध्ये स्ट्रीमिंग NDJSON वापरले | वापरले `fetch()` सोबत `ReadableStream` आणि ओळीनुसार JSON पार्सिंग |
| UI रिअल टाइममध्ये अपडेट केले | संदेशांचे प्रकार DOM अपडेट्सशी मॅप केले (बॅज, मजकूर, संकुचित करता येणारे पॅनेल) |

---

## मुख्य मुद्दे

1. एक **सामायिक स्टॅटिक फ्रंट एंड** समान स्ट्रीमिंग प्रोटोकॉल वापरणाऱ्या कोणत्याही बॅकएंडसोबत काम करू शकते; यामुळे OpenAI-सुसंगत API पॅटर्नचे महत्त्व अधोरेखित होते.
2. **नवीन ओळीने विभक्त केलेले JSON (NDJSON)** ही एक सरळसोप्या स्वरूपाची स्ट्रीमिंग पद्धत आहे, जी ब्राउझर `ReadableStream` API सोबत नैसर्गिकरीत्या काम करते.
3. या **Python प्रकारात** सर्वात कमी बदल करावे लागले, कारण त्यात आधीपासून FastAPI एंडपॉइंट होता; JavaScript आणि C# प्रकारांसाठी एक साधा HTTP रॅपर आवश्यक होता.
4. UI **साधे HTML/CSS/JS** असे ठेवल्याने बिल्ड टूल्स, फ्रेमवर्कवरील अवलंबित्व आणि कार्यशाळेतील शिकणाऱ्यांसाठीची अतिरिक्त गुंतागुंत टाळता येते.
5. तेच एजंट मॉड्यूल्स (Researcher, Product, Writer, Editor) कोणताही बदल न करता पुन्हा वापरले जातात; फक्त ट्रान्सपोर्ट लेयर बदलतो.

---

## अधिक वाचन

| संसाधन | दुवा |
|----------|------|
| MDN: Readable Streams वापरणे | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI स्टॅटिक फाइल्स | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core स्टॅटिक फाइल्स | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON तपशील | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

पुढे सुरू ठेवा [भाग 13: कार्यशाळा पूर्ण](part13-workshop-complete.md) या कार्यशाळेत तुम्ही तयार केलेल्या सर्व गोष्टींचा सारांश पाहण्यासाठी.

---

[← भाग 11: टूल कॉलिंग](part11-tool-calling.md) | [भाग 13: कार्यशाळा पूर्ण →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->