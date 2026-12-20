<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local ورکشاپ — ڈیوائس پر AI ایپس بنائیں

اپنی مشین پر لینگویج ماڈلز چلانے اور ذہین ایپلیکیشنز بنانے کی عملی ورکشاپ، [Foundry Local](https://foundrylocal.ai) اور [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local کیا ہے?** Foundry Local ایک ہلکا پھلکا رن ٹائم ہے جو آپ کو اپنے ہارڈویئر پر ہی لینگویج ماڈلز ڈاؤن لوڈ، منظم اور فراہم کرنے دیتا ہے۔ یہ **OpenAI سے مطابقت رکھنے والا API** فراہم کرتا ہے، اس لیے OpenAI سے رابطہ کرنے والا کوئی بھی ٹول یا SDK اس سے منسلک ہو سکتا ہے—کلاؤڈ اکاؤنٹ کی ضرورت نہیں۔

### 🌐 متعدد زبانوں کی معاونت

#### GitHub Action کے ذریعے معاونت یافتہ (خودکار اور ہمیشہ تازہ ترین)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[عربی](../ar/README.md) | [بنگالی](../bn/README.md) | [بلغاری](../bg/README.md) | [برمی (میانمار)](../my/README.md) | [چینی (آسان چینی)](../zh-CN/README.md) | [چینی (روایتی چینی، ہانگ کانگ)](../zh-HK/README.md) | [چینی (روایتی چینی، مکاؤ)](../zh-MO/README.md) | [چینی (روایتی چینی، تائیوان)](../zh-TW/README.md) | [کروشیائی](../hr/README.md) | [چیک](../cs/README.md) | [ڈینش](../da/README.md) | [ڈچ](../nl/README.md) | [اسٹونین](../et/README.md) | [فِنش](../fi/README.md) | [فرانسیسی](../fr/README.md) | [جرمن](../de/README.md) | [یونانی](../el/README.md) | [عبرانی](../he/README.md) | [ہندی](../hi/README.md) | [ہنگیرین](../hu/README.md) | [انڈونیشیائی](../id/README.md) | [اطالوی](../it/README.md) | [جاپانی](../ja/README.md) | [کنڑ](../kn/README.md) | [خمیر](../km/README.md) | [کوریائی](../ko/README.md) | [لتھووینیائی](../lt/README.md) | [ملائی](../ms/README.md) | [ملیالم](../ml/README.md) | [مراٹھی](../mr/README.md) | [نیپالی](../ne/README.md) | [نائجیرین پِڈجن](../pcm/README.md) | [نارویجین](../no/README.md) | [فارسی (فارسی)](../fa/README.md) | [پولش](../pl/README.md) | [پرتگالی (برازیل)](../pt-BR/README.md) | [پرتگالی (پرتگال)](../pt-PT/README.md) | [پنجابی (گرمکھی)](../pa/README.md) | [رومانیائی](../ro/README.md) | [روسی](../ru/README.md) | [سربیائی (سیریلک)](../sr/README.md) | [سلوواک](../sk/README.md) | [سلووینیائی](../sl/README.md) | [ہسپانوی](../es/README.md) | [سواحلی](../sw/README.md) | [سویڈش](../sv/README.md) | [تاگالوگ (فلپائنی)](../tl/README.md) | [تمل](../ta/README.md) | [تیلگو](../te/README.md) | [تھائی](../th/README.md) | [ترکی](../tr/README.md) | [یوکرینی](../uk/README.md) | [اردو](./README.md) | [ویتنامی](../vi/README.md)

> **مقامی طور پر کلون کرنا پسند ہے؟?**
>
> اس ریپوزٹری میں 50 سے زیادہ زبانوں کے تراجم شامل ہیں، جس سے ڈاؤن لوڈ کا حجم نمایاں طور پر بڑھ جاتا ہے۔ تراجم کے بغیر کلون کرنے کے لیے sparse checkout استعمال کریں:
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
> اس طرح آپ کو کورس مکمل کرنے کے لیے درکار تمام چیزیں بہت تیز ڈاؤن لوڈ کے ساتھ مل جائیں گی۔
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## سیکھنے کے مقاصد

اس ورکشاپ کے اختتام تک آپ یہ کر سکیں گے:

| # | مقصد |
|---|-----------|
| 1 | Foundry Local انسٹال کرنا اور CLI کے ذریعے ماڈلز کا انتظام کرنا |
| 2 | پروگرام کے ذریعے ماڈلز کے انتظام کے لیے Foundry Local SDK API پر عبور حاصل کرنا |
| 3 | Python، JavaScript، اور C کے ذریعے مقامی انفرنس سرور سے منسلک ہونا# SDKs |
| 4 | ریٹریول-آگمینٹڈ جنریشن (RAG) پائپ لائن بنانا جو جوابات کی بنیاد آپ کے اپنے ڈیٹا پر رکھے |
| 5 | مستقل ہدایات اور شخصیات کے ساتھ AI ایجنٹس بنانا |
| 6 | فیڈبیک لوپس کے ساتھ متعدد ایجنٹس کے ورک فلو کو مربوط کرنا |
| 7 | پروڈکشن کے لیے تیار کیپ اسٹون ایپ—Zava Creative Writer—دریافت کرنا |
| 8 | گولڈن ڈیٹاسیٹس اور LLM-as-judge اسکورنگ کے ساتھ تشخیصی فریم ورک بنانا |
| 9 | Whisper کے ذریعے آڈیو نقل کرنا—Foundry Local SDK کے ساتھ ڈیوائس پر اسپیچ ٹو ٹیکسٹ |
| 10 | ONNX Runtime GenAI اور Foundry Local کے ساتھ حسبِ ضرورت یا Hugging Face ماڈلز کمپائل اور چلانا |
| 11 | ٹول کالنگ پیٹرن کے ذریعے مقامی ماڈلز کو بیرونی فنکشنز کال کرنے کے قابل بنانا |
| 12 | Zava Creative Writer کے لیے ریئل ٹائم اسٹریمنگ کے ساتھ براؤزر پر مبنی UI بنانا |

---

## ضروریات

| تقاضا | تفصیلات |
|-------------|---------|
| **ہارڈویئر** | ضروریات ماڈل اور ایگزیکیوشن پرووائیڈر کے لحاظ سے مختلف ہوتی ہیں؛ منتخب کردہ ویریئنٹ کے لیے کافی میموری اور ڈسک کی جگہ رکھیں۔ |
| **آپریٹنگ سسٹم** | Windows، Apple silicon والا macOS، یا معاون Linux۔ ملاحظہ کریں [معاون پلیٹ فارمز](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | انسٹال کریں بذریعہ `winget install Microsoft.FoundryLocal` (Windows) یا `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS)ملاحظہ کریں [CLI حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) اور [ریلیزز](https://github.com/microsoft/Foundry-Local/releases) انسٹالیشن کی تفصیلات کے لیے۔ |
| **پروگرامنگ زبان کا رن ٹائم** | **Python 3.11–3.14**, **.NET 10 SDK**, یا **Node.js 22+**, آپ کے منتخب کردہ ٹریک کے مطابق |
| **Git** | اس ریپوزٹری کو کلون کرنے کے لیے |

---

## شروع کریں

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| زبان | فوری آغاز |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## ورکشاپ کے حصے

### حصہ 1: Foundry Local کے ساتھ شروعات

**لیب گائیڈ:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local کیا ہے اور یہ کیسے کام کرتا ہے
- Windows اور macOS پر CLI انسٹال کرنا
- ماڈلز دریافت کرنا—فہرست بنانا، ڈاؤن لوڈ کرنا، چلانا
- ماڈل عرفی ناموں اور متحرک پورٹس کو سمجھنا

---

### حصہ 2: Foundry Local SDK کی تفصیلی رہنمائی

**لیب گائیڈ:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- ایپلیکیشن ڈیولپمنٹ میں CLI کے بجائے SDK کیوں استعمال کریں
- Python، JavaScript، اور C کے لیے موجودہ SDK پیٹرنز#
- سروس مینجمنٹ، کیٹلاگ براؤزنگ، ماڈل لائف سائیکل (ڈاؤن لوڈ، لوڈ، اَن لوڈ)
- فوری آغاز کے پیٹرنز: Python `initialize()`، JavaScript `create()`، C# `CreateAsync()`
- ماڈل میٹاڈیٹا، عرفی نام، اور ہارڈویئر پر منحصر ویریئنٹ کا انتخاب

---

### حصہ 3: SDKs اور APIs

**لیب گائیڈ:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Python، JavaScript، اور C سے Foundry Local سے منسلک ہونا#
- پروگرام کے ذریعے سروس کا انتظام کرنے کے لیے Foundry Local SDK استعمال کرنا
- OpenAI سے مطابقت رکھنے والے API کے ذریعے چیٹ تکمیلات کی اسٹریمنگ
- ہر زبان کے لیے SDK طریقوں کا حوالہ

**کوڈ کے نمونے:**

| زبان | فائل | تفصیل |
|----------|------|-------------|
| Python | `python/foundry-local.py` | بنیادی اسٹریمنگ چیٹ |
| C# | `csharp/BasicChat.cs` | .NET کے ساتھ اسٹریمنگ چیٹ |
| JavaScript | `javascript/foundry-local.mjs` | Node.js کے ساتھ اسٹریمنگ چیٹ |

---

### حصہ 4: ریٹریول-آگمینٹڈ جنریشن (RAG)

**لیب گائیڈ:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG کیا ہے اور یہ کیوں اہم ہے
- میموری میں علمی بنیاد بنانا
- اسکورنگ کے ساتھ کلیدی لفظوں کے اشتراک پر مبنی بازیافت
- مستند بنیادوں والے سسٹم پرامپٹس ترتیب دینا
- ڈیوائس پر مکمل RAG پائپ لائن چلانا

**کوڈ کے نمونے:**

| زبان | فائل |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### حصہ 5: AI ایجنٹس بنانا

**لیب گائیڈ:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- AI ایجنٹ کیا ہے (اور ایک سادہ LLM کال میں کیا فرق ہے)
- یہ `ChatAgent` پیٹرن اور Microsoft Agent Framework
- سسٹم ہدایات، شخصیات، اور متعدد ٹرن پر مشتمل گفتگو
- منظم آؤٹ پٹ (JSON) ایجنٹس سے

**کوڈ کے نمونے:**

| زبان | فائل | تفصیل |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent Framework کے ساتھ واحد ایجنٹ |
| C# | `csharp/SingleAgent.cs` | واحد ایجنٹ (ChatAgent پیٹرن) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | واحد ایجنٹ (ChatAgent پیٹرن) |

---

### حصہ 6: متعدد ایجنٹس کے ورک فلو

**لیب گائیڈ:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- ملٹی ایجنٹ پائپ لائنز: محقق → مصنف → مدیر
- تسلسلی آرکیسٹریشن اور فیڈبیک لوپس
- مشترکہ کنفیگریشن اور منظم حوالگی
- اپنا ملٹی ایجنٹ ورک فلو ڈیزائن کرنا

**کوڈ کے نمونے:**

| زبان | فائل | تفصیل |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | تین ایجنٹس کی پائپ لائن |
| C# | `csharp/MultiAgent.cs` | تین ایجنٹس کی پائپ لائن |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | تین ایجنٹس کی پائپ لائن |

---

### حصہ 7: Zava Creative Writer—کیپ اسٹون ایپلیکیشن

**لیب گائیڈ:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- چار خصوصی ایجنٹس پر مشتمل پروڈکشن طرز کی ملٹی ایجنٹ ایپ
- جائزہ کار کی رہنمائی میں فیڈبیک لوپس کے ساتھ تسلسلی پائپ لائن
- اسٹریمنگ آؤٹ پٹ، پروڈکٹ کیٹلاگ کی تلاش، منظم JSON حوالگیاں
- Python میں مکمل نفاذ (FastAPI)، JavaScript (Node.js CLI)، اور C# (.NET کنسول)

**کوڈ کے نمونے:**

| زبان | ڈائریکٹری | تفصیل |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | آرکیسٹریٹر کے ساتھ FastAPI ویب سروس |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI ایپلیکیشن |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 کنسول ایپلیکیشن |

---

### حصہ 8: جائزے کی رہنمائی میں ڈیولپمنٹ

**لیب گائیڈ:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- گولڈن ڈیٹاسیٹس استعمال کرتے ہوئے AI ایجنٹس کے لیے منظم تشخیصی فریم ورک بنائیں
- قاعدہ پر مبنی جانچیں (لمبائی، کلیدی الفاظ کی کوریج، ممنوعہ اصطلاحات) + LLM-as-judge اسکورنگ
- مجموعی اسکور کارڈز کے ساتھ پرامپٹ ویریئنٹس کا پہلو بہ پہلو موازنہ
- حصہ 7 کے Zava Editor ایجنٹ پیٹرن کو آف لائن ٹیسٹ سوئٹ میں وسعت دیتا ہے
- Python، JavaScript، اور C# ٹریکس

**کوڈ کے نمونے:**

| زبان | فائل | تفصیل |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | تشخیصی فریم ورک |
| C# | `csharp/AgentEvaluation.cs` | تشخیصی فریم ورک |
| JavaScript | `javascript/foundry-local-eval.mjs` | تشخیصی فریم ورک |

---

### حصہ 9: Whisper کے ساتھ آواز کی نقل

**لیب گائیڈ:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- مقامی طور پر چلنے والے OpenAI Whisper کے ذریعے اسپیچ ٹو ٹیکسٹ نقل
- رازداری کو ترجیح دینے والی آڈیو پروسیسنگ—آڈیو کبھی بھی آپ کے آلے سے باہر نہیں جاتی
- Python، JavaScript، اور C# ٹریکس؛ JavaScript کا نمونہ مقامی استعمال کرتا ہے `AudioSession`
- عملی مشق کے لیے Zava تھیم والی نمونہ آڈیو فائلیں شامل ہیں

**کوڈ کے نمونے:**

| زبان | فائل | تفصیل |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper کے ذریعے آواز کی نقل |
| C# | `csharp/WhisperTranscription.cs` | Whisper کی آواز کی نقل نویسی |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper کی آواز کی نقل نویسی |

> **نوٹ:** ان مثالوں میں Foundry Local SDK استعمال کرکے Whisper ماڈل ڈاؤن لوڈ اور لوڈ کیا جاتا ہے، پھر مقامی آڈیو سیشنز یا کلائنٹس کے ذریعے نقل نویسی کی جاتی ہے۔ دستیاب Whisper عرفی ناموں کے لیے کیٹلاگ دیکھیں۔ ماڈلز ڈاؤن لوڈ کرنے کے لیے انٹرنیٹ تک رسائی درکار ہے؛ اندازہ مقامی طور پر چلایا جاتا ہے۔

---

### حصہ 10: حسبِ ضرورت یا Hugging Face ماڈلز استعمال کرنا

**لیب گائیڈ:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ONNX Runtime GenAI ماڈل بلڈر کے ذریعے Hugging Face ماڈلز کو بہتر ONNX فارمیٹ میں مرتب کرنا
- ہارڈویئر کے لحاظ سے مخصوص کمپائلیشن (CPU، NVIDIA GPU، DirectML، WebGPU) اور کوانٹائزیشن (int4، fp16، bf16)
- Foundry Local کے لیے چیٹ ٹیمپلیٹ کی کنفیگریشن فائلیں بنانا
- مرتب کردہ ماڈلز کو Foundry Local کیش میں شامل کرنا
- CLI، REST API، اور OpenAI SDK کے ذریعے حسبِ ضرورت ماڈلز چلانا
- حوالہ جاتی مثال: Qwen کو مرتب کرنا/Qwen3-0.6B کا ابتدا سے آخر تک مکمل عمل

---

### حصہ 11: مقامی ماڈلز کے ساتھ ٹول کالنگ

**لیب گائیڈ:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- مقامی ماڈلز کو بیرونی فنکشنز کال کرنے کے قابل بنائیں (ٹول/فنکشن کالنگ)
- OpenAI فنکشن کالنگ فارمیٹ استعمال کرکے ٹول اسکیمے متعین کریں
- متعدد مراحل پر مشتمل ٹول کالنگ گفتگو کا سلسلہ سنبھالیں
- ٹول کالز کو مقامی طور پر انجام دیں اور نتائج ماڈل کو واپس کریں
- ٹول کالنگ استعمال کرنے سے پہلے ماڈل کی صلاحیتیں جانچیں
- ٹول کالنگ کے لیے OpenAI سے مطابقت رکھنے والے کلائنٹس استعمال کریں

**کوڈ کی مثالیں:**

| زبان | فائل | تفصیل |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | موسم سے متعلق ٹولز کے ساتھ ٹول کالنگ/آبادی کے ٹولز |
| C# | `csharp/ToolCalling.cs` | .NET کے ساتھ ٹول کالنگ |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | OpenAI کلائنٹ کے ساتھ ٹول کالنگ |

---

### حصہ 12: Zava Creative Writer کے لیے ویب UI بنانا

**لیب گائیڈ:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writer میں براؤزر پر مبنی فرنٹ اینڈ شامل کریں
- Python کے ذریعے مشترکہ UI پیش کریں (FastAPI)، JavaScript (Node.js HTTP)، اور C# (ASP.NET Core)
- Fetch API اور ReadableStream کے ذریعے براؤزر میں اسٹریمنگ NDJSON استعمال کریں
- لائیو ایجنٹ اسٹیٹس بیجز اور مضمون کے متن کی حقیقی وقت میں اسٹریمنگ

**کوڈ (مشترکہ UI):**

| فائل | تفصیل |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | صفحے کی ترتیب |
| `zava-creative-writer-local/ui/style.css` | اسٹائلنگ |
| `zava-creative-writer-local/ui/app.js` | اسٹریم ریڈر اور DOM اپ ڈیٹ کرنے کی منطق |

**بیک اینڈ میں اضافے:**

| زبان | فائل | تفصیل |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | جامد UI پیش کرنے کے لیے اپ ڈیٹ کیا گیا |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | آرکیسٹریٹر کو محیط کرنے والا نیا HTTP سرور |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | نیا ASP.NET Core منیمَل API پروجیکٹ |

---

### حصہ 13: ورکشاپ مکمل

**لیب گائیڈ:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- تمام 12 حصوں میں آپ کی تیار کردہ چیزوں کا خلاصہ
- اپنی ایپلی کیشنز کو وسعت دینے کے مزید خیالات
- وسائل اور دستاویزات کے روابط

---

## پروجیکٹ کی ساخت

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

## وسائل

| وسیلہ | لنک |
|----------|------|
| Foundry Local ویب سائٹ | [foundrylocal.ai](https://foundrylocal.ai) |
| ماڈل کیٹلاگ | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local کا GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| ابتدائی رہنما | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK کا حوالہ | [Microsoft Learn - SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## لائسنس

یہ پروجیکٹ درج ذیل لائسنس کے تحت لائسنس یافتہ ہے: [MIT لائسنس](../../LICENSE).

---

**خوش باشی سے بنائیں! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->