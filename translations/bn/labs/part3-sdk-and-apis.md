![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# পর্ব ৩: OpenAI-এর সঙ্গে Foundry Local SDK ব্যবহার

> **লক্ষ্য:** একটি স্থানীয় মডেলের সঙ্গে সংযোগ করুন এবং স্ট্রিমিং প্রতিক্রিয়া দেখুন।

## সংক্ষিপ্ত বিবরণ

পর্ব ২-এ আপনি দেখেছেন Foundry Local SDK কীভাবে একটি মডেল প্রস্তুত করে। এই ল্যাবে আপনি একটি নেটিভ সেশন অথবা OpenAI-সামঞ্জস্যপূর্ণ ক্লায়েন্টের মাধ্যমে মডেলকে প্রশ্ন করবেন।

SDK পরিচালনা করে **কন্ট্রোল প্লেন**: —মডেল খুঁজে বের করা, ডাউনলোড করা এবং লোড করা। আর **ডেটা প্লেনের**, জন্য, একটি OpenAI ক্লায়েন্ট ঐচ্ছিক স্থানীয় ওয়েব পরিষেবায় চ্যাট অনুরোধ পাঠাতে পারে, অন্যদিকে নেটিভ সেশন একই প্রক্রিয়ার মধ্যে চলে। Python, JavaScript, অথবা C#.

![SDK-এর আর্কিটেকচার](../../../translated_images/bn/part3-sdk-architecture.9925e51f20a277e5.webp)

## শেখার লক্ষ্য

এই ল্যাব শেষে আপনি পারবেন:

- Foundry Local SDK দিয়ে একটি মডেল প্রস্তুত করতে।
- ঐচ্ছিক ওয়েব পরিষেবা এবং এর স্থানীয় URL বর্ণনা করতে।
- নেটিভ সেশন অথবা OpenAI SDK ক্লায়েন্ট ব্যবহার করে চ্যাট কমপ্লিশন অনুরোধ পাঠাতে।
- স্ট্রিমিং কীভাবে সম্পূর্ণ প্রতিক্রিয়া পাওয়ার থেকে আলাদা তা ব্যাখ্যা করতে।
- একই প্রক্রিয়ার মধ্যে চলা নেটিভ চ্যাটের সঙ্গে OpenAI-সামঞ্জস্যপূর্ণ HTTP-এর তুলনা করতে।

---

## পূর্বশর্ত

সম্পন্ন করুন [পর্ব ১](part1-getting-started.md) এবং [পর্ব ২](part2-foundry-local-sdk.md)। আপনার বেছে নেওয়া ট্র্যাকের জন্য Python 3.11–3.14, Node.js 22 বা পরবর্তী সংস্করণ, অথবা .NET 10 SDK ইনস্টল করুন। Python-এর এই সংস্করণসীমার মধ্যে ওয়ার্কশপের requirements-এ থাকা Agent Framework নির্ভরতাটিও অন্তর্ভুক্ত।

C# প্রকল্পটি .NET 10 লক্ষ্য করে তৈরি। দেখুন [.NET-এর জীবনচক্র](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

প্রথমবার প্যাকেজ ও মডেল ডাউনলোড করতে ইন্টারনেট সংযোগ প্রয়োজন। মডেলের প্রাপ্যতা এবং হার্ডওয়্যার সমর্থন ভিন্ন হতে পারে; `foundry model list` আপনার ডিভাইসে উপলভ্য alias দেখতে এটি ব্যবহার করুন।

---

## ল্যাবের অনুশীলন

### অনুশীলন ১: আপনার পরিবেশ সেট আপ করুন

আপনার নির্বাচিত নমুনার সঙ্গে থাকা dependency manifest ব্যবহার করুন। এতে ভিন্ন SDK প্রজন্ম মিশিয়ে না ফেলে ইনস্টল করা API ও নমুনা একই সংস্করণের রাখা যায়।

<details>
<summary><b>🐍 Python</b></summary>

রিপোজিটরির রুট থেকে একটি ভার্চুয়াল এনভায়রনমেন্ট তৈরি করে সক্রিয় করুন:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS বা Linux-এ:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

বর্তমান Foundry প্যাকেজটি হলো `foundry-local-sdk`, যা ইমপোর্ট করা হয় `foundry_local_sdk`; `openai` ক্লায়েন্ট সরবরাহ করে। পুরোনো `foundry_local` ইমপোর্ট এবং `FoundryLocalManager(alias)` বুটস্ট্র্যাপ হলো লিগ্যাসি API। দেখুন [মাইগ্রেশন গাইড](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

প্রকল্পটি ইনস্টল করে `foundry-local-sdk` এবং `openai`। এর `package.json` SDK সংস্করণ নির্ধারণ করে: অন্য রিলিজের উদাহরণ ব্যবহার করার আগে এটি পরীক্ষা করুন।

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

প্রকল্পটি Foundry Local এবং OpenAI NuGet প্যাকেজ ব্যবহার করে। নতুন প্রকল্পের জন্য ব্যবহার করুন [বর্তমান SDK প্রকল্প কনফিগারেশন](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) এবং এর প্ল্যাটফর্ম-নির্দিষ্ট এক্সিকিউশন প্রোভাইডার নির্দেশনা। পুরোনো প্রকল্প ফাইলে `0.9.x` WinML প্যাকেজের উল্লেখ থাকলে সেগুলো লিগ্যাসি; মাইগ্রেট না করে সেই সেটিংস বর্তমান SDK নির্দেশনার সঙ্গে মেশাবেন না।

</details>

### অনুশীলন ২: স্ট্রিমিং চ্যাট কমপ্লিশন চালান

আপনার ট্র্যাকের সম্পূর্ণ নমুনাটি খুলুন এবং চালানোর আগে এই ধাপগুলো অনুসরণ করুন:

1. **ম্যানেজার ইনিশিয়ালাইজ করুন** এবং এর ক্যাটালগ থেকে alias দিয়ে একটি মডেল নিন।
2. **মডেলটি ডাউনলোড ও লোড করুন** যাতে সেটি ইনফারেন্সের জন্য প্রস্তুত থাকে।
3. **অনুরোধের পথ বেছে নিন:** Python এবং C# স্থানীয় ওয়েব পরিষেবা এবং একটি OpenAI ক্লায়েন্ট ব্যবহার করে। JavaScript একটি নেটিভ `ChatSession`তৈরি করে, তাই এটি ওয়েব পরিষেবা চালু করে না।
4. **একটি চ্যাট কমপ্লিশন পাঠান** লোড করা মডেল ব্যবহার করে। প্রতিটি টেক্সট অংশ আসার সঙ্গে সঙ্গে প্রিন্ট করুন, তারপর পরিষ্কার করে বন্ধ করুন।

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

পড়ুন [`foundry-local.py`](../../../python/foundry-local.py), তারপর এটি চালান `python` ডিরেক্টরি থেকে:

```bash
python foundry-local.py
```

খুঁজে দেখুন `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, এবং `model.download()` / `model.load()`। এর পরে `manager.start_web_service()`, নমুনাটি OpenAI বেস URL তৈরি করে `manager.urls[0]`থেকে। API key-টি এই স্থানীয় এন্ডপয়েন্টের জন্য একটি প্লেসহোল্ডার।

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

পড়ুন [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), তারপর এটি চালান `javascript` ডিরেক্টরি থেকে:

```bash
node foundry-local.mjs
```

ম্যানেজার হলো এর রিটার্ন ভ্যালু `FoundryLocalManager.create()`। নমুনাটি এর মাধ্যমে একটি মডেল নেয় ও লোড করে `manager.catalog`, তারপর তৈরি করে একটি `ChatSession` এবং একটি `Request`। এর `for await` লুপটি থেকে টেক্সট আইটেম প্রিন্ট করে `processStreamingRequest()`। সেশন, মডেল এবং ম্যানেজার পরিষ্কার করে বন্ধ করা হয় `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

পড়ুন [`BasicChat.cs`](../../../csharp/BasicChat.cs)। রিপোজিটরির রাউটার এই নমুনাটি চালায় `csharp` ডিরেক্টরি থেকে:

```bash
dotnet run chat
```

অনুসরণ করুন `CreateAsync`, ক্যাটালগ থেকে মডেল খোঁজা, ডাউনলোড ও লোড করা, তারপর OpenAI `ChatClient` কল। আরেকটি বর্তমান উদাহরণের জন্য দেখুন [অফিশিয়াল C# ওয়েব-সার্ভার নমুনা](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

আপনার গোল্ডেন রেশিও সম্পর্কে করা প্রশ্নের একটি উত্তর দেখা উচিত। সঠিক ভাষ্য ভিন্ন হতে পারে। প্রথমবার চালানোর সময় মডেল বা এক্সিকিউশন প্রোভাইডার ডাউনলোড করতে সময় লাগতে পারে; কোনো alias উপলভ্য না থাকলে ক্যাটালগ থেকে অন্য একটি চ্যাট মডেল বেছে নিন।

> **সমস্যা সমাধান:** OpenAI ক্লায়েন্ট সংযোগ করতে না পারলে, URL পড়ার আগে ওয়েব পরিষেবাটি চালু হয়েছে কি না এবং ক্লায়েন্টটি `/v1`সহ সেই URL ব্যবহার করছে কি না পরীক্ষা করুন। অনুমান করে কোনো পোর্ট ব্যবহার করবেন না। বর্তমান সেটআপ এবং প্রোভাইডার নিবন্ধনের জন্য তুলনা করুন [অফিশিয়াল ইন্টিগ্রেশন উদাহরণ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Windows-এ, Python-এর পুনর্নির্দেশিত আউটপুটে যদি `UnicodeEncodeError`ত্রুটি দেখা দেয়, নমুনাটি চালানোর আগে PowerShell-এ `$env:PYTHONIOENCODING = "utf-8"` সেট করুন। মডেলের উত্তরে টার্মিনালের ডিফল্ট এনকোডিংয়ের বাইরের অক্ষর থাকতে পারে।

### অনুশীলন ৩: প্রম্পট নিয়ে পরীক্ষা করুন

নমুনাটি চলতে শুরু করলে, একবারে একটি জিনিস বদলে ফলাফল তুলনা করুন:

1. ব্যবহারকারীর প্রশ্ন বদলান। উত্তর দিতে মডেলটির কী তথ্য দরকার?
2. সহকারীর ভূমিকা বর্ণনা করে একটি সিস্টেম বার্তা যোগ করুন, তারপর ব্যবহারকারীর একই প্রশ্ন রাখুন।
3. নন-স্ট্রিমিং কমপ্লিশন চেষ্টা করুন: ক্লায়েন্ট আসার সঙ্গে সঙ্গে অংশগুলো প্রিন্ট না করে সম্পূর্ণ উত্তর ফেরত দেয়। অনুসরণ করুন [ইন্টিগ্রেশন গাইড](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) আপনার ভাষা এবং ইনস্টল করা SDK-এর জন্য।
4. অন্য একটি উপলভ্য চ্যাট মডেলে alias বদলান। শুধু ডাউনলোডের আকার নয়, প্রতিক্রিয়ার সময় এবং গুণমান তুলনা করুন।

একটি alias হলো ক্যাটালগে খোঁজার জন্য ব্যবহৃত সংক্ষিপ্ত নাম; `model.id` নির্বাচিত ভ্যারিয়েন্টটি শনাক্ত করে। HTTP ক্লায়েন্ট তাদের অনুরোধে সেই ID ব্যবহার করে, আর JavaScript-এর নেটিভ সেশনটি মডেল অবজেক্ট থেকে তৈরি হয়।

### অনুশীলন ৪: নেটিভ চ্যাট চেষ্টা করুন

উপরের Python এবং C# উদাহরণগুলো একটি স্থানীয় HTTP এন্ডপয়েন্ট ব্যবহার করে। JavaScript উদাহরণটি নেটিভ চ্যাট ব্যবহার করে, যা একই প্রক্রিয়ার মধ্যে চলে এবং সেই এন্ডপয়েন্ট চালু করার প্রয়োজন হয় না। আপনার অ্যাপ্লিকেশনে বাহ্যিক HTTP ক্লায়েন্টের প্রয়োজন না হলে এটি কাজে লাগে।

SDK প্রজন্মভেদে API আলাদা। JavaScript প্যাকেজ 2.5.0 সমর্থন করে `ChatSession`; এর পুরোনো সরাসরি `ChatClient` অপ্রচলিত। [নেটিভ চ্যাট গাইড](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) নেটিভ সেশন দেখায়। আপনার বেছে নেওয়া API-এর সঙ্গে মেলে এমন সম্পূর্ণ উদাহরণ এবং dependency সংস্করণ ব্যবহার করুন।

---

## মূল বিষয়গুলো

| ধারণা | আপনি যা শিখেছেন |
|---------|------------------|
| কন্ট্রোল প্লেন | Foundry Local মডেল প্রস্তুত ও পরিচালনা করে। |
| ডেটা প্লেন | ইনফারেন্স ক্লায়েন্ট প্রম্পট পাঠায় এবং উত্তর গ্রহণ করে। |
| ডায়নামিক এন্ডপয়েন্ট | পরিষেবা চালু হওয়ার পর URL পড়ুন এবং সেটি ব্যবহার করুন `/v1`. |
| স্ট্রিমিং | সম্পূর্ণ একটি বার্তার বদলে উত্তরটি অংশে অংশে আসে। |
| সামঞ্জস্যতা | Foundry Local OpenAI-সামঞ্জস্যপূর্ণ ইন্টারফেস সমর্থন করে; তবে পৃথক বৈশিষ্ট্য ও মডেলে পার্থক্য থাকতে পারে। |
| নেটিভ চ্যাট | একই প্রক্রিয়ার মধ্যে ইনফারেন্স চালানো স্থানীয় HTTP ক্লায়েন্টের একটি বিকল্প। |

## রিসোর্স

- [বর্তমান SDK রেফারেন্স](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK মাইগ্রেশন গাইড](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI-সামঞ্জস্যপূর্ণ ইনফারেন্স ইন্টিগ্রেশন](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [নেটিভ চ্যাট কমপ্লিশন](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## পরবর্তী ধাপ

এগিয়ে যান [পর্ব ৪: একটি RAG অ্যাপ্লিকেশন তৈরি](part4-rag-fundamentals.md) এ শিখুন কীভাবে নিজের নথি থেকে প্রমাণ নিয়ে স্থানীয় মডেলের উত্তর তৈরি করানো যায়।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->