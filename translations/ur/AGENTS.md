# کوڈنگ ایجنٹ کے لیے ہدایات

یہ فائل AI کوڈنگ ایجنٹس کے لیے سیاق و سباق فراہم کرتی ہے (GitHub Copilot، Copilot Workspace، Codex وغیرہ) جو اس ریپوزٹری میں کام کر رہے ہیں۔

## پروجیکٹ کا جائزہ

یہ **عملی ورکشاپ** ہے جس میں AI ایپلی کیشنز بنائی جاتی ہیں، باستخدام [Foundry Local](https://foundrylocal.ai) — ایک ہلکا پھلکا رن ٹائم جو مکمل طور پر ڈیوائس پر OpenAI سے مطابقت رکھنے والے API کے ذریعے زبان کے ماڈلز ڈاؤن لوڈ، منظم اور فراہم کرتا ہے۔ ورکشاپ میں مرحلہ وار لیب گائیڈز اور Python، JavaScript اور C میں چلانے کے قابل کوڈ نمونے شامل ہیں۔#.

## ریپوزٹری کی ساخت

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

## زبان اور فریم ورک کی تفصیلات

### Python
- **مقام:** `python/`, `zava-creative-writer-local/src/api/`
- **انحصار:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **اہم پیکیجز:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **ورکشاپ میں معاون ورژن کی حد:** Python 3.11–3.14 (Agent Framework کنیکٹر کی ضرورت)
- **چلانے کا طریقہ:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **مقام:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **انحصار:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **اہم پیکیجز:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** دونوں JavaScript مینی فیسٹس میں یہ ورژن مقرر ہے `foundry-local-sdk` 2.5.0.
- **ماڈیول سسٹم:** ES ماڈیولز (`.mjs` فائلیں، `"type": "module"`)
- **کم از کم ورژن:** Node.js 22+
- **چلانے کا طریقہ:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **مقام:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **پروجیکٹ فائلیں:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **اہم پیکیجز:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **ہدف:** .NET 10.0 (مشروط TFM: `net10.0-windows10.0.26100` Windows پر، `net10.0` دیگر جگہوں پر)
- **چلانے کا طریقہ:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## کوڈنگ کے ضوابط

### عمومی
- کوڈ کے تمام نمونے **ایک ہی فائل میں مکمل مثالیں** ہیں — ان میں مشترکہ یوٹیلٹی لائبریریاں یا تجریدات نہیں ہیں۔
- ہر نمونہ اپنے انحصار انسٹال کرنے کے بعد الگ سے چلتا ہے۔
- API کیز واضح طور پر فرضی پلیس ہولڈرز ہیں، مثلاً `"foundry-local"` یا `"not-required"`.
- رن ٹائم پر متحرک مقامی سروس کا URL دریافت کریں (`manager.urls[0]` Python اور JavaScript میں)، پھر اس کے ساتھ شامل کریں `/v1` OpenAI کلائنٹ کے لیے۔
- Foundry Local SDK سروس کے آغاز اور اینڈ پوائنٹ کی دریافت کو سنبھالتا ہے؛ ہارڈ کوڈ کردہ پورٹس کے بجائے SDK کے طریقوں کو ترجیح دیں۔

### Python
- استعمال کریں `openai` SDK کے ساتھ `OpenAI(base_url=..., api_key="not-required")`.
- ابتدا کریں `FoundryLocalManager` کے ساتھ `Configuration` سے `foundry_local_sdk`، پھر استعمال کریں `FoundryLocalManager.instance` SDK کے زیرِ انتظام لائف سائیکل کے لیے۔
- اسٹریمنگ: اس پر تکرار کریں `stream` آبجیکٹ جس میں `for chunk in stream:`.
- نمونہ فائلوں میں قسم کی تشریحات نہیں ہیں (تاکہ ورکشاپ کے سیکھنے والوں کے لیے نمونے مختصر رہیں).

### JavaScript
- ES ماڈیول نحو: `import ... from "..."`.
- مینیجر بنائیں `FoundryLocalManager.create({ appName })`، پھر اس کے ذریعے ماڈل حاصل اور لوڈ کریں `manager.catalog`.
- مقامی چیٹ کے لیے استعمال کریں `ChatSession`, `Request` اور `Item`؛ اس کے ذریعے استعمال کریں `processStreamingRequest()` کے ساتھ `for await` اور سیشن اور مینیجر کو بند کریں۔
- Whisper نمونہ استعمال کرتا ہے `AudioSession` اور `Item.audioFromUri()`؛ واپس کیے گئے متن کا معائنہ کریں `speechResult` متن۔
- OpenAI سے مطابقت رکھنے والے HTTP نمونوں کے لیے، ویب سروس شروع کریں اور استعمال کریں `OpenAI` سے `"openai"` دریافت کردہ URL کے ساتھ۔
- ٹاپ لیول `await` ہر جگہ استعمال ہوتا ہے۔

### C#
- Nullable فعال ہے، implicit usings، .NET 10۔
- استعمال کریں `FoundryLocalManager.CreateAsync()` اور `manager.StartWebServiceAsync()` SDK کے زیرِ انتظام لائف سائیکل کے لیے۔
- اسٹریمنگ: `CompleteChatStreaming()` کے ساتھ `foreach (var update in completionUpdates)`.
- مرکزی `csharp/Program.cs` ایک CLI روٹر ہے جو جامد طریقوں کو بھیجتا ہے `RunAsync()` طریقے۔

### ٹول کالنگ
- ٹول کالنگ کی معاونت ماڈل اور اس کی قسم کے لحاظ سے مختلف ہوتی ہے؛ موجودہ کیٹلاگ میٹا ڈیٹا دیکھیں۔
- ٹول اسکیمے OpenAI فنکشن کالنگ کے JSON فارمیٹ کے مطابق ہیں (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- گفتگو میں متعدد باریوں کا انداز استعمال ہوتا ہے: صارف → اسسٹنٹ (tool_calls) → ٹول (نتائج) → اسسٹنٹ (حتمی جواب).
- ٹول کے نتیجے والے پیغامات میں `tool_call_id` کو ماڈل کی ٹول کال سے آنے والے `id` سے مطابقت رکھنا چاہیے۔
- نمونوں میں OpenAI سے مطابقت رکھنے والے کلائنٹس استعمال ہوتے ہیں؛ C# ٹولز کی تعریف کرتا ہے `ChatTool.CreateFunctionTool()`.

### مقامی SDK کلائنٹس
- JavaScript SDK 2.5.0 مقامی طور پر معاونت کرتا ہے `ChatSession` اور `AudioSession`۔ اس کے پرانے براہِ راست `ChatClient` اور `AudioClient` متروک ہیں؛ `completeStreamingChat()` ایک async iterable واپس کرتا ہے۔
- JavaScript کا ٹول کالنگ نمونہ OpenAI سے مطابقت رکھنے والا HTTP استعمال کرتا رہتا ہے کیونکہ براہِ راست `ChatClient` پیغام کی توثیق null مواد والے اسسٹنٹ ٹول کالز کو مسترد کرتی ہے۔
- مقامی APIs، SDK کے ورژن کے لحاظ سے مختلف ہوتے ہیں؛ انسٹال کردہ پیکیج کے لیے [موجودہ SDK حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) میں دی گئی مثالیں استعمال کریں۔

### استدلالی ماڈلز
- استدلال کے نشانات ماڈل کے لحاظ سے مخصوص ہیں۔ انہیں پارس کرنے سے پہلے منتخب ماڈل کی دستاویزات دیکھیں۔

## لیب گائیڈز

لیب فائلیں `labs/` میں Markdown کی صورت میں ہیں۔ ان کی ساخت یکساں ہے:
- لوگو والی ہیڈر تصویر
- عنوان اور مقصد کا نمایاں باکس
- جائزہ، سیکھنے کے مقاصد، پیشگی تقاضے
- خاکہ جات کے ساتھ تصورات کی وضاحت والے حصے
- کوڈ بلاکس اور متوقع آؤٹ پٹ کے ساتھ نمبر وار مشقیں
- خلاصے کی جدول، اہم نکات، مزید مطالعہ
- اگلے حصے کے لیے نیویگیشن لنک

لیب کے مواد میں ترمیم کرتے وقت:
- موجودہ Markdown فارمیٹنگ کے انداز اور حصوں کی درجہ بندی برقرار رکھیں۔
- کوڈ بلاکس میں زبان کی وضاحت لازمی کریں (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- جہاں شیل کمانڈز کے لیے آپریٹنگ سسٹم اہم ہو، وہاں bash اور PowerShell دونوں صورتیں فراہم کریں۔
- استعمال کریں `> **Note:**`, `> **Tip:**`، اور `> **Troubleshooting:**` نمایاں باکس کے انداز۔
- جدولیں `| Header | Header |` پائپ فارمیٹ استعمال کرتی ہیں۔

## بلڈ اور ٹیسٹ کمانڈز

| عمل | کمانڈ |
|--------|---------|
| **Python کے نمونے** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS کے نمونے** | `cd javascript && npm install && node <script>.mjs` |
| **C# کے نمونے** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (ویب)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (ویب)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **خاکے بنائیں** | `npx mmdc -i <input>.mmd -o <output>.svg` (کے لیے روٹ درکار ہے `npm install`) |

## بیرونی انحصار

- **Foundry Local CLI** CLI مشقوں کے لیے استعمال ہوتا ہے (`winget install Microsoft.FoundryLocal` یا `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK کی اختیاری **Foundry Local ویب سروس** متحرک پورٹ پر OpenAI سے مطابقت رکھنے والا REST API فراہم کرتی ہے۔
- کسی بھی نمونے کو چلانے کے لیے کلاؤڈ سروسز، API کیز یا Azure سبسکرپشنز درکار نہیں ہیں۔
- حصہ 10 (حسبِ ضرورت ماڈلز) کے لیے اضافی طور پر درکار ہے `onnxruntime-genai` اور Hugging Face سے ماڈل کے وزن ڈاؤن لوڈ کرتا ہے۔

## وہ فائلیں جنہیں کمیٹ نہیں کرنا چاہیے

یہ `.gitignore` خارج رکھنا چاہیے (اور زیادہ تر کے لیے ایسا کرتا ہے):
- `.venv/` — Python ورچوئل ماحول
- `node_modules/` — npm انحصار
- `models/` — مرتب شدہ ONNX ماڈل آؤٹ پٹ (بڑی بائنری فائلیں، جو حصہ 10 میں تیار کی جاتی ہیں)
- `cache_dir/` — Hugging Face ماڈل ڈاؤن لوڈ کیش
- `.olive-cache/` — Microsoft Olive کی ورکنگ ڈائریکٹری
- `samples/audio/*.wav` — تیار کردہ آڈیو نمونے (دوبارہ بنائے جاتے ہیں بذریعہ `python samples/audio/generate_samples.py`)
- Python کے معیاری بلڈ آرٹیفیکٹس (`__pycache__/`, `*.egg-info/`, `dist/`، وغیرہ۔)

## لائسنس

MIT — دیکھیے `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->