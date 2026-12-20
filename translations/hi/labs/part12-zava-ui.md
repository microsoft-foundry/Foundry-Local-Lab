![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग 12: Zava Creative Writer के लिए वेब UI बनाना

> **लक्ष्य:** Zava Creative Writer में ब्राउज़र-आधारित फ्रंट एंड जोड़ें, ताकि आप बहु-एजेंट पाइपलाइन को रीयल टाइम में चलते हुए देख सकें। इसमें एजेंट की स्थिति के लाइव बैज और स्ट्रीम होता लेख शामिल हैं, और ये सब एक ही स्थानीय वेब सर्वर से उपलब्ध होते हैं।

भाग [7](part7-zava-creative-writer.md) में आपने Zava Creative Writer को एक **CLI अनुप्रयोग** (JavaScript, C#) और एक **हेडलेस API** (Python)के रूप में जाना। इस लैब में आप एक साझा **साधारण HTML/CSS/JavaScript** फ्रंट एंड को प्रत्येक बैकएंड से जोड़ेंगे, ताकि उपयोगकर्ता टर्मिनल के बजाय ब्राउज़र के ज़रिए पाइपलाइन के साथ काम कर सकें।

---

## आप क्या सीखेंगे

| उद्देश्य | विवरण |
|-----------|-------------|
| बैकएंड से स्थिर फ़ाइलें उपलब्ध कराना | अपने API रूट के साथ एक HTML/CSS/JS डायरेक्टरी माउंट करना |
| ब्राउज़र में स्ट्रीमिंग NDJSON का उपयोग करना | Fetch API का उपयोग करके `ReadableStream` नई पंक्ति से अलग किए गए JSON को पढ़ना |
| स्ट्रीमिंग संदेश | बैकएंड के प्रगति संदेशों और उनके ज्ञात अंतरों की तुलना करना |
| क्रमिक UI अपडेट | एजेंट की स्थिति के बैज अपडेट करना और लेख का पाठ टोकन-दर-टोकन स्ट्रीम करना |
| CLI ऐप में HTTP लेयर जोड़ना | मौजूदा ऑर्केस्ट्रेटर लॉजिक को Express-शैली के सर्वर में लपेटना (JS) या ASP.NET Core मिनिमल API (C#) |

---

## आर्किटेक्चर

UI स्थिर फ़ाइलों का एक ही सेट है (`index.html`, `style.css`, `app.js`) जिसे तीनों बैकएंड साझा करते हैं। हर बैकएंड एक जैसे दो रूट उपलब्ध कराता है:

![Zava UI आर्किटेक्चर — साझा फ्रंट एंड और तीन बैकएंड](../../../images/part12-architecture.svg)

| रूट | विधि | उद्देश्य |
|-------|--------|---------|
| `/` | GET | स्थिर UI उपलब्ध कराता है |
| `/api/article` | POST | बहु-एजेंट पाइपलाइन चलाता है और प्रगति संदेश स्ट्रीम करता है |

फ्रंट एंड JSON बॉडी भेजता है और प्रतिक्रिया को नई पंक्ति से अलग किए गए JSON (NDJSON)के रूप में पढ़ता है। यह ऑब्जेक्ट वाली पंक्तियों को प्रोसेस करता है जिनमें `type` फ़ील्ड होता है, ताकि सही पैनल अपडेट हो, और बाकी JSON पंक्तियों को अनदेखा करता है:

अनुरोध की बॉडी में `research`, `products`और `assignment` स्ट्रिंग फ़ील्ड होते हैं। हालाँकि बैकएंड प्रतिक्रिया का मीडिया प्रकार `text/event-stream`पर सेट करते हैं, वे Server-Sent Events फ़्रेमिंग का उपयोग नहीं करते (`data:` पंक्तियों और खाली-पंक्ति सीमांककों का).

Python बैकएंड हर प्रगति संदेश और अंतिम मूल्यांकन ऐरे को अपनी अलग JSON पंक्ति में भेजता है। यह पुष्टि नहीं की गई है कि तीनों बैकएंड एक जैसा व्यवहार करते हैं।

| संदेश का प्रकार | अर्थ |
|-------------|---------|
| `message` | स्थिति अपडेट (जैसे, "रिसर्चर एजेंट का कार्य शुरू हो रहा है...") |
| `researcher` | रिसर्च के परिणाम तैयार हैं |
| `marketing` | उत्पाद खोज के परिणाम तैयार हैं |
| `writer` | लेखक शुरू हुआ या पूरा हुआ (इसमें `{ start: true }` या `{ complete: true }`) |
| `partial` | लेखक द्वारा स्ट्रीम किया गया एक टोकन (इसमें `{ text: "..." }`) |
| `editor` | संपादक का निर्णय तैयार है |
| `error` | कुछ गड़बड़ हुई |

![ब्राउज़र में संदेश प्रकार का रूटिंग](../../../images/part12-message-types.svg)

![स्ट्रीमिंग क्रम — ब्राउज़र और बैकएंड के बीच संचार](../../../images/part12-streaming-sequence.svg)

---

## पूर्वापेक्षाएँ

- पूरा करें [भाग 7: Zava Creative Writer](part7-zava-creative-writer.md)
- समर्थित Foundry Local प्लेटफ़ॉर्म: Windows 11, संस्करण 24H2 (बिल्ड 26100) या उससे नया, या macOS/समर्थित आर्किटेक्चर पर Linux। प्लेटफ़ॉर्म की जानकारी के लिए देखें [Foundry Local SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .
- उस बैकएंड के लिए रनटाइम जिसे आप चलाना चाहते हैं: **Python 3.11–3.14**, **Node.js 22 या बाद का संस्करण**, या **.NET 10 SDK**.
- इंटरनेट कनेक्शन और पहली बार चलाने के लिए पर्याप्त डिस्क स्थान। हर बैकएंड SDK का उपयोग करके डाउनलोड करता है `phi-3.5-mini` अगर वह पहले से कैश में मौजूद न हो; Foundry Local CLI इंस्टॉल करना या मॉडल को पहले से डाउनलोड करना ज़रूरी नहीं है।
- आधुनिक वेब ब्राउज़र (Chrome, Edge, Firefox या Safari)

---

## साझा UI

किसी भी बैकएंड कोड में बदलाव करने से पहले, उस फ्रंट एंड को देखें जिसका उपयोग तीनों भाषा वाले ट्रैक करेंगे। फ़ाइलें यहाँ मौजूद हैं `zava-creative-writer-local/ui/`:

| फ़ाइल | उद्देश्य |
|------|---------|
| `index.html` | पेज का लेआउट: इनपुट फ़ॉर्म, एजेंट की स्थिति के बैज, लेख आउटपुट क्षेत्र और खोल-बंद किए जा सकने वाले विवरण पैनल |
| `style.css` | स्थिति-बैज के रंगों की अवस्थाओं के साथ न्यूनतम स्टाइलिंग (प्रतीक्षारत, चल रहा है, पूरा हुआ, त्रुटि) |
| `app.js` | Fetch कॉल, `ReadableStream` पंक्ति रीडर और DOM अपडेट लॉजिक |

> **सुझाव:** खोलें `index.html` लेआउट का पूर्वावलोकन करने के लिए सीधे अपने ब्राउज़र में। अभी कुछ भी काम नहीं करेगा क्योंकि बैकएंड मौजूद नहीं है, लेकिन आप इसकी संरचना देख सकते हैं।

### स्ट्रीम रीडर कैसे काम करता है

यहाँ दिया गया अंश `app.js` प्रतिक्रिया की बॉडी को हिस्सों में पढ़ता है और नई पंक्ति की सीमाओं पर विभाजित करता है:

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

हर पार्स किए गए संदेश को भेजा जाता है `handleMessage()`, जो संबंधित DOM एलिमेंट को इसके आधार पर अपडेट करता है `msg.type`. बाकी बफ़र को स्ट्रीम समाप्त होने के बाद कैसे संभालता है, यह देखने के लिए पूरा फ़ंक्शन पढ़ें `app.js` .

---

## अभ्यास

### अभ्यास 1: UI के साथ Python बैकएंड चलाएँ

Python (FastAPI) वैरिएंट में पहले से ही एक स्ट्रीमिंग API एंडपॉइंट है। बस `ui/` फ़ोल्डर को स्थिर फ़ाइलों के रूप में माउंट करना है।

**1.1** Python API डायरेक्टरी पर जाएँ और निर्भरताएँ इंस्टॉल करें:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** सर्वर शुरू करें:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** अपने ब्राउज़र में खोलें `http://localhost:8000`. आपको तीन टेक्स्ट फ़ील्ड और "लेख बनाएँ" बटन वाला Zava Creative Writer UI दिखाई देना चाहिए।

**1.4** क्लिक करें **लेख बनाएँ** डिफ़ॉल्ट मानों का उपयोग करके। आउटपुट पैनल में एजेंट की स्थिति में बदलाव और लेख का पाठ देखें। अगर संपादक संशोधन माँगता है, तो लेखक और संपादक फिर से चलेंगे।

अगर संपादक अमान्य JSON या पहचान में न आने वाला निर्णय लौटाता है, तो लेख को स्वीकृत मानने के बजाय बैकएंड एक त्रुटि भेजता है।

> **समस्या-निवारण:** अगर पेज पर UI के बजाय JSON प्रतिक्रिया दिखाई देती है, तो सुनिश्चित करें कि आप अपडेट किया गया `main.py` चला रहे हैं, जो स्थिर फ़ाइलों को माउंट करता है। `/api/article` एंडपॉइंट अपने मूल पथ पर अब भी काम करता है; स्थिर फ़ाइल माउंट बाकी सभी रूट पर UI उपलब्ध कराता है।

**यह कैसे काम करता है:** अपडेट किया गया `main.py` नीचे एक पंक्ति जोड़ता है:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

यह हर फ़ाइल को `zava-creative-writer-local/ui/` से स्थिर एसेट के रूप में उपलब्ध कराता है, और `index.html` को डिफ़ॉल्ट दस्तावेज़ बनाता है। `/api/article` POST रूट स्थिर माउंट से पहले पंजीकृत होता है, इसलिए उसे प्राथमिकता मिलती है।

---

### अभ्यास 2: JavaScript वैरिएंट में वेब सर्वर जोड़ें

JavaScript वैरिएंट अभी एक CLI अनुप्रयोग है (`main.mjs`). एक नई फ़ाइल, `server.mjs`, उन्हीं एजेंट मॉड्यूल को HTTP सर्वर के पीछे उपलब्ध कराती है और साझा UI परोसती है।

**2.1** JavaScript डायरेक्टरी पर जाएँ और निर्भरताएँ इंस्टॉल करें:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** वेब सर्वर शुरू करें:

```bash
node server.mjs
```

```powershell
node server.mjs
```

आपको यह दिखाई देना चाहिए:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** खोलें `http://localhost:3000` अपने ब्राउज़र में और क्लिक करें **लेख बनाएँ**. JavaScript बैकएंड वही UI उपलब्ध कराता है; इसके स्थिति संदेशों की तुलना Python बैकएंड से करें।

**कोड का अध्ययन करें:** खोलें `server.mjs` और इन प्रमुख तरीकों पर ध्यान दें:

- **स्थिर फ़ाइलें उपलब्ध कराना** Node.js के अंतर्निहित `http`, `fs`और `path` मॉड्यूल का उपयोग करता है, इसलिए किसी बाहरी फ़्रेमवर्क की आवश्यकता नहीं है।
- **पथ-ट्रैवर्सल से सुरक्षा** अनुरोधित पथ को सामान्य रूप देता है और जाँचता है कि वह `ui/` डायरेक्टरी के भीतर ही रहे।
- **NDJSON स्ट्रीमिंग** एक `sendLine()` हेल्पर का उपयोग करता है, जो हर ऑब्जेक्ट को सीरियलाइज़ करता है, आंतरिक नई पंक्तियाँ हटाता है और अंत में नई पंक्ति जोड़ता है।
- **एजेंट ऑर्केस्ट्रेशन** मौजूदा `researcher.mjs`, `product.mjs`, `writer.mjs`, और `editor.mjs` मॉड्यूल को बिना बदलाव के फिर से उपयोग करता है।

<details>
<summary>server.mjs का मुख्य अंश</summary>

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

### अभ्यास 3: C# वैरिएंट में मिनिमल API जोड़ें

C# वैरिएंट अभी एक कंसोल अनुप्रयोग है। एक नया प्रोजेक्ट, `csharp-web`, वही पाइपलाइन वेब सेवा के रूप में उपलब्ध कराने के लिए ASP.NET Core मिनिमल API का उपयोग करता है।

**3.1** C# वेब प्रोजेक्ट पर जाएँ और पैकेज रीस्टोर करें:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** वेब सर्वर चलाएँ:

```bash
dotnet run
```

```powershell
dotnet run
```

आपको यह दिखाई देना चाहिए:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** खोलें `http://localhost:5000` अपने ब्राउज़र में और क्लिक करें **लेख बनाएँ**.

**कोड का अध्ययन करें:** खोलें `Program.cs` डायरेक्टरी में और इन बातों पर ध्यान दें: `csharp-web` और ध्यान दें:

- प्रोजेक्ट फ़ाइल उपयोग करती है `Microsoft.NET.Sdk.Web` के बजाय `Microsoft.NET.Sdk`, जिससे ASP.NET Core समर्थन जुड़ता है।
- स्थिर फ़ाइलें इनके ज़रिए उपलब्ध कराई जाती हैं `UseDefaultFiles` और `UseStaticFiles` को साझा `ui/` डायरेक्टरी की ओर निर्देशित किया जाता है।
- एंडपॉइंट NDJSON पंक्तियाँ सीधे `/api/article` में लिखता है `HttpContext.Response` और रीयल-टाइम स्ट्रीमिंग के लिए हर पंक्ति के बाद फ़्लश करता है।
- सभी एजेंट लॉजिक (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) कंसोल संस्करण जैसा ही है।

<details>
<summary>csharp-web का मुख्य अंश/Program.cs</summary>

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

### अभ्यास 4: एजेंट की स्थिति के बैज देखें

अब जब आप UI देख चुके हैं, तो देखें कि फ्रंट एंड स्थिति के बैज कैसे अपडेट करता है। प्रगति वास्तव में बैकएंड, मॉडल और स्ट्रीम के सफलतापूर्वक पूरा होने पर निर्भर करती है।

**4.1** खोलें `zava-creative-writer-local/ui/app.js` अपने एडिटर में।

**4.2** ढूँढ़ें `handleMessage()` फ़ंक्शन। ध्यान दें कि यह संदेश प्रकारों को DOM अपडेट से कैसे जोड़ता है:

| संदेश का प्रकार | UI कार्रवाई |
|-------------|-----------|
| `message` जिसमें "researcher" हो | Researcher बैज को "चल रहा है" पर सेट करता है |
| `researcher` | Researcher बैज को "पूरा हुआ" पर सेट करता है और Research Results पैनल में परिणाम भरता है |
| `marketing` | Product Search बैज को "पूरा हुआ" पर सेट करता है और Product Matches पैनल में परिणाम भरता है |
| `writer` के साथ `data.start` | Writer बैज को "चल रहा है" पर सेट करता है और लेख आउटपुट मिटाता है |
| `partial` | टोकन का पाठ लेख आउटपुट में जोड़ता है |
| `writer` के साथ `data.complete` | Writer बैज को "पूरा हुआ" पर सेट करता है |
| `editor` | Editor बैज को "पूरा हुआ" पर सेट करता है और Editor Feedback पैनल में जानकारी भरता है |

**4.3** लेख के नीचे मौजूद "Research Results", "Product Matches" और "Editor Feedback" पैनल खोलें, ताकि हर एजेंट द्वारा तैयार किया गया कच्चा JSON देख सकें।

---

### अभ्यास 5: UI को अपनी पसंद के अनुसार बदलें (अतिरिक्त चुनौती)

इनमें से एक या अधिक सुधार आज़माएँ:

**5.1 शब्द संख्या जोड़ें.** लेखक के काम पूरा करने के बाद, आउटपुट पैनल के नीचे लेख में शब्दों की संख्या दिखाएँ। आप इसकी गणना यहाँ कर सकते हैं `handleMessage` जब `type === "writer"` और `data.complete` सत्य हो:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 पुनः प्रयास का संकेत जोड़ें.** जब संपादक संशोधन माँगता है, तो पाइपलाइन फिर से चलती है। स्थिति पैनल में "संशोधन 1" या "संशोधन 2" बैनर दिखाएँ। ऐसा `message` प्रकार सुनें जिसमें "Revision" हो और नए DOM एलिमेंट को अपडेट करें।

**5.3 डार्क मोड.** एक टॉगल बटन और एक `.dark` क्लास `<body>`जोड़ें। बैकग्राउंड, टेक्स्ट और पैनल के रंगों को इसमें ओवरराइड करें `style.css` को एक `body.dark` सेलेक्टर के साथ।

---

## सारांश

| आपने क्या किया | कैसे |
|-------------|-----|
| Python बैकएंड से UI उपलब्ध कराया | माउंट किया `ui/` फ़ोल्डर को `StaticFiles` के साथ FastAPI में |
| JavaScript वैरिएंट में HTTP सर्वर जोड़ा | बनाया `server.mjs` Node.js के अंतर्निहित `http` मॉड्यूल का उपयोग करके |
| C के लिए एक वेब API जोड़ी# वैरिएंट | एक नया `csharp-web` ASP.NET Core minimal APIs वाला प्रोजेक्ट बनाया |
| ब्राउज़र में स्ट्रीमिंग NDJSON का उपयोग किया | उपयोग किया `fetch()` के साथ `ReadableStream` और पंक्ति-दर-पंक्ति JSON पार्सिंग |
| UI को रियल टाइम में अपडेट किया | संदेश प्रकारों को DOM अपडेट से मैप किया (बैज, टेक्स्ट, समेटे जा सकने वाले पैनल) |

---

## मुख्य बातें

1. एक **साझा स्थिर फ्रंट एंड** ऐसे किसी भी बैकएंड के साथ काम कर सकता है जो समान स्ट्रीमिंग प्रोटोकॉल का उपयोग करता हो; इससे OpenAI-संगत API पैटर्न का महत्व पुष्ट होता है।
2. **नई-पंक्ति-विभाजित JSON (NDJSON)** एक सरल स्ट्रीमिंग फ़ॉर्मैट है जो ब्राउज़र के `ReadableStream` API के साथ मूल रूप से काम करता है।
3. इस **Python वैरिएंट** में सबसे कम बदलाव की ज़रूरत थी, क्योंकि इसमें पहले से ही FastAPI एंडपॉइंट था; JavaScript और C# वैरिएंट्स के लिए एक पतले HTTP रैपर की ज़रूरत थी।
4. UI को **सादे HTML/CSS/JS** के रूप में रखने से बिल्ड टूल, फ़्रेमवर्क निर्भरताओं और वर्कशॉप में सीखने वालों के लिए अतिरिक्त जटिलता से बचा जा सकता है।
5. उन्हीं एजेंट मॉड्यूल्स (Researcher, Product, Writer, Editor) का बिना किसी बदलाव के पुनः उपयोग किया जाता है; केवल ट्रांसपोर्ट लेयर बदलती है।

---

## आगे पढ़ें

| संसाधन | लिंक |
|----------|------|
| MDN: Readable Streams का उपयोग | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI स्टैटिक फ़ाइलें | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core स्टैटिक फ़ाइलें | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON विनिर्देश | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

आगे बढ़ें: [भाग 13: वर्कशॉप पूर्ण](part13-workshop-complete.md) इस वर्कशॉप में आपने जो कुछ भी बनाया है, उसका सारांश देखने के लिए।

---

[← भाग 11: टूल कॉलिंग](part11-tool-calling.md) | [भाग 13: वर्कशॉप पूर्ण →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->