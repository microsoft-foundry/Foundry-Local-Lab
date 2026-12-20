![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# পর্ব ১২: Zava Creative Writer-এর জন্য ওয়েব UI তৈরি

> **লক্ষ্য:** Zava Creative Writer-এ ব্রাউজার-ভিত্তিক একটি ফ্রন্ট এন্ড যোগ করুন, যাতে আপনি মাল্টি-এজেন্ট পাইপলাইনটি রিয়েল টাইমে চলতে দেখতে পারেন—এজেন্টের লাইভ স্ট্যাটাস ব্যাজ এবং স্ট্রিম হওয়া নিবন্ধের লেখা সহ। সবকিছু একটি স্থানীয় ওয়েব সার্ভার থেকেই পরিবেশিত হবে।

পর্ব [৭](part7-zava-creative-writer.md) -এ আপনি Zava Creative Writer-কে **CLI অ্যাপ্লিকেশন** (JavaScript, C#) এবং **হেডলেস API** (Python)হিসেবে দেখেছেন। এই ল্যাবে আপনি একটি অভিন্ন **সাধারণ HTML/CSS/JavaScript** ফ্রন্ট এন্ডকে প্রতিটি ব্যাকএন্ডের সঙ্গে যুক্ত করবেন, যাতে ব্যবহারকারীরা টার্মিনালের বদলে ব্রাউজারের মাধ্যমে পাইপলাইনের সঙ্গে কাজ করতে পারেন।

---

## আপনি যা শিখবেন

| উদ্দেশ্য | বিবরণ |
|-----------|-------------|
| ব্যাকএন্ড থেকে স্ট্যাটিক ফাইল পরিবেশন করা | API রুটের পাশাপাশি একটি HTML/CSS/JS ডিরেক্টরি যুক্ত করা |
| ব্রাউজারে স্ট্রিমিং NDJSON পড়া | Fetch API ব্যবহার করে `ReadableStream` নতুন লাইনে বিভক্ত JSON পড়া |
| স্ট্রিমিং বার্তা | ব্যাকএন্ডগুলোর অগ্রগতির বার্তা এবং সেগুলোর জানা পার্থক্য তুলনা করা |
| ধাপে ধাপে UI আপডেট | এজেন্টের স্ট্যাটাস ব্যাজ আপডেট করা এবং টোকেন ধরে নিবন্ধের লেখা স্ট্রিম করা |
| একটি CLI অ্যাপে HTTP স্তর যোগ করা | বিদ্যমান orchestrator লজিককে Express-ধাঁচের সার্ভারে মোড়ানো (JS) অথবা ASP.NET Core মিনিমাল API (C#) |

---

## আর্কিটেকচার

UI-টি স্ট্যাটিক ফাইলের একটি একক সেট (`index.html`, `style.css`, `app.js`) যা তিনটি ব্যাকএন্ডেই ব্যবহৃত হয়। প্রতিটি ব্যাকএন্ড একই দুটি রুট প্রকাশ করে:

![Zava UI আর্কিটেকচার — তিনটি ব্যাকএন্ডের সঙ্গে অভিন্ন ফ্রন্ট এন্ড](../../../images/part12-architecture.svg)

| রুট | পদ্ধতি | উদ্দেশ্য |
|-------|--------|---------|
| `/` | GET | স্ট্যাটিক UI পরিবেশন করে |
| `/api/article` | POST | মাল্টি-এজেন্ট পাইপলাইন চালায় এবং অগ্রগতির বার্তা স্ট্রিম করে |

ফ্রন্ট এন্ডটি একটি JSON বডি পাঠায় এবং প্রতিক্রিয়াটি নতুন লাইনে বিভক্ত JSON হিসেবে পড়ে (NDJSON)। এটি `type` ফিল্ডসহ অবজেক্ট লাইন প্রক্রিয়া করে সঠিক প্যানেল আপডেট করে এবং অন্য JSON লাইন উপেক্ষা করে:

অনুরোধের বডিতে রয়েছে `research`, `products`, এবং `assignment` স্ট্রিং ফিল্ড। ব্যাকএন্ডগুলো প্রতিক্রিয়ার মিডিয়া টাইপ সেট করলেও `text/event-stream`, তারা Server-Sent Events-এর ফ্রেমিং ব্যবহার করে না (`data:` লাইন এবং ফাঁকা-লাইনের বিভাজক).

Python ব্যাকএন্ড প্রতিটি অগ্রগতির বার্তা এবং চূড়ান্ত মূল্যায়নের অ্যারে আলাদা JSON লাইনে পাঠায়। তিনটি ব্যাকএন্ড একইভাবে আচরণ করে কি না, তা যাচাই করা হয়নি।

| বার্তার ধরন | অর্থ |
|-------------|---------|
| `message` | স্ট্যাটাস আপডেট (যেমন, "গবেষক এজেন্টের কাজ শুরু হচ্ছে...") |
| `researcher` | গবেষণার ফলাফল প্রস্তুত |
| `marketing` | পণ্যের অনুসন্ধানের ফলাফল প্রস্তুত |
| `writer` | লেখক শুরু করেছেন বা কাজ শেষ করেছেন (এতে রয়েছে `{ start: true }` অথবা `{ complete: true }`) |
| `partial` | Writer থেকে স্ট্রিম হওয়া একটি টোকেন (এতে রয়েছে `{ text: "..." }`) |
| `editor` | সম্পাদকের সিদ্ধান্ত প্রস্তুত |
| `error` | কিছু একটা ভুল হয়েছে |

![ব্রাউজারে বার্তার ধরন অনুযায়ী রাউটিং](../../../images/part12-message-types.svg)

![স্ট্রিমিংয়ের ধাপক্রম — ব্রাউজার থেকে ব্যাকএন্ডে যোগাযোগ](../../../images/part12-streaming-sequence.svg)

---

## পূর্বশর্ত

- সম্পন্ন করুন [পর্ব ৭: Zava Creative Writer](part7-zava-creative-writer.md)
- সমর্থিত Foundry Local প্ল্যাটফর্ম: Windows 11, সংস্করণ 24H2 (বিল্ড 26100) অথবা পরবর্তী সংস্করণ, কিংবা macOS/সমর্থিত আর্কিটেকচারের Linux। প্ল্যাটফর্মের বিবরণের জন্য দেখুন [Foundry Local SDK রেফারেন্স](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ।
- আপনি যে ব্যাকএন্ডটি চালাতে চান, তার রানটাইম: **Python 3.11–3.14**, **Node.js 22 বা পরবর্তী সংস্করণ**, অথবা **.NET 10 SDK**.
- ইন্টারনেট সংযোগ এবং প্রথমবার চালানোর জন্য পর্যাপ্ত ডিস্ক স্পেস। প্রতিটি ব্যাকএন্ড SDK ব্যবহার করে ডাউনলোড করবে `phi-3.5-mini` যদি এটি আগে থেকে ক্যাশে না থাকে; Foundry Local CLI ইনস্টল করা বা মডেল আগে থেকে ডাউনলোড করা আবশ্যক নয়।
- আধুনিক ওয়েব ব্রাউজার (Chrome, Edge, Firefox, অথবা Safari)

---

## অভিন্ন UI

কোনো ব্যাকএন্ডের কোডে হাত দেওয়ার আগে, তিনটি ভাষার ট্র্যাকেই ব্যবহৃত ফ্রন্ট এন্ডটি একটু দেখে নিন। ফাইলগুলো রয়েছে `zava-creative-writer-local/ui/`:

| ফাইল | উদ্দেশ্য |
|------|---------|
| `index.html` | পৃষ্ঠার বিন্যাস: ইনপুট ফর্ম, এজেন্টের স্ট্যাটাস ব্যাজ, নিবন্ধের আউটপুট এলাকা, ভাঁজ করে রাখা যায় এমন বিস্তারিত প্যানেল |
| `style.css` | স্ট্যাটাস ব্যাজের রঙের অবস্থা-সহ ন্যূনতম স্টাইলিং (অপেক্ষমাণ, চলছে, সম্পন্ন, ত্রুটি) |
| `app.js` | Fetch কল, `ReadableStream` লাইন রিডার এবং DOM আপডেট লজিক |

> **পরামর্শ:** খুলুন `index.html` লেআউটের পূর্বরূপ দেখতে সরাসরি আপনার ব্রাউজারে। কোনো ব্যাকএন্ড না থাকায় এখনো কিছু কাজ করবে না, তবে কাঠামোটি দেখতে পাবেন।

### স্ট্রিম রিডার যেভাবে কাজ করে

নিচের অংশটি `app.js` থেকে নেওয়া হয়েছে। এটি প্রতিক্রিয়ার বডি খণ্ডে খণ্ডে পড়ে এবং নতুন লাইনের সীমা ধরে ভাগ করে:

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

প্রতিটি পার্স করা বার্তা পাঠানো হয় `handleMessage()`-এ, যা `msg.type`অনুযায়ী সংশ্লিষ্ট DOM উপাদান আপডেট করে। বাকি বাফারটি স্ট্রিম শেষ হওয়ার পর কীভাবে সামলানো হয়, তা দেখতে `app.js` -এ সম্পূর্ণ ফাংশনটি পড়ুন।

---

## অনুশীলন

### অনুশীলন ১: UI-সহ Python ব্যাকএন্ড চালান

Python (FastAPI) ভ্যারিয়েন্টে আগে থেকেই একটি স্ট্রিমিং API এন্ডপয়েন্ট রয়েছে। একমাত্র পরিবর্তন হলো `ui/` ফোল্ডারটিকে স্ট্যাটিক ফাইল হিসেবে মাউন্ট করা।

**1.1** Python API ডিরেক্টরিতে যান এবং নির্ভরতাগুলো ইনস্টল করুন:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** সার্ভার চালু করুন:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** আপনার ব্রাউজারে খুলুন `http://localhost:8000`। আপনি তিনটি টেক্সট ফিল্ড এবং "Generate Article" বোতামসহ Zava Creative Writer UI দেখতে পাবেন।

**1.4** ক্লিক করুন **Generate Article** ডিফল্ট মানগুলো ব্যবহার করে। আউটপুট প্যানেলে এজেন্টের স্ট্যাটাস পরিবর্তন এবং নিবন্ধের লেখা দেখুন। সম্পাদক সংশোধন চাইলে লেখক ও সম্পাদক আবার কাজ করবে।

সম্পাদক অবৈধ JSON বা অচেনা সিদ্ধান্ত দিলে, নিবন্ধটি অনুমোদিত ধরে নেওয়ার বদলে ব্যাকএন্ড একটি ত্রুটি পাঠায়।

> **সমস্যা সমাধান:** পৃষ্ঠা UI-এর বদলে JSON প্রতিক্রিয়া দেখালে, স্ট্যাটিক ফাইল মাউন্ট করা আপডেট করা `main.py` চালাচ্ছেন কি না নিশ্চিত করুন। `/api/article` এন্ডপয়েন্টটি আগের পথেই কাজ করে; স্ট্যাটিক ফাইল মাউন্ট অন্য সব রুটে UI পরিবেশন করে।

**যেভাবে কাজ করে:** আপডেট করা `main.py` ফাইলটির একেবারে শেষে একটি লাইন যোগ করে:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

এটি প্রতিটি ফাইল পরিবেশন করে `zava-creative-writer-local/ui/` স্ট্যাটিক অ্যাসেট হিসেবে, যেখানে `index.html` ডিফল্ট ডকুমেন্ট। `/api/article` স্ট্যাটিক মাউন্টের আগে POST রুটটি নিবন্ধিত হয়, তাই সেটিই অগ্রাধিকার পায়।

---

### অনুশীলন ২: JavaScript ভ্যারিয়েন্টে ওয়েব সার্ভার যোগ করুন

JavaScript ভ্যারিয়েন্টটি বর্তমানে একটি CLI অ্যাপ্লিকেশন (`main.mjs`)। একটি নতুন ফাইল, `server.mjs`, একই এজেন্ট মডিউলগুলোকে HTTP সার্ভারের আড়ালে রাখে এবং অভিন্ন UI পরিবেশন করে।

**2.1** JavaScript ডিরেক্টরিতে যান এবং নির্ভরতাগুলো ইনস্টল করুন:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** ওয়েব সার্ভার চালু করুন:

```bash
node server.mjs
```

```powershell
node server.mjs
```

আপনি দেখতে পাবেন:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** খুলুন `http://localhost:3000` আপনার ব্রাউজারে এবং ক্লিক করুন **Generate Article**. JavaScript ব্যাকএন্ডও একই UI পরিবেশন করে; এর স্ট্যাটাস বার্তাগুলো Python ব্যাকএন্ডের সঙ্গে তুলনা করুন।

**কোডটি পর্যালোচনা করুন:** খুলুন `server.mjs` এবং মূল ধরনগুলো লক্ষ করুন:

- **স্ট্যাটিক ফাইল পরিবেশন** Node.js-এর অন্তর্নির্মিত `http`, `fs`এবং `path` মডিউল ব্যবহার করে; কোনো বাহ্যিক ফ্রেমওয়ার্ক প্রয়োজন নেই।
- **পাথ-ট্রাভার্সাল থেকে সুরক্ষা** অনুরোধ করা পাথটি স্বাভাবিক করে এবং নিশ্চিত করে যে সেটি `ui/` ডিরেক্টরির ভেতরেই থাকে।
- **NDJSON স্ট্রিমিং** একটি `sendLine()` হেল্পার ব্যবহার করে, যা প্রতিটি অবজেক্টকে সিরিয়ালাইজ করে, ভেতরের নতুন লাইন সরিয়ে দেয় এবং শেষে একটি নতুন লাইন যোগ করে।
- **এজেন্ট অর্কেস্ট্রেশন** বিদ্যমান `researcher.mjs`, `product.mjs`, `writer.mjs`, এবং `editor.mjs` মডিউলগুলো অপরিবর্তিতভাবে পুনর্ব্যবহার করে।

<details>
<summary>server.mjs থেকে গুরুত্বপূর্ণ অংশ</summary>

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

### অনুশীলন ৩: C# ভ্যারিয়েন্টে মিনিমাল API যোগ করুন# ভ্যারিয়েন্ট

C## ভ্যারিয়েন্টটি বর্তমানে একটি কনসোল অ্যাপ্লিকেশন। একটি নতুন প্রজেক্ট, `csharp-web`, ASP.NET Core মিনিমাল API ব্যবহার করে একই পাইপলাইনকে ওয়েব সার্ভিস হিসেবে প্রকাশ করে।

**3.1** C## ওয়েব প্রজেক্ট ডিরেক্টরিতে যান এবং প্যাকেজ পুনরুদ্ধার করুন:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** ওয়েব সার্ভার চালান:

```bash
dotnet run
```

```powershell
dotnet run
```

আপনি দেখতে পাবেন:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** খুলুন `http://localhost:5000` আপনার ব্রাউজারে এবং ক্লিক করুন **Generate Article**.

**কোডটি পর্যালোচনা করুন:** খুলুন `Program.cs` ডিরেক্টরিতে `csharp-web` এবং লক্ষ করুন:

- প্রজেক্ট ফাইলটি ব্যবহার করে `Microsoft.NET.Sdk.Web` এর বদলে `Microsoft.NET.Sdk`, যা ASP.NET Core সমর্থন যোগ করে।
- স্ট্যাটিক ফাইল পরিবেশন করা হয় `UseDefaultFiles` দিয়ে, এবং `UseStaticFiles` অভিন্ন `ui/` ডিরেক্টরির দিকে নির্দেশ করে।
- এন্ডপয়েন্টটি `/api/article` -এ সরাসরি NDJSON লাইন লেখে `HttpContext.Response` এবং রিয়েল-টাইম স্ট্রিমিংয়ের জন্য প্রতিটি লাইনের পর ফ্লাশ করে।
- সমস্ত এজেন্টের লজিক (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) কনসোল সংস্করণের মতোই।

<details>
<summary>csharp-web থেকে গুরুত্বপূর্ণ অংশ/Program.cs</summary>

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

### অনুশীলন ৪: এজেন্টের স্ট্যাটাস ব্যাজগুলো দেখুন

এখন UI-টি দেখে নেওয়ার পর, ফ্রন্ট এন্ড কীভাবে স্ট্যাটাস ব্যাজ আপডেট করে তা দেখুন। প্রকৃত অগ্রগতি ব্যাকএন্ড, মডেল এবং স্ট্রিম সফলভাবে সম্পন্ন হওয়ার ওপর নির্ভর করে।

**4.1** খুলুন `zava-creative-writer-local/ui/app.js` আপনার এডিটরে।

**4.2** খুঁজে বের করুন `handleMessage()` ফাংশনটি। লক্ষ করুন, এটি কীভাবে বার্তার ধরনকে DOM আপডেটের সঙ্গে মিলিয়ে দেয়:

| বার্তার ধরন | UI-এর কাজ |
|-------------|-----------|
| `message` যাতে "researcher" রয়েছে | Researcher ব্যাজকে "Running" করে |
| `researcher` | Researcher ব্যাজকে "Done" করে এবং Research Results প্যানেলে তথ্য যোগ করে |
| `marketing` | Product Search ব্যাজকে "Done" করে এবং Product Matches প্যানেলে তথ্য যোগ করে |
| `writer` সহ `data.start` | Writer ব্যাজকে "Running" করে এবং নিবন্ধের আউটপুট মুছে দেয় |
| `partial` | নিবন্ধের আউটপুটে টোকেনের লেখা যোগ করে |
| `writer` সহ `data.complete` | Writer ব্যাজকে "Done" করে |
| `editor` | Editor ব্যাজকে "Done" করে এবং Editor Feedback প্যানেলে তথ্য যোগ করে |

**4.3** এজেন্টের তৈরি করা কাঁচা JSON দেখার জন্য নিবন্ধের নিচের ভাঁজ করে রাখা যায় এমন "Research Results", "Product Matches" এবং "Editor Feedback" প্যানেল খুলুন।

---

### অনুশীলন ৫: UI-টি নিজের মতো সাজান (অতিরিক্ত চ্যালেঞ্জ)

এই উন্নতিগুলোর মধ্যে এক বা একাধিক চেষ্টা করুন:

**৫.১ শব্দসংখ্যা যোগ করুন.** Writer-এর কাজ শেষ হলে, আউটপুট প্যানেলের নিচে নিবন্ধের শব্দসংখ্যা দেখান। এটি হিসাব করতে পারেন `handleMessage` যখন `type === "writer"` এবং `data.complete` সত্য হয়:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**৫.২ পুনঃচেষ্টার নির্দেশক যোগ করুন.** সম্পাদক সংশোধন চাইলে পাইপলাইন আবার চলে। স্ট্যাটাস প্যানেলে "Revision 1" বা "Revision 2" ব্যানার দেখান। এমন একটি `message` ধরনের বার্তার জন্য শুনুন যাতে "Revision" রয়েছে, এবং নতুন DOM উপাদানটি আপডেট করুন।

**৫.৩ ডার্ক মোড.** একটি টগল বোতাম এবং `.dark` ক্লাস যোগ করুন `<body>`-এ। `style.css` -এ ব্যাকগ্রাউন্ড, লেখা এবং প্যানেলের রং বদলান, `body.dark` সিলেক্টর ব্যবহার করে।

---

## সারসংক্ষেপ

| আপনি যা করেছেন | কীভাবে |
|-------------|-----|
| Python ব্যাকএন্ড থেকে UI পরিবেশন করেছেন | মাউন্ট করেছেন `ui/` ফোল্ডারটি `StaticFiles` সহ FastAPI-তে |
| JavaScript ভ্যারিয়েন্টে HTTP সার্ভার যোগ করেছেন | তৈরি করেছেন `server.mjs` Node.js-এর অন্তর্নির্মিত `http` মডিউল ব্যবহার করে |
| একটি ওয়েব API যোগ করা হয়েছে C# ভ্যারিয়েন্টে | নতুন একটি `csharp-web` ASP.NET Core minimal APIs-সহ প্রজেক্ট তৈরি করা হয়েছে |
| ব্রাউজারে স্ট্রিমিং NDJSON ব্যবহার করা হয়েছে | ব্যবহার করা হয়েছে `fetch()` সহ `ReadableStream` এবং লাইন ধরে JSON পার্সিং |
| UI রিয়েল টাইমে আপডেট করা হয়েছে | মেসেজের ধরনগুলোকে DOM আপডেটের সঙ্গে ম্যাপ করা হয়েছে (ব্যাজ, টেক্সট, সংকোচনযোগ্য প্যানেল) |

---

## মূল বিষয়গুলো

1. একটি **শেয়ার করা স্ট্যাটিক ফ্রন্ট এন্ড** একই স্ট্রিমিং প্রোটোকল সমর্থনকারী যেকোনো ব্যাকএন্ডের সঙ্গে কাজ করতে পারে, যা OpenAI-সামঞ্জস্যপূর্ণ API প্যাটার্নের উপযোগিতা আরও জোরালো করে।
2. **নিউলাইন-ডিলিমিটেড JSON (NDJSON)** একটি সরল স্ট্রিমিং ফরম্যাট, যা ব্রাউজারের `ReadableStream` API-তে স্বাভাবিকভাবেই কাজ করে।
3. The **Python ভ্যারিয়েন্টে** সবচেয়ে কম পরিবর্তন প্রয়োজন হয়েছিল, কারণ এতে আগে থেকেই একটি FastAPI এন্ডপয়েন্ট ছিল; JavaScript এবং C# ভ্যারিয়েন্টের জন্য একটি পাতলা HTTP র‍্যাপার প্রয়োজন হয়েছিল।
4. UI-কে **ভ্যানিলা HTML/CSS/JS** হিসেবে রাখলে ওয়ার্কশপের শিক্ষার্থীদের জন্য বিল্ড টুল, ফ্রেমওয়ার্কের নির্ভরতা এবং অতিরিক্ত জটিলতা এড়ানো যায়।
5. একই এজেন্ট মডিউলগুলো (Researcher, Product, Writer, Editor) কোনো পরিবর্তন ছাড়াই পুনরায় ব্যবহার করা হয়েছে; শুধু ট্রান্সপোর্ট স্তরটি বদলেছে।

---

## আরও পড়ুন

| রিসোর্স | লিংক |
|----------|------|
| MDN: রিডেবল স্ট্রিম ব্যবহার | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI স্ট্যাটিক ফাইল | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core স্ট্যাটিক ফাইল | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON স্পেসিফিকেশন | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

এগিয়ে যান [পর্ব ১৩: ওয়ার্কশপ সম্পূর্ণ](part13-workshop-complete.md) এই ওয়ার্কশপে আপনি যা যা তৈরি করেছেন, তার সারসংক্ষেপ দেখতে।

---

[← পর্ব ১১: টুল কলিং](part11-tool-calling.md) | [পর্ব ১৩: ওয়ার্কশপ সম্পূর্ণ →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->