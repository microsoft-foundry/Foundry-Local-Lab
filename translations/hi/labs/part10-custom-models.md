![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग 10: Foundry Local के साथ कस्टम या Hugging Face मॉडल का उपयोग

> **लक्ष्य:** जानें कि किसी संगत Hugging Face मॉडल को ONNX फ़ॉर्मैट में कैसे संकलित करें, उसे Foundry Local में कैसे पंजीकृत करें, और CLI तथा OpenAI-संगत API का उपयोग कैसे करें।

## अवलोकन

Foundry Local पहले से संकलित मॉडलों की एक सूची के साथ आता है, लेकिन आप केवल उसी सूची तक सीमित नहीं हैं। कुछ भाषा मॉडल जो [Hugging Face](https://huggingface.co/) पर उपलब्ध हैं या PyTorch में स्थानीय रूप से संग्रहीत हैं / Safetensors फ़ॉर्मैट को संगत ONNX Runtime GenAI मॉडल में बदला जा सकता है। समर्थन मॉडल आर्किटेक्चर, रूपांतरण टूल और लक्ष्य हार्डवेयर पर निर्भर करता है।

नीचे दिए गए अभ्यासों में **ONNX Runtime GenAI Model Builder**. का उपयोग किया गया है। Microsoft इनके बारे में भी दस्तावेज़ उपलब्ध कराता है: [Olive for model compilation](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) और मौजूदा मॉडल-विशिष्ट रेसिपी देखने की सलाह देता है। रूपांतरण कमांड और समर्थित आर्किटेक्चर रिलीज़ के बीच बदल सकते हैं।

इस लैब में उदाहरण के तौर पर Hugging Face से **Qwen/Qwen3-0.6B** का उपयोग किया गया है। इस उदाहरण के लिए मॉडल डाउनलोड करना होगा और इसे सभी मौजूदा model-builder रिलीज़ के साथ दोबारा सत्यापित नहीं किया गया है। यदि रूपांतरण विफल हो, तो आगे बढ़ने से पहले मौजूदा [Foundry Local संकलन मार्गदर्शिका](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) और मॉडल की रेसिपी देखें।

---

## सीखने के उद्देश्य

इस लैब के अंत तक आप ये कर सकेंगे:

- समझा सकेंगे कि कस्टम मॉडल संकलन क्यों उपयोगी है और इसकी आवश्यकता कब पड़ सकती है
- ONNX Runtime GenAI model builder इंस्टॉल कर सकेंगे
- एक ही कमांड से Hugging Face मॉडल को अनुकूलित ONNX फ़ॉर्मैट में संकलित कर सकेंगे
- संकलन के मुख्य पैरामीटर समझ सकेंगे (एक्ज़ीक्यूशन प्रोवाइडर, प्रिसिज़न)
- SDK cache discovery के लिए मॉडल मेटाडेटा बना सकेंगे
- Foundry Local CLI के साथ संगत संकलित मॉडल पंजीकृत कर सकेंगे
- CLI, REST API और OpenAI SDK का उपयोग करके कस्टम मॉडल पर inference चला सकेंगे

---

## पूर्वापेक्षाएँ

| आवश्यकता | विवरण |
|-------------|---------|
| **Foundry Local CLI** | इंस्टॉल किया हुआ और आपके `PATH` ([भाग 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | वर्कशॉप द्वारा समर्थित Python रेंज; builder की अपनी संस्करण आवश्यकताएँ भी हैं |
| **pip** | Python पैकेज मैनेजर |
| **डिस्क स्थान** | स्रोत और संकलित मॉडल फ़ाइलों के लिए कम-से-कम 5 GB खाली स्थान |
| **Hugging Face खाता** | कुछ मॉडल डाउनलोड करने से पहले लाइसेंस स्वीकार करना आवश्यक है। Qwen3-0.6B Apache 2.0 लाइसेंस का उपयोग करता है और निःशुल्क उपलब्ध है। |

---

## पर्यावरण सेटअप

मॉडल संकलन के लिए कई बड़े Python पैकेज आवश्यक हैं (PyTorch, ONNX Runtime GenAI, Transformers)। इनके कारण आपके सिस्टम Python या अन्य प्रोजेक्ट प्रभावित न हों, इसलिए इनके लिए अलग वर्चुअल एनवायरनमेंट बनाएँ।

```bash
# From the repository root
python -m venv .venv
```

एनवायरनमेंट सक्रिय करें:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

डिपेंडेंसी समाधान की समस्याओं से बचने के लिए pip अपग्रेड करें:

```bash
python -m pip install --upgrade pip
```

> **सुझाव:** यदि आपके पास पहले की लैब का `.venv` पहले से है, तो आप उसका फिर से उपयोग कर सकते हैं। आगे बढ़ने से पहले बस यह सुनिश्चित करें कि वह सक्रिय है।

---

## अवधारणा: संकलन पाइपलाइन

Foundry Local के लिए ONNX फ़ॉर्मैट में मॉडल और ONNX Runtime GenAI कॉन्फ़िगरेशन आवश्यक हैं। Hugging Face पर मौजूद अधिकांश ओपन-सोर्स मॉडल PyTorch या Safetensors वेट के रूप में वितरित किए जाते हैं, इसलिए उन्हें बदलने का एक चरण आवश्यक है।

![कस्टम मॉडल संकलन पाइपलाइन](../../../images/custom-model-pipeline.svg)

### Model Builder क्या करता है?

1. **डाउनलोड करता है** Hugging Face से स्रोत मॉडल (या उसे किसी स्थानीय पथ से पढ़ता है).
2. **बदलता है** PyTorch या / Safetensors वेट को ONNX फ़ॉर्मैट में।
3. **क्वांटाइज़ करता है** मॉडल को कम प्रिसिज़न में (उदाहरण के लिए, int4) ताकि मेमोरी का उपयोग घटे और थ्रूपुट बेहतर हो।
4. **तैयार करता है** ONNX Runtime GenAI कॉन्फ़िगरेशन (`genai_config.json`)، चैट टेम्पलेट (`chat_template.jinja`)और सभी टोकनाइज़र फ़ाइलें, ताकि Foundry Local मॉडल को लोड और सर्व कर सके।

### ONNX Runtime GenAI Model Builder बनाम Microsoft Olive

आपको **Microsoft Olive** का उल्लेख मॉडल ऑप्टिमाइज़ेशन के वैकल्पिक टूल के रूप में मिल सकता है। दोनों टूल ONNX मॉडल बना सकते हैं, लेकिन इनके उद्देश्य अलग हैं और इनके लाभ-हानि भी अलग हैं:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **पैकेज** | `onnxruntime-genai` | `olive-ai` |
| **मुख्य उद्देश्य** | ONNX Runtime GenAI inference के लिए जनरेटिव AI मॉडलों को बदलना और क्वांटाइज़ करना | कई बैकएंड और हार्डवेयर लक्ष्यों का समर्थन करने वाला एंड-टू-एंड मॉडल ऑप्टिमाइज़ेशन फ़्रेमवर्क |
| **उपयोग में आसानी** | एक कमांड — एक चरण में रूपांतरण और क्वांटाइज़ेशन | वर्कफ़्लो-आधारित — YAML के साथ कॉन्फ़िगर करने योग्य, कई चरणों वाली पाइपलाइन/JSON |
| **आउटपुट फ़ॉर्मैट** | ONNX Runtime GenAI फ़ॉर्मैट | वर्कफ़्लो के आधार पर सामान्य ONNX, ONNX Runtime GenAI या अन्य फ़ॉर्मैट |
| **हार्डवेयर लक्ष्य** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN और अन्य |
| **क्वांटाइज़ेशन विकल्प** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, साथ ही ग्राफ़ ऑप्टिमाइज़ेशन और लेयर-वार ट्यूनिंग |
| **मॉडल का दायरा** | जनरेटिव AI मॉडल (LLM, SLM) | कोई भी ONNX में बदला जा सकने वाला मॉडल (विज़न, NLP, ऑडियो, मल्टीमॉडल) |
| **इनके लिए सबसे उपयुक्त** | स्थानीय inference के लिए किसी एक मॉडल का त्वरित संकलन | सूक्ष्म ऑप्टिमाइज़ेशन नियंत्रण की आवश्यकता वाली प्रोडक्शन पाइपलाइन |
| **डिपेंडेंसी का आकार** | मध्यम (PyTorch, Transformers, ONNX Runtime) | अधिक (इसमें Olive फ़्रेमवर्क और वर्कफ़्लो के अनुसार वैकल्पिक अतिरिक्त पैकेज शामिल हैं) |
| **Foundry Local के साथ एकीकरण** | संगत एसेट और पंजीकरण आवश्यक हैं | चुनी गई रेसिपी और आउटपुट फ़ॉर्मैट पर निर्भर करता है |

> **ध्यान दें:** Model Builder का आउटपुट और हार्डवेयर समर्थन संस्करण तथा मॉडल के अनुसार अलग-अलग होते हैं। मौजूदा [Foundry Local संकलन मार्गदर्शिका](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) में Olive का उपयोग किया गया है; अद्यतन रूपांतरण प्रक्रिया के लिए इसे और [Olive दस्तावेज़](https://microsoft.github.io/Olive/) को देखें। संकलन मार्गदर्शिका से लिंक किया गया रेसिपी रिपॉज़िटरी जाँच के समय उपलब्ध नहीं था।

> **ध्यान दें:** इस लैब में Qwen3 रूपांतरण और उसके बाद का पंजीकरण मौजूदा टूल के साथ शुरू से अंत तक दोबारा सत्यापित नहीं किया गया है। यदि ये विफल हों, तो मौजूदा Foundry Local संकलन मार्गदर्शिका और उसमें समर्थित रेसिपी का उपयोग करें।

---

## लैब अभ्यास

### अभ्यास 1: ONNX Runtime GenAI Model Builder इंस्टॉल करें

ONNX Runtime GenAI पैकेज इंस्टॉल करें, जिसमें model builder टूल शामिल है:

```bash
pip install onnxruntime-genai
```

यह जाँचकर इंस्टॉलेशन सत्यापित करें कि model builder उपलब्ध है:

```bash
python -m onnxruntime_genai.models.builder --help
```

आपको सहायता आउटपुट दिखना चाहिए, जिसमें ऐसे पैरामीटर सूचीबद्ध हों जैसे `-m` (मॉडल का नाम), `-o` (आउटपुट पथ), `-p` (प्रिसिज़न)और `-e` (एक्ज़ीक्यूशन प्रोवाइडर).

> **ध्यान दें:** Model Builder, PyTorch, Transformers, ONNX IR और अन्य पैकेजों पर निर्भर करता है। केवल `onnxruntime-genai` पैकेज इंस्टॉल करने से ये builder डिपेंडेंसी इंस्टॉल न भी हों। यदि सहायता कमांड किसी मॉड्यूल के गुम होने की सूचना दे, तो अपने स्वीकृत पैकेज स्रोत से आवश्यक डिपेंडेंसी इंस्टॉल करके फिर से प्रयास करें।

मॉडल केवल भरोसेमंद स्रोतों से डाउनलोड करें और उनके लाइसेंस जाँचें। Builder का `hf_remote=true` विकल्प मॉडल द्वारा दिया गया कोड चलाने की अनुमति देता है; जब तक आपने उस कोड की समीक्षा न की हो और उस पर भरोसा न हो, इसे अक्षम रखें। देखें: [builder दस्तावेज़](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### अभ्यास 2: CPU के लिए Qwen3-0.6B संकलित करें

Hugging Face से Qwen3-0.6B मॉडल डाउनलोड करने और int4 क्वांटाइज़ेशन के साथ CPU inference के लिए संकलित करने हेतु यह कमांड चलाएँ:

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

#### हर पैरामीटर का काम

| पैरामीटर | उद्देश्य | प्रयुक्त मान |
|-----------|---------|------------|
| `-m` | Hugging Face मॉडल ID या स्थानीय डायरेक्टरी पथ | `Qwen/Qwen3-0.6B` |
| `-o` | वह डायरेक्टरी जहाँ संकलित ONNX मॉडल सहेजा जाएगा | `models/qwen3` |
| `-p` | संकलन के दौरान लागू की जाने वाली क्वांटाइज़ेशन प्रिसिज़न | `int4` |
| `-e` | ONNX Runtime एक्ज़ीक्यूशन प्रोवाइडर (लक्ष्य हार्डवेयर) | `cpu` |
| `--extra_options hf_token=false` | Hugging Face प्रमाणीकरण छोड़ता है (सार्वजनिक मॉडलों के लिए ठीक है) | `hf_token=false` |

संकलन में लगने वाला समय और मेमोरी का उपयोग हार्डवेयर, मॉडल और builder संस्करण पर निर्भर करते हैं।

कमांड पूरी होने पर आपको एक `models/qwen3` डायरेक्टरी दिखनी चाहिए, जिसमें संकलित मॉडल फ़ाइलें होंगी। आउटपुट सत्यापित करें:

```bash
ls models/qwen3
```

यह देखें कि `genai_config.json`، ONNX मॉडल एसेट और टोकनाइज़र कॉन्फ़िगरेशन मौजूद हों। नाम और सहायक फ़ाइलें मॉडल और builder संस्करण के अनुसार अलग हो सकती हैं।

---

### अभ्यास 3: GPU के लिए संकलित करें (वैकल्पिक)

यदि आपके पास CUDA समर्थन वाला NVIDIA GPU है, तो तेज़ inference के लिए GPU-अनुकूलित वैरिएंट संकलित कर सकते हैं:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **ध्यान दें:** GPU संकलन के लिए `onnxruntime-gpu` और काम करने वाला CUDA इंस्टॉलेशन आवश्यक है। यदि ये उपलब्ध नहीं हैं, तो model builder त्रुटि बताएगा। आप इस अभ्यास को छोड़कर CPU वैरिएंट के साथ आगे बढ़ सकते हैं।

#### हार्डवेयर-विशिष्ट संकलन संदर्भ

| लक्ष्य | एक्ज़ीक्यूशन प्रोवाइडर (`-e`) | अनुशंसित प्रिसिज़न (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` या `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` या `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### प्रिसिज़न के बीच समझौते

| प्रिसिज़न | आकार | ध्यान देने योग्य बातें |
|-----------|------|----------------|
| `fp32` | बड़ा | आधार मान; अपने हार्डवेयर पर तुलना करें |
| `fp16` | fp32 से छोटा | अक्सर समर्थित GPU हार्डवेयर के लिए उपयुक्त |
| `int8` | छोटे वेट | अपने मॉडल के लिए गुणवत्ता और गति मापें |
| `int4` | छोटे वेट | अपने मॉडल के लिए गुणवत्ता और गति मापें |

क्वांटाइज़ेशन अलग-अलग मॉडलों और डिवाइस पर गुणवत्ता तथा प्रदर्शन को अलग-अलग तरह से प्रभावित कर सकता है। अपने मॉडल और एक्ज़ीक्यूशन प्रोवाइडर द्वारा समर्थित विकल्पों का बेंचमार्क करें।

समर्थित CUDA कॉन्फ़िगरेशन के लिए builder, BF16 इनपुट और आउटपुट प्रकारों हेतु `--extra_options use_cuda_bf16=true` भी उपलब्ध कराता है। मॉडल और संस्करण संबंधी सीमाओं के लिए [builder संदर्भ](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) देखें; BF16, ऊपर दिए गए `-p` मानों का सार्वभौमिक विकल्प नहीं है।

---

### अभ्यास 4: मॉडल कॉन्फ़िगरेशन की जाँच करें

संकलित डायरेक्टरी में `genai_config.json` और मॉडल के टोकनाइज़र तथा चैट-टेम्पलेट फ़ाइलें होनी चाहिए। सटीक फ़ाइलें और टेम्पलेट फ़ॉर्मैट मॉडल तथा रूपांतरण टूल पर निर्भर करते हैं। यदि आउटपुट अलग हो, तो [मौजूदा संकलन मार्गदर्शिका](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) देखें।

#### चरण 1: संकलित आउटपुट की जाँच करें

संकलित मॉडल डायरेक्टरी की सामग्री सूचीबद्ध करें:

```bash
ls models/qwen3
```

बनाए गए ONNX एसेट, `genai_config.json`और टोकनाइज़र फ़ाइलें देखें। अलग चैट-टेम्पलेट फ़ाइल मौजूद हो, यह ज़रूरी नहीं है।

#### चरण 2: SDK cache discovery के लिए मेटाडेटा बनाएँ

मौजूदा संकलन मार्गदर्शिका में संकलित मॉडल का नाम देने के लिए `inference_model.json` फ़ाइल का उपयोग किया गया है, ताकि SDK cache discovery हो सके। रिपॉज़िटरी रूट में `generate_model_metadata.py` **नाम की Python स्क्रिप्ट बनाएँ**:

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

रिपॉज़िटरी रूट से स्क्रिप्ट चलाएँ:

```bash
python generate_model_metadata.py
```

यह `Name` SDK cache उदाहरण के लिए संकलित मॉडल की पहचान करता है। कैटलॉग के `qwen3-0.6b` मॉडल से भ्रम न हो, इसलिए अभ्यास 6 में CLI पंजीकरण के लिए भी इसी विशिष्ट नाम का उपयोग किया गया है।

#### चरण 3: कॉन्फ़िगरेशन सत्यापित करें

खोलें `models/qwen3/inference_model.json` और पुष्टि करें कि उसमें `Name` फ़ील्ड मौजूद है। मॉडल की टोकनाइज़र और चैट-टेम्पलेट फ़ाइलें इस मेटाडेटा से अलग होती हैं।

---

### अभ्यास 5: मॉडल डायरेक्टरी की संरचना सत्यापित करें

Model Builder सभी संकलित फ़ाइलें सीधे आपके द्वारा निर्दिष्ट आउटपुट डायरेक्टरी में रखता है। सत्यापित करें कि अंतिम संरचना सही दिखती है:

```bash
ls models/qwen3
```

डायरेक्टरी में इस तरह की फ़ाइलें हो सकती हैं; नाम और सहायक एसेट builder तथा मॉडल पर निर्भर करते हैं:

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

CLI के लिए संगत डायरेक्टरी आवश्यक है, जिसमें `genai_config.json` और उसके मॉडल एसेट हों।

---

### अभ्यास 6: मॉडल को CLI के साथ पंजीकृत करें

एक अलग मॉडल ID का उपयोग करके संकलित फ़ोल्डर पंजीकृत करें। पंजीकरण मौजूदा फ़ाइलों का संदर्भ देता है; उन्हें कैश में कॉपी नहीं करता:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

पंजीकृत मॉडल की जाँच करें:

```bash
foundry model info qwen3-workshop:1
```

पंजीकरण के उपयोग में रहने तक संकलित डायरेक्टरी को यथावत रखें। `foundry cache cd` कैश डायरेक्टरी बदलता है; यह मॉडल पंजीकृत नहीं करता।

---

### अभ्यास 7: CLI के साथ कस्टम मॉडल चलाएँ

आपने जिस मॉडल ID को पंजीकृत किया है, उसके साथ एक इंटरैक्टिव चैट सत्र शुरू करें:

```bash
foundry run qwen3-workshop:1 --verbose
```

यह `--verbose` फ़्लैग अतिरिक्त निदान संबंधी जानकारी दिखाता है, जो किसी कस्टम मॉडल को पहली बार जाँचते समय उपयोगी होती है। यदि मॉडल सफलतापूर्वक लोड हो जाता है, तो आपको एक इंटरैक्टिव प्रॉम्प्ट दिखाई देगा। कुछ संदेश भेजकर देखें:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

टाइप करें `exit` या दबाएँ `Ctrl+C` सत्र समाप्त करने के लिए।

> **समस्या निवारण:** यदि मॉडल लोड नहीं होता है, तो निम्नलिखित जाँचें:
> - `genai_config.json` फ़ाइल मॉडल बिल्डर द्वारा बनाई गई थी।
> - संकलित फ़ोल्डर अब भी उस पथ पर मौजूद है जो `foundry model register`.
> - ONNX मॉडल फ़ाइलें सही डायरेक्टरी में हैं।
> - मॉडल, रनटाइम और चुने गए निष्पादन प्रदाता के लिए आपके पास पर्याप्त उपलब्ध RAM है।
> - यदि मॉडल `<think>...</think>` टैग उत्सर्जित करता है, तो समर्थित थिंकिंग सेटिंग के लिए उसके मॉडल-विशिष्ट दस्तावेज़ और चैट टेम्पलेट देखें।

---

### अभ्यास 8: REST API के माध्यम से कस्टम मॉडल से क्वेरी करें

यदि आपने अभ्यास 7 में इंटरैक्टिव सत्र से बाहर निकल लिया था, तो हो सकता है कि मॉडल अब लोड न हो। पहले Foundry Local सेवा शुरू करें और मॉडल लोड करें:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

जाँचें कि सेवा किस पोर्ट पर चल रही है:

```bash
foundry server status
```

फिर एक अनुरोध भेजें (बदलें `5273` यदि यह अलग हो, तो अपने वास्तविक पोर्ट से):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows संबंधी नोट:** ऊपर दिया गया `curl` कमांड bash सिंटैक्स का उपयोग करता है। Windows पर, इसके बजाय नीचे दिया गया PowerShell `Invoke-RestMethod` cmdlet उपयोग करें।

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

### अभ्यास 9: OpenAI SDK के साथ कस्टम मॉडल का उपयोग करें

आप अपने कस्टम मॉडल से ठीक उसी OpenAI SDK कोड का उपयोग करके जुड़ सकते हैं, जिसका उपयोग आपने बिल्ट-इन मॉडल के लिए किया था (देखें [भाग 3](part3-sdk-and-apis.md))। केवल मॉडल का नाम अलग है।

हर उदाहरण में, `5273` को अभ्यास 8 में रिपोर्ट किए गए `foundry server status` पोर्ट से बदलें। अनुरोध करते समय सेवा चालू रखें और पंजीकृत मॉडल लोड रखें।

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

> **मुख्य बात:** संगत पंजीकृत मॉडल एक ही स्थानीय API का उपयोग करते हैं। अलग-अलग मॉडल विभिन्न सुविधाओं और अनुरोध पैरामीटर का समर्थन कर सकते हैं।

---

### अभ्यास 10: Foundry Local SDK के साथ कस्टम मॉडल का परीक्षण करें

CLI पंजीकरण और SDK-प्रबंधित मॉडल कैटलॉग, कस्टम मॉडल ढूँढ़ने के दो अलग-अलग तरीके हैं। SDK-प्रबंधित इन्फ़रेंस का पता लगाने के लिए Python, JavaScript या C के# उदाहरणों का उपयोग [वर्तमान संकलन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

SDK की मॉडल-कैश डायरेक्टरी को अपने संकलित मॉडल की डायरेक्टरी के **जनक** पर सेट करें, कैश किए गए मॉडल में से `qwen3-workshop:1` चुनें और उपयोग के बाद उसे अनलोड करें। गाइड के उदाहरणों में अलग मॉडल नाम और पथ का उपयोग किया गया है, इसलिए इस अभ्यास के लिए दोनों को अनुकूलित करें। इस कार्यशाला के लिए SDK कैश खोज और Qwen3 रूपांतरण का शुरू से अंत तक दोबारा सत्यापन नहीं किया गया है।

---

## संकलित करने के लिए मॉडल चुनना

इस लैब में Qwen3-0.6B को संदर्भ उदाहरण के रूप में लिया गया है, क्योंकि यह छोटा है, तेज़ी से संकलित होता है और Apache 2.0 लाइसेंस के अंतर्गत मुफ़्त उपलब्ध है। हालाँकि, आप कई अन्य मॉडल भी संकलित कर सकते हैं। यहाँ कुछ सुझाव दिए गए हैं:

| मॉडल | Hugging Face ID | पैरामीटर | लाइसेंस | टिप्पणियाँ |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | बहुत छोटा, तेज़ संकलन, परीक्षण के लिए अच्छा |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | बेहतर गुणवत्ता, फिर भी तेज़ी से संकलित होता है |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | उच्च गुणवत्ता, अधिक RAM की आवश्यकता |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Hugging Face पर लाइसेंस स्वीकृति आवश्यक |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | उच्च गुणवत्ता, बड़ा डाउनलोड और अधिक समय लेने वाला संकलन |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | पहले से Foundry Local कैटलॉग में उपलब्ध (तुलना के लिए उपयोगी) |

> **लाइसेंस संबंधी याद दिलाना:** उपयोग करने से पहले हमेशा Hugging Face पर मॉडल का लाइसेंस जाँचें। कुछ मॉडल (जैसे Llama) डाउनलोड करने से पहले आपको लाइसेंस अनुबंध स्वीकार करने और `huggingface-cli login` के साथ प्रमाणीकरण करने की आवश्यकता होती है।

---

## अवधारणाएँ: कस्टम मॉडल का उपयोग कब करें

| परिदृश्य | अपना मॉडल संकलित क्यों करें? |
|----------|----------------------|
| **आपको आवश्यक मॉडल कैटलॉग में नहीं है** | Foundry Local कैटलॉग में चुने हुए मॉडल शामिल हैं। यदि आपका वांछित मॉडल सूचीबद्ध नहीं है, तो उसे स्वयं संकलित करें। |
| **फ़ाइन-ट्यून किए गए मॉडल** | यदि आपने किसी मॉडल को डोमेन-विशिष्ट डेटा पर फ़ाइन-ट्यून किया है, तो आपको अपने वेट स्वयं संकलित करने होंगे। |
| **विशिष्ट क्वांटाइज़ेशन आवश्यकताएँ** | हो सकता है कि आप ऐसी प्रिसिज़न या क्वांटाइज़ेशन रणनीति चाहते हों जो कैटलॉग के डिफ़ॉल्ट से अलग हो। |
| **मॉडल के नए संस्करण** | जब Hugging Face पर कोई नया मॉडल जारी किया जाता है, तो हो सकता है कि वह अभी Foundry Local कैटलॉग में न हो। उसे स्वयं संकलित करने से आपको तुरंत उस तक पहुँच मिल जाती है। |
| **अनुसंधान और प्रयोग** | उत्पादन के लिए कोई विकल्प तय करने से पहले, स्थानीय रूप से विभिन्न मॉडल आर्किटेक्चर, आकार या कॉन्फ़िगरेशन आज़माना। |

---

## सारांश

इस लैब में आपने सीखा कि कैसे:

| चरण | आपने क्या किया |
|------|-------------|
| 1 | ONNX Runtime GenAI मॉडल बिल्डर इंस्टॉल किया |
| 2 | Hugging Face से `Qwen/Qwen3-0.6B` को एक अनुकूलित ONNX मॉडल में संकलित किया |
| 3 | SDK कैश खोज के लिए मॉडल मेटाडेटा बनाया |
| 4 | CLI के साथ संकलित मॉडल पंजीकृत किया |
| 5 | CLI के माध्यम से कस्टम मॉडल के साथ इंटरैक्टिव चैट चलाई |
| 6 | OpenAI-संगत REST API के माध्यम से मॉडल से क्वेरी की |
| 7 | Python, JavaScript और C से कनेक्ट किया# OpenAI SDK का उपयोग करके |
| 8 | कस्टम मॉडल के लिए वर्तमान SDK उदाहरणों का पता लगाया |

संगत मॉडलों के लिए समर्थित आर्किटेक्चर, ONNX Runtime GenAI एसेट और उचित कॉन्फ़िगरेशन आवश्यक हैं। OpenAI-संगत API क्लाइंट को स्थानीय सेवा के माध्यम से पंजीकृत मॉडल का उपयोग करने देती है।

---

## मुख्य निष्कर्ष

| अवधारणा | विवरण |
|---------|--------|
| ONNX Runtime GenAI मॉडल बिल्डर | एक ही कमांड में क्वांटाइज़ेशन के साथ Hugging Face मॉडल को ONNX फ़ॉर्मैट में रूपांतरित करता है |
| ONNX फ़ॉर्मैट | Foundry Local के लिए ONNX Runtime GenAI कॉन्फ़िगरेशन वाले ONNX मॉडल आवश्यक हैं |
| चैट टेम्पलेट | मॉडल का टोकनाइज़र और टेम्पलेट बताते हैं कि प्रॉम्प्ट को कैसे फ़ॉर्मैट करना है |
| हार्डवेयर लक्ष्य | CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU)या WebGPU के लिए, आपके हार्डवेयर के अनुसार संकलित करें |
| क्वांटाइज़ेशन | कम प्रिसिज़न (int4) आकार घटाता है और गति बढ़ाता है, लेकिन कुछ सटीकता कम हो सकती है; fp16 GPU पर उच्च गुणवत्ता बनाए रखता है |
| API संगतता | कस्टम मॉडल बिल्ट-इन मॉडल के समान OpenAI-संगत API का उपयोग करते हैं |
| Foundry Local SDK | कस्टम मॉडल खोजने के लिए SDK का कैश या स्थानीय कैटलॉग कॉन्फ़िगर करें |

---

## आगे पढ़ें

| संसाधन | लिंक |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local कस्टम मॉडल गाइड | [Foundry Local के लिए मॉडल संकलित करें](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 मॉडल परिवार | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive दस्तावेज़ | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## अगले चरण

आगे बढ़ें [भाग 11: स्थानीय मॉडल के साथ टूल कॉलिंग](part11-tool-calling.md) यह जानने के लिए कि अपने स्थानीय मॉडल को बाहरी फ़ंक्शन कॉल करने की सुविधा कैसे दें।

[← भाग 9: Whisper वॉइस ट्रांसक्रिप्शन](part9-whisper-voice-transcription.md) | [भाग 11: टूल कॉलिंग →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->