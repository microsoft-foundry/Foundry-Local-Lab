![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# পর্ব ২: Foundry Local SDK-এর গভীরে

> **লক্ষ্য:** Foundry Local SDK ব্যবহার করে স্থানীয় মডেল খুঁজে বের করা ও পরিচালনা করা এবং কখন স্থানীয় ওয়েব পরিষেবা ব্যবহার করতে হবে তা বোঝা।

## সংক্ষিপ্ত বিবরণ

পর্ব ১-এ আপনি Foundry Local কমান্ড-লাইন ইন্টারফেস (CLI) ব্যবহার করে মডেলগুলো ঘেঁটে দেখেছেন। এখন সফটওয়্যার ডেভেলপমেন্ট কিট (SDK)ব্যবহার করে কোনো অ্যাপ্লিকেশন থেকে একই কাজ করতে পারবেন। SDK-কে আপনার অ্যাপ্লিকেশনের সেই অংশ হিসেবে ভাবুন, যা একটি মডেল প্রস্তুত করে; এরপর আপনার চ্যাট কোড সেটি ব্যবহার করে প্রশ্নের উত্তর দিতে পারে।

আপনি Python, JavaScript বা C-তে মডেলের জীবনচক্র#। একটি ভাষা বেছে নিয়ে নিজের গতিতে অনুশীলনগুলো করুন। সম্পূর্ণ API-এর জন্য [বর্তমান SDK রেফারেন্স](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) হলো প্রামাণ্য তথ্যসূত্র।

## শেখার লক্ষ্য

এই ল্যাব শেষে আপনি পারবেন:

- CLI ও SDK-এর পার্থক্য ব্যাখ্যা করতে।
- একটি ম্যানেজার আরম্ভ করতে এবং এর ক্যাটালগে মডেল খুঁজে পেতে।
- মডেল ডাউনলোড, লোড ও আনলোড করার পার্থক্য বর্ণনা করতে।
- অ্যালিয়াস, হার্ডওয়্যার ভ্যারিয়েন্ট ও এক্সিকিউশন প্রোভাইডার ব্যাখ্যা করতে।
- নেটিভ ইনফারেন্স ও ঐচ্ছিক স্থানীয় ওয়েব পরিষেবার মধ্যে বেছে নিতে।

---

## পূর্বশর্ত

সম্পন্ন করুন [পর্ব ১](part1-getting-started.md)। ওয়ার্কশপের উদাহরণগুলোর জন্য Python 3.11–3.14, Node.js 22 বা তার পরের সংস্করণ, অথবা .NET 10 SDK ব্যবহার করুন। পরবর্তী অনুশীলনগুলোতে ব্যবহৃত Agent Framework নির্ভরতার কথাও Python-এর সংস্করণসীমায় বিবেচনা করা হয়েছে।

ক্যাটালগ ঘেঁটে দেখার জন্য CLI কার্যকর, তবে বর্তমান SDK-এর জন্য অ্যাপ্লিকেশনের শেষ ব্যবহারকারীর ডিভাইসে CLI থাকা আবশ্যক নয়। প্রাথমিক প্যাকেজ, মডেল এবং সম্ভাব্য এক্সিকিউশন-প্রোভাইডার ডাউনলোডের জন্য ইন্টারনেট সংযোগ লাগবে।

> **দ্রষ্টব্য:** ওয়ার্কশপের C# প্রকল্পটি .NET 10-কে লক্ষ্য করে, যা দীর্ঘমেয়াদি সহায়তাসম্পন্ন সংস্করণ। .NET 9-এর সহায়তা ১০ নভেম্বর ২০২৬-এ শেষ হয়েছে; দেখুন [.NET জীবনচক্র](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## ধারণা: SDK ও CLI

দুটি টুলই স্থানীয় মডেল পরিচালনা করে, তবে এদের কাজের ধরন আলাদা। ইন্টার‌্যাক্টিভ ব্যবহারের জন্য CLI নিন; আপনার প্রোগ্রামকে নিজে মডেল পরিচালনা করতে হলে SDK ব্যবহার করুন।

| কাজ | CLI | SDK |
|------|-----|-----|
| মডেল খুঁজুন | `foundry model list` | ম্যানেজারের ক্যাটালগ দেখুন |
| একটি মডেল ডাউনলোড করুন | `foundry model download <alias>` | মডেল অবজেক্টের মাধ্যমে ডাউনলোড করুন |
| সার্ভার পরিদর্শন করুন | `foundry server status` | ঐচ্ছিক ওয়েব পরিষেবা চালু করে এর URL পড়ুন |
| ইনফারেন্স চালান | CLI কমান্ড | নেটিভ ইন-প্রসেস ইনফারেন্স অথবা OpenAI-সামঞ্জস্যপূর্ণ স্থানীয় এন্ডপয়েন্ট |

নিয়ন্ত্রণ **প্লেন** মডেল প্রস্তুত করে: এটি মডেল খুঁজে বের করে, ডাউনলোড করে, লোড করে এবং আনলোড করে। **ডেটা** প্লেন ইনফারেন্স সামলায়: প্রম্পট পাঠানো এবং তৈরি করা উত্তর গ্রহণ করা। নেটিভ ইনফারেন্সের জন্য HTTP সার্ভার দরকার হয় না; বাহ্যিক ইনফারেন্স SDK ঐচ্ছিক স্থানীয় ওয়েব পরিষেবা ব্যবহার করে।

---

## ল্যাব অনুশীলন

### অনুশীলন ১: SDK ইনস্টল করুন

ভিন্ন SDK প্রজন্মের কোড একত্র না করে ওয়ার্কশপ প্রকল্পের নির্ভরতা ফাইল ব্যবহার করুন। আপনার চেকআউটে থাকা ফাইলগুলো দেখে আসলে কোন সংস্করণগুলো ইনস্টল করা হয়েছে তা যাচাই করুন।

<details>
<summary><h3>🐍 Python</h3></summary>

রিপোজিটরির মূল ডিরেক্টরি থেকে একটি ভার্চুয়াল এনভায়রনমেন্ট তৈরি করে সক্রিয় করুন:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS বা Linux-এ ব্যবহার করুন:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

বর্তমান প্যাকেজটি হলো `foundry-local-sdk`; এটি ইমপোর্ট করা হয় `foundry_local_sdk`হিসেবে। পুরোনো `foundry_local` ইমপোর্ট ও কনস্ট্রাক্টর বুটস্ট্র্যাপ লেগ্যাসি SDK-এর অংশ; দেখুন [মাইগ্রেশন গাইড](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

ওয়ার্কশপের `package.json` পিন করে `foundry-local-sdk` 2.5.0। v2 JavaScript সোর্স রয়েছে [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)-এ; পুরোনো `sdk/js` ডিরেক্টরিতে লেগ্যাসি বাস্তবায়নের বিবরণ রয়েছে। বিভিন্ন প্রধান প্যাকেজ সংস্করণের উদাহরণ একসঙ্গে মেশাবেন না।

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

নতুন প্রকল্পের জন্য [বর্তমান SDK রেফারেন্স](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ব্যবহার করে `Microsoft.AI.Foundry.Local`। এর প্ল্যাটফর্মভিত্তিক প্রকল্প সেটিংস, রানটাইম আইডেন্টিফায়ার এবং ঐচ্ছিক Linux GPU নির্ভরতা গুরুত্বপূর্ণ: ওই রেফারেন্স ও [অফিশিয়াল ওয়েব-সার্ভার প্রকল্প](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)অনুসরণ করুন, পুরোনো WinML প্যাকেজ-সীমা কপি করবেন না। [NuGet প্যাকেজ পৃষ্ঠা](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) প্রকাশিত সংস্করণগুলোর তালিকা দেয়।

> **দ্রষ্টব্য:** অফিশিয়াল নমুনার প্রকল্প কনফিগারেশন নিজেই .NET 9-কে লক্ষ্য করতে পারে। নতুন প্রকল্প হিসেবে ব্যবহার করার আগে এর টার্গেট যাচাই করে সমর্থিত ফ্রেমওয়ার্কে মানিয়ে নিন; আপনার প্ল্যাটফর্মে ফলাফল পরীক্ষা করুন।

</details>

### অনুশীলন ২: ক্যাটালগ ঘেঁটে দেখুন

একটি **ক্যাটালগে** SDK-এর জন্য উপলভ্য মডেলগুলোর তালিকা থাকে; এর অর্থ এই নয় যে প্রতিটি মডেল ডাউনলোড করা হয়েছে। আপনার ভাষার সংক্ষিপ্ত কুইকস্টার্ট শুরু করুন [বর্তমান SDK রেফারেন্সে](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)। এতে একটি ম্যানেজার তৈরি করে কোনো মডেল লোড না করেই মডেলের তালিকা দেখানো হয়।

| ভাষা | আরম্ভকরণ ও ক্যাটালগ |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`এরপর `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`এরপর `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`এরপর `FoundryLocalManager.Instance.GetCatalogAsync()` এবং `ListModelsAsync()` |

Python সিঙ্গলটন অ্যাক্সেস বর্তমান Python API-এর অংশ। JavaScript 2.5.0-এ, ফেরত পাওয়া ম্যানেজারটি ব্যবহার করুন `create()` থেকে এবং কাজ শেষ হলে সেটি নিষ্পত্তি করুন।

<details>
<summary><h3>🐍 Python</h3></summary>

এই উদাহরণটি সংরক্ষণ করুন `inspect_catalog.py` এখানে `python`হিসেবে, তারপর চালান `python inspect_catalog.py` সেই ডিরেক্টরি থেকে:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**প্রত্যাশিত ফলাফল:** মোট সংখ্যা এবং সর্বোচ্চ দশটি অ্যালিয়াস দেখা যাবে। এই তালিকা দেখানোর সময় কোনো মডেল ডাউনলোড হয় না। তালিকা দেখাতে ব্যর্থ হলেও ম্যানেজারটি বন্ধ করা হয়।

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

ওয়ার্কশপের নির্ভরতাগুলো ইনস্টল করার পর এই সম্পূর্ণ JavaScript 2.5.0 উদাহরণটি চেষ্টা করুন। এটি সংরক্ষণ করুন `inspect-catalog.mjs` এখানে `javascript`হিসেবে, তারপর চালান `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**প্রত্যাশিত ফলাফল:** আপনি অ্যালিয়াসের সংখ্যা, নির্বাচিত ID এবং সেই অ্যালিয়াসের ভ্যারিয়েন্টগুলোর ID ও উপলভ্য মেটাডেটা দেখতে পাবেন। ডিভাইস ও ক্যাটালগ অনুযায়ী সংখ্যা এবং ক্ষেত্রগুলো ভিন্ন হতে পারে। অ্যালিয়াসটি না থাকলে, এখান থেকে একটি বেছে নিন `foundry model list`। ক্যাটালগ পরিদর্শন করলে মডেল ডাউনলোড হয় না। এই উদাহরণটি অনুসরণ করে [সংস্করণভিত্তিক JavaScript মডেল API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) এবং [মেটাডেটা টাইপ](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

-এ [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)-এর ঠিক পরেই নিচের অংশটি যোগ করুন `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

চালান `dotnet run chat` থেকে `csharp`. **প্রত্যাশিত ফলাফল:** নমুনাটি নির্বাচিত মডেল ডাউনলোড ও লোড করতে এগোনোর আগে মোট সংখ্যা এবং সর্বোচ্চ দশটি অ্যালিয়াস দেখা যাবে। এই স্নিপেটটি বিদ্যমান মেথডে যোগ করার জন্য, স্বতন্ত্র প্রোগ্রাম হিসেবে নয়।

</details>

বিভিন্ন ট্র্যাকের মেটাডেটা দেখতে ব্যবহার করুন `foundry model info phi-3.5-mini` এবং `foundry model list --variants` পুরোনো `FoundryModelInfo` API-এর ক্ষেত্রগুলোর ওপর নির্ভর না করে।

### অনুশীলন ৩: ডাউনলোড, লোড ও আনলোড

এবার মডেলের যাত্রাপথ অনুসরণ করুন। একটি **ক্যাশে** হলো ডিস্কে থাকা স্টোরেজ; লোড করলে নির্বাচিত মডেলটি ইনফারেন্সের জন্য রানটাইমে আনা হয়। আনলোড করলে মডেলটি মেমরি থেকে ছেড়ে দেওয়া হয়, তবে ক্যাশে থাকা ডাউনলোডটি মুছে যায় না।

1. এখান থেকে একটি অ্যালিয়াস বেছে নিন `foundry model list` অথবা SDK ক্যাটালগ থেকে। একটি **অ্যালিয়াস** হলো একটি সংক্ষিপ্ত নাম, যেমন `phi-4-mini`, `phi-3.5-mini`অথবা `qwen2.5-0.5b`.
2. দিয়ে মডেল অবজেক্টটি নিন `manager.catalog.get_model(alias)` Python-এ, `await manager.catalog.getModel(alias)` JavaScript-এ, অথবা `await catalog.GetModelAsync(alias)` C-তে#.
3. লুকআপ সফল হয়েছে কি না যাচাই করুন। প্রয়োজন হলে ডাউনলোড করে তারপর লোড করুন। ব্যবহারের পর সেটি আনলোড করুন এবং রিসোর্স পরিষ্কার করুন।

সম্পূর্ণ চ্যাট উদাহরণের জন্য, সংশ্লিষ্ট ওয়ার্কশপ নমুনাটি পড়ুন: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)অথবা [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)। পর্ব ৩-এ এটি চালানোর নির্দেশনা রয়েছে। Python ও JavaScript নমুনাগুলো পরিষ্কার করার জন্য ব্যবহার করে `finally` ; C# নমুনাটি স্বাভাবিক পথে আনলোড করে, তাই সেটি মানিয়ে নেওয়ার সময় ত্রুটি-নিরাপদ পরিষ্কারের ব্যবস্থা যোগ করুন।

| ধাপ | Python | JavaScript | C# |
|------|--------|------------|----|
| ডাউনলোড | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| লোড | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| আনলোড | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

এগুলো ২ নম্বর ধাপে পাওয়া মডেলের ওপর সম্পাদিত আলাদা আলাদা কাজ, স্বতন্ত্র প্রোগ্রাম নয়। আনলোড করার পরও ডাউনলোড করা কপিটি ক্যাশে থাকে, তাই পরেরবার চালালে সেটি আবার ব্যবহার করা যায়।

আগে CLI দিয়ে পুরো জীবনচক্রটি চেষ্টা করুন; অ্যালিয়াসটি উপলভ্য না হলে অন্যটি ব্যবহার করুন:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**প্রত্যাশিত ফলাফল:** আনলোড করার পরও ক্যাশে থাকা মডেলটি তালিকায় থাকবে। প্রথমবার ডাউনলোডে সময় লাগতে পারে। এই কমান্ডগুলো CLI-এর ডেমন পরিচালনা করে; SDK অ্যাপ্লিকেশনগুলো নিজস্ব ইন-প্রসেস রানটাইম পরিচালনা করে এবং এদের কনফিগারেশন বা ক্যাশের অবস্থান ভিন্ন হতে পারে। ডেমনে লোড করা মডেলের তালিকাকে SDK অ্যাপ্লিকেশনে লোড করা মডেলের তালিকা বলে ধরে নেবেন না। দেখুন [CLI রেফারেন্স](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

একই জীবনচক্র SDK-তে দেখতে, নিচের অনুশীলন ৫-এর সম্পূর্ণ JavaScript উদাহরণটি ব্যবহার করুন। এটি কার্যক্রমের আগে ও পরে নিজস্ব ম্যানেজারের মাধ্যমে ক্যাশে থাকা এবং লোড করা মডেল যাচাই করে।

> **পরামর্শ:** প্রথমবার ডাউনলোডে কয়েক মিনিট এবং উল্লেখযোগ্য ডিস্ক স্পেস লাগতে পারে। উপলভ্যতা, মডেলের আকার এবং সামঞ্জস্যপূর্ণ হার্ডওয়্যার বদলাতে পারে, তাই নির্দিষ্ট তালিকার ওপর নির্ভর না করে হালনাগাদ ক্যাটালগ যাচাই করুন। [উজানের প্রকল্পটি](https://github.com/microsoft/Foundry-Local) GPT-OSS, Qwen, DeepSeek, Mistral এবং Phi-সহ মডেল-পরিবারের বর্ণনা দেয়; সব মডেল বা ভ্যারিয়েন্ট সব ডিভাইসে উপলভ্য নয়।

### অনুশীলন ৪: ভ্যারিয়েন্ট ও হার্ডওয়্যার বুঝুন

একটি **ভ্যারিয়েন্ট** হলো নির্দিষ্ট রানটাইম বা ডিভাইসের জন্য প্রস্তুত করা মডেল। একটি **এক্সিকিউশন প্রোভাইডার** ((EP)) ইনফারেন্সকে CPU, GPU বা NPU-এর মতো হার্ডওয়্যারের সঙ্গে যুক্ত করে। একটি অ্যালিয়াস SDK-কে উপযুক্ত উপলভ্য ভ্যারিয়েন্ট বেছে নিতে দেয়; তবে এটি কোনো নির্দিষ্ট ডিভাইস বা প্রতিটি কনফিগারেশনে সেরা পারফরম্যান্স নিশ্চিত করে না।

চালিয়ে `foundry model list --variants` এবং `foundry model info <alias>` উপলভ্য বিকল্পগুলো পরীক্ষা করুন। SDK-নির্দিষ্ট মেটাডেটা ও নির্বাচন পদ্ধতির জন্য ইনস্টল করা সংস্করণের রেফারেন্স দেখুন।

ডাউনলোডের আগে মডেলের কাজ, আকার, লাইসেন্স এবং উপলভ্য ভ্যারিয়েন্ট তুলনা করতে মেটাডেটা সহায়তা করতে পারে। হালনাগাদ ক্যাটালগে এই বিবরণগুলো যাচাই করুন; চ্যাটের জন্য উপযুক্ত মডেল যে স্পিচ ট্রান্সক্রিপশন বা টুল কলিংয়ের জন্যও উপযুক্ত হবে, তা নয়।

বর্তমান [ইনফারেন্স ইন্টিগ্রেশন গাইডে](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) এর উদাহরণে এক্সিকিউশন-প্রোভাইডার নিবন্ধন অন্তর্ভুক্ত রয়েছে। হার্ডওয়্যার সমর্থন ও সেটআপ প্ল্যাটফর্ম এবং প্যাকেজের সংস্কারভেদে ভিন্ন হয়। আলাদা WinML প্যাকেজ আছে, বা নির্দিষ্ট NPU প্রোভাইডার উপস্থিত আছে—এমন ধরে নেবেন না: অফিসিয়াল প্রকল্প কনফিগারেশন এবং আপনার ডিভাইসে উপলভ্য প্রোভাইডার যাচাই করুন।

### অনুশীলন ৫: নেটিভ ইনফারেন্স নাকি স্থানীয় HTTP?

নেটিভ ইনফারেন্স অ্যাপ্লিকেশন প্রসেসের ভেতর চলে। শুধু ওই অ্যাপ্লিকেশনেরই মডেলটি প্রয়োজন হলে এটি একটি কার্যকর সূচনা। [নেটিভ চ্যাট গাইডে](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) প্রতিটি ভাষার জন্য সম্পূর্ণ ও হালনাগাদ উদাহরণ রয়েছে।

স্থানীয় ওয়েব পরিষেবা OpenAI-সামঞ্জস্যপূর্ণ REST এন্ডপয়েন্ট প্রকাশ করে। কোনো OpenAI SDK বা অন্য HTTP ক্লায়েন্টের মডেলটি কল করার প্রয়োজন হলে এটি ব্যবহার করুন। নির্ধারিত URL পড়ার আগে পরিষেবাটি চালু করুন, তারপর `/v1` পর্ব ৩-এ দেখানো অনুযায়ী OpenAI ক্লায়েন্টের জন্য এটি যোগ করুন। গতিশীলভাবে নির্ধারিত পোর্ট ব্যবহার করলে আগে থেকে ধরে নেওয়ার দরকার হয় না যে একটি নির্দিষ্ট পোর্ট খালি আছে।

> **দ্রষ্টব্য:** JavaScript SDK 2.5.0 নেটিভ উদাহরণের জন্য ব্যবহার করে `ChatSession` । এর পুরোনো সরাসরি `ChatClient` অপ্রচলিত এবং এর প্রতিক্রিয়ার ফরম্যাট আলাদা। দেখুন [নেটিভ চ্যাট গাইড](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

নেটিভ স্ট্রিমিং এবং SDK-এর জীবনচক্র পরিদর্শন একসঙ্গে চেষ্টা করুন। এই সম্পূর্ণ JavaScript 2.5.0 উদাহরণটি সংরক্ষণ করুন `native-lifecycle.mjs` এখানে `javascript` এবং চালান `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**প্রত্যাশিত ফলাফল:** লেখা খণ্ডে খণ্ডে আসে। আনলোড করার পর এই ম্যানেজারে মডেলটি আর লোড করা হিসেবে দেখা যায় না, তবে ক্যাশে থেকে যায়। তালিকায় অন্য মডেলও দেখা যেতে পারে। এই উদাহরণটি ওয়েব পরিষেবা চালু করে না। আপনার ডিভাইসে অতিরিক্ত এক্সিকিউশন-প্রোভাইডার সেটআপ দরকার হলে দেখুন [অফিশিয়াল ইন্টিগ্রেশন গাইড](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **সমস্যা সমাধান:** মডেলের কনটেক্সট ক্যাশের জন্য নেটিভ জেনারেশনে উল্লেখযোগ্য পরিমাণ মেমোরি লাগতে পারে। বরাদ্দ ব্যর্থ হলে, মেমোরি-নিবিড় অন্য অ্যাপ্লিকেশনগুলো বন্ধ করুন অথবা একটি ছোট মডেল চেষ্টা করুন, যেমন `qwen2.5-0.5b`, অ্যালিয়াস পরিবর্তন করে। ফলাফল ও মেমোরির চাহিদা মডেল এবং ডিভাইসভেদে ভিন্ন হয়।

Python ও C# শিক্ষার্থীরা সম্পূর্ণ উদাহরণগুলো অনুসরণ করতে পারেন [নেটিভ চ্যাট গাইড](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)এরপর ফলাফলের সঙ্গে তাদের পার্ট ৩-এর HTTP নমুনাটি তুলনা করতে পারেন।

### অনুশীলন ৬: মডেলের সংস্করণ ও ক্যাটালগের আপডেট পরীক্ষা করুন

উপলভ্য মডেলের ক্যাটালগ সময়ের সঙ্গে পরিবর্তিত হয়। JavaScript 2.5.0-এর ক্যাটালগ অনুশীলনে, `model` পাওয়ার পর নির্বাচিত ভ্যারিয়েন্টটির সঙ্গে ক্যাটালগে সর্বশেষ মিলে যাওয়া সংস্করণটির তুলনা করতে নিচের অংশটি যোগ করুন:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**প্রত্যাশিত ফলাফল:** আইডিগুলো মিলতে বা আলাদা হতে পারে। এর মাধ্যমে SDK-এর ক্যাটালগের মেটাডেটা পরীক্ষা করা হয়; এটি মডেল রিফ্রেশ, ডাউনলোড, লোড বা আপগ্রেড করে না। ভিন্ন সংস্করণ বেছে নেওয়ার আগে ভ্যারিয়েন্ট, আকার, লাইসেন্স এবং হার্ডওয়্যার-সামঞ্জস্য যাচাই করুন। পদ্ধতিটি নথিভুক্ত আছে [সংস্করণযুক্ত ক্যাটালগের সোর্সে](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

পুরোনো Python `refresh_catalog()`, `is_model_upgradeable()`এবং `upgrade_model()` উদাহরণগুলো একটি পুরোনো API-এর অন্তর্ভুক্ত। স্পষ্টভাবে রিফ্রেশ বা আপগ্রেড করার চেষ্টা করার আগে ইনস্টল করা সংস্করণের [বর্তমান রেফারেন্স](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) এবং মাইগ্রেশন গাইড দেখুন; যাচাইকৃত API ছাড়া এই ল্যাবে সমতুল্য কোনো পাবলিক অপারেশনের দাবি করা হচ্ছে না।

### অনুশীলন ৭: একটি রিজনিং মডেলের সঙ্গে তুলনা করুন

আপনার ডিভাইসে উপলভ্য দ্বিতীয় একটি চ্যাট-মডেলের অ্যালিয়াস চেষ্টা করুন। ক্যাটালগে যদি আপনার হার্ডওয়্যারের জন্য `phi-4-mini-reasoning` থাকে, তাহলে একই গণিতের প্রশ্ন ব্যবহার করে সেটির সঙ্গে অন্য একটি উপলভ্য চ্যাট মডেলের তুলনা করুন। Microsoft-এর [মডেল কার্ডে](https://huggingface.co/microsoft/Phi-4-mini-reasoning) গাণিতিক যুক্তির ওপর মডেলটির জোর দেওয়ার কথা বলা হয়েছে।

উদাহরণস্বরূপ, `foundry model list`এ অ্যালিয়াসগুলো যাচাই করার পর, নিচের প্রতিটি আলাদাভাবে চালান:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**প্রত্যাশিত ফলাফল:** উত্তরগুলো 391-এর সঙ্গে তুলনা করুন এবং প্রতিক্রিয়ার সময় ও আউটপুটের দৈর্ঘ্য লক্ষ্য করুন। মডেলগুলো ভিন্ন বা ভুল উত্তর দিতে পারে। কোনো রিজনিং মডেলে মডেল-নির্দিষ্ট মার্কার থাকতে পারে; ধরে নেবেন না যে সব মডেল রিজনিং প্রকাশ করে বা একই ট্যাগ ব্যবহার করে। রিজনিং অ্যালিয়াসটি উপলভ্য না হলে, এর বদলে দুটি উপলভ্য চ্যাট মডেলের তুলনা করুন।

কোনো মডেল খুঁজে না পেলে বা লোড না হলে, আবার ক্যাটালগের তালিকা দেখুন এবং সামঞ্জস্যপূর্ণ একটি ভ্যারিয়েন্ট চেষ্টা করুন। হার্ডওয়্যার সেটিংস পরিবর্তনের আগে [CLI রেফারেন্স](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) এবং ইনস্টল করা সংস্করণের SDK রেফারেন্স দেখুন।

---

## মূল বিষয়গুলো

| ধারণা | আপনি যা শিখেছেন |
|---------|------------------|
| ক্যাটালগ ও ক্যাশ | উপলভ্য মডেল এবং ডাউনলোড করা মডেল আলাদা তালিকা। |
| লাইফসাইকেল | আবিষ্কার → ডাউনলোড → লোড → ব্যবহার → আনলোড। |
| অ্যালিয়াস | সংক্ষিপ্ত নাম উপযুক্ত, উপলভ্য হার্ডওয়্যার ভ্যারিয়েন্ট বেছে নিতে সাহায্য করে। |
| নেটিভ ও REST | প্রক্রিয়ার ভেতরে ইনফারেন্স চালাতে ওয়েব সার্ভিস লাগে না; OpenAI-সামঞ্জস্যপূর্ণ ক্লায়েন্ট ঐচ্ছিক স্থানীয় এন্ডপয়েন্ট ব্যবহার করে। |
| সংস্করণ | SDK-এর বিভিন্ন প্রজন্মে ভিন্ন API থাকে; আপনার ইনস্টল করা প্যাকেজের সঙ্গে মেলে এমন উদাহরণ ব্যবহার করুন। |

## সম্পদ

- [বর্তমান SDK রেফারেন্স](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK মাইগ্রেশন গাইড](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [ইনফারেন্স SDK ইন্টিগ্রেশন](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [নেটিভ চ্যাট কমপ্লিশন](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## পরবর্তী পদক্ষেপ

এগিয়ে যান [পার্ট ৩: OpenAI-এর সঙ্গে SDK ব্যবহার](part3-sdk-and-apis.md) স্থানীয় মডেলের সঙ্গে একটি OpenAI ক্লায়েন্ট সংযুক্ত করতে।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->