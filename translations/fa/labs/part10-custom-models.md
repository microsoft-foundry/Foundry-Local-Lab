![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# بخش ۱۰: استفاده از مدل‌های سفارشی یا Hugging Face با Foundry Local

> **هدف:** بررسی چگونگی کامپایل یک مدل سازگار از Hugging Face به قالب ONNX، ثبت آن در Foundry Local و استفاده از CLI و یک API سازگار با OpenAI.

## نمای کلی

Foundry Local با فهرستی از مدل‌های ازپیش‌کامپایل‌شده عرضه می‌شود، اما محدود به این فهرست نیستید. برخی مدل‌های زبانی موجود در [Hugging Face](https://huggingface.co/) یا ذخیره‌شده به‌صورت محلی در PyTorch / قالب Safetensors را می‌توان به یک مدل سازگار با ONNX Runtime GenAI تبدیل کرد. پشتیبانی به معماری مدل، ابزارهای تبدیل و سخت‌افزار مقصد بستگی دارد.

تمرین‌های زیر **ONNX Runtime GenAI Model Builder**. را بررسی می‌کنند. مایکروسافت همچنین [Olive برای کامپایل مدل](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) را مستند کرده و توصیه می‌کند دستورالعمل‌های ویژهٔ مدل را بررسی کنید. فرمان‌های تبدیل و معماری‌های پشتیبانی‌شده ممکن است در نسخه‌های مختلف تغییر کنند.

این آزمایشگاه از **Qwen/Qwen3-0.6B** از Hugging Face به‌عنوان نمونه استفاده می‌کند. این نمونه به بارگیری مدل نیاز دارد و با همهٔ نسخه‌های کنونی Model Builder دوباره اعتبارسنجی نشده است. اگر تبدیل ناموفق بود، پیش از ادامه، [راهنمای کنونی کامپایل Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) و دستورالعمل مدل را بررسی کنید.

---

## اهداف یادگیری

تا پایان این آزمایشگاه می‌توانید:

- توضیح دهید چرا کامپایل مدل سفارشی مفید است و چه زمانی ممکن است به آن نیاز داشته باشید
- ابزار ONNX Runtime GenAI Model Builder را نصب کنید
- یک مدل Hugging Face را با یک فرمان به قالب ONNX بهینه‌شده کامپایل کنید
- پارامترهای کلیدی کامپایل را درک کنید (ارائه‌دهندهٔ اجرا، دقت)
- فرادادهٔ مدل را برای شناسایی در حافظهٔ نهان SDK ایجاد کنید
- یک مدل کامپایل‌شدهٔ سازگار را با CLI مربوط به Foundry Local ثبت کنید
- با استفاده از CLI، ‏REST API و OpenAI SDK روی مدل سفارشی استنتاج اجرا کنید

---

## پیش‌نیازها

| الزامات | جزئیات |
|-------------|---------|
| **Foundry Local CLI** | نصب‌شده و در `PATH` ([بخش ۱](part1-getting-started.md)) |
| **Python 3.11–3.14** | بازهٔ نسخه‌های Python پشتیبانی‌شده در کارگاه؛ ابزار سازنده نیز الزامات نسخهٔ خاص خود را دارد |
| **pip** | مدیر بستهٔ Python |
| **فضای دیسک** | حداقل ۵ گیگابایت فضای خالی برای فایل‌های مدل منبع و کامپایل‌شده |
| **حساب Hugging Face** | برای بارگیری برخی مدل‌ها باید مجوز آن‌ها را بپذیرید. Qwen3-0.6B از مجوز Apache 2.0 استفاده می‌کند و به‌صورت رایگان در دسترس است. |

---

## راه‌اندازی محیط

کامپایل مدل به چند بستهٔ بزرگ Python نیاز دارد (PyTorch، ONNX Runtime GenAI، Transformers). یک محیط مجازی اختصاصی ایجاد کنید تا این بسته‌ها با Python سیستمی یا پروژه‌های دیگر تداخل نداشته باشند.

```bash
# From the repository root
python -m venv .venv
```

محیط را فعال کنید:

**ویندوز (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

برای جلوگیری از مشکلات حل وابستگی‌ها، pip را ارتقا دهید:

```bash
python -m pip install --upgrade pip
```

> **نکته:** اگر از آزمایشگاه‌های قبلی یک `.venv` دارید، می‌توانید دوباره از آن استفاده کنید. فقط مطمئن شوید پیش از ادامه فعال باشد.

---

## مفهوم: خط لولهٔ کامپایل

Foundry Local به مدل‌هایی در قالب ONNX و با پیکربندی ONNX Runtime GenAI نیاز دارد. بیشتر مدل‌های متن‌باز در Hugging Face به‌صورت وزن‌های PyTorch یا Safetensors توزیع می‌شوند؛ بنابراین باید آن‌ها را تبدیل کرد.

![خط لولهٔ کامپایل مدل سفارشی](../../../images/custom-model-pipeline.svg)

### Model Builder چه کاری انجام می‌دهد؟

1. **مدل منبع را** از Hugging Face بارگیری می‌کند (یا آن را از یک مسیر محلی می‌خواند).
2. **وزن‌های** PyTorch / یا Safetensors را به قالب ONNX تبدیل می‌کند.
3. **مدل را به دقت پایین‌تری** کوانتیزه می‌کند (برای مثال int4) تا مصرف حافظه را کاهش دهد و توان عملیاتی را بهبود بخشد.
4. **پیکربندی** ONNX Runtime GenAI، (`genai_config.json`)قالب گفت‌وگو (`chat_template.jinja`)و همهٔ فایل‌های توکن‌ساز را تولید می‌کند تا Foundry Local بتواند مدل را بارگیری و ارائه کند.

### مقایسهٔ ONNX Runtime GenAI Model Builder و Microsoft Olive

ممکن است به **Microsoft Olive** به‌عنوان ابزار جایگزین بهینه‌سازی مدل برخورد کنید. هر دو ابزار می‌توانند مدل‌های ONNX تولید کنند، اما کاربردها و بده‌بستان‌های متفاوتی دارند:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **بسته** | `onnxruntime-genai` | `olive-ai` |
| **هدف اصلی** | تبدیل و کوانتیزه‌کردن مدل‌های هوش مصنوعی مولد برای استنتاج با ONNX Runtime GenAI | چارچوب بهینه‌سازی سرتاسری مدل با پشتیبانی از چندین پس‌زمینه و هدف سخت‌افزاری |
| **سهولت استفاده** | یک فرمان — تبدیل و کوانتیزه‌کردن یک‌مرحله‌ای | مبتنی بر گردش‌کار — خط لوله‌های چندمرحله‌ای قابل پیکربندی با YAML/JSON |
| **قالب خروجی** | قالب ONNX Runtime GenAI | ONNX عمومی، ONNX Runtime GenAI یا قالب‌های دیگر، بسته به گردش‌کار |
| **هدف‌های سخت‌افزاری** | CPU، CUDA، DirectML، TensorRT RTX، WebGPU | CPU، CUDA، DirectML، TensorRT، Qualcomm QNN و موارد دیگر |
| **گزینه‌های کوانتیزه‌سازی** | int4، int8، fp16، fp32 | int4 (AWQ، GPTQ، RTN)، int8، fp16، به‌علاوهٔ بهینه‌سازی‌های گراف و تنظیم لایه‌به‌لایه |
| **دامنهٔ مدل** | مدل‌های هوش مصنوعی مولد (LLMها، SLMها) | هر مدل قابل‌تبدیل به ONNX (بینایی، NLP، صوت، چندوجهی) |
| **مناسب برای** | کامپایل سریع یک مدل برای استنتاج محلی | خط لوله‌های تولیدی که به کنترل دقیق بهینه‌سازی نیاز دارند |
| **حجم وابستگی‌ها** | متوسط (PyTorch، Transformers، ONNX Runtime) | بیشتر (چارچوب Olive و افزونه‌های اختیاری متناسب با هر گردش‌کار را اضافه می‌کند) |
| **یکپارچگی با Foundry Local** | به دارایی‌های سازگار و ثبت نیاز دارد | به دستورالعمل انتخاب‌شده و قالب خروجی بستگی دارد |

> **یادداشت:** خروجی Model Builder و پشتیبانی سخت‌افزاری بسته به نسخه و مدل متفاوت است. راهنمای کنونی [کامپایل Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) از Olive استفاده می‌کند؛ آن و [مستندات Olive](https://microsoft.github.io/Olive/) را برای روش تبدیل به‌روز بررسی کنید. مخزن دستورالعملی که در راهنمای کامپایل به آن پیوند داده شده بود، هنگام بررسی در دسترس نبود.

> **یادداشت:** تبدیل Qwen3 و ثبت بعدی آن در این آزمایشگاه، با ابزارهای کنونی از ابتدا تا انتها دوباره اعتبارسنجی نشده است. اگر با شکست مواجه شدید، از راهنمای کنونی کامپایل Foundry Local و دستورالعمل پشتیبانی‌شدهٔ آن استفاده کنید.

---

## تمرین‌های آزمایشگاه

### تمرین ۱: نصب ONNX Runtime GenAI Model Builder

بستهٔ ONNX Runtime GenAI را که ابزار Model Builder را شامل می‌شود نصب کنید:

```bash
pip install onnxruntime-genai
```

با بررسی در دسترس بودن Model Builder، نصب را تأیید کنید:

```bash
python -m onnxruntime_genai.models.builder --help
```

باید خروجی راهنما را ببینید که پارامترهایی مانند `-m` (نام مدل), `-o` (مسیر خروجی), `-p` (دقت)و `-e` (ارائه‌دهندهٔ اجرا).

> **یادداشت:** Model Builder به PyTorch، Transformers، ONNX IR و بسته‌های دیگری وابسته است. ممکن است خود بستهٔ `onnxruntime-genai` به‌تنهایی این وابستگی‌های سازنده را نصب نکند. اگر فرمان راهنما اعلام کرد ماژولی وجود ندارد، وابستگی‌های لازم را از منبع بستهٔ موردتأییدتان نصب و دوباره امتحان کنید.

مدل‌ها را فقط از منابع مورداعتمادتان بارگیری و مجوزهایشان را بررسی کنید. گزینهٔ `hf_remote=true` سازنده اجازه می‌دهد کدی که مدل فراهم کرده اجرا شود؛ این گزینه را غیرفعال بگذارید، مگر اینکه آن کد را بررسی کرده و به آن اعتماد داشته باشید. به [مستندات سازنده](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### تمرین ۲: کامپایل Qwen3-0.6B برای CPU

فرمان زیر را اجرا کنید تا مدل Qwen3-0.6B از Hugging Face بارگیری و برای استنتاج با CPU و کوانتیزه‌سازی int4 کامپایل شود:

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

#### کاربرد هر پارامتر

| پارامتر | کاربرد | مقدار استفاده‌شده |
|-----------|---------|------------|
| `-m` | شناسهٔ مدل Hugging Face یا مسیر یک پوشهٔ محلی | `Qwen/Qwen3-0.6B` |
| `-o` | پوشه‌ای که مدل ONNX کامپایل‌شده در آن ذخیره می‌شود | `models/qwen3` |
| `-p` | دقت کوانتیزه‌سازی اعمال‌شده هنگام کامپایل | `int4` |
| `-e` | ارائه‌دهندهٔ اجرای ONNX Runtime (سخت‌افزار مقصد) | `cpu` |
| `--extra_options hf_token=false` | از احراز هویت Hugging Face صرف‌نظر می‌کند (برای مدل‌های عمومی مناسب است) | `hf_token=false` |

زمان کامپایل و میزان مصرف حافظه به سخت‌افزار، مدل و نسخهٔ سازنده بستگی دارد.

پس از پایان فرمان، باید پوشهٔ `models/qwen3` حاوی فایل‌های مدل کامپایل‌شده را ببینید. خروجی را بررسی کنید:

```bash
ls models/qwen3
```

وجود `genai_config.json`، دارایی‌های مدل ONNX و پیکربندی توکن‌ساز را بررسی کنید. نام‌ها و فایل‌های پشتیبان ممکن است با توجه به مدل و نسخهٔ سازنده متفاوت باشند.

---

### تمرین ۳: کامپایل برای GPU (اختیاری)

اگر GPU انویدیا با پشتیبانی CUDA دارید، می‌توانید گونه‌ای بهینه‌شده برای GPU کامپایل کنید تا استنتاج سریع‌تر شود:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **یادداشت:** کامپایل GPU به `onnxruntime-gpu` و نصب فعال CUDA نیاز دارد. اگر این موارد فراهم نباشند، Model Builder خطا می‌دهد. می‌توانید از این تمرین صرف‌نظر کنید و با گونهٔ CPU ادامه دهید.

#### مرجع کامپایل ویژهٔ سخت‌افزار

| هدف | ارائه‌دهندهٔ اجرا (`-e`) | دقت پیشنهادی (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU انویدیا | `cuda` | `fp16` یا `int4` |
| DirectML (GPU ویندوز) | `dml` | `fp16` یا `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### بده‌بستان‌های دقت

| دقت | اندازه | ملاحظات |
|-----------|------|----------------|
| `fp32` | بزرگ‌تر | مبنای مقایسه؛ روی سخت‌افزار خودتان بسنجید |
| `fp16` | کوچک‌تر از fp32 | اغلب برای سخت‌افزار GPU پشتیبانی‌شده مناسب است |
| `int8` | وزن‌های کوچک‌تر | کیفیت و سرعت مدل خود را بسنجید |
| `int4` | وزن‌های کوچک‌تر | کیفیت و سرعت مدل خود را بسنجید |

کوانتیزه‌سازی می‌تواند بر کیفیت و کارایی مدل‌ها و دستگاه‌های مختلف به شکل‌های متفاوتی اثر بگذارد. گزینه‌هایی را که مدل و ارائه‌دهندهٔ اجرای شما پشتیبانی می‌کنند محک بزنید.

برای پیکربندی‌های پشتیبانی‌شدهٔ CUDA، سازنده همچنین `--extra_options use_cuda_bf16=true` را برای انواع ورودی و خروجی BF16 ارائه می‌کند. محدودیت‌های مدل و نسخه را در [مرجع سازنده](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) بررسی کنید؛ BF16 جایگزین همگانی برای مقادیر `-p` بالا نیست.

---

### تمرین ۴: بررسی پیکربندی مدل

پوشهٔ کامپایل‌شده باید شامل `genai_config.json` و فایل‌های توکن‌ساز و قالب گفت‌وگوی مدل باشد. فایل‌های دقیق و قالب به مدل و ابزار تبدیل بستگی دارند. اگر خروجی متفاوت است، [راهنمای کنونی کامپایل](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) را بررسی کنید.

#### گام ۱: بررسی خروجی کامپایل‌شده

محتویات پوشهٔ مدل کامپایل‌شده را فهرست کنید:

```bash
ls models/qwen3
```

وجود دارایی‌های ONNX تولیدشده، `genai_config.json`و فایل‌های توکن‌ساز را بررسی کنید. ممکن است فایل جداگانه‌ای برای قالب گفت‌وگو وجود نداشته باشد.

#### گام ۲: ایجاد فراداده برای شناسایی در حافظهٔ نهان SDK

راهنمای کنونی کامپایل از یک فایل `inference_model.json` برای نام‌گذاری مدل کامپایل‌شده جهت شناسایی آن در حافظهٔ نهان SDK استفاده می‌کند. یک اسکریپت Python به نام `generate_model_metadata.py` **در ریشهٔ مخزن ایجاد کنید**:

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

اسکریپت را از ریشهٔ مخزن اجرا کنید:

```bash
python generate_model_metadata.py
```

مقدار `Name` مدل کامپایل‌شده را برای نمونهٔ حافظهٔ نهان SDK مشخص می‌کند. ثبت CLI در تمرین ۶ نیز از این نام یکتا استفاده می‌کند تا با مدل موجود در فهرست `qwen3-0.6b` اشتباه گرفته نشود.

#### گام ۳: تأیید پیکربندی

را باز کنید و مطمئن شوید که شامل فیلد `models/qwen3/inference_model.json` است. فایل‌های توکن‌ساز و قالب گفت‌وگوی مدل از این فراداده جدا هستند. `Name` است.

---

### تمرین ۵: بررسی ساختار پوشهٔ مدل

Model Builder همهٔ فایل‌های کامپایل‌شده را مستقیماً در پوشهٔ خروجی‌ای قرار می‌دهد که مشخص کرده‌اید. بررسی کنید ساختار نهایی درست باشد:

```bash
ls models/qwen3
```

پوشه ممکن است شامل فایل‌هایی مانند موارد زیر باشد؛ نام‌ها و دارایی‌های پشتیبان به سازنده و مدل بستگی دارند:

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

CLI به پوشه‌ای سازگار نیاز دارد که شامل `genai_config.json` و دارایی‌های مدل آن باشد.

---

### تمرین ۶: ثبت مدل با CLI

پوشهٔ کامپایل‌شده را با یک شناسهٔ مدل متمایز ثبت کنید. ثبت به فایل‌های موجود ارجاع می‌دهد و آن‌ها را در حافظهٔ نهان کپی نمی‌کند:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

مدل ثبت‌شده را بررسی کنید:

```bash
foundry model info qwen3-workshop:1
```

تا زمانی که از ثبت استفاده می‌شود، پوشهٔ کامپایل‌شده را در جای خود نگه دارید. `foundry cache cd` مسیر حافظهٔ نهان را تغییر می‌دهد؛ مدل را ثبت نمی‌کند.

---

### تمرین ۷: اجرای مدل سفارشی با CLI

یک نشست گفت‌وگوی تعاملی را با شناسه مدلی که ثبت کردید شروع کنید:

```bash
foundry run qwen3-workshop:1 --verbose
```

پرچم `--verbose` اطلاعات تشخیصی بیشتری نمایش می‌دهد که هنگام آزمایش اولیه یک مدل سفارشی مفید است. اگر مدل با موفقیت بارگذاری شود، یک اعلان تعاملی می‌بینید. چند پیام را امتحان کنید:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

عبارت `exit` را تایپ کنید یا `Ctrl+C` را فشار دهید تا نشست پایان یابد.

> **عیب‌یابی:** اگر مدل بارگذاری نشد، موارد زیر را بررسی کنید:
> - فایل `genai_config.json` توسط ابزار ساخت مدل تولید شده باشد.
> - پوشه کامپایل‌شده همچنان در مسیری باشد که به این مورد داده شده است: `foundry model register`.
> - فایل‌های مدل ONNX در پوشه صحیح باشند.
> - حافظه RAM کافی برای مدل، محیط اجرا و ارائه‌دهنده اجرای انتخاب‌شده در دسترس داشته باشید.
> - اگر مدل برچسب‌های `<think>...</think>` را تولید می‌کند، مستندات اختصاصی مدل و قالب گفت‌وگوی آن را برای تنظیمات تفکر پشتیبانی‌شده بررسی کنید.

---

### تمرین ۸: ارسال درخواست به مدل سفارشی از طریق REST API

اگر از نشست تعاملی تمرین ۷ خارج شده‌اید، ممکن است مدل دیگر بارگذاری‌شده نباشد. ابتدا سرویس Foundry Local را راه‌اندازی و مدل را بارگذاری کنید:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

بررسی کنید سرویس روی کدام پورت اجرا می‌شود:

```bash
foundry server status
```

سپس یک درخواست ارسال کنید (اگر پورت واقعی شما متفاوت است، `5273` را با آن جایگزین کنید):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **نکته مربوط به Windows:** دستور `curl` در بالا از نحو bash استفاده می‌کند. در Windows به‌جای آن از cmdlet `Invoke-RestMethod` در PowerShell که در زیر آمده است استفاده کنید.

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

### تمرین ۹: استفاده از مدل سفارشی با OpenAI SDK

می‌توانید با همان کد OpenAI SDK که برای مدل‌های داخلی استفاده کردید، به مدل سفارشی خود متصل شوید (رجوع کنید به [بخش ۳](part3-sdk-and-apis.md)). تنها تفاوت، نام مدل است.

در هر مثال، `5273` را با پورتی که `foundry server status` در تمرین ۸ گزارش کرده است جایگزین کنید. هنگام ارسال درخواست، سرویس را در حال اجرا و مدل ثبت‌شده را بارگذاری‌شده نگه دارید.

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

> **نکته کلیدی:** مدل‌های ثبت‌شده سازگار از همان API محلی استفاده می‌کنند. قابلیت‌ها و پارامترهای درخواست پشتیبانی‌شده ممکن است در مدل‌های مختلف متفاوت باشند.

---

### تمرین ۱۰: آزمایش مدل سفارشی با Foundry Local SDK

ثبت از طریق CLI و فهرست مدل‌های مدیریت‌شده توسط SDK دو روش مجزا برای یافتن مدل سفارشی هستند. برای بررسی استنتاج مدیریت‌شده توسط SDK، از نمونه‌های Python، JavaScript یا C# در [راهنمای فعلی کامپایل استفاده کنید](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

پوشه حافظه پنهان مدل SDK را روی پوشه **والد** پوشه مدل کامپایل‌شده خود تنظیم کنید، `qwen3-workshop:1` را از میان مدل‌های ذخیره‌شده در حافظه پنهان انتخاب کنید و پس از استفاده آن را از حافظه خارج کنید. نمونه‌های راهنما از نام و مسیر مدل متفاوتی استفاده می‌کنند، پس هر دو را برای این تمرین تغییر دهید. کشف حافظه پنهان SDK و تبدیل Qwen3 برای این کارگاه دوباره به‌صورت سرتاسری اعتبارسنجی نشده‌اند.

---

## انتخاب مدل برای کامپایل

در این آزمایشگاه از Qwen3-0.6B به‌عنوان نمونه مرجع استفاده می‌شود، زیرا کوچک است، سریع کامپایل می‌شود و تحت مجوز Apache 2.0 به‌رایگان در دسترس است. با این حال، می‌توانید بسیاری از مدل‌های دیگر را نیز کامپایل کنید. چند پیشنهاد در ادامه آمده است:

| مدل | شناسه Hugging Face | پارامترها | مجوز | توضیحات |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | ۰٫۶ میلیارد | Apache 2.0 | بسیار کوچک، کامپایل سریع، مناسب برای آزمایش |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | ۱٫۷ میلیارد | Apache 2.0 | کیفیت بهتر و همچنان سریع در کامپایل |
| Qwen3-4B | `Qwen/Qwen3-4B` | ۴ میلیارد | Apache 2.0 | کیفیت بالا، نیازمند RAM بیشتر |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | ۱ میلیارد | Llama 3.2 | نیازمند پذیرش مجوز در Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | ۷ میلیارد | Apache 2.0 | کیفیت بالا، حجم دانلود بیشتر و کامپایل طولانی‌تر |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | ۳٫۸ میلیارد | MIT | از پیش در فهرست Foundry Local موجود است (مناسب برای مقایسه) |

> **یادآوری مجوز:** همیشه پیش از استفاده از مدل، مجوز آن را در Hugging Face بررسی کنید. برخی مدل‌ها (مانند Llama) از شما می‌خواهند پیش از دانلود، توافق‌نامه مجوز را بپذیرید و با `huggingface-cli login` احراز هویت کنید.

---

## مفاهیم: چه زمانی از مدل‌های سفارشی استفاده کنیم

| سناریو | چرا خودتان کامپایل کنید؟ |
|----------|----------------------|
| **مدل موردنیاز شما در فهرست نیست** | فهرست Foundry Local گزینش‌شده است. اگر مدل موردنظر شما در آن نیست، خودتان آن را کامپایل کنید. |
| **مدل‌های ریزتنظیم‌شده** | اگر مدلی را با داده‌های مختص یک حوزه ریزتنظیم کرده‌اید، باید وزن‌های خود را کامپایل کنید. |
| **نیازمندی‌های خاص کوانتیزه‌سازی** | ممکن است به دقت یا راهبرد کوانتیزه‌سازی متفاوتی با پیش‌فرض فهرست نیاز داشته باشید. |
| **انتشار مدل‌های جدیدتر** | وقتی مدل جدیدی در Hugging Face منتشر می‌شود، ممکن است هنوز در فهرست Foundry Local نباشد. با کامپایل آن به دسترسی فوری دست می‌یابید. |
| **پژوهش و آزمایش** | پیش از انتخاب نهایی برای محیط عملیاتی، معماری‌ها، اندازه‌ها یا پیکربندی‌های مختلف مدل را به‌صورت محلی امتحان کنید. |

---

## جمع‌بندی

در این آزمایشگاه آموختید چگونه:

| مرحله | کار انجام‌شده |
|------|-------------|
| 1 | ابزار ساخت مدل ONNX Runtime GenAI را نصب کردید |
| 2 | مدل `Qwen/Qwen3-0.6B` را از Hugging Face به یک مدل بهینه‌شده ONNX کامپایل کردید |
| 3 | فراداده مدل را برای کشف در حافظه پنهان SDK ایجاد کردید |
| 4 | مدل کامپایل‌شده را با CLI ثبت کردید |
| 5 | گفت‌وگوی تعاملی با مدل سفارشی را از طریق CLI اجرا کردید |
| 6 | از طریق REST API سازگار با OpenAI به مدل درخواست ارسال کردید |
| 7 | از Python، JavaScript و C# با استفاده از OpenAI SDK متصل شدید |
| 8 | نمونه‌های فعلی SDK برای مدل‌های سفارشی را بررسی کردید |

مدل‌های سازگار به معماری پشتیبانی‌شده، فایل‌های ONNX Runtime GenAI و پیکربندی مناسب نیاز دارند. API سازگار با OpenAI به کلاینت‌ها امکان می‌دهد از طریق سرویس محلی از یک مدل ثبت‌شده استفاده کنند.

---

## نکات کلیدی

| مفهوم | جزئیات |
|---------|--------|
| ابزار ساخت مدل ONNX Runtime GenAI | مدل‌های Hugging Face را با یک فرمان و همراه با کوانتیزه‌سازی به قالب ONNX تبدیل می‌کند |
| قالب ONNX | Foundry Local به مدل‌های ONNX با پیکربندی ONNX Runtime GenAI نیاز دارد |
| قالب‌های گفت‌وگو | توکن‌ساز و قالب مدل، نحوه قالب‌بندی اعلان‌ها را مشخص می‌کنند |
| سخت‌افزارهای هدف | بسته به سخت‌افزار خود برای CPU، پردازنده گرافیکی NVIDIA (CUDA)، DirectML (پردازنده گرافیکی Windows)، یا WebGPU کامپایل کنید |
| کوانتیزه‌سازی | دقت کمتر (int4) اندازه را کاهش و سرعت را افزایش می‌دهد، اما مقداری از دقت را کم می‌کند؛ fp16 کیفیت بالا را روی پردازنده‌های گرافیکی حفظ می‌کند |
| سازگاری API | مدل‌های سفارشی از همان API سازگار با OpenAI استفاده می‌کنند که مدل‌های داخلی به کار می‌برند |
| Foundry Local SDK | حافظه پنهان یا فهرست محلی SDK را برای کشف مدل سفارشی پیکربندی کنید |

---

## مطالعه بیشتر

| منبع | پیوند |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| راهنمای مدل سفارشی Foundry Local | [کامپایل مدل‌ها برای Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| خانواده مدل‌های Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| مستندات Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## مراحل بعدی

به [بخش ۱۱: فراخوانی ابزار با مدل‌های محلی](part11-tool-calling.md) بروید تا یاد بگیرید چگونه مدل‌های محلی خود را قادر به فراخوانی توابع خارجی کنید.

[← بخش ۹: رونویسی گفتار با Whisper](part9-whisper-voice-transcription.md) | [بخش ۱۱: فراخوانی ابزار →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->