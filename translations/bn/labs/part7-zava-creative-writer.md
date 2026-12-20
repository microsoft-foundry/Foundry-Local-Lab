![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# পর্ব ৭: Zava ক্রিয়েটিভ রাইটার — ক্যাপস্টোন অ্যাপ্লিকেশন

> **লক্ষ্য:** স্থানীয় মডেল ব্যবহার করে Zava Retail DIY-এর জন্য নিবন্ধের খসড়া তৈরি করতে চারটি বিশেষায়িত এজেন্টের সহযোগিতায় গড়া একটি মাল্টি-এজেন্ট অ্যাপ্লিকেশন দেখুন।

এটি কর্মশালার **ক্যাপস্টোন ল্যাব** । এতে আপনার শেখা সবকিছু একত্র করা হয়েছে—SDK ইন্টিগ্রেশন (পর্ব ৩)স্থানীয় ডেটা থেকে তথ্য পুনরুদ্ধার (পর্ব ৪)এজেন্টের ব্যক্তিত্ব (পর্ব ৫)এবং মাল্টি-এজেন্ট অর্কেস্ট্রেশন (পর্ব ৬) —একটি সম্পূর্ণ অ্যাপ্লিকেশনে, যা পাওয়া যায় **Python**, **JavaScript**, এবং **C#**.

---

## আপনি যা যা দেখবেন

| ধারণা | Zava Writer-এ কোথায় |
|---------|----------------------------|
| মডেল প্রস্তুতকরণ | ভাগ করা কনফিগারেশন স্থানীয় মডেল নির্বাচন, ডাউনলোড ও লোড করে |
| RAG-ধাঁচের তথ্য পুনরুদ্ধার | প্রোডাক্ট এজেন্ট স্থানীয় ক্যাটালগে খোঁজ করে |
| এজেন্ট বিশেষায়ন | স্বতন্ত্র সিস্টেম প্রম্পটসহ ৪টি এজেন্ট |
| স্ট্রিমিং আউটপুট | রাইটার রিয়েল টাইমে টোকেন দেয় |
| গঠিত হস্তান্তর | রিসার্চার → JSON, এডিটর → JSON সিদ্ধান্ত |
| ফিডব্যাক লুপ | এডিটর সর্বোচ্চ দুইবার সংশোধনের অনুরোধ করতে পারে |

---

## আর্কিটেকচার

Zava ক্রিয়েটিভ রাইটার ব্যবহার করে **মূল্যায়ক-নির্দেশিত ফিডব্যাকসহ একটি ধারাবাহিক পাইপলাইন**. তিনটি ভাষার বাস্তবায়নেই একই আর্কিটেকচার অনুসরণ করা হয়েছে:

![Zava ক্রিয়েটিভ রাইটারের আর্কিটেকচার](../../../translated_images/bn/part7-zava-architecture.6abd0d700b667bf6.webp)

### চারটি এজেন্ট

| এজেন্ট | ইনপুট | আউটপুট | উদ্দেশ্য |
|-------|-------|--------|---------|
| **রিসার্চার** | বিষয় + ঐচ্ছিক ফিডব্যাক | `{"web": [{url, name, description}, ...]}` | LLM-এর মাধ্যমে প্রাথমিক গবেষণা করে |
| **প্রোডাক্ট সার্চ** | প্রোডাক্টের প্রসঙ্গবর্ণনা | মিলে যাওয়া প্রোডাক্টের তালিকা | LLM-তৈরি কোয়েরি + স্থানীয় ক্যাটালগে কীওয়ার্ড অনুসন্ধান |
| **রাইটার** | গবেষণা + প্রোডাক্ট + অ্যাসাইনমেন্ট + ফিডব্যাক | স্ট্রিম করা নিবন্ধের লেখা (এখানে বিভক্ত `---`) | রিয়েল টাইমে ম্যাগাজিন-মানের নিবন্ধের খসড়া তৈরি করে |
| **এডিটর** | নিবন্ধ + রাইটারের স্ব-মূল্যায়ন | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | মান পর্যালোচনা করে, প্রয়োজন হলে পুনরায় চেষ্টা শুরু করে |

### পাইপলাইনের ধাপ

1. **রিসার্চার** বিষয়টি পায় এবং গঠিত গবেষণা-নোট তৈরি করে (JSON)
2. **প্রোডাক্ট সার্চ** LLM-তৈরি অনুসন্ধান শব্দ ব্যবহার করে স্থানীয় প্রোডাক্ট ক্যাটালগে খোঁজ করে
3. **রাইটার** গবেষণা + প্রোডাক্ট + অ্যাসাইনমেন্ট একত্র করে স্ট্রিমিং নিবন্ধ তৈরি করে, এবং শেষে স্ব-মূল্যায়ন যোগ করে `---` বিভাজক
4. **এডিটর** নিবন্ধটি পর্যালোচনা করে JSON রায় দেয়:
   - `"accept"` → পাইপলাইন সম্পন্ন হয়
   - `"revise"` → ফিডব্যাক রিসার্চার ও রাইটারের কাছে ফেরত পাঠানো হয় (সর্বোচ্চ ২ বার পুনঃচেষ্টা)

> **গুরুত্বপূর্ণ:** মডেল ব্যবহার করে রিসার্চার নোট তৈরি করে; এটি ওয়েবে অনুসন্ধান করে না বা সূত্র যাচাই করে না। কোনো নিবন্ধ ব্যবহার করার আগে সব তথ্য ও উদ্ধৃতি যাচাই করুন। এডিটরের রায়ও মডেল-তৈরি, তাই এটি মানের নিশ্চয়তা দেয় না।

এডিটর অবৈধ JSON বা অচেনা সিদ্ধান্ত দিলে, নিবন্ধটি গৃহীত হয়েছে বলে ধরে নেওয়ার বদলে পাইপলাইন ত্রুটি জানায়।

---

## পূর্বশর্ত

- সম্পন্ন করুন [পর্ব ৬: মাল্টি-এজেন্ট ওয়ার্কফ্লো](part6-multi-agent-workflows.md)
- একটি সমর্থিত ডিভাইস এবং পর্যাপ্ত ডিস্ক স্পেস `phi-3.5-mini` মডেলের জন্য; প্রয়োজনে নমুনাগুলো এটি ডাউনলোড করবে
- Python সার্ভিসের জন্য Python 3.11–3.14; JavaScript-এর জন্য Node.js 22 বা পরবর্তী সংস্করণ; অথবা C-এর জন্য .NET 10 SDK#

---

## অনুশীলন

### অনুশীলন ১ — Zava ক্রিয়েটিভ রাইটার চালান

আপনার ভাষা বেছে নিয়ে অ্যাপ্লিকেশনটি চালান:

<details>
<summary><strong>🐍 Python — FastAPI ওয়েব সার্ভিস</strong></summary>

Python সংস্করণটি চলে একটি স্থানীয় **ওয়েব সার্ভিস হিসেবে** এতে একটি REST API রয়েছে। এটি কর্মশালার উদাহরণ, উৎপাদন-পর্যায়ের জন্য সুরক্ষিত ব্যাকএন্ড নয়।

**সেটআপ (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**সেটআপ (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**চালান:**
```bash
uvicorn main:app --reload
```

**অন্য একটি টার্মিনাল থেকে পরীক্ষা করুন (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**অন্য একটি টার্মিনাল থেকে পরীক্ষা করুন (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

এন্ডপয়েন্টটি ঘোষণা করে `text/event-stream` তবে Server-Sent Events-এর বদলে newline-বিভক্ত JSON পাঠায়। PowerShell প্রতিক্রিয়া বাফার করতে পারে। এডিটরের সংশোধনগুলো এবং চূড়ান্ত মূল্যায়নের রেকর্ড—প্রতিটি আলাদা JSON লাইনে দেখানো হয়।

</details>

<details>
<summary><strong>📦 JavaScript — Node.js CLI</strong></summary>

JavaScript সংস্করণটি চলে একটি **CLI অ্যাপ্লিকেশন হিসেবে**, এজেন্টের অগ্রগতি এবং নিবন্ধ সরাসরি কনসোলে দেখায়।

**সেটআপ:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**চালান:**
```bash
node main.mjs
```

আপনি দেখতে পাবেন:
1. Foundry Local মডেল ডাউনলোড ও লোডের অবস্থা
2. প্রতিটি এজেন্টের ধারাবাহিক কার্যসম্পাদন এবং অবস্থা-বার্তা
3. নিবন্ধটি রিয়েল টাইমে কনসোলে স্ট্রিম করা হচ্ছে
4. এডিটরের গৃহীত/সংশোধনের সিদ্ধান্ত

</details>

<details>
<summary><strong>💜 C# — .NET কনসোল অ্যাপ</strong></summary>

C# সংস্করণটি চলে একটি **..NET কনসোল অ্যাপ্লিকেশন হিসেবে** একই পাইপলাইন ও স্ট্রিমিং আউটপুটসহ।

**সেটআপ:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**চালান:**
```bash
dotnet run
```

JavaScript সংস্করণের মতোই আউটপুট—এজেন্টের অবস্থা-বার্তা, স্ট্রিম করা নিবন্ধ এবং এডিটরের রায়।

</details>

---

### অনুশীলন ২ — কোডের কাঠামো দেখুন

প্রতিটি ভাষার বাস্তবায়নে একই যৌক্তিক উপাদান রয়েছে। কাঠামোগুলো তুলনা করুন:

**Python** (`src/api/`):
| ফাইল | উদ্দেশ্য |
|------|---------|
| `foundry_config.py` | ভাগ করা Foundry Local ম্যানেজার, মডেল ও ক্লায়েন্ট |
| `orchestrator.py` | ফিডব্যাক লুপসহ পাইপলাইন সমন্বয় |
| `main.py` | FastAPI এন্ডপয়েন্ট (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON আউটপুটসহ LLM-ভিত্তিক গবেষণা |
| `agents/product/product.py` | LLM-তৈরি কোয়েরি + কীওয়ার্ড অনুসন্ধান |
| `agents/writer/writer.py` | স্ট্রিমিং নিবন্ধ তৈরি |
| `agents/editor/editor.py` | JSON-ভিত্তিক গ্রহণ/সংশোধনের সিদ্ধান্ত |

**JavaScript** (`src/javascript/`):
| ফাইল | উদ্দেশ্য |
|------|---------|
| `foundryConfig.mjs` | ভাগ করা Foundry Local কনফিগারেশন ও ডাউনলোডের অবস্থা |
| `main.mjs` | অর্কেস্ট্রেটর + CLI এন্ট্রি পয়েন্ট |
| `researcher.mjs` | LLM-ভিত্তিক গবেষণা এজেন্ট |
| `product.mjs` | LLM কোয়েরি তৈরি + কীওয়ার্ড অনুসন্ধান |
| `writer.mjs` | স্ট্রিমিং নিবন্ধ তৈরি (অ্যাসিঙ্ক জেনারেটর) |
| `editor.mjs` | JSON গ্রহণ/সংশোধনের সিদ্ধান্ত |
| `products.mjs` | প্রোডাক্ট ক্যাটালগের ডেটা |

**C#** (`src/csharp/`):
| ফাইল | উদ্দেশ্য |
|------|---------|
| `Program.cs` | সম্পূর্ণ পাইপলাইন: মডেল লোড, এজেন্ট, অর্কেস্ট্রেটর, ফিডব্যাক লুপ |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI প্যাকেজসহ .NET 10 প্রজেক্ট |

> **নকশা-সংক্রান্ত নোট:** Python-এ প্রতিটি এজেন্ট আলাদা ফাইলে রাখা হয়েছে/ডিরেক্টরিতে (বড় দলের জন্য উপযোগী)। JavaScript-এ প্রতি এজেন্টের জন্য একটি করে মডিউল রয়েছে (মাঝারি প্রকল্পের জন্য উপযোগী)। C# সবকিছু স্থানীয় ফাংশনসহ একটি ফাইলেই রাখে (স্বয়ংসম্পূর্ণ উদাহরণের জন্য উপযোগী)। উৎপাদন ব্যবহারে, আপনার দলের রীতিনীতির সঙ্গে মানানসই ধরন বেছে নিন।

---

### অনুশীলন ৩ — ভাগ করা কনফিগারেশন অনুসরণ করুন

পাইপলাইনের প্রতিটি এজেন্ট একই Foundry Local মডেল ক্লায়েন্ট ব্যবহার করে। প্রতিটি ভাষায় এটি কীভাবে সেটআপ করা হয়েছে দেখুন:

<details>
<summary><strong>🐍 Python — foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

এই অংশে দেখানো হয়েছে কীভাবে অ্যালিয়াসটি লোড করা মডেল এবং স্থানীয় HTTP ক্লায়েন্টে রূপ নেয়। সব এজেন্ট ইমপোর্ট করে `client` এবং `model_id`; সম্পূর্ণ ফাইলে ব্যর্থ সেটআপ সামলানো হয় এবং বন্ধের সময় ক্লায়েন্ট, সার্ভিস, মডেল ও ম্যানেজার বন্ধ করা হয়।

</details>

<details>
<summary><strong>📦 JavaScript — foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

এই অংশে সার্ভিস চালু করা হয় এবং ক্লায়েন্ট তৈরি করার আগে মডেল প্রস্তুত করা হয়। সব এজেন্ট ইমপোর্ট করে `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# — Program.cs-এর শুরু</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

এজেন্ট ফাংশনগুলো একই ফাইলে থাকা ভাগ করা `chatClient` ব্যবহার করে। সম্পূর্ণ নমুনায় এক্সিকিউশন প্রোভাইডারও খুঁজে বের করা হয়; এগুলো রানটাইমের উপাদান, যা হার্ডওয়্যার ত্বরণ চালু করতে পারে।

</details>

> **মূল ধরন:** একটি মডেল নির্বাচন করুন, প্রয়োজন হলে ডাউনলোড করুন এবং অনুরোধ পাঠানোর আগে লোড করুন। Python নমুনায় মডেল লোড হওয়ার পরে ওয়েব সার্ভিস চালু হয়; JavaScript ও C# নমুনায় প্রথমেই সার্ভিস চালু হয়। প্রতিটিতে গতিশীলভাবে নির্ধারিত সার্ভিস URL ব্যবহার করা হয়।

---

### অনুশীলন ৪ — ফিডব্যাক লুপ বুঝুন

ফিডব্যাক লুপই এই পাইপলাইনকে “স্মার্ট” করে—এডিটর সংশোধনের জন্য কাজটি ফেরত পাঠাতে পারে। যুক্তির ধাপগুলো অনুসরণ করুন:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**যে প্রশ্নগুলো বিবেচনা করবেন:**
- পুনঃচেষ্টার সীমা ২ কেন? এটি বাড়ালে কী হবে?
- রিসার্চারকে কেন দেওয়া হয় `researchFeedback` কিন্তু রাইটারকে দেওয়া হয় `editorFeedback`?
- এডিটর যদি সব সময় “সংশোধন করুন” বলে, তাহলে কী হবে?

---

### অনুশীলন ৫ — একটি এজেন্ট পরিবর্তন করুন

একটি এজেন্টের আচরণ বদলে দেখুন, এতে পাইপলাইনে কী প্রভাব পড়ে:

| পরিবর্তন | কী বদলাবেন |
|-------------|----------------|
| **আরও কঠোর এডিটর** | এডিটরের সিস্টেম প্রম্পট বদলে অন্তত একবার সংশোধন করতে বলুন |
| **দীর্ঘতর নিবন্ধ** | রাইটারের প্রম্পটে “800-1000 words”-এর বদলে “1500-2000 words” দিন |
| **ভিন্ন প্রোডাক্ট** | প্রোডাক্ট ক্যাটালগে প্রোডাক্ট যোগ করুন বা পরিবর্তন করুন |
| **নতুন গবেষণার বিষয়** | ডিফল্ট `researchContext` অন্য একটি বিষয়ে পরিবর্তন করুন |
| **শুধু JSON-দেওয়া রিসার্চার** | রিসার্চারকে ৩–৫টির বদলে ১০টি আইটেম ফেরত দিতে বলুন |

> **পরামর্শ:** তিনটি ভাষাতেই একই আর্কিটেকচার ব্যবহৃত হয়েছে, তাই আপনার যে ভাষায় বেশি স্বচ্ছন্দ, সেটিতেই একই পরিবর্তন করতে পারেন।

---

### অনুশীলন ৬ — পঞ্চম এজেন্ট যোগ করুন

একটি নতুন এজেন্ট দিয়ে পাইপলাইনটি সম্প্রসারণ করুন। কয়েকটি ধারণা:

| এজেন্ট | পাইপলাইনে অবস্থান | উদ্দেশ্য |
|-------|-------------------|---------|
| **তথ্য যাচাইকারী** | রাইটারের পরে, এডিটরের আগে | গবেষণার ডেটার সঙ্গে মিলিয়ে দাবিগুলো যাচাই করা |
| **SEO অপ্টিমাইজার** | এডিটর গ্রহণ করার পরে | মেটা বিবরণ, কীওয়ার্ড, স্লাগ যোগ করা |
| **ইলাস্ট্রেটর** | এডিটর গ্রহণ করার পরে | নিবন্ধের জন্য ছবির প্রম্পট তৈরি করা |
| **অনুবাদক** | এডিটর গ্রহণ করার পরে | নিবন্ধটি অন্য ভাষায় অনুবাদ করা |

**ধাপগুলো:**
1. এজেন্টের সিস্টেম প্রম্পট লিখুন
2. এজেন্ট ফাংশন তৈরি করুন (আপনার ভাষার বিদ্যমান ধরন অনুসরণ করে)
3. অর্কেস্ট্রেটরে সঠিক স্থানে এটি যোগ করুন
4. আউটপুটের/লগিং হালনাগাদ করুন, যাতে নতুন এজেন্টের অবদান দেখা যায়

---

## Foundry Local ও এজেন্টগুলো কীভাবে একসঙ্গে কাজ করে

এই অ্যাপ্লিকেশনে সাধারণ চ্যাট কল ও লক্ষ্যভিত্তিক প্রম্পট ব্যবহার করে বিশেষায়িত এজেন্ট তৈরি করা হয়েছে। অর্কেস্ট্রেশনটি অ্যাপ্লিকেশনের মধ্যেই লেখা, কোনো এজেন্ট ফ্রেমওয়ার্ক থেকে দেওয়া নয়:

| স্তর | উপাদান | ভূমিকা |
|-------|-----------|------|
| **রানটাইম** | Foundry Local | মডেল স্থানীয়ভাবে ডাউনলোড, পরিচালনা ও পরিবেশন করে |
| **ক্লায়েন্ট** | OpenAI SDK | স্থানীয় এন্ডপয়েন্টে চ্যাট কমপ্লিশন পাঠায় |
| **এজেন্ট** | সিস্টেম প্রম্পট + চ্যাট কল | লক্ষ্যভিত্তিক নির্দেশনার মাধ্যমে বিশেষায়িত আচরণ |
| **অর্কেস্ট্রেটর** | পাইপলাইন সমন্বয়কারী | ডেটা প্রবাহ, ক্রম এবং ফিডব্যাক লুপ পরিচালনা করে |

মূল উপলব্ধি: একই বিস্তৃত অর্কেস্ট্রেশন ধারণা স্থানীয় এন্ডপয়েন্টের সঙ্গেও ব্যবহার করা যায়। মডেলের সক্ষমতা, আউটপুটের মান এবং সমর্থিত API ক্লাউড সার্ভিসের থেকে ভিন্ন হতে পারে। ফ্রেমওয়ার্ক-ভিত্তিক আলাদা পদ্ধতির জন্য দেখুন [Microsoft Agent Framework-এর সঙ্গে Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## মূল বিষয়গুলো

| ধারণা | আপনি যা শিখেছেন |
|---------|-----------------|
| অ্যাপ্লিকেশনের আর্কিটেকচার | ভাগ করা কনফিগারেশন ও পৃথক এজেন্টসহ মাল্টি-এজেন্ট উদাহরণ কীভাবে সাজাতে হয় |
| মডেল প্রস্তুতকরণ | মডেল কীভাবে নির্বাচন, ক্যাশ, লোড এবং সংযোগ করতে হয় |
| এজেন্ট বিশেষায়ন | চারটি এজেন্টের প্রত্যেকটির লক্ষ্যভিত্তিক নির্দেশনা ও নির্দিষ্ট আউটপুট ফরম্যাট রয়েছে |
| স্ট্রিমিং জেনারেশন | রাইটার রিয়েল টাইমে টোকেন দেয়, ফলে UI দ্রুত সাড়া দিতে পারে |
| ফিডব্যাক লুপ | এডিটর-নির্দেশিত পুনঃচেষ্টায় সংশোধনের অনুরোধ করা যায়, তবে আউটপুট পর্যালোচনা করা জরুরি |
| বহু ভাষায় প্রয়োগের ধরন | একই আর্কিটেকচার Python, JavaScript এবং C-তে কাজ করে# |
| স্থানীয় API | Foundry Local স্থানীয় ইনফারেন্সের জন্য OpenAI-সামঞ্জস্যপূর্ণ এন্ডপয়েন্ট দেয় |

---

## পরবর্তী ধাপ

এগিয়ে যান [পর্ব ৮: মূল্যায়ন-নির্দেশিত ডেভেলপমেন্ট](part8-evaluation-led-development.md) গোল্ডেন ডেটাসেট, নিয়মভিত্তিক পরীক্ষা এবং LLM-as-judge স্কোরিং ব্যবহার করে আপনার এজেন্টগুলোর জন্য একটি পদ্ধতিগত মূল্যায়ন কাঠামো তৈরি করতে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->