![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग 10: Foundry Local सह कस्टम किंवा Hugging Face मॉडेल वापरणे

> **उद्दिष्ट:** सुसंगत Hugging Face मॉडेल ONNX फॉरमॅटमध्ये कसे कंपाइल करायचे, ते Foundry Local मध्ये कसे नोंदवायचे आणि CLI व OpenAI-सुसंगत API कसे वापरायचे याचा अभ्यास करा.

## आढावा

Foundry Local मध्ये आधीच कंपाइल केलेल्या मॉडेल्सची सूची उपलब्ध असते, परंतु तुम्ही केवळ त्या सूचीपुरते मर्यादित नाही. येथे उपलब्ध असलेली काही भाषा मॉडेल्स [Hugging Face](https://huggingface.co/) वर किंवा स्थानिक पातळीवर PyTorch / Safetensors फॉरमॅटमध्ये संग्रहित केलेली मॉडेल्स सुसंगत ONNX Runtime GenAI मॉडेलमध्ये रूपांतरित करता येतात. हे मॉडेल आर्किटेक्चर, रूपांतरण साधने आणि लक्ष्य हार्डवेअरवर अवलंबून असते.

खालील सरावांमध्ये **ONNX Runtime GenAI Model Builder**. Microsoft याबाबत दस्तऐवजीकरणही करते [मॉडेल कंपाइलेशनसाठी Olive](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) आणि सध्याच्या मॉडेलनिहाय पद्धती तपासण्याची शिफारस करते. रूपांतरण आदेश आणि समर्थित आर्किटेक्चर आवृत्त्यांनुसार बदलू शकतात.

या प्रयोगशाळेत उदाहरण म्हणून Hugging Face वरील **Qwen/Qwen3-0.6B** वापरले आहे. या उदाहरणासाठी मॉडेल डाउनलोड करावे लागते आणि मॉडेल बिल्डरच्या सध्याच्या प्रत्येक आवृत्तीसह त्याची पुन्हा चाचणी केलेली नाही. रूपांतरण अयशस्वी झाल्यास, पुढे जाण्यापूर्वी अद्ययावत [Foundry Local कंपाइलेशन मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) आणि मॉडेलची पद्धत पाहा.

---

## अध्ययनाची उद्दिष्टे

ही प्रयोगशाळा पूर्ण केल्यानंतर तुम्ही पुढील गोष्टी करू शकाल:

- कस्टम मॉडेल कंपाइलेशन उपयुक्त का आहे आणि ते कधी आवश्यक असू शकते हे स्पष्ट करणे
- ONNX Runtime GenAI model builder स्थापित करणे
- एका आदेशाने Hugging Face मॉडेलचे ऑप्टिमाइझ केलेल्या ONNX फॉरमॅटमध्ये कंपाइलेशन करणे
- कंपाइलेशनमधील महत्त्वाचे पॅरामीटर्स समजून घेणे (एक्झिक्यूशन प्रोव्हायडर, प्रिसिजन)
- SDK कॅशे शोधासाठी मॉडेल मेटाडेटा तयार करणे
- सुसंगत कंपाइल केलेले मॉडेल Foundry Local CLI मध्ये नोंदवणे
- CLI, REST API आणि OpenAI SDK वापरून कस्टम मॉडेलवर इन्फरन्स चालवणे

---

## पूर्वतयारी

| आवश्यकता | तपशील |
|-------------|---------|
| **Foundry Local CLI** | स्थापित केलेले आणि तुमच्या `PATH` ([भाग 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | कार्यशाळेसाठी समर्थित Python आवृत्ती-श्रेणी; बिल्डरच्या स्वतःच्या आवृत्तीविषयक अटीही आहेत |
| **pip** | Python पॅकेज व्यवस्थापक |
| **डिस्कवरील जागा** | स्रोत आणि कंपाइल केलेल्या मॉडेल फाइल्ससाठी किमान 5 GB मोकळी जागा |
| **Hugging Face खाते** | काही मॉडेल्स डाउनलोड करण्यापूर्वी त्यांचा परवाना स्वीकारणे आवश्यक असते. Qwen3-0.6B Apache 2.0 परवान्याअंतर्गत असून विनामूल्य उपलब्ध आहे. |

---

## पर्यावरणाची मांडणी

मॉडेल कंपाइलेशनसाठी अनेक मोठी Python पॅकेजेस आवश्यक असतात (PyTorch, ONNX Runtime GenAI, Transformers). ही पॅकेजेस तुमच्या सिस्टम Python किंवा इतर प्रकल्पांमध्ये अडथळा आणू नयेत म्हणून स्वतंत्र व्हर्च्युअल एन्व्हायर्नमेंट तयार करा.

```bash
# From the repository root
python -m venv .venv
```

एन्व्हायर्नमेंट सक्रिय करा:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

डिपेन्डन्सी रिझोल्यूशनच्या समस्या टाळण्यासाठी pip अपग्रेड करा:

```bash
python -m pip install --upgrade pip
```

> **सूचना:** मागील सरावांमधील `.venv` आधीपासून असल्यास, तुम्ही ते पुन्हा वापरू शकता. पुढे जाण्यापूर्वी ते सक्रिय असल्याची खात्री करा.

---

## संकल्पना: कंपाइलेशन प्रक्रिया

Foundry Local साठी ONNX Runtime GenAI कॉन्फिगरेशनसह ONNX फॉरमॅटमधील मॉडेल्स आवश्यक आहेत. Hugging Face वरील बहुतांश मुक्त-स्रोत मॉडेल्स PyTorch किंवा Safetensors वेट्सच्या स्वरूपात वितरित केली जातात, त्यामुळे रूपांतरणाची पायरी आवश्यक असते.

![कस्टम मॉडेल कंपाइलेशन प्रक्रिया](../../../images/custom-model-pipeline.svg)

### Model Builder काय करतो?

1. **डाउनलोड करतो** Hugging Face वरील स्रोत मॉडेल (किंवा स्थानिक पाथवरून ते वाचतो).
2. **रूपांतरित करतो** PyTorch मधील / Safetensors वेट्सचे ONNX फॉरमॅटमध्ये.
3. **क्वांटाइझ करतो** मॉडेलला कमी प्रिसिजनमध्ये (उदाहरणार्थ, int4) जेणेकरून मेमरीचा वापर कमी होईल आणि थ्रूपुट सुधारेल.
4. **तयार करतो** ONNX Runtime GenAI कॉन्फिगरेशन (`genai_config.json`), चॅट टेम्पलेट (`chat_template.jinja`)आणि टोकनायझरच्या सर्व फाइल्स, जेणेकरून Foundry Local मॉडेल लोड करून सर्व्ह करू शकेल.

### ONNX Runtime GenAI Model Builder विरुद्ध Microsoft Olive

तुम्हाला **Microsoft Olive** हे मॉडेल ऑप्टिमायझेशनसाठी पर्यायी साधन म्हणून आढळू शकते. दोन्ही साधने ONNX मॉडेल्स तयार करू शकतात, परंतु त्यांचे उद्देश वेगळे आहेत आणि त्यांच्यातील फायदे-तोटेही वेगळे आहेत:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **पॅकेज** | `onnxruntime-genai` | `olive-ai` |
| **मुख्य उद्देश** | ONNX Runtime GenAI इन्फरन्ससाठी जनरेटिव्ह AI मॉडेल्सचे रूपांतरण आणि क्वांटायझेशन | अनेक बॅकएंड आणि हार्डवेअर लक्ष्यांना समर्थन देणारे, सुरुवातीपासून शेवटपर्यंतचे मॉडेल ऑप्टिमायझेशन फ्रेमवर्क |
| **वापरण्याची सुलभता** | एकच आदेश — एकाच टप्प्यात रूपांतरण आणि क्वांटायझेशन | वर्कफ्लो-आधारित — YAML सह कॉन्फिगर करता येणाऱ्या अनेक टप्प्यांच्या पाइपलाइन/JSON |
| **आउटपुट फॉरमॅट** | ONNX Runtime GenAI फॉरमॅट | वर्कफ्लोनुसार सामान्य ONNX, ONNX Runtime GenAI किंवा इतर फॉरमॅट्स |
| **हार्डवेअर लक्ष्ये** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN आणि इतर |
| **क्वांटायझेशन पर्याय** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, तसेच ग्राफ ऑप्टिमायझेशन आणि स्तरनिहाय ट्यूनिंग |
| **मॉडेलची व्याप्ती** | जनरेटिव्ह AI मॉडेल्स (LLM, SLM) | ONNX मध्ये रूपांतरित करता येणारे कोणतेही मॉडेल (व्हिजन, NLP, ऑडिओ, मल्टिमोडल) |
| **यासाठी सर्वोत्तम** | स्थानिक इन्फरन्ससाठी एका मॉडेलचे झटपट कंपाइलेशन | सूक्ष्म ऑप्टिमायझेशन नियंत्रण आवश्यक असलेल्या उत्पादन पाइपलाइन |
| **डिपेन्डन्सीचा व्याप** | मध्यम (PyTorch, Transformers, ONNX Runtime) | मोठा (यात Olive फ्रेमवर्क आणि वर्कफ्लोनुसार पर्यायी अतिरिक्त घटक समाविष्ट होतात) |
| **Foundry Local एकत्रीकरण** | सुसंगत अॅसेट्स आणि नोंदणी आवश्यक | निवडलेल्या पद्धतीवर आणि आउटपुट फॉरमॅटवर अवलंबून |

> **टीप:** Model Builder चे आउटपुट आणि हार्डवेअर समर्थन आवृत्ती व मॉडेलनुसार बदलते. सध्याच्या [Foundry Local कंपाइलेशन मार्गदर्शकात](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) Olive वापरले आहे; अद्ययावत रूपांतरण पद्धतीसाठी ते आणि [Olive दस्तऐवजीकरण](https://microsoft.github.io/Olive/) तपासा. कंपाइलेशन मार्गदर्शकातील लिंक केलेले पद्धतींचे रेपॉझिटरी तपासणीच्या वेळी उपलब्ध नव्हते.

> **टीप:** या प्रयोगशाळेतील Qwen3 रूपांतरण आणि त्यानंतरची नोंदणी सध्याच्या साधनांसह सुरुवातीपासून शेवटपर्यंत पुन्हा तपासलेली नाही. ती अयशस्वी झाल्यास, सध्याचे Foundry Local कंपाइलेशन मार्गदर्शक आणि त्यातील समर्थित पद्धत वापरा.

---

## प्रयोगशाळेतील सराव

### सराव 1: ONNX Runtime GenAI Model Builder स्थापित करा

Model Builder साधनाचा समावेश असलेले ONNX Runtime GenAI पॅकेज स्थापित करा:

```bash
pip install onnxruntime-genai
```

Model Builder उपलब्ध आहे का हे तपासून स्थापना पडताळा:

```bash
python -m onnxruntime_genai.models.builder --help
```

तुम्हाला यांसारखे पॅरामीटर्स दाखवणारे मदत आउटपुट दिसेल: `-m` (मॉडेलचे नाव), `-o` (आउटपुट पाथ), `-p` (प्रिसिजन), आणि `-e` (एक्झिक्यूशन प्रोव्हायडर).

> **टीप:** Model Builder साठी PyTorch, Transformers, ONNX IR आणि इतर पॅकेजेस आवश्यक आहेत. केवळ `onnxruntime-genai` पॅकेज स्थापित केल्याने बिल्डरच्या या डिपेन्डन्सीज स्थापित होतीलच असे नाही. मदत आदेशात एखादे मॉड्यूल नसल्याचे दाखवल्यास, तुमच्या मान्यताप्राप्त पॅकेज स्रोतावरून आवश्यक डिपेन्डन्सीज स्थापित करून पुन्हा प्रयत्न करा.

मॉडेल्स केवळ विश्वासार्ह स्रोतांकडून डाउनलोड करा आणि त्यांचे परवाने तपासा. बिल्डरचा `hf_remote=true` पर्याय मॉडेलने पुरवलेला कोड चालवू देतो; तो कोड तपासून त्यावर विश्वास असल्याशिवाय हा पर्याय बंद ठेवा. यासाठी [बिल्डरचे दस्तऐवजीकरण](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### पाहा.

सराव 2: CPU साठी Qwen3-0.6B कंपाइल करा

**खालील आदेश चालवून Hugging Face वरून Qwen3-0.6B मॉडेल डाउनलोड करा आणि int4 क्वांटायझेशनसह CPU इन्फरन्ससाठी कंपाइल करा: / macOS:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Linux (Windows):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### PowerShell

| प्रत्येक पॅरामीटरचे कार्य | पॅरामीटर | उद्देश |
|-----------|---------|------------|
| `-m` | वापरलेले मूल्य | `Qwen/Qwen3-0.6B` |
| `-o` | Hugging Face मॉडेल ID किंवा स्थानिक डिरेक्टरीचा पाथ | `models/qwen3` |
| `-p` | कंपाइलेशनदरम्यान लागू केलेली क्वांटायझेशन प्रिसिजन | `int4` |
| `-e` | ONNX Runtime एक्झिक्यूशन प्रोव्हायडर (लक्ष्य हार्डवेअर) | `cpu` |
| `--extra_options hf_token=false` | Hugging Face प्रमाणीकरण वगळतो (सार्वजनिक मॉडेल्ससाठी योग्य) | `hf_token=false` |

कंपाइलेशनचा वेळ आणि मेमरीचा वापर हार्डवेअर, मॉडेल आणि बिल्डरच्या आवृत्तीवर अवलंबून असतो.

आदेश पूर्ण झाल्यावर तुम्हाला कंपाइल केलेल्या मॉडेल फाइल्स असलेली `models/qwen3` डिरेक्टरी दिसेल. आउटपुट पडताळा:

```bash
ls models/qwen3
```

पुढील गोष्टी तपासा: `genai_config.json`, ONNX मॉडेल अॅसेट्स आणि टोकनायझर कॉन्फिगरेशन. मॉडेल आणि बिल्डरच्या आवृत्तीनुसार नावे व सहाय्यक फाइल्स वेगळ्या असू शकतात.

---

### सराव 3: GPU साठी कंपाइल करा (ऐच्छिक)

CUDA समर्थन असलेला NVIDIA GPU असल्यास, जलद इन्फरन्ससाठी GPU-अनुकूलित पर्याय कंपाइल करू शकता:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **टीप:** GPU कंपाइलेशनसाठी `onnxruntime-gpu` आणि कार्यरत CUDA स्थापना आवश्यक आहे. ही उपलब्ध नसल्यास, Model Builder त्रुटी दाखवेल. हा सराव वगळून CPU पर्यायासह पुढे जाऊ शकता.

#### हार्डवेर्निहाय कंपाइलेशन संदर्भ

| लक्ष्य | एक्झिक्यूशन प्रोव्हायडर (`-e`) | शिफारस केलेली प्रिसिजन (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` किंवा `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` किंवा `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### प्रिसिजनमधील तडजोडी

| प्रिसिजन | आकार | विचारात घेण्याच्या बाबी |
|-----------|------|----------------|
| `fp32` | मोठा | मूलभूत स्तर; तुमच्या हार्डवेअरवर तुलना करा |
| `fp16` | fp32 पेक्षा लहान | समर्थित GPU हार्डवेअरसाठी अनेकदा योग्य |
| `int8` | वेट्सचा आकार लहान | तुमच्या मॉडेलसाठी गुणवत्ता आणि वेग मोजा |
| `int4` | वेट्सचा आकार लहान | तुमच्या मॉडेलसाठी गुणवत्ता आणि वेग मोजा |

वेगवेगळ्या मॉडेल्स आणि डिव्हाइसेसवर क्वांटायझेशनचा गुणवत्ता व कार्यक्षमतेवर वेगवेगळा परिणाम होऊ शकतो. तुमचे मॉडेल आणि एक्झिक्यूशन प्रोव्हायडर समर्थित असलेल्या पर्यायांची बेंचमार्क चाचणी करा.

समर्थित CUDA कॉन्फिगरेशनसाठी, बिल्डरमध्ये BF16 इनपुट आणि आउटपुट प्रकारांसाठी `--extra_options use_cuda_bf16=true` देखील उपलब्ध आहे. मॉडेल आणि आवृत्तीवरील मर्यादांसाठी [बिल्डर संदर्भ](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) पाहा; BF16 हा वरील `-p` मूल्यांचा सार्वत्रिक पर्याय नाही.

---

### सराव 4: मॉडेल कॉन्फिगरेशन तपासा

कंपाइल केलेल्या डिरेक्टरीमध्ये `genai_config.json` आणि मॉडेलचे टोकनायझर व चॅट टेम्पलेट फाइल्स असायला हव्यात. नेमक्या फाइल्स आणि टेम्पलेटचे फॉरमॅट मॉडेल व रूपांतरण साधनावर अवलंबून असतात. आउटपुट वेगळे असल्यास [सध्याचे कंपाइलेशन मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) तपासा.

#### पायरी 1: कंपाइल केलेले आउटपुट तपासा

कंपाइल केलेल्या मॉडेल डिरेक्टरीमधील सामग्रीची सूची दाखवा:

```bash
ls models/qwen3
```

तयार केलेले ONNX अॅसेट्स, `genai_config.json`आणि टोकनायझर फाइल्स तपासा. स्वतंत्र चॅट टेम्पलेट फाइल कदाचित उपलब्ध नसेल.

#### पायरी 2: SDK कॅशे शोधासाठी मेटाडेटा तयार करा

सध्याच्या कंपाइलेशन मार्गदर्शकात कंपाइल केलेल्या मॉडेलला SDK कॅशे शोधासाठी नाव देण्यासाठी `inference_model.json` फाइल वापरली आहे. रेपॉझिटरीच्या मूळ डिरेक्टरीमध्ये नावाची Python स्क्रिप्ट तयार करा `generate_model_metadata.py` **रेपॉझिटरीच्या मूळ डिरेक्टरीमध्ये**:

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

रेपॉझिटरीच्या मूळ डिरेक्टरीमधून स्क्रिप्ट चालवा:

```bash
python generate_model_metadata.py
```

ही `Name` फाइल SDK कॅशे उदाहरणासाठी कंपाइल केलेले मॉडेल ओळखते. Exercise 6 मधील CLI नोंदणीमध्येही कॅटलॉगमधील `qwen3-0.6b` मॉडेलशी गोंधळ होऊ नये म्हणून हे स्वतंत्र नाव वापरले आहे.

#### पायरी 3: कॉन्फिगरेशनची पडताळणी करा

उघडा `models/qwen3/inference_model.json` आणि त्यात `Name` फील्ड आहे याची खात्री करा. मॉडेलचे टोकनायझर आणि चॅट टेम्पलेट फाइल्स या मेटाडेटापासून वेगळ्या असतात.

---

### सराव 5: मॉडेल डिरेक्टरीची रचना पडताळा

Model Builder सर्व कंपाइल केलेल्या फाइल्स तुम्ही निर्दिष्ट केलेल्या आउटपुट डिरेक्टरीमध्ये थेट ठेवतो. अंतिम रचना योग्य दिसते का ते पडताळा:

```bash
ls models/qwen3
```

डिरेक्टरीमध्ये यांसारख्या फाइल्स असू शकतात; नावे आणि सहाय्यक अॅसेट्स बिल्डर व मॉडेलवर अवलंबून असतात:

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

CLI साठी `genai_config.json` आणि त्याचे मॉडेल अॅसेट्स असलेली सुसंगत डिरेक्टरी आवश्यक आहे.

---

### सराव 6: CLI मध्ये मॉडेलची नोंदणी करा

वेगळा मॉडेल ID वापरून कंपाइल केलेल्या फोल्डरची नोंदणी करा. नोंदणी विद्यमान फाइल्सचा संदर्भ देते; त्या कॅशेमध्ये कॉपी करत नाही:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

नोंदणीकृत मॉडेल तपासा:

```bash
foundry model info qwen3-workshop:1
```

नोंदणी वापरात असेपर्यंत कंपाइल केलेली डिरेक्टरी तशीच ठेवा. `foundry cache cd` कॅशे डिरेक्टरी बदलते; मॉडेलची नोंदणी करत नाही.

---

### सराव 7: CLI वापरून कस्टम मॉडेल चालवा

तुम्ही नोंदवलेल्या मॉडेल ID सह परस्परसंवादी चॅट सत्र सुरू करा:

```bash
foundry run qwen3-workshop:1 --verbose
```

हा `--verbose` फ्लॅग अतिरिक्त निदानविषयक माहिती दाखवतो. पहिल्यांदा कस्टम मॉडेलची चाचणी करताना ही माहिती उपयुक्त ठरते. मॉडेल यशस्वीरीत्या लोड झाल्यास तुम्हाला परस्परसंवादी प्रॉम्प्ट दिसेल. काही संदेश पाठवून पाहा:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

टाइप करा `exit` किंवा सत्र संपवण्यासाठी `Ctrl+C` दाबा.

> **समस्यानिवारण:** मॉडेल लोड होण्यात अयशस्वी झाल्यास, पुढील गोष्टी तपासा:
> - `genai_config.json` फाइल मॉडेल बिल्डरने तयार केली होती.
> - कंपाइल केलेले फोल्डर अजूनही `foundry model register`.
> - ONNX मॉडेल फाइल्स योग्य निर्देशिकेत आहेत.
> - मॉडेल, रनटाइम आणि निवडलेल्या एक्झिक्युशन प्रोव्हायडरसाठी पुरेशी RAM उपलब्ध आहे.
> - मॉडेलने `<think>...</think>` टॅग दिल्यास, समर्थित विचार-सेटिंग्जसाठी मॉडेलची विशिष्ट कागदपत्रे आणि चॅट टेम्पलेट तपासा.

---

### व्यायाम 8: REST API द्वारे कस्टम मॉडेलला क्वेरी करा

व्यायाम 7 मधील परस्परसंवादी सत्रातून बाहेर पडल्यास, मॉडेल कदाचित आता लोड केलेले नसेल. आधी Foundry Local सेवा सुरू करा आणि मॉडेल लोड करा:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

सेवा कोणत्या पोर्टवर चालू आहे ते तपासा:

```bash
foundry server status
```

त्यानंतर विनंती पाठवा (बदला `5273` पोर्ट वेगळा असल्यास त्याऐवजी तुमचा प्रत्यक्ष पोर्ट वापरा):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows साठी टीप:** वरील `curl` कमांडमध्ये bash सिंटॅक्स वापरले आहे. Windows वर, त्याऐवजी PowerShell मधील `Invoke-RestMethod` cmdlet वापरा.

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

### व्यायाम 9: OpenAI SDK सह कस्टम मॉडेल वापरा

अंगभूत मॉडेल्ससाठी वापरलेल्या OpenAI SDK कोडचा अगदी तसाच वापर करून तुम्ही तुमच्या कस्टम मॉडेलशी कनेक्ट होऊ शकता (पहा [भाग 3](part3-sdk-and-apis.md)). फक्त मॉडेलचे नाव वेगळे आहे.

प्रत्येक उदाहरणात, `5273` च्या जागी व्यायाम 8 मध्ये नोंदवलेला पोर्ट वापरा. विनंती करताना सेवा सुरू ठेवा आणि नोंदवलेले मॉडेल लोड केलेले ठेवा. `foundry server status` मध्ये दिलेल्या पोर्टने बदला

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

> **महत्त्वाचा मुद्दा:** सुसंगत नोंदणीकृत मॉडेल्स समान स्थानिक API वापरतात. वेगवेगळ्या मॉडेल्समध्ये समर्थित वैशिष्ट्ये आणि विनंती पॅरामीटर्स वेगवेगळे असू शकतात.

---

### व्यायाम 10: Foundry Local SDK सह कस्टम मॉडेलची चाचणी करा

CLI नोंदणी आणि SDK द्वारे व्यवस्थापित मॉडेल कॅटलॉग हे कस्टम मॉडेल शोधण्याचे स्वतंत्र मार्ग आहेत. SDK द्वारे व्यवस्थापित इन्फरन्सिंगचा अनुभव घेण्यासाठी Python, JavaScript किंवा C मधील# उदाहरणे [सध्याच्या कंपायलेशन मार्गदर्शिकेत](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

SDK ची मॉडेल-कॅशे निर्देशिका तुमच्या कंपाइल केलेल्या मॉडेल निर्देशिकेच्या **मूळ निर्देशिकेवर** सेट करा, कॅशे केलेल्या मॉडेल्समधून मॉडेल निवडा `qwen3-workshop:1` आणि वापरानंतर ते अनलोड करा. मार्गदर्शिकेतील उदाहरणांमध्ये वेगळे मॉडेल नाव आणि पथ वापरले आहेत, त्यामुळे या व्यायामासाठी दोन्ही बदलून घ्या. या कार्यशाळेसाठी SDK कॅशे शोध आणि Qwen3 रूपांतरणाची सुरुवातीपासून शेवटपर्यंत पुन्हा पडताळणी केलेली नाही.

---

## कंपाइल करण्यासाठी मॉडेल निवडणे

या लॅबमध्ये संदर्भ उदाहरण म्हणून Qwen3-0.6B वापरले आहे, कारण ते आकाराने लहान आहे, वेगाने कंपाइल होते आणि Apache 2.0 परवान्याअंतर्गत विनामूल्य उपलब्ध आहे. मात्र, तुम्ही इतर अनेक मॉडेल्स कंपाइल करू शकता. काही सूचना येथे दिल्या आहेत:

| मॉडेल | Hugging Face ID | पॅरामीटर्स | परवाना | टिपा |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | अतिशय लहान, जलद कंपायलेशन, चाचणीसाठी उपयुक्त |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | अधिक चांगली गुणवत्ता, तरीही जलद कंपायलेशन |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | उत्कृष्ट गुणवत्ता, अधिक RAM आवश्यक |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Hugging Face वर परवाना स्वीकारणे आवश्यक |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | उच्च गुणवत्ता, मोठे डाउनलोड आणि अधिक वेळ लागणारे कंपायलेशन |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | आधीपासून Foundry Local कॅटलॉगमध्ये उपलब्ध (तुलना करण्यासाठी उपयुक्त) |

> **परवान्याची आठवण:** मॉडेल वापरण्यापूर्वी नेहमी Hugging Face वरील त्याचा परवाना तपासा. काही मॉडेल्ससाठी (उदाहरणार्थ Llama) डाउनलोड करण्यापूर्वी परवाना करार स्वीकारणे आणि `huggingface-cli login` सह प्रमाणीकरण करणे आवश्यक आहे.

---

## संकल्पना: कस्टम मॉडेल्स कधी वापरावीत

| परिस्थिती | स्वतःचे मॉडेल का कंपाइल करावे? |
|----------|----------------------|
| **तुम्हाला आवश्यक असलेले मॉडेल कॅटलॉगमध्ये नाही** | Foundry Local कॅटलॉग निवडक मॉडेल्सचा आहे. तुम्हाला हवे असलेले मॉडेल त्यात नसल्यास, ते स्वतः कंपाइल करा. |
| **फाइन-ट्यून केलेली मॉडेल्स** | डोमेन-विशिष्ट डेटावर मॉडेल फाइन-ट्यून केले असल्यास, तुम्हाला स्वतःचे वेट्स कंपाइल करावे लागतील. |
| **विशिष्ट क्वांटायझेशन आवश्यकता** | कॅटलॉगमधील डीफॉल्टपेक्षा वेगळी प्रिसिजन किंवा क्वांटायझेशन पद्धत तुम्हाला हवी असू शकते. |
| **मॉडेलच्या नवीन आवृत्त्या** | Hugging Face वर नवीन मॉडेल प्रकाशित झाल्यावर ते कदाचित अजून Foundry Local कॅटलॉगमध्ये आलेले नसेल. ते स्वतः कंपाइल केल्यास तुम्हाला लगेच वापरता येईल. |
| **संशोधन आणि प्रयोग** | प्रोडक्शनसाठी योग्य पर्याय ठरवण्यापूर्वी स्थानिक पातळीवर वेगवेगळी मॉडेल आर्किटेक्चर्स, आकार किंवा कॉन्फिगरेशन्स वापरून पाहणे. |

---

## सारांश

या लॅबमध्ये तुम्ही पुढील गोष्टी शिकला:

| पायरी | तुम्ही काय केले |
|------|-------------|
| 1 | ONNX Runtime GenAI model builder स्थापित केला |
| 2 | Hugging Face वरून `Qwen/Qwen3-0.6B` ऑप्टिमाइझ केलेल्या ONNX मॉडेलमध्ये कंपाइल केले |
| 3 | SDK कॅशे शोधासाठी मॉडेल मेटाडेटा तयार केला |
| 4 | कंपाइल केलेले मॉडेल CLI मध्ये नोंदवले |
| 5 | CLI द्वारे कस्टम मॉडेलसह परस्परसंवादी चॅट केले |
| 6 | OpenAI-सुसंगत REST API द्वारे मॉडेलला क्वेरी केली |
| 7 | Python, JavaScript आणि C मधून कनेक्ट केले# OpenAI SDK वापरून |
| 8 | कस्टम मॉडेल्ससाठी सध्याची SDK उदाहरणे पाहिली |

सुसंगत मॉडेल्ससाठी समर्थित आर्किटेक्चर, ONNX Runtime GenAI अॅसेट्स आणि योग्य कॉन्फिगरेशन आवश्यक आहे. OpenAI-सुसंगत API मुळे क्लायंटना स्थानिक सेवेद्वारे नोंदणीकृत मॉडेल वापरता येते.

---

## मुख्य मुद्दे

| संकल्पना | तपशील |
|---------|--------|
| ONNX Runtime GenAI Model Builder | एकाच कमांडमध्ये क्वांटायझेशनसह Hugging Face मॉडेल्सना ONNX फॉरमॅटमध्ये रूपांतरित करतो |
| ONNX फॉरमॅट | Foundry Local साठी ONNX Runtime GenAI कॉन्फिगरेशनसह ONNX मॉडेल्स आवश्यक आहेत |
| चॅट टेम्पलेट्स | मॉडेलचा tokenizer आणि टेम्पलेट प्रॉम्प्ट्सचे स्वरूप कसे असावे हे सांगतात |
| हार्डवेअर लक्ष्ये | CPU, NVIDIA GPU साठी कंपाइल करा (CUDA), DirectML (Windows GPU)किंवा तुमच्या हार्डवेअरनुसार WebGPU |
| क्वांटायझेशन | कमी प्रिसिजन (int4) आकार कमी करते आणि वेग वाढवते, पण काही अचूकतेची तडजोड करावी लागते; fp16 GPU वर उच्च गुणवत्ता राखते |
| API सुसंगतता | कस्टम मॉडेल्स अंगभूत मॉडेल्सप्रमाणेच OpenAI-सुसंगत API वापरतात |
| Foundry Local SDK | कस्टम मॉडेल शोधण्यासाठी SDK ची कॅशे किंवा स्थानिक कॅटलॉग कॉन्फिगर करा |

---

## पुढील वाचन

| संसाधन | दुवा |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local कस्टम मॉडेल मार्गदर्शिका | [Foundry Local साठी मॉडेल्स कंपाइल करा](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 मॉडेल कुटुंब | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive दस्तऐवजीकरण | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## पुढील पायऱ्या

पुढे जा: [भाग 11: स्थानिक मॉडेल्ससह टूल कॉलिंग](part11-tool-calling.md) तुमच्या स्थानिक मॉडेल्सना बाह्य फंक्शन्स कॉल करण्याची सुविधा कशी द्यावी हे शिकण्यासाठी.

[← भाग 9: Whisper व्हॉइस ट्रान्सक्रिप्शन](part9-whisper-voice-transcription.md) | [भाग 11: टूल कॉलिंग →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->