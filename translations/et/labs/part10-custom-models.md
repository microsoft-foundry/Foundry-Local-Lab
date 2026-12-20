![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 10. osa: kohandatud või Hugging Face’i mudelite kasutamine Foundry Localiga

> **Eesmärk:** Uurige, kuidas teisendada ühilduv Hugging Face’i mudel ONNX-vormingusse, registreerida see Foundry Localis ning kasutada CLI-d ja OpenAI-ga ühilduvat API-t.

## Ülevaade

Foundry Local sisaldab eelkompileeritud mudelite kataloogi, kuid te ei pea piirduma ainult selle loendiga. Mõnda keelemudelit, mis on saadaval teenuses [Hugging Face](https://huggingface.co/) või salvestatud kohapeal PyTorchi / Safetensors-vormingus, saab teisendada ühilduvaks ONNX Runtime GenAI mudeliks. Tugi sõltub mudeli arhitektuurist, teisendustööriistadest ja sihtriistvarast.

Allolevates harjutustes tutvume tööriistaga **ONNX Runtime GenAI Model Builder**. Microsoft dokumenteerib ka tööriista [Olive mudelite kompileerimiseks](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ja soovitab vaadata ajakohaseid mudelipõhiseid retsepte. Teisendamiskäsud ja toetatud arhitektuurid võivad versiooniti muutuda.

Selles töötoas kasutatakse näitena Hugging Face’ist pärit mudelit **Qwen/Qwen3-0.6B** . Näide nõuab mudeli allalaadimist ja seda pole kõigi praeguste model builderi versioonidega uuesti valideeritud. Kui teisendamine ebaõnnestub, vaadake enne jätkamist kehtivat [Foundry Locali kompileerimisjuhendit](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ja mudeli retsepti.

---

## Õpieesmärgid

Töötoa lõpuks oskate:

- selgitada, miks kohandatud mudeli kompileerimine on kasulik ja millal seda vaja võib minna
- installida ONNX Runtime GenAI model builderi
- kompileerida Hugging Face’i mudeli ühe käsuga optimeeritud ONNX-vormingusse
- mõista kompileerimise põhiparameetreid (käituskeskkonna pakkuja, täpsus)
- luua SDK vahemälu leidmiseks mudeli metaandmed
- registreerida ühilduv kompileeritud mudel Foundry Locali CLI-ga
- käivitada kohandatud mudeliga järeldamine CLI, REST API ja OpenAI SDK abil

---

## Eeltingimused

| Nõue | Üksikasjad |
|-------------|---------|
| **Foundry Locali CLI** | Installitud ja teie `PATH` ([1. osas](part1-getting-started.md)) |
| **Python 3.11–3.14** | Töötoa toetatud Pythoni versioonivahemik; model builderil on ka oma versiooninõuded |
| **pip** | Pythoni paketihaldur |
| **Kettaruum** | Lähte- ja kompileeritud mudelifailide jaoks vähemalt 5 GB vaba ruumi |
| **Hugging Face’i konto** | Mõne mudeli allalaadimiseks peate litsentsitingimustega nõustuma. Qwen3-0.6B kasutab Apache 2.0 litsentsi ja on vabalt saadaval. |

---

## Keskkonna seadistamine

Mudeli kompileerimiseks on vaja mitut suurt Pythoni paketti (PyTorch, ONNX Runtime GenAI, Transformers). Looge nende jaoks eraldi virtuaalkeskkond, et need ei segaks süsteemi Pythonit ega teisi projekte.

```bash
# From the repository root
python -m venv .venv
```

Aktiveerige keskkond:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Sõltuvuste lahendamise probleemide vältimiseks uuendage pip-i:

```bash
python -m pip install --upgrade pip
```

> **Nõuanne:** Kui teil on juba varasemast harjutusest pärit `.venv` , saate seda uuesti kasutada. Enne jätkamist veenduge, et see oleks aktiveeritud.

---

## Mõiste: kompileerimise töövoog

Foundry Local vajab ONNX-vormingus mudeleid koos ONNX Runtime GenAI konfiguratsiooniga. Enamik Hugging Face’is leiduvaid avatud lähtekoodiga mudeleid levitatakse PyTorchi või Safetensorsi kaaludena, mistõttu tuleb need teisendada.

![Kohandatud mudeli kompileerimise töövoog](../../../images/custom-model-pipeline.svg)

### Mida model builder teeb?

1. **Laadib alla** lähte mudeli Hugging Face’ist (või loeb selle kohalikult teelt).
2. **Teisendab** PyTorchi või / Safetensorsi kaalud ONNX-vormingusse.
3. **Kvantiseerib** mudeli väiksema täpsusega vormingusse (näiteks int4-vormingusse) et vähendada mälukasutust ja suurendada läbilaset.
4. **Loob** ONNX Runtime GenAI konfiguratsiooni (`genai_config.json`), vestlusmalli (`chat_template.jinja`)ja kõik tokeniseerija failid, et Foundry Local saaks mudeli laadida ja seda päringutele vastamiseks kasutada.

### ONNX Runtime GenAI Model Builder ja Microsoft Olive

Võite kohata viiteid tööriistale **Microsoft Olive** kui alternatiivsele mudeli optimeerimise tööriistale. Mõlemad tööriistad suudavad luua ONNX-mudeleid, kuid neil on erinevad eesmärgid ja kompromissid:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Pakett** | `onnxruntime-genai` | `olive-ai` |
| **Peamine eesmärk** | Generatiivse tehisintellekti mudelite teisendamine ja kvantiseerimine ONNX Runtime GenAI järeldamiseks | Täielik mudelite optimeerimise raamistik, mis toetab paljusid taustsüsteeme ja riistvarasihtmärke |
| **Kasutuslihtsus** | Üks käsk – teisendamine ja kvantiseerimine ühe sammuga | Töövoopõhine – seadistatavad mitme läbimisega YAML-konveierid/JSON |
| **Väljundvorming** | ONNX Runtime GenAI vorming | Üldine ONNX, ONNX Runtime GenAI või muud vormingud olenevalt töövoost |
| **Riistvarasihtmärgid** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN ja muud |
| **Kvantiseerimise valikud** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, lisaks graafi optimeerimine ja kihtide kaupa häälestamine |
| **Mudelite ulatus** | Generatiivse tehisintellekti mudelid (LLM-id, SLM-id) | Iga ONNX-iks teisendatav mudel (arvutinägemine, NLP, heli, multimodaalsed mudelid) |
| **Sobib kõige paremini** | Ühe mudeli kiireks kompileerimiseks kohalikuks järeldamiseks | Tootmiskeskkonna töövoogude jaoks, mis vajavad optimeerimise üksikasjalikku juhtimist |
| **Sõltuvuste maht** | Keskmine (PyTorch, Transformers, ONNX Runtime) | Suurem (lisab Olive’i raamistiku ja töövoopõhised valikulised lisad) |
| **Foundry Locali integratsioon** | Vajab ühilduvaid varasid ja registreerimist | Sõltub valitud retseptist ja väljundvormingust |

> **Märkus:** Model Builderi väljund ja riistvaratugi varieeruvad versiooni ja mudeli järgi. Kehtivas [Foundry Locali kompileerimisjuhendis](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) kasutatakse Olive’i; vaadake juhendit ja [Olive’i dokumentatsiooni](https://microsoft.github.io/Olive/) ajakohase teisendustee leidmiseks. Kompileerimisjuhendis lingitud retseptide hoidla polnud kontrollimise ajal saadaval.

> **Märkus:** Selles töötoas kirjeldatud Qwen3 teisendamist ja sellele järgnevat registreerimist pole praeguste tööriistadega algusest lõpuni uuesti valideeritud. Kui need ebaõnnestuvad, kasutage kehtivat Foundry Locali kompileerimisjuhendit ja selles kirjeldatud toetatud retsepti.

---

## Töötoa harjutused

### Harjutus 1: ONNX Runtime GenAI Model Builderi installimine

Installige ONNX Runtime GenAI pakett, mis sisaldab model builderi tööriista:

```bash
pip install onnxruntime-genai
```

Kontrollige installi, veendudes, et model builder on saadaval:

```bash
python -m onnxruntime_genai.models.builder --help
```

Peaksite nägema abiteavet, kus on loetletud sellised parameetrid nagu `-m` (mudeli nimi), `-o` (väljundtee), `-p` (täpsus)ja `-e` (käituskeskkonna pakkuja).

> **Märkus:** Model Builder sõltub PyTorchist, Transformersist, ONNX IR-ist ja muudest pakettidest. Pakett `onnxruntime-genai` ise ei pruugi neid model builderi sõltuvusi installida. Kui abikäsk annab teada puuduvast moodulist, installige nõutavad sõltuvused oma heakskiidetud paketiallikast ja proovige uuesti.

Laadige mudeleid alla ainult usaldusväärsetest allikatest ja kontrollige nende litsentse. Model builderi valik `hf_remote=true` lubab käivitada mudeli pakutavat koodi; jätke see keelatuks, kui te pole koodi üle vaadanud ega seda usalda. Vaadake [model builderi dokumentatsiooni](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Harjutus 2: Qwen3-0.6B kompileerimine CPU jaoks

Käivitage järgmine käsk, et laadida Qwen3-0.6B mudel Hugging Face’ist alla ja kompileerida see CPU-põhiseks järeldamiseks int4-kvantiseerimisega:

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

#### Parameetrite selgitus

| Parameeter | Eesmärk | Kasutatud väärtus |
|-----------|---------|------------|
| `-m` | Hugging Face’i mudeli ID või kohaliku kataloogi tee | `Qwen/Qwen3-0.6B` |
| `-o` | Kataloog, kuhu kompileeritud ONNX-mudel salvestatakse | `models/qwen3` |
| `-p` | Kompileerimisel rakendatav kvantiseerimise täpsus | `int4` |
| `-e` | ONNX Runtime’i käituskeskkonna pakkuja (siht riistvara) | `cpu` |
| `--extra_options hf_token=false` | Jätab Hugging Face’is autentimise vahele (sobib avalike mudelite puhul) | `hf_token=false` |

Kompileerimise aeg ja mälukasutus sõltuvad riistvarast, mudelist ja model builderi versioonist.

Kui käsk on lõpule jõudnud, peaksite nägema kataloogi `models/qwen3` , mis sisaldab kompileeritud mudelifailid. Kontrollige väljundit:

```bash
ls models/qwen3
```

Kontrollige, kas olemas on `genai_config.json`, ONNX-mudeli varad ja tokeniseerija konfiguratsioon. Nimed ja tugifailid võivad mudeli ja model builderi versiooni järgi erineda.

---

### Harjutus 3: GPU jaoks kompileerimine (Valikuline)

Kui teil on CUDA toega NVIDIA GPU, saate kiirema järeldamise jaoks kompileerida GPU-le optimeeritud variandi:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Märkus:** GPU jaoks kompileerimiseks on vaja `onnxruntime-gpu` ja töötavat CUDA installi. Kui need puuduvad, annab model builder veateate. Võite selle harjutuse vahele jätta ja jätkata CPU variandiga.

#### Riistvarapõhise kompileerimise teatmik

| Sihtmärk | Käituskeskkonna pakkuja (`-e`) | Soovitatav täpsus (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` või `int4` |
| DirectML (Windowsi GPU) | `dml` | `fp16` või `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Täpsuse kompromissid

| Täpsus | Maht | Kaalutlused |
|-----------|------|----------------|
| `fp32` | Suurem | Lähteväärtus; võrrelge oma riistvaral |
| `fp16` | Väiksem kui fp32 | Sobib sageli toetatud GPU-riistvarale |
| `int8` | Väiksemad kaalud | Mõõtke oma mudeli kvaliteeti ja kiirust |
| `int4` | Väiksemad kaalud | Mõõtke oma mudeli kvaliteeti ja kiirust |

Kvantiseerimine võib mudelite ja seadmete lõikes kvaliteeti ja jõudlust erinevalt mõjutada. Võrrelge valikuid, mida teie mudel ja käituskeskkonna pakkuja toetavad.

Toetatud CUDA konfiguratsioonide korral pakub model builder ka valikut `--extra_options use_cuda_bf16=true` BF16 sisend- ja väljundtüüpide jaoks. Kontrollige [model builderi teatmikust](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) mudeli- ja versioonipiiranguid; BF16 ei asenda universaalselt ülaltoodud `-p` väärtusi.

---

### Harjutus 4: mudeli konfiguratsiooni kontrollimine

Kompileeritud kataloog peaks sisaldama faili `genai_config.json` ning mudeli tokeniseerija- ja vestlusmallifaile. Täpsed failid ja malli vorming sõltuvad mudelist ja teisendustööriistast. Kui väljund on teistsugune, vaadake [kehtivat kompileerimisjuhendit](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) .

#### 1. samm: kompileeritud väljundi kontrollimine

Loetlege kompileeritud mudeli kataloogi sisu:

```bash
ls models/qwen3
```

Kontrollige loodud ONNX-varasid, faili `genai_config.json`ja tokeniseerija faile. Eraldi vestlusmalli faili ei pruugi olla.

#### 2. samm: SDK vahemälu leidmiseks metaandmete loomine

Kehtivas kompileerimisjuhendis kasutatakse faili `inference_model.json` kompileeritud mudelile nime andmiseks ja selle leidmiseks SDK vahemälust. Looge hoidla juurkausta Pythoni skript nimega `generate_model_metadata.py` **hoidla juurkaustas**:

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

Käivitage skript hoidla juurkaustast:

```bash
python generate_model_metadata.py
```

Nimi `Name` tuvastab SDK vahemälu näite jaoks kompileeritud mudeli. Harjutuses 6 CLI-s registreerimisel kasutatakse samuti seda kordumatut nime, et seda ei aetaks segamini kataloogis oleva mudeliga `qwen3-0.6b` .

#### 3. samm: konfiguratsiooni kontrollimine

Avage `models/qwen3/inference_model.json` ja veenduge, et see sisaldab välja `Name` . Mudeli tokeniseerija ja vestlusmalli failid asuvad metaandmetest eraldi.

---

### Harjutus 5: mudeli kataloogistruktuuri kontrollimine

Model builder paigutab kõik kompileeritud failid otse teie määratud väljundkataloogi. Veenduge, et lõplik struktuur oleks õige:

```bash
ls models/qwen3
```

Kataloog võib sisaldada järgmisi faile; nimed ja tugiressursid sõltuvad model builderist ja mudelist:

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

CLI vajab ühilduvat kataloogi, mis sisaldab faili `genai_config.json` ja sellega seotud mudeli varasid.

---

### Harjutus 6: mudeli registreerimine CLI-s

Registreerige kompileeritud kaust eristuva mudeli ID-ga. Registreerimine viitab olemasolevatele failidele ega kopeeri neid vahemällu:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Kontrollige registreeritud mudelit:

```bash
foundry model info qwen3-workshop:1
```

Hoidke kompileeritud kataloog alles, kuni registreeringut kasutatakse. `foundry cache cd` muudab vahemälu kataloogi; see ei registreeri mudelit.

---

### Harjutus 7: kohandatud mudeli käivitamine CLI abil

Alusta mudeli ID-ga interaktiivset vestlusseanssi:

```bash
foundry run qwen3-workshop:1 --verbose
```

Lipp `--verbose` kuvab täiendavat diagnostikateavet, millest on abi kohandatud mudeli esmakordsel testimisel. Kui mudel laaditakse edukalt, kuvatakse interaktiivne viip. Proovi mõnda sõnumit:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Sisesta `exit` või vajuta `Ctrl+C` seansi lõpetamiseks.

> **Tõrkeotsing:** Kui mudeli laadimine nurjub, kontrolli järgmist:
> - `genai_config.json` faili lõi mudeliehitaja.
> - Kompileeritud kaust asub endiselt teel, mis edastati käsule `foundry model register`.
> - ONNX-mudelifaile hoitakse õiges kataloogis.
> - Mudeli, käituskeskkonna ja valitud täitmispakkuja jaoks on piisavalt vaba RAM-i.
> - Kui mudel väljastab `<think>...</think>` silte, vaata mudelipõhisest dokumentatsioonist ja vestlusmallist, milliseid mõtlemisseadeid toetatakse.

---

### Harjutus 8: kohandatud mudeli päring REST API kaudu

Kui lõpetasid harjutuses 7 interaktiivse seansi, ei pruugi mudel enam laaditud olla. Käivita Foundry Locali teenus ja laadi kõigepealt mudel:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Kontrolli, millises pordis teenus töötab:

```bash
foundry server status
```

Seejärel saada päring (asenda `5273` tegeliku pordinumbriga, kui see erineb):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Märkus Windowsi kohta:** Ülaltoodud käsk `curl` kasutab bashi süntaksit. Windowsis kasuta selle asemel allolevat PowerShelli `Invoke-RestMethod` cmdlet-käsku.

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

### Harjutus 9: kasuta kohandatud mudelit OpenAI SDK-ga

Saad oma kohandatud mudeliga ühenduse luua täpselt sama OpenAI SDK koodiga, mida kasutasid sisseehitatud mudelite puhul (vaata [3. osa](part3-sdk-and-apis.md)). Ainus erinevus on mudeli nimi.

Asenda igas näites `5273` harjutuses 8 kuvatud pordinumbriga käsuga `foundry server status` . Hoia teenus päringu esitamise ajal töös ja registreeritud mudel laadituna.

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

> **Põhipunkt:** Ühilduvad registreeritud mudelid kasutavad sama kohalikku API-t. Eri mudelid võivad toetada erinevaid funktsioone ja päringuparameetreid.

---

### Harjutus 10: testi kohandatud mudelit Foundry Local SDK-ga

CLI kaudu registreerimine ja SDK hallatav mudelikataloog on kaks eri viisi kohandatud mudeli leidmiseks. SDK hallatava järeldamise uurimiseks kasuta Pythoni, JavaScripti või C# näiteid järgmises [praeguses kompileerimisjuhendis](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Määra SDK mudelivahemälu kataloogiks kompileeritud mudeli kataloogi **ülakaust** , vali vahemällu salvestatud mudelite hulgast `qwen3-workshop:1` ja laadi see pärast kasutamist maha. Juhendi näidetes kasutatakse teist mudeli nime ja teist asukohta, seega kohanda mõlemat selle harjutuse järgi. SDK vahemälust mudelite leidmist ja Qwen3 teisendamist ei ole selle töötoa jaoks algusest lõpuni uuesti valideeritud.

---

## Kompileeritava mudeli valimine

Selles laboris kasutatakse näitena mudelit Qwen3-0.6B, kuna see on väike, kompileerub kiiresti ja on vabalt saadaval Apache 2.0 litsentsi alusel. Kompileerida saab aga palju teisigi mudeleid. Siin on mõned soovitused:

| Mudel | Hugging Face'i ID | Parameetrid | Litsents | Märkused |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0,6B | Apache 2.0 | Väga väike, kompileerub kiiresti, sobib testimiseks |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1,7B | Apache 2.0 | Parem kvaliteet, kompileerub siiski kiiresti |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Kõrge kvaliteet, vajab rohkem RAM-i |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Vajalik on Hugging Face'i litsentsitingimustega nõustumine |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Kõrge kvaliteet, suurem allalaaditav fail ja pikem kompileerimine |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3,8B | MIT | Juba Foundry Locali kataloogis (sobib võrdluseks) |

> **Meeldetuletus litsentsi kohta:** Kontrolli alati enne mudeli kasutamist selle litsentsi Hugging Face'is. Mõne mudeli puhul (näiteks Llama) tuleb enne allalaadimist litsentsilepinguga nõustuda ja autentida käsuga `huggingface-cli login` .

---

## Mõisted: millal kasutada kohandatud mudeleid

| Stsenaarium | Miks ise kompileerida? |
|----------|----------------------|
| **Vajalikku mudelit kataloogis pole** | Foundry Locali kataloog on kureeritud. Kui soovitud mudelit seal pole, kompileeri see ise. |
| **Peenhäälestatud mudelid** | Kui oled mudelit valdkonnapõhiste andmetega peenhäälestanud, tuleb oma kaalud ise kompileerida. |
| **Konkreetsed kvantimise nõuded** | Võid soovida täpsus- või kvantimisstrateegiat, mis erineb kataloogi vaikevalikust. |
| **Uuemad mudeliversioonid** | Kui Hugging Face'is avaldatakse uus mudel, ei pruugi see veel Foundry Locali kataloogis olla. Ise kompileerides saad sellele kohe juurde pääseda. |
| **Uurimine ja katsetamine** | Erinevate mudeliarhitektuuride, suuruste või konfiguratsioonide kohalik katsetamine enne tootmiskeskkonda sobiva valiku tegemist. |

---

## Kokkuvõte

Selles laboris õppisid järgmist:

| Samm | Tehtud toiming |
|------|-------------|
| 1 | Paigaldasid ONNX Runtime GenAI mudeliehitaja |
| 2 | Kompileerisid mudeli `Qwen/Qwen3-0.6B` Hugging Face'ist optimeeritud ONNX-mudeliks |
| 3 | Lõid SDK vahemälust mudelite leidmiseks mudeli metaandmed |
| 4 | Registreerisid kompileeritud mudeli CLI-ga |
| 5 | Vestlesid kohandatud mudeliga CLI kaudu interaktiivselt |
| 6 | Esitasid mudelile päringu OpenAI-ga ühilduva REST API kaudu |
| 7 | Ühendasid Pythonist, JavaScriptist ja C-st# OpenAI SDK abil |
| 8 | Tutvusid kohandatud mudelite praeguste SDK näidetega |

Ühilduvad mudelid vajavad toetatud arhitektuuri, ONNX Runtime GenAI varasid ja sobivat konfiguratsiooni. OpenAI-ga ühilduv API võimaldab klientidel kasutada registreeritud mudelit kohaliku teenuse kaudu.

---

## Peamised järeldused

| Mõiste | Üksikasjad |
|---------|--------|
| ONNX Runtime GenAI mudeliehitaja | Teisendab Hugging Face'i mudelid ühe käsuga kvantimisega ONNX-vormingusse |
| ONNX-vorming | Foundry Local vajab ONNX-mudeleid ja ONNX Runtime GenAI konfiguratsiooni |
| Vestlusmallid | Mudeli tokeniseerija ja mall kirjeldavad, kuidas viipasid vormindada |
| Riistvaraplatvormid | Kompileeri CPU, NVIDIA GPU (CUDA), DirectML-i (Windowsi GPU)või WebGPU jaoks, olenevalt riistvarast |
| Kvantimine | Väiksem täpsus (int4) vähendab suurust ja parandab kiirust mõningase täpsuse arvelt; fp16 säilitab GPU-del kõrge kvaliteedi |
| API ühilduvus | Kohandatud mudelid kasutavad sama OpenAI-ga ühilduvat API-t nagu sisseehitatud mudelid |
| Foundry Local SDK | Kohandatud mudeli leidmiseks konfigureeri SDK vahemälu või kohalik kataloog |

---

## Lisalugemist

| Ressurss | Link |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Locali kohandatud mudeli juhend | [Mudelide kompileerimine Foundry Locali jaoks](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 mudeliperekond | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive'i dokumentatsioon | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Järgmised sammud

Jätka [11. osa: tööriistade kutsumine kohalike mudelitega](part11-tool-calling.md) ja õpi, kuidas lubada kohalikel mudelitel väliseid funktsioone kutsuda.

[← 9. osa: Whisperi kõne transkribeerimine](part9-whisper-voice-transcription.md) | [11. osa: tööriistade kutsumine →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->