![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Sehemu ya 10: Kutumia Miundo Maalum au ya Hugging Face pamoja na Foundry Local

> **Lengo:** Chunguza jinsi ya kukusanya modeli ya Hugging Face inayooana katika umbizo la ONNX, kuisajili kwenye Foundry Local, na kutumia CLI pamoja na API inayoendana na OpenAI.

## Muhtasari

Foundry Local huja na katalogi ya modeli zilizokusanywa awali, lakini si lazima utumie modeli hizo pekee. Baadhi ya modeli za lugha zinazopatikana kwenye [Hugging Face](https://huggingface.co/) au zilizohifadhiwa ndani ya kifaa katika umbizo la PyTorch / Safetensors zinaweza kubadilishwa kuwa modeli ya ONNX Runtime GenAI inayooana. Usaidizi hutegemea usanifu wa modeli, zana za ubadilishaji na maunzi lengwa.

Mazoezi yaliyo hapa chini yanachunguza **ONNX Runtime GenAI Model Builder**. Microsoft pia inaandika kuhusu [Olive kwa ajili ya ukusanyaji wa modeli](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) na inapendekeza uangalie mapishi ya sasa ya modeli husika. Amri za ubadilishaji na usanifu unaotumika vinaweza kubadilika kati ya matoleo.

Maabara hii inatumia **Qwen/Qwen3-0.6B** kutoka Hugging Face kama mfano. Mfano huu unahitaji kupakua modeli na haujathibitishwa tena kwa kila toleo la sasa la model-builder. Ubadilishaji ukishindikana, rejelea [mwongozo wa sasa wa ukusanyaji wa Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) na mapishi ya modeli kabla ya kuendelea.

---

## Malengo ya Kujifunza

Mwishoni mwa maabara hii utaweza:

- Kueleza kwa nini ukusanyaji wa modeli maalum ni muhimu na wakati unaoweza kuuhitaji
- Kusakinisha ONNX Runtime GenAI model builder
- Kukusanya modeli ya Hugging Face katika umbizo la ONNX lililoboreshwa kwa kutumia amri moja
- Kuelewa vigezo muhimu vya ukusanyaji (mtoa huduma wa utekelezaji, usahihi)
- Kuunda metadata ya ugunduzi wa akiba ya SDK
- Kusajili modeli iliyokusanywa inayooana kwa kutumia CLI ya Foundry Local
- Kuendesha inferensi kwa kutumia modeli maalum kupitia CLI, REST API na OpenAI SDK

---

## Mahitaji ya Awali

| Sharti | Maelezo |
|-------------|---------|
| **Foundry Local CLI** | Imesakinishwa na kwenye `PATH` ([Sehemu ya 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Masafa ya matoleo ya Python yanayotumika kwenye warsha; builder pia ina mahitaji yake ya toleo |
| **pip** | Kidhibiti cha vifurushi vya Python |
| **Nafasi ya diski** | Angalau GB 5 za nafasi iliyo huru kwa faili za modeli chanzo na modeli iliyokusanywa |
| **Akaunti ya Hugging Face** | Baadhi ya modeli zinahitaji ukubali leseni kabla ya kuzipakua. Qwen3-0.6B hutumia leseni ya Apache 2.0 na inapatikana bila malipo. |

---

## Usanidi wa Mazingira

Ukusanyaji wa modeli unahitaji vifurushi kadhaa vikubwa vya Python (PyTorch, ONNX Runtime GenAI, Transformers). Unda mazingira maalum ya mtandaoni ili visisababishe matatizo kwa Python ya mfumo wako au miradi mingine.

```bash
# From the repository root
python -m venv .venv
```

Washa mazingira:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Sasisha pip ili kuepuka matatizo ya utatuzi wa vitegemezi:

```bash
python -m pip install --upgrade pip
```

> **Kidokezo:** Ikiwa tayari una `.venv` kutoka maabara zilizotangulia, unaweza kuitumia tena. Hakikisha tu kwamba imewashwa kabla ya kuendelea.

---

## Dhana: Mchakato wa Ukusanyaji

Foundry Local huhitaji modeli katika umbizo la ONNX pamoja na usanidi wa ONNX Runtime GenAI. Modeli nyingi za chanzo huria kwenye Hugging Face husambazwa kama uzani wa PyTorch au Safetensors, kwa hiyo zinahitaji kubadilishwa.

![Mchakato wa ukusanyaji wa modeli maalum](../../../images/custom-model-pipeline.svg)

### Model Builder Hufanya Nini?

1. **Hupakua** modeli chanzo kutoka Hugging Face (au huisoma kutoka kwenye njia ya ndani).
2. **Hubadilisha** uzani wa PyTorch / Safetensors kuwa umbizo la ONNX.
3. **Hupunguza usahihi** wa modeli hadi kiwango kidogo cha usahihi (kwa mfano, int4) ili kupunguza matumizi ya kumbukumbu na kuongeza kasi ya uchakataji.
4. **Hutoa** usanidi wa ONNX Runtime GenAI (`genai_config.json`), kiolezo cha gumzo (`chat_template.jinja`), na faili zote za tokeniser ili Foundry Local iweze kupakia na kutoa huduma kwa modeli.

### ONNX Runtime GenAI Model Builder dhidi ya Microsoft Olive

Unaweza kukutana na marejeo ya **Microsoft Olive** kama zana mbadala ya uboreshaji wa modeli. Zana zote mbili zinaweza kutoa modeli za ONNX, lakini zina madhumuni tofauti na faida na hasara tofauti:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Kifurushi** | `onnxruntime-genai` | `olive-ai` |
| **Madhumuni makuu** | Kubadilisha na kupunguza usahihi wa modeli za AI zalishi kwa inferensi ya ONNX Runtime GenAI | Mfumo wa uboreshaji wa modeli kuanzia mwanzo hadi mwisho unaotumia mifumo mingi ya nyuma na maunzi lengwa |
| **Urahisi wa matumizi** | Amri moja — ubadilishaji na upunguzaji wa usahihi katika hatua moja | Mtiririko wa kazi — mabomba ya hatua nyingi yanayoweza kusanidiwa kwa YAML/JSON |
| **Umbizo la matokeo** | Umbizo la ONNX Runtime GenAI | ONNX ya jumla, ONNX Runtime GenAI, au umbizo jingine kutegemea mtiririko wa kazi |
| **Maunzi lengwa** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN na mengineyo |
| **Chaguo za upunguzaji wa usahihi** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, pamoja na uboreshaji wa grafu na urekebishaji wa kila safu |
| **Wigo wa modeli** | Modeli za AI zalishi (LLMs, SLMs) | Modeli yoyote inayoweza kubadilishwa kuwa ONNX (maono, NLP, sauti, multimodal) |
| **Inafaa zaidi kwa** | Ukusanyaji wa haraka wa modeli moja kwa inferensi ya ndani | Mabomba ya uzalishaji yanayohitaji udhibiti mahususi wa uboreshaji |
| **Mahitaji ya vitegemezi** | Wastani (PyTorch, Transformers, ONNX Runtime) | Makubwa zaidi (huongeza mfumo wa Olive na viongezi vya hiari kulingana na mtiririko wa kazi) |
| **Muunganisho na Foundry Local** | Huhitaji rasilimali zinazooana na usajili | Hutegemea kichocheo kilichochaguliwa na umbizo la matokeo |

> **Dokezo:** Matokeo ya Model Builder na usaidizi wa maunzi hutofautiana kulingana na toleo na modeli. Ya sasa [mwongozo wa ukusanyaji wa Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) unatumia Olive; uangalie mwongozo huo pamoja na [nyaraka za Olive](https://microsoft.github.io/Olive/) kwa njia ya sasa ya ubadilishaji. Hazikuwezekana kufikia hazina ya mapishi iliyounganishwa kwenye mwongozo wa ukusanyaji wakati wa ukaguzi.

> **Dokezo:** Ubadilishaji wa Qwen3 na usajili uliofuata katika maabara hii havijathibitishwa tena kuanzia mwanzo hadi mwisho kwa zana za sasa. Vikishindwa, tumia mwongozo wa sasa wa ukusanyaji wa Foundry Local pamoja na kichocheo chake kinachotumika.

---

## Mazoezi ya Maabara

### Zoezi la 1: Sakinisha ONNX Runtime GenAI Model Builder

Sakinisha kifurushi cha ONNX Runtime GenAI, ambacho kinajumuisha zana ya model builder:

```bash
pip install onnxruntime-genai
```

Thibitisha usakinishaji kwa kuangalia kama model builder inapatikana:

```bash
python -m onnxruntime_genai.models.builder --help
```

Unapaswa kuona matokeo ya usaidizi yanayoorodhesha vigezo kama vile `-m` (jina la modeli), `-o` (njia ya matokeo), `-p` (usahihi), na `-e` (mtoa huduma wa utekelezaji).

> **Dokezo:** Model builder hutegemea PyTorch, Transformers, ONNX IR na vifurushi vingine. Kifurushi cha `onnxruntime-genai` peke yake huenda kisivisakinishe vitegemezi hivyo vya builder. Ikiwa amri ya usaidizi itaonyesha moduli inayokosekana, sakinisha vitegemezi vinavyohitajika kutoka chanzo cha vifurushi kilichoidhinishwa na ujaribu tena.

Pakua modeli kutoka vyanzo unavyoamini pekee na uangalie leseni zake. Chaguo la builder la `hf_remote=true` inaruhusu msimbo uliotolewa na modeli kuendeshwa; liachie limezimwa isipokuwa umeukagua na kuuamini msimbo huo. Tazama [nyaraka za builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Zoezi la 2: Kusanya Qwen3-0.6B kwa CPU

Tekeleza amri ifuatayo ili kupakua modeli ya Qwen3-0.6B kutoka Hugging Face na kuikusanya kwa inferensi ya CPU kwa kutumia upunguzaji wa usahihi wa int4:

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

#### Kazi ya Kila Kigezo

| Kigezo | Madhumuni | Thamani Iliyotumika |
|-----------|---------|------------|
| `-m` | Kitambulisho cha modeli ya Hugging Face au njia ya saraka ya ndani | `Qwen/Qwen3-0.6B` |
| `-o` | Saraka ambamo modeli ya ONNX iliyokusanywa itahifadhiwa | `models/qwen3` |
| `-p` | Usahihi wa upunguzaji unaotumika wakati wa ukusanyaji | `int4` |
| `-e` | Mtoa huduma wa utekelezaji wa ONNX Runtime (maunzi lengwa) | `cpu` |
| `--extra_options hf_token=false` | Hupita uthibitishaji wa Hugging Face (inafaa kwa modeli za umma) | `hf_token=false` |

Muda wa ukusanyaji na matumizi ya kumbukumbu hutegemea maunzi, modeli na toleo la builder.

Amri ikikamilika utaona saraka ya `models/qwen3` yenye faili za modeli iliyokusanywa. Thibitisha matokeo:

```bash
ls models/qwen3
```

Angalia `genai_config.json`, rasilimali za modeli ya ONNX na usanidi wa tokenizer. Majina na faili saidizi yanaweza kutofautiana kulingana na modeli na toleo la builder.

---

### Zoezi la 3: Kusanya kwa GPU (Hiari)

Ikiwa una GPU ya NVIDIA inayotumia CUDA, unaweza kukusanya toleo lililoboreshwa kwa GPU ili kuharakisha inferensi:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Dokezo:** Ukusanyaji wa GPU unahitaji `onnxruntime-gpu` na usakinishaji wa CUDA unaofanya kazi. Ikiwa havipo, model builder itaonyesha hitilafu. Unaweza kuruka zoezi hili na kuendelea na toleo la CPU.

#### Marejeleo ya Ukusanyaji Mahususi kwa Maunzi

| Lengo | Mtoa Huduma wa Utekelezaji (`-e`) | Usahihi Unaopendekezwa (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU ya NVIDIA | `cuda` | `fp16` au `int4` |
| DirectML (GPU ya Windows) | `dml` | `fp16` au `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Mabadilishano ya Usahihi

| Usahihi | Ukubwa | Mambo ya Kuzingatia |
|-----------|------|----------------|
| `fp32` | Kubwa zaidi | Kiwango cha msingi; linganisha kwenye maunzi yako |
| `fp16` | Ndogo kuliko fp32 | Mara nyingi hufaa kwa maunzi ya GPU yanayotumika |
| `int8` | Uzani mdogo zaidi | Pima ubora na kasi ya modeli yako |
| `int4` | Uzani mdogo zaidi | Pima ubora na kasi ya modeli yako |

Upunguzaji wa usahihi unaweza kuathiri ubora na utendaji kwa njia tofauti katika modeli na vifaa mbalimbali. Linganisha chaguo zinazotumika na modeli yako pamoja na mtoa huduma wa utekelezaji.

Kwa usanidi wa CUDA unaotumika, builder pia hutoa `--extra_options use_cuda_bf16=true` kwa aina za ingizo na matokeo za BF16. Angalia [marejeo ya builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) kwa masharti ya modeli na toleo; BF16 si mbadala wa jumla wa thamani za `-p` zilizo hapo juu.

---

### Zoezi la 4: Kagua usanidi wa modeli

Saraka iliyokusanywa inapaswa kuwa na `genai_config.json` na faili za tokenizer na kiolezo cha gumzo za modeli. Faili halisi na umbizo la kiolezo hutegemea modeli na zana ya ubadilishaji. Angalia [mwongozo wa sasa wa ukusanyaji](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ikiwa matokeo yatatofautiana.

#### Hatua ya 1: Kagua Matokeo Yaliyokusanywa

Orodhesha yaliyomo kwenye saraka ya modeli iliyokusanywa:

```bash
ls models/qwen3
```

Angalia rasilimali za ONNX zilizozalishwa, `genai_config.json`, na faili za tokenizer. Huenda kusiwe na faili tofauti ya kiolezo cha gumzo.

#### Hatua ya 2: Unda metadata ya ugunduzi wa akiba ya SDK

Mwongozo wa sasa wa ukusanyaji hutumia faili ya `inference_model.json` kutaja modeli iliyokusanywa kwa ajili ya ugunduzi wa akiba ya SDK. Unda hati ya Python inayoitwa `generate_model_metadata.py` **kwenye mzizi wa hazina**:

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

Tekeleza hati hiyo kutoka kwenye mzizi wa hazina:

```bash
python generate_model_metadata.py
```

Hii ya `Name` hubainisha modeli iliyokusanywa kwa mfano wa akiba ya SDK. Usajili wa CLI katika Zoezi la 6 pia hutumia jina hili la kipekee ili lisiingizwe kimakosa na modeli ya `qwen3-0.6b` iliyo kwenye katalogi.

#### Hatua ya 3: Thibitisha Usanidi

Fungua `models/qwen3/inference_model.json` na uthibitishe kwamba ina sehemu ya `Name` . Faili za tokenizer na kiolezo cha gumzo za modeli ni tofauti na metadata hii.

---

### Zoezi la 5: Thibitisha Muundo wa Saraka ya Modeli

Model builder huweka faili zote zilizokusanywa moja kwa moja kwenye saraka ya matokeo uliyobainisha. Thibitisha kwamba muundo wa mwisho uko sahihi:

```bash
ls models/qwen3
```

Saraka inaweza kuwa na faili kama hizi; majina na rasilimali saidizi hutegemea builder na modeli:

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

CLI inahitaji saraka inayooana yenye `genai_config.json` na rasilimali zake za modeli.

---

### Zoezi la 6: Sajili modeli kwa CLI

Sajili folda iliyokusanywa kwa kutumia kitambulisho tofauti cha modeli. Usajili hurejelea faili zilizopo; hauzinakili kwenye akiba:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Kagua modeli iliyosajiliwa:

```bash
foundry model info qwen3-workshop:1
```

Iache saraka iliyokusanywa mahali pake wakati usajili unatumika. `foundry cache cd` hubadilisha saraka ya akiba; haisajili modeli.

---

### Zoezi la 7: Endesha Modeli Maalum kwa CLI

Anzisha kipindi cha mazungumzo shirikishi ukitumia kitambulisho cha modeli ulichosajili:

```bash
foundry run qwen3-workshop:1 --verbose
```

Chaguo la `--verbose` huonyesha maelezo ya ziada ya uchunguzi, ambayo husaidia unapojaribu modeli maalum kwa mara ya kwanza. Ikiwa modeli itapakiwa kwa mafanikio, utaona kidokezo shirikishi. Jaribu ujumbe kadhaa:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Andika `exit` au ubonyeze `Ctrl+C` ili kumaliza kipindi.

> **Utatuzi wa matatizo:** Ikiwa modeli itashindwa kupakiwa, angalia yafuatayo:
> - Faili ya `genai_config.json` ilitengenezwa na kijenzi cha modeli.
> - Folda iliyokusanywa bado iko kwenye njia iliyopitishwa kwa `foundry model register`.
> - Faili za modeli za ONNX ziko kwenye saraka sahihi.
> - Una RAM ya kutosha kwa modeli, mazingira ya utekelezaji na mtoa huduma wa utekelezaji aliyechaguliwa.
> - Ikiwa modeli itatoa `<think>...</think>` lebo, angalia hati mahususi za modeli hiyo na kiolezo cha mazungumzo ili kuona mipangilio ya kufikiri inayotumika.

---

### Zoezi la 8: Uliza modeli maalum kupitia REST API

Ikiwa ulitoka kwenye kipindi shirikishi katika Zoezi la 7, huenda modeli haijapakiwa tena. Anzisha huduma ya Foundry Local na upakie modeli kwanza:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Angalia huduma inatumia mlango gani:

```bash
foundry server status
```

Kisha tuma ombi (badilisha `5273` kwa mlango wako halisi ikiwa ni tofauti):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Dokezo kuhusu Windows:** Amri ya `curl` hapo juu inatumia sintaksia ya bash. Kwenye Windows, tumia cmdlet ya PowerShell `Invoke-RestMethod` iliyo hapa chini badala yake.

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

### Zoezi la 9: Tumia modeli maalum ukitumia OpenAI SDK

Unaweza kuunganisha kwenye modeli yako maalum kwa kutumia msimbo uleule kabisa wa OpenAI SDK uliotumia kwa modeli zilizojengewa ndani (tazama [Sehemu ya 3](part3-sdk-and-apis.md)). Tofauti pekee ni jina la modeli.

Katika kila mfano, badilisha `5273` kwa mlango ulioripotiwa na `foundry server status` katika Zoezi la 8. Iache huduma ikiendelea na modeli iliyosajiliwa ikiwa imepakiwa wakati unatuma ombi.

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

> **Jambo muhimu:** Modeli zilizosajiliwa zinazooana hutumia API ileile ya ndani. Modeli mahususi zinaweza kutumia vipengele na vigezo tofauti vya ombi.

---

### Zoezi la 10: Jaribu modeli maalum ukitumia Foundry Local SDK

Usajili kupitia CLI na katalogi ya modeli inayosimamiwa na SDK ni njia tofauti za kupata modeli maalum. Ili kuchunguza uendeshaji wa modeli unaosimamiwa na SDK, tumia mifano ya Python, JavaScript au C# katika [mwongozo wa sasa wa uundaji](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Weka saraka ya akiba ya modeli ya SDK iwe **mzazi** wa saraka yako ya modeli iliyokusanywa, chagua `qwen3-workshop:1` kutoka kwenye modeli zilizo kwenye akiba, na uiondoe baada ya kuitumia. Mifano ya mwongozo hutumia jina na njia tofauti ya modeli, kwa hiyo yarekebishe yote mawili kwa zoezi hili. Ugunduzi wa akiba ya SDK na ubadilishaji wa Qwen3 havijathibitishwa upya kuanzia mwanzo hadi mwisho kwa warsha hii.

---

## Kuchagua modeli ya kukusanya

Qwen3-0.6B imetumika kama mfano rejea katika maabara hii kwa sababu ni ndogo, hukusanywa haraka na inapatikana bila malipo chini ya leseni ya Apache 2.0. Hata hivyo, unaweza kukusanya modeli nyingine nyingi. Haya hapa ni baadhi ya mapendekezo:

| Modeli | Kitambulisho cha Hugging Face | Vigezo | Leseni | Maelezo |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Ndogo sana, hukusanywa haraka, inafaa kwa majaribio |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Ubora bora zaidi, bado hukusanywa haraka |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Ubora wa juu, inahitaji RAM zaidi |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Inahitaji kukubali leseni kwenye Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Ubora wa juu, upakuaji mkubwa na ukusanyaji wa muda mrefu zaidi |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Tayari ipo kwenye katalogi ya Foundry Local (inafaa kwa ulinganisho) |

> **Kumbusho kuhusu leseni:** Daima angalia leseni ya modeli kwenye Hugging Face kabla ya kuitumia. Baadhi ya modeli (kama vile Llama) zinakuhitaji ukubali makubaliano ya leseni na uthibitishe utambulisho wako kupitia `huggingface-cli login` kabla ya kupakua.

---

## Dhana: Wakati wa kutumia modeli maalum

| Hali | Kwa nini ukusanye modeli yako mwenyewe? |
|----------|----------------------|
| **Modeli unayohitaji haipo kwenye katalogi** | Katalogi ya Foundry Local imechaguliwa kwa uangalifu. Ikiwa modeli unayotaka haijaorodheshwa, ikusanye mwenyewe. |
| **Modeli zilizoboreshwa kwa mafunzo ya ziada** | Ikiwa umeboresha modeli kwa kutumia data mahususi ya kikoa, unahitaji kukusanya uzani wako mwenyewe. |
| **Mahitaji mahususi ya uquantishaji** | Huenda ukataka mkakati wa usahihi au uquantishaji unaotofautiana na chaguomsingi ya katalogi. |
| **Matoleo mapya ya modeli** | Modeli mpya inapotolewa kwenye Hugging Face, huenda bado isiwe kwenye katalogi ya Foundry Local. Kuikusanya mwenyewe kunakupa ufikiaji mara moja. |
| **Utafiti na majaribio** | Kujaribu usanifu, ukubwa au usanidi tofauti wa modeli ndani ya kifaa kabla ya kuamua utakaochagua kwa uzalishaji. |

---

## Muhtasari

Katika maabara hii umejifunza jinsi ya:

| Hatua | Ulichofanya |
|------|-------------|
| 1 | Kusakinisha kijenzi cha modeli cha ONNX Runtime GenAI |
| 2 | Kukusanya `Qwen/Qwen3-0.6B` kutoka Hugging Face kuwa modeli ya ONNX iliyoboreshwa |
| 3 | Kuunda metadata ya modeli ili iweze kugunduliwa na akiba ya SDK |
| 4 | Kusajili modeli iliyokusanywa kwa kutumia CLI |
| 5 | Kuendesha mazungumzo shirikishi na modeli maalum kupitia CLI |
| 6 | Kuuliza modeli kupitia REST API inayooana na OpenAI |
| 7 | Kuunganisha kutoka Python, JavaScript na C# kwa kutumia OpenAI SDK |
| 8 | Kuchunguza mifano ya sasa ya SDK kwa modeli maalum |

Modeli zinazooana zinahitaji usanifu unaotumika, vipengee vya ONNX Runtime GenAI na usanidi unaofaa. API inayooana na OpenAI huruhusu wateja kutumia modeli iliyosajiliwa kupitia huduma ya ndani.

---

## Mambo muhimu ya kukumbuka

| Dhana | Maelezo |
|---------|--------|
| Kijenzi cha modeli cha ONNX Runtime GenAI | Hubadilisha modeli za Hugging Face kuwa umbizo la ONNX na kufanya uquantishaji kwa amri moja |
| Umbizo la ONNX | Foundry Local inahitaji modeli za ONNX zilizo na usanidi wa ONNX Runtime GenAI |
| Violezo vya mazungumzo | Kitoanishi na kiolezo cha modeli hueleza jinsi ya kupanga vidokezo |
| Malengo ya maunzi | Kusanya kwa CPU, GPU ya NVIDIA (CUDA), DirectML (GPU ya Windows)au WebGPU kulingana na maunzi yako |
| Uquantishaji | Usahihi wa chini (int4) hupunguza ukubwa na kuongeza kasi kwa gharama ya usahihi fulani; fp16 huhifadhi ubora wa juu kwenye GPU |
| Uoani wa API | Modeli maalum hutumia API ileile inayooana na OpenAI kama modeli zilizojengewa ndani |
| Foundry Local SDK | Sanidi akiba ya SDK au katalogi ya ndani ili kugundua modeli maalum |

---

## Usomaji zaidi

| Rasilimali | Kiungo |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Mwongozo wa modeli maalum za Foundry Local | [Kusanya modeli kwa Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Familia ya modeli za Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Nyaraka za Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Hatua zinazofuata

Endelea hadi [Sehemu ya 11: Kuita zana kwa modeli za ndani](part11-tool-calling.md) ili ujifunze jinsi ya kuwezesha modeli zako za ndani kuita vitendaji vya nje.

[← Sehemu ya 9: Unukuzi wa sauti kwa Whisper](part9-whisper-voice-transcription.md) | [Sehemu ya 11: Kuita zana →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->