![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# حصہ 10: Foundry Local کے ساتھ حسبِ ضرورت یا Hugging Face ماڈلز استعمال کرنا

> **مقصد:** جانیں کہ مطابقت پذیر Hugging Face ماڈل کو ONNX فارمیٹ میں کیسے کمپائل کریں، اسے Foundry Local کے ساتھ رجسٹر کریں، اور CLI اور OpenAI سے مطابقت رکھنے والا API کیسے استعمال کریں۔

## جائزہ

Foundry Local پہلے سے کمپائل کیے گئے ماڈلز کا ایک کیٹلاگ فراہم کرتا ہے، لیکن آپ صرف اسی فہرست تک محدود نہیں ہیں۔ کچھ زبان کے ماڈلز [Hugging Face](https://huggingface.co/) پر دستیاب ہیں یا مقامی طور پر PyTorch / Safetensors فارمیٹ میں محفوظ ہیں؛ انہیں مطابقت پذیر ONNX Runtime GenAI ماڈل میں تبدیل کیا جا سکتا ہے۔ معاونت کا انحصار ماڈل کے آرکیٹیکچر، تبدیلی کے ٹولز اور ہدف ہارڈویئر پر ہے۔

ذیل کی مشقوں میں **ONNX Runtime GenAI Model Builder**. Microsoft بھی دستاویزات میں [ماڈل کمپائلیشن کے لیے Olive](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) کا ذکر کرتا ہے اور موجودہ ماڈل کے لحاظ سے مخصوص ترکیبیں دیکھنے کی تجویز دیتا ہے۔ تبدیلی کے کمانڈز اور معاون آرکیٹیکچرز ریلیزز کے درمیان بدل سکتے ہیں۔

اس لیب میں **Qwen/Qwen3-0.6B** کو Hugging Face سے بطور مثال استعمال کیا گیا ہے۔ اس مثال کے لیے ماڈل ڈاؤن لوڈ کرنا ضروری ہے اور ہر موجودہ model-builder ریلیز کے ساتھ اس کی دوبارہ توثیق نہیں کی گئی۔ اگر تبدیلی ناکام ہو جائے تو آگے بڑھنے سے پہلے موجودہ [Foundry Local compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) اور ماڈل کی ترکیب دیکھیں۔

---

## سیکھنے کے مقاصد

اس لیب کے اختتام تک آپ یہ کر سکیں گے:

- وضاحت کریں کہ حسبِ ضرورت ماڈل کمپائلیشن کیوں مفید ہے اور اس کی ضرورت کب پیش آ سکتی ہے
- ONNX Runtime GenAI model builder انسٹال کریں
- ایک ہی کمانڈ سے Hugging Face ماڈل کو بہتر بنائے گئے ONNX فارمیٹ میں کمپائل کریں
- کمپائلیشن کے اہم پیرامیٹرز سمجھیں (execution provider، precision)
- SDK کیشے کی دریافت کے لیے ماڈل میٹاڈیٹا بنائیں
- مطابقت پذیر کمپائل شدہ ماڈل کو Foundry Local CLI کے ساتھ رجسٹر کریں
- CLI، REST API اور OpenAI SDK کے ذریعے حسبِ ضرورت ماڈل سے inference چلائیں

---

## پیشگی تقاضے

| ضرورت | تفصیلات |
|-------------|---------|
| **Foundry Local CLI** | انسٹال شدہ ہو اور آپ کے `PATH` ([حصہ 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | ورکشاپ میں معاون Python رینج؛ builder کے اپنے ورژن کے تقاضے بھی ہیں |
| **pip** | Python پیکیج مینیجر |
| **ڈسک کی جگہ** | ماخذ اور کمپائل شدہ ماڈل فائلوں کے لیے کم از کم 5 GB خالی جگہ |
| **Hugging Face اکاؤنٹ** | کچھ ماڈلز ڈاؤن لوڈ سے پہلے لائسنس قبول کرنے کا تقاضا کرتے ہیں۔ Qwen3-0.6B، Apache 2.0 لائسنس استعمال کرتا ہے اور بلا معاوضہ دستیاب ہے۔ |

---

## ماحول کی ترتیب

ماڈل کمپائلیشن کے لیے Python کے کئی بڑے پیکیجز درکار ہیں (PyTorch، ONNX Runtime GenAI، Transformers)۔ ایک مخصوص ورچوئل ماحول بنائیں تاکہ یہ آپ کے سسٹم Python یا دوسرے پروجیکٹس میں مداخلت نہ کریں۔

```bash
# From the repository root
python -m venv .venv
```

ماحول فعال کریں:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

انحصارات کے حل سے متعلق مسائل سے بچنے کے لیے pip اپ گریڈ کریں:

```bash
python -m pip install --upgrade pip
```

> **مشورہ:** اگر آپ کے پاس پہلے کی لیبز کا `.venv` موجود ہے تو اسے دوبارہ استعمال کر سکتے ہیں۔ بس آگے بڑھنے سے پہلے اسے فعال کرنا یقینی بنائیں۔

---

## تصور: کمپائلیشن کا عمل

Foundry Local کو ONNX فارمیٹ میں ایسے ماڈلز درکار ہیں جن میں ONNX Runtime GenAI کی کنفیگریشن موجود ہو۔ Hugging Face پر موجود زیادہ تر اوپن سورس ماڈلز PyTorch یا Safetensors وزنوں کی صورت میں تقسیم کیے جاتے ہیں، اس لیے انہیں تبدیل کرنا ضروری ہے۔

![حسبِ ضرورت ماڈل کمپائلیشن کا عمل](../../../images/custom-model-pipeline.svg)

### Model Builder کیا کرتا ہے؟

1. **ڈاؤن لوڈ کرتا ہے** Hugging Face سے ماخذ ماڈل (یا اسے مقامی راستے سے پڑھتا ہے).
2. **تبدیل کرتا ہے** PyTorch یا / Safetensors وزنوں کو ONNX فارمیٹ میں۔
3. **کوانٹائز کرتا ہے** ماڈل کو کم precision میں (مثلاً int4،) تاکہ میموری کا استعمال کم اور تھروپٹ بہتر ہو۔
4. **تیار کرتا ہے** ONNX Runtime GenAI کنفیگریشن، (`genai_config.json`)چیٹ ٹیمپلیٹ، (`chat_template.jinja`)اور ٹوکنائزر کی تمام فائلیں تاکہ Foundry Local ماڈل کو لوڈ اور فراہم کر سکے۔

### ONNX Runtime GenAI Model Builder بمقابلہ Microsoft Olive

آپ کو **Microsoft Olive** کا ذکر ماڈل کی بہتری کے متبادل ٹول کے طور پر مل سکتا ہے۔ دونوں ٹولز ONNX ماڈلز تیار کر سکتے ہیں، لیکن ان کے مقاصد اور فوائد و نقصانات مختلف ہیں:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **پیکیج** | `onnxruntime-genai` | `olive-ai` |
| **بنیادی مقصد** | ONNX Runtime GenAI inference کے لیے جنریٹو AI ماڈلز کو تبدیل اور کوانٹائز کرنا | ماڈل کی بہتری کا مکمل فریم ورک، جو متعدد بیک اینڈز اور ہارڈویئر اہداف کی معاونت کرتا ہے |
| **استعمال میں آسانی** | ایک کمانڈ — تبدیلی اور کوانٹائزیشن ایک ہی مرحلے میں | ورک فلو پر مبنی — YAML کے ذریعے ترتیب دی جانے والی متعدد مراحل کی پائپ لائنز/JSON |
| **آؤٹ پٹ فارمیٹ** | ONNX Runtime GenAI فارمیٹ | ورک فلو کے مطابق عمومی ONNX، ONNX Runtime GenAI یا دیگر فارمیٹس |
| **ہارڈویئر کے اہداف** | CPU، CUDA، DirectML، TensorRT RTX، WebGPU | CPU، CUDA، DirectML، TensorRT، Qualcomm QNN اور دیگر |
| **کوانٹائزیشن کے اختیارات** | int4، int8، fp16، fp32 | int4 (AWQ، GPTQ، RTN)، int8، fp16، نیز گراف کی بہتری اور ہر لیئر کی ٹیوننگ |
| **ماڈل کا دائرہ** | جنریٹو AI ماڈلز (LLMs، SLMs) | کوئی بھی ONNX میں تبدیل کیے جانے کے قابل ماڈل (وژن، NLP، آڈیو، ملٹی موڈل) |
| **بہترین استعمال** | مقامی inference کے لیے کسی ایک ماڈل کی فوری کمپائلیشن | باریک بینی سے بہتری پر قابو درکار رکھنے والی پروڈکشن پائپ لائنز |
| **انحصارات کا حجم** | درمیانہ (PyTorch، Transformers، ONNX Runtime) | زیادہ (اس میں Olive فریم ورک اور ہر ورک فلو کے لیے اختیاری اضافی پیکیجز شامل ہیں) |
| **Foundry Local کے ساتھ انضمام** | مطابقت پذیر اثاثوں اور رجسٹریشن کی ضرورت ہے | منتخب ترکیب اور آؤٹ پٹ فارمیٹ پر منحصر ہے |

> **نوٹ:** Model Builder کا آؤٹ پٹ اور ہارڈویئر کی معاونت ورژن اور ماڈل کے لحاظ سے مختلف ہوتی ہے۔ موجودہ [Foundry Local compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) میں Olive استعمال ہوتا ہے؛ تازہ ترین تبدیلی کے طریقے کے لیے اسے اور [Olive documentation](https://microsoft.github.io/Olive/) دیکھیں۔ کمپائلیشن گائیڈ میں منسلک ترکیبوں کا ذخیرہ جانچ کے وقت دستیاب نہیں تھا۔

> **نوٹ:** اس لیب میں Qwen3 کی تبدیلی اور اس کے بعد کی رجسٹریشن کی موجودہ ٹولز کے ساتھ مکمل عمل میں دوبارہ توثیق نہیں کی گئی۔ اگر یہ ناکام ہوں تو موجودہ Foundry Local compilation guide اور اس میں معاون ترکیب استعمال کریں۔

---

## لیب کی مشقیں

### مشق 1: ONNX Runtime GenAI Model Builder انسٹال کریں

ONNX Runtime GenAI پیکیج انسٹال کریں، جس میں model builder ٹول شامل ہے:

```bash
pip install onnxruntime-genai
```

تصدیق کریں کہ model builder دستیاب ہے:

```bash
python -m onnxruntime_genai.models.builder --help
```

آپ کو مدد کا آؤٹ پٹ نظر آنا چاہیے، جس میں ایسے پیرامیٹرز کی فہرست ہو جیسے `-m` (ماڈل کا نام), `-o` (آؤٹ پٹ کا راستہ), `-p` (precision)، اور `-e` (execution provider).

> **نوٹ:** Model Builder کا انحصار PyTorch، Transformers، ONNX IR اور دیگر پیکیجز پر ہے۔ ممکن ہے کہ صرف `onnxruntime-genai` پیکیج سے builder کے یہ انحصارات انسٹال نہ ہوں۔ اگر مدد کی کمانڈ کسی غائب ماڈیول کی اطلاع دے تو اپنے منظور شدہ پیکیج ماخذ سے مطلوبہ انحصارات انسٹال کریں اور دوبارہ کوشش کریں۔

ماڈلز صرف ایسے ذرائع سے ڈاؤن لوڈ کریں جن پر آپ اعتماد کرتے ہیں، اور ان کے لائسنس ضرور دیکھیں۔ Builder کا `hf_remote=true` اختیار ماڈل کے فراہم کردہ کوڈ کو چلنے دیتا ہے؛ اسے غیر فعال رہنے دیں، الا یہ کہ آپ نے اس کوڈ کا جائزہ لے کر اس پر اعتماد کر لیا ہو۔ دیکھیے [builder documentation](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### مشق 2: Qwen3-0.6B کو CPU کے لیے کمپائل کریں

درج ذیل کمانڈ چلائیں تاکہ Hugging Face سے Qwen3-0.6B ماڈل ڈاؤن لوڈ ہو اور int4 کوانٹائزیشن کے ساتھ CPU inference کے لیے کمپائل ہو:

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

#### ہر پیرامیٹر کا کام

| پیرامیٹر | مقصد | استعمال شدہ قدر |
|-----------|---------|------------|
| `-m` | Hugging Face ماڈل ID یا مقامی ڈائریکٹری کا راستہ | `Qwen/Qwen3-0.6B` |
| `-o` | وہ ڈائریکٹری جہاں کمپائل شدہ ONNX ماڈل محفوظ ہوگا | `models/qwen3` |
| `-p` | کمپائلیشن کے دوران لاگو کی جانے والی کوانٹائزیشن precision | `int4` |
| `-e` | ONNX Runtime execution provider (ہدف ہارڈویئر) | `cpu` |
| `--extra_options hf_token=false` | Hugging Face کی توثیق چھوڑ دیتا ہے (عوامی ماڈلز کے لیے ٹھیک ہے) | `hf_token=false` |

کمپائلیشن کا وقت اور میموری کا استعمال ہارڈویئر، ماڈل اور builder کے ورژن پر منحصر ہے۔

کمانڈ مکمل ہونے پر آپ کو ایک `models/qwen3` ڈائریکٹری نظر آنی چاہیے جس میں کمپائل شدہ ماڈل کی فائلیں ہوں۔ آؤٹ پٹ کی تصدیق کریں:

```bash
ls models/qwen3
```

دیکھیں کہ `genai_config.json`، ONNX ماڈل کے اثاثے اور ٹوکنائزر کی کنفیگریشن موجود ہیں۔ نام اور معاون فائلیں ماڈل اور builder کے ورژن کے لحاظ سے مختلف ہو سکتی ہیں۔

---

### مشق 3: GPU کے لیے کمپائل کریں (اختیاری)

اگر آپ کے پاس CUDA کی معاونت والا NVIDIA GPU ہے تو تیز تر inference کے لیے GPU کے لحاظ سے بہتر بنایا گیا ورژن کمپائل کر سکتے ہیں:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **نوٹ:** GPU کمپائلیشن کے لیے `onnxruntime-gpu` اور درست CUDA انسٹالیشن درکار ہے۔ اگر یہ دستیاب نہ ہوں تو model builder ایک خرابی کی اطلاع دے گا۔ آپ یہ مشق چھوڑ کر CPU ورژن کے ساتھ جاری رکھ سکتے ہیں۔

#### ہارڈویئر کے لحاظ سے کمپائلیشن کا حوالہ

| ہدف | Execution Provider (`-e`) | تجویز کردہ Precision (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` یا `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` یا `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Precision کے فائدے اور نقصانات

| Precision | حجم | غور طلب باتیں |
|-----------|------|----------------|
| `fp32` | زیادہ بڑا | بنیادی معیار؛ اپنے ہارڈویئر پر موازنہ کریں |
| `fp16` | fp32 سے چھوٹا | اکثر معاون GPU ہارڈویئر کے لیے موزوں |
| `int8` | کم حجم کے وزن | اپنے ماڈل کے معیار اور رفتار کی پیمائش کریں |
| `int4` | کم حجم کے وزن | اپنے ماڈل کے معیار اور رفتار کی پیمائش کریں |

مختلف ماڈلز اور آلات پر کوانٹائزیشن معیار اور کارکردگی کو مختلف انداز میں متاثر کر سکتی ہے۔ اپنے ماڈل اور execution provider کے معاون اختیارات کی کارکردگی جانچیں۔

معاون CUDA کنفیگریشنز کے لیے builder `--extra_options use_cuda_bf16=true` کو بھی ظاہر کرتا ہے، جو BF16 ان پٹ اور آؤٹ پٹ اقسام کے لیے ہے۔ ماڈل اور ورژن کی پابندیوں کے لیے [builder reference](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) دیکھیں؛ BF16 اوپر دی گئی `-p` قدروں کا ہر جگہ قابلِ اطلاق متبادل نہیں ہے۔

---

### مشق 4: ماڈل کی کنفیگریشن کا معائنہ کریں

کمپائل شدہ ڈائریکٹری میں `genai_config.json` اور ماڈل کی ٹوکنائزر اور چیٹ ٹیمپلیٹ فائلیں شامل ہونی چاہئیں۔ درست فائلیں اور ٹیمپلیٹ فارمیٹ ماڈل اور تبدیلی کے ٹول پر منحصر ہیں۔ اگر آؤٹ پٹ مختلف ہو تو [موجودہ compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) دیکھیں۔

#### مرحلہ 1: کمپائل شدہ آؤٹ پٹ کا معائنہ کریں

کمپائل شدہ ماڈل ڈائریکٹری کے مندرجات کی فہرست دیکھیں:

```bash
ls models/qwen3
```

تخلیق شدہ ONNX اثاثے، `genai_config.json`، اور ٹوکنائزر فائلیں دیکھیں۔ چیٹ ٹیمپلیٹ کی الگ فائل موجود ہونا ضروری نہیں۔

#### مرحلہ 2: SDK کیشے کی دریافت کے لیے میٹاڈیٹا بنائیں

موجودہ compilation guide میں `inference_model.json` فائل کے ذریعے کمپائل شدہ ماڈل کا نام رکھا جاتا ہے تاکہ SDK کیشے اسے دریافت کر سکے۔ ریپوزٹری کے روٹ میں `generate_model_metadata.py` **کے نام سے Python اسکرپٹ بنائیں**:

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

ریپوزٹری کے روٹ سے اسکرپٹ چلائیں:

```bash
python generate_model_metadata.py
```

یہ `Name` SDK کیشے کی مثال کے لیے کمپائل شدہ ماڈل کی شناخت کرتا ہے۔ مشق 6 میں CLI رجسٹریشن بھی یہی منفرد نام استعمال کرتی ہے تاکہ اسے کیٹلاگ کے `qwen3-0.6b` ماڈل سے خلط ملط نہ کیا جائے۔

#### مرحلہ 3: کنفیگریشن کی تصدیق کریں

کھولیں `models/qwen3/inference_model.json` اور تصدیق کریں کہ اس میں `Name` فیلڈ موجود ہے۔ ماڈل کی ٹوکنائزر اور چیٹ ٹیمپلیٹ فائلیں اس میٹاڈیٹا سے الگ ہوتی ہیں۔

---

### مشق 5: ماڈل ڈائریکٹری کی ساخت کی تصدیق کریں

Model Builder تمام کمپائل شدہ فائلیں آپ کی متعین کردہ آؤٹ پٹ ڈائریکٹری میں رکھتا ہے۔ تصدیق کریں کہ آخری ساخت درست ہے:

```bash
ls models/qwen3
```

ڈائریکٹری میں اس جیسی فائلیں ہو سکتی ہیں؛ نام اور معاون اثاثے builder اور ماڈل پر منحصر ہیں:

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

CLI کے لیے ایک مطابقت پذیر ڈائریکٹری درکار ہے جس میں `genai_config.json` اور اس کے ماڈل اثاثے موجود ہوں۔

---

### مشق 6: ماڈل کو CLI کے ساتھ رجسٹر کریں

کمپائل شدہ فولڈر کو ایک منفرد ماڈل ID کے ساتھ رجسٹر کریں۔ رجسٹریشن موجودہ فائلوں کا حوالہ دیتی ہے؛ انہیں کیشے میں نقل نہیں کرتی:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

رجسٹر شدہ ماڈل کا معائنہ کریں:

```bash
foundry model info qwen3-workshop:1
```

رجسٹریشن استعمال میں رہنے تک کمپائل شدہ ڈائریکٹری کو اپنی جگہ رہنے دیں۔ `foundry cache cd` کیشے کی ڈائریکٹری تبدیل کرتا ہے؛ ماڈل رجسٹر نہیں کرتا۔

---

### مشق 7: CLI کے ساتھ حسبِ ضرورت ماڈل چلائیں

اپنے رجسٹر کردہ ماڈل آئی ڈی کے ساتھ ایک انٹرایکٹو چیٹ سیشن شروع کریں:

```bash
foundry run qwen3-workshop:1 --verbose
```

یہ `--verbose` فلیگ اضافی تشخیصی معلومات دکھاتا ہے، جو پہلی بار کسی حسبِ ضرورت ماڈل کی جانچ کرتے وقت مفید ہوتی ہیں۔ اگر ماڈل کامیابی سے لوڈ ہو جائے تو آپ کو انٹرایکٹو پرامپٹ نظر آئے گا۔ چند پیغامات بھیج کر دیکھیں:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

سیشن ختم کرنے کے لیے `exit` لکھیں یا دبائیں `Ctrl+C` ۔

> **مسئلے کا حل:** اگر ماڈل لوڈ نہ ہو تو درج ذیل چیزیں دیکھیں:
> - `genai_config.json` فائل ماڈل بلڈر نے بنائی تھی۔
> - کمپائل شدہ فولڈر اب بھی اس راستے پر موجود ہے جو `foundry model register`.
> - ONNX ماڈل فائلیں درست ڈائریکٹری میں ہیں۔
> - ماڈل، رن ٹائم اور منتخب کردہ ایگزیکیوشن پرووائیڈر کے لیے کافی RAM دستیاب ہے۔
> - اگر ماڈل `<think>...</think>` ٹیگز نکالتا ہے تو اس کی معاونت یافتہ سوچ کی ترتیبات کے لیے ماڈل سے متعلق دستاویزات اور چیٹ ٹیمپلیٹ دیکھیں۔

---

### مشق 8: REST API کے ذریعے حسبِ ضرورت ماڈل سے سوال کریں

اگر آپ نے مشق 7 میں انٹرایکٹو سیشن بند کر دیا تھا تو شاید ماڈل اب لوڈ نہ ہو۔ پہلے Foundry Local سروس شروع کریں اور ماڈل لوڈ کریں:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

دیکھیں کہ سروس کس پورٹ پر چل رہی ہے:

```bash
foundry server status
```

پھر ایک درخواست بھیجیں (اگر پورٹ مختلف ہو تو `5273` کی جگہ اپنا اصل پورٹ درج کریں):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows کے لیے نوٹ:** اوپر دیا گیا `curl` کمانڈ bash کا نحو استعمال کرتا ہے۔ Windows پر اس کے بجائے PowerShell کا `Invoke-RestMethod` cmdlet استعمال کریں۔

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

### مشق 9: OpenAI SDK کے ساتھ حسبِ ضرورت ماڈل استعمال کریں

آپ اپنے حسبِ ضرورت ماڈل سے بالکل وہی OpenAI SDK کوڈ استعمال کرکے رابطہ کر سکتے ہیں جو آپ نے پہلے سے شامل ماڈلز کے لیے استعمال کیا تھا (دیکھیں [حصہ 3](part3-sdk-and-apis.md))۔ فرق صرف ماڈل کے نام کا ہے۔

ہر مثال میں `5273` کی جگہ وہ پورٹ درج کریں جس کی اطلاع `foundry server status` نے مشق 8 میں دی تھی۔ درخواست بھیجتے وقت سروس چلتی رہنی چاہیے اور رجسٹر شدہ ماڈل لوڈ ہونا چاہیے۔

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

> **اہم نکتہ:** مطابقت رکھنے والے رجسٹر شدہ ماڈلز ایک ہی مقامی API استعمال کرتے ہیں۔ مختلف ماڈلز میں معاون خصوصیات اور درخواست کے پیرامیٹرز مختلف ہو سکتے ہیں۔

---

### مشق 10: Foundry Local SDK کے ساتھ حسبِ ضرورت ماڈل آزمائیں

CLI میں رجسٹریشن اور SDK کے زیرِ انتظام ماڈل کیٹلاگ، حسبِ ضرورت ماڈل تلاش کرنے کے دو الگ طریقے ہیں۔ SDK کے زیرِ انتظام inference دریافت کرنے کے لیے Python، JavaScript یا C کی# مثالیں [موجودہ کمپائلیشن گائیڈ میں دیکھیں۔](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

SDK کی ماڈل کیش ڈائریکٹری کو اپنے کمپائل شدہ ماڈل کی ڈائریکٹری کی **پیرنٹ** پر سیٹ کریں، کیش شدہ ماڈلز میں سے `qwen3-workshop:1` منتخب کریں اور استعمال کے بعد اسے اَن لوڈ کریں۔ گائیڈ کی مثالوں میں ایک مختلف ماڈل کا نام اور راستہ استعمال کیا گیا ہے، اس لیے اس مشق کے مطابق دونوں تبدیل کریں۔ اس ورکشاپ کے لیے SDK کیش کی دریافت اور Qwen3 کی تبدیلی کی ابتدا سے انتہا تک دوبارہ توثیق نہیں کی گئی ہے۔

---

## کمپائل کرنے کے لیے ماڈل کا انتخاب

اس لیب میں Qwen3-0.6B کو حوالہ جاتی مثال کے طور پر استعمال کیا گیا ہے، کیونکہ یہ چھوٹا ہے، تیزی سے کمپائل ہوتا ہے اور Apache 2.0 لائسنس کے تحت آزادانہ دستیاب ہے۔ تاہم، آپ کئی دوسرے ماڈلز بھی کمپائل کر سکتے ہیں۔ چند تجاویز یہ ہیں:

| ماڈل | Hugging Face ID | پیرامیٹرز | لائسنس | نوٹس |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | بہت چھوٹا، تیز کمپائلیشن، جانچ کے لیے موزوں |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | بہتر معیار، پھر بھی تیزی سے کمپائل ہوتا ہے |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | اعلیٰ معیار، زیادہ RAM درکار ہے |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Hugging Face پر لائسنس کی منظوری درکار ہے |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | اعلیٰ معیار، ڈاؤن لوڈ بڑا اور کمپائلیشن طویل ہے |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | پہلے ہی Foundry Local کیٹلاگ میں موجود ہے (موازنے کے لیے مفید) |

> **لائسنس کی یاد دہانی:** ماڈل استعمال کرنے سے پہلے ہمیشہ Hugging Face پر اس کا لائسنس دیکھیں۔ کچھ ماڈلز، (مثلاً Llama،) ڈاؤن لوڈ سے پہلے آپ سے لائسنس کے معاہدے کی منظوری اور `huggingface-cli login` کے ساتھ تصدیق درکار کرتے ہیں۔

---

## تصورات: حسبِ ضرورت ماڈلز کب استعمال کریں

| صورتِ حال | اپنا ماڈل کیوں کمپائل کریں؟ |
|----------|----------------------|
| **آپ کا مطلوبہ ماڈل کیٹلاگ میں موجود نہیں** | Foundry Local کیٹلاگ میں منتخب ماڈلز شامل ہیں۔ اگر آپ کا مطلوبہ ماڈل فہرست میں نہیں ہے تو اسے خود کمپائل کریں۔ |
| **فائن ٹیون کیے گئے ماڈلز** | اگر آپ نے کسی ماڈل کو مخصوص شعبے کے ڈیٹا پر فائن ٹیون کیا ہے تو آپ کو اپنے وزن خود کمپائل کرنے ہوں گے۔ |
| **کوانٹائزیشن کے مخصوص تقاضے** | آپ ایسی precision یا کوانٹائزیشن حکمتِ عملی چاہ سکتے ہیں جو کیٹلاگ کی طے شدہ ترتیب سے مختلف ہو۔ |
| **ماڈل کے نئے اجرا** | Hugging Face پر نیا ماڈل جاری ہونے کے بعد ممکن ہے کہ وہ ابھی Foundry Local کیٹلاگ میں شامل نہ ہو۔ اسے خود کمپائل کرنے سے آپ کو فوراً رسائی مل جاتی ہے۔ |
| **تحقیق اور تجربہ** | پیداواری استعمال کے لیے انتخاب کرنے سے پہلے مقامی طور پر ماڈل کے مختلف آرکیٹیکچرز، سائز یا ترتیبات آزمانا۔ |

---

## خلاصہ

اس لیب میں آپ نے یہ سیکھا:

| مرحلہ | آپ نے کیا کیا |
|------|-------------|
| 1 | ONNX Runtime GenAI model builder انسٹال کیا |
| 2 | Hugging Face سے `Qwen/Qwen3-0.6B` کو ایک بہتر بنائے گئے ONNX ماڈل میں کمپائل کیا |
| 3 | SDK کیش میں دریافت کے لیے ماڈل میٹاڈیٹا بنایا |
| 4 | کمپائل شدہ ماڈل کو CLI کے ساتھ رجسٹر کیا |
| 5 | CLI کے ذریعے حسبِ ضرورت ماڈل کے ساتھ انٹرایکٹو چیٹ کی |
| 6 | OpenAI سے مطابقت رکھنے والی REST API کے ذریعے ماڈل سے سوال کیا |
| 7 | Python، JavaScript اور C سے رابطہ کیا# اور OpenAI SDK استعمال کیا |
| 8 | حسبِ ضرورت ماڈلز کے لیے موجودہ SDK مثالیں دریافت کیں |

مطابقت رکھنے والے ماڈلز کے لیے معاون آرکیٹیکچر، ONNX Runtime GenAI اثاثے اور مناسب ترتیب درکار ہیں۔ OpenAI سے مطابقت رکھنے والی API کلائنٹس کو مقامی سروس کے ذریعے رجسٹر شدہ ماڈل استعمال کرنے دیتی ہے۔

---

## اہم نکات

| تصور | تفصیل |
|---------|--------|
| ONNX Runtime GenAI Model Builder | ایک ہی کمانڈ میں کوانٹائزیشن کے ساتھ Hugging Face ماڈلز کو ONNX فارمیٹ میں تبدیل کرتا ہے |
| ONNX فارمیٹ | Foundry Local کے لیے ONNX Runtime GenAI کی ترتیب والے ONNX ماڈلز درکار ہیں |
| چیٹ ٹیمپلیٹس | ماڈل کا ٹوکنائزر اور ٹیمپلیٹ بتاتے ہیں کہ پرامپٹس کو کس طرح فارمیٹ کرنا ہے |
| ہارڈویئر اہداف | CPU، NVIDIA GPU (CUDA)، DirectML (Windows GPU)یا WebGPU کے لیے اپنے ہارڈویئر کے مطابق کمپائل کریں |
| کوانٹائزیشن | کم precision (int4) کچھ درستگی کی قیمت پر سائز کم اور رفتار بہتر کرتا ہے؛ fp16 GPU پر اعلیٰ معیار برقرار رکھتا ہے |
| API مطابقت | حسبِ ضرورت ماڈلز وہی OpenAI سے مطابقت رکھنے والی API استعمال کرتے ہیں جو پہلے سے شامل ماڈلز کرتے ہیں |
| Foundry Local SDK | حسبِ ضرورت ماڈل دریافت کرنے کے لیے SDK کی کیش یا مقامی کیٹلاگ ترتیب دیں |

---

## مزید مطالعہ

| وسیلہ | لنک |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local کے حسبِ ضرورت ماڈل کی گائیڈ | [Foundry Local کے لیے ماڈلز کمپائل کریں](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 ماڈل خاندان | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive دستاویزات | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## اگلے مراحل

آگے بڑھیں: [حصہ 11: مقامی ماڈلز کے ساتھ ٹول کالنگ](part11-tool-calling.md) یہ سیکھنے کے لیے کہ اپنے مقامی ماڈلز کو بیرونی فنکشنز کال کرنے کے قابل کیسے بنائیں۔

[← حصہ 9: Whisper سے آواز کی نقل نویسی](part9-whisper-voice-transcription.md) | [حصہ 11: ٹول کالنگ →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->