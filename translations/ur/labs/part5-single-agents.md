![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# حصہ 5: Agent Framework کے ساتھ AI ایجنٹس بنانا

> **مقصد:** ہدایات اور متعین کردار کے ساتھ ایک ایجنٹ بنائیں، جسے مقامی Foundry Local ماڈل طاقت فراہم کرتا ہو۔

## AI ایجنٹ کیا ہوتا ہے؟

حصہ 3 میں آپ نے ماڈل کو ایک پرامپٹ بھیجا تھا۔ ایجنٹ اس ماڈل کے ساتھ ہدایات اور کام انجام دینے کا طریقہ شامل کرتا ہے: مثال کے طور پر، آپ اس سے ایک مددگار کوڈ ریویوَر کے طور پر کام کرنے کو کہہ سکتے ہیں۔ کچھ ایجنٹس ٹولز بھی استعمال کر سکتے ہیں یا گفتگو کی سرگزشت برقرار رکھ سکتے ہیں، لیکن ان صلاحیتوں کو ترتیب دینا ضروری ہے؛ صرف ”ایجنٹ“ کہنے سے ان کی ضمانت نہیں ہوتی۔

اس لیب میں آپ ایک ایجنٹ چلائیں گے، اس کا کردار تبدیل کریں گے، اور دیکھیں گے کہ گفتگو کے مختلف ادوار کے درمیان سیاق و سباق کیسے برقرار رکھا جا سکتا ہے۔ جواب اب بھی ماڈل ہی تیار کرتا ہے، اس لیے اہم نتائج کی جانچ کریں۔

![ChatAgent پیٹرن](../../../translated_images/ur/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) مختلف ماڈل فراہم کنندگان کے لیے ایجنٹ کے تجریدات فراہم کرتا ہے۔ Python میں اس کا Foundry Local انٹیگریشن استعمال ہوتا ہے۔ C# ایک عمومی OpenAI-compatible chat client کو مقامی سروس کی طرف متوجہ کرکے لپیٹتا ہے؛ فریم ورک کی [Foundry Local انٹیگریشن گائیڈ](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) میں فی الحال کوئی مقامی .NET فراہم کنندہ درج نہیں ہے۔ اس کے بجائے JavaScript کی مثال OpenAI کلائنٹ کے گرد ایک چھوٹا سا **دستی طور پر لکھا ہوا ریپر** `ChatAgent` نافذ کرتی ہے؛ یہ Agent Framework انٹیگریشن نہیں ہے۔

| تصور | اس ورکشاپ میں |
|---------|------------------|
| کلائنٹ | ایجنٹ کو مقامی ماڈل سے جوڑتا ہے۔ |
| ہدایات | کردار اور مطلوبہ طرزِ عمل بیان کرتی ہیں۔ |
| چلانا | ایک کام بھیجتا ہے اور جواب وصول کرتا ہے۔ |
| سیشن یا سرگزشت | دوبارہ استعمال کرنے پر پچھلے ادوار کو ساتھ لے کر چلتا ہے۔ |

---

## مشقیں

### مشق 1 - ایجنٹ پیٹرن کو سمجھنا

ایک ایجنٹ، ماڈل کلائنٹ کو ہدایات اور عمل درآمد کے طریقے کے ساتھ جوڑتا ہے۔ ہدایات صارف کے پیغام سے مختلف ہوتی ہیں: وہ ایجنٹ کا مستقل کردار بیان کرتی ہیں، جبکہ صارف کا پیغام اسے موجودہ بار کے لیے ایک کام دیتا ہے۔

ایک کوڈ ریویوَر پر غور کریں۔ اس کی ہدایات میں تعمیری رائے دینے کو کہا جا سکتا ہے؛ صارف کا پیغام وہ کوڈ فراہم کرتا ہے جس کا جائزہ لینا ہے۔ اگر ہدایات میں اس کے بجائے مختصر خلاصہ دینے کو کہا جائے تو جواب کیسے بدل سکتا ہے؟

### مشق 2 - واحد ایجنٹ کی مثال چلائیں

ایک زبان منتخب کریں۔ پہلی بار چلانے پر ماڈل اور ایگزیکیوشن پرووائیڈرز ڈاؤن لوڈ ہو سکتے ہیں، اس لیے کافی وقت اور ڈسک کی جگہ رکھیں۔ نمونوں میں مختلف عرف استعمال ہوئے ہیں: Python میں `phi-4-mini`؛ JavaScript اور C# استعمال کرتے ہیں `phi-3.5-mini`۔ اگر کوئی عرف دستیاب نہ ہو تو `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

سے کوئی مطابقت رکھنے والا chat ماڈل منتخب کریں۔ Python 3.11–3.14 استعمال کریں۔ ریپوزٹری کی روٹ ڈائریکٹری سے ورکشاپ کا ماحول ترتیب دیں:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

macOS یا Linux پر:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

ملاحظہ کریں [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py)۔ یہ `Agent` کو `agent_framework` سے `FoundryLocalClient` اور `agent_framework.foundry`سے درآمد کرتا ہے، `FoundryLocalClient(model=alias)`بناتا ہے، اور اسے `Agent(client=client, ...)`میں دیتا ہے۔ یہ `result.text`پرنٹ کرتا ہے، پھر `agent.run(..., stream=True)` کے ذریعے اسٹریم شدہ جواب استعمال کرتا ہے۔ کلائنٹ ماڈل اور مقامی HTTP سروس تیار کرتا ہے؛ نمونہ بند ہوتے وقت کلائنٹ اور مینیجر بند کر دیتا ہے۔ دیکھیں: [سرکاری Foundry Local انٹیگریشن](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

ملاحظہ کریں [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` ۔ Node.js 22 یا اس کے بعد کا ورژن استعمال کریں۔ `/v1`مینیجر واپس کرتا ہے، جو ویب سروس شروع کرتا ہے۔ نمونہ ماڈل لوڈ کرتا ہے اور دریافت شدہ URL کے ساتھ `ChatAgent` استعمال کرتے ہوئے OpenAI کلائنٹ بناتا ہے۔ اس کا اپنا

</details>

<details>
<summary><strong>جاوا اسکرپٹ کلائنٹ#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

ہدایات، محفوظ شدہ سرگزشت اور صارف کا پیغام بھیجتا ہے؛ یہ ہر دور کو میموری میں موجود ایک ارے میں محفوظ کرتا ہے۔ [`SingleAgent.cs`](../../../csharp/SingleAgent.cs)ملاحظہ کریں `ChatClient` ۔ نمونہ ایگزیکیوشن پرووائیڈرز اور ماڈل تیار کرتا ہے، مقامی سروس شروع کرتا ہے، اور ایک OpenAI `AsAIAgent()` کلائنٹ بناتا ہے جو دریافت شدہ URL کی طرف اشارہ کرتا ہے۔ `AIAgent`. `RunAsync()` اس کلائنٹ کو Agent Framework `RunStreamingAsync()` کے طور پر لپیٹتا ہے اور جواب واپس کرتا ہے؛ `Microsoft.Agents.AI.OpenAI` اپ ڈیٹس فراہم کرتا ہے۔ پروجیکٹ .NET 10 کو ہدف بناتا ہے اور [1.28.0 کا حوالہ دیتا ہے۔ نئے ورژنز کے لیے دیکھیں:](https://github.com/microsoft/agent-framework/releases) Agent Framework کی ریلیز نوٹس [اور](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**سرکاری OpenAI انٹیگریشن:** متوقع نتیجہ# Python اور C

> **ایک مکمل لطیفہ اور اسٹریم شدہ جواب پرنٹ کرتے ہیں۔ JavaScript کی مثال ایک مکمل جواب پرنٹ کرتی ہے۔ الفاظ ماڈل اور ہر بار چلانے کے لحاظ سے مختلف ہو سکتے ہیں۔:** مسائل کا حل

### اگر ماڈل نہ ملے یا لوڈ نہ ہو تو حصوں 1–2 میں دستیاب عرف اور ہارڈویئر دیکھیں۔ منتخب پروجیکٹ کے مینی فیسٹ میں انحصار کے ورژنز کی جانچ کریں؛ پرانے SDKs کی مثالیں ملا کر استعمال نہ کریں۔

مشق 3 - شخصیت تبدیل کریں `instructions` ہدایات ایجنٹ کے جواب کی تشکیل میں مدد دیتی ہیں۔ منتخب نمونے میں

| متن | کی جگہ درج ذیل میں سے کوئی کردار آزمائیں: |
|---------|----------------------|
| شخصیت | مثالی ہدایات |
| کوڈ ریویوَر | ”پڑھنے میں آسانی اور درستی کے بارے میں تعمیری رائے دیں۔“ |
| سفر کا رہنما | ”آنے والے سیاح کے لیے سرگرمیاں تجویز کریں اور ہر انتخاب کی مختصر وضاحت کریں۔“ |
| سقراطی استاد | ”فوراً جواب دینے کے بجائے سوالات کے ذریعے سیکھنے والے کی رہنمائی کریں۔“ |

1. صنعتی مصنف
2. ”تکنیکی تصورات واضح طور پر سمجھائیں اور ایک مختصر مثال شامل کریں۔“
3. صارف کے پرامپٹ کو کردار کے مطابق تبدیل کریں۔

**مثال دوبارہ چلائیں اور جواب کا اصل جواب سے موازنہ کریں۔:** ہدایات کو مزید مخصوص بنائیں اور ایک بار پھر کوشش کریں۔

### متوقع نتیجہ

جواب میں نئے کردار کی جھلک ہونی چاہیے، اگرچہ ہدایات درست یا پابند جواب کی ضمانت نہیں ہوتیں۔ **مشق 4 - مختلف ادوار کے درمیان سیاق و سباق برقرار رکھیں** ایجنٹ کی ہدایات کا مطلب خود بخود یہ نہیں کہ الگ الگ کالز ایک ہی گفتگو میں شریک ہوں۔ ایک# سیشن

گفتگو کا سیاق و سباق برقرار رکھتا ہے؛ دونوں کالز کے لیے اسے دوبارہ استعمال کریں۔ ورکشاپ کے Python اور C `agent`واحد ایجنٹ کے نمونے ایک مشترکہ سیشن نہیں دیتے، اس لیے ان کی دو کالز کو یادداشت کی مثال کے طور پر پیش نہیں کرنا چاہیے۔ اس مشق کے لیے کالز تبدیل کرنے سے پہلے ایجنٹ کی ہدایات کو ”آپ ایک مددگار اسسٹنٹ ہیں“ میں تبدیل کریں۔ `try` Python نمونے میں،

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

بنانے کے بعد،# کے اندر موجود نان اسٹریم اور اسٹریم مظاہرے کے بلاکس کی جگہ یہ کوڈ رکھیں: `joker`C `var prompt` نمونے میں،

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

بنانے کے بعد، `this.history`سے لے کر اسٹریم آؤٹ پٹ تک کا کوڈ اس سے بدلیں: `agent.run()` یہ موجودہ نمونہ میتھڈز کے اندر اضافی کوڈ ہے، الگ سے چلنے والی فائلیں نہیں۔ JavaScript میں، واحد ایجنٹ کا نمونہ پہلے ہی

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

کو برقرار رکھتا ہے۔ صفائی سے پہلے، اس کی موجودہ

**کال اور پرنٹ اسٹیٹمنٹ کو اس سے بدلیں::** دونوں کالز ایک ہی ایجنٹ انسٹینس استعمال کرتی ہیں۔ اس کی سرگزشت صرف میموری میں ہوتی ہے اور عمل ختم ہونے پر ضائع ہو جاتی ہے۔ [متوقع نتیجہ](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### دوسرا جواب پہلے دور میں دیے گئے نام کو استعمال کر سکتا ہے۔ اگر ایسا نہ ہو تو پیغامات یا سیشن کا معائنہ کریں اور دوبارہ کوشش کریں؛ تیار کردہ جوابات ہر بار یکساں نہیں ہوتے۔ دیکھیں:

Agent Framework میں گفتگو اور یادداشت `sentiment` مشق 5 - ساختہ آؤٹ پٹ طلب کریں `summary` ایجنٹ سے کہیں کہ مختصر جملے کے لیے `import json` اور `Return only JSON with string fields sentiment and summary.`فیلڈز پر مشتمل JSON آبجیکٹ واپس کرے۔ Python کی درج ذیل مشق موجودہ واحد ایجنٹ کے نمونے پر مبنی ہے: درآمدات کے قریب `try` شامل کریں، ایجنٹ کی ہدایات کو

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

میں تبدیل کریں، اور#کے اندر موجود مظاہرے کی کالز کو اس سے بدلیں: `JSON.parse` JavaScript یا C `System.Text.Json.JsonDocument.Parse`میں بھی ہدایات میں یہی تبدیلی کریں، اور بالترتیب نمونے کے واپس کردہ متن کو

**یا:** کے ساتھ استعمال کریں۔ پارس کی خرابیوں کو سنبھالیں اور استعمال سے پہلے تصدیق کریں کہ دونوں فیلڈز موجود ہیں اور ان میں اسٹرنگز ہیں۔ مثال کو کئی بار چلائیں اور اگر توثیق ناکام ہو تو خام جوابات کا موازنہ کریں۔ [متوقع نتیجہ](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## آپ کو ایک مفید JSON آبجیکٹ مل سکتا ہے، لیکن صرف ہدایات سے اسکیما نافذ نہیں ہوتا اور نہ ہی درست جواب کی ضمانت ملتی ہے۔ ماڈل کے خود بتائے ہوئے اعتماد کو کبھی بھی پیمائش شدہ احتمال نہ سمجھیں۔ معاون ساختہ آؤٹ پٹ کے اختیارات کے لیے دیکھیں:

| Agent Framework کی ساختہ آؤٹ پٹ گائیڈ | اہم نکات |
|---------|-----------------|
| تصور | آپ نے کیا سیکھا |
| کردار | ہدایات طرزِ عمل کی رہنمائی کرتی ہیں، لیکن اس کی ضمانت نہیں دیتیں۔# فریم ورک اور حسبِ ضرورت کوڈ |
| Python اور C | ، Agent Framework استعمال کرتے ہیں؛ JavaScript اپنا ریپر نافذ کرتا ہے۔ |
| گفتگو | سیاق و سباق برقرار رکھنے کے لیے سیشن دوبارہ استعمال کریں یا سرگزشت صراحتاً محفوظ رکھیں۔ |
| ساختہ آؤٹ پٹ | JSON طلب کیے جانے پر بھی ماڈل کے آؤٹ پٹ کو پارس اور توثیق کریں۔ |

## مقامی عمل درآمد

Foundry Local ماڈل کو آلے پر چلاتا ہے؛ ابتدائی ڈاؤن لوڈز کے لیے انٹرنیٹ کنکشن درکار ہے۔ [اگلے مراحل](part6-multi-agent-workflows.md) جاری رکھیں: حصہ 6: ملٹی ایجنٹ ورک فلو، تاکہ مخصوص ایجنٹس کو ایک پائپ لائن میں جوڑا جا سکے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->