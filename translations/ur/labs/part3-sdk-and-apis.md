![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# حصہ 3: OpenAI کے ساتھ Foundry Local SDK کا استعمال

> **مقصد:** مقامی ماڈل سے جڑیں اور اسٹریم ہونے والے جواب کا مشاہدہ کریں۔

## جائزہ

حصہ 2 میں آپ نے دیکھا کہ Foundry Local SDK ماڈل کو کیسے تیار کرتا ہے۔ اس لیب میں آپ مقامی سیشن یا OpenAI سے مطابقت رکھنے والے کلائنٹ کے ذریعے اس سے سوال پوچھیں گے۔

SDK اس کا انتظام کرتا ہے: **کنٹرول پلین**: ماڈل تلاش کرنا، ڈاؤن لوڈ کرنا اور لوڈ کرنا۔ **ڈیٹا پلین**, کے لیے OpenAI کلائنٹ اختیاری مقامی ویب سروس کو چیٹ کی درخواست بھیج سکتا ہے، جبکہ مقامی سیشن اسی عمل کے اندر چلتا ہے۔ Python، JavaScript یا C منتخب کریں#.

![SDK کا آرکیٹیکچر](../../../translated_images/ur/part3-sdk-architecture.9925e51f20a277e5.webp)

## سیکھنے کے مقاصد

اس لیب کے اختتام تک آپ یہ کر سکیں گے:

- Foundry Local SDK کے ذریعے ماڈل تیار کرنا۔
- اختیاری ویب سروس اور اس کے مقامی URL کی وضاحت کرنا۔
- مقامی سیشن یا OpenAI SDK کلائنٹ کے ذریعے چیٹ مکمل کرنے کی درخواست بھیجنا۔
- وضاحت کرنا کہ اسٹریم ہونے والا جواب مکمل جواب موصول ہونے سے کیسے مختلف ہے۔
- مقامی عمل کے اندر ہونے والی چیٹ کا OpenAI سے مطابقت رکھنے والے HTTP سے موازنہ کرنا۔

---

## پیشگی تقاضے

مکمل کریں [حصہ 1](part1-getting-started.md) اور [حصہ 2](part2-foundry-local-sdk.md)۔ اپنے منتخب کردہ ٹریک کے لیے Python 3.11–3.14، Node.js 22 یا اس کے بعد کا ورژن، یا .NET 10 SDK انسٹال کریں۔ Python کی یہ حد ورکشاپ کی ضروریات میں Agent Framework کی انحصاری ضرورت کو بھی پورا کرتی ہے۔

C# پروجیکٹ .NET 10 کو ہدف بناتا ہے۔ [.NET کا لائف سائیکل](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

ابتدائی پیکیج اور ماڈل ڈاؤن لوڈ کرنے کے لیے انٹرنیٹ درکار ہے۔ ماڈل کی دستیابی اور ہارڈویئر کی معاونت مختلف ہو سکتی ہے؛ `foundry model list` یہ دیکھنے کے لیے استعمال کریں کہ آپ کے آلے کے لیے کون سے عرفی نام دستیاب ہیں۔

---

## لیب کی مشقیں

### مشق 1: اپنا ماحول ترتیب دیں

اپنے منتخب کردہ نمونے کے ساتھ موجود انحصاری مینی فیسٹ استعمال کریں۔ اس سے مختلف SDK نسلوں کو ملانے کے بجائے انسٹال کردہ API اور نمونہ ایک دوسرے سے مطابقت رکھتے ہیں۔

<details>
<summary><b>🐍 Python</b></summary>

ریپوزٹری کی جڑ سے ورچوئل ماحول بنائیں اور اسے فعال کریں:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS یا Linux پر:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

موجودہ Foundry پیکیج `foundry-local-sdk`ہے، اور اسے درآمد کرنے کے لیے `foundry_local_sdk`; `openai` کلائنٹ فراہم کرتا ہے۔ پرانا `foundry_local` درآمد اور `FoundryLocalManager(alias)` بوٹسٹریپ، پرانے APIs ہیں۔ دیکھیں [منتقلی کی گائیڈ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

پروجیکٹ انسٹال کرتا ہے `foundry-local-sdk` اور `openai`۔ اس کا `package.json` SDK کا ورژن متعین کرتا ہے: کسی دوسری ریلیز کی مثال استعمال کرنے سے پہلے اسے دیکھ لیں۔

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

پروجیکٹ Foundry Local اور OpenAI NuGet پیکیجز استعمال کرتا ہے۔ نئے پروجیکٹ کے لیے استعمال کریں [موجودہ SDK پروجیکٹ کنفیگریشن](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) اور پلیٹ فارم کے مطابق اس کے execution-provider سے متعلق رہنمائی۔ پرانی پروجیکٹ فائلیں جن میں `0.9.x` WinML پیکیج کا حوالہ ہے، پرانی ہیں؛ منتقلی کیے بغیر ان کی ترتیبات کو موجودہ SDK ہدایات کے ساتھ نہ ملائیں۔

</details>

### مشق 2: اسٹریم ہونے والی چیٹ مکمل کرکے چلائیں

اپنے ٹریک کے لیے مکمل نمونہ کھولیں اور اسے چلانے سے پہلے ان مراحل کا جائزہ لیں:

1. **مینیجر شروع کریں** اور اس کے کیٹلاگ سے عرفی نام کے ذریعے ماڈل حاصل کریں۔
2. **ماڈل ڈاؤن لوڈ اور لوڈ کریں** تاکہ وہ انفرنس کے لیے تیار ہو۔
3. **درخواست کا طریقہ منتخب کریں:** Python اور C# مقامی ویب سروس اور OpenAI کلائنٹ استعمال کرتے ہیں۔ JavaScript ایک مقامی `ChatSession`بناتا ہے، اس لیے وہ ویب سروس شروع نہیں کرتا۔
4. **چیٹ مکمل کرنے کی درخواست بھیجیں** لوڈ کیے گئے ماڈل کے ذریعے۔ ہر متنی حصہ آتے ہی پرنٹ کریں، پھر صفائی کریں۔

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

پڑھیں [`foundry-local.py`](../../../python/foundry-local.py)، پھر اسے اس `python` ڈائریکٹری سے چلائیں:

```bash
python foundry-local.py
```

دیکھیں `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`اور `model.download()` / `model.load()`۔ `manager.start_web_service()`کے بعد، نمونہ OpenAI کا بنیادی URL اس سے بناتا ہے `manager.urls[0]`۔ API کلید اس مقامی endpoint کے لیے محض ایک عارضی قدر ہے۔

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

پڑھیں [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)، پھر اسے اس `javascript` ڈائریکٹری سے چلائیں:

```bash
node foundry-local.mjs
```

مینیجر، `FoundryLocalManager.create()`کا واپسی قدر ہے۔ نمونہ اس کے ذریعے ماڈل حاصل اور لوڈ کرتا ہے `manager.catalog`، پھر ایک `ChatSession` اور ایک `Request`بناتا ہے۔ اس کا `for await` لوپ، متن کے آئٹمز کو اس سے پرنٹ کرتا ہے `processStreamingRequest()`۔ سیشن، ماڈل اور مینیجر کو صاف کرکے بند کیا جاتا ہے `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

پڑھیں [`BasicChat.cs`](../../../csharp/BasicChat.cs)۔ ریپوزٹری کا router اس نمونے کو اس `csharp` ڈائریکٹری سے چلاتا ہے:

```bash
dotnet run chat
```

ان مراحل پر عمل کریں: `CreateAsync`، کیٹلاگ میں تلاش، ڈاؤن لوڈ اور لوڈ، پھر OpenAI کی `ChatClient` کال۔ موجودہ دور کی ایک اور مثال کے لیے دیکھیں [سرکاری C# ویب سرور کا نمونہ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

آپ کو سنہری نسبت سے متعلق سوال کا جواب نظر آنا چاہیے۔ عین الفاظ مختلف ہو سکتے ہیں۔ پہلی بار ماڈل یا execution providers ڈاؤن لوڈ ہونے میں وقت لگ سکتا ہے؛ اگر کوئی عرفی نام دستیاب نہ ہو تو کیٹلاگ سے کوئی اور چیٹ ماڈل منتخب کریں۔

> **مسائل کا حل:** اگر OpenAI کلائنٹ منسلک نہ ہو سکے تو دیکھیں کہ URL پڑھنے سے پہلے ویب سروس شروع ہو چکی تھی، اور کلائنٹ اس URL کو `/v1`کے ساتھ استعمال کر رہا ہے۔ اپنی طرف سے کوئی پورٹ نہ بتائیں۔ موجودہ سیٹ اپ اور provider کی رجسٹریشن کے لیے ان کا موازنہ کریں [سرکاری انٹیگریشن مثالیں](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Windows پر، اگر Python کی ری ڈائریکٹ کردہ آؤٹ پٹ سے `UnicodeEncodeError`کی خرابی آئے تو نمونہ چلانے سے پہلے PowerShell میں `$env:PYTHONIOENCODING = "utf-8"` مقرر کریں۔ ماڈل کے جوابات میں ایسے حروف ہو سکتے ہیں جو ٹرمینل کی ڈیفالٹ انکوڈنگ میں شامل نہیں ہوتے۔

### مشق 3: پرامپٹس کے ساتھ تجربہ کریں

جب آپ کا نمونہ چلنے لگے تو ایک وقت میں صرف ایک چیز تبدیل کریں اور نتائج کا موازنہ کریں:

1. صارف کا سوال تبدیل کریں۔ اس کا جواب دینے کے لیے ماڈل کو کون سی معلومات درکار ہیں؟
2. اسسٹنٹ کے کردار کی وضاحت کے لیے ایک system message شامل کریں، پھر صارف کا وہی سوال رکھیں۔
3. غیر اسٹریم ہونے والی تکمیل آزمائیں: کلائنٹ مکمل جواب واپس کرتا ہے، بجائے اس کے کہ حصے آتے ہی پرنٹ کرے۔ [انٹیگریشن گائیڈ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) اپنی زبان اور انسٹال کردہ SDK کے لیے دیکھیں۔
4. عرفی نام کو کسی دوسرے دستیاب چیٹ ماڈل سے تبدیل کریں۔ صرف ڈاؤن لوڈ کے سائز کے بجائے جواب کے وقت اور معیار کا موازنہ کریں۔

عرفی نام، کیٹلاگ میں ماڈل تلاش کرنے کے لیے استعمال ہونے والا مختصر نام ہے؛ `model.id` منتخب کردہ قسم کی شناخت کرتا ہے۔ HTTP کلائنٹس اپنی درخواستوں میں یہ ID استعمال کرتے ہیں، جبکہ JavaScript کا مقامی سیشن ماڈل آبجیکٹ سے بنایا جاتا ہے۔

### مشق 4: مقامی چیٹ آزمائیں

اوپر دی گئی Python اور C# کی مثالیں مقامی HTTP endpoint استعمال کرتی ہیں۔ JavaScript کی مثال مقامی چیٹ استعمال کرتی ہے، جو اسی عمل کے اندر چلتی ہے اور اس endpoint کو شروع کرنے کی محتاج نہیں۔ یہ اس وقت مفید ہے جب آپ کی ایپلیکیشن کو بیرونی HTTP کلائنٹ درکار نہ ہو۔

SDK کی نسل کے مطابق APIs مختلف ہیں۔ JavaScript پیکیج 2.5.0 معاونت کرتا ہے `ChatSession`؛ اس کا پرانا براہِ راست `ChatClient` متروک ہے۔ [مقامی چیٹ کی گائیڈ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) مقامی سیشنز کی مثال پیش کرتی ہے۔ آپ جو API منتخب کریں، اسی سے متعلق مکمل مثال اور انحصاری ورژنز استعمال کریں۔

---

## اہم نکات

| تصور | آپ نے کیا سیکھا |
|---------|------------------|
| کنٹرول پلین | Foundry Local ماڈل کو تیار اور منظم کرتا ہے۔ |
| ڈیٹا پلین | انفرنس کلائنٹ پرامپٹ بھیجتا اور جواب وصول کرتا ہے۔ |
| متحرک endpoint | سروس شروع ہونے کے بعد اس کا URL پڑھیں اور اسے اس کے ساتھ استعمال کریں `/v1`. |
| اسٹریمنگ | جواب ایک مکمل پیغام کے بجائے حصوں کی صورت میں آتا ہے۔ |
| مطابقت | Foundry Local، OpenAI سے مطابقت رکھنے والے انٹرفیسز کی معاونت کرتا ہے؛ انفرادی خصوصیات اور ماڈلز مختلف ہو سکتے ہیں۔ |
| مقامی چیٹ | عمل کے اندر انفرنس، مقامی HTTP کلائنٹ کا متبادل ہے۔ |

## وسائل

- [موجودہ SDK حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK منتقلی کی گائیڈ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI سے مطابقت رکھنے والی انفرنس انٹیگریشن](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [مقامی چیٹ کی تکمیلات](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## اگلے مراحل

جاری رکھیں [حصہ 4: RAG ایپلیکیشن بنانا](part4-rag-fundamentals.md) یہ جاننے کے لیے کہ اپنے مقامی ماڈل کے جوابات کو اپنی دستاویزات کی بنیاد پر کیسے تیار کیا جائے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->