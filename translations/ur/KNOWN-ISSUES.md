# معلوم مسائل — Foundry Local ورکشاپ

اس ورکشاپ کو بناتے اور جانچتے ہوئے پیش آنے والے مسائل **Snapdragon X Elite (ARM64)** ڈیوائس پر، جو Windows چلا رہی ہے، Foundry Local SDK v0.9.0، CLI v0.8.117، اور .NET SDK 10.0 کے ساتھ۔

> **ہارڈویئر کی آخری توثیق:** 2026-03-11۔ یہ رپورٹس ذیل میں درج ورژنز کی وضاحت کرتی ہیں، ضروری نہیں کہ موجودہ SDK کی۔ SDK کی منتقلی کے بعد انہیں ابھی تک Snapdragon ہارڈویئر پر دوبارہ توثیق نہیں کیا گیا۔ موجودہ JavaScript نمونے SDK 2.5.0 استعمال کرتے ہیں۔

Windows پر، چلائیں `.\validate-npu-workaround.ps1` ریپوزٹری کی جڑ سے C# نمونوں کو بنانے اور آزمانے کے لیے۔ نمونے ماڈل ڈاؤن لوڈ کر سکتے ہیں۔ اسکرپٹ NPU سے متعلق لاگ اشاروں کو ریکارڈ کرتی ہے، لیکن صرف ان اشاروں سے یہ ثابت نہیں ہوتا کہ inference کس ہارڈویئر پر چلا۔

---

## 1. Snapdragon X Elite CPU کو ONNX Runtime شناخت نہیں کرتا

**حیثیت:** تاریخی اپ اسٹریم رپورٹ [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) بند کر دی گئی تھی؛ موجودہ رویے کی دوبارہ توثیق نہیں ہوئی
**شدت:** تنبیہ (غیر مسدود کرنے والا)
**جزو:** ONNX Runtime / cpuinfo
**تاریخی طور پر دوبارہ پیش ہونے کی صورت:** آزمودہ Snapdragon X Elite ڈیوائس پر Foundry Local سروس کے ہر آغاز پر

پہلے والے SDK کے ساتھ، Foundry Local سروس کے ہر آغاز پر دو تنبیہات جاری ہوتی تھیں:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**تاریخی اثر:** تنبیہات کے باوجود inference کام کرتا تھا۔ موجودہ SDK اور ڈیوائس کے امتزاج کی جانچ نہیں کی گئی۔

**متوقع نتیجہ:** Snapdragon X Elite کو ایک معاون ARM64 CPU کے طور پر شناخت کیا جانا چاہیے، اور خرابی کی سطح کے پیغامات جاری نہیں ہونے چاہییں۔

---

## 2. SingleAgent کے پہلے رن پر NullReferenceException

**حیثیت:** تاریخی اپ اسٹریم رپورٹ [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) بند کر دی گئی تھی؛ موجودہ رویے کی دوبارہ توثیق نہیں ہوئی
**شدت:** انتہائی اہم (کریش)
**جزو:** Foundry Local C# SDK + Microsoft Agent Framework
**تاریخی طور پر دوبارہ پیش ہونے کی صورت:** ذیل میں درج ورژنز کے ساتھ، `dotnet run agent` ماڈل لوڈ ہونے کے فوراً بعد کریش ہو گیا۔

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**سیاق و سباق:** تاریخی ورژن میں، لائن 37 نے `model.IsCachedAsync(default)`کو کال کیا۔ سروس روکنے کے بعد پہلے رن پر کریش ہوا۔ اسی کوڈ کے ساتھ بعد کے رن کامیاب رہے۔ اس کے بعد سے نمونہ اور CLI کمانڈز تبدیل ہو چکے ہیں؛ موجودہ ورژن کو اب بھی ہارڈویئر پر جانچنے کی ضرورت ہے۔

**اثر:** وقفے وقفے سے — SDK کی سروس کی ابتدا یا کیٹلاگ کے استفسار میں race condition کا امکان ظاہر کرتا ہے۔ `GetModelAsync()` کال سروس کے مکمل طور پر تیار ہونے سے پہلے واپس آ سکتی ہے۔

**متوقع نتیجہ:** `GetModelAsync()` کو سروس کے تیار ہونے تک انتظار کرنا چاہیے، یا اگر سروس کی ابتدا مکمل نہ ہوئی ہو تو واضح خرابی کا پیغام واپس کرنا چاہیے۔

---

## 3. C# SDK کو واضح RuntimeIdentifier درکار ہے

**حیثیت:** تاریخی اپ اسٹریم رپورٹ [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) بند کر دی گئی تھی۔ Windows x64 پر، SDK 2.5.0 استعمال کرنے والی نمونے کی ایک نقل بغیر واضح RID کے بنائی اور کیش شدہ ماڈل کے ساتھ چیٹ چلائی۔ ARM64 اور macOS کی تصدیق نہیں ہوئی۔
**شدت:** دستاویزات میں کمی
**جزو:** `Microsoft.AI.Foundry.Local` NuGet پیکیج
**تاریخی طور پر دوبارہ پیش ہونے کی صورت:** ایک .NET 8+ پروجیکٹ بنائیں جس میں `<RuntimeIdentifier>` موجود نہ ہو `.csproj`

Build ناکام ہو جاتا ہے، اور یہ پیغام آتا ہے:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**تاریخی سیاق و سباق:** پہلے والے SDK میں native بائنریز شامل تھیں اور پلیٹ فارم کے لحاظ سے مخصوص اثاثوں کو حل کرنا ضروری تھا۔ اوپر دی گئی Windows x64 کی جانچ سے یہ ثابت نہیں ہوتا کہ دوسرے پلیٹ فارمز یا SDK کے دوسرے ورژنز پر بھی یہی متبادل درکار ہے۔

اس کی دستاویز MS Learn پر موجود ہے ([native chat completions استعمال کرنے کا طریقہ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp))، جہاں رن کی ہدایات یہ دکھاتی ہیں:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

تاہم، صارفین کو ہر بار `-r` فلیگ یاد رکھنا پڑتا ہے، جسے بھولنا آسان ہے۔

**متبادل حل:** اپنے `.csproj` میں خودکار شناخت کا متبادل شامل کریں تاکہ `dotnet run` بغیر کسی فلیگ کے کام کرے:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` ایک بلٹ اِن MSBuild پراپرٹی ہے جو خودکار طور پر میزبان مشین کے RID کو حل کرتی ہے۔ SDK کے اپنے ٹیسٹ پروجیکٹس پہلے ہی یہی طریقہ استعمال کرتے ہیں۔ واضح `-r` فلیگز فراہم کیے جانے پر اب بھی قابلِ قبول ہیں۔

> **نوٹ:** ورکشاپ میں `.csproj` یہ متبادل شامل ہے تاکہ `dotnet run` کسی بھی پلیٹ فارم پر فوراً کام کرے۔

**متوقع نتیجہ:** MS Learn دستاویزات کے `.csproj` سانچے میں خودکار شناخت کا یہ طریقہ شامل ہونا چاہیے تاکہ صارفین کو `-r` فلیگ یاد نہ رکھنا پڑے۔

---

## 4. JavaScript Whisper — آڈیو کی نقلِ تحریر خالی/بائنری آؤٹ پٹ دیتی ہے

**حیثیت:** تاریخی خالی/بائنری آؤٹ پٹ، JavaScript SDK 1.2.4 اور کیش شدہ `whisper-tiny`کے ساتھ Windows x64 پر دوبارہ پیدا نہیں ہوئی؛ ایک مختلف مختصر WAV نے شناخت کی کچھ غلطیوں کے ساتھ متن دیا اور 23.4 سیکنڈ کی ریکارڈنگ کے لیے دورانیہ صفر بتایا۔ SDK 2.5.0 کی مختصر فائل کی ایک `AudioSession` جانچ نے بھی متن واپس کیا، لیکن مصنوعات کے نام غلط پہچانے اور کوئی دورانیہ نہیں دیا۔ اصل تاریخی فائل کی تصدیق اب بھی نہیں ہوئی۔
**شدت:** اہم
**جزو:** JavaScript Whisper نفاذ (`foundry-local-whisper.mjs`) / `AudioSession`
**تاریخی طور پر دوبارہ پیش ہونے کی صورت:** JavaScript SDK v0.9.x کے ساتھ، `node foundry-local-whisper.mjs` متن کی نقلِ تحریر کے بجائے خالی یا بائنری آؤٹ پٹ دیتا تھا۔

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

اصل میں صرف پانچویں آڈیو فائل خالی آؤٹ پٹ دیتی تھی؛ v0.9.x تک تمام 5 فائلیں نقل شدہ متن کے بجائے ایک بائٹ واپس کرتی تھیں۔ بعد کی x64 جانچ میں، (`\ufffd`) نے ایک غیر خالی نقل تیار کی جس میں متبادل حروف نہیں تھے، تاہم مصنوعات کے نام غلط پہچانے گئے۔ تاریخی `zava-customer-inquiry.wav` موجودہ فکسچرز میں شامل نہیں ہے۔ `zava-product-description.wav` متوقع نتیجہ

**ایک قابلِ استعمال متنی نقل واپس کرنی چاہیے۔ ناموں اور دیگر تفصیلات کا ریکارڈنگ سے موازنہ کریں؛ درستگی ماڈلز اور ٹریکس کے لحاظ سے بدل سکتی ہے۔:** `AudioSession` 5. تاریخی C

---

## SDK 0.9.0 کا ہدف فریم ورک# حیثیت

**تاریخی SDK 0.9.0 مشاہدہ؛ متعلقہ اپ اسٹریم رپورٹ:** microsoft [Foundry-Local/بند کر دی گئی تھی#499](https://github.com/microsoft/Foundry-Local/issues/499) شدت
**دستاویزات میں کمی:** جزو
**NuGet پیکیج v0.9.0:** `Microsoft.AI.Foundry.Local` انسٹال کمانڈ
**NuGet پیکیج میں صرف ایک ہدف فریم ورک شامل ہے::** `dotnet add package Microsoft.AI.Foundry.Local`

کوئی

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

یا `net9.0` TFM شامل نہیں ہے۔ اس کے برعکس، ساتھ والے پیکیج `net10.0` v1.0.0-rc3 `Microsoft.Agents.AI.OpenAI` (میں) شامل ہیں، اور `net8.0`, `net9.0`, `net10.0`, `net472`مطابقت کی جانچ `netstandard2.0`.

### ہدف فریم ورک

| Build | چلائیں | نوٹس | net8.0 |
|-----------------|-------|-----|-------|
| ✅ | ✅ | ✅ | ✅ |
| سرکاری طور پر معاونت یافتہ | ✅ | ✅ | net9.0 |
| ✅ | ✅ | ✅ | ✅ |

forward-compat کے ذریعے build ہوتا ہے — ورکشاپ کے نمونوں میں استعمال کیا گیا

net10.0 `net8.0`, `net9.0` ✅ `netstandard2.0` ✅

---

## ‏.NET 10.0.3 رن ٹائم کے ساتھ forward-compat کے ذریعے build اور run ہوتا ہے

| net8.0 اسمبلی .NET کے forward-compatibility طریقۂ کار کے ذریعے نئے رن ٹائمز پر لوڈ ہو جاتی ہے، اس لیے build کامیاب ہوتا ہے۔ تاہم، SDK ٹیم نے اس کی دستاویز نہیں بنائی اور نہ ہی اسے آزمایا ہے۔ | انسٹال شدہ SDK 2.5.0 پیکیج میں |
|-----------|---------|
| اور | اسمبلیاں شامل ہیں۔ ورکشاپ .NET 10 کو ہدف بناتی ہے؛ Windows x64 پر تینوں پروجیکٹس کامیابی سے بنے، لیکن تاریخی ARM64 ڈیوائس پر موجودہ رن ٹائم رویے کی دوبارہ توثیق نہیں ہوئی۔ جدول میں صرف پہلے کے ٹیسٹ درج ہیں۔ |
| ماحولیاتی تفصیلات | جزو (ورژن) |
| OS | 0.8.117 |
| Windows 11 ARM64 (ہارڈویئر#) | 0.9.0 |
| Snapdragon X Elite | X1E78100 |
| Foundry Local CLI# Foundry Local SDK | 2.9.0 |
| C | 9.0.312, 10.0.104 |
| Microsoft.Agents.AI.OpenAI (1.0.0-rc3) | OpenAI C |
| SDK (.NET SDK) | foundry-local-sdk |
| Python | 18+ |
| 0.5.x | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->