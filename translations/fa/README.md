<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# کارگاه Foundry Local - ساخت برنامه‌های هوش مصنوعی روی دستگاه

کارگاهی عملی برای اجرای مدل‌های زبانی روی رایانهٔ خود و ساخت برنامه‌های هوشمند با [Foundry Local](https://foundrylocal.ai) و [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local چیست?** Foundry Local یک محیط اجرای سبک است که به شما امکان می‌دهد مدل‌های زبانی را کاملاً روی سخت‌افزار خود دانلود، مدیریت و ارائه کنید. این ابزار یک **رابط برنامه‌نویسی سازگار با OpenAI** ارائه می‌دهد تا هر ابزار یا SDKای که با OpenAI کار می‌کند بتواند به آن متصل شود؛ بدون نیاز به حساب ابری.

### 🌐 پشتیبانی چندزبانه

#### پشتیبانی‌شده از طریق GitHub Action (خودکار و همیشه به‌روز)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[عربی](../ar/README.md) | [بنگالی](../bn/README.md) | [بلغاری](../bg/README.md) | [برمه‌ای (میانمار)](../my/README.md) | [چینی (ساده‌شده)](../zh-CN/README.md) | [چینی (سنتی، هنگ‌کنگ)](../zh-HK/README.md) | [چینی (سنتی، ماکائو)](../zh-MO/README.md) | [چینی (سنتی، تایوان)](../zh-TW/README.md) | [کرواتی](../hr/README.md) | [چکی](../cs/README.md) | [دانمارکی](../da/README.md) | [هلندی](../nl/README.md) | [استونیایی](../et/README.md) | [فنلاندی](../fi/README.md) | [فرانسوی](../fr/README.md) | [آلمانی](../de/README.md) | [یونانی](../el/README.md) | [عبری](../he/README.md) | [هندی](../hi/README.md) | [مجاری](../hu/README.md) | [اندونزیایی](../id/README.md) | [ایتالیایی](../it/README.md) | [ژاپنی](../ja/README.md) | [کانادا](../kn/README.md) | [خمری](../km/README.md) | [کره‌ای](../ko/README.md) | [لیتوانیایی](../lt/README.md) | [مالایی](../ms/README.md) | [مالایالم](../ml/README.md) | [مراتی](../mr/README.md) | [نپالی](../ne/README.md) | [پیجین نیجریه‌ای](../pcm/README.md) | [نروژی](../no/README.md) | [فارسی (فارسی)](./README.md) | [لهستانی](../pl/README.md) | [پرتغالی (برزیل)](../pt-BR/README.md) | [پرتغالی (پرتغال)](../pt-PT/README.md) | [پنجابی (گورموکی)](../pa/README.md) | [رومانیایی](../ro/README.md) | [روسی](../ru/README.md) | [صربی (سیریلیک)](../sr/README.md) | [اسلواکی](../sk/README.md) | [اسلوونیایی](../sl/README.md) | [اسپانیایی](../es/README.md) | [سواحیلی](../sw/README.md) | [سوئدی](../sv/README.md) | [تاگالوگ (فیلیپینی)](../tl/README.md) | [تامیلی](../ta/README.md) | [تلوگو](../te/README.md) | [تایلندی](../th/README.md) | [ترکی](../tr/README.md) | [اوکراینی](../uk/README.md) | [اردو](../ur/README.md) | [ویتنامی](../vi/README.md)

> **ترجیح می‌دهید مخزن را به‌صورت محلی کلون کنید؟?**
>
> این مخزن شامل ترجمه‌هایی به بیش از ۵۰ زبان است که حجم دانلود را به‌طور چشمگیری افزایش می‌دهد. برای کلون‌کردن مخزن بدون ترجمه‌ها، از دریافت تنک استفاده کنید:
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
> با این روش همه‌چیزی را که برای گذراندن دوره نیاز دارید، با دانلودی بسیار سریع‌تر دریافت می‌کنید.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## اهداف یادگیری

در پایان این کارگاه می‌توانید:

| # | هدف |
|---|-----------|
| 1 | Foundry Local را نصب کنید و مدل‌ها را با CLI مدیریت کنید |
| 2 | کار با API مربوط به Foundry Local SDK را برای مدیریت برنامه‌ای مدل‌ها بیاموزید |
| 3 | با استفاده از Python، JavaScript و C به سرور استنتاج محلی متصل شوید# SDKها |
| 4 | یک خط لولهٔ تولید افزوده‌شده با بازیابی (RAG) بسازید که پاسخ‌ها را بر اساس داده‌های خودتان ارائه کند |
| 5 | عامل‌های هوش مصنوعی با دستورالعمل‌ها و شخصیت‌های پایدار بسازید |
| 6 | گردش‌کارهای چندعاملی را با حلقه‌های بازخورد هماهنگ کنید |
| 7 | یک برنامهٔ نهایی شبیه محصول واقعی را بررسی کنید - Zava Creative Writer |
| 8 | چارچوب‌های ارزیابی را با مجموعه‌داده‌های طلایی و امتیازدهی LLM-as-judge بسازید |
| 9 | صوت را با Whisper پیاده‌سازی نوشتاری کنید - تبدیل گفتار به متن روی دستگاه با Foundry Local SDK |
| 10 | مدل‌های سفارشی یا Hugging Face را با ONNX Runtime GenAI و Foundry Local کامپایل و اجرا کنید |
| 11 | با الگوی فراخوانی ابزار، مدل‌های محلی را قادر کنید توابع بیرونی را فراخوانی کنند |
| 12 | یک رابط کاربری مبتنی بر مرورگر برای Zava Creative Writer با جریان‌دهی بلادرنگ بسازید |

---

## پیش‌نیازها

| نیازمندی | جزئیات |
|-------------|---------|
| **سخت‌افزار** | نیازمندی‌ها بسته به مدل و ارائه‌دهندهٔ اجرا متفاوت‌اند؛ برای گونهٔ انتخاب‌شده حافظه و فضای دیسک کافی در نظر بگیرید. |
| **سیستم‌عامل** | Windows، macOS روی Apple silicon یا Linux پشتیبانی‌شده. ببینید: [پلتفرم‌های پشتیبانی‌شده](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | نصب از طریق `winget install Microsoft.FoundryLocal` (Windows) یا `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). برای جزئیات نصب، ببینید: [مرجع CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) و [نسخه‌ها](https://github.com/microsoft/Foundry-Local/releases) . |
| **محیط اجرای زبان** | **Python 3.11–3.14**, **.SDK مربوط به NET 10**, یا **Node.js 22+**, بسته به مسیر انتخابی شما |
| **Git** | برای کلون‌کردن این مخزن |

---

## شروع کار

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| زبان | شروع سریع |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## بخش‌های کارگاه

### بخش ۱: شروع کار با Foundry Local

**راهنمای آزمایشگاه:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local چیست و چگونه کار می‌کند
- نصب CLI در Windows و macOS
- مرور مدل‌ها - فهرست‌کردن، دانلود و اجرا
- آشنایی با نام‌های مستعار مدل‌ها و درگاه‌های پویا

---

### بخش ۲: بررسی عمیق Foundry Local SDK

**راهنمای آزمایشگاه:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- چرا برای توسعهٔ برنامه از SDK به‌جای CLI استفاده کنیم
- الگوهای کنونی SDK برای Python، JavaScript و C#
- مدیریت سرویس، مرور کاتالوگ، چرخهٔ عمر مدل (دانلود، بارگذاری، تخلیه)
- الگوهای شروع سریع: Python `initialize()`، JavaScript `create()`، C# `CreateAsync()`
- فرادادهٔ مدل، نام‌های مستعار و انتخاب گونهٔ وابسته به سخت‌افزار

---

### بخش ۳: SDKها و APIها

**راهنمای آزمایشگاه:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- اتصال به Foundry Local از Python، JavaScript و C#
- استفاده از Foundry Local SDK برای مدیریت برنامه‌ای سرویس
- جریان‌دهی تکمیل‌های گفتگو از طریق API سازگار با OpenAI
- مرجع متدهای SDK برای هر زبان

**نمونه‌کدها:**

| زبان | فایل | توضیحات |
|----------|------|-------------|
| Python | `python/foundry-local.py` | گفتگوی پایه با جریان‌دهی |
| C# | `csharp/BasicChat.cs` | گفتگوی جریانی با .NET |
| JavaScript | `javascript/foundry-local.mjs` | گفتگوی جریانی با Node.js |

---

### بخش ۴: تولید افزوده‌شده با بازیابی (RAG)

**راهنمای آزمایشگاه:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG چیست و چرا اهمیت دارد
- ساخت پایگاه دانش درون‌حافظه‌ای
- بازیابی بر اساس هم‌پوشانی کلیدواژه‌ها همراه با امتیازدهی
- ساخت اعلان‌های سیستمی مستند به منابع
- اجرای یک خط لولهٔ کامل RAG روی دستگاه

**نمونه‌کدها:**

| زبان | فایل |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### بخش ۵: ساخت عامل‌های هوش مصنوعی

**راهنمای آزمایشگاه:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- عامل هوش مصنوعی چیست (در مقایسه با فراخوانی خام LLM)
- الگوی `ChatAgent` و Microsoft Agent Framework
- دستورالعمل‌های سیستمی، شخصیت‌ها و گفتگوهای چندنوبتی
- خروجی ساختاریافته (JSON) از عامل‌ها

**نمونه‌کدها:**

| زبان | فایل | توضیحات |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | عامل تکی با Agent Framework |
| C# | `csharp/SingleAgent.cs` | عامل تکی (الگوی ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | عامل تکی (الگوی ChatAgent) |

---

### بخش ۶: گردش‌کارهای چندعاملی

**راهنمای آزمایشگاه:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- خط لولهٔ چندعاملی: پژوهشگر → نویسنده → ویراستار
- هماهنگ‌سازی ترتیبی و حلقه‌های بازخورد
- پیکربندی مشترک و واگذاری‌های ساختاریافته
- طراحی گردش‌کار چندعاملی خودتان

**نمونه‌کدها:**

| زبان | فایل | توضیحات |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | خط لولهٔ سه‌عاملی |
| C# | `csharp/MultiAgent.cs` | خط لولهٔ سه‌عاملی |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | خط لولهٔ سه‌عاملی |

---

### بخش ۷: Zava Creative Writer - برنامهٔ نهایی

**راهنمای آزمایشگاه:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- برنامه‌ای چندعاملی با ۴ عامل تخصصی، در قالبی شبیه محصول واقعی
- خط لولهٔ ترتیبی با حلقه‌های بازخورد هدایت‌شده به‌وسیلهٔ ارزیاب
- خروجی جریانی، جست‌وجوی کاتالوگ محصولات و واگذاری‌های JSON ساختاریافته
- پیاده‌سازی کامل با Python (FastAPI)، JavaScript (رابط خط فرمان Node.js)و C# (کنسول .NET)

**نمونه‌کدها:**

| زبان | پوشه | توضیحات |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | سرویس وب FastAPI با هماهنگ‌کننده |
| JavaScript | `zava-creative-writer-local/src/javascript/` | برنامهٔ خط فرمان Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | برنامهٔ کنسولی .NET 10 |

---

### بخش ۸: توسعهٔ مبتنی بر ارزیابی

**راهنمای آزمایشگاه:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- چارچوبی نظام‌مند برای ارزیابی عامل‌های هوش مصنوعی با استفاده از مجموعه‌داده‌های طلایی بسازید
- بررسی‌های مبتنی بر قواعد (طول، پوشش کلیدواژه‌ها، اصطلاحات ممنوع) + امتیازدهی LLM-as-judge
- مقایسهٔ کنارهمِ گونه‌های مختلف اعلان، همراه با کارنامه‌های امتیازدهی تجمیعی
- الگوی عامل Zava Editor از بخش ۷ را به مجموعه‌آزمایشی آفلاین گسترش می‌دهد
- مسیرهای Python، JavaScript و C# مختلف

**نمونه‌کدها:**

| زبان | فایل | توضیحات |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | چارچوب ارزیابی |
| C# | `csharp/AgentEvaluation.cs` | چارچوب ارزیابی |
| JavaScript | `javascript/foundry-local-eval.mjs` | چارچوب ارزیابی |

---

### بخش ۹: پیاده‌سازی نوشتاری صدا با Whisper

**راهنمای آزمایشگاه:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- تبدیل گفتار به متن با استفاده از OpenAI Whisper که به‌صورت محلی اجرا می‌شود
- پردازش صوت با اولویت حریم خصوصی - صوت هرگز از دستگاه شما خارج نمی‌شود
- مسیرهای Python، JavaScript و C# مختلف؛ نمونهٔ JavaScript از یک `AudioSession`
- شامل فایل‌های صوتی نمونه با حال‌وهوای Zava برای تمرین عملی

**نمونه‌کدها:**

| زبان | فایل | توضیحات |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | پیاده‌سازی نوشتاری گفتار با Whisper |
| C# | `csharp/WhisperTranscription.cs` | رونویسی صوتی Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | رونویسی صوتی Whisper |

> **نکته:** نمونه‌ها از SDK مربوط به Foundry Local برای دانلود و بارگذاری یک مدل Whisper استفاده می‌کنند و سپس رونویسی را با نشست‌ها یا کلاینت‌های صوتی بومی انجام می‌دهند. برای دیدن نام‌های مستعار موجود Whisper، فهرست مدل‌ها را بررسی کنید. دانلود مدل به دسترسی اینترنت نیاز دارد؛ استنتاج به‌صورت محلی اجرا می‌شود.

---

### بخش ۱۰: استفاده از مدل‌های سفارشی یا Hugging Face

**راهنمای آزمایشگاه:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- کامپایل مدل‌های Hugging Face به قالب ONNX بهینه‌شده با استفاده از model builder مربوط به ONNX Runtime GenAI
- کامپایل ویژهٔ سخت‌افزار (CPU، NVIDIA GPU، DirectML، WebGPU) و کوانتیزه‌سازی (int4، fp16، bf16)
- ایجاد فایل‌های پیکربندی قالب گفت‌وگو برای Foundry Local
- افزودن مدل‌های کامپایل‌شده به حافظهٔ پنهان Foundry Local
- اجرای مدل‌های سفارشی از طریق CLI، REST API و OpenAI SDK
- نمونهٔ مرجع: کامپایل Qwen/Qwen3-0.6B به‌صورت سرتاسری

---

### بخش ۱۱: فراخوانی ابزار با مدل‌های محلی

**راهنمای آزمایشگاه:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- مدل‌های محلی را قادر کنید توابع خارجی را فراخوانی کنند (ابزار/فراخوانی تابع)
- تعریف شِمای ابزار با استفاده از قالب فراخوانی تابع OpenAI
- مدیریت جریان گفت‌وگوی چندمرحله‌ایِ فراخوانی ابزار
- اجرای فراخوانی‌های ابزار به‌صورت محلی و بازگرداندن نتایج به مدل
- پیش از استفاده از فراخوانی ابزار، قابلیت‌های مدل را بررسی کنید
- استفاده از کلاینت‌های سازگار با OpenAI برای فراخوانی ابزار

**نمونه‌های کد:**

| زبان | فایل | توضیحات |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | فراخوانی ابزار برای آب‌وهوا/ابزارهای جمعیت |
| C# | `csharp/ToolCalling.cs` | فراخوانی ابزار با .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | فراخوانی ابزار با کلاینت OpenAI |

---

### بخش ۱۲: ساخت رابط کاربری وب برای Zava Creative Writer

**راهنمای آزمایشگاه:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- افزودن یک رابط کاربری مبتنی بر مرورگر به Zava Creative Writer
- ارائهٔ رابط کاربری مشترک از Python (FastAPI)، JavaScript (Node.js HTTP)، و C# (ASP.NET Core)
- دریافت جریان NDJSON در مرورگر با Fetch API و ReadableStream
- نشان‌های وضعیت زندهٔ عامل و پخش بی‌درنگ متن مقاله

**کد (رابط کاربری مشترک):**

| فایل | توضیحات |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | چیدمان صفحه |
| `zava-creative-writer-local/ui/style.css` | استایل‌دهی |
| `zava-creative-writer-local/ui/app.js` | منطق خواندن جریان و به‌روزرسانی DOM |

**افزوده‌های سمت سرور:**

| زبان | فایل | توضیحات |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | به‌روزرسانی‌شده برای ارائهٔ رابط کاربری ایستا |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | سرور HTTP جدیدی که ارکستراتور را دربر می‌گیرد |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | پروژهٔ جدید Minimal API در ASP.NET Core |

---

### بخش ۱۳: پایان کارگاه

**راهنمای آزمایشگاه:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- مروری بر همهٔ چیزهایی که در طول ۱۲ بخش ساخته‌اید
- ایده‌های بیشتر برای گسترش برنامه‌های شما
- پیوندهایی به منابع و مستندات

---

## ساختار پروژه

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

## منابع

| منبع | پیوند |
|----------|------|
| وب‌سایت Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| فهرست مدل‌ها | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| مخزن GitHub مربوط به Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| راهنمای شروع به کار | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| مرجع SDK مربوط به Foundry Local | [Microsoft Learn - مرجع SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| چارچوب عامل Microsoft | [Microsoft Learn - چارچوب عامل](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## مجوز

این پروژه تحت مجوز زیر منتشر شده است: [مجوز MIT](../../LICENSE).

---

**از ساختن لذت ببرید! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->