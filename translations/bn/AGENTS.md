# কোডিং এজেন্টের নির্দেশনা

এই ফাইলটিতে AI কোডিং এজেন্টদের জন্য প্রাসঙ্গিক তথ্য রয়েছে (GitHub Copilot, Copilot Workspace, Codex ইত্যাদি) এই রিপোজিটরিতে কাজ করার সময়।

## প্রকল্পের সংক্ষিপ্ত বিবরণ

এটি একটি **হাতে-কলমে কর্মশালা** AI অ্যাপ্লিকেশন তৈরির জন্য [Foundry Local](https://foundrylocal.ai) — একটি হালকা রানটাইম, যা OpenAI-সামঞ্জস্যপূর্ণ API-এর মাধ্যমে সম্পূর্ণ ডিভাইসেই ভাষার মডেল ডাউনলোড, পরিচালনা এবং পরিবেশন করে। কর্মশালাটিতে ধাপে ধাপে ল্যাব নির্দেশিকা এবং Python, JavaScript ও C-তে চালানো যায় এমন কোডের নমুনা রয়েছে।#.

## রিপোজিটরির কাঠামো

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## ভাষা ও ফ্রেমওয়ার্কের বিবরণ

### Python
- **অবস্থান:** `python/`, `zava-creative-writer-local/src/api/`
- **নির্ভরতা:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **গুরুত্বপূর্ণ প্যাকেজ:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **কর্মশালায় সমর্থিত সংস্করণ:** Python 3.11–3.14 (Agent Framework সংযোগকারীর প্রয়োজনীয়তা)
- **চালান:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **অবস্থান:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **নির্ভরতা:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **গুরুত্বপূর্ণ প্যাকেজ:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** JavaScript-এর উভয় ম্যানিফেস্টেই পিন করা আছে `foundry-local-sdk` 2.5.0.
- **মডিউল সিস্টেম:** ES মডিউল (`.mjs` ফাইলগুলো, `"type": "module"`)
- **সর্বনিম্ন সংস্করণ:** Node.js 22+
- **চালান:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **অবস্থান:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **প্রকল্পের ফাইল:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **গুরুত্বপূর্ণ প্যাকেজ:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **লক্ষ্য:** .NET 10.0 (শর্তসাপেক্ষ TFM: `net10.0-windows10.0.26100` Windows-এ, `net10.0` অন্যত্র)
- **চালান:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## কোডিং রীতি

### সাধারণ
- সব কোডের নমুনা **স্বয়ংসম্পূর্ণ একক-ফাইলের উদাহরণ** — কোনো শেয়ার করা ইউটিলিটি লাইব্রেরি বা বিমূর্তীকরণ নেই।
- নিজস্ব নির্ভরতা ইনস্টল করার পর প্রতিটি নমুনা স্বতন্ত্রভাবে চলে।
- API কী-গুলো স্পষ্টতই কাল্পনিক স্থানধারক, যেমন `"foundry-local"` অথবা `"not-required"`.
- রানটাইমে গতিশীল স্থানীয় পরিষেবার URL খুঁজে নিন (`manager.urls[0]` Python ও JavaScript-এ)এরপর যোগ করুন `/v1` OpenAI ক্লায়েন্টের জন্য।
- Foundry Local SDK পরিষেবা চালু করা এবং এন্ডপয়েন্ট খুঁজে পাওয়ার কাজ সামলায়; নির্দিষ্ট পোর্ট হার্ডকোড না করে SDK-এর ধরন অনুসরণ করুন।

### Python
- ব্যবহার করুন `openai` সহ SDK `OpenAI(base_url=..., api_key="not-required")`.
- প্রারম্ভিকীকরণ করুন `FoundryLocalManager` দিয়ে `Configuration` থেকে `foundry_local_sdk`এরপর ব্যবহার করুন `FoundryLocalManager.instance` SDK-পরিচালিত জীবনচক্রের জন্য।
- স্ট্রিমিং: পুনরাবৃত্তি করুন `stream` অবজেক্টের ওপর, যার সঙ্গে আছে `for chunk in stream:`.
- নমুনা ফাইলগুলোতে কোনো টাইপ অ্যানোটেশন নেই (কর্মশালার শিক্ষার্থীদের জন্য নমুনাগুলো সংক্ষিপ্ত রাখুন).

### JavaScript
- ES মডিউল সিনট্যাক্স: `import ... from "..."`.
- ম্যানেজার তৈরি করুন `FoundryLocalManager.create({ appName })`এরপর এর মাধ্যমে একটি মডেল পান ও লোড করুন `manager.catalog`.
- নেটিভ চ্যাটের জন্য ব্যবহার করুন `ChatSession`, `Request` এবং `Item`; ব্যবহার করুন `processStreamingRequest()` এর সঙ্গে `for await` এবং সেশন ও ম্যানেজার নিষ্পত্তি করুন।
- Whisper নমুনাটি ব্যবহার করে `AudioSession` এবং `Item.audioFromUri()`ফেরত আসা `speechResult` টেক্সট পরীক্ষা করুন।
- OpenAI-সামঞ্জস্যপূর্ণ HTTP নমুনার জন্য, ওয়েব পরিষেবা চালু করুন এবং ব্যবহার করুন `OpenAI` থেকে `"openai"` শনাক্ত করা URL-সহ।
- টপ-লেভেল `await` সর্বত্র ব্যবহৃত হয়েছে।

### C#
- Nullable সক্রিয়, implicit usings, .NET 10।
- ব্যবহার করুন `FoundryLocalManager.CreateAsync()` এবং `manager.StartWebServiceAsync()` SDK-পরিচালিত জীবনচক্রের জন্য।
- স্ট্রিমিং: `CompleteChatStreaming()` এর সঙ্গে `foreach (var update in completionUpdates)`.
- প্রধান `csharp/Program.cs` হলো একটি CLI রাউটার, যা স্ট্যাটিক `RunAsync()` মেথডে পাঠায়।

### টুল কলিং
- টুল কলিংয়ের সমর্থন মডেল ও ভ্যারিয়েন্টভেদে আলাদা হয়; বর্তমান ক্যাটালগের মেটাডেটা দেখে নিন।
- টুল স্কিমা OpenAI ফাংশন-কলিংয়ের JSON ফরম্যাট অনুসরণ করে (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- কথোপকথনে বহু-ধাপের বিন্যাস ব্যবহৃত হয়: ব্যবহারকারী → সহকারী (tool_calls) → টুল (ফলাফল) → সহকারী (চূড়ান্ত উত্তর).
- টুল ফলাফলের বার্তায় থাকা `tool_call_id` মডেলের টুল কলে থাকা `id` এর সঙ্গে মিলতে হবে।
- নমুনাগুলো OpenAI-সামঞ্জস্যপূর্ণ ক্লায়েন্ট ব্যবহার করে; C# এর মাধ্যমে টুল সংজ্ঞায়িত করে `ChatTool.CreateFunctionTool()`.

### নেটিভ SDK ক্লায়েন্ট
- JavaScript SDK 2.5.0 নেটিভ সমর্থন করে `ChatSession` এবং `AudioSession`। এর পুরোনো সরাসরি `ChatClient` এবং `AudioClient` অপ্রচলিত; `completeStreamingChat()` একটি async iterable ফেরত দেয়।
- JavaScript-এর টুল-কলিং নমুনায় OpenAI-সামঞ্জস্যপূর্ণ HTTP রাখা হয়েছে, কারণ সরাসরি `ChatClient` বার্তা যাচাইয়ে null-content-যুক্ত সহকারীর টুল কল প্রত্যাখ্যাত হয়।
- নেটিভ API SDK সংস্করণভেদে আলাদা; ইনস্টল করা প্যাকেজের জন্য [বর্তমান SDK রেফারেন্সের](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) উদাহরণ ব্যবহার করুন।

### রিজনিং মডেল
- রিজনিং মার্কার মডেলভেদে আলাদা। সেগুলো পার্স করার আগে নির্বাচিত মডেলের নথি দেখে নিন।

## ল্যাব নির্দেশিকা

ল্যাব ফাইলগুলো রয়েছে `labs/` Markdown হিসেবে। এগুলোতে একই ধারাবাহিক কাঠামো অনুসরণ করা হয়েছে:
- লোগোসহ শিরোনামের ছবি
- শিরোনাম ও লক্ষ্য-সংক্রান্ত কলআউট
- সংক্ষিপ্ত বিবরণ, শেখার লক্ষ্য, পূর্বশর্ত
- চিত্রসহ ধারণা ব্যাখ্যার বিভাগ
- কোড ব্লক ও প্রত্যাশিত আউটপুটসহ সংখ্যাযুক্ত অনুশীলন
- সারাংশের টেবিল, মূল বিষয়গুলো, আরও পড়ুন
- পরবর্তী অংশে যাওয়ার নেভিগেশন লিংক

ল্যাবের বিষয়বস্তু সম্পাদনার সময়:
- বিদ্যমান Markdown ফরম্যাটিং রীতি ও বিভাগের স্তরবিন্যাস বজায় রাখুন।
- কোড ব্লকে ভাষা উল্লেখ করতে হবে (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- অপারেটিং সিস্টেম গুরুত্বপূর্ণ হলে শেল কমান্ডের bash ও PowerShell—দুই ধরনের রূপ দিন।
- ব্যবহার করুন `> **Note:**`, `> **Tip:**`এবং `> **Troubleshooting:**` কলআউটের ধরন।
- টেবিলে ব্যবহার করুন `| Header | Header |` পাইপ ফরম্যাট।

## বিল্ড ও পরীক্ষার কমান্ড

| কাজ | কমান্ড |
|--------|---------|
| **Python নমুনা** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS নমুনা** | `cd javascript && npm install && node <script>.mjs` |
| **C# নমুনা** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (ওয়েব)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (ওয়েব)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **ডায়াগ্রাম তৈরি করুন** | `npx mmdc -i <input>.mmd -o <output>.svg` (রুট অনুমতি প্রয়োজন `npm install`) |

## বাহ্যিক নির্ভরতা

- **Foundry Local CLI** CLI অনুশীলনে ব্যবহৃত হয় (`winget install Microsoft.FoundryLocal` অথবা `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK-এর ঐচ্ছিক **Foundry Local ওয়েব পরিষেবা** গতিশীল পোর্টে OpenAI-সামঞ্জস্যপূর্ণ REST API প্রকাশ করে।
- কোনো নমুনা চালাতে ক্লাউড পরিষেবা, API কী বা Azure সাবস্ক্রিপশনের প্রয়োজন নেই।
- পর্ব ১০ (কাস্টম মডেল) এছাড়াও প্রয়োজন `onnxruntime-genai` এবং Hugging Face থেকে মডেলের ওজন ডাউনলোড করে।

## যেসব ফাইল কমিট করা উচিত নয়

ফাইলটি `.gitignore` বাদ রাখা উচিত (এবং বেশিরভাগ ক্ষেত্রে তা করে):
- `.venv/` — Python ভার্চুয়াল এনভায়রনমেন্ট
- `node_modules/` — npm নির্ভরতা
- `models/` — কম্পাইল করা ONNX মডেলের আউটপুট (— পর্ব ১০ দ্বারা তৈরি বড় বাইনারি ফাইল)
- `cache_dir/` — Hugging Face মডেল ডাউনলোড ক্যাশ
- `.olive-cache/` — Microsoft Olive-এর কাজের ডিরেক্টরি
- `samples/audio/*.wav` — তৈরি করা অডিও নমুনা (পুনরায় তৈরি করা হয় `python samples/audio/generate_samples.py`)
- Python-এর সাধারণ বিল্ড আর্টিফ্যাক্ট (`__pycache__/`, `*.egg-info/`, `dist/`ইত্যাদি।)

## লাইসেন্স

MIT — দেখুন `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->