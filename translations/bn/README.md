<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local কর্মশালা - ডিভাইসেই AI অ্যাপ তৈরি করুন

নিজের কম্পিউটারে ভাষার মডেল চালানো এবং বুদ্ধিমান অ্যাপ্লিকেশন তৈরির হাতে-কলমে কর্মশালা, যেখানে ব্যবহার করা হবে [Foundry Local](https://foundrylocal.ai) এবং [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local কী?** Foundry Local একটি হালকা রানটাইম, যা আপনাকে সম্পূর্ণ নিজের হার্ডওয়্যারে ভাষার মডেল ডাউনলোড, পরিচালনা এবং পরিবেশন করতে দেয়। এটি একটি **OpenAI-সামঞ্জস্যপূর্ণ API** প্রদান করে, তাই OpenAI সমর্থন করে এমন যেকোনো টুল বা SDK সংযোগ করতে পারে—ক্লাউড অ্যাকাউন্টের প্রয়োজন নেই।

### 🌐 বহুভাষিক সহায়তা

#### GitHub Action-এর মাধ্যমে সমর্থিত (স্বয়ংক্রিয় ও সর্বদা হালনাগাদ)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[আরবি](../ar/README.md) | [বাংলা](./README.md) | [বুলগেরীয়](../bg/README.md) | [বার্মিজ (মিয়ানমার)](../my/README.md) | [চীনা (সরলীকৃত)](../zh-CN/README.md) | [চীনা (ঐতিহ্যবাহী, হংকং)](../zh-HK/README.md) | [চীনা (ঐতিহ্যবাহী, ম্যাকাও)](../zh-MO/README.md) | [চীনা (ঐতিহ্যবাহী, তাইওয়ান)](../zh-TW/README.md) | [ক্রোয়েশীয়](../hr/README.md) | [চেক](../cs/README.md) | [ড্যানিশ](../da/README.md) | [ডাচ](../nl/README.md) | [এস্তোনীয়](../et/README.md) | [ফিনিশ](../fi/README.md) | [ফরাসি](../fr/README.md) | [জার্মান](../de/README.md) | [গ্রিক](../el/README.md) | [হিব্রু](../he/README.md) | [হিন্দি](../hi/README.md) | [হাঙ্গেরীয়](../hu/README.md) | [ইন্দোনেশীয়](../id/README.md) | [ইতালীয়](../it/README.md) | [জাপানি](../ja/README.md) | [কন্নড়](../kn/README.md) | [খমের](../km/README.md) | [কোরীয়](../ko/README.md) | [লিথুয়ানীয়](../lt/README.md) | [মালয়](../ms/README.md) | [মালয়ালম](../ml/README.md) | [মারাঠি](../mr/README.md) | [নেপালি](../ne/README.md) | [নাইজেরিয়ান পিডজিন](../pcm/README.md) | [নরওয়েজীয়](../no/README.md) | [ফারসি (ফারসি)](../fa/README.md) | [পোলিশ](../pl/README.md) | [পর্তুগিজ (ব্রাজিল)](../pt-BR/README.md) | [পর্তুগিজ (পর্তুগাল)](../pt-PT/README.md) | [পাঞ্জাবি (গুরুমুখী)](../pa/README.md) | [রোমানীয়](../ro/README.md) | [রুশ](../ru/README.md) | [সার্বীয় (সিরিলিক)](../sr/README.md) | [স্লোভাক](../sk/README.md) | [স্লোভেনীয়](../sl/README.md) | [স্প্যানিশ](../es/README.md) | [সোয়াহিলি](../sw/README.md) | [সুইডিশ](../sv/README.md) | [তাগালগ (ফিলিপিনো)](../tl/README.md) | [তামিল](../ta/README.md) | [তেলুগু](../te/README.md) | [থাই](../th/README.md) | [তুর্কি](../tr/README.md) | [ইউক্রেনীয়](../uk/README.md) | [উর্দু](../ur/README.md) | [ভিয়েতনামি](../vi/README.md)

> **স্থানীয়ভাবে ক্লোন করতে চান??**
>
> এই রিপোজিটরিতে ৫০টিরও বেশি ভাষার অনুবাদ রয়েছে, যা ডাউনলোডের আকার উল্লেখযোগ্যভাবে বাড়ায়। অনুবাদ ছাড়া ক্লোন করতে sparse checkout ব্যবহার করুন:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> এতে অনেক দ্রুত ডাউনলোডের মাধ্যমে কোর্সটি সম্পন্ন করার জন্য প্রয়োজনীয় সবকিছু পাবেন।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## শেখার লক্ষ্য

এই কর্মশালার শেষে আপনি পারবেন:

| # | লক্ষ্য |
|---|-----------|
| 1 | Foundry Local ইনস্টল করা এবং CLI দিয়ে মডেল পরিচালনা করা |
| 2 | প্রোগ্রামগতভাবে মডেল পরিচালনার জন্য Foundry Local SDK API আয়ত্ত করা |
| 3 | Python, JavaScript এবং C SDK ব্যবহার করে স্থানীয় ইনফারেন্স সার্ভারের সঙ্গে সংযোগ করা# SDK |
| 4 | Retrieval-Augmented Generation (RAG) পাইপলাইন তৈরি করা, যা আপনার নিজস্ব ডেটার ভিত্তিতে উত্তর দেয় |
| 5 | স্থায়ী নির্দেশনা ও ব্যক্তিত্বসহ AI এজেন্ট তৈরি করা |
| 6 | ফিডব্যাক লুপসহ বহু-এজেন্ট কর্মপ্রবাহ সমন্বয় করা |
| 7 | একটি প্রোডাকশন ক্যাপস্টোন অ্যাপ—Zava Creative Writer—অন্বেষণ করা |
| 8 | গোল্ডেন ডেটাসেট এবং LLM-as-judge স্কোরিং দিয়ে মূল্যায়ন কাঠামো তৈরি করা |
| 9 | Whisper দিয়ে অডিও প্রতিলিপি করা—Foundry Local SDK ব্যবহার করে ডিভাইসেই স্পিচ-টু-টেক্সট |
| 10 | ONNX Runtime GenAI এবং Foundry Local দিয়ে কাস্টম বা Hugging Face মডেল কম্পাইল ও চালানো |
| 11 | টুল-কলিং প্যাটার্ন ব্যবহার করে স্থানীয় মডেলকে বাহ্যিক ফাংশন কল করার সক্ষমতা দেওয়া |
| 12 | রিয়েল-টাইম স্ট্রিমিংসহ Zava Creative Writer-এর জন্য ব্রাউজার-ভিত্তিক UI তৈরি করা |

---

## পূর্বশর্ত

| প্রয়োজনীয়তা | বিবরণ |
|-------------|---------|
| **হার্ডওয়্যার** | প্রয়োজনীয়তা মডেল ও এক্সিকিউশন প্রোভাইডারভেদে আলাদা; নির্বাচিত ভ্যারিয়েন্টের জন্য পর্যাপ্ত মেমরি ও ডিস্ক স্পেস রাখুন। |
| **OS** | Windows, Apple silicon-এ macOS, অথবা সমর্থিত Linux। দেখুন [সমর্থিত প্ল্যাটফর্ম](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | ইনস্টল করুন `winget install Microsoft.FoundryLocal` (Windows) অথবা `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS)। ইনস্টলেশনের বিবরণ দেখুন [CLI রেফারেন্স](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) এবং [রিলিজসমূহ](https://github.com/microsoft/Foundry-Local/releases) । |
| **ভাষার রানটাইম** | **Python 3.11–3.14**, **.NET 10 SDK**, অথবা **Node.js 22+**, আপনার নির্বাচিত ট্র্যাকের ওপর নির্ভর করে |
| **Git** | এই রিপোজিটরি ক্লোন করার জন্য |

---

## শুরু করা যাক

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| ভাষা | দ্রুত শুরু |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## কর্মশালার অংশসমূহ

### পর্ব 1: Foundry Local দিয়ে শুরু করা

**ল্যাব নির্দেশিকা:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local কী এবং এটি কীভাবে কাজ করে
- Windows ও macOS-এ CLI ইনস্টল করা
- মডেল অন্বেষণ—তালিকাভুক্ত করা, ডাউনলোড করা, চালানো
- মডেলের অ্যালিয়াস এবং ডায়নামিক পোর্ট বোঝা

---

### পর্ব 2: Foundry Local SDK-এর গভীর বিশ্লেষণ

**ল্যাব নির্দেশিকা:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- অ্যাপ্লিকেশন ডেভেলপমেন্টে CLI-এর পরিবর্তে SDK কেন ব্যবহার করবেন
- Python, JavaScript এবং C-এর বর্তমান SDK প্যাটার্ন#
- সার্ভিস পরিচালনা, ক্যাটালগ ব্রাউজ করা, মডেলের জীবনচক্র (ডাউনলোড, লোড, আনলোড)
- দ্রুত-শুরুর প্যাটার্ন: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- মডেলের মেটাডেটা, অ্যালিয়াস এবং হার্ডওয়্যার-নির্ভর ভ্যারিয়েন্ট নির্বাচন

---

### পর্ব 3: SDK ও API

**ল্যাব নির্দেশিকা:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Python, JavaScript এবং C থেকে Foundry Local-এ সংযোগ করা#
- প্রোগ্রামগতভাবে সার্ভিস পরিচালনার জন্য Foundry Local SDK ব্যবহার করা
- OpenAI-সামঞ্জস্যপূর্ণ API-এর মাধ্যমে চ্যাট কমপ্লিশন স্ট্রিম করা
- প্রতিটি ভাষার জন্য SDK মেথড রেফারেন্স

**কোডের নমুনা:**

| ভাষা | ফাইল | বিবরণ |
|----------|------|-------------|
| Python | `python/foundry-local.py` | মৌলিক স্ট্রিমিং চ্যাট |
| C# | `csharp/BasicChat.cs` | .NET-এ স্ট্রিমিং চ্যাট |
| JavaScript | `javascript/foundry-local.mjs` | Node.js-এ স্ট্রিমিং চ্যাট |

---

### পর্ব 4: Retrieval-Augmented Generation (RAG)

**ল্যাব নির্দেশিকা:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG কী এবং কেন এটি গুরুত্বপূর্ণ
- মেমরিতে জ্ঞানভান্ডার তৈরি করা
- স্কোরিংসহ কীওয়ার্ড-ওভারল্যাপ পুনরুদ্ধার
- ভিত্তিসম্পন্ন সিস্টেম প্রম্পট তৈরি করা
- ডিভাইসে সম্পূর্ণ RAG পাইপলাইন চালানো

**কোডের নমুনা:**

| ভাষা | ফাইল |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### পর্ব 5: AI এজেন্ট তৈরি করা

**ল্যাব নির্দেশিকা:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- AI এজেন্ট কী (কাঁচা LLM কলের তুলনায়)
- প্যাটার্ন এবং Microsoft Agent Framework `ChatAgent` সিস্টেম নির্দেশনা, ব্যক্তিত্ব এবং বহু-ধাপের কথোপকথন
- সিস্টেম নির্দেশনা, ব্যক্তিত্ব এবং বহু-ধাপের কথোপকথন
- গঠিত আউটপুট (JSON) এজেন্ট থেকে

**কোডের নমুনা:**

| ভাষা | ফাইল | বিবরণ |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent Framework-সহ একক এজেন্ট |
| C# | `csharp/SingleAgent.cs` | একক এজেন্ট (ChatAgent প্যাটার্ন) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | একক এজেন্ট (ChatAgent প্যাটার্ন) |

---

### পর্ব 6: বহু-এজেন্ট কর্মপ্রবাহ

**ল্যাব নির্দেশিকা:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- বহু-এজেন্ট পাইপলাইন: গবেষক → লেখক → সম্পাদক
- ক্রমিক সমন্বয় এবং ফিডব্যাক লুপ
- শেয়ার করা কনফিগারেশন এবং গঠিত হ্যান্ড-অফ
- নিজস্ব বহু-এজেন্ট কর্মপ্রবাহ ডিজাইন করা

**কোডের নমুনা:**

| ভাষা | ফাইল | বিবরণ |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | তিন-এজেন্ট পাইপলাইন |
| C# | `csharp/MultiAgent.cs` | তিন-এজেন্ট পাইপলাইন |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | তিন-এজেন্ট পাইপলাইন |

---

### পর্ব 7: Zava Creative Writer - ক্যাপস্টোন অ্যাপ্লিকেশন

**ল্যাব নির্দেশিকা:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- বিশেষায়িত ৪টি এজেন্টসহ প্রোডাকশন-ধাঁচের বহু-এজেন্ট অ্যাপ
- মূল্যায়নকারী-নির্দেশিত ফিডব্যাক লুপসহ ক্রমিক পাইপলাইন
- স্ট্রিমিং আউটপুট, পণ্য ক্যাটালগ অনুসন্ধান, গঠিত JSON হ্যান্ড-অফ
- Python-এ সম্পূর্ণ বাস্তবায়ন (FastAPI), JavaScript (Node.js CLI), এবং C# (.NET কনসোল)

**কোডের নমুনা:**

| ভাষা | ডিরেক্টরি | বিবরণ |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | অর্কেস্ট্রেটরসহ FastAPI ওয়েব সার্ভিস |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI অ্যাপ্লিকেশন |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 কনসোল অ্যাপ্লিকেশন |

---

### পর্ব 8: মূল্যায়ন-নির্দেশিত ডেভেলপমেন্ট

**ল্যাব নির্দেশিকা:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- গোল্ডেন ডেটাসেট ব্যবহার করে AI এজেন্টের জন্য একটি পদ্ধতিগত মূল্যায়ন কাঠামো তৈরি করুন
- নিয়ম-ভিত্তিক পরীক্ষা (দৈর্ঘ্য, কীওয়ার্ড কভারেজ, নিষিদ্ধ শব্দ) + LLM-as-judge স্কোরিং
- সমষ্টিগত স্কোরকার্ডসহ প্রম্পট ভ্যারিয়েন্টগুলোর পাশাপাশি তুলনা
- পর্ব 7-এর Zava Editor এজেন্ট প্যাটার্নকে অফলাইন টেস্ট স্যুটে সম্প্রসারিত করে
- Python, JavaScript এবং C# ট্র্যাক

**কোডের নমুনা:**

| ভাষা | ফাইল | বিবরণ |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | মূল্যায়ন কাঠামো |
| C# | `csharp/AgentEvaluation.cs` | মূল্যায়ন কাঠামো |
| JavaScript | `javascript/foundry-local-eval.mjs` | মূল্যায়ন কাঠামো |

---

### পর্ব 9: Whisper দিয়ে কণ্ঠস্বর প্রতিলিপি

**ল্যাব নির্দেশিকা:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- স্থানীয়ভাবে চালিত OpenAI Whisper ব্যবহার করে স্পিচ-টু-টেক্সট প্রতিলিপি
- গোপনীয়তাকে অগ্রাধিকার দিয়ে অডিও প্রক্রিয়াকরণ—অডিও কখনোই আপনার ডিভাইস ছেড়ে যায় না
- Python, JavaScript এবং C# ট্র্যাক; JavaScript নমুনায় নেটিভ `AudioSession`
- হাতে-কলমে অনুশীলনের জন্য Zava-থিমযুক্ত নমুনা অডিও ফাইল অন্তর্ভুক্ত রয়েছে

**কোডের নমুনা:**

| ভাষা | ফাইল | বিবরণ |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper দিয়ে কণ্ঠস্বর প্রতিলিপি |
| C# | `csharp/WhisperTranscription.cs` | Whisper ভয়েস ট্রান্সক্রিপশন |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper ভয়েস ট্রান্সক্রিপশন |

> **দ্রষ্টব্য:** নমুনাগুলো Foundry Local SDK ব্যবহার করে একটি Whisper মডেল ডাউনলোড ও লোড করে, তারপর নেটিভ অডিও সেশন বা ক্লায়েন্ট ব্যবহার করে ট্রান্সক্রাইব করে। উপলভ্য Whisper অ্যালিয়াসগুলো দেখতে ক্যাটালগ দেখুন। মডেল ডাউনলোডের জন্য ইন্টারনেট সংযোগ প্রয়োজন; ইনফারেন্স স্থানীয়ভাবে চলে।

---

### পর্ব ১০: কাস্টম বা Hugging Face মডেল ব্যবহার

**ল্যাব নির্দেশিকা:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ONNX Runtime GenAI মডেল বিল্ডার ব্যবহার করে Hugging Face মডেলগুলোকে অপ্টিমাইজ করা ONNX ফরম্যাটে কম্পাইল করা
- হার্ডওয়্যার-নির্দিষ্ট কম্পাইলেশন (CPU, NVIDIA GPU, DirectML, WebGPU) এবং কোয়ান্টাইজেশন (int4, fp16, bf16)
- Foundry Local-এর জন্য চ্যাট-টেমপ্লেট কনফিগারেশন ফাইল তৈরি
- কম্পাইল করা মডেলগুলো Foundry Local ক্যাশে যোগ করা
- CLI, REST API এবং OpenAI SDK-এর মাধ্যমে কাস্টম মডেল চালানো
- রেফারেন্স উদাহরণ: Qwen কম্পাইল করা/Qwen3-0.6B শুরু থেকে শেষ পর্যন্ত

---

### পর্ব ১১: স্থানীয় মডেল দিয়ে টুল কলিং

**ল্যাব নির্দেশিকা:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- স্থানীয় মডেলগুলোকে বাহ্যিক ফাংশন কল করার সুবিধা দিন (টুল/ফাংশন কলিং)
- OpenAI ফাংশন-কলিং ফরম্যাট ব্যবহার করে টুল স্কিমা নির্ধারণ করুন
- একাধিক পালার টুল-কলিং কথোপকথনের ধারা পরিচালনা করুন
- স্থানীয়ভাবে টুল কলগুলো সম্পাদন করুন এবং ফলাফল মডেলে ফেরত দিন
- টুল কলিং ব্যবহারের আগে মডেলের সক্ষমতা যাচাই করুন
- টুল কলিংয়ের জন্য OpenAI-সামঞ্জস্যপূর্ণ ক্লায়েন্ট ব্যবহার করুন

**কোডের নমুনা:**

| ভাষা | ফাইল | বিবরণ |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | আবহাওয়া টুলসহ টুল কলিং/জনসংখ্যা টুল |
| C# | `csharp/ToolCalling.cs` | .NET দিয়ে টুল কলিং |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | OpenAI ক্লায়েন্ট দিয়ে টুল কলিং |

---

### পর্ব ১২: Zava Creative Writer-এর জন্য ওয়েব UI তৈরি

**ল্যাব নির্দেশিকা:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writer-এ ব্রাউজার-ভিত্তিক ফ্রন্ট এন্ড যোগ করুন
- Python থেকে শেয়ার করা UI পরিবেশন করুন (FastAPI), JavaScript (Node.js HTTP)এবং C# (ASP.NET Core)
- Fetch API এবং ReadableStream ব্যবহার করে ব্রাউজারে স্ট্রিমিং NDJSON ব্যবহার করুন
- লাইভ এজেন্ট স্ট্যাটাস ব্যাজ এবং রিয়েল-টাইমে নিবন্ধের টেক্সট স্ট্রিমিং

**কোড (শেয়ার করা UI):**

| ফাইল | বিবরণ |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | পৃষ্ঠার বিন্যাস |
| `zava-creative-writer-local/ui/style.css` | স্টাইলিং |
| `zava-creative-writer-local/ui/app.js` | স্ট্রিম রিডার এবং DOM আপডেটের লজিক |

**ব্যাকএন্ডে সংযোজন:**

| ভাষা | ফাইল | বিবরণ |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | স্ট্যাটিক UI পরিবেশনের জন্য আপডেট করা হয়েছে |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | অর্কেস্ট্রেটরকে মোড়ানো নতুন HTTP সার্ভার |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | নতুন ASP.NET Core মিনিমাল API প্রকল্প |

---

### পর্ব ১৩: কর্মশালা সম্পন্ন

**ল্যাব নির্দেশিকা:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- সব ১২টি পর্বে আপনি যা তৈরি করেছেন তার সারসংক্ষেপ
- আপনার অ্যাপ্লিকেশনগুলো আরও সম্প্রসারণের ধারণা
- সম্পদ ও ডকুমেন্টেশনের লিংক

---

## প্রকল্পের কাঠামো

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## সম্পদ

| সম্পদ | লিংক |
|----------|------|
| Foundry Local ওয়েবসাইট | [foundrylocal.ai](https://foundrylocal.ai) |
| মডেল ক্যাটালগ | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| শুরু করার নির্দেশিকা | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK রেফারেন্স | [Microsoft Learn - SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## লাইসেন্স

এই প্রকল্পটি নিম্নলিখিত লাইসেন্সের অধীনে লাইসেন্সপ্রাপ্ত: [MIT লাইসেন্স](../../LICENSE).

---

**তৈরি করতে থাকুন! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->