![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ផ្នែកទី 10៖ ការប្រើម៉ូដែលផ្ទាល់ខ្លួន ឬម៉ូដែល Hugging Face ជាមួយ Foundry Local

> **គោលបំណង:** ស្វែងយល់ពីរបៀបចងក្រងម៉ូដែល Hugging Face ដែលឆបគ្នាទៅជាទម្រង់ ONNX ចុះបញ្ជីវាជាមួយ Foundry Local ហើយប្រើ CLI និង API ដែលឆបគ្នាជាមួយ OpenAI។

## ទិដ្ឋភាពទូទៅ

Foundry Local ភ្ជាប់មកជាមួយកាតាឡុកម៉ូដែលដែលបានចងក្រងជាមុន ប៉ុន្តែអ្នកមិនត្រូវបានកំណត់ត្រឹមបញ្ជីនោះទេ។ ម៉ូដែលភាសាមួយចំនួនដែលមាននៅលើ [Hugging Face](https://huggingface.co/) ឬរក្សាទុកក្នុងមូលដ្ឋានជាទម្រង់ PyTorch / Safetensors អាចបម្លែងទៅជាម៉ូដែល ONNX Runtime GenAI ដែលឆបគ្នាបាន។ ការគាំទ្រអាស្រ័យលើស្ថាបត្យកម្មម៉ូដែល ឧបករណ៍បម្លែង និងផ្នែករឹងគោលដៅ។

លំហាត់ខាងក្រោមស្វែងយល់អំពី **ONNX Runtime GenAI Model Builder**. Microsoft ក៏មានឯកសារអំពី [Olive សម្រាប់ការចងក្រងម៉ូដែលផងដែរ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ហើយណែនាំឱ្យពិនិត្យមើលរូបមន្តជាក់លាក់តាមម៉ូដែលបច្ចុប្បន្ន។ ពាក្យបញ្ជាបម្លែង និងស្ថាបត្យកម្មដែលគាំទ្រអាចប្រែប្រួលតាមកំណែ។

មន្ទីរពិសោធន៍នេះប្រើ **Qwen/Qwen3-0.6B** ពី Hugging Face ជាឧទាហរណ៍។ ឧទាហរណ៍នេះតម្រូវឱ្យទាញយកម៉ូដែល ហើយមិនទាន់ត្រូវបានផ្ទៀងផ្ទាត់ឡើងវិញជាមួយកំណែ model-builder បច្ចុប្បន្នទាំងអស់ទេ។ ប្រសិនបើការបម្លែងបរាជ័យ សូមពិគ្រោះជាមួយ [មគ្គុទ្ទេសក៍ចងក្រងរបស់ Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) បច្ចុប្បន្ន និងរូបមន្តរបស់ម៉ូដែល មុនពេលបន្ត។

---

## គោលបំណងសិក្សា

នៅចុងបញ្ចប់នៃមន្ទីរពិសោធន៍នេះ អ្នកនឹងអាច៖

- ពន្យល់ពីមូលហេតុដែលការចងក្រងម៉ូដែលផ្ទាល់ខ្លួនមានប្រយោជន៍ និងពេលដែលអ្នកអាចត្រូវការវា
- ដំឡើង ONNX Runtime GenAI model builder
- ចងក្រងម៉ូដែល Hugging Face ទៅជាទម្រង់ ONNX ដែលបានធ្វើឱ្យប្រសើរ ដោយប្រើពាក្យបញ្ជាតែមួយ
- យល់ដឹងអំពីប៉ារ៉ាម៉ែត្រសំខាន់ៗនៃការចងក្រង (execution provider, precision)
- បង្កើតទិន្នន័យមេតាម៉ូដែលសម្រាប់ការស្វែងរក SDK cache
- ចុះបញ្ជីម៉ូដែលដែលបានចងក្រង និងឆបគ្នាជាមួយ Foundry Local CLI
- ដំណើរការការសន្និដ្ឋានលើម៉ូដែលផ្ទាល់ខ្លួនដោយប្រើ CLI, REST API និង OpenAI SDK

---

## តម្រូវការជាមុន

| តម្រូវការ | ព័ត៌មានលម្អិត |
|-------------|---------|
| **Foundry Local CLI** | បានដំឡើង ហើយមាននៅលើ `PATH` ([ផ្នែកទី 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | ជួរកំណែ Python ដែលសិក្ខាសាលាគាំទ្រ; builder ក៏មានតម្រូវការកំណែផ្ទាល់ខ្លួនដែរ |
| **pip** | កម្មវិធីគ្រប់គ្រងកញ្ចប់របស់ Python |
| **ទំហំថាស** | មានទំហំទំនេរយ៉ាងតិច 5 GB សម្រាប់ឯកសារម៉ូដែលដើម និងម៉ូដែលដែលបានចងក្រង |
| **គណនី Hugging Face** | ម៉ូដែលមួយចំនួនតម្រូវឱ្យអ្នកយល់ព្រមលើអាជ្ញាបណ្ណមុនពេលទាញយក។ Qwen3-0.6B ប្រើអាជ្ញាបណ្ណ Apache 2.0 ហើយអាចប្រើបានដោយសេរី។ |

---

## ការរៀបចំបរិស្ថាន

ការចងក្រងម៉ូដែលតម្រូវឱ្យមានកញ្ចប់ Python ធំៗជាច្រើន (PyTorch, ONNX Runtime GenAI, Transformers). បង្កើតបរិស្ថាននិម្មិតដាច់ដោយឡែក ដើម្បីកុំឱ្យវាប៉ះពាល់ដល់ Python ប្រព័ន្ធ ឬគម្រោងផ្សេងៗរបស់អ្នក។

```bash
# From the repository root
python -m venv .venv
```

ធ្វើឱ្យបរិស្ថានសកម្ម៖

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

ធ្វើបច្ចុប្បន្នភាព pip ដើម្បីជៀសវាងបញ្ហាក្នុងការដោះស្រាយភាពអាស្រ័យ៖

```bash
python -m pip install --upgrade pip
```

> **គន្លឹះ:** ប្រសិនបើអ្នកមាន `.venv` ពីមន្ទីរពិសោធន៍មុនៗរួចហើយ អ្នកអាចប្រើវាឡើងវិញបាន។ គ្រាន់តែប្រាកដថាវាសកម្មមុនពេលបន្ត។

---

## គោលគំនិត៖ បំពង់ដំណើរការចងក្រង

Foundry Local តម្រូវឱ្យម៉ូដែលមានទម្រង់ ONNX ជាមួយការកំណត់រចនាសម្ព័ន្ធ ONNX Runtime GenAI។ ម៉ូដែលប្រភពបើកចំហភាគច្រើននៅលើ Hugging Face ចែកចាយជាទម្ងន់ PyTorch ឬ Safetensors ដូច្នេះចាំបាច់ត្រូវមានជំហានបម្លែង។

![បំពង់ដំណើរការចងក្រងម៉ូដែលផ្ទាល់ខ្លួន](../../../images/custom-model-pipeline.svg)

### តើ Model Builder ធ្វើអ្វីខ្លះ?

1. **ទាញយក** ម៉ូដែលដើមពី Hugging Face (ឬអានវាពីផ្លូវក្នុងមូលដ្ឋាន).
2. **បម្លែង** ទម្ងន់ PyTorch / ឬ Safetensors ទៅជាទម្រង់ ONNX។
3. **ធ្វើបរិមាណកម្ម** ម៉ូដែលទៅជាភាពជាក់លាក់តូចជាងមុន (ឧទាហរណ៍ int4) ដើម្បីកាត់បន្ថយការប្រើប្រាស់អង្គចងចាំ និងបង្កើនល្បឿនដំណើរការ។
4. **បង្កើត** ការកំណត់រចនាសម្ព័ន្ធ ONNX Runtime GenAI (`genai_config.json`)គំរូជជែក (`chat_template.jinja`)និងឯកសារ tokenizer ទាំងអស់ ដើម្បីឱ្យ Foundry Local អាចផ្ទុក និងផ្តល់សេវាម៉ូដែលបាន។

### ONNX Runtime GenAI Model Builder ប្រៀបធៀបនឹង Microsoft Olive

អ្នកអាចជួបប្រទះការយោងទៅកាន់ **Microsoft Olive** ដែលជាឧបករណ៍ជំនួសសម្រាប់ការធ្វើឱ្យម៉ូដែលប្រសើរឡើង។ ឧបករណ៍ទាំងពីរអាចបង្កើតម៉ូដែល ONNX បាន ប៉ុន្តែមានគោលបំណង និងចំណុចដោះដូរខុសៗគ្នា៖

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **កញ្ចប់** | `onnxruntime-genai` | `olive-ai` |
| **គោលបំណងចម្បង** | បម្លែង និងធ្វើបរិមាណកម្មម៉ូដែល AI ជំនាន់សម្រាប់ការសន្និដ្ឋាន ONNX Runtime GenAI | ក្របខណ្ឌធ្វើឱ្យម៉ូដែលប្រសើរឡើងពីដើមដល់ចប់ ដែលគាំទ្រ backend និងគោលដៅផ្នែករឹងជាច្រើន |
| **ភាពងាយស្រួលក្នុងការប្រើប្រាស់** | ពាក្យបញ្ជាតែមួយ — បម្លែង និងធ្វើបរិមាណកម្មក្នុងជំហានតែមួយ | ផ្អែកលើលំហូរការងារ — បំពង់ដំណើរការច្រើនដំណាក់កាលដែលអាចកំណត់រចនាសម្ព័ន្ធបានដោយប្រើ YAML/JSON |
| **ទម្រង់លទ្ធផល** | ទម្រង់ ONNX Runtime GenAI | ONNX ទូទៅ, ONNX Runtime GenAI ឬទម្រង់ផ្សេងៗ អាស្រ័យលើលំហូរការងារ |
| **គោលដៅផ្នែករឹង** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN និងច្រើនទៀត |
| **ជម្រើសការធ្វើបរិមាណកម្ម** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 ព្រមទាំងការធ្វើឱ្យក្រាហ្វប្រសើរឡើង និងការកែសម្រួលតាមស្រទាប់ |
| **វិសាលភាពម៉ូដែល** | ម៉ូដែល AI ជំនាន់ (LLMs, SLMs) | ម៉ូដែលណាមួយដែលអាចបម្លែងទៅជា ONNX បាន (ចក្ខុវិស័យ, NLP, សំឡេង, ពហុមុខងារ) |
| **ស័ក្តិសមបំផុតសម្រាប់** | ការចងក្រងម៉ូដែលតែមួយយ៉ាងរហ័ស សម្រាប់ការសន្និដ្ឋានក្នុងមូលដ្ឋាន | បំពង់ដំណើរការផលិតកម្មដែលត្រូវការការគ្រប់គ្រងការធ្វើឱ្យប្រសើរឡើងយ៉ាងលម្អិត |
| **ទំហំភាពអាស្រ័យ** | មធ្យម (PyTorch, Transformers, ONNX Runtime) | ធំជាង (បន្ថែម Olive framework និងជម្រើសបន្ថែមតាមលំហូរការងារ) |
| **ការរួមបញ្ចូលជាមួយ Foundry Local** | តម្រូវឱ្យមានធាតុផ្សំដែលឆបគ្នា និងការចុះបញ្ជី | អាស្រ័យលើរូបមន្តដែលបានជ្រើស និងទម្រង់លទ្ធផល |

> **ចំណាំ:** លទ្ធផលរបស់ Model Builder និងការគាំទ្រផ្នែករឹងប្រែប្រួលតាមកំណែ និងម៉ូដែល។ បច្ចុប្បន្ន [មគ្គុទ្ទេសក៍ចងក្រងរបស់ Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ប្រើ Olive; សូមពិនិត្យមគ្គុទ្ទេសក៍នេះ និង [ឯកសារ Olive](https://microsoft.github.io/Olive/) ដើម្បីស្វែងរកវិធីបម្លែងដែលទាន់សម័យ។ ឃ្លាំងរូបមន្តដែលភ្ជាប់ពីមគ្គុទ្ទេសក៍ចងក្រងមិនអាចប្រើបាននៅពេលពិនិត្យទេ។

> **ចំណាំ:** ការបម្លែង Qwen3 និងការចុះបញ្ជីជាបន្តបន្ទាប់ក្នុងមន្ទីរពិសោធន៍នេះ មិនទាន់ត្រូវបានផ្ទៀងផ្ទាត់ឡើងវិញពីដើមដល់ចប់ជាមួយឧបករណ៍បច្ចុប្បន្នទេ។ ប្រសិនបើវាបរាជ័យ សូមប្រើមគ្គុទ្ទេសក៍ចងក្រង Foundry Local បច្ចុប្បន្ន និងរូបមន្តដែលវាគាំទ្រ។

---

## លំហាត់ក្នុងមន្ទីរពិសោធន៍

### លំហាត់ទី 1៖ ដំឡើង ONNX Runtime GenAI Model Builder

ដំឡើងកញ្ចប់ ONNX Runtime GenAI ដែលរួមបញ្ចូលឧបករណ៍ model builder៖

```bash
pip install onnxruntime-genai
```

ផ្ទៀងផ្ទាត់ការដំឡើង ដោយពិនិត្យថា model builder អាចប្រើបាន៖

```bash
python -m onnxruntime_genai.models.builder --help
```

អ្នកគួរឃើញលទ្ធផលជំនួយដែលរាយប៉ារ៉ាម៉ែត្រដូចជា `-m` (ឈ្មោះម៉ូដែល), `-o` (ផ្លូវលទ្ធផល), `-p` (ភាពជាក់លាក់)និង `-e` (execution provider).

> **ចំណាំ:** Model Builder ពឹងផ្អែកលើ PyTorch, Transformers, ONNX IR និងកញ្ចប់ផ្សេងៗទៀត។ កញ្ចប់ `onnxruntime-genai` តែមួយមុខប្រហែលជាមិនដំឡើងភាពអាស្រ័យរបស់ builder ទាំងនេះទេ។ ប្រសិនបើពាក្យបញ្ជាជំនួយរាយការណ៍ថាបាត់ម៉ូឌុល សូមដំឡើងភាពអាស្រ័យដែលត្រូវការពីប្រភពកញ្ចប់ដែលអ្នកបានអនុម័ត រួចព្យាយាមម្ដងទៀត។

ទាញយកម៉ូដែលតែពីប្រភពដែលអ្នកទុកចិត្ត និងពិនិត្យអាជ្ញាបណ្ណរបស់វា។ ជម្រើស `hf_remote=true` របស់ builder អនុញ្ញាតឱ្យកូដដែលផ្តល់មកជាមួយម៉ូដែលដំណើរការ; ទុកវាឱ្យបិទ លុះត្រាតែអ្នកបានពិនិត្យ និងទុកចិត្តកូដនោះ។ សូមមើល [ឯកសាររបស់ builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### លំហាត់ទី 2៖ ចងក្រង Qwen3-0.6B សម្រាប់ CPU

ដំណើរការពាក្យបញ្ជាខាងក្រោម ដើម្បីទាញយកម៉ូដែល Qwen3-0.6B ពី Hugging Face និងចងក្រងវាសម្រាប់ការសន្និដ្ឋានលើ CPU ដោយប្រើការធ្វើបរិមាណកម្ម int4៖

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

#### មុខងាររបស់ប៉ារ៉ាម៉ែត្រនីមួយៗ

| ប៉ារ៉ាម៉ែត្រ | គោលបំណង | តម្លៃដែលបានប្រើ |
|-----------|---------|------------|
| `-m` | លេខសម្គាល់ម៉ូដែល Hugging Face ឬផ្លូវថតក្នុងមូលដ្ឋាន | `Qwen/Qwen3-0.6B` |
| `-o` | ថតដែលម៉ូដែល ONNX ដែលបានចងក្រងនឹងត្រូវរក្សាទុក | `models/qwen3` |
| `-p` | ភាពជាក់លាក់នៃការធ្វើបរិមាណកម្មដែលប្រើពេលចងក្រង | `int4` |
| `-e` | ONNX Runtime execution provider (ផ្នែករឹងគោលដៅ) | `cpu` |
| `--extra_options hf_token=false` | រំលងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ Hugging Face (សមស្របសម្រាប់ម៉ូដែលសាធារណៈ) | `hf_token=false` |

រយៈពេលចងក្រង និងការប្រើប្រាស់អង្គចងចាំអាស្រ័យលើផ្នែករឹង ម៉ូដែល និងកំណែ builder។

នៅពេលពាក្យបញ្ជាបញ្ចប់ អ្នកគួរឃើញថត `models/qwen3` ដែលមានឯកសារម៉ូដែលដែលបានចងក្រង។ ផ្ទៀងផ្ទាត់លទ្ធផល៖

```bash
ls models/qwen3
```

ពិនិត្យមើល `genai_config.json`ធាតុផ្សំម៉ូដែល ONNX និងការកំណត់រចនាសម្ព័ន្ធ tokenizer។ ឈ្មោះ និងឯកសារគាំទ្រអាចខុសគ្នាតាមម៉ូដែល និងកំណែ builder។

---

### លំហាត់ទី 3៖ ចងក្រងសម្រាប់ GPU (ជាជម្រើស)

ប្រសិនបើអ្នកមាន NVIDIA GPU ដែលគាំទ្រ CUDA អ្នកអាចចងក្រងកំណែដែលបានធ្វើឱ្យប្រសើរសម្រាប់ GPU ដើម្បីបង្កើនល្បឿនការសន្និដ្ឋាន៖

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **ចំណាំ:** ការចងក្រង GPU តម្រូវឱ្យមាន `onnxruntime-gpu` និងការដំឡើង CUDA ដែលដំណើរការត្រឹមត្រូវ។ ប្រសិនបើមិនមានទាំងនេះទេ model builder នឹងរាយការណ៍កំហុស។ អ្នកអាចរំលងលំហាត់នេះ ហើយបន្តប្រើកំណែ CPU។

#### ឯកសារយោងការចងក្រងជាក់លាក់តាមផ្នែករឹង

| គោលដៅ | Execution Provider (`-e`) | ភាពជាក់លាក់ដែលណែនាំ (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` ឬ `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` ឬ `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### ការដោះដូររវាងកម្រិតភាពជាក់លាក់

| ភាពជាក់លាក់ | ទំហំ | ការពិចារណា |
|-----------|------|----------------|
| `fp32` | ធំជាង | តម្លៃគោល; ប្រៀបធៀបលើផ្នែករឹងរបស់អ្នក |
| `fp16` | តូចជាង fp32 | ជាញឹកញាប់ស័ក្តិសមនឹងផ្នែករឹង GPU ដែលគាំទ្រ |
| `int8` | ទម្ងន់តូចជាង | វាស់គុណភាព និងល្បឿនសម្រាប់ម៉ូដែលរបស់អ្នក |
| `int4` | ទម្ងន់តូចជាង | វាស់គុណភាព និងល្បឿនសម្រាប់ម៉ូដែលរបស់អ្នក |

ការធ្វើបរិមាណកម្មអាចប៉ះពាល់ដល់គុណភាព និងដំណើរការខុសៗគ្នា តាមម៉ូដែល និងឧបករណ៍។ សាកល្បងជម្រើសដែលម៉ូដែល និង execution provider របស់អ្នកគាំទ្រ។

សម្រាប់ការកំណត់រចនាសម្ព័ន្ធ CUDA ដែលគាំទ្រ builder ក៏ផ្តល់ជម្រើស `--extra_options use_cuda_bf16=true` សម្រាប់ប្រភេទបញ្ចូល និងបញ្ចេញ BF16 ផងដែរ។ សូមពិនិត្យ [ឯកសារយោងរបស់ builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) សម្រាប់កម្រិតកំណត់តាមម៉ូដែល និងកំណែ; BF16 មិនមែនជាជម្រើសជំនួសទូទៅសម្រាប់តម្លៃ `-p` ខាងលើទេ។

---

### លំហាត់ទី 4៖ ពិនិត្យការកំណត់រចនាសម្ព័ន្ធម៉ូដែល

ថតដែលបានចងក្រងគួររួមបញ្ចូល `genai_config.json` និងឯកសារ tokenizer និងគំរូជជែករបស់ម៉ូដែល។ ឯកសារពិតប្រាកដ និងទម្រង់គំរូអាស្រ័យលើម៉ូដែល និងឧបករណ៍បម្លែង។ សូមពិនិត្យ [មគ្គុទ្ទេសក៍ចងក្រងបច្ចុប្បន្ន](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ប្រសិនបើលទ្ធផលខុសគ្នា។

#### ជំហានទី 1៖ ពិនិត្យលទ្ធផលដែលបានចងក្រង

រាយបញ្ជីមាតិកានៃថតម៉ូដែលដែលបានចងក្រង៖

```bash
ls models/qwen3
```

ពិនិត្យធាតុ ONNX ដែលបានបង្កើត `genai_config.json`និងឯកសារ tokenizer។ ឯកសារគំរូជជែកដាច់ដោយឡែកប្រហែលជាមិនមានទេ។

#### ជំហានទី 2៖ បង្កើតទិន្នន័យមេតាសម្រាប់ការស្វែងរក SDK cache

មគ្គុទ្ទេសក៍ចងក្រងបច្ចុប្បន្នប្រើឯកសារ `inference_model.json` ដើម្បីដាក់ឈ្មោះម៉ូដែលដែលបានចងក្រងសម្រាប់ការស្វែងរក SDK cache។ បង្កើតស្គ្រីប Python មួយឈ្មោះ `generate_model_metadata.py` **នៅថតឫសរបស់ឃ្លាំង**:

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

ដំណើរការស្គ្រីបពីថតឫសរបស់ឃ្លាំង៖

```bash
python generate_model_metadata.py
```

ឯកសារ `Name` កំណត់អត្តសញ្ញាណម៉ូដែលដែលបានចងក្រងសម្រាប់ឧទាហរណ៍ SDK cache។ ការចុះបញ្ជី CLI ក្នុងលំហាត់ទី 6 ក៏ប្រើឈ្មោះតែមួយគត់នេះ ដើម្បីកុំឱ្យច្រឡំវាជាមួយម៉ូដែលក្នុង `qwen3-0.6b` កាតាឡុក។

#### ជំហានទី 3៖ ផ្ទៀងផ្ទាត់ការកំណត់រចនាសម្ព័ន្ធ

បើក `models/qwen3/inference_model.json` ហើយបញ្ជាក់ថាវាមានវាល `Name` ។ ឯកសារ tokenizer និងគំរូជជែករបស់ម៉ូដែលនៅដាច់ពីទិន្នន័យមេតានេះ។

---

### លំហាត់ទី 5៖ ផ្ទៀងផ្ទាត់រចនាសម្ព័ន្ធថតម៉ូដែល

model builder ដាក់ឯកសារដែលបានចងក្រងទាំងអស់ដោយផ្ទាល់ក្នុងថតលទ្ធផលដែលអ្នកបានបញ្ជាក់។ ផ្ទៀងផ្ទាត់ថារចនាសម្ព័ន្ធចុងក្រោយត្រឹមត្រូវ៖

```bash
ls models/qwen3
```

ថតនេះអាចមានឯកសារដូចខាងក្រោម; ឈ្មោះ និងធាតុគាំទ្រអាស្រ័យលើ builder និងម៉ូដែល៖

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

CLI តម្រូវឱ្យមានថតដែលឆបគ្នា ដែលមាន `genai_config.json` និងធាតុផ្សំម៉ូដែលរបស់វា។

---

### លំហាត់ទី 6៖ ចុះបញ្ជីម៉ូដែលជាមួយ CLI

ចុះបញ្ជីថតដែលបានចងក្រងដោយប្រើ model ID ដាច់ដោយឡែក។ ការចុះបញ្ជីយោងទៅឯកសារដែលមានស្រាប់; វាមិនចម្លងឯកសារទាំងនោះទៅក្នុង cache ទេ៖

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

ពិនិត្យម៉ូដែលដែលបានចុះបញ្ជី៖

```bash
foundry model info qwen3-workshop:1
```

ទុកថតដែលបានចងក្រងនៅទីតាំងដដែល ខណៈពេលកំពុងប្រើការចុះបញ្ជីនេះ។ `foundry cache cd` ផ្លាស់ប្ដូរថត cache; វាមិនចុះបញ្ជីម៉ូដែលទេ។

---

### លំហាត់ទី 7៖ ដំណើរការម៉ូដែលផ្ទាល់ខ្លួនដោយប្រើ CLI

ចាប់ផ្តើមសម័យជជែកអន្តរកម្មជាមួយម៉ូដែលដែលអ្នកបានចុះឈ្មោះ ដោយប្រើ ID របស់វា៖

```bash
foundry run qwen3-workshop:1 --verbose
```

ជម្រើស `--verbose` បង្ហាញព័ត៌មានវិនិច្ឆ័យបន្ថែម ដែលមានប្រយោជន៍នៅពេលសាកល្បងម៉ូដែលផ្ទាល់ខ្លួនជាលើកដំបូង។ ប្រសិនបើម៉ូដែលផ្ទុកបានជោគជ័យ អ្នកនឹងឃើញប្រអប់បញ្ចូលអន្តរកម្ម។ សាកល្បងផ្ញើសារមួយចំនួន៖

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

វាយ `exit` ឬចុច `Ctrl+C` ដើម្បីបញ្ចប់សម័យ។

> **ការដោះស្រាយបញ្ហា:** ប្រសិនបើម៉ូដែលមិនអាចផ្ទុកបាន សូមពិនិត្យចំណុចខាងក្រោម៖
> - ឯកសារ `genai_config.json` ត្រូវបានបង្កើតដោយកម្មវិធីបង្កើតម៉ូដែល។
> - ថតដែលបានចងក្រងនៅតែស្ថិតនៅទីតាំងផ្លូវដែលបានបញ្ជូនទៅ `foundry model register`.
> - ឯកសារម៉ូដែល ONNX ស្ថិតនៅក្នុងថតត្រឹមត្រូវ។
> - អ្នកមាន RAM ទំនេរគ្រប់គ្រាន់សម្រាប់ម៉ូដែល ពេលដំណើរការ និងអ្នកផ្តល់ប្រតិបត្តិដែលបានជ្រើសរើស។
> - ប្រសិនបើម៉ូដែលបញ្ចេញ `<think>...</think>` ស្លាក សូមពិនិត្យឯកសារជាក់លាក់របស់ម៉ូដែល និងគំរូជជែក ដើម្បីដឹងពីការកំណត់ការគិតដែលវាគាំទ្រ។

---

### លំហាត់ទី 8៖ សាកសួរម៉ូដែលផ្ទាល់ខ្លួនតាមរយៈ REST API

ប្រសិនបើអ្នកបានចាកចេញពីសម័យអន្តរកម្មក្នុងលំហាត់ទី 7 ម៉ូដែលប្រហែលជាមិនត្រូវបានផ្ទុកទៀតទេ។ ចាប់ផ្តើមសេវា Foundry Local ហើយផ្ទុកម៉ូដែលជាមុនសិន៖

```bash
foundry server start
foundry model load qwen3-workshop:1
```

ពិនិត្យមើលថាសេវាកំពុងដំណើរការនៅច្រកមួយណា៖

```bash
foundry server status
```

បន្ទាប់មកផ្ញើសំណើ (ជំនួស `5273` ដោយច្រកពិតប្រាកដរបស់អ្នក ប្រសិនបើវាខុសគ្នា):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **ចំណាំសម្រាប់ Windows:** ពាក្យបញ្ជា `curl` ខាងលើប្រើវាក្យសម្ព័ន្ធ bash។ នៅលើ Windows សូមប្រើ PowerShell `Invoke-RestMethod` cmdlet ខាងក្រោមជំនួសវិញ។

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

### លំហាត់ទី 9៖ ប្រើម៉ូដែលផ្ទាល់ខ្លួនជាមួយ OpenAI SDK

អ្នកអាចភ្ជាប់ទៅម៉ូដែលផ្ទាល់ខ្លួនរបស់អ្នក ដោយប្រើកូដ OpenAI SDK ដូចគ្នាបេះបិទនឹងកូដដែលអ្នកបានប្រើសម្រាប់ម៉ូដែលដែលមានស្រាប់ (សូមមើល [ផ្នែកទី 3](part3-sdk-and-apis.md)). ភាពខុសគ្នាតែមួយគត់គឺឈ្មោះម៉ូដែល។

ក្នុងឧទាហរណ៍នីមួយៗ សូមជំនួស `5273` ដោយច្រកដែលបានរាយការណ៍ដោយ `foundry server status` នៅក្នុងលំហាត់ទី 8។ ទុកឱ្យសេវាកំពុងដំណើរការ និងម៉ូដែលដែលបានចុះឈ្មោះកំពុងផ្ទុក ខណៈពេលអ្នកផ្ញើសំណើ។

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

> **ចំណុចសំខាន់:** ម៉ូដែលដែលបានចុះឈ្មោះ និងមានភាពឆបគ្នា ប្រើ API មូលដ្ឋានដូចគ្នា។ ម៉ូដែលនីមួយៗអាចគាំទ្រលក្ខណៈពិសេស និងប៉ារ៉ាម៉ែត្រសំណើខុសៗគ្នា។

---

### លំហាត់ទី 10៖ សាកល្បងម៉ូដែលផ្ទាល់ខ្លួនជាមួយ Foundry Local SDK

ការចុះឈ្មោះតាម CLI និងកាតាឡុកម៉ូដែលដែលគ្រប់គ្រងដោយ SDK គឺជាវិធីពីរដាច់ដោយឡែកពីគ្នាសម្រាប់ស្វែងរកម៉ូដែលផ្ទាល់ខ្លួន។ ដើម្បីស្វែងយល់ពីការសន្និដ្ឋានដែលគ្រប់គ្រងដោយ SDK សូមប្រើឧទាហរណ៍ Python, JavaScript ឬ C# នៅក្នុង [មគ្គុទ្ទេសក៍ចងក្រងបច្ចុប្បន្ន](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

កំណត់ថតឃ្លាំងសម្ងាត់ម៉ូដែលរបស់ SDK ឱ្យទៅជា **ថតមេ** នៃថតម៉ូដែលដែលបានចងក្រងរបស់អ្នក រួចជ្រើសរើស `qwen3-workshop:1` ពីម៉ូដែលក្នុងឃ្លាំងសម្ងាត់ ហើយដកវាចេញពីអង្គចងចាំបន្ទាប់ពីប្រើរួច។ ឧទាហរណ៍ក្នុងមគ្គុទ្ទេសក៍ប្រើឈ្មោះនិងផ្លូវម៉ូដែលផ្សេង ដូច្នេះត្រូវកែសម្រួលទាំងពីរឱ្យសមនឹងលំហាត់នេះ។ ការរកឃើញតាមឃ្លាំងសម្ងាត់ SDK និងការបម្លែង Qwen3 មិនទាន់ត្រូវបានផ្ទៀងផ្ទាត់ឡើងវិញពីដើមដល់ចប់សម្រាប់សិក្ខាសាលានេះទេ។

---

## ការជ្រើសរើសម៉ូដែលសម្រាប់ចងក្រង

Qwen3-0.6B ត្រូវបានប្រើជាឧទាហរណ៍យោងក្នុងមន្ទីរពិសោធន៍នេះ ព្រោះវាមានទំហំតូច ចងក្រងបានលឿន និងអាចប្រើបានដោយសេរីក្រោមអាជ្ញាបណ្ណ Apache 2.0។ ទោះយ៉ាងណា អ្នកអាចចងក្រងម៉ូដែលជាច្រើនផ្សេងទៀត។ ខាងក្រោមជាសំណើមួយចំនួន៖

| ម៉ូដែល | ID នៅលើ Hugging Face | ប៉ារ៉ាម៉ែត្រ | អាជ្ញាបណ្ណ | ចំណាំ |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | តូចណាស់ ចងក្រងលឿន ល្អសម្រាប់ការសាកល្បង |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | គុណភាពប្រសើរជាងមុន ហើយនៅតែចងក្រងបានលឿន |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | គុណភាពខ្ពស់ ត្រូវការ RAM បន្ថែម |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | តម្រូវឱ្យយល់ព្រមលើអាជ្ញាបណ្ណនៅលើ Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | គុណភាពខ្ពស់ ទាញយកឯកសារធំជាង និងចងក្រងយូរជាង |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | មានរួចហើយក្នុងកាតាឡុក Foundry Local (មានប្រយោជន៍សម្រាប់ការប្រៀបធៀប) |

> **ការរំលឹកអំពីអាជ្ញាបណ្ណ:** ត្រូវពិនិត្យអាជ្ញាបណ្ណរបស់ម៉ូដែលនៅលើ Hugging Face ជានិច្ច មុនពេលប្រើវា។ ម៉ូដែលមួយចំនួន (ដូចជា Llama) តម្រូវឱ្យអ្នកយល់ព្រមលើកិច្ចព្រមព្រៀងអាជ្ញាបណ្ណ និងផ្ទៀងផ្ទាត់អត្តសញ្ញាណជាមួយ `huggingface-cli login` មុនពេលទាញយក។

---

## គោលគំនិត៖ ពេលណាគួរប្រើម៉ូដែលផ្ទាល់ខ្លួន

| ស្ថានភាព | ហេតុអ្វីត្រូវចងក្រងដោយខ្លួនឯង? |
|----------|----------------------|
| **ម៉ូដែលដែលអ្នកត្រូវការមិនមានក្នុងកាតាឡុក** | កាតាឡុក Foundry Local ត្រូវបានរៀបចំជ្រើសរើស។ ប្រសិនបើម៉ូដែលដែលអ្នកចង់បានមិនមានក្នុងបញ្ជី សូមចងក្រងវាដោយខ្លួនឯង។ |
| **ម៉ូដែលដែលបានកែសម្រួលបន្ថែម** | ប្រសិនបើអ្នកបានកែសម្រួលម៉ូដែលដោយប្រើទិន្នន័យជាក់លាក់តាមវិស័យ អ្នកត្រូវចងក្រងទម្ងន់ម៉ូដែលដោយខ្លួនឯង។ |
| **តម្រូវការបរិមាណកម្មជាក់លាក់** | អ្នកប្រហែលជាចង់បានយុទ្ធសាស្ត្រភាពជាក់លាក់ ឬបរិមាណកម្មដែលខុសពីលំនាំដើមក្នុងកាតាឡុក។ |
| **ការចេញផ្សាយម៉ូដែលថ្មីជាង** | នៅពេលម៉ូដែលថ្មីត្រូវបានចេញផ្សាយនៅលើ Hugging Face វាប្រហែលជាមិនទាន់មានក្នុងកាតាឡុក Foundry Local នៅឡើយទេ។ ការចងក្រងវាដោយខ្លួនឯងអនុញ្ញាតឱ្យអ្នកប្រើវាបានភ្លាមៗ។ |
| **ការស្រាវជ្រាវ និងការពិសោធន៍** | សាកល្បងស្ថាបត្យកម្ម ទំហំ ឬការកំណត់រចនាសម្ព័ន្ធម៉ូដែលផ្សេងៗក្នុងមូលដ្ឋាន មុននឹងសម្រេចជ្រើសរើសសម្រាប់បរិស្ថានផលិតកម្ម។ |

---

## សេចក្ដីសង្ខេប

ក្នុងមន្ទីរពិសោធន៍នេះ អ្នកបានរៀនពីរបៀប៖

| ជំហាន | អ្វីដែលអ្នកបានធ្វើ |
|------|-------------|
| 1 | ដំឡើងកម្មវិធីបង្កើតម៉ូដែល ONNX Runtime GenAI |
| 2 | ចងក្រង `Qwen/Qwen3-0.6B` ពី Hugging Face ទៅជាម៉ូដែល ONNX ដែលបានបង្កើនប្រសិទ្ធភាព |
| 3 | បង្កើតទិន្នន័យមេតាម៉ូដែលសម្រាប់ការស្វែងរកតាមឃ្លាំងសម្ងាត់ SDK |
| 4 | ចុះឈ្មោះម៉ូដែលដែលបានចងក្រងដោយប្រើ CLI |
| 5 | ដំណើរការជជែកអន្តរកម្មជាមួយម៉ូដែលផ្ទាល់ខ្លួនតាម CLI |
| 6 | សាកសួរម៉ូដែលតាមរយៈ REST API ដែលឆបគ្នាជាមួយ OpenAI |
| 7 | ភ្ជាប់ពី Python, JavaScript និង C# ដោយប្រើ OpenAI SDK |
| 8 | ស្វែងយល់ពីឧទាហរណ៍ SDK បច្ចុប្បន្នសម្រាប់ម៉ូដែលផ្ទាល់ខ្លួន |

ម៉ូដែលដែលមានភាពឆបគ្នាត្រូវការស្ថាបត្យកម្មដែលបានគាំទ្រ ឯកសារធនធាន ONNX Runtime GenAI និងការកំណត់រចនាសម្ព័ន្ធសមស្រប។ API ដែលឆបគ្នាជាមួយ OpenAI អនុញ្ញាតឱ្យកម្មវិធីភ្ញៀវប្រើម៉ូដែលដែលបានចុះឈ្មោះតាមរយៈសេវាមូលដ្ឋាន។

---

## ចំណុចសំខាន់ៗដែលត្រូវចងចាំ

| គោលគំនិត | ព័ត៌មានលម្អិត |
|---------|--------|
| កម្មវិធីបង្កើតម៉ូដែល ONNX Runtime GenAI | បម្លែងម៉ូដែល Hugging Face ទៅជាទម្រង់ ONNX ដោយធ្វើបរិមាណកម្មក្នុងពាក្យបញ្ជាតែមួយ |
| ទម្រង់ ONNX | Foundry Local ត្រូវការម៉ូដែល ONNX ដែលមានការកំណត់រចនាសម្ព័ន្ធ ONNX Runtime GenAI |
| គំរូជជែក | កម្មវិធីកំណត់តូខិន និងគំរូរបស់ម៉ូដែលពិពណ៌នាអំពីរបៀបរៀបចំទម្រង់ប្រអប់បញ្ចូល |
| គោលដៅផ្នែករឹង | ចងក្រងសម្រាប់ CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU)ឬ WebGPU អាស្រ័យលើផ្នែករឹងរបស់អ្នក |
| បរិមាណកម្ម | ភាពជាក់លាក់ទាបជាង (int4) កាត់បន្ថយទំហំ និងបង្កើនល្បឿន ដោយបាត់បង់ភាពត្រឹមត្រូវខ្លះ។ fp16 រក្សាគុណភាពខ្ពស់នៅលើ GPU |
| ភាពឆបគ្នា API | ម៉ូដែលផ្ទាល់ខ្លួនប្រើ API ដូចគ្នានឹងម៉ូដែលដែលមានស្រាប់ ដែលឆបគ្នាជាមួយ OpenAI |
| Foundry Local SDK | កំណត់រចនាសម្ព័ន្ធឃ្លាំងសម្ងាត់ ឬកាតាឡុកមូលដ្ឋានរបស់ SDK ដើម្បីស្វែងរកម៉ូដែលផ្ទាល់ខ្លួន |

---

## អំណានបន្ថែម

| ធនធាន | តំណភ្ជាប់ |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| មគ្គុទ្ទេសក៍ម៉ូដែលផ្ទាល់ខ្លួនរបស់ Foundry Local | [ចងក្រងម៉ូដែលសម្រាប់ Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| ត្រកូលម៉ូដែល Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| ឯកសារ Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## ជំហានបន្ទាប់

បន្តទៅ [ផ្នែកទី 11៖ ការហៅឧបករណ៍ជាមួយម៉ូដែលមូលដ្ឋាន](part11-tool-calling.md) ដើម្បីរៀនពីរបៀបអនុញ្ញាតឱ្យម៉ូដែលមូលដ្ឋានរបស់អ្នកហៅមុខងារខាងក្រៅ។

[← ផ្នែកទី 9៖ ការបម្លែងសំឡេង Whisper ទៅជាអត្ថបទ](part9-whisper-voice-transcription.md) | [ផ្នែកទី 11៖ ការហៅឧបករណ៍ →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->