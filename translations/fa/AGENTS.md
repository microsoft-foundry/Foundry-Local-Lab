# دستورالعمل‌های عامل کدنویسی

این فایل برای عامل‌های هوش مصنوعیِ کدنویسی زمینه فراهم می‌کند (مانند GitHub Copilot، Copilot Workspace، Codex و غیره) که در این مخزن کار می‌کنند.

## مروری بر پروژه

این یک **کارگاه عملی** برای ساخت برنامه‌های هوش مصنوعی با [Foundry Local](https://foundrylocal.ai) است—یک محیط اجرایی سبک که مدل‌های زبانی را کاملاً روی دستگاه دانلود، مدیریت و از طریق یک API سازگار با OpenAI ارائه می‌کند. این کارگاه شامل راهنماهای آزمایشگاهی گام‌به‌گام و نمونه‌کدهای قابل اجرا با Python، JavaScript و C#.

## ساختار مخزن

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

## جزئیات زبان‌ها و چارچوب‌ها

### Python
- **مکان:** `python/`, `zava-creative-writer-local/src/api/`
- **وابستگی‌ها:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **بسته‌های کلیدی:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **محدوده نسخه‌های پشتیبانی‌شده در کارگاه:** Python 3.11 تا 3.14 (نیازمندی اتصال‌دهنده Agent Framework)
- **اجرا:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **مکان:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **وابستگی‌ها:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **بسته‌های کلیدی:** `foundry-local-sdk`, `openai`
- **SDK مربوط به Foundry Local:** هر دو فایل مانیفست JavaScript نسخه `foundry-local-sdk` 2.5.0.
- **سیستم ماژول:** ماژول‌های ES (`.mjs` فایل‌ها، `"type": "module"`)
- **حداقل نسخه:** Node.js 22+
- **اجرا:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **مکان:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **فایل‌های پروژه:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **بسته‌های کلیدی:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **هدف:** .NET 10.0 (TFM شرطی: `net10.0-windows10.0.26100` در Windows، `net10.0` و در جاهای دیگر)
- **اجرا:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## قراردادهای کدنویسی

### کلیات
- همه نمونه‌های کد، **نمونه‌های مستقل و تک‌فایلی** هستند؛ هیچ کتابخانهٔ کمکی یا انتزاع مشترکی ندارند.
- هر نمونه پس از نصب وابستگی‌های خودش، مستقل اجرا می‌شود.
- کلیدهای API به‌وضوح مقدارهای جایگزین ساختگی هستند، مانند `"foundry-local"` یا `"not-required"`.
- نشانی پویای سرویس محلی را هنگام اجرا پیدا کنید (`manager.urls[0]` در Python و JavaScript)و سپس اضافه کنید `/v1` برای کلاینت OpenAI.
- SDK مربوط به Foundry Local راه‌اندازی سرویس و پیدا کردن نقطه پایانی را مدیریت می‌کند؛ الگوهای SDK را به پورت‌های ثابت ترجیح دهید.

### Python
- از `openai` SDK با `OpenAI(base_url=..., api_key="not-required")`.
- مقداردهی اولیه کنید `FoundryLocalManager` با `Configuration` از `foundry_local_sdk`، سپس برای چرخهٔ عمر مدیریت‌شده توسط SDK از `FoundryLocalManager.instance` استفاده کنید.
- برای جریان‌سازی: روی شیء `stream` تکرار کنید که دارای `for chunk in stream:`.
- در فایل‌های نمونه هیچ حاشیه‌نویسی نوعی وجود ندارد (تا نمونه‌ها برای شرکت‌کنندگان کارگاه مختصر بمانند).

### JavaScript
- نحو ماژول ES: `import ... from "..."`.
- مدیر را با `FoundryLocalManager.create({ appName })`ایجاد کنید، سپس از طریق `manager.catalog`.
- برای گفت‌وگوی بومی، از `ChatSession`, `Request` و `Item`استفاده کنید؛ `processStreamingRequest()` را با `for await` مصرف کنید و نشست و مدیر را آزاد کنید.
- نمونهٔ Whisper از `AudioSession` و `Item.audioFromUri()`استفاده می‌کند؛ شیء بازگشتی `speechResult` متن را بررسی کنید.
- برای نمونه‌های HTTP سازگار با OpenAI، سرویس وب را راه‌اندازی و از `OpenAI` از `"openai"` با نشانی کشف‌شده استفاده کنید.
- سطح بالا `await` در سراسر پروژه استفاده شده است.

### C#
- Nullable فعال است، usingهای ضمنی فعال هستند و نسخهٔ .NET 10 به‌کار می‌رود.
- از `FoundryLocalManager.CreateAsync()` و `manager.StartWebServiceAsync()` برای چرخهٔ عمر مدیریت‌شده توسط SDK استفاده کنید.
- جریان‌سازی: `CompleteChatStreaming()` با `foreach (var update in completionUpdates)`.
- تابع اصلی `csharp/Program.cs` یک مسیریاب CLI است که درخواست‌ها را به متدهای ایستای `RunAsync()` ارسال می‌کند.

### فراخوانی ابزار
- پشتیبانی از فراخوانی ابزار بسته به مدل و گونهٔ آن متفاوت است؛ فرادادهٔ فهرست فعلی را بررسی کنید.
- طرح‌واره‌های ابزار از قالب JSON فراخوانی تابع OpenAI پیروی می‌کنند (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- گفت‌وگو از الگویی چندمرحله‌ای پیروی می‌کند: کاربر ← دستیار (tool_calls) ← ابزار (نتایج) ← دستیار (پاسخ نهایی).
- مقدار `tool_call_id` در پیام‌های نتیجهٔ ابزار باید با مقدار `id` از فراخوانی ابزار مدل مطابقت داشته باشد.
- نمونه‌ها از کلاینت‌های سازگار با OpenAI استفاده می‌کنند؛ در C# ابزارها با `ChatTool.CreateFunctionTool()`.

### کلاینت‌های SDK بومی
- نسخهٔ 2.5.0 از SDK جاوااسکریپت از `ChatSession` بومی و `AudioSession`پشتیبانی می‌کند. مستقیمِ قدیمی آن، `ChatClient` و `AudioClient` منسوخ شده‌اند؛ `completeStreamingChat()` یک iterable ناهمگام برمی‌گرداند.
- نمونهٔ فراخوانی ابزار JavaScript همچنان از HTTP سازگار با OpenAI استفاده می‌کند، زیرا مستقیم `ChatClient` اعتبارسنجی پیام، فراخوانی ابزار دستیار با محتوای null را رد می‌کند.
- APIهای بومی بسته به نسخهٔ SDK متفاوت‌اند؛ از نمونه‌های موجود در [مرجع فعلی SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) برای بستهٔ نصب‌شده استفاده کنید.

### مدل‌های استدلالی
- نشانگرهای استدلال مختص هر مدل هستند. پیش از تجزیهٔ آن‌ها، مستندات مدل انتخاب‌شده را بررسی کنید.

## راهنماهای آزمایشگاهی

فایل‌های آزمایشگاه در `labs/` به‌صورت Markdown هستند و ساختار یکسانی دارند:
- تصویر سربرگ لوگو
- عنوان و کادر برجستهٔ هدف
- مرور کلی، اهداف یادگیری، پیش‌نیازها
- بخش‌های توضیح مفاهیم همراه با نمودار
- تمرین‌های شماره‌گذاری‌شده با بلوک‌های کد و خروجی مورد انتظار
- جدول خلاصه، نکات کلیدی، مطالعهٔ بیشتر
- پیوند پیمایش به بخش بعدی

هنگام ویرایش محتوای آزمایشگاه:
- قالب‌بندی Markdown و سلسله‌مراتب بخش‌های موجود را حفظ کنید.
- برای بلوک‌های کد، زبان را مشخص کنید (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- برای دستورهای پوسته، هرجا سیستم‌عامل اهمیت دارد، گونه‌های bash و PowerShell را هر دو ارائه دهید.
- از سبک‌های کادر برجستهٔ `> **Note:**`, `> **Tip:**`و `> **Troubleshooting:**` استفاده کنید.
- جدول‌ها از قالب `| Header | Header |` لوله‌ای استفاده می‌کنند.

## دستورهای ساخت و آزمون

| عملیات | دستور |
|--------|---------|
| **نمونه‌های Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **نمونه‌های JS** | `cd javascript && npm install && node <script>.mjs` |
| **نمونه‌های C# نمونه‌ها** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (وب)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (وب)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **رابط خط فرمان Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **تولید نمودارها** | `npx mmdc -i <input>.mmd -o <output>.svg` (به root نیاز دارد `npm install`) |

## وابستگی‌های خارجی

- **رابط خط فرمان Foundry Local** برای تمرین‌های CLI استفاده می‌شود (`winget install Microsoft.FoundryLocal` یا `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- اختیاریِ SDK **سرویس وب Foundry Local** یک REST API سازگار با OpenAI را روی پورتی پویا ارائه می‌دهد.
- برای اجرای هیچ‌یک از نمونه‌ها به سرویس ابری، کلید API یا اشتراک Azure نیازی نیست.
- بخش ۱۰ (مدل‌های سفارشی) علاوه بر این به `onnxruntime-genai` نیاز دارد و وزن‌های مدل را از Hugging Face دانلود می‌کند.

## فایل‌هایی که نباید ثبت شوند

فایل `.gitignore` باید موارد زیر را نادیده بگیرد (و این کار را برای بیشتر موارد انجام می‌دهد):
- `.venv/` — محیط‌های مجازی Python
- `node_modules/` — وابستگی‌های npm
- `models/` — خروجی کامپایل‌شدهٔ مدل ONNX (فایل‌های دودویی حجیم که در بخش ۱۰ تولید می‌شوند)
- `cache_dir/` — حافظهٔ نهان دانلود مدل Hugging Face
- `.olive-cache/` — پوشهٔ کاری Microsoft Olive
- `samples/audio/*.wav` — نمونه‌های صوتی تولیدشده (که با استفاده از `python samples/audio/generate_samples.py`)
- مصنوعات ساخت استاندارد Python (`__pycache__/`, `*.egg-info/`, `dist/`و غیره، دوباره تولید می‌شوند.)

## مجوز

MIT — برای جزئیات، مراجعه کنید به `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->