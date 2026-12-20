![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagi 10: Paggamit ng mga Custom o Hugging Face Model sa Foundry Local

> **Layunin:** Alamin kung paano mag-compile ng isang katugmang Hugging Face model sa ONNX format, irehistro ito sa Foundry Local, at gamitin ang CLI at isang API na katugma ng OpenAI.

## Pangkalahatang-ideya

May kasamang katalogo ng mga pre-compiled na modelo ang Foundry Local, ngunit hindi ka limitado sa listahang iyon. Ang ilang language model na available sa [Hugging Face](https://huggingface.co/) o nakaimbak nang lokal bilang PyTorch / Safetensors ay maaaring i-convert sa isang katugmang ONNX Runtime GenAI model. Nakadepende ang suporta sa arkitektura ng modelo, mga tool sa conversion, at target na hardware.

Sinusuri sa mga pagsasanay sa ibaba ang **ONNX Runtime GenAI Model Builder**. Nagbibigay rin ang Microsoft ng dokumentasyon para sa [Olive para sa pag-compile ng modelo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) at inirerekomendang tingnan ang mga kasalukuyang recipe para sa partikular na modelo. Maaaring magbago ang mga command sa conversion at suportadong arkitektura sa bawat release.

Gagamitin ng lab na ito ang **Qwen/Qwen3-0.6B** mula sa Hugging Face bilang halimbawa. Nangangailangan ang halimbawang ito ng pag-download ng modelo at hindi ito muling sinubok sa bawat kasalukuyang release ng model-builder. Kung mabigo ang conversion, sumangguni sa kasalukuyang [gabay sa pag-compile ng Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) at sa recipe ng modelo bago magpatuloy.

---

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng lab na ito, magagawa mong:

- Ipaliwanag kung bakit kapaki-pakinabang ang pag-compile ng mga custom na modelo at kung kailan ito maaaring kailanganin
- I-install ang ONNX Runtime GenAI model builder
- Mag-compile ng Hugging Face model sa naka-optimize na ONNX format gamit ang iisang command
- Unawain ang mahahalagang parameter sa pag-compile (execution provider, precision)
- Gumawa ng metadata ng modelo para sa pagtuklas ng SDK cache
- Magrehistro ng katugmang compiled model gamit ang Foundry Local CLI
- Magpatakbo ng inference sa custom na modelo gamit ang CLI, REST API, at OpenAI SDK

---

## Mga Kinakailangan

| Kinakailangan | Mga Detalye |
|-------------|---------|
| **Foundry Local CLI** | Naka-install at nasa iyong `PATH` ([Bahagi 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Saklaw ng Python na sinusuportahan ng workshop; mayroon ding sarili nitong mga kinakailangan sa bersyon ang builder |
| **pip** | Package manager ng Python |
| **Espasyo sa disk** | May hindi bababa sa 5 GB na bakanteng espasyo para sa mga source at compiled model file |
| **Hugging Face account** | May ilang model na nangangailangan na tanggapin mo ang lisensya bago i-download. Gumagamit ang Qwen3-0.6B ng lisensyang Apache 2.0 at malaya itong makukuha. |

---

## Pag-setup ng Kapaligiran

Nangangailangan ang pag-compile ng modelo ng ilang malalaking Python package (PyTorch, ONNX Runtime GenAI, Transformers). Gumawa ng nakatalagang virtual environment para hindi makaapekto ang mga ito sa system Python mo o sa iba pang proyekto.

```bash
# From the repository root
python -m venv .venv
```

I-activate ang environment:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

I-upgrade ang pip para maiwasan ang mga isyu sa pagresolba ng dependency:

```bash
python -m pip install --upgrade pip
```

> **Tip:** Kung mayroon ka nang `.venv` mula sa mga naunang lab, maaari mo itong gamitin muli. Tiyakin lamang na naka-activate ito bago magpatuloy.

---

## Konsepto: Ang Pipeline ng Compilation

Nangangailangan ang Foundry Local ng mga modelong nasa ONNX format at may ONNX Runtime GenAI configuration. Ipinamamahagi ang karamihan sa mga open-source na modelo sa Hugging Face bilang mga PyTorch o Safetensors weight, kaya kailangan ang hakbang ng conversion.

![Pipeline ng pag-compile ng custom na modelo](../../../images/custom-model-pipeline.svg)

### Ano ang Ginagawa ng Model Builder?

1. **Nagda-download** ito ng source model mula sa Hugging Face (o binabasa ito mula sa lokal na path).
2. **Kino-convert** nito ang mga PyTorch / Safetensors weight sa ONNX format.
3. **Kinukwantisa** nito ang modelo sa mas mababang precision (halimbawa, int4) upang bawasan ang paggamit ng memory at paghusayin ang throughput.
4. **Inilalabas** nito ang ONNX Runtime GenAI configuration (`genai_config.json`), ang chat template (`chat_template.jinja`), at lahat ng tokenizer file para ma-load at maihatid ng Foundry Local ang modelo.

### Paghahambing ng ONNX Runtime GenAI Model Builder at Microsoft Olive

Maaari kang makakita ng mga pagbanggit sa **Microsoft Olive** bilang alternatibong tool para sa pag-optimize ng modelo. Nakakagawa ng ONNX model ang dalawang tool, ngunit magkaiba ang layunin ng mga ito at may magkakaibang kapalit:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Package** | `onnxruntime-genai` | `olive-ai` |
| **Pangunahing layunin** | Mag-convert at magkwantisa ng mga generative AI model para sa inference gamit ang ONNX Runtime GenAI | Framework para sa end-to-end na pag-optimize ng modelo na sumusuporta sa maraming backend at target na hardware |
| **Kadalian ng paggamit** | Iisang command — isang hakbang para sa conversion at quantization | Nakabatay sa workflow — maaaring i-configure ang mga multi-pass pipeline gamit ang YAML/JSON |
| **Format ng output** | ONNX Runtime GenAI format | Generic ONNX, ONNX Runtime GenAI, o iba pang format depende sa workflow |
| **Mga target na hardware** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN, at iba pa |
| **Mga opsyon sa quantization** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, pati mga graph optimization at pag-aayos ayon sa layer |
| **Saklaw ng mga modelo** | Mga generative AI model (LLM, SLM) | Anumang model na maaaring i-convert sa ONNX (vision, NLP, audio, multimodal) |
| **Pinakaangkop para sa** | Mabilis na pag-compile ng iisang modelo para sa lokal na inference | Mga production pipeline na nangangailangan ng detalyadong kontrol sa pag-optimize |
| **Dami ng mga dependency** | Katamtaman (PyTorch, Transformers, ONNX Runtime) | Mas malaki (idinadagdag ang Olive framework at mga opsyonal na karagdagang package para sa bawat workflow) |
| **Integrasyon sa Foundry Local** | Nangangailangan ng mga katugmang asset at pagpaparehistro | Nakadepende sa napiling recipe at format ng output |

> **Tandaan:** Nag-iiba ang output ng Model Builder at suporta sa hardware ayon sa bersyon at modelo. Ginagamit ng kasalukuyang [gabay sa pag-compile ng Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ang Olive; tingnan ito at ang [dokumentasyon ng Olive](https://microsoft.github.io/Olive/) para sa napapanahong paraan ng conversion. Hindi available nang tingnan ang repository ng mga recipe na naka-link sa gabay sa pag-compile.

> **Tandaan:** Hindi muling sinubok nang buo gamit ang kasalukuyang mga tool ang conversion ng Qwen3 at ang kasunod na pagpaparehistro nito sa lab na ito. Kung mabigo ang mga ito, gamitin ang kasalukuyang gabay sa pag-compile ng Foundry Local at ang sinusuportahan nitong recipe.

---

## Mga Pagsasanay sa Lab

### Pagsasanay 1: I-install ang ONNX Runtime GenAI Model Builder

I-install ang ONNX Runtime GenAI package, na naglalaman ng tool na model builder:

```bash
pip install onnxruntime-genai
```

Tiyaking matagumpay ang pag-install sa pamamagitan ng pag-check kung available ang model builder:

```bash
python -m onnxruntime_genai.models.builder --help
```

Dapat kang makakita ng output ng tulong na naglilista ng mga parameter gaya ng `-m` (pangalan ng modelo), `-o` (path ng output), `-p` (precision), at `-e` (execution provider).

> **Tandaan:** Nakasalalay ang model builder sa PyTorch, Transformers, ONNX IR at iba pang package. Maaaring hindi mai-install ng `onnxruntime-genai` package lamang ang mga dependency ng builder na ito. Kung may nawawalang module ayon sa command ng tulong, i-install ang mga kinakailangang dependency mula sa aprubadong package source mo at subukang muli.

Mag-download lamang ng mga modelo mula sa mga pinagkakatiwalaan mong source at tingnan ang kanilang mga lisensya. Pinapahintulutan ng opsyon ng builder na `hf_remote=true` patakbuhin ang code na kasama ng modelo; iwang naka-disable ito maliban kung nasuri at pinagkakatiwalaan mo ang code na iyon. Tingnan ang [dokumentasyon ng builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Pagsasanay 2: I-compile ang Qwen3-0.6B para sa CPU

Patakbuhin ang sumusunod na command upang i-download ang Qwen3-0.6B mula sa Hugging Face at i-compile ito para sa CPU inference gamit ang int4 quantization:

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

#### Mga Ginagawa ng Bawat Parameter

| Parameter | Layunin | Ginamit na Halaga |
|-----------|---------|------------|
| `-m` | ID ng Hugging Face model o path ng lokal na direktoryo | `Qwen/Qwen3-0.6B` |
| `-o` | Direktoryo kung saan ise-save ang compiled ONNX model | `models/qwen3` |
| `-p` | Precision ng quantization na ilalapat habang nagko-compile | `int4` |
| `-e` | ONNX Runtime execution provider (target na hardware) | `cpu` |
| `--extra_options hf_token=false` | Nilalaktawan ang pagpapatotoo sa Hugging Face (angkop para sa mga pampublikong modelo) | `hf_token=false` |

Nakadepende sa hardware, modelo, at bersyon ng builder ang tagal ng compilation at paggamit ng memory.

Kapag natapos na ang command, dapat kang makakita ng `models/qwen3` direktoryong naglalaman ng mga compiled model file. Suriin ang output:

```bash
ls models/qwen3
```

Tingnan kung may `genai_config.json`, mga ONNX model asset, at configuration ng tokenizer. Maaaring mag-iba ang mga pangalan at suportang file depende sa modelo at bersyon ng builder.

---

### Pagsasanay 3: Mag-compile para sa GPU (Opsyonal)

Kung mayroon kang NVIDIA GPU na sumusuporta sa CUDA, maaari kang mag-compile ng variant na na-optimize para sa GPU upang mapabilis ang inference:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Tandaan:** Nangangailangan ang pag-compile para sa GPU ng `onnxruntime-gpu` at gumaganang CUDA installation. Kung wala ang mga ito, mag-uulat ng error ang model builder. Maaari mong laktawan ang pagsasanay na ito at magpatuloy gamit ang CPU variant.

#### Sanggunian sa Compilation na Partikular sa Hardware

| Target | Execution Provider (`-e`) | Inirerekomendang Precision (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` o `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` o `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Mga Kapalit sa Precision

| Precision | Laki | Mga Dapat Isaalang-alang |
|-----------|------|----------------|
| `fp32` | Mas malaki | Batayan; ihambing sa sarili mong hardware |
| `fp16` | Mas maliit kaysa fp32 | Madalas na angkop sa sinusuportahang GPU hardware |
| `int8` | Mas maliliit na weight | Sukatin ang kalidad at bilis para sa modelo mo |
| `int4` | Mas maliliit na weight | Sukatin ang kalidad at bilis para sa modelo mo |

Maaaring magkaiba ang epekto ng quantization sa kalidad at performance depende sa modelo at device. Subukan ang mga opsyong sinusuportahan ng modelo at execution provider mo.

Para sa mga sinusuportahang CUDA configuration, naglalantad din ang builder ng `--extra_options use_cuda_bf16=true` para sa mga uri ng input at output na BF16. Tingnan ang [sanggunian ng builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) para sa mga limitasyon ng modelo at bersyon; hindi pangkalahatang pamalit ang BF16 sa mga halagang `-p` nasa itaas.

---

### Pagsasanay 4: Suriin ang configuration ng modelo

Dapat kasama sa compiled na direktoryo ang `genai_config.json` at ang mga file ng tokenizer at chat template ng modelo. Nakadepende sa modelo at tool sa conversion ang eksaktong mga file at format ng template. Tingnan ang [kasalukuyang gabay sa pag-compile](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) kung iba ang output.

#### Hakbang 1: Suriin ang Compiled na Output

Ilista ang mga laman ng direktoryo ng compiled na modelo:

```bash
ls models/qwen3
```

Tingnan kung naroon ang mga nalikhang ONNX asset, `genai_config.json`, at mga file ng tokenizer. Maaaring walang hiwalay na file para sa chat template.

#### Hakbang 2: Gumawa ng metadata para sa pagtuklas ng SDK cache

Gumagamit ang kasalukuyang gabay sa pag-compile ng `inference_model.json` file para pangalanan ang isang compiled model upang matuklasan ito ng SDK cache. Gumawa ng Python script na pinangalanang `generate_model_metadata.py` **sa root ng repository**:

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

Patakbuhin ang script mula sa root ng repository:

```bash
python generate_model_metadata.py
```

Tinutukoy ng `Name` ang compiled model para sa halimbawa ng SDK cache. Ginagamit din ng pagpaparehistro sa CLI sa Pagsasanay 6 ang natatanging pangalang ito upang hindi mapagkamalan ang modelo bilang modelo ng katalogong `qwen3-0.6b` .

#### Hakbang 3: Tiyakin ang Configuration

Buksan ang `models/qwen3/inference_model.json` at tiyaking taglay nito ang field na `Name` . Hiwalay sa metadata na ito ang mga file ng tokenizer at chat template ng modelo.

---

### Pagsasanay 5: Tiyakin ang Estruktura ng Direktoryo ng Modelo

Direktang inilalagay ng model builder ang lahat ng compiled na file sa direktoryo ng output na tinukoy mo. Tiyaking tama ang huling estruktura:

```bash
ls models/qwen3
```

Maaaring may mga file na tulad nito sa direktoryo; nakadepende sa builder at modelo ang mga pangalan at suportang asset:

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

Nangangailangan ang CLI ng katugmang direktoryong naglalaman ng `genai_config.json` at mga asset ng modelo nito.

---

### Pagsasanay 6: Irehistro ang modelo sa CLI

Irehistro ang compiled na folder gamit ang natatanging model ID. Tinutukoy ng pagpaparehistro ang mga kasalukuyang file; hindi nito kinokopya ang mga ito sa cache:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Suriin ang nakarehistrong modelo:

```bash
foundry model info qwen3-workshop:1
```

Panatilihin sa kinalalagyan nito ang compiled na direktoryo habang ginagamit ang pagpaparehistro. `foundry cache cd` binabago ang direktoryo ng cache; hindi ito nagrerehistro ng modelo.

---

### Pagsasanay 7: Patakbuhin ang Custom na Modelo gamit ang CLI

Magsimula ng interactive na chat session gamit ang model ID na iyong inirehistro:

```bash
foundry run qwen3-workshop:1 --verbose
```

Ang `--verbose` na flag ay nagpapakita ng karagdagang diagnostic na impormasyon, na kapaki-pakinabang kapag sinusubukan ang isang custom na modelo sa unang pagkakataon. Kung matagumpay na mag-load ang modelo, makakakita ka ng interactive na prompt. Sumubok ng ilang mensahe:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

I-type ang `exit` o pindutin ang `Ctrl+C` upang tapusin ang session.

> **Pag-troubleshoot:** Kung hindi mag-load ang modelo, suriin ang sumusunod:
> - Ang `genai_config.json` na file ay ginawa ng model builder.
> - Nasa path pa rin ang compiled na folder na ipinasa sa `foundry model register`.
> - Nasa tamang direktoryo ang mga ONNX model file.
> - May sapat kang available na RAM para sa modelo, runtime, at napiling execution provider.
> - Kung naglalabas ang modelo ng mga `<think>...</think>` na tag, tingnan ang dokumentasyong partikular sa modelo at ang chat template nito para sa mga suportadong setting ng pag-iisip.

---

### Pagsasanay 8: I-query ang Custom na Modelo sa Pamamagitan ng REST API

Kung lumabas ka sa interactive na session sa Pagsasanay 7, maaaring hindi na naka-load ang modelo. Simulan muna ang Foundry Local service at i-load ang modelo:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Tingnan kung saang port tumatakbo ang service:

```bash
foundry server status
```

Pagkatapos ay magpadala ng request (palitan ang `5273` ng aktuwal mong port kung iba ito):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Tala para sa Windows:** Ang `curl` na command sa itaas ay gumagamit ng bash syntax. Sa Windows, gamitin sa halip ang PowerShell `Invoke-RestMethod` na cmdlet sa ibaba.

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

### Pagsasanay 9: Gamitin ang Custom na Modelo gamit ang OpenAI SDK

Maaari kang kumonekta sa iyong custom na modelo gamit ang eksaktong parehong OpenAI SDK code na ginamit mo para sa mga built-in na modelo (tingnan ang [Bahagi 3](part3-sdk-and-apis.md)). Ang pangalan lamang ng modelo ang naiiba.

Sa bawat halimbawa, palitan ang `5273` ng port na iniulat ng `foundry server status` sa Pagsasanay 8. Panatilihing tumatakbo ang service at naka-load ang nakarehistrong modelo habang ginagawa mo ang request.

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

> **Mahalagang punto:** Gumagamit ang mga katugmang nakarehistrong modelo ng parehong lokal na API. Maaaring magkaiba ang mga feature at request parameter na sinusuportahan ng bawat modelo.

---

### Pagsasanay 10: Subukan ang Custom na Modelo gamit ang Foundry Local SDK

Magkahiwalay na paraan ang pagpaparehistro sa CLI at ang katalogo ng mga modelong pinamamahalaan ng SDK upang makahanap ng custom na modelo. Upang tuklasin ang inference na pinamamahalaan ng SDK, gamitin ang mga halimbawa sa Python, JavaScript o C# sa [kasalukuyang gabay sa compilation](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Itakda ang model-cache directory ng SDK sa **parent** ng direktoryo ng iyong compiled na modelo, piliin ang `qwen3-workshop:1` mula sa mga naka-cache na modelo, at i-unload ito pagkatapos gamitin. Ibang pangalan at path ng modelo ang ginagamit sa mga halimbawa sa gabay, kaya iangkop ang pareho para sa pagsasanay na ito. Hindi pa muling napatutunayan nang end-to-end ang SDK cache discovery at ang conversion ng Qwen3 para sa workshop na ito.

---

## Pagpili ng Modelong Iko-compile

Ginagamit ang Qwen3-0.6B bilang halimbawa ng sanggunian sa lab na ito dahil maliit ito, mabilis i-compile, at malayang magagamit sa ilalim ng lisensyang Apache 2.0. Gayunman, maaari kang mag-compile ng marami pang ibang modelo. Narito ang ilang mungkahi:

| Modelo | Hugging Face ID | Mga parameter | Lisensya | Mga tala |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Napakaliit, mabilis i-compile, mainam para sa pagsubok |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Mas mahusay ang kalidad, mabilis pa ring i-compile |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Mataas ang kalidad, nangangailangan ng mas maraming RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Kinakailangang tanggapin ang lisensya sa Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Mataas ang kalidad, mas malaki ang download at mas matagal ang compilation |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Nasa katalogo na ng Foundry Local (kapaki-pakinabang para sa paghahambing) |

> **Paalala tungkol sa lisensya:** Palaging suriin ang lisensya ng modelo sa Hugging Face bago ito gamitin. Ang ilang modelo (gaya ng Llama) ay nangangailangan na tanggapin mo ang kasunduan sa lisensya at mag-authenticate gamit ang `huggingface-cli login` bago mag-download.

---

## Mga Konsepto: Kailan Gagamit ng mga Custom na Modelo

| Sitwasyon | Bakit Magko-compile ng Sarili? |
|----------|----------------------|
| **Wala sa katalogo ang modelong kailangan mo** | Pinipili ang mga modelong kasama sa katalogo ng Foundry Local. Kung hindi nakalista ang modelong gusto mo, i-compile mo ito mismo. |
| **Mga fine-tuned na modelo** | Kung nag-fine-tune ka ng modelo gamit ang data na partikular sa isang domain, kailangan mong i-compile ang sarili mong weights. |
| **Mga partikular na kinakailangan sa quantisation** | Maaaring gusto mo ng precision o diskarte sa quantisation na naiiba sa default ng katalogo. |
| **Mga mas bagong release ng modelo** | Kapag may bagong modelong inilabas sa Hugging Face, maaaring wala pa ito sa katalogo ng Foundry Local. Ang pag-compile nito mismo ay nagbibigay sa iyo ng agarang access. |
| **Pananaliksik at pag-eeksperimento** | Pagsubok nang lokal ng iba't ibang arkitektura, laki, o configuration ng modelo bago pumili para sa production. |

---

## Buod

Sa lab na ito, natutuhan mo kung paano:

| Hakbang | Ang Ginawa Mo |
|------|-------------|
| 1 | In-install ang ONNX Runtime GenAI model builder |
| 2 | Kinompile ang `Qwen/Qwen3-0.6B` mula sa Hugging Face bilang isang na-optimize na ONNX model |
| 3 | Gumawa ng metadata ng modelo para sa SDK cache discovery |
| 4 | Irehistro ang compiled na modelo gamit ang CLI |
| 5 | Magpatakbo ng interactive na chat gamit ang custom na modelo sa pamamagitan ng CLI |
| 6 | I-query ang modelo sa pamamagitan ng OpenAI-compatible na REST API |
| 7 | Kumonekta mula sa Python, JavaScript, at C# gamit ang OpenAI SDK |
| 8 | Tuklasin ang kasalukuyang mga halimbawa ng SDK para sa mga custom na modelo |

Nangangailangan ang mga katugmang modelo ng suportadong arkitektura, mga asset ng ONNX Runtime GenAI at angkop na configuration. Hinahayaan ng OpenAI-compatible na API ang mga client na gumamit ng nakarehistrong modelo sa pamamagitan ng lokal na service.

---

## Mahahalagang Natutuhan

| Konsepto | Detalye |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Kino-convert ang mga modelo ng Hugging Face sa ONNX format na may quantisation gamit ang iisang command |
| ONNX format | Nangangailangan ang Foundry Local ng mga ONNX model na may ONNX Runtime GenAI configuration |
| Mga chat template | Inilalarawan ng tokenizer at template ng modelo kung paano i-format ang mga prompt |
| Mga target na hardware | Mag-compile para sa CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU), o WebGPU depende sa iyong hardware |
| Quantisation | Ang mas mababang precision (int4) ay nagpapababa ng laki at nagpapabilis kapalit ng kaunting accuracy; pinananatili ng fp16 ang mataas na kalidad sa mga GPU |
| Pagiging compatible ng API | Gumagamit ang mga custom na modelo ng parehong OpenAI-compatible na API gaya ng mga built-in na modelo |
| Foundry Local SDK | I-configure ang cache o lokal na katalogo ng SDK upang matuklasan ang isang custom na modelo |

---

## Karagdagang Babasahin

| Sanggunian | Link |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Gabay sa custom na modelo ng Foundry Local | [Mag-compile ng mga modelo para sa Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Pamilya ng mga modelong Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Dokumentasyon ng Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Mga Susunod na Hakbang

Magpatuloy sa [Bahagi 11: Tool Calling gamit ang mga Lokal na Modelo](part11-tool-calling.md) upang matutunan kung paano paganahin ang iyong mga lokal na modelo na tumawag ng mga panlabas na function.

[← Bahagi 9: Whisper Voice Transcription](part9-whisper-voice-transcription.md) | [Bahagi 11: Tool Calling →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->