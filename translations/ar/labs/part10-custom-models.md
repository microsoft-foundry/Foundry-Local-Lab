![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# الجزء 10: استخدام نماذج مخصصة أو نماذج Hugging Face مع Foundry Local

> **الهدف:** استكشاف كيفية تجميع نموذج متوافق من Hugging Face بتنسيق ONNX، وتسجيله في Foundry Local، واستخدام واجهة سطر الأوامر وواجهة برمجة تطبيقات متوافقة مع OpenAI.

## نظرة عامة

يأتي Foundry Local مزودًا بكتالوج من النماذج المجمّعة مسبقًا، لكنك لست مقيدًا بهذه القائمة. يمكن تحويل بعض نماذج اللغة المتاحة على [Hugging Face](https://huggingface.co/) أو المخزنة محليًا بأوزان PyTorch / أو Safetensors إلى نموذج متوافق مع ONNX Runtime GenAI. ويعتمد الدعم على بنية النموذج وأدوات التحويل والأجهزة المستهدفة.

تستكشف التمارين أدناه **أداة إنشاء النماذج ONNX Runtime GenAI**. كما توثق Microsoft [Olive لتجميع النماذج](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) وتوصي بالتحقق من الوصفات الحالية الخاصة بكل نموذج. وقد تتغير أوامر التحويل والبنى المدعومة من إصدار إلى آخر.

يستخدم هذا المختبر **Qwen/Qwen3-0.6B** من Hugging Face مثالًا. يتطلب المثال تنزيل النموذج، ولم يُعَد التحقق من توافقه مع كل الإصدارات الحالية لأداة إنشاء النماذج. إذا فشل التحويل، فراجع [دليل تجميع Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) الحالي والوصفة الخاصة بالنموذج قبل المتابعة.

---

## أهداف التعلّم

بنهاية هذا المختبر، ستتمكن من:

- شرح فائدة تجميع النماذج المخصصة ومتى قد تحتاج إليه
- تثبيت أداة إنشاء النماذج ONNX Runtime GenAI
- تجميع نموذج من Hugging Face بتنسيق ONNX محسّن باستخدام أمر واحد
- فهم معلمات التجميع الأساسية (موفر التنفيذ والدقة)
- إنشاء بيانات وصفية لاكتشاف ذاكرة التخزين المؤقت لحزمة SDK
- تسجيل نموذج متوافق ومجمّع باستخدام واجهة سطر أوامر Foundry Local
- تشغيل الاستدلال باستخدام النموذج المخصص عبر واجهة سطر الأوامر وواجهة REST وOpenAI SDK

---

## المتطلبات الأساسية

| المتطلب | التفاصيل |
|-------------|---------|
| **واجهة سطر أوامر Foundry Local** | مثبّتة ومتاحة لديك على `PATH` ([الجزء 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | نطاق إصدارات Python المدعوم في ورشة العمل؛ للأداة أيضًا متطلبات خاصة بها للإصدار |
| **pip** | مدير حزم Python |
| **مساحة القرص** | مساحة خالية لا تقل عن 5 GB لملفات النموذج المصدر والنموذج المجمّع |
| **حساب Hugging Face** | تتطلب بعض النماذج قبول الترخيص قبل تنزيلها. يستخدم Qwen3-0.6B ترخيص Apache 2.0 وهو متاح مجانًا. |

---

## إعداد البيئة

يتطلب تجميع النماذج عدة حزم Python كبيرة (PyTorch وONNX Runtime GenAI وTransformers). أنشئ بيئة افتراضية مخصصة لتجنب تعارض هذه الحزم مع Python الخاص بالنظام أو المشاريع الأخرى.

```bash
# From the repository root
python -m venv .venv
```

فعّل البيئة:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

حدّث pip لتجنب مشكلات حل التبعيات:

```bash
python -m pip install --upgrade pip
```

> **نصيحة:** إذا كان لديك بالفعل `.venv` من مختبرات سابقة، فيمكنك إعادة استخدامه. ما عليك سوى التأكد من تفعيله قبل المتابعة.

---

## مفهوم: مسار تجميع النماذج

يتطلب Foundry Local نماذج بتنسيق ONNX مع إعدادات ONNX Runtime GenAI. تُوزَّع معظم النماذج مفتوحة المصدر على Hugging Face بأوزان PyTorch أو Safetensors، لذا يلزم إجراء خطوة للتحويل.

![مسار تجميع النموذج المخصص](../../../images/custom-model-pipeline.svg)

### ما الذي تفعله أداة إنشاء النماذج؟

1. **تنزّل** النموذج المصدر من Hugging Face (أو تقرؤه من مسار محلي).
2. **تحوّل** أوزان PyTorch / أو Safetensors إلى تنسيق ONNX.
3. **تكمّم** النموذج إلى دقة أقل (مثل int4) لتقليل استخدام الذاكرة وتحسين معدل الإنتاجية.
4. **تنشئ** إعدادات ONNX Runtime GenAI (`genai_config.json`)وقالب المحادثة (`chat_template.jinja`)وجميع ملفات أداة الترميز، كي يتمكن Foundry Local من تحميل النموذج وتقديمه.

### أداة إنشاء النماذج ONNX Runtime GenAI مقابل Microsoft Olive

قد تصادف إشارات إلى **Microsoft Olive** بوصفها أداة بديلة لتحسين النماذج. يمكن لكلتا الأداتين إنتاج نماذج ONNX، لكن لكل منهما أغراض مختلفة ومقايضات مختلفة:

| | **أداة إنشاء النماذج ONNX Runtime GenAI** | **Microsoft Olive** |
|---|---|---|
| **الحزمة** | `onnxruntime-genai` | `olive-ai` |
| **الغرض الأساسي** | تحويل نماذج الذكاء الاصطناعي التوليدي وتكميمها للاستدلال باستخدام ONNX Runtime GenAI | إطار عمل شامل لتحسين النماذج، يدعم العديد من الواجهات الخلفية والأجهزة المستهدفة |
| **سهولة الاستخدام** | أمر واحد — تحويل وتكميم في خطوة واحدة | قائم على سير العمل — خطوط معالجة متعددة المراحل قابلة للتهيئة باستخدام YAML/أو JSON |
| **تنسيق الإخراج** | تنسيق ONNX Runtime GenAI | تنسيق ONNX عام أو ONNX Runtime GenAI أو تنسيقات أخرى وفقًا لسير العمل |
| **الأجهزة المستهدفة** | CPU وCUDA وDirectML وTensorRT RTX وWebGPU | CPU وCUDA وDirectML وTensorRT وQualcomm QNN وغيرها |
| **خيارات التكميم** | int4 وint8 وfp16 وfp32 | int4 (AWQ وGPTQ وRTN)وint8 وfp16، بالإضافة إلى تحسينات الرسم البياني وضبط الطبقات |
| **نطاق النماذج** | نماذج الذكاء الاصطناعي التوليدي (LLMs وSLMs) | أي نموذج قابل للتحويل إلى ONNX (الرؤية ومعالجة اللغة الطبيعية والصوت والوسائط المتعددة) |
| **الأفضل لـ** | التجميع السريع لنموذج واحد للاستدلال المحلي | خطوط الإنتاج التي تتطلب تحكمًا دقيقًا في التحسين |
| **حجم التبعيات** | متوسط (PyTorch وTransformers وONNX Runtime) | أكبر (يضيف إطار عمل Olive وإضافات اختيارية حسب سير العمل) |
| **التكامل مع Foundry Local** | يتطلب أصولًا متوافقة وتسجيلًا | يعتمد على الوصفة المحددة وتنسيق الإخراج |

> **ملاحظة:** يختلف ناتج أداة إنشاء النماذج ودعم الأجهزة حسب الإصدار والنموذج. يستخدم [دليل تجميع Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) الحالي Olive؛ راجعه مع [وثائق Olive](https://microsoft.github.io/Olive/) للاطلاع على مسار تحويل محدّث. لم يكن مستودع الوصفات المرتبط بدليل التجميع متاحًا وقت التحقق.

> **ملاحظة:** لم يُعَد التحقق من تحويل Qwen3 والتسجيل اللاحق في هذا المختبر من البداية إلى النهاية باستخدام الأدوات الحالية. إذا فشلا، فاستخدم دليل تجميع Foundry Local الحالي والوصفة المدعومة فيه.

---

## تمارين المختبر

### التمرين 1: تثبيت أداة إنشاء النماذج ONNX Runtime GenAI

ثبّت حزمة ONNX Runtime GenAI، التي تتضمن أداة إنشاء النماذج:

```bash
pip install onnxruntime-genai
```

تحقق من التثبيت بالتأكد من توفر أداة إنشاء النماذج:

```bash
python -m onnxruntime_genai.models.builder --help
```

من المفترض أن تظهر معلومات المساعدة التي تعرض معلمات مثل `-m` (اسم النموذج), `-o` (مسار الإخراج), `-p` (الدقة)و `-e` (موفر التنفيذ).

> **ملاحظة:** تعتمد أداة إنشاء النماذج على PyTorch وTransformers وONNX IR وحزم أخرى. قد لا تثبّت الحزمة `onnxruntime-genai` وحدها تبعيات الأداة. إذا أبلغ أمر المساعدة عن وحدة مفقودة، فثبّت التبعيات المطلوبة من مصدر الحزم المعتمد لديك، ثم أعد المحاولة.

لا تنزّل النماذج إلا من مصادر تثق بها، وتحقق من تراخيصها. يتيح خيار `hf_remote=true` في الأداة تشغيل التعليمات البرمجية التي يوفرها النموذج؛ اتركه معطّلًا ما لم تراجع تلك التعليمات وتثق بها. راجع [وثائق أداة إنشاء النماذج](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### التمرين 2: تجميع Qwen3-0.6B لوحدة CPU

شغّل الأمر التالي لتنزيل نموذج Qwen3-0.6B من Hugging Face وتجميعه للاستدلال على CPU مع تكميم int4:

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### وظيفة كل معلمة

| المعلمة | الغرض | القيمة المستخدمة |
|-----------|---------|------------|
| `-m` | معرّف نموذج Hugging Face أو مسار دليل محلي | `Qwen/Qwen3-0.6B` |
| `-o` | الدليل الذي سيُحفظ فيه نموذج ONNX المجمّع | `models/qwen3` |
| `-p` | دقة التكميم المطبقة أثناء التجميع | `int4` |
| `-e` | موفر التنفيذ في ONNX Runtime (الأجهزة المستهدفة) | `cpu` |
| `--extra_options hf_token=false` | تخطي مصادقة Hugging Face (مناسب للنماذج العامة) | `hf_token=false` |

يعتمد وقت التجميع واستخدام الذاكرة على الأجهزة والنموذج وإصدار أداة إنشاء النماذج.

بعد اكتمال الأمر، من المفترض أن ترى دليلًا باسم `models/qwen3` يحتوي على ملفات النموذج المجمّع. تحقق من المخرجات:

```bash
ls models/qwen3
```

تحقق من وجود `genai_config.json`وأصول نموذج ONNX وإعدادات أداة الترميز. قد تختلف الأسماء والملفات الداعمة باختلاف النموذج وإصدار أداة إنشاء النماذج.

---

### التمرين 3: التجميع لوحدة GPU (اختياري)

إذا كان لديك GPU من NVIDIA يدعم CUDA، فيمكنك تجميع نسخة محسّنة لوحدة GPU للحصول على استدلال أسرع:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **ملاحظة:** يتطلب التجميع لوحدة GPU توفر `onnxruntime-gpu` وتثبيت CUDA يعمل. إذا لم يتوفرا، فستصدر أداة إنشاء النماذج خطأً. يمكنك تخطي هذا التمرين والمتابعة باستخدام نسخة CPU.

#### مرجع التجميع الخاص بالأجهزة

| الهدف | موفر التنفيذ (`-e`) | الدقة الموصى بها (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU من NVIDIA | `cuda` | `fp16` أو `int4` |
| DirectML (GPU على Windows) | `dml` | `fp16` أو `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### مقايضات الدقة

| الدقة | الحجم | الاعتبارات |
|-----------|------|----------------|
| `fp32` | أكبر | خط أساس؛ قارنه على أجهزتك |
| `fp16` | أصغر من fp32 | غالبًا ما يكون ملائمًا للأجهزة المدعومة بوحدة GPU |
| `int8` | أوزان أصغر | قِس الجودة والسرعة لنموذجك |
| `int4` | أوزان أصغر | قِس الجودة والسرعة لنموذجك |

قد يؤثر التكميم في الجودة والأداء بطرق مختلفة باختلاف النماذج والأجهزة. اختبر أداء الخيارات التي يدعمها النموذج وموفر التنفيذ لديك.

بالنسبة إلى إعدادات CUDA المدعومة، تتيح الأداة أيضًا `--extra_options use_cuda_bf16=true` لأنواع الإدخال والإخراج BF16. راجع [مرجع أداة إنشاء النماذج](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) للاطلاع على قيود النماذج والإصدارات؛ إذ إن BF16 ليس بديلًا شاملًا لقيم `-p` الواردة أعلاه.

---

### التمرين 4: فحص إعدادات النموذج

من المفترض أن يتضمن الدليل المجمّع `genai_config.json` وملفات أداة الترميز وقالب المحادثة الخاص بالنموذج. وتعتمد الملفات الدقيقة وتنسيق القالب على النموذج وأداة التحويل. راجع [دليل التجميع الحالي](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) إذا اختلفت المخرجات.

#### الخطوة 1: فحص المخرجات المجمّعة

اعرض محتويات دليل النموذج المجمّع:

```bash
ls models/qwen3
```

تحقق من أصول ONNX التي تم إنشاؤها و `genai_config.json`وملفات أداة الترميز. قد لا يتوفر ملف منفصل لقالب المحادثة.

#### الخطوة 2: إنشاء بيانات وصفية لاكتشاف ذاكرة التخزين المؤقت لحزمة SDK

يستخدم دليل التجميع الحالي ملفًا من نوع `inference_model.json` لتسمية نموذج مجمّع بغرض اكتشاف ذاكرة التخزين المؤقت لحزمة SDK. أنشئ برنامج Python نصيًا باسم `generate_model_metadata.py` **في جذر المستودع**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

شغّل البرنامج النصي من جذر المستودع:

```bash
python generate_model_metadata.py
```

يعرّف `Name` النموذج المجمّع المستخدم في مثال ذاكرة التخزين المؤقت لحزمة SDK. ويستخدم تسجيل واجهة سطر الأوامر في التمرين 6 هذا الاسم الفريد أيضًا لتجنب الخلط بينه وبين النموذج الموجود في الكتالوج `qwen3-0.6b` .

#### الخطوة 3: التحقق من الإعدادات

افتح `models/qwen3/inference_model.json` وتأكد من احتوائه على الحقل `Name` . ملفات أداة الترميز وقالب المحادثة الخاصة بالنموذج منفصلة عن هذه البيانات الوصفية.

---

### التمرين 5: التحقق من بنية دليل النموذج

تضع أداة إنشاء النماذج جميع الملفات المجمّعة مباشرةً في دليل الإخراج الذي حددته. تحقق من صحة البنية النهائية:

```bash
ls models/qwen3
```

قد يحتوي الدليل على ملفات مثل هذه؛ إذ تعتمد الأسماء والأصول الداعمة على الأداة والنموذج:

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

تتطلب واجهة سطر الأوامر دليلًا متوافقًا يحتوي على `genai_config.json` وأصول النموذج الخاصة به.

---

### التمرين 6: تسجيل النموذج باستخدام واجهة سطر الأوامر

سجّل المجلد المجمّع باستخدام معرّف نموذج مميز. يشير التسجيل إلى الملفات الموجودة ولا ينسخها إلى ذاكرة التخزين المؤقت:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

افحص النموذج المسجّل:

```bash
foundry model info qwen3-workshop:1
```

أبقِ الدليل المجمّع في مكانه ما دام التسجيل قيد الاستخدام. `foundry cache cd` يغيّر دليل ذاكرة التخزين المؤقت؛ ولا يسجّل نموذجًا.

---

### التمرين 7: تشغيل النموذج المخصص باستخدام واجهة سطر الأوامر

ابدأ جلسة دردشة تفاعلية باستخدام معرّف النموذج الذي سجّلته:

```bash
foundry run qwen3-workshop:1 --verbose
```

يعرض `--verbose` العلامة معلومات تشخيصية إضافية، وهي مفيدة عند اختبار نموذج مخصص لأول مرة. إذا تم تحميل النموذج بنجاح، فستظهر مطالبة تفاعلية. جرّب إرسال بعض الرسائل:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

اكتب `exit` أو اضغط `Ctrl+C` لإنهاء الجلسة.

> **استكشاف الأخطاء وإصلاحها:** إذا تعذّر تحميل النموذج، فتحقّق مما يلي:
> - تم إنشاء ملف `genai_config.json` بواسطة منشئ النموذج.
> - لا يزال المجلد المترجم موجودًا في المسار الذي تم تمريره إلى `foundry model register`.
> - توجد ملفات نموذج ONNX في الدليل الصحيح.
> - تتوفر لديك ذاكرة RAM كافية للنموذج وبيئة التشغيل ومزوّد التنفيذ المحدد.
> - إذا أصدر النموذج `<think>...</think>` علامات، فتحقّق من الوثائق الخاصة به وقالب الدردشة لمعرفة إعدادات التفكير المدعومة.

---

### التمرين 8: الاستعلام عن النموذج المخصص عبر واجهة REST API

إذا خرجت من الجلسة التفاعلية في التمرين 7، فقد لا يكون النموذج محمّلًا بعد الآن. ابدأ خدمة Foundry Local وحمّل النموذج أولًا:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

تحقّق من المنفذ الذي تعمل عليه الخدمة:

```bash
foundry server status
```

ثم أرسل طلبًا (استبدل `5273` برقم المنفذ الفعلي لديك إذا كان مختلفًا):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **ملاحظة لمستخدمي Windows:** يستخدم الأمر `curl` أعلاه صياغة bash. على Windows، استخدم أمر PowerShell `Invoke-RestMethod` التالي بدلًا منه.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### التمرين 9: استخدام النموذج المخصص مع OpenAI SDK

يمكنك الاتصال بنموذجك المخصص باستخدام شيفرة OpenAI SDK نفسها تمامًا التي استخدمتها مع النماذج المضمّنة (راجع [الجزء 3](part3-sdk-and-apis.md)). والاختلاف الوحيد هو اسم النموذج.

في كل مثال، استبدل `5273` بالمنفذ الذي أبلغت عنه `foundry server status` في التمرين 8. أبقِ الخدمة قيد التشغيل والنموذج المسجّل محمّلًا أثناء إرسال الطلب.

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **نقطة أساسية:** تستخدم النماذج المسجّلة المتوافقة واجهة API المحلية نفسها. وقد تختلف الميزات ومَعلمات الطلبات التي تدعمها النماذج الفردية.

---

### التمرين 10: اختبار النموذج المخصص باستخدام Foundry Local SDK

يُعد التسجيل عبر CLI وكتالوج النماذج الذي تديره SDK طريقتين منفصلتين للعثور على نموذج مخصص. لاستكشاف الاستدلال الذي تديره SDK، استخدم أمثلة Python أو JavaScript أو C# الواردة في [دليل التجميع الحالي](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

اضبط دليل ذاكرة التخزين المؤقت للنماذج في SDK على **المجلد الأصل** لدليل النموذج المُجمّع، واختر `qwen3-workshop:1` من النماذج المخزّنة مؤقتًا، ثم أفرغه بعد الاستخدام. تستخدم أمثلة الدليل اسم نموذج ومسارًا مختلفين، لذا عدّل كليهما بما يلائم هذا التمرين. لم يُعَد التحقق من اكتشاف ذاكرة التخزين المؤقت في SDK وتحويل Qwen3 من البداية إلى النهاية ضمن هذه الورشة.

---

## اختيار نموذج لتجميعه

يُستخدم Qwen3-0.6B مثالًا مرجعيًا في هذا المختبر لصغر حجمه وسرعة تجميعه وتوفّره مجانًا بموجب ترخيص Apache 2.0. ومع ذلك، يمكنك تجميع العديد من النماذج الأخرى. إليك بعض الاقتراحات:

| النموذج | معرّف Hugging Face | المَعلمات | الترخيص | ملاحظات |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | صغير جدًا، سريع التجميع، مناسب للاختبار |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | جودة أفضل، ولا يزال سريع التجميع |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | جودة عالية، ويتطلب ذاكرة RAM أكبر |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | يتطلب قبول الترخيص على Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | جودة عالية، مع تنزيل أكبر وتجميع أطول |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | متوفر بالفعل في كتالوج Foundry Local (مفيد للمقارنة) |

> **تذكير بشأن الترخيص:** تحقّق دائمًا من ترخيص النموذج على Hugging Face قبل استخدامه. بعض النماذج (مثل Llama،) تتطلب منك قبول اتفاقية ترخيص والمصادقة باستخدام `huggingface-cli login` قبل التنزيل.

---

## مفاهيم: متى تستخدم النماذج المخصصة

| السيناريو | لماذا تجمع نموذجك بنفسك؟ |
|----------|----------------------|
| **النموذج الذي تحتاج إليه غير موجود في الكتالوج** | يضم كتالوج Foundry Local نماذج منتقاة. إذا لم يكن النموذج الذي تريده مدرجًا، فاجمعه بنفسك. |
| **النماذج المضبوطة بدقة** | إذا ضبطت نموذجًا بدقة باستخدام بيانات خاصة بمجال معين، فستحتاج إلى تجميع أوزانك الخاصة. |
| **متطلبات محددة للتكميم** | قد ترغب في استخدام استراتيجية دقة أو تكميم تختلف عن الإعداد الافتراضي للكتالوج. |
| **إصدارات أحدث من النماذج** | عند إصدار نموذج جديد على Hugging Face، قد لا يكون متوفرًا بعد في كتالوج Foundry Local. يتيح لك تجميعه بنفسك الوصول إليه فورًا. |
| **البحث والتجريب** | تجربة بُنى النماذج أو أحجامها أو إعداداتها المختلفة محليًا قبل اعتماد خيار للاستخدام الإنتاجي. |

---

## الملخص

تعلّمت في هذا المختبر كيفية:

| الخطوة | ما أنجزته |
|------|-------------|
| 1 | تثبيت منشئ نماذج ONNX Runtime GenAI |
| 2 | تجميع `Qwen/Qwen3-0.6B` من Hugging Face إلى نموذج ONNX محسّن |
| 3 | إنشاء بيانات وصفية للنموذج لاكتشافه في ذاكرة التخزين المؤقت لـ SDK |
| 4 | تسجيل النموذج المُجمّع باستخدام CLI |
| 5 | إجراء دردشة تفاعلية مع النموذج المخصص عبر CLI |
| 6 | الاستعلام عن النموذج من خلال واجهة REST API المتوافقة مع OpenAI |
| 7 | الاتصال من Python وJavaScript وC# باستخدام OpenAI SDK |
| 8 | استكشاف أمثلة SDK الحالية للنماذج المخصصة |

تتطلب النماذج المتوافقة بنية مدعومة وأصول ONNX Runtime GenAI وإعدادًا مناسبًا. وتتيح واجهة API المتوافقة مع OpenAI للعملاء استخدام نموذج مسجّل عبر الخدمة المحلية.

---

## أهم النقاط

| المفهوم | التفاصيل |
|---------|--------|
| منشئ نماذج ONNX Runtime GenAI | يحوّل نماذج Hugging Face إلى تنسيق ONNX مع التكميم في أمر واحد |
| تنسيق ONNX | يتطلب Foundry Local نماذج ONNX مُعدّة باستخدام ONNX Runtime GenAI |
| قوالب الدردشة | يصف مُجزّئ النموذج وقالب الدردشة كيفية تنسيق المطالبات |
| الأنظمة الأساسية للأجهزة | جمّع للاستهداف على CPU أو NVIDIA GPU (CUDA)أو DirectML (وحدة معالجة الرسومات في Windows)أو WebGPU، بحسب أجهزتك |
| التكميم | الدقة الأقل (int4) تقلّل الحجم وتحسّن السرعة على حساب بعض الدقة؛ بينما تحافظ fp16 على جودة عالية على وحدات GPU |
| التوافق مع واجهة API | تستخدم النماذج المخصصة واجهة API نفسها المتوافقة مع OpenAI التي تستخدمها النماذج المضمّنة |
| Foundry Local SDK | اضبط ذاكرة التخزين المؤقت في SDK أو الكتالوج المحلي لاكتشاف نموذج مخصص |

---

## للمزيد من القراءة

| المورد | الرابط |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| دليل النماذج المخصصة في Foundry Local | [تجميع النماذج لـ Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| عائلة نماذج Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| وثائق Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## الخطوات التالية

تابع إلى [الجزء 11: استدعاء الأدوات باستخدام النماذج المحلية](part11-tool-calling.md) لتعلّم كيفية تمكين نماذجك المحلية من استدعاء وظائف خارجية.

[← الجزء 9: تحويل الكلام إلى نص باستخدام Whisper](part9-whisper-voice-transcription.md) | [الجزء 11: استدعاء الأدوات →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->