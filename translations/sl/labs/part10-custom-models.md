![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 10. del: Uporaba modelov po meri ali modelov Hugging Face s Foundry Local

> **Cilj:** Raziščite, kako združljiv model Hugging Face prevesti v obliko ONNX, ga registrirati v Foundry Local ter uporabljati CLI in API, združljiv z OpenAI.

## Pregled

Foundry Local vključuje katalog vnaprej prevedenih modelov, vendar niste omejeni nanj. Nekateri jezikovni modeli, ki so na voljo na [Hugging Face](https://huggingface.co/) ali so lokalno shranjeni kot uteži PyTorch / v obliki Safetensors, se lahko pretvorijo v združljiv model ONNX Runtime GenAI. Podpora je odvisna od arhitekture modela, orodij za pretvorbo in ciljne strojne opreme.

Spodnje vaje raziskujejo **graditelj modelov ONNX Runtime GenAI**. Microsoft dokumentira tudi [orodje Olive za prevajanje modelov](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) in priporoča, da preverite aktualne recepte za posamezne modele. Ukazi za pretvorbo in podprte arhitekture se lahko med izdajami spreminjajo.

Ta laboratorijska vaja uporablja **Qwen/Qwen3-0.6B** iz Hugging Face kot primer. Primer zahteva prenos modela in ni bil ponovno preverjen z vsako trenutno izdajo graditelja modelov. Če pretvorba ne uspe, pred nadaljevanjem preglejte aktualna navodila za prevajanje za [Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) in recept za model.

---

## Učni cilji

Ob koncu te laboratorijske vaje boste znali:

- pojasniti, zakaj je prevajanje modelov po meri uporabno in kdaj ga boste morda potrebovali
- namestiti graditelj modelov ONNX Runtime GenAI
- z enim ukazom prevesti model Hugging Face v optimizirano obliko ONNX
- razumeti ključne parametre prevajanja (izvajalno okolje, natančnost)
- ustvariti metapodatke za odkrivanje predpomnilnika SDK-ja
- registrirati združljiv preveden model v CLI-ju Foundry Local
- izvajati sklepanje z modelom po meri prek CLI-ja, API-ja REST in SDK-ja OpenAI

---

## Predpogoji

| Zahteva | Podrobnosti |
|-------------|---------|
| **CLI Foundry Local** | Nameščen in na voljo v vašem `PATH` ([1. delu](part1-getting-started.md)) |
| **Python 3.11–3.14** | Razpon različic Pythona, podprt v delavnici; graditelj ima tudi lastne zahteve glede različic |
| **pip** | Upravitelj paketov Python |
| **Prostor na disku** | Vsaj 5 GB prostora za izvorne in prevedene datoteke modela |
| **Račun Hugging Face** | Za prenos nekaterih modelov morate sprejeti licenco. Qwen3-0.6B uporablja licenco Apache 2.0 in je prosto dostopen. |

---

## Nastavitev okolja

Za prevajanje modelov je potrebnih več obsežnih paketov Python (PyTorch, ONNX Runtime GenAI, Transformers). Ustvarite namensko navidezno okolje, da ne bodo vplivali na sistemski Python ali druge projekte.

```bash
# From the repository root
python -m venv .venv
```

Aktivirajte okolje:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Nadgradite pip, da se izognete težavam pri razreševanju odvisnosti:

```bash
python -m pip install --upgrade pip
```

> **Nasvet:** Če že imate `.venv` iz prejšnjih vaj, ga lahko znova uporabite. Pred nadaljevanjem ga aktivirajte.

---

## Koncept: potek prevajanja

Foundry Local zahteva modele v obliki ONNX s konfiguracijo ONNX Runtime GenAI. Večina odprtokodnih modelov na Hugging Face je na voljo kot uteži PyTorch ali Safetensors, zato je potreben korak pretvorbe.

![Potek prevajanja modela po meri](../../../images/custom-model-pipeline.svg)

### Kaj počne graditelj modelov?

1. **Prenese** izvorni model s Hugging Face (ali ga prebere z lokalne poti).
2. **Pretvori** uteži PyTorch / ali Safetensors v obliko ONNX.
3. **Kvantizira** model na manjšo natančnost (na primer int4,) da zmanjša porabo pomnilnika in izboljša prepustnost.
4. **Ustvari** konfiguracijo ONNX Runtime GenAI (`genai_config.json`), predlogo za klepet (`chat_template.jinja`)in vse datoteke tokenizatorja, da lahko Foundry Local naloži model in ga daje na voljo za uporabo.

### Graditelj modelov ONNX Runtime GenAI in Microsoft Olive

Morda boste zasledili omembe orodja **Microsoft Olive** kot alternativnega orodja za optimizacijo modelov. Obe orodji lahko ustvarita modele ONNX, vendar služita različnim namenom in imata različne kompromise:

| | **Graditelj modelov ONNX Runtime GenAI** | **Microsoft Olive** |
|---|---|---|
| **Paket** | `onnxruntime-genai` | `olive-ai` |
| **Glavni namen** | Pretvorba in kvantizacija generativnih modelov UI za sklepanje z ONNX Runtime GenAI | Celovit ogrodni sistem za optimizacijo modelov, ki podpira številna zaledja in ciljne strojne opreme |
| **Preprosta uporaba** | En sam ukaz — pretvorba in kvantizacija v enem koraku | Na potekih temelječ pristop — nastavljivi večstopenjski cevovodi z YAML/JSON |
| **Izhodna oblika** | Oblika ONNX Runtime GenAI | Splošna oblika ONNX, ONNX Runtime GenAI ali druge oblike, odvisno od poteka |
| **Ciljne strojne opreme** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN in druge |
| **Možnosti kvantizacije** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 ter optimizacije grafa in nastavljanje po plasteh |
| **Obseg modelov** | Generativni modeli UI (LLM, SLM) | Vsi modeli, ki jih je mogoče pretvoriti v ONNX (vid, NLP, zvok, večmodalnost) |
| **Najprimernejše za** | Hitro prevajanje posameznega modela za lokalno sklepanje | Proizvodne cevovode, ki zahtevajo podroben nadzor nad optimizacijo |
| **Obseg odvisnosti** | Zmeren (PyTorch, Transformers, ONNX Runtime) | Večji (doda ogrodje Olive in izbirne dodatke za posamezne poteke) |
| **Integracija s Foundry Local** | Zahteva združljiva sredstva in registracijo | Odvisno od izbranega recepta in izhodne oblike |

> **Opomba:** Izhod graditelja modelov in podpora strojni opremi se razlikujeta glede na različico in model. Aktualna navodila za prevajanje za [Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) uporabljajo Olive; preverite jih in [dokumentacijo Olive](https://microsoft.github.io/Olive/) za najnovejši način pretvorbe. Repozitorij z recepti, na katerega se sklicujejo navodila za prevajanje, ob preverjanju ni bil na voljo.

> **Opomba:** Pretvorba Qwen3 in njegova poznejša registracija v tej laboratorijski vaji nista bili ponovno preverjeni od začetka do konca z aktualnimi orodji. Če ne delujeta, uporabite aktualna navodila za prevajanje za Foundry Local in recept, ki ga podpirajo.

---

## Laboratorijske vaje

### Vaja 1: Namestitev graditelja modelov ONNX Runtime GenAI

Namestite paket ONNX Runtime GenAI, ki vključuje orodje za gradnjo modelov:

```bash
pip install onnxruntime-genai
```

Namestitev preverite tako, da potrdite, da je graditelj modelov na voljo:

```bash
python -m onnxruntime_genai.models.builder --help
```

Prikazati bi se morala pomoč s seznamom parametrov, kot so `-m` (ime modela), `-o` (izhodna pot), `-p` (natančnost)in `-e` (izvajalno okolje).

> **Opomba:** Graditelj modelov je odvisen od PyTorch, Transformers, ONNX IR in drugih paketov. Sam paket `onnxruntime-genai` morda ne namesti odvisnosti graditelja. Če ukaz za pomoč sporoči, da manjka modul, namestite zahtevane odvisnosti iz odobrenega vira paketov in poskusite znova.

Modele prenašajte samo iz virov, ki jim zaupate, in preverite njihove licence. Graditeljeva možnost `hf_remote=true` omogoča izvajanje kode, ki je priložena modelu; pustite jo izklopljeno, razen če ste to kodo pregledali in ji zaupate. Oglejte si [dokumentacijo graditelja](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Vaja 2: Prevajanje Qwen3-0.6B za CPU

Zaženite naslednji ukaz, da prenesete model Qwen3-0.6B s Hugging Face in ga prevedete za sklepanje na CPU z int4-kvantizacijo:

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

#### Kaj počnejo posamezni parametri

| Parameter | Namen | Uporabljena vrednost |
|-----------|---------|------------|
| `-m` | ID modela Hugging Face ali pot do lokalnega imenika | `Qwen/Qwen3-0.6B` |
| `-o` | Imenik, kamor bo shranjen prevedeni model ONNX | `models/qwen3` |
| `-p` | Natančnost kvantizacije, uporabljena med prevajanjem | `int4` |
| `-e` | Izvajalno okolje ONNX Runtime (ciljna strojna oprema) | `cpu` |
| `--extra_options hf_token=false` | Preskoči preverjanje pristnosti Hugging Face (primerno za javne modele) | `hf_token=false` |

Čas prevajanja in poraba pomnilnika sta odvisna od strojne opreme, modela in različice graditelja.

Ko se ukaz zaključi, bi morali videti imenik `models/qwen3` z datotekami prevedenega modela. Preverite izhod:

```bash
ls models/qwen3
```

Preverite, ali so na voljo `genai_config.json`, sredstva modela ONNX in konfiguracija tokenizatorja. Imena in podporne datoteke se lahko razlikujejo glede na model in različico graditelja.

---

### Vaja 3: Prevajanje za GPU (Izbirno)

Če imate grafični procesor NVIDIA s podporo za CUDA, lahko prevedete različico, optimizirano za GPU, za hitrejše sklepanje:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Opomba:** Za prevajanje za GPU sta potrebna `onnxruntime-gpu` in delujoča namestitev CUDA. Če tega ni, bo graditelj modelov sporočil napako. To vajo lahko preskočite in nadaljujete z različico za CPU.

#### Referenčni pregled prevajanja za posamezno strojno opremo

| Cilj | Izvajalno okolje (`-e`) | Priporočena natančnost (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| Grafični procesor NVIDIA | `cuda` | `fp16` ali `int4` |
| DirectML (Grafični procesor Windows) | `dml` | `fp16` ali `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Kompromisi pri natančnosti

| Natančnost | Velikost | Upoštevanje |
|-----------|------|----------------|
| `fp32` | Večja | Osnovna vrednost; primerjajte na svoji strojni opremi |
| `fp16` | Manjša od fp32 | Pogosto primerna za podprto strojno opremo GPU |
| `int8` | Manjše uteži | Izmerite kakovost in hitrost za svoj model |
| `int4` | Manjše uteži | Izmerite kakovost in hitrost za svoj model |

Kvantizacija lahko različno vpliva na kakovost in zmogljivost pri različnih modelih in napravah. Primerjajte možnosti, ki jih podpirata vaš model in izvajalno okolje.

Za podprte konfiguracije CUDA graditelj ponuja tudi možnost `--extra_options use_cuda_bf16=true` za vhodne in izhodne tipe BF16. Preverite [referenčno dokumentacijo graditelja](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) glede omejitev modelov in različic; BF16 ni univerzalna zamenjava za vrednosti `-p` zgoraj.

---

### Vaja 4: Pregled konfiguracije modela

Prevedeni imenik bi moral vsebovati `genai_config.json` ter datoteke tokenizatorja in predloge za klepet modela. Natančne datoteke in oblika predloge so odvisne od modela in orodja za pretvorbo. Če se izhod razlikuje, preverite [aktualna navodila za prevajanje](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) .

#### 1. korak: Pregled prevedenega izhoda

Izpišite vsebino imenika prevedenega modela:

```bash
ls models/qwen3
```

Preverite, ali so na voljo ustvarjena sredstva ONNX, `genai_config.json`in datoteke tokenizatorja. Ločena datoteka predloge za klepet morda ne bo prisotna.

#### 2. korak: Ustvarjanje metapodatkov za odkrivanje predpomnilnika SDK-ja

Aktualna navodila za prevajanje uporabljajo datoteko `inference_model.json` za poimenovanje prevedenega modela pri odkrivanju predpomnilnika SDK-ja. V korenu repozitorija ustvarite skript Python z imenom `generate_model_metadata.py` **v korenu repozitorija**:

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

Skript zaženite iz korena repozitorija:

```bash
python generate_model_metadata.py
```

Vrednost `Name` določa prevedeni model za primer predpomnilnika SDK-ja. Registracija CLI-ja v 6. vaji uporablja tudi to enolično ime, da ga ne bi zamenjali z modelom `qwen3-0.6b` iz kataloga.

#### 3. korak: Preverjanje konfiguracije

Odprite `models/qwen3/inference_model.json` in preverite, ali vsebuje polje `Name` . Datoteke tokenizatorja in predloge za klepet modela so ločene od teh metapodatkov.

---

### Vaja 5: Preverjanje strukture imenika modela

Graditelj modelov shrani vse prevedene datoteke neposredno v navedeni izhodni imenik. Preverite, ali je končna struktura pravilna:

```bash
ls models/qwen3
```

Imenik lahko vsebuje datoteke, kot so te; imena in podporna sredstva so odvisna od graditelja in modela:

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

CLI zahteva združljiv imenik, ki vsebuje `genai_config.json` in sredstva modela.

---

### Vaja 6: Registracija modela v CLI-ju

Registrirajte prevedeno mapo z ločenim ID-jem modela. Registracija se sklicuje na obstoječe datoteke; ne kopira jih v predpomnilnik:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Preglejte registrirani model:

```bash
foundry model info qwen3-workshop:1
```

Med uporabo registracije prevedeni imenik pustite na mestu. `foundry cache cd` spremeni imenik predpomnilnika; modela ne registrira.

---

### Vaja 7: Zagon modela po meri prek CLI-ja

Začnite interaktivno sejo klepeta z registriranim ID-jem modela:

```bash
foundry run qwen3-workshop:1 --verbose
```

Zastavica `--verbose` prikazuje dodatne diagnostične informacije, ki so uporabne pri prvem preizkušanju modela po meri. Če se model uspešno naloži, se prikaže interaktivni poziv. Poskusite poslati nekaj sporočil:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Vnesite `exit` ali pritisnite `Ctrl+C` za konec seje.

> **Odpravljanje težav:** Če se model ne naloži, preverite naslednje:
> - Datoteko `genai_config.json` je ustvaril graditelj modelov.
> - Prevedena mapa je še vedno na poti, podani ukazu `foundry model register`.
> - Datoteke modela ONNX so v pravilnem imeniku.
> - Na voljo imate dovolj pomnilnika RAM za model, izvajalno okolje in izbranega ponudnika izvajanja.
> - Če model oddaja oznake `<think>...</think>` , v dokumentaciji za ta model in predlogi klepeta preverite, katere nastavitve razmišljanja so podprte.

---

### Vaja 8: Poizvedba po modelu po meri prek API-ja REST

Če ste vajo 7 končali tako, da ste zapustili interaktivno sejo, model morda ni več naložen. Najprej zaženite storitev Foundry Local in naložite model:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Preverite, na katerih vratih se izvaja storitev:

```bash
foundry server status
```

Nato pošljite zahtevo (zamenjajte `5273` z dejanskimi vrati, če so drugačna):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Opomba za Windows:** Zgornji ukaz `curl` uporablja sintakso bash. V sistemu Windows namesto tega uporabite ukaz PowerShell `Invoke-RestMethod` .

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

### Vaja 9: Uporaba modela po meri z OpenAI SDK

Z modelom po meri se lahko povežete z natanko isto kodo OpenAI SDK, kot ste jo uporabili za vgrajene modele (glejte [3. del](part3-sdk-and-apis.md)). Edina razlika je ime modela.

V vsakem primeru zamenjajte `5273` z vrati, prikazanimi z ukazom `foundry server status` v vaji 8. Med pošiljanjem zahteve naj storitev deluje, registrirani model pa naj bo naložen.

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

> **Ključna točka:** Registrirani združljivi modeli uporabljajo isti lokalni API. Posamezni modeli lahko podpirajo različne funkcije in parametre zahtev.

---

### Vaja 10: Preizkus modela po meri z Foundry Local SDK

Registracija prek CLI-ja in katalog modelov, ki ga upravlja SDK, sta ločena načina iskanja modela po meri. Če želite raziskati sklepanje, ki ga upravlja SDK, uporabite primere za Python, JavaScript ali C# v [aktualnem vodniku za prevajanje](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Imenik predpomnilnika modelov SDK nastavite na **nadrejeni imenik** imenika prevedenega modela, izberite model `qwen3-workshop:1` iz predpomnjenih modelov in ga po uporabi razložite. Primeri v vodniku uporabljajo drugo ime in pot modela, zato ju prilagodite tej vaji. Iskanje v predpomnilniku SDK in pretvorba Qwen3 za to delavnico še nista bila ponovno preverjena v celoti.

---

## Izbira modela za prevajanje

Qwen3-0.6B je v tej laboratorijski vaji uporabljen kot referenčni primer, ker je majhen, hitro se prevede in je prosto dostopen pod licenco Apache 2.0. Vendar lahko prevedete tudi številne druge modele. Tukaj je nekaj predlogov:

| Model | ID na Hugging Face | Parametri | Licenca | Opombe |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Zelo majhen, hitro prevajanje, primeren za preizkušanje |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Boljša kakovost, še vedno hitro prevajanje |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Visoka kakovost, potrebuje več pomnilnika RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Na Hugging Face je treba sprejeti licenco |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Visoka kakovost, večji prenos in daljše prevajanje |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Že v katalogu Foundry Local (uporabno za primerjavo) |

> **Opomnik glede licence:** Pred uporabo vedno preverite licenco modela na Hugging Face. Nekateri modeli (kot je Llama,) zahtevajo, da sprejmete licenčno pogodbo in se pred prenosom `huggingface-cli login` overite.

---

## Koncepti: Kdaj uporabiti modele po meri

| Primer | Zakaj prevesti svoj model? |
|----------|----------------------|
| **Model, ki ga potrebujete, ni v katalogu** | Katalog Foundry Local je kuriran. Če želenega modela ni na seznamu, ga prevedite sami. |
| **Modeli, dodatno naučeni** | Če ste model dodatno naučili na podatkih, specifičnih za določeno področje, morate prevesti lastne uteži. |
| **Posebne zahteve glede kvantizacije** | Morda želite uporabiti natančnost ali strategijo kvantizacije, ki se razlikuje od privzete v katalogu. |
| **Novejše izdaje modelov** | Ko je na Hugging Face izdan nov model, ga morda še ni v katalogu Foundry Local. Če ga prevedete sami, boste do njega takoj dostopali. |
| **Raziskave in eksperimentiranje** | Lokalno preizkušanje različnih arhitektur, velikosti ali konfiguracij modelov, preden se odločite za uporabo v produkciji. |

---

## Povzetek

V tej laboratorijski vaji ste se naučili:

| Korak | Kaj ste naredili |
|------|-------------|
| 1 | Namestili graditelj modelov ONNX Runtime GenAI |
| 2 | Prevedli `Qwen/Qwen3-0.6B` iz Hugging Face v optimiziran model ONNX |
| 3 | Ustvarili metapodatke modela za odkrivanje v predpomnilniku SDK |
| 4 | Registrirali prevedeni model prek CLI-ja |
| 5 | Zagnali interaktivni klepet z modelom po meri prek CLI-ja |
| 6 | Poslali poizvedbo modelu prek API-ja REST, združljivega z OpenAI |
| 7 | Vzpostavili povezavo iz Pythona, JavaScripta in C-ja# z uporabo OpenAI SDK |
| 8 | Razišli aktualne primere SDK za modele po meri |

Združljivi modeli zahtevajo podprto arhitekturo, sredstva ONNX Runtime GenAI in ustrezno konfiguracijo. API, združljiv z OpenAI, omogoča odjemalcem uporabo registriranega modela prek lokalne storitve.

---

## Ključne ugotovitve

| Koncept | Podrobnosti |
|---------|--------|
| Graditelj modelov ONNX Runtime GenAI | Modele Hugging Face z enim ukazom pretvori v obliko ONNX in jih kvantizira |
| Oblika ONNX | Foundry Local zahteva modele ONNX s konfiguracijo ONNX Runtime GenAI |
| Predloge klepeta | Tokenizer in predloga modela opisujeta oblikovanje pozivov |
| Cilji strojne opreme | Prevedite za CPE, grafični procesor NVIDIA (CUDA), DirectML (grafični procesor Windows)ali WebGPU, odvisno od vaše strojne opreme |
| Kvantizacija | Nižja natančnost (int4) zmanjša velikost in poveča hitrost na račun določene izgube natančnosti; fp16 na grafičnih procesorjih ohrani visoko kakovost |
| Združljivost API-ja | Modeli po meri uporabljajo isti API, združljiv z OpenAI, kot vgrajeni modeli |
| Foundry Local SDK | Konfigurirajte predpomnilnik SDK-ja ali lokalni katalog, da odkrijete model po meri |

---

## Dodatno branje

| Vir | Povezava |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Vodnik za modele po meri Foundry Local | [Prevajanje modelov za Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Družina modelov Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Dokumentacija za Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Naslednji koraki

Nadaljujte na [11. del: Klicanje orodij z lokalnimi modeli](part11-tool-calling.md) , kjer boste izvedeli, kako lokalnim modelom omogočiti klicanje zunanjih funkcij.

[← 9. del: Prepisovanje govora s programom Whisper](part9-whisper-voice-transcription.md) | [11. del: Klicanje orodij →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->