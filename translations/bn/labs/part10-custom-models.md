![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# পর্ব ১০: Foundry Local-এর সঙ্গে কাস্টম বা Hugging Face মডেল ব্যবহার

> **লক্ষ্য:** একটি সামঞ্জস্যপূর্ণ Hugging Face মডেলকে ONNX ফরম্যাটে কম্পাইল করা, সেটিকে Foundry Local-এ নিবন্ধন করা এবং CLI ও OpenAI-সামঞ্জস্যপূর্ণ API ব্যবহার করা শিখুন।

## সংক্ষিপ্ত বিবরণ

Foundry Local-এ আগে থেকে কম্পাইল করা মডেলের একটি ক্যাটালগ রয়েছে, তবে আপনি শুধু সেই তালিকার মধ্যেই সীমাবদ্ধ নন। এখানে উপলভ্য কিছু ভাষার মডেল [Hugging Face](https://huggingface.co/) -এ আছে অথবা স্থানীয়ভাবে PyTorch / Safetensors ফরম্যাটে সংরক্ষিত আছে—এগুলোকে সামঞ্জস্যপূর্ণ ONNX Runtime GenAI মডেলে রূপান্তর করা যায়। সমর্থন নির্ভর করে মডেল আর্কিটেকচার, রূপান্তর টুল এবং লক্ষ্য হার্ডওয়্যারের ওপর।

নিচের অনুশীলনগুলোতে **ONNX Runtime GenAI Model Builder**. Microsoft আরও নথিভুক্ত করেছে [মডেল কম্পাইল করার জন্য Olive](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) এবং বর্তমান, মডেল-নির্দিষ্ট রেসিপি দেখে নেওয়ার পরামর্শ দেয়। রিলিজভেদে রূপান্তর কমান্ড ও সমর্থিত আর্কিটেকচার পরিবর্তিত হতে পারে।

এই ল্যাবে উদাহরণ হিসেবে Hugging Face-এর **Qwen/Qwen3-0.6B** ব্যবহার করা হয়েছে। এই উদাহরণে মডেল ডাউনলোড করতে হবে এবং বর্তমান Model Builder-এর প্রতিটি রিলিজে এটি পুনরায় যাচাই করা হয়নি। রূপান্তর ব্যর্থ হলে, এগিয়ে যাওয়ার আগে বর্তমান [Foundry Local কম্পাইলেশন নির্দেশিকা](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) এবং মডেলটির রেসিপি দেখে নিন।

---

## শেখার লক্ষ্য

এই ল্যাব শেষে আপনি পারবেন:

- কাস্টম মডেল কম্পাইল করা কেন উপযোগী এবং কখন এটি দরকার হতে পারে তা ব্যাখ্যা করতে
- ONNX Runtime GenAI Model Builder ইনস্টল করতে
- একটি মাত্র কমান্ড দিয়ে Hugging Face মডেলকে অপ্টিমাইজ করা ONNX ফরম্যাটে কম্পাইল করতে
- কম্পাইলেশনের গুরুত্বপূর্ণ প্যারামিটারগুলো বুঝতে (এক্সিকিউশন প্রোভাইডার, নির্ভুলতা)
- SDK ক্যাশে মডেল খুঁজে পাওয়ার জন্য মডেল মেটাডেটা তৈরি করতে
- Foundry Local CLI-তে সামঞ্জস্যপূর্ণ কম্পাইল করা মডেল নিবন্ধন করতে
- CLI, REST API এবং OpenAI SDK ব্যবহার করে কাস্টম মডেলের বিরুদ্ধে ইনফারেন্স চালাতে

---

## পূর্বশর্ত

| প্রয়োজনীয়তা | বিস্তারিত |
|-------------|---------|
| **Foundry Local CLI** | ইনস্টল করা এবং আপনার `PATH` ([পর্ব ১](part1-getting-started.md)) |
| **Python 3.11–3.14** | ওয়ার্কশপে সমর্থিত Python সংস্করণ পরিসর; Model Builder-এর নিজস্ব সংস্করণগত শর্তও রয়েছে |
| **pip** | Python প্যাকেজ ম্যানেজার |
| **ডিস্কের জায়গা** | সোর্স এবং কম্পাইল করা মডেল ফাইলের জন্য অন্তত ৫ GB খালি জায়গা |
| **Hugging Face অ্যাকাউন্ট** | কিছু মডেল ডাউনলোড করার আগে আপনাকে লাইসেন্স গ্রহণ করতে হবে। Qwen3-0.6B Apache 2.0 লাইসেন্সের অধীন এবং বিনামূল্যে উপলভ্য। |

---

## পরিবেশ সেটআপ

মডেল কম্পাইল করতে বেশ কয়েকটি বড় Python প্যাকেজ দরকার (PyTorch, ONNX Runtime GenAI, Transformers)। এগুলো যাতে আপনার সিস্টেমের Python বা অন্য প্রকল্পে প্রভাব না ফেলে, সে জন্য আলাদা ভার্চুয়াল এনভায়রনমেন্ট তৈরি করুন।

```bash
# From the repository root
python -m venv .venv
```

এনভায়রনমেন্ট সক্রিয় করুন:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

নির্ভরতা সমাধানের সমস্যা এড়াতে pip আপগ্রেড করুন:

```bash
python -m pip install --upgrade pip
```

> **টিপ:** আগের ল্যাব থেকে আপনার কাছে যদি আগে থেকেই একটি `.venv` থাকে, তবে সেটি আবার ব্যবহার করতে পারেন। এগিয়ে যাওয়ার আগে সেটি সক্রিয় আছে কি না নিশ্চিত করুন।

---

## ধারণা: কম্পাইলেশন প্রক্রিয়া

Foundry Local-এর মডেল ONNX ফরম্যাটে এবং ONNX Runtime GenAI কনফিগারেশনসহ থাকা প্রয়োজন। Hugging Face-এ থাকা অধিকাংশ ওপেন-সোর্স মডেল PyTorch বা Safetensors ওয়েট হিসেবে বিতরণ করা হয়, তাই সেগুলো রূপান্তর করতে হয়।

![কাস্টম মডেল কম্পাইলেশন প্রক্রিয়া](../../../images/custom-model-pipeline.svg)

### Model Builder কী করে?

1. **ডাউনলোড করে** Hugging Face থেকে সোর্স মডেল (অথবা স্থানীয় পাথ থেকে পড়ে).
2. **রূপান্তর করে** PyTorch / Safetensors ওয়েটকে ONNX ফরম্যাটে।
3. **কোয়ান্টাইজ করে** মডেলকে কম বিট-নির্ভুলতায় (যেমন int4-এ) রূপান্তর করে মেমরি ব্যবহার কমায় এবং থ্রুপুট বাড়ায়।
4. **তৈরি করে** ONNX Runtime GenAI কনফিগারেশন (`genai_config.json`), চ্যাট টেমপ্লেট (`chat_template.jinja`)এবং টোকেনাইজারের সব ফাইল, যাতে Foundry Local মডেলটি লোড করে পরিবেশন করতে পারে।

### ONNX Runtime GenAI Model Builder বনাম Microsoft Olive

আপনি **Microsoft Olive** -কে মডেল অপ্টিমাইজেশনের বিকল্প টুল হিসেবে উল্লেখ করতে দেখবেন। দুটি টুলই ONNX মডেল তৈরি করতে পারে, তবে এগুলোর উদ্দেশ্য আলাদা এবং সুবিধা-অসুবিধাও ভিন্ন:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **প্যাকেজ** | `onnxruntime-genai` | `olive-ai` |
| **মূল উদ্দেশ্য** | ONNX Runtime GenAI ইনফারেন্সের জন্য জেনারেটিভ AI মডেল রূপান্তর ও কোয়ান্টাইজ করা | বিভিন্ন ব্যাকএন্ড ও হার্ডওয়্যার লক্ষ্য সমর্থনকারী পূর্ণাঙ্গ মডেল অপ্টিমাইজেশন ফ্রেমওয়ার্ক |
| **ব্যবহারের সহজতা** | একটি কমান্ড—এক ধাপে রূপান্তর ও কোয়ান্টাইজেশন | ওয়ার্কফ্লোভিত্তিক—YAML দিয়ে কনফিগারযোগ্য বহু-ধাপের পাইপলাইন/JSON |
| **আউটপুট ফরম্যাট** | ONNX Runtime GenAI ফরম্যাট | ওয়ার্কফ্লো অনুযায়ী জেনেরিক ONNX, ONNX Runtime GenAI বা অন্যান্য ফরম্যাট |
| **হার্ডওয়্যার লক্ষ্য** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN এবং আরও অনেক কিছু |
| **কোয়ান্টাইজেশনের বিকল্প** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, পাশাপাশি গ্রাফ অপ্টিমাইজেশন ও স্তরভিত্তিক টিউনিং |
| **মডেলের পরিধি** | জেনারেটিভ AI মডেল (LLM, SLM) | ONNX-এ রূপান্তরযোগ্য যেকোনো মডেল (দৃষ্টি, NLP, অডিও, মাল্টিমোডাল) |
| **সবচেয়ে উপযোগী** | স্থানীয় ইনফারেন্সের জন্য দ্রুত একটি মডেল কম্পাইল করতে | সূক্ষ্ম অপ্টিমাইজেশন নিয়ন্ত্রণ প্রয়োজন এমন প্রোডাকশন পাইপলাইনের জন্য |
| **নির্ভরতার পরিমাণ** | মাঝারি (PyTorch, Transformers, ONNX Runtime) | বেশি (এর সঙ্গে Olive ফ্রেমওয়ার্ক এবং ওয়ার্কফ্লো অনুযায়ী ঐচ্ছিক অতিরিক্ত উপাদান যোগ হয়) |
| **Foundry Local-এর সঙ্গে সংযোগ** | সামঞ্জস্যপূর্ণ অ্যাসেট ও নিবন্ধন প্রয়োজন | নির্বাচিত রেসিপি ও আউটপুট ফরম্যাটের ওপর নির্ভরশীল |

> **দ্রষ্টব্য:** Model Builder-এর আউটপুট ও হার্ডওয়্যার সমর্থন সংস্করণ ও মডেলভেদে ভিন্ন হয়। বর্তমান [Foundry Local কম্পাইলেশন নির্দেশিকা](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) -তে Olive ব্যবহার করা হয়েছে; হালনাগাদ রূপান্তর পদ্ধতির জন্য নির্দেশিকাটি এবং [Olive-এর ডকুমেন্টেশন](https://microsoft.github.io/Olive/) দেখুন। যাচাইয়ের সময় কম্পাইলেশন নির্দেশিকায় লিংক করা রেসিপি রিপোজিটরিটি পাওয়া যায়নি।

> **দ্রষ্টব্য:** এই ল্যাবের Qwen3 রূপান্তর এবং পরবর্তী নিবন্ধন বর্তমান টুল দিয়ে শুরু থেকে শেষ পর্যন্ত পুনরায় যাচাই করা হয়নি। ব্যর্থ হলে বর্তমান Foundry Local কম্পাইলেশন নির্দেশিকা এবং সেখানে সমর্থিত রেসিপি ব্যবহার করুন।

---

## ল্যাবের অনুশীলন

### অনুশীলন ১: ONNX Runtime GenAI Model Builder ইনস্টল করুন

Model Builder টুলসহ ONNX Runtime GenAI প্যাকেজটি ইনস্টল করুন:

```bash
pip install onnxruntime-genai
```

Model Builder পাওয়া যাচ্ছে কি না যাচাই করতে ইনস্টলেশন পরীক্ষা করুন:

```bash
python -m onnxruntime_genai.models.builder --help
```

সাহায্য-সংক্রান্ত আউটপুটে এর মতো প্যারামিটারের তালিকা দেখা উচিত: `-m` (মডেলের নাম), `-o` (আউটপুট পাথ), `-p` (নির্ভুলতা), এবং `-e` (এক্সিকিউশন প্রোভাইডার).

> **দ্রষ্টব্য:** Model Builder PyTorch, Transformers, ONNX IR এবং অন্যান্য প্যাকেজের ওপর নির্ভরশীল। শুধু `onnxruntime-genai` প্যাকেজটি ইনস্টল করলে এই Builder-নির্ভরতাগুলো নাও ইনস্টল হতে পারে। help কমান্ডে কোনো মডিউল অনুপস্থিত দেখালে, আপনার অনুমোদিত প্যাকেজ উৎস থেকে প্রয়োজনীয় নির্ভরতাগুলো ইনস্টল করে আবার চেষ্টা করুন।

শুধু বিশ্বস্ত উৎস থেকে মডেল ডাউনলোড করুন এবং লাইসেন্স যাচাই করুন। Builder-এর `hf_remote=true` অপশনটি চালু করলে মডেলের দেওয়া কোড চলতে পারে; কোডটি পর্যালোচনা করে বিশ্বাসযোগ্য বলে নিশ্চিত না হওয়া পর্যন্ত এটি বন্ধ রাখুন। দেখুন [Builder-এর ডকুমেন্টেশন](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### অনুশীলন ২: CPU-এর জন্য Qwen3-0.6B কম্পাইল করুন

Hugging Face থেকে Qwen3-0.6B মডেল ডাউনলোড করে int4 কোয়ান্টাইজেশনসহ CPU ইনফারেন্সের জন্য কম্পাইল করতে নিচের কমান্ডটি চালান:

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

#### প্রতিটি প্যারামিটারের কাজ

| প্যারামিটার | উদ্দেশ্য | ব্যবহৃত মান |
|-----------|---------|------------|
| `-m` | Hugging Face মডেল ID অথবা স্থানীয় ডিরেক্টরির পাথ | `Qwen/Qwen3-0.6B` |
| `-o` | কম্পাইল করা ONNX মডেল যেখানে সংরক্ষিত হবে সেই ডিরেক্টরি | `models/qwen3` |
| `-p` | কম্পাইলেশনের সময় প্রয়োগ করা কোয়ান্টাইজেশন নির্ভুলতা | `int4` |
| `-e` | ONNX Runtime এক্সিকিউশন প্রোভাইডার (লক্ষ্য হার্ডওয়্যার) | `cpu` |
| `--extra_options hf_token=false` | Hugging Face প্রমাণীকরণ এড়িয়ে যায় (পাবলিক মডেলের জন্য উপযুক্ত) | `hf_token=false` |

কম্পাইলেশনের সময় ও মেমরি ব্যবহার হার্ডওয়্যার, মডেল এবং Builder-এর সংস্করণের ওপর নির্ভর করে।

কমান্ডটি সম্পন্ন হলে আপনার একটি `models/qwen3` ডিরেক্টরি দেখা উচিত, যাতে কম্পাইল করা মডেলের ফাইলগুলো রয়েছে। আউটপুট যাচাই করুন:

```bash
ls models/qwen3
```

যাচাই করুন `genai_config.json`, ONNX মডেল অ্যাসেট এবং টোকেনাইজার কনফিগারেশন আছে কি না। মডেল ও Builder-এর সংস্করণভেদে নাম ও সহায়ক ফাইল ভিন্ন হতে পারে।

---

### অনুশীলন ৩: GPU-এর জন্য কম্পাইল করুন (ঐচ্ছিক)

CUDA সমর্থনসহ NVIDIA GPU থাকলে, দ্রুত ইনফারেন্সের জন্য GPU-অপ্টিমাইজ করা একটি সংস্করণ কম্পাইল করতে পারেন:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **দ্রষ্টব্য:** GPU কম্পাইলেশনের জন্য `onnxruntime-gpu` এবং সচল CUDA ইনস্টলেশন দরকার। এগুলো না থাকলে Model Builder ত্রুটি জানাবে। এই অনুশীলনটি এড়িয়ে CPU সংস্করণ নিয়ে এগিয়ে যেতে পারেন।

#### হার্ডওয়্যার-নির্দিষ্ট কম্পাইলেশনের তথ্যসূত্র

| লক্ষ্য | এক্সিকিউশন প্রোভাইডার (`-e`) | প্রস্তাবিত নির্ভুলতা (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` অথবা `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` অথবা `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### নির্ভুলতার হেরফের

| নির্ভুলতা | আকার | বিবেচ্য বিষয় |
|-----------|------|----------------|
| `fp32` | বড় | বেসলাইন; আপনার হার্ডওয়্যারে তুলনা করুন |
| `fp16` | fp32-এর চেয়ে ছোট | প্রায়ই সমর্থিত GPU হার্ডওয়্যারের জন্য উপযোগী |
| `int8` | ওয়েটের আকার ছোট | আপনার মডেলের গুণমান ও গতি পরিমাপ করুন |
| `int4` | ওয়েটের আকার ছোট | আপনার মডেলের গুণমান ও গতি পরিমাপ করুন |

মডেল ও ডিভাইসভেদে কোয়ান্টাইজেশন গুণমান এবং কর্মক্ষমতায় ভিন্ন প্রভাব ফেলতে পারে। আপনার মডেল ও এক্সিকিউশন প্রোভাইডার যে বিকল্পগুলো সমর্থন করে, সেগুলোর বেঞ্চমার্ক করুন।

সমর্থিত CUDA কনফিগারেশনে Builder-এ `--extra_options use_cuda_bf16=true` BF16 ইনপুট ও আউটপুট টাইপের জন্যও রয়েছে। মডেল ও সংস্করণের সীমাবদ্ধতা জানতে [Builder-এর রেফারেন্স](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) দেখুন; BF16 সব ক্ষেত্রে উপরের `-p` মানগুলোর বিকল্প নয়।

---

### অনুশীলন ৪: মডেল কনফিগারেশন পরিদর্শন করুন

কম্পাইল করা ডিরেক্টরিতে `genai_config.json` এবং মডেলটির টোকেনাইজার ও চ্যাট-টেমপ্লেট ফাইল থাকা উচিত। নির্দিষ্ট ফাইল এবং টেমপ্লেটের ফরম্যাট মডেল ও রূপান্তর টুলের ওপর নির্ভর করে। আউটপুট আলাদা হলে [বর্তমান কম্পাইলেশন নির্দেশিকা](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) দেখুন।

#### ধাপ ১: কম্পাইল করা আউটপুট পরীক্ষা করুন

কম্পাইল করা মডেল ডিরেক্টরির বিষয়বস্তুর তালিকা দেখুন:

```bash
ls models/qwen3
```

তৈরি হওয়া ONNX অ্যাসেটগুলো, `genai_config.json`এবং টোকেনাইজার ফাইল আছে কি না দেখুন। আলাদা চ্যাট-টেমপ্লেট ফাইল নাও থাকতে পারে।

#### ধাপ ২: SDK ক্যাশে মডেল খুঁজে পাওয়ার জন্য মেটাডেটা তৈরি করুন

বর্তমান কম্পাইলেশন নির্দেশিকায় SDK ক্যাশে মডেল শনাক্ত করার জন্য `inference_model.json` ফাইল ব্যবহার করে কম্পাইল করা মডেলের নাম দেওয়া হয়। রিপোজিটরির রুটে `generate_model_metadata.py` **নামে একটি Python স্ক্রিপ্ট তৈরি করুন**:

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

রিপোজিটরির রুট থেকে স্ক্রিপ্টটি চালান:

```bash
python generate_model_metadata.py
```

এই `Name` SDK ক্যাশে উদাহরণের জন্য কম্পাইল করা মডেলটি শনাক্ত করে। ক্যাটালগের `qwen3-0.6b` মডেলের সঙ্গে গুলিয়ে ফেলা এড়াতে অনুশীলন ৬-এ CLI নিবন্ধনের সময়ও এই অনন্য নামটি ব্যবহার করা হবে।

#### ধাপ ৩: কনফিগারেশন যাচাই করুন

খুলে নিশ্চিত করুন যে এতে `models/qwen3/inference_model.json` ফিল্ডটি আছে। মডেলের টোকেনাইজার ও চ্যাট-টেমপ্লেট ফাইলগুলো এই মেটাডেটা থেকে আলাদা। `Name` ফিল্ডটি আছে। মডেলের টোকেনাইজার ও চ্যাট-টেমপ্লেট ফাইলগুলো এই মেটাডেটা থেকে আলাদা।

---

### অনুশীলন ৫: মডেল ডিরেক্টরির কাঠামো যাচাই করুন

Model Builder আপনার নির্দিষ্ট করা আউটপুট ডিরেক্টরিতে সরাসরি কম্পাইল করা সব ফাইল রাখে। চূড়ান্ত কাঠামো সঠিক দেখাচ্ছে কি না যাচাই করুন:

```bash
ls models/qwen3
```

ডিরেক্টরিতে এ ধরনের ফাইল থাকতে পারে; নাম ও সহায়ক অ্যাসেট Builder এবং মডেলের ওপর নির্ভর করে:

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

CLI-এর জন্য `genai_config.json` এবং মডেলের অ্যাসেটসহ একটি সামঞ্জস্যপূর্ণ ডিরেক্টরি প্রয়োজন।

---

### অনুশীলন ৬: CLI-তে মডেল নিবন্ধন করুন

আলাদা মডেল ID ব্যবহার করে কম্পাইল করা ফোল্ডারটি নিবন্ধন করুন। নিবন্ধনে বিদ্যমান ফাইলগুলোকে নির্দেশ করা হয়; সেগুলো ক্যাশে কপি করা হয় না:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

নিবন্ধিত মডেলটি পরীক্ষা করুন:

```bash
foundry model info qwen3-workshop:1
```

নিবন্ধনটি ব্যবহৃত হওয়ার সময় কম্পাইল করা ডিরেক্টরিটি যথাস্থানে রাখুন। `foundry cache cd` ক্যাশে ডিরেক্টরি বদলায়; এটি মডেল নিবন্ধন করে না।

---

### অনুশীলন ৭: CLI দিয়ে কাস্টম মডেল চালান

আপনার নিবন্ধিত মডেল আইডি দিয়ে মডেলটির সঙ্গে একটি ইন্টার‌্যাক্টিভ চ্যাট সেশন শুরু করুন:

```bash
foundry run qwen3-workshop:1 --verbose
```

এই `--verbose` ফ্ল্যাগটি অতিরিক্ত ডায়াগনস্টিক তথ্য দেখায়, যা প্রথমবার কাস্টম মডেল পরীক্ষা করার সময় সহায়ক। মডেলটি সফলভাবে লোড হলে একটি ইন্টার‌্যাক্টিভ প্রম্পট দেখতে পাবেন। কয়েকটি বার্তা পাঠিয়ে দেখুন:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

সেশন শেষ করতে টাইপ করুন `exit` অথবা চাপুন `Ctrl+C` ।

> **সমস্যা সমাধান:** মডেলটি লোড না হলে নিচের বিষয়গুলো পরীক্ষা করুন:
> - `genai_config.json` ফাইলটি মডেল বিল্ডার দিয়ে তৈরি করা হয়েছে।
> - কম্পাইল করা ফোল্ডারটি এখনও `foundry model register`.
> - ONNX মডেল ফাইলগুলো সঠিক ডিরেক্টরিতে রয়েছে।
> - মডেল, রানটাইম এবং নির্বাচিত এক্সিকিউশন প্রোভাইডারের জন্য পর্যাপ্ত RAM খালি আছে।
> - মডেলটি যদি `<think>...</think>` ট্যাগ তৈরি করে, তাহলে সমর্থিত থিংকিং সেটিংসের জন্য মডেল-নির্দিষ্ট ডকুমেন্টেশন ও চ্যাট টেমপ্লেট পরীক্ষা করুন।

---

### অনুশীলন ৮: REST API-এর মাধ্যমে কাস্টম মডেলকে প্রশ্ন করুন

অনুশীলন ৭-এ ইন্টার‌্যাক্টিভ সেশন থেকে বেরিয়ে এসে থাকলে মডেলটি আর লোড করা নাও থাকতে পারে। প্রথমে Foundry Local পরিষেবা চালু করুন এবং মডেলটি লোড করুন:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

পরিষেবাটি কোন পোর্টে চলছে তা পরীক্ষা করুন:

```bash
foundry server status
```

এরপর একটি অনুরোধ পাঠান (প্রতিস্থাপন করুন `5273` আপনার প্রকৃত পোর্ট দিয়ে, যদি সেটি ভিন্ন হয়):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows-সংক্রান্ত নোট:** উপরের `curl` কমান্ডটিতে bash-এর সিনট্যাক্স ব্যবহার করা হয়েছে। Windows-এ এর পরিবর্তে নিচের PowerShell `Invoke-RestMethod` cmdlet ব্যবহার করুন।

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

### অনুশীলন ৯: OpenAI SDK-এর সঙ্গে কাস্টম মডেল ব্যবহার করুন

বিল্ট-ইন মডেলগুলোর জন্য ব্যবহৃত একই OpenAI SDK কোড দিয়েই আপনি আপনার কাস্টম মডেলের সঙ্গে সংযোগ করতে পারেন (দেখুন [পর্ব ৩](part3-sdk-and-apis.md))। পার্থক্য শুধু মডেলের নামে।

প্রতিটি উদাহরণে `5273` দিয়ে প্রতিস্থাপন করুন, যে পোর্টটি `foundry server status` অনুশীলন ৮-এ জানিয়েছে। অনুরোধ পাঠানোর সময় পরিষেবাটি চালু রাখুন এবং নিবন্ধিত মডেলটি লোড করা রাখুন।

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

> **মূল কথা:** সামঞ্জস্যপূর্ণ নিবন্ধিত মডেলগুলো একই লোকাল API ব্যবহার করে। বিভিন্ন মডেলে ভিন্ন ভিন্ন ফিচার ও অনুরোধের প্যারামিটার সমর্থিত হতে পারে।

---

### অনুশীলন ১০: Foundry Local SDK দিয়ে কাস্টম মডেল পরীক্ষা করুন

CLI-তে নিবন্ধন করা এবং SDK-পরিচালিত মডেল ক্যাটালগ ব্যবহার করা—কাস্টম মডেল খুঁজে পাওয়ার দুটি আলাদা উপায়। SDK-পরিচালিত ইনফারেন্স সম্পর্কে জানতে Python, JavaScript বা C-এর# উদাহরণগুলো [বর্তমান কম্পাইলেশন গাইডে](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

SDK-এর model-cache ডিরেক্টরিটি **প্যারেন্ট** হিসেবে সেট করুন (আপনার কম্পাইল করা মডেল ডিরেক্টরির), ক্যাশ করা মডেলগুলোর মধ্যে থেকে `qwen3-workshop:1` নির্বাচন করুন এবং ব্যবহারের পরে সেটি আনলোড করুন। গাইডের উদাহরণগুলোতে ভিন্ন মডেলের নাম ও পাথ ব্যবহার করা হয়েছে, তাই এই অনুশীলনের জন্য দুটিই মানিয়ে নিন। এই কর্মশালার জন্য SDK ক্যাশ থেকে মডেল খোঁজা এবং Qwen3 রূপান্তর শুরু থেকে শেষ পর্যন্ত পুনরায় যাচাই করা হয়নি।

---

## কম্পাইল করার জন্য একটি মডেল বেছে নেওয়া

এই ল্যাবে রেফারেন্স উদাহরণ হিসেবে Qwen3-0.6B ব্যবহার করা হয়েছে, কারণ এটি আকারে ছোট, দ্রুত কম্পাইল হয় এবং Apache 2.0 লাইসেন্সের অধীনে অবাধে পাওয়া যায়। তবে আরও অনেক মডেল কম্পাইল করা যায়। কয়েকটি পরামর্শ:

| মডেল | Hugging Face ID | প্যারামিটার | লাইসেন্স | নোট |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | খুব ছোট, দ্রুত কম্পাইল হয়, পরীক্ষার জন্য উপযোগী |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | আরও ভালো মান, তবুও দ্রুত কম্পাইল হয় |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | উন্নত মান, বেশি RAM প্রয়োজন |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Hugging Face-এ লাইসেন্স গ্রহণ করতে হবে |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | উচ্চ মান, ডাউনলোড বড় এবং কম্পাইল হতে বেশি সময় লাগে |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | ইতিমধ্যেই Foundry Local ক্যাটালগে রয়েছে (তুলনার জন্য উপযোগী) |

> **লাইসেন্স-সংক্রান্ত স্মরণিকা:** ব্যবহারের আগে Hugging Face-এ মডেলটির লাইসেন্স অবশ্যই পরীক্ষা করুন। কিছু মডেলের ক্ষেত্রে (যেমন Llama) লাইসেন্স চুক্তি গ্রহণ করতে হবে এবং ডাউনলোডের আগে `huggingface-cli login` এর মাধ্যমে প্রমাণীকরণ করতে হবে।

---

## ধারণা: কখন কাস্টম মডেল ব্যবহার করবেন

| পরিস্থিতি | নিজে কম্পাইল করবেন কেন? |
|----------|----------------------|
| **আপনার প্রয়োজনীয় মডেলটি ক্যাটালগে নেই** | Foundry Local ক্যাটালগে বাছাই করা মডেল রয়েছে। আপনার কাঙ্ক্ষিত মডেল তালিকাভুক্ত না থাকলে নিজেই সেটি কম্পাইল করুন। |
| **ফাইন-টিউন করা মডেল** | ডোমেইন-নির্দিষ্ট ডেটায় কোনো মডেল ফাইন-টিউন করে থাকলে, আপনাকে নিজস্ব ওয়েট কম্পাইল করতে হবে। |
| **নির্দিষ্ট কোয়ান্টাইজেশন-সংক্রান্ত প্রয়োজন** | ক্যাটালগের ডিফল্ট সেটিংসের চেয়ে ভিন্ন প্রিসিশন বা কোয়ান্টাইজেশন কৌশল আপনার প্রয়োজন হতে পারে। |
| **নতুন মডেল রিলিজ** | Hugging Face-এ নতুন কোনো মডেল প্রকাশিত হলে সেটি তখনও Foundry Local ক্যাটালগে নাও থাকতে পারে। নিজে কম্পাইল করলে সঙ্গে সঙ্গেই সেটি ব্যবহার করতে পারবেন। |
| **গবেষণা ও পরীক্ষা-নিরীক্ষা** | প্রোডাকশনের জন্য কোনোটি বেছে নেওয়ার আগে স্থানীয়ভাবে বিভিন্ন মডেল আর্কিটেকচার, আকার বা কনফিগারেশন পরীক্ষা করা। |

---

## সারসংক্ষেপ

এই ল্যাবে আপনি শিখেছেন কীভাবে:

| ধাপ | আপনি যা করেছেন |
|------|-------------|
| 1 | ONNX Runtime GenAI model builder ইনস্টল করেছেন |
| 2 | Hugging Face থেকে `Qwen/Qwen3-0.6B` একটি অপ্টিমাইজ করা ONNX মডেলে কম্পাইল করেছেন |
| 3 | SDK ক্যাশ থেকে মডেল খুঁজে পাওয়ার জন্য মডেল মেটাডেটা তৈরি করেছেন |
| 4 | CLI-তে কম্পাইল করা মডেল নিবন্ধন করেছেন |
| 5 | CLI-এর মাধ্যমে কাস্টম মডেল দিয়ে ইন্টার‌্যাক্টিভ চ্যাট করেছেন |
| 6 | OpenAI-সামঞ্জস্যপূর্ণ REST API-এর মাধ্যমে মডেলকে প্রশ্ন করেছেন |
| 7 | Python, JavaScript ও C থেকে সংযোগ করেছেন# OpenAI SDK ব্যবহার করে |
| 8 | কাস্টম মডেলের জন্য বর্তমান SDK উদাহরণগুলো দেখেছেন |

সামঞ্জস্যপূর্ণ মডেলের জন্য সমর্থিত আর্কিটেকচার, ONNX Runtime GenAI অ্যাসেট এবং উপযুক্ত কনফিগারেশন প্রয়োজন। OpenAI-সামঞ্জস্যপূর্ণ API-এর মাধ্যমে ক্লায়েন্টরা লোকাল পরিষেবায় নিবন্ধিত মডেল ব্যবহার করতে পারে।

---

## মূল বিষয়গুলো

| ধারণা | বিস্তারিত |
|---------|--------|
| ONNX Runtime GenAI Model Builder | একটি কমান্ডেই কোয়ান্টাইজেশনসহ Hugging Face মডেলকে ONNX ফরম্যাটে রূপান্তর করে |
| ONNX ফরম্যাট | Foundry Local-এর জন্য ONNX Runtime GenAI কনফিগারেশনসহ ONNX মডেল প্রয়োজন |
| চ্যাট টেমপ্লেট | মডেলের টোকেনাইজার ও টেমপ্লেট প্রম্পট কীভাবে ফরম্যাট করতে হবে তা নির্ধারণ করে |
| হার্ডওয়্যার টার্গেট | CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU)অথবা WebGPU-এর জন্য কম্পাইল করুন—আপনার হার্ডওয়্যারের ওপর নির্ভর করে |
| কোয়ান্টাইজেশন | কম প্রিসিশন (int4) কিছুটা নির্ভুলতা কমানোর বিনিময়ে আকার ছোট করে এবং গতি বাড়ায়; fp16 GPU-তে উচ্চ মান বজায় রাখে |
| API সামঞ্জস্য | কাস্টম মডেলগুলো বিল্ট-ইন মডেলের মতো একই OpenAI-সামঞ্জস্যপূর্ণ API ব্যবহার করে |
| Foundry Local SDK | কাস্টম মডেল খুঁজে পেতে SDK-এর ক্যাশ বা লোকাল ক্যাটালগ কনফিগার করুন |

---

## আরও পড়ুন

| রিসোর্স | লিংক |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local কাস্টম মডেল গাইড | [Foundry Local-এর জন্য মডেল কম্পাইল করুন](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 মডেল পরিবার | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive ডকুমেন্টেশন | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## পরবর্তী ধাপ

এগিয়ে যান [পর্ব ১১: লোকাল মডেল দিয়ে টুল কলিং](part11-tool-calling.md) আপনার লোকাল মডেলগুলোকে কীভাবে বাহ্যিক ফাংশন কল করতে সক্ষম করবেন তা জানতে।

[← পর্ব ৯: Whisper দিয়ে ভয়েস ট্রান্সক্রিপশন](part9-whisper-voice-transcription.md) | [পর্ব ১১: টুল কলিং →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->