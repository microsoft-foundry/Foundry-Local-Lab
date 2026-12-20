![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 10 dalis. Pasirinktinių arba „Hugging Face“ modelių naudojimas su Foundry Local

> **Tikslas:** Sužinokite, kaip suderinamą „Hugging Face“ modelį sukompiliuoti į ONNX formatą, užregistruoti jį Foundry Local ir naudoti CLI bei su OpenAI suderinamą API.

## Apžvalga

Foundry Local pateikiamas su iš anksto sukompiliuotų modelių katalogu, tačiau neprivalote apsiriboti vien juo. Kai kuriuos kalbos modelius, pasiekiamus svetainėje [Hugging Face](https://huggingface.co/) arba saugomus vietoje PyTorch / „Safetensors“ formatu, galima konvertuoti į suderinamą ONNX Runtime GenAI modelį. Palaikymas priklauso nuo modelio architektūros, konvertavimo įrankių ir tikslinės aparatinės įrangos.

Toliau pateiktuose pratimuose nagrinėjamas **ONNX Runtime GenAI Model Builder**. „Microsoft“ taip pat dokumentuoja [„Olive“ modelių kompiliavimui](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ir rekomenduoja patikrinti naujausias konkrečių modelių instrukcijas. Konvertavimo komandos ir palaikomos architektūros gali keistis išleidžiant naujas versijas.

Šioje laboratorinėje užduotyje kaip pavyzdys naudojamas **Qwen/Qwen3-0.6B** iš „Hugging Face“. Pavyzdžiui reikia atsisiųsti modelį, o jo veikimas nebuvo iš naujo patikrintas su kiekviena dabartine modelių kūrimo įrankio versija. Jei konvertuoti nepavyksta, prieš tęsdami peržiūrėkite naujausias [Foundry Local kompiliavimo instrukcijas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ir modelio naudojimo instrukciją.

---

## Mokymosi tikslai

Baigę šią laboratorinę užduotį galėsite:

- Paaiškinti, kodėl naudinga kompiliuoti pasirinktinius modelius ir kada to gali prireikti
- Įdiegti ONNX Runtime GenAI modelių kūrimo įrankį
- Viena komanda sukompiliuoti „Hugging Face“ modelį į optimizuotą ONNX formatą
- Suprasti pagrindinius kompiliavimo parametrus (vykdymo teikėjas, tikslumas)
- Sukurti modelio metaduomenis SDK podėlio aptikimui
- Užregistruoti suderinamą sukompiliuotą modelį Foundry Local CLI
- Vykdyti pasirinktinio modelio išvadas naudojant CLI, REST API ir OpenAI SDK

---

## Būtinosios sąlygos

| Reikalavimas | Išsami informacija |
|-------------|---------|
| **Foundry Local CLI** | Įdiegta ir jūsų `PATH` ([1 dalis](part1-getting-started.md)) |
| **Python 3.11–3.14** | Šiame praktiniame seminare palaikomas Python versijų intervalas; kūrimo įrankiui taip pat taikomi atskiri versijų reikalavimai |
| **pip** | Python paketų tvarkytuvė |
| **Disko vieta** | Šaltinio ir sukompiliuoto modelio failams reikia bent 5 GB laisvos vietos |
| **„Hugging Face“ paskyra** | Norint atsisiųsti kai kuriuos modelius, reikia sutikti su licencijos sąlygomis. Qwen3-0.6B naudoja Apache 2.0 licenciją ir yra laisvai prieinamas. |

---

## Aplinkos sąranka

Modelių kompiliavimui reikia kelių didelių Python paketų (PyTorch, ONNX Runtime GenAI, Transformers). Sukurkite atskirą virtualiąją aplinką, kad šie paketai netrukdytų jūsų sisteminiam Python ar kitiems projektams.

```bash
# From the repository root
python -m venv .venv
```

Suaktyvinkite aplinką:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Atnaujinkite pip, kad išvengtumėte priklausomybių sprendimo problemų:

```bash
python -m pip install --upgrade pip
```

> **Patarimas:** Jei jau turite `.venv` iš ankstesnių laboratorinių užduočių, galite ją naudoti iš naujo. Prieš tęsdami įsitikinkite, kad ji suaktyvinta.

---

## Sąvoka: kompiliavimo procesas

Foundry Local reikia ONNX formato modelių su ONNX Runtime GenAI konfigūracija. Dauguma „Hugging Face“ atvirojo kodo modelių platinami kaip PyTorch arba „Safetensors“ svoriai, todėl juos reikia konvertuoti.

![Pasirinktinių modelių kompiliavimo procesas](../../../images/custom-model-pipeline.svg)

### Ką daro modelių kūrimo įrankis?

1. **Atsisiunčia** šaltinio modelį iš „Hugging Face“ (arba nuskaito jį iš vietinio kelio).
2. **Konvertuoja** PyTorch arba / „Safetensors“ svorius į ONNX formatą.
3. **Kvantizuoja** modelį, sumažindamas jo tikslumą (pavyzdžiui, iki int4) kad sumažintų atminties naudojimą ir padidintų našumą.
4. **Sukuria** ONNX Runtime GenAI konfigūraciją (`genai_config.json`), pokalbių šabloną (`chat_template.jinja`)ir visus tokenizatoriaus failus, kad Foundry Local galėtų įkelti ir pateikti modelį.

### ONNX Runtime GenAI Model Builder ir „Microsoft Olive“

Galite aptikti nuorodų į **„Microsoft Olive“** kaip alternatyvų modelių optimizavimo įrankį. Abu įrankiai gali sukurti ONNX modelius, tačiau jų paskirtis ir privalumų bei trūkumų pusiausvyra skiriasi:

| | **ONNX Runtime GenAI Model Builder** | **„Microsoft Olive“** |
|---|---|---|
| **Paketas** | `onnxruntime-genai` | `olive-ai` |
| **Pagrindinė paskirtis** | Generatyvinio DI modelių konvertavimas ir kvantizavimas ONNX Runtime GenAI išvadoms | Visapusiška modelių optimizavimo sistema, palaikanti daug pagrindinių sistemų ir aparatinės įrangos tikslų |
| **Naudojimo paprastumas** | Viena komanda — konvertavimas ir kvantizavimas vienu veiksmu | Darbo eiga pagrįstas įrankis — konfigūruojami kelių etapų procesai naudojant YAML/JSON |
| **Išvesties formatas** | ONNX Runtime GenAI formatas | Bendras ONNX, ONNX Runtime GenAI arba kiti formatai, priklausomai nuo darbo eigos |
| **Aparatinės įrangos tikslai** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN ir kiti |
| **Kvantizavimo parinktys** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, taip pat grafų optimizavimas ir sluoksnių derinimas |
| **Modelių aprėptis** | Generatyvinio DI modeliai (LLM, SLM) | Bet kuris į ONNX konvertuojamas modelis (vaizdai, NLP, garsas, multimodalumas) |
| **Tinka geriausiai** | Greitam vieno modelio kompiliavimui, kad būtų galima vykdyti išvadas vietoje | Gamybinėms darbo eigoms, kurioms reikia tiksliai valdyti optimizavimą |
| **Priklausomybių apimtis** | Vidutinė (PyTorch, Transformers, ONNX Runtime) | Didesnė (pridedama „Olive“ sistema ir pasirenkami kiekvienos darbo eigos priedai) |
| **Integravimas su Foundry Local** | Reikia suderinamų išteklių ir registracijos | Priklauso nuo pasirinktos instrukcijos ir išvesties formato |

> **Pastaba:** Model Builder išvestis ir aparatinės įrangos palaikymas skiriasi priklausomai nuo versijos ir modelio. Naujausiose [Foundry Local kompiliavimo instrukcijose](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) naudojama „Olive“; patikrinkite jas ir [„Olive“ dokumentaciją](https://microsoft.github.io/Olive/) kad rastumėte naujausią konvertavimo būdą. Kompiliavimo instrukcijose nurodyta instrukcijų saugykla tikrinimo metu buvo nepasiekiama.

> **Pastaba:** Šioje laboratorinėje užduotyje pateikta Qwen3 konversija ir vėlesnė registracija nebuvo iš naujo patikrintos nuo pradžios iki pabaigos naudojant dabartinius įrankius. Jei jos neveikia, vadovaukitės naujausiomis Foundry Local kompiliavimo instrukcijomis ir jose nurodyta palaikoma instrukcija.

---

## Laboratorinės užduotys

### 1 pratimas. Įdiekite ONNX Runtime GenAI Model Builder

Įdiekite ONNX Runtime GenAI paketą, kuriame yra modelių kūrimo įrankis:

```bash
pip install onnxruntime-genai
```

Patikrinkite įdiegimą ir įsitikinkite, kad modelių kūrimo įrankis pasiekiamas:

```bash
python -m onnxruntime_genai.models.builder --help
```

Turėtumėte matyti žinyną, kuriame išvardyti tokie parametrai kaip `-m` (modelio pavadinimas), `-o` (išvesties kelias), `-p` (tikslumas)ir `-e` (vykdymo teikėjas).

> **Pastaba:** Modelių kūrimo įrankis priklauso nuo PyTorch, Transformers, ONNX IR ir kitų paketų. Vien `onnxruntime-genai` paketo gali nepakakti šio įrankio priklausomybėms įdiegti. Jei vykdant žinyno komandą pranešama apie trūkstamą modulį, įdiekite reikiamas priklausomybes iš patvirtinto paketų šaltinio ir bandykite dar kartą.

Modelius atsisiųskite tik iš patikimų šaltinių ir patikrinkite jų licencijas. Kūrimo įrankio parinktis `hf_remote=true` leidžia vykdyti modelio pateiktą kodą; palikite ją išjungtą, nebent peržiūrėjote ir pasitikite tuo kodu. Žr. [kūrimo įrankio dokumentaciją](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### 2 pratimas. Sukompiliuokite Qwen3-0.6B CPU

Vykdykite šią komandą, kad atsisiųstumėte Qwen3-0.6B modelį iš „Hugging Face“ ir sukompiliuotumėte jį CPU išvadoms, taikydami int4 kvantizavimą:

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

#### Ką reiškia kiekvienas parametras

| Parametras | Paskirtis | Naudojama reikšmė |
|-----------|---------|------------|
| `-m` | „Hugging Face“ modelio ID arba vietinio katalogo kelias | `Qwen/Qwen3-0.6B` |
| `-o` | Katalogas, kuriame bus įrašytas sukompiliuotas ONNX modelis | `models/qwen3` |
| `-p` | Kompiliuojant taikomas kvantizavimo tikslumas | `int4` |
| `-e` | ONNX Runtime vykdymo teikėjas (tikslinė aparatinė įranga) | `cpu` |
| `--extra_options hf_token=false` | Praleidžiamas „Hugging Face“ autentifikavimas (tinka viešiesiems modeliams) | `hf_token=false` |

Kompiliavimo trukmė ir atminties naudojimas priklauso nuo aparatinės įrangos, modelio ir kūrimo įrankio versijos.

Kai komanda bus įvykdyta, turėtumėte matyti `models/qwen3` katalogą su sukompiliuoto modelio failais. Patikrinkite išvestį:

```bash
ls models/qwen3
```

Patikrinkite, ar yra `genai_config.json`, ONNX modelio išteklių ir tokenizatoriaus konfigūracija. Pavadinimai ir papildomi failai gali skirtis priklausomai nuo modelio ir kūrimo įrankio versijos.

---

### 3 pratimas. Kompiliavimas GPU (Pasirenkama)

Jei turite NVIDIA GPU su CUDA palaikymu, galite sukompiliuoti GPU optimizuotą variantą, kad išvados būtų vykdomos greičiau:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Pastaba:** GPU kompiliavimui reikia `onnxruntime-gpu` ir veikiančio CUDA diegimo. Jei jų nėra, modelių kūrimo įrankis pateiks klaidą. Šį pratimą galite praleisti ir tęsti su CPU variantu.

#### Kompiliavimo pagal aparatinę įrangą nuoroda

| Tikslas | Vykdymo teikėjas (`-e`) | Rekomenduojamas tikslumas (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` arba `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` arba `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Tikslumo kompromisai

| Tikslumas | Dydis | Apsvarstymai |
|-----------|------|----------------|
| `fp32` | Didesnis | Pradinė reikšmė; palyginkite savo aparatinėje įrangoje |
| `fp16` | Mažesnis nei fp32 | Dažnai tinka palaikomai GPU įrangai |
| `int8` | Mažesni svoriai | Įvertinkite savo modelio kokybę ir spartą |
| `int4` | Mažesni svoriai | Įvertinkite savo modelio kokybę ir spartą |

Kvantizavimas skirtingai veikia modelių ir įrenginių kokybę bei našumą. Išbandykite jūsų modelio ir vykdymo teikėjo palaikomas parinktis.

Palaikomoms CUDA konfigūracijoms kūrimo įrankis taip pat pateikia `--extra_options use_cuda_bf16=true` BF16 įvesties ir išvesties tipams. Modelių ir versijų apribojimus rasite [kūrimo įrankio nuorodoje](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) ; BF16 nėra universalus pirmiau pateiktų `-p` reikšmių pakaitalas.

---

### 4 pratimas. Peržiūrėkite modelio konfigūraciją

Sukompiliuotame kataloge turėtų būti `genai_config.json` bei modelio tokenizatoriaus ir pokalbių šablono failai. Tikslūs failai ir šablono formatas priklauso nuo modelio ir konvertavimo įrankio. Jei išvestis skiriasi, patikrinkite [naujausias kompiliavimo instrukcijas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) .

#### 1 veiksmas. Peržiūrėkite sukompiliuotą išvestį

Išvardykite sukompiliuoto modelio katalogo turinį:

```bash
ls models/qwen3
```

Patikrinkite, ar yra sugeneruotų ONNX išteklių, `genai_config.json`ir tokenizatoriaus failų. Atskiro pokalbių šablono failo gali nebūti.

#### 2 veiksmas. Sukurkite metaduomenis SDK podėlio aptikimui

Naujausiose kompiliavimo instrukcijose naudojamas `inference_model.json` failas, kuriuo sukompiliuotam modeliui suteikiamas pavadinimas SDK podėlio aptikimui. Sukurkite Python scenarijų, pavadintą `generate_model_metadata.py` **saugyklos šakniniame kataloge**:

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

Vykdykite scenarijų iš saugyklos šakninio katalogo:

```bash
python generate_model_metadata.py
```

Elementas `Name` nurodo sukompiliuotą modelį SDK podėlio pavyzdyje. 6 pratime registruojant CLI taip pat naudojamas šis unikalus pavadinimas, kad modelis nebūtų painiojamas su katalogo `qwen3-0.6b` modeliu.

#### 3 veiksmas. Patikrinkite konfigūraciją

Atidarykite `models/qwen3/inference_model.json` ir patvirtinkite, kad joje yra `Name` laukas. Modelio tokenizatorius ir pokalbių šablono failai nuo šių metaduomenų atskirti.

---

### 5 pratimas. Patikrinkite modelio katalogo struktūrą

Modelių kūrimo įrankis visus sukompiliuotus failus įrašo tiesiai į jūsų nurodytą išvesties katalogą. Patikrinkite, ar galutinė struktūra atrodo tinkamai:

```bash
ls models/qwen3
```

Kataloge gali būti tokių failų; jų pavadinimai ir papildomi ištekliai priklauso nuo kūrimo įrankio ir modelio:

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

CLI reikia suderinamo katalogo, kuriame yra `genai_config.json` ir modelio išteklių.

---

### 6 pratimas. Užregistruokite modelį CLI

Užregistruokite sukompiliuotą aplanką naudodami atskirą modelio ID. Registracija nurodo esamus failus, bet jų nekopijuoja į podėlį:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Peržiūrėkite užregistruotą modelį:

```bash
foundry model info qwen3-workshop:1
```

Kol naudojama registracija, sukompiliuotą katalogą laikykite vietoje. `foundry cache cd` pakeičia podėlio katalogą, bet neužregistruoja modelio.

---

### 7 pratimas. Paleiskite pasirinktinį modelį naudodami CLI

Pradėkite interaktyvų pokalbio seansą naudodami užregistruoto modelio ID:

```bash
foundry run qwen3-workshop:1 --verbose
```

Ši `--verbose` vėliavėlė rodo papildomą diagnostinę informaciją, kuri naudinga pirmą kartą išbandant pasirinktinį modelį. Jei modelis įkeliamas sėkmingai, matysite interaktyvią eilutę. Išbandykite kelias žinutes:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Įveskite `exit` arba paspauskite `Ctrl+C` ir užbaikite seansą.

> **Trikčių šalinimas:** Jei modelio nepavyksta įkelti, patikrinkite toliau nurodytus dalykus:
> - `genai_config.json` failą sugeneravo modelio kūrimo įrankis.
> - Sukompiliuotas aplankas vis dar yra kelyje, kuris perduotas `foundry model register`.
> - ONNX modelio failai yra tinkamame kataloge.
> - Turite pakankamai laisvos RAM modeliui, vykdymo aplinkai ir pasirinktam vykdymo teikėjui.
> - Jei modelis pateikia `<think>...</think>` žymas, informacijos apie palaikomus mąstymo nustatymus ieškokite konkretaus modelio dokumentacijoje ir pokalbio šablone.

---

### 8 užduotis: užklauskite pasirinktinį modelį per REST API

Jei išėjote iš interaktyvaus seanso atlikdami 7 užduotį, modelis gali būti nebeįkeltas. Pirmiausia paleiskite Foundry Local tarnybą ir įkelkite modelį:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Patikrinkite, kuriame prievade veikia tarnyba:

```bash
foundry server status
```

Tada išsiųskite užklausą (pakeiskite `5273` tikruoju prievadu, jei jis skiriasi):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Pastaba „Windows“ naudotojams:** Pirmiau pateiktoje komandoje `curl` naudojama „bash“ sintaksė. „Windows“ sistemoje vietoj jos naudokite toliau pateiktą „PowerShell“ `Invoke-RestMethod` komandą.

**„PowerShell“:**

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

### 9 užduotis: naudokite pasirinktinį modelį su OpenAI SDK

Galite prisijungti prie pasirinktinio modelio naudodami lygiai tokį patį OpenAI SDK kodą, kokį naudojote su įtaisytaisiais modeliais (žr. [3 dalį](part3-sdk-and-apis.md)). Skiriasi tik modelio pavadinimas.

Kiekviename pavyzdyje pakeiskite `5273` prievadu, kurį nurodė `foundry server status` 8 užduotyje. Kol siunčiate užklausą, palikite tarnybą veikti, o užregistruotą modelį – įkeltą.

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

> **Svarbiausia:** Suderinami užregistruoti modeliai naudoja tą pačią vietinę API. Atskiri modeliai gali palaikyti skirtingas funkcijas ir užklausų parametrus.

---

### 10 užduotis: išbandykite pasirinktinį modelį su Foundry Local SDK

CLI registravimas ir SDK valdoma modelių saugykla yra atskiri būdai rasti pasirinktinį modelį. Norėdami išbandyti SDK valdomą išvadų generavimą, naudokite Python, JavaScript arba C# pavyzdžius, pateiktus [dabartiniame kompiliavimo vadove](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Nustatykite SDK modelių talpyklos katalogą į sukompiliuoto modelio katalogo **pirminį** katalogą, pasirinkite modelį `qwen3-workshop:1` iš talpykloje esančių modelių ir baigę darbą jį iškelkite. Vadovo pavyzdžiuose naudojamas kitas modelio pavadinimas ir kelias, todėl pritaikykite juos šiai užduočiai. SDK talpyklos aptikimas ir Qwen3 konvertavimas šioje praktinėje pamokoje nebuvo iš naujo patikrinti nuo pradžios iki galo.

---

## Kompiliuojamo modelio pasirinkimas

Šioje praktinėje užduotyje kaip pavyzdys naudojamas Qwen3-0.6B, nes jis nedidelis, greitai kompiliuojamas ir laisvai prieinamas pagal Apache 2.0 licenciją. Tačiau galite kompiliuoti ir daugelį kitų modelių. Štai keletas pasiūlymų:

| Modelis | Hugging Face ID | Parametrų skaičius | Licencija | Pastabos |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Labai mažas, greitai kompiliuojamas, tinkamas bandymams |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Geresnė kokybė, vis dar greitai kompiliuojamas |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Aukšta kokybė, reikia daugiau RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Norint naudoti, reikia sutikti su licencija Hugging Face svetainėje |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Aukšta kokybė, didesnis atsisiuntimas ir ilgesnis kompiliavimas |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Jau yra Foundry Local kataloge (naudinga palyginimui) |

> **Primename apie licenciją:** Prieš naudodami modelį, visada patikrinkite jo licenciją Hugging Face svetainėje. Kai kuriems modeliams (pavyzdžiui, Llama) reikia sutikti su licencijos sutartimi ir prisijungti prie `huggingface-cli login` prieš juos atsisiunčiant.

---

## Sąvokos: kada naudoti pasirinktinius modelius

| Scenarijus | Kodėl verta kompiliuoti patiems? |
|----------|----------------------|
| **Reikalingo modelio nėra kataloge** | Foundry Local katalogas yra kuruojamas. Jei norimo modelio sąraše nėra, sukompiliuokite jį patys. |
| **Tiksliai suderinti modeliai** | Jei tiksliai suderinote modelį su konkrečios srities duomenimis, turite patys sukompiliuoti jo svorius. |
| **Konkretūs kvantavimo reikalavimai** | Galbūt norėsite naudoti tikslumą arba kvantavimo strategiją, kuri skiriasi nuo numatytosios katalogo parinkties. |
| **Naujesnės modelių versijos** | Hugging Face paskelbus naują modelį, jo dar gali nebūti Foundry Local kataloge. Sukompiliavę jį patys, galėsite iškart juo naudotis. |
| **Tyrimai ir eksperimentavimas** | Prieš pasirinkdami modelį gamybai, išbandykite skirtingas modelių architektūras, dydžius ar konfigūracijas vietoje. |

---

## Santrauka

Šioje praktinėje užduotyje išmokote:

| Veiksmas | Ką atlikote |
|------|-------------|
| 1 | Įdiegėte ONNX Runtime GenAI modelio kūrimo įrankį |
| 2 | Sukompiliavote `Qwen/Qwen3-0.6B` iš Hugging Face į optimizuotą ONNX modelį |
| 3 | Sukūrėte modelio metaduomenis SDK talpyklai aptikti |
| 4 | Užregistravote sukompiliuotą modelį per CLI |
| 5 | CLI aplinkoje vykdėte interaktyvų pokalbį su pasirinktiniu modeliu |
| 6 | Užklausėte modelį per su OpenAI suderinamą REST API |
| 7 | Prisijungėte naudodami Python, JavaScript ir C# su OpenAI SDK |
| 8 | Išnagrinėjote dabartinius pasirinktinių modelių SDK pavyzdžius |

Suderinamiems modeliams reikia palaikomos architektūros, ONNX Runtime GenAI išteklių ir tinkamos konfigūracijos. Su OpenAI suderinama API leidžia klientams naudoti užregistruotą modelį per vietinę tarnybą.

---

## Svarbiausios išvados

| Sąvoka | Išsamiau |
|---------|--------|
| ONNX Runtime GenAI modelio kūrimo įrankis | Vienos komandos vykdymu konvertuoja Hugging Face modelius į ONNX formatą ir juos kvantuoja |
| ONNX formatas | Foundry Local reikia ONNX modelių su ONNX Runtime GenAI konfigūracija |
| Pokalbių šablonai | Modelio žetonizatorius ir šablonas apibrėžia, kaip formatuoti raginimus |
| Aparatinės įrangos tikslai | Kompiliuokite CPU, NVIDIA GPU (CUDA)„DirectML“ („Windows“ GPU)arba WebGPU, atsižvelgdami į turimą aparatinę įrangą |
| Kvantavimas | Mažesnis tikslumas (int4) sumažina dydį ir padidina greitį, tačiau gali šiek tiek sumažėti tikslumas; fp16 išlaiko aukštą kokybę GPU įrenginiuose |
| API suderinamumas | Pasirinktiniai modeliai naudoja tą pačią su OpenAI suderinamą API kaip ir įtaisytieji modeliai |
| Foundry Local SDK | Sukonfigūruokite SDK talpyklą arba vietinį katalogą, kad būtų galima aptikti pasirinktinį modelį |

---

## Papildoma informacija

| Išteklius | Nuoroda |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local pasirinktinių modelių vadovas | [Modelių kompiliavimas platformai Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 modelių šeima | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive dokumentacija | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Tolesni veiksmai

Pereikite prie [11 dalies: įrankių iškvietimas naudojant vietinius modelius](part11-tool-calling.md) ir sužinokite, kaip įgalinti vietinius modelius iškviesti išorines funkcijas.

[← 9 dalis: balso transkribavimas naudojant Whisper](part9-whisper-voice-transcription.md) | [11 dalis: įrankių iškvietimas →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->