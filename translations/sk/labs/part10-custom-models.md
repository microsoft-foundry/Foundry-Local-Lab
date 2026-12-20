![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Časť 10: Používanie vlastných modelov alebo modelov z Hugging Face s Foundry Local

> **Cieľ:** Preskúmať, ako skompilovať kompatibilný model z Hugging Face do formátu ONNX, zaregistrovať ho v Foundry Local a používať CLI a API kompatibilné s OpenAI.

## Prehľad

Foundry Local sa dodáva s katalógom predkompilovaných modelov, no nemusíte sa obmedzovať na tento zoznam. Niektoré jazykové modely dostupné na [Hugging Face](https://huggingface.co/) alebo uložené lokálne vo formáte PyTorch / Safetensors možno previesť na kompatibilný model ONNX Runtime GenAI. Podpora závisí od architektúry modelu, nástrojov na konverziu a cieľového hardvéru.

Nasledujúce cvičenia skúmajú **ONNX Runtime GenAI Model Builder**. Microsoft dokumentuje aj [nástroj Olive na kompiláciu modelov](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) a odporúča skontrolovať aktuálne recepty pre konkrétne modely. Príkazy na konverziu a podporované architektúry sa môžu medzi vydaniami meniť.

Toto laboratórne cvičenie používa **Qwen/Qwen3-0.6B** z Hugging Face ako príklad. Príklad vyžaduje stiahnutie modelu a nebol opätovne overený pri každom aktuálnom vydaní nástroja Model Builder. Ak konverzia zlyhá, pred pokračovaním si pozrite aktuálnu [príručku ku kompilácii pre Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) a recept pre daný model.

---

## Ciele vzdelávania

Na konci tohto laboratórneho cvičenia budete vedieť:

- Vysvetliť, prečo je kompilácia vlastných modelov užitočná a kedy ju môžete potrebovať
- Nainštalovať nástroj ONNX Runtime GenAI Model Builder
- Skompilovať model z Hugging Face do optimalizovaného formátu ONNX jediným príkazom
- Porozumieť kľúčovým parametrom kompilácie (poskytovateľ vykonávania, presnosť)
- Vytvoriť metadáta modelu na jeho vyhľadávanie vo vyrovnávacej pamäti SDK
- Zaregistrovať kompatibilný skompilovaný model pomocou CLI Foundry Local
- Spustiť inferenciu s vlastným modelom pomocou CLI, rozhrania REST API a súpravy OpenAI SDK

---

## Požiadavky

| Požiadavka | Podrobnosti |
|-------------|---------|
| **CLI Foundry Local** | Nainštalované a v počítači `PATH` ([Časť 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Rozsah verzií Pythonu podporovaný týmto workshopom; nástroj Builder má aj vlastné požiadavky na verziu |
| **pip** | Správca balíkov Pythonu |
| **Miesto na disku** | Aspoň 5 GB voľného miesta pre zdrojové a skompilované súbory modelu |
| **Konto Hugging Face** | Pri niektorých modeloch musíte pred stiahnutím súhlasiť s licenciou. Qwen3-0.6B používa licenciu Apache 2.0 a je voľne dostupný. |

---

## Nastavenie prostredia

Kompilácia modelov vyžaduje niekoľko veľkých balíkov Pythonu (PyTorch, ONNX Runtime GenAI, Transformers). Vytvorte vyhradené virtuálne prostredie, aby tieto balíky neovplyvňovali systémový Python ani iné projekty.

```bash
# From the repository root
python -m venv .venv
```

Aktivujte prostredie:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Aktualizujte pip, aby ste predišli problémom s riešením závislostí:

```bash
python -m pip install --upgrade pip
```

> **Tip:** Ak už máte prostredie `.venv` z predchádzajúcich laboratórnych cvičení, môžete ho znova použiť. Pred pokračovaním sa uistite, že je aktivované.

---

## Koncept: proces kompilácie

Foundry Local vyžaduje modely vo formáte ONNX s konfiguráciou ONNX Runtime GenAI. Väčšina modelov s otvoreným zdrojovým kódom na Hugging Face sa distribuuje ako váhy PyTorch alebo Safetensors, preto je potrebný krok konverzie.

![Proces kompilácie vlastného modelu](../../../images/custom-model-pipeline.svg)

### Čo robí nástroj Model Builder?

1. **Stiahne** zdrojový model z Hugging Face (alebo ho načíta z lokálnej cesty).
2. **Prevedie** váhy PyTorch / alebo Safetensors do formátu ONNX.
3. **Kvantizuje** model na nižšiu presnosť (napríklad int4) čím zníži spotrebu pamäte a zvýši priepustnosť.
4. **Vytvorí** konfiguráciu ONNX Runtime GenAI (`genai_config.json`), šablónu chatu (`chat_template.jinja`)a všetky súbory tokenizéra, aby Foundry Local mohol model načítať a poskytovať.

### ONNX Runtime GenAI Model Builder a Microsoft Olive

Môžete naraziť na zmienky o nástroji **Microsoft Olive** ako o alternatívnom nástroji na optimalizáciu modelov. Oba nástroje dokážu vytvárať modely ONNX, slúžia však na rôzne účely a majú odlišné kompromisy:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Balík** | `onnxruntime-genai` | `olive-ai` |
| **Hlavný účel** | Konverzia a kvantizácia generatívnych modelov AI na inferenciu pomocou ONNX Runtime GenAI | Komplexná platforma na optimalizáciu modelov podporujúca mnoho back-endov a cieľových hardvérových platforiem |
| **Jednoduchosť používania** | Jediný príkaz – konverzia a kvantizácia v jednom kroku | Pracovný postup – konfigurovateľné viacfázové kanály pomocou YAML/JSON |
| **Výstupný formát** | Formát ONNX Runtime GenAI | Všeobecný ONNX, ONNX Runtime GenAI alebo iné formáty podľa pracovného postupu |
| **Cieľové hardvérové platformy** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN a ďalšie |
| **Možnosti kvantizácie** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, ako aj optimalizácie grafu a ladenie po vrstvách |
| **Rozsah modelov** | Generatívne modely AI (LLM, SLM) | Ľubovoľný model konvertovateľný do ONNX (počítačové videnie, NLP, zvuk, multimodálne modely) |
| **Najvhodnejšie použitie** | Rýchla kompilácia jedného modelu na lokálnu inferenciu | Produkčné kanály vyžadujúce podrobnú kontrolu optimalizácie |
| **Rozsah závislostí** | Stredný (PyTorch, Transformers, ONNX Runtime) | Väčší (pridáva platformu Olive a voliteľné doplnky podľa pracovného postupu) |
| **Integrácia s Foundry Local** | Vyžaduje kompatibilné súbory a registráciu | Závisí od zvoleného receptu a výstupného formátu |

> **Poznámka:** Výstup nástroja Model Builder a podpora hardvéru sa líšia podľa verzie a modelu. Aktuálna [príručka ku kompilácii pre Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) používa nástroj Olive; pozrite si ju a [dokumentáciu k Olive](https://microsoft.github.io/Olive/) pre aktuálny postup konverzie. Repozitár receptov prepojený v príručke ku kompilácii nebol v čase kontroly dostupný.

> **Poznámka:** Konverzia Qwen3 a následná registrácia v tomto laboratórnom cvičení neboli opätovne overené od začiatku do konca s aktuálnymi nástrojmi. Ak zlyhajú, použite aktuálnu príručku ku kompilácii pre Foundry Local a podporovaný recept.

---

## Laboratórne cvičenia

### Cvičenie 1: Inštalácia nástroja ONNX Runtime GenAI Model Builder

Nainštalujte balík ONNX Runtime GenAI, ktorý obsahuje nástroj Model Builder:

```bash
pip install onnxruntime-genai
```

Overte inštaláciu kontrolou, či je nástroj Model Builder dostupný:

```bash
python -m onnxruntime_genai.models.builder --help
```

Mali by ste vidieť výstup pomocníka so zoznamom parametrov, ako sú `-m` (názov modelu), `-o` (výstupná cesta), `-p` (presnosť)a `-e` (poskytovateľ vykonávania).

> **Poznámka:** Nástroj Model Builder závisí od PyTorch, Transformers, ONNX IR a ďalších balíkov. Samotný balík `onnxruntime-genai` nemusí nainštalovať tieto závislosti nástroja Builder. Ak príkaz pomocníka oznámi chýbajúci modul, nainštalujte požadované závislosti z dôveryhodného zdroja balíkov a skúste to znova.

Modely sťahujte iba zo zdrojov, ktorým dôverujete, a skontrolujte ich licencie. Možnosť `hf_remote=true` nástroja Builder umožňuje spustenie kódu dodaného s modelom; nechajte ju vypnutú, pokiaľ ste tento kód nepreskúmali a nedôverujete mu. Pozrite si [dokumentáciu nástroja Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Cvičenie 2: Kompilácia Qwen3-0.6B pre CPU

Spustením nasledujúceho príkazu stiahnite model Qwen3-0.6B z Hugging Face a skompilujte ho na inferenciu cez CPU s kvantizáciou int4:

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

#### Účel jednotlivých parametrov

| Parameter | Účel | Použitá hodnota |
|-----------|---------|------------|
| `-m` | ID modelu na Hugging Face alebo cesta k lokálnemu adresáru | `Qwen/Qwen3-0.6B` |
| `-o` | Adresár, do ktorého sa uloží skompilovaný model ONNX | `models/qwen3` |
| `-p` | Presnosť kvantizácie použitá počas kompilácie | `int4` |
| `-e` | Poskytovateľ vykonávania ONNX Runtime (cieľový hardvér) | `cpu` |
| `--extra_options hf_token=false` | Preskočí overenie totožnosti na Hugging Face (vhodné pre verejné modely) | `hf_token=false` |

Čas kompilácie a spotreba pamäte závisia od hardvéru, modelu a verzie nástroja Builder.

Po dokončení príkazu by ste mali vidieť adresár `models/qwen3` obsahujúci súbory skompilovaného modelu. Overte výstup:

```bash
ls models/qwen3
```

Skontrolujte, či obsahuje `genai_config.json`, súbory modelu ONNX a konfiguráciu tokenizéra. Názvy a podporné súbory sa môžu líšiť podľa modelu a verzie nástroja Builder.

---

### Cvičenie 3: Kompilácia pre GPU (Voliteľné)

Ak máte grafický procesor NVIDIA s podporou CUDA, môžete skompilovať variant optimalizovaný pre GPU, ktorý umožní rýchlejšiu inferenciu:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Poznámka:** Kompilácia pre GPU vyžaduje `onnxruntime-gpu` a funkčnú inštaláciu CUDA. Ak tieto požiadavky nie sú splnené, nástroj Model Builder zobrazí chybu. Toto cvičenie môžete preskočiť a pokračovať s variantom pre CPU.

#### Prehľad kompilácie pre konkrétny hardvér

| Cieľ | Poskytovateľ vykonávania (`-e`) | Odporúčaná presnosť (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU NVIDIA | `cuda` | `fp16` alebo `int4` |
| DirectML (GPU Windows) | `dml` | `fp16` alebo `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Kompromisy pri výbere presnosti

| Presnosť | Veľkosť | Poznámky |
|-----------|------|----------------|
| `fp32` | Väčší | Východisková hodnota; porovnajte ju na svojom hardvéri |
| `fp16` | Menší než fp32 | Často vhodné pre podporovaný hardvér GPU |
| `int8` | Menšia veľkosť váh | Zmerajte kvalitu a rýchlosť pre svoj model |
| `int4` | Menšia veľkosť váh | Zmerajte kvalitu a rýchlosť pre svoj model |

Kvantizácia môže mať na kvalitu a výkon rôzny vplyv v závislosti od modelu a zariadenia. Porovnajte možnosti podporované vaším modelom a poskytovateľom vykonávania.

Pre podporované konfigurácie CUDA nástroj Builder sprístupňuje aj možnosť `--extra_options use_cuda_bf16=true` pre vstupné a výstupné typy BF16. Skontrolujte [referenčnú príručku nástroja Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) kvôli obmedzeniam modelu a verzie; BF16 nie je univerzálnou náhradou za hodnoty `-p` uvedené vyššie.

---

### Cvičenie 4: Kontrola konfigurácie modelu

Skompilovaný adresár by mal obsahovať `genai_config.json` a súbory tokenizéra a šablóny chatu daného modelu. Presné súbory a formát šablóny závisia od modelu a nástroja na konverziu. Ak sa výstup líši, pozrite si [aktuálnu príručku ku kompilácii](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) .

#### Krok 1: Kontrola skompilovaného výstupu

Vypíšte obsah adresára skompilovaného modelu:

```bash
ls models/qwen3
```

Skontrolujte vygenerované súbory ONNX, `genai_config.json`a súbory tokenizéra. Samostatný súbor šablóny chatu nemusí byť prítomný.

#### Krok 2: Vytvorenie metadát na vyhľadávanie vo vyrovnávacej pamäti SDK

Aktuálna príručka ku kompilácii používa súbor `inference_model.json` na pomenovanie skompilovaného modelu pri vyhľadávaní vo vyrovnávacej pamäti SDK. Vytvorte skript Python s názvom `generate_model_metadata.py` **v koreňovom adresári repozitára**:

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

Spustite skript z koreňového adresára repozitára:

```bash
python generate_model_metadata.py
```

Hodnota `Name` identifikuje skompilovaný model v príklade vyrovnávacej pamäte SDK. Pri registrácii pomocou CLI v cvičení 6 sa používa aj tento jedinečný názov, aby sa model nezamieňal s modelom `qwen3-0.6b` z katalógu.

#### Krok 3: Overenie konfigurácie

Otvorte `models/qwen3/inference_model.json` a potvrďte, že obsahuje pole `Name` . Súbory tokenizéra a šablóny chatu modelu sú oddelené od týchto metadát.

---

### Cvičenie 5: Overenie štruktúry adresára modelu

Nástroj Model Builder umiestni všetky skompilované súbory priamo do zadaného výstupného adresára. Overte, či má výsledná štruktúra správnu podobu:

```bash
ls models/qwen3
```

Adresár môže obsahovať napríklad tieto súbory; názvy a podporné súbory závisia od nástroja Builder a modelu:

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

CLI vyžaduje kompatibilný adresár obsahujúci `genai_config.json` a jeho súbory modelu.

---

### Cvičenie 6: Registrácia modelu pomocou CLI

Zaregistrujte skompilovaný priečinok pod odlišným ID modelu. Registrácia odkazuje na existujúce súbory; nekopíruje ich do vyrovnávacej pamäte:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Skontrolujte zaregistrovaný model:

```bash
foundry model info qwen3-workshop:1
```

Počas používania registrácie ponechajte skompilovaný adresár na mieste. `foundry cache cd` mení adresár vyrovnávacej pamäte; neregistruje model.

---

### Cvičenie 7: Spustenie vlastného modelu pomocou CLI

Začnite interaktívnu chatovaciu reláciu s ID modelu, ktorý ste zaregistrovali:

```bash
foundry run qwen3-workshop:1 --verbose
```

Príznak `--verbose` zobrazuje ďalšie diagnostické informácie, ktoré sú užitočné pri prvom testovaní vlastného modelu. Ak sa model úspešne načíta, zobrazí sa interaktívna výzva. Vyskúšajte niekoľko správ:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Napíšte `exit` alebo stlačením `Ctrl+C` ukončite reláciu.

> **Riešenie problémov:** Ak sa model nepodarí načítať, skontrolujte nasledujúce:
> - Súbor `genai_config.json` vygeneroval nástroj na tvorbu modelov.
> - Priečinok so skompilovaným modelom sa stále nachádza na ceste zadanej v `foundry model register`.
> - Súbory modelu ONNX sa nachádzajú v správnom adresári.
> - Máte k dispozícii dostatok pamäte RAM pre model, runtime a vybraného poskytovateľa vykonávania.
> - Ak model generuje značky `<think>...</think>` , skontrolujte dokumentáciu pre daný model a šablónu chatu, kde nájdete podporované nastavenia uvažovania.

---

### Cvičenie 8: Dotazovanie vlastného modelu prostredníctvom rozhrania REST API

Ak ste v cvičení 7 ukončili interaktívnu reláciu, model už nemusí byť načítaný. Najprv spustite službu Foundry Local a načítajte model:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Skontrolujte, na ktorom porte služba beží:

```bash
foundry server status
```

Potom odošlite požiadavku (nahraďte `5273` skutočným portom, ak sa líši):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Poznámka pre Windows:** Príkaz `curl` uvedený vyššie používa syntax bash. V systéme Windows namiesto neho použite nasledujúci príkazový prvok PowerShell `Invoke-RestMethod` .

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

### Cvičenie 9: Použitie vlastného modelu so súpravou OpenAI SDK

K vlastnému modelu sa môžete pripojiť pomocou presne rovnakého kódu OpenAI SDK, aký ste použili pri vstavaných modeloch (pozrite si [časť 3](part3-sdk-and-apis.md)). Jediným rozdielom je názov modelu.

V každom príklade nahraďte `5273` portom uvedeným v `foundry server status` v cvičení 8. Počas odosielania požiadavky nechajte službu spustenú a zaregistrovaný model načítaný.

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

> **Dôležité:** Kompatibilné zaregistrované modely používajú rovnaké lokálne API. Jednotlivé modely môžu podporovať rôzne funkcie a parametre požiadaviek.

---

### Cvičenie 10: Testovanie vlastného modelu pomocou Foundry Local SDK

Registrácia cez CLI a katalóg modelov spravovaný súpravou SDK predstavujú dva samostatné spôsoby vyhľadania vlastného modelu. Ak chcete preskúmať inferenciu spravovanú súpravou SDK, použite príklady pre Python, JavaScript alebo C# uvedené v [aktuálnej príručke ku kompilácii](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Nastavte adresár vyrovnávacej pamäte modelov súpravy SDK na **nadriadený adresár** adresára skompilovaného modelu, vyberte `qwen3-workshop:1` z modelov vo vyrovnávacej pamäti a po použití ho uvoľnite. Príklady v príručke používajú iný názov a cestu modelu, preto ich v tomto cvičení prispôsobte. Vyhľadávanie vo vyrovnávacej pamäti SDK a konverzia Qwen3 neboli pre tento workshop opätovne overené od začiatku do konca.

---

## Výber modelu na kompiláciu

Model Qwen3-0.6B sa v tomto laboratórnom cvičení používa ako referenčný príklad, pretože je malý, rýchlo sa kompiluje a je voľne dostupný na základe licencie Apache 2.0. Môžete však skompilovať aj mnoho ďalších modelov. Tu je niekoľko návrhov:

| Model | ID na Hugging Face | Počet parametrov | Licencia | Poznámky |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Veľmi malý, rýchla kompilácia, vhodný na testovanie |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Lepšia kvalita, stále rýchla kompilácia |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Vysoká kvalita, vyžaduje viac pamäte RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Na Hugging Face je potrebné prijať licenciu |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Vysoká kvalita, väčšie sťahovanie a dlhšia kompilácia |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Už je v katalógu Foundry Local (užitočný na porovnanie) |

> **Pripomenutie licencie:** Pred použitím vždy skontrolujte licenciu modelu na Hugging Face. Pri niektorých modeloch (napríklad Llama) musíte prijať licenčnú zmluvu a overiť sa pomocou `huggingface-cli login` pred stiahnutím.

---

## Pojmy: Kedy používať vlastné modely

| Scenár | Prečo kompilovať vlastný model? |
|----------|----------------------|
| **Model, ktorý potrebujete, nie je v katalógu** | Katalóg Foundry Local je zostavený kurátorsky. Ak v ňom požadovaný model nie je uvedený, skompilujte si ho sami. |
| **Doladené modely** | Ak ste model doladili na údajoch špecifických pre danú doménu, musíte si skompilovať vlastné váhy. |
| **Špecifické požiadavky na kvantizáciu** | Možno budete chcieť použiť presnosť alebo stratégiu kvantizácie, ktorá sa líši od predvoleného nastavenia katalógu. |
| **Novšie vydania modelov** | Keď je na Hugging Face vydaný nový model, ešte nemusí byť v katalógu Foundry Local. Ak si ho skompilujete sami, získate k nemu okamžitý prístup. |
| **Výskum a experimentovanie** | Lokálne skúšanie rôznych architektúr, veľkostí alebo konfigurácií modelov pred rozhodnutím o ich nasadení do produkcie. |

---

## Zhrnutie

V tomto laboratórnom cvičení ste sa naučili:

| Krok | Čo ste urobili |
|------|-------------|
| 1 | Nainštalovali nástroj ONNX Runtime GenAI na tvorbu modelov |
| 2 | Skompilovali `Qwen/Qwen3-0.6B` z Hugging Face do optimalizovaného modelu ONNX |
| 3 | Vytvorili metadáta modelu na jeho vyhľadávanie vo vyrovnávacej pamäti SDK |
| 4 | Zaregistrovali skompilovaný model pomocou CLI |
| 5 | Spustili interaktívny chat s vlastným modelom prostredníctvom CLI |
| 6 | Odoslali dotaz modelu prostredníctvom rozhrania REST API kompatibilného s OpenAI |
| 7 | Pripojili sa z prostredí Python, JavaScript a C# pomocou súpravy OpenAI SDK |
| 8 | Preskúmali aktuálne príklady vlastných modelov v súprave SDK |

Kompatibilné modely vyžadujú podporovanú architektúru, podklady ONNX Runtime GenAI a vhodnú konfiguráciu. Rozhranie API kompatibilné s OpenAI umožňuje klientom používať zaregistrovaný model prostredníctvom lokálnej služby.

---

## Kľúčové poznatky

| Pojem | Podrobnosti |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Konvertuje modely Hugging Face do formátu ONNX a v rámci jedného príkazu ich kvantizuje |
| Formát ONNX | Foundry Local vyžaduje modely ONNX s konfiguráciou ONNX Runtime GenAI |
| Šablóny chatu | Tokenizátor modelu a jeho šablóna určujú, ako formátovať výzvy |
| Hardvérové ciele | Kompilujte pre procesor CPU, grafický procesor NVIDIA (CUDA), DirectML (grafický procesor Windows)alebo WebGPU podľa vášho hardvéru |
| Kvantizácia | Nižšia presnosť (int4) znižuje veľkosť a zvyšuje rýchlosť za cenu určitej straty presnosti; fp16 zachováva vysokú kvalitu na grafických procesoroch |
| Kompatibilita API | Vlastné modely používajú rovnaké rozhranie API kompatibilné s OpenAI ako vstavané modely |
| Foundry Local SDK | Nakonfigurujte vyrovnávaciu pamäť SDK alebo lokálny katalóg, aby ste mohli vyhľadať vlastný model |

---

## Ďalšie čítanie

| Zdroj | Odkaz |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Príručka k vlastným modelom Foundry Local | [Kompilácia modelov pre Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Rodina modelov Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Dokumentácia Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Ďalšie kroky

Pokračujte na [časť 11: Volanie nástrojov pomocou lokálnych modelov](part11-tool-calling.md) a zistite, ako umožniť lokálnym modelom volať externé funkcie.

[← Časť 9: Prepis hlasu pomocou Whisper](part9-whisper-voice-transcription.md) | [Časť 11: Volanie nástrojov →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->