![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग १०: Foundry Local सँग अनुकूलित वा Hugging Face मोडेलहरू प्रयोग गर्ने

> **लक्ष्य:** अनुकूल Hugging Face मोडेललाई ONNX ढाँचामा कम्पाइल गर्ने, Foundry Local मा दर्ता गर्ने र CLI तथा OpenAI-सँग मिल्ने API प्रयोग गर्ने तरिका जान्नुहोस्।

## अवलोकन

Foundry Local मा पहिले नै कम्पाइल गरिएका मोडेलहरूको सूची समावेश छ, तर तपाईं त्यसै सूचीमा सीमित हुनुहुन्न। उपलब्ध केही भाषा मोडेलहरू [Hugging Face](https://huggingface.co/) मा उपलब्ध छन् वा स्थानीय रूपमा PyTorch / Safetensors ढाँचामा भण्डारण गरिएका छन्। तिनलाई अनुकूल ONNX Runtime GenAI मोडेलमा रूपान्तरण गर्न सकिन्छ। समर्थन मोडेल आर्किटेक्चर, रूपान्तरण उपकरण र लक्षित हार्डवेयरमा निर्भर गर्छ।

तलका अभ्यासहरूले **ONNX Runtime GenAI Model Builder**. Microsoft ले [मोडेल कम्पाइलेसनका लागि Olive](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) को पनि दस्तावेजीकरण गरेको छ र हालका, मोडेल-विशेष रेसिपीहरू जाँच्न सिफारिस गर्छ। रूपान्तरणका आदेश र समर्थित आर्किटेक्चरहरू संस्करणअनुसार परिवर्तन हुन सक्छन्।

यस प्रयोगशालामा **Qwen/Qwen3-0.6B** लाई Hugging Face बाट उदाहरणका रूपमा प्रयोग गरिएको छ। यस उदाहरणका लागि मोडेल डाउनलोड गर्नुपर्छ, र हालका सबै model-builder संस्करणहरूसँग यसको पुनःपरीक्षण गरिएको छैन। रूपान्तरण असफल भएमा, अगाडि बढ्नुअघि हालको [Foundry Local कम्पाइलेसन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) र मोडेलको रेसिपी हेर्नुहोस्।

---

## सिकाइका उद्देश्यहरू

यो प्रयोगशाला पूरा गरेपछि तपाईंले यी काम गर्न सक्नुहुनेछ:

- अनुकूलित मोडेल कम्पाइलेसन किन उपयोगी छ र कहिले आवश्यक पर्न सक्छ भन्ने कुरा व्याख्या गर्ने
- ONNX Runtime GenAI model builder स्थापना गर्ने
- एउटै आदेश प्रयोग गरेर Hugging Face मोडेललाई अनुकूलित ONNX ढाँचामा कम्पाइल गर्ने
- कम्पाइलेसनका मुख्य प्यारामिटरहरू बुझ्ने (एक्जिक्युशन प्रोभाइडर, प्रेसिजन)
- SDK क्यास खोजका लागि मोडेल मेटाडेटा बनाउने
- Foundry Local CLI मा अनुकूल कम्पाइल गरिएको मोडेल दर्ता गर्ने
- CLI, REST API र OpenAI SDK प्रयोग गरेर अनुकूलित मोडेलमा इन्फरेन्स चलाउने

---

## पूर्वापेक्षाहरू

| आवश्यकता | विवरण |
|-------------|---------|
| **Foundry Local CLI** | स्थापना गरिएको र तपाईंको `PATH` ([भाग १](part1-getting-started.md)) |
| **Python 3.11–3.14** | कार्यशालाले समर्थन गर्ने Python दायरा; builder का आफ्नै संस्करणसम्बन्धी आवश्यकताहरू पनि छन् |
| **pip** | Python प्याकेज व्यवस्थापक |
| **डिस्कमा खाली ठाउँ** | स्रोत र कम्पाइल गरिएका मोडेल फाइलहरूका लागि कम्तीमा 5 GB खाली ठाउँ |
| **Hugging Face खाता** | केही मोडेल डाउनलोड गर्नुअघि तपाईंले इजाजतपत्र स्वीकार गर्नुपर्ने हुन्छ। Qwen3-0.6B ले Apache 2.0 इजाजतपत्र प्रयोग गर्छ र निःशुल्क उपलब्ध छ। |

---

## वातावरण सेटअप

मोडेल कम्पाइलेसनका लागि Python का केही ठूला प्याकेजहरू आवश्यक हुन्छन् (PyTorch, ONNX Runtime GenAI, Transformers)। यी प्याकेजहरूले तपाईंको सिस्टम Python वा अन्य परियोजनामा असर नगरून् भनेर छुट्टै भर्चुअल वातावरण बनाउनुहोस्।

```bash
# From the repository root
python -m venv .venv
```

वातावरण सक्रिय गर्नुहोस्:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

निर्भरता समाधानसम्बन्धी समस्याबाट बच्न pip अपग्रेड गर्नुहोस्:

```bash
python -m pip install --upgrade pip
```

> **सुझाव:** यदि तपाईंसँग पहिलेका प्रयोगशालाबाट `.venv` छ भने, त्यसैलाई फेरि प्रयोग गर्न सक्नुहुन्छ। अगाडि बढ्नुअघि त्यो सक्रिय छ भनी सुनिश्चित गर्नुहोस्।

---

## अवधारणा: कम्पाइलेसन पाइपलाइन

Foundry Local लाई ONNX ढाँचामा र ONNX Runtime GenAI कन्फिगरेसनसहितका मोडेलहरू चाहिन्छ। Hugging Face का अधिकांश खुला-स्रोत मोडेलहरू PyTorch वा Safetensors वेटका रूपमा वितरण गरिन्छन्, त्यसैले रूपान्तरण गर्नुपर्छ।

![अनुकूलित मोडेल कम्पाइलेसन पाइपलाइन](../../../images/custom-model-pipeline.svg)

### Model Builder ले के गर्छ?

1. **डाउनलोड गर्छ** Hugging Face बाट स्रोत मोडेल (वा स्थानीय पथबाट पढ्छ).
2. **रूपान्तरण गर्छ** PyTorch / वा Safetensors वेटलाई ONNX ढाँचामा।
3. **क्वान्टाइज गर्छ** मोडेललाई कम प्रेसिजनमा (उदाहरणका लागि, int4) ताकि मेमोरी प्रयोग घटोस् र थ्रुपुट बढोस्।
4. **उत्पन्न गर्छ** ONNX Runtime GenAI कन्फिगरेसन (`genai_config.json`), च्याट टेम्प्लेट (`chat_template.jinja`)र टोकनाइजरका सबै फाइलहरू, ताकि Foundry Local ले मोडेल लोड गरेर उपलब्ध गराउन सकोस्।

### ONNX Runtime GenAI Model Builder र Microsoft Olive

तपाईंले मोडेल अप्टिमाइजेसनका वैकल्पिक उपकरणका रूपमा **Microsoft Olive** को उल्लेख भेट्न सक्नुहुन्छ। दुवै उपकरणले ONNX मोडेल बनाउन सक्छन्, तर तिनका उद्देश्य र फाइदा-बेफाइदा फरक छन्:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **प्याकेज** | `onnxruntime-genai` | `olive-ai` |
| **मुख्य उद्देश्य** | ONNX Runtime GenAI इन्फरेन्सका लागि जेनेरेटिभ AI मोडेलहरू रूपान्तरण र क्वान्टाइज गर्ने | धेरै ब्याकएन्ड र हार्डवेयर लक्ष्यहरूलाई समर्थन गर्ने, सुरुदेखि अन्त्यसम्मको मोडेल अप्टिमाइजेसन फ्रेमवर्क |
| **प्रयोग गर्न सजिलो** | एउटै आदेश — एक चरणमा रूपान्तरण र क्वान्टाइजेसन | वर्कफ्लोमा आधारित — YAML मार्फत कन्फिगर गर्न मिल्ने बहु-पास पाइपलाइनहरू/JSON |
| **आउटपुट ढाँचा** | ONNX Runtime GenAI ढाँचा | वर्कफ्लोअनुसार जेनेरिक ONNX, ONNX Runtime GenAI वा अन्य ढाँचाहरू |
| **हार्डवेयर लक्ष्यहरू** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN र अन्य |
| **क्वान्टाइजेसन विकल्पहरू** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, साथै ग्राफ अप्टिमाइजेसन र तहगत ट्युनिङ |
| **मोडेलको दायरा** | जेनेरेटिभ AI मोडेलहरू (LLM, SLM) | ONNX मा रूपान्तरण गर्न मिल्ने कुनै पनि मोडेल (भिजन, NLP, अडियो, मल्टिमोडल) |
| **सबैभन्दा उपयुक्त** | स्थानीय इन्फरेन्सका लागि एउटा मोडेल छिटो कम्पाइल गर्न | सूक्ष्म अप्टिमाइजेसन नियन्त्रण चाहिने उत्पादन पाइपलाइनहरू |
| **निर्भरताको आकार** | मध्यम (PyTorch, Transformers, ONNX Runtime) | ठूलो (यसमा Olive फ्रेमवर्क र वर्कफ्लोअनुसार वैकल्पिक अतिरिक्त प्याकेजहरू थपिन्छन्) |
| **Foundry Local सँगको एकीकरण** | अनुकूल एसेट र दर्ता आवश्यक हुन्छ | छानिएको रेसिपी र आउटपुट ढाँचामा निर्भर गर्छ |

> **टिप्पणी:** Model Builder को आउटपुट र हार्डवेयर समर्थन संस्करण तथा मोडेलअनुसार फरक हुन्छ। हालको [Foundry Local कम्पाइलेसन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) मा Olive प्रयोग गरिएको छ; अद्यावधिक रूपान्तरण प्रक्रियाका लागि त्यो र [Olive दस्तावेजीकरण](https://microsoft.github.io/Olive/) जाँच्नुहोस्। कम्पाइलेसन गाइडमा लिङ्क गरिएको रेसिपी रिपोजिटरी जाँच गर्दा उपलब्ध थिएन।

> **टिप्पणी:** यस प्रयोगशालामा Qwen3 रूपान्तरण र त्यसपछिको दर्ता हालका उपकरणहरूसँग सुरुदेखि अन्त्यसम्म पुनःपरीक्षण गरिएको छैन। ती असफल भएमा, हालको Foundry Local कम्पाइलेसन गाइड र त्यसले समर्थन गर्ने रेसिपी प्रयोग गर्नुहोस्।

---

## प्रयोगशालाका अभ्यासहरू

### अभ्यास १: ONNX Runtime GenAI Model Builder स्थापना गर्ने

model builder उपकरण समावेश भएको ONNX Runtime GenAI प्याकेज स्थापना गर्नुहोस्:

```bash
pip install onnxruntime-genai
```

model builder उपलब्ध छ कि छैन जाँचेर स्थापना प्रमाणित गर्नुहोस्:

```bash
python -m onnxruntime_genai.models.builder --help
```

तपाईंले यस्ता प्यारामिटरहरू देखाउने मद्दत आउटपुट पाउनुहुनेछ `-m` (मोडेलको नाम), `-o` (आउटपुट पथ), `-p` (प्रेसिजन)र `-e` (एक्जिक्युशन प्रोभाइडर).

> **टिप्पणी:** Model Builder लाई PyTorch, Transformers, ONNX IR लगायतका प्याकेजहरू आवश्यक पर्छन्। `onnxruntime-genai` प्याकेजले मात्र यी builder निर्भरताहरू स्थापना नगर्न सक्छ। मद्दत आदेशले मोड्युल हराइरहेको देखाएमा, स्वीकृत प्याकेज स्रोतबाट आवश्यक निर्भरताहरू स्थापना गरेर फेरि प्रयास गर्नुहोस्।

तपाईंलाई विश्वास लाग्ने स्रोतबाट मात्र मोडेल डाउनलोड गर्नुहोस् र तिनका इजाजतपत्र जाँच्नुहोस्। Builder को `hf_remote=true` विकल्पले मोडेलले उपलब्ध गराएको कोड चलाउन दिन्छ; त्यो कोड जाँचेर विश्वास नगरेसम्म यो विकल्प बन्द राख्नुहोस्। [builder दस्तावेजीकरण](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### हेर्नुहोस्। अभ्यास २: Qwen3-0.6B लाई CPU का लागि कम्पाइल गर्ने

Hugging Face बाट Qwen3-0.6B मोडेल डाउनलोड गरी int4 क्वान्टाइजेसनसहित CPU इन्फरेन्सका लागि कम्पाइल गर्न तलको आदेश चलाउनुहोस्:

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

#### हरेक प्यारामिटरले गर्ने काम

| प्यारामिटर | उद्देश्य | प्रयोग गरिएको मान |
|-----------|---------|------------|
| `-m` | Hugging Face मोडेल ID वा स्थानीय डाइरेक्टरी पथ | `Qwen/Qwen3-0.6B` |
| `-o` | कम्पाइल गरिएको ONNX मोडेल बचत गरिने डाइरेक्टरी | `models/qwen3` |
| `-p` | कम्पाइलेसनको बेला लागू गरिने क्वान्टाइजेसन प्रेसिजन | `int4` |
| `-e` | ONNX Runtime एक्जिक्युशन प्रोभाइडर (लक्षित हार्डवेयर) | `cpu` |
| `--extra_options hf_token=false` | Hugging Face प्रमाणीकरण छोड्छ (सार्वजनिक मोडेलका लागि ठीक छ) | `hf_token=false` |

कम्पाइलेसनको समय र मेमोरी प्रयोग हार्डवेयर, मोडेल र builder संस्करणमा निर्भर हुन्छ।

आदेश पूरा भएपछि तपाईंले `models/qwen3` डाइरेक्टरीभित्र कम्पाइल गरिएका मोडेल फाइलहरू देख्नुपर्छ। आउटपुट जाँच्नुहोस्:

```bash
ls models/qwen3
```

यी फाइलहरू खोज्नुहोस् `genai_config.json`, ONNX मोडेल एसेट र टोकनाइजर कन्फिगरेसन। नाम र सहयोगी फाइलहरू मोडेल तथा builder संस्करणअनुसार फरक हुन सक्छन्।

---

### अभ्यास ३: GPU का लागि कम्पाइल गर्ने (वैकल्पिक)

तपाईंसँग CUDA समर्थन भएको NVIDIA GPU छ भने, छिटो इन्फरेन्सका लागि GPU-अनुकूलित संस्करण कम्पाइल गर्न सक्नुहुन्छ:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **टिप्पणी:** GPU कम्पाइलेसनका लागि `onnxruntime-gpu` र काम गर्ने CUDA स्थापना आवश्यक पर्छ। यी उपलब्ध नभएमा, model builder ले त्रुटि देखाउनेछ। यो अभ्यास छोडेर CPU संस्करणबाट जारी राख्न सक्नुहुन्छ।

#### हार्डवेयरअनुसार कम्पाइलेसन सन्दर्भ

| लक्ष्य | एक्जिक्युशन प्रोभाइडर (`-e`) | सिफारिस गरिएको प्रेसिजन (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` वा `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` वा `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### प्रेसिजनका फाइदा-बेफाइदा

| प्रेसिजन | आकार | विचार गर्नुपर्ने कुरा |
|-----------|------|----------------|
| `fp32` | ठूलो | आधाररेखा; आफ्नो हार्डवेयरमा तुलना गर्नुहोस् |
| `fp16` | fp32 भन्दा सानो | समर्थित GPU हार्डवेयरका लागि प्रायः उपयुक्त |
| `int8` | वेटहरू साना | आफ्नो मोडेलको गुणस्तर र गति मापन गर्नुहोस् |
| `int4` | वेटहरू साना | आफ्नो मोडेलको गुणस्तर र गति मापन गर्नुहोस् |

क्वान्टाइजेसनले फरक मोडेल र उपकरणमा गुणस्तर तथा कार्यसम्पादनलाई फरक-फरक असर गर्न सक्छ। आफ्नो मोडेल र एक्जिक्युशन प्रोभाइडरले समर्थन गर्ने विकल्पहरूको बेन्चमार्क गर्नुहोस्।

समर्थित CUDA कन्फिगरेसनका लागि builder ले BF16 इनपुट र आउटपुट प्रकारका लागि `--extra_options use_cuda_bf16=true` पनि उपलब्ध गराउँछ। मोडेल र संस्करणका सीमितताबारे [builder सन्दर्भ](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) जाँच्नुहोस्; BF16 माथिका `-p` मानहरूको सार्वभौमिक विकल्प होइन।

---

### अभ्यास ४: मोडेल कन्फिगरेसन जाँच्ने

कम्पाइल गरिएको डाइरेक्टरीमा `genai_config.json` र मोडेलका टोकनाइजर तथा च्याट-टेम्प्लेट फाइलहरू हुनुपर्छ। ठ्याक्कै कुन फाइलहरू हुन्छन् र टेम्प्लेटको ढाँचा कस्तो हुन्छ भन्ने कुरा मोडेल र रूपान्तरण उपकरणमा निर्भर गर्छ। आउटपुट फरक भएमा [हालको कम्पाइलेसन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) जाँच्नुहोस्।

#### चरण १: कम्पाइल गरिएको आउटपुट जाँच्ने

कम्पाइल गरिएको मोडेल डाइरेक्टरीका सामग्रीहरू सूचीबद्ध गर्नुहोस्:

```bash
ls models/qwen3
```

उत्पन्न ONNX एसेटहरू, `genai_config.json`र टोकनाइजर फाइलहरू जाँच्नुहोस्। छुट्टै च्याट-टेम्प्लेट फाइल नहुन पनि सक्छ।

#### चरण २: SDK क्यास खोजका लागि मेटाडेटा बनाउने

हालको कम्पाइलेसन गाइडले SDK क्यास खोजका लागि कम्पाइल गरिएको मोडेलको नाम दिन `inference_model.json` फाइल प्रयोग गर्छ। रिपोजिटरीको मूल डाइरेक्टरीमा नामको Python स्क्रिप्ट बनाउनुहोस् `generate_model_metadata.py` **रिपोजिटरीको मूल डाइरेक्टरीमा**:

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

रिपोजिटरीको मूल डाइरेक्टरीबाट स्क्रिप्ट चलाउनुहोस्:

```bash
python generate_model_metadata.py
```

ले `Name` SDK क्यास उदाहरणका लागि कम्पाइल गरिएको मोडेल चिनाउँछ। क्याटलगको मोडेलसँग नमिसियोस् भनेर अभ्यास ६ मा CLI दर्ताका लागि पनि यही अद्वितीय नाम प्रयोग गरिएको छ `qwen3-0.6b` मोडेलसँग।

#### चरण ३: कन्फिगरेसन प्रमाणित गर्ने

खोल्नुहोस् `models/qwen3/inference_model.json` र त्यसमा `Name` फिल्ड छ भनी पुष्टि गर्नुहोस्। मोडेलका टोकनाइजर र च्याट-टेम्प्लेट फाइलहरू यस मेटाडेटाभन्दा छुट्टै हुन्छन्।

---

### अभ्यास ५: मोडेल डाइरेक्टरीको संरचना जाँच्ने

Model Builder ले सबै कम्पाइल गरिएका फाइलहरू तपाईंले निर्दिष्ट गरेको आउटपुट डाइरेक्टरीमै राख्छ। अन्तिम संरचना सही छ कि छैन जाँच्नुहोस्:

```bash
ls models/qwen3
```

डाइरेक्टरीमा यस्ता फाइलहरू हुन सक्छन्; नाम र सहयोगी एसेटहरू builder तथा मोडेलअनुसार फरक हुन्छन्:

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

CLI लाई `genai_config.json` र त्यसका मोडेल एसेटहरू भएको अनुकूल डाइरेक्टरी आवश्यक पर्छ।

---

### अभ्यास ६: मोडेललाई CLI मा दर्ता गर्ने

छुट्टै मोडेल ID प्रयोग गरेर कम्पाइल गरिएको फोल्डर दर्ता गर्नुहोस्। दर्ताले विद्यमान फाइलहरूलाई सन्दर्भ गर्छ; तिनलाई क्यासमा प्रतिलिपि गर्दैन:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

दर्ता गरिएको मोडेल जाँच्नुहोस्:

```bash
foundry model info qwen3-workshop:1
```

दर्ता प्रयोगमा रहँदासम्म कम्पाइल गरिएको डाइरेक्टरी यथास्थानमा राख्नुहोस्। `foundry cache cd` ले क्यास डाइरेक्टरी परिवर्तन गर्छ; मोडेल दर्ता गर्दैन।

---

### अभ्यास ७: CLI मार्फत अनुकूलित मोडेल चलाउने

तपाईंले दर्ता गर्नुभएको मोडेल ID प्रयोग गरेर अन्तरक्रियात्मक च्याट सत्र सुरु गर्नुहोस्:

```bash
foundry run qwen3-workshop:1 --verbose
```

यो `--verbose` फ्ल्यागले थप निदानसम्बन्धी जानकारी देखाउँछ, जुन आफूले बनाएको मोडेल पहिलो पटक परीक्षण गर्दा उपयोगी हुन्छ। मोडेल सफलतापूर्वक लोड भयो भने अन्तरक्रियात्मक प्रम्प्ट देख्नुहुनेछ। केही सन्देशहरू पठाएर हेर्नुहोस्:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

टाइप गर्नुहोस् `exit` वा सत्र अन्त्य गर्न `Ctrl+C` थिच्नुहोस्।

> **समस्या निवारण:** मोडेल लोड हुन सकेन भने, निम्न कुराहरू जाँच गर्नुहोस्:
> - `genai_config.json` फाइल मोडेल बिल्डरले बनाएको हो।
> - कम्पाइल गरिएको फोल्डर अझै पनि यहाँ पठाइएको पथमै छ `foundry model register`.
> - ONNX मोडेल फाइलहरू सही डाइरेक्टरीमा छन्।
> - मोडेल, रनटाइम र चयन गरिएको एक्जिक्युसन प्रोभाइडरका लागि पर्याप्त RAM उपलब्ध छ।
> - यदि मोडेलले `<think>...</think>` ट्यागहरू निकाल्छ भने, समर्थित थिङ्किङ सेटिङहरूका लागि त्यस मोडेलको विशिष्ट कागजात र च्याट टेम्प्लेट जाँच गर्नुहोस्।

---

### अभ्यास ८: REST API मार्फत आफूले बनाएको मोडेललाई क्वेरी गर्नुहोस्

यदि तपाईंले अभ्यास ७ मा अन्तरक्रियात्मक सत्रबाट बाहिरिनुभएको थियो भने, मोडेल लोड नभएको हुन सक्छ। पहिले Foundry Local सेवा सुरु गर्नुहोस् र मोडेल लोड गर्नुहोस्:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

सेवा कुन पोर्टमा चलिरहेको छ जाँच गर्नुहोस्:

```bash
foundry server status
```

त्यसपछि अनुरोध पठाउनुहोस् (फरक भएमा बदल्नुहोस् `5273` आफ्नो वास्तविक पोर्टले):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows सम्बन्धी टिप्पणी:** माथिको `curl` कमाण्डले bash सिन्ट्याक्स प्रयोग गर्छ। Windows मा, यसको सट्टा तलको PowerShell `Invoke-RestMethod` cmdlet प्रयोग गर्नुहोस्।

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

### अभ्यास ९: OpenAI SDK सँग आफूले बनाएको मोडेल प्रयोग गर्नुहोस्

तपाईंले बिल्ट-इन मोडेलहरूका लागि प्रयोग गर्नुभएको ठ्याक्कै उही OpenAI SDK कोड प्रयोग गरेर आफूले बनाएको मोडेलमा जडान गर्न सक्नुहुन्छ (हेर्नुहोस् [भाग ३](part3-sdk-and-apis.md))। फरक भनेको मोडेलको नाम मात्र हो।

हरेक उदाहरणमा, यसलाई `5273` अभ्यास ८ मा रिपोर्ट गरिएको पोर्टले बदल्नुहोस्। अनुरोध पठाउँदा सेवा चलिरहेको र दर्ता गरिएको मोडेल लोड भएको हुनुपर्छ। `foundry server status` ले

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

> **मुख्य कुरा:** अनुकूल दर्ता गरिएका मोडेलहरूले एउटै स्थानीय API प्रयोग गर्छन्। छुट्टाछुट्टै मोडेलहरूले फरक सुविधा र अनुरोध प्यारामिटरहरू समर्थन गर्न सक्छन्।

---

### अभ्यास १०: Foundry Local SDK मार्फत आफूले बनाएको मोडेल परीक्षण गर्नुहोस्

CLI दर्ता र SDK-व्यवस्थित मोडेल क्याटलग आफूले बनाएको मोडेल फेला पार्ने दुई छुट्टाछुट्टै तरिका हुन्। SDK-व्यवस्थित इन्फरेन्सिङ अन्वेषण गर्न Python, JavaScript वा C का# उदाहरणहरू [हालको कम्पाइलेसन गाइडमा](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

SDK को मोडेल-क्यास डाइरेक्टरीलाई आफ्नो कम्पाइल गरिएको मोडेल डाइरेक्टरीको **माथिल्लो डाइरेक्टरीमा** सेट गर्नुहोस्, क्यास गरिएका मोडेलहरूमध्येबाट `qwen3-workshop:1` छान्नुहोस्, र प्रयोगपछि त्यसलाई अनलोड गर्नुहोस्। गाइडका उदाहरणहरूले फरक मोडेल नाम र पथ प्रयोग गर्छन्, त्यसैले यो अभ्यासका लागि दुवैलाई मिलाउनुहोस्। SDK क्यास खोज र Qwen3 रूपान्तरणलाई यो कार्यशालाका लागि सुरुदेखि अन्त्यसम्म पुनः प्रमाणीकरण गरिएको छैन।

---

## कम्पाइल गर्न मोडेल छान्दै

यो प्रयोगशालामा Qwen3-0.6B लाई सन्दर्भ उदाहरणका रूपमा प्रयोग गरिएको छ, किनभने यो सानो छ, छिटो कम्पाइल हुन्छ र Apache 2.0 इजाजतपत्रअन्तर्गत निःशुल्क उपलब्ध छ। तर, तपाईं अरू धेरै मोडेलहरू पनि कम्पाइल गर्न सक्नुहुन्छ। यहाँ केही सुझावहरू छन्:

| मोडेल | Hugging Face ID | प्यारामिटरहरू | इजाजतपत्र | टिप्पणीहरू |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | अत्यन्त सानो, छिटो कम्पाइलेसन, परीक्षणका लागि उपयुक्त |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | अझ राम्रो गुणस्तर, कम्पाइल हुन अझै छिटो |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | उच्च गुणस्तर, बढी RAM चाहिन्छ |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Hugging Face मा इजाजतपत्र स्वीकृत गर्नुपर्छ |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | उच्च गुणस्तर, ठूलो डाउनलोड र लामो कम्पाइलेसन |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Foundry Local क्याटलगमा पहिले नै उपलब्ध (तुलना गर्न उपयोगी) |

> **इजाजतपत्रसम्बन्धी सम्झना:** मोडेल प्रयोग गर्नुअघि सधैँ Hugging Face मा यसको इजाजतपत्र जाँच गर्नुहोस्। केही मोडेलहरू (जस्तै Llama) डाउनलोड गर्नुअघि इजाजतपत्र सम्झौता स्वीकार गर्न र यहाँ प्रमाणीकरण गर्न `huggingface-cli login` आवश्यक हुन्छ।

---

## अवधारणाहरू: आफूले बनाएका मोडेलहरू कहिले प्रयोग गर्ने

| परिदृश्य | आफ्नै मोडेल किन कम्पाइल गर्ने? |
|----------|----------------------|
| **तपाईंलाई चाहिएको मोडेल क्याटलगमा छैन** | Foundry Local क्याटलग छानेर राखिएको हुन्छ। आफूले चाहेको मोडेल सूचीमा छैन भने, आफैँ कम्पाइल गर्नुहोस्। |
| **फाइन-ट्युन गरिएका मोडेलहरू** | डोमेन-विशेष डेटामा मोडेल फाइन-ट्युन गर्नुभएको छ भने, आफ्नै वेटहरू कम्पाइल गर्नुपर्छ। |
| **विशिष्ट क्वान्टाइजेसन आवश्यकताहरू** | तपाईंलाई क्याटलगको पूर्वनिर्धारित विकल्पभन्दा फरक प्रेसिजन वा क्वान्टाइजेसन रणनीति चाहिन सक्छ। |
| **नयाँ मोडेल रिलिजहरू** | Hugging Face मा नयाँ मोडेल रिलिज हुँदा, त्यो अझै Foundry Local क्याटलगमा नआएको हुन सक्छ। आफैँ कम्पाइल गर्दा त्यसमा तुरुन्त पहुँच पाउनुहुन्छ। |
| **अनुसन्धान र प्रयोग** | उत्पादनका लागि कुनै विकल्पमा प्रतिबद्ध हुनुअघि स्थानीय रूपमा फरक मोडेल आर्किटेक्चर, आकार वा कन्फिगरेसनहरू परीक्षण गर्दै। |

---

## सारांश

यस प्रयोगशालामा तपाईंले निम्न कुराहरू सिक्नुभयो:

| चरण | तपाईंले गरेको काम |
|------|-------------|
| 1 | ONNX Runtime GenAI model builder स्थापना गर्नुभयो |
| 2 | Hugging Face बाट `Qwen/Qwen3-0.6B` लाई अनुकूलित ONNX मोडेलमा कम्पाइल गर्नुभयो |
| 3 | SDK क्यास खोजका लागि मोडेल मेटाडेटा सिर्जना गर्नुभयो |
| 4 | CLI मा कम्पाइल गरिएको मोडेल दर्ता गर्नुभयो |
| 5 | CLI मार्फत आफूले बनाएको मोडेलसँग अन्तरक्रियात्मक च्याट गर्नुभयो |
| 6 | OpenAI-सँग अनुकूल REST API मार्फत मोडेललाई क्वेरी गर्नुभयो |
| 7 | Python, JavaScript र C बाट जडान गर्नुभयो# OpenAI SDK प्रयोग गरेर |
| 8 | आफूले बनाएका मोडेलका लागि हालका SDK उदाहरणहरू अन्वेषण गर्नुभयो |

अनुकूल मोडेलहरूका लागि समर्थित आर्किटेक्चर, ONNX Runtime GenAI सम्पत्तिहरू र उपयुक्त कन्फिगरेसन आवश्यक पर्छ। OpenAI-सँग अनुकूल API ले क्लाइन्टहरूलाई स्थानीय सेवामार्फत दर्ता गरिएको मोडेल प्रयोग गर्न दिन्छ।

---

## मुख्य सिकाइहरू

| अवधारणा | विवरण |
|---------|--------|
| ONNX Runtime GenAI Model Builder | एकै कमाण्डमा क्वान्टाइजेसनसहित Hugging Face मोडेलहरूलाई ONNX ढाँचामा रूपान्तरण गर्छ |
| ONNX ढाँचा | Foundry Local लाई ONNX Runtime GenAI कन्फिगरेसनसहितका ONNX मोडेलहरू चाहिन्छ |
| च्याट टेम्प्लेटहरू | मोडेलको टोकेनाइजर र टेम्प्लेटले प्रम्प्टहरू कसरी ढाँचाबद्ध गर्ने भन्ने बताउँछन् |
| हार्डवेयर लक्ष्यहरू | CPU, NVIDIA GPU का लागि कम्पाइल गर्नुहोस् (CUDA), DirectML (Windows GPU)वा आफ्नो हार्डवेयरअनुसार WebGPU का लागि |
| क्वान्टाइजेसन | कम प्रेसिजनले (int4) केही शुद्धता घटाएर आकार कम गर्छ र गति बढाउँछ; fp16 ले GPU मा उच्च गुणस्तर कायम राख्छ |
| API अनुकूलता | आफूले बनाएका मोडेलहरूले बिल्ट-इन मोडेलसरह OpenAI-सँग अनुकूल API प्रयोग गर्छन् |
| Foundry Local SDK | आफूले बनाएको मोडेल फेला पार्न SDK को क्यास वा स्थानीय क्याटलग कन्फिगर गर्नुहोस् |

---

## थप अध्ययन

| स्रोत | लिङ्क |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local का आफूले बनाएका मोडेलसम्बन्धी गाइड | [Foundry Local का लागि मोडेलहरू कम्पाइल गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 मोडेल परिवार | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive कागजात | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## अर्का चरणहरू

अगाडि बढ्नुहोस् [भाग ११: स्थानीय मोडेलहरूसँग टुल कलिङ](part11-tool-calling.md) आफ्ना स्थानीय मोडेललाई बाह्य फङ्सनहरू कल गर्न कसरी सक्षम बनाउने भन्ने सिक्न।

[← भाग ९: Whisper मार्फत आवाज ट्रान्सक्रिप्सन](part9-whisper-voice-transcription.md) | [भाग ११: टुल कलिङ →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->