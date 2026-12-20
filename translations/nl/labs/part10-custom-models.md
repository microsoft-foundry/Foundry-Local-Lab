![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Deel 10: aangepaste of Hugging Face-modellen gebruiken met Foundry Local

> **Doel:** Ontdek hoe je een compatibel Hugging Face-model naar ONNX-indeling compileert, registreert bij Foundry Local en gebruikt met de CLI en een OpenAI-compatibele API.

## Overzicht

Foundry Local wordt geleverd met een catalogus van vooraf gecompileerde modellen, maar je bent niet beperkt tot die lijst. Sommige taalmodellen die beschikbaar zijn op [Hugging Face](https://huggingface.co/) of lokaal zijn opgeslagen in PyTorch / Safetensors-indeling kunnen worden geconverteerd naar een compatibel ONNX Runtime GenAI-model. Ondersteuning is afhankelijk van de modelarchitectuur, conversietools en doelhardware.

In de onderstaande oefeningen verkennen we de **ONNX Runtime GenAI Model Builder**. Microsoft documenteert ook [Olive voor het compileren van modellen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) en raadt aan de actuele modelspecifieke recepten te raadplegen. Conversieopdrachten en ondersteunde architecturen kunnen per release veranderen.

In dit lab gebruiken we **Qwen/Qwen3-0.6B** van Hugging Face als voorbeeld. Voor dit voorbeeld moet je een model downloaden; het is niet opnieuw gevalideerd met elke huidige versie van de model builder. Raadpleeg als de conversie mislukt de actuele [compilatiehandleiding van Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) en het recept voor het model voordat je verdergaat.

---

## Leerdoelen

Na afloop van dit lab kun je:

- uitleggen waarom het compileren van aangepaste modellen nuttig is en wanneer je dit nodig kunt hebben
- de ONNX Runtime GenAI-modelbuilder installeren
- een Hugging Face-model met één opdracht compileren naar een geoptimaliseerde ONNX-indeling
- de belangrijkste compilatieparameters begrijpen (execution provider, precisie)
- modelmetagegevens maken voor detectie door de SDK-cache
- een compatibel gecompileerd model registreren met de Foundry Local CLI
- inferentie uitvoeren met het aangepaste model via de CLI, REST API en OpenAI SDK

---

## Vereisten

| Vereiste | Details |
|-------------|---------|
| **Foundry Local CLI** | Geïnstalleerd en op je `PATH` ([Deel 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Het door de workshop ondersteunde Python-bereik; de builder heeft ook eigen versievereisten |
| **pip** | Pakketbeheerder voor Python |
| **Schijfruimte** | Ten minste 5 GB vrije ruimte voor de bronbestanden en gecompileerde modelbestanden |
| **Hugging Face-account** | Voor sommige modellen moet je een licentie accepteren voordat je ze kunt downloaden. Qwen3-0.6B gebruikt de Apache 2.0-licentie en is gratis beschikbaar. |

---

## Omgeving instellen

Voor het compileren van modellen zijn verschillende grote Python-pakketten nodig (PyTorch, ONNX Runtime GenAI, Transformers). Maak een aparte virtuele omgeving zodat deze pakketten geen invloed hebben op je systeeminstallatie van Python of andere projecten.

```bash
# From the repository root
python -m venv .venv
```

Activeer de omgeving:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Werk pip bij om problemen met het oplossen van afhankelijkheden te voorkomen:

```bash
python -m pip install --upgrade pip
```

> **Tip:** Als je al een `.venv` uit eerdere labs hebt, kun je die opnieuw gebruiken. Zorg er wel voor dat deze geactiveerd is voordat je verdergaat.

---

## Concept: de compilatiepijplijn

Foundry Local vereist modellen in ONNX-indeling met een ONNX Runtime GenAI-configuratie. De meeste opensourcemodellen op Hugging Face worden verspreid als PyTorch- of Safetensors-gewichten, dus is een conversiestap nodig.

![Pijplijn voor het compileren van aangepaste modellen](../../../images/custom-model-pipeline.svg)

### Wat doet de Model Builder?

1. **Downloadt** het bronmodel van Hugging Face (of leest het uit een lokaal pad).
2. **Converteert** de PyTorch- / Safetensors-gewichten naar ONNX-indeling.
3. **Kwantiseert** het model naar een lagere precisie (bijvoorbeeld int4) om het geheugengebruik te verlagen en de doorvoer te verbeteren.
4. **Genereert** de ONNX Runtime GenAI-configuratie (`genai_config.json`), de chatsjabloon (`chat_template.jinja`)en alle tokenizerbestanden zodat Foundry Local het model kan laden en beschikbaar kan stellen.

### ONNX Runtime GenAI Model Builder tegenover Microsoft Olive

Je kunt verwijzingen tegenkomen naar **Microsoft Olive** als alternatieve tool voor modeloptimalisatie. Beide tools kunnen ONNX-modellen produceren, maar ze dienen verschillende doelen en hebben verschillende voor- en nadelen:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Pakket** | `onnxruntime-genai` | `olive-ai` |
| **Primair doel** | Generatieve AI-modellen converteren en kwantiseren voor inferentie met ONNX Runtime GenAI | End-to-endframework voor modeloptimalisatie met ondersteuning voor veel backends en hardwaredoelen |
| **Gebruiksgemak** | Eén opdracht — conversie en kwantisering in één stap | Op workflows gebaseerd — configureerbare pipelines met meerdere stappen via YAML/JSON |
| **Uitvoerindeling** | ONNX Runtime GenAI-indeling | Generieke ONNX, ONNX Runtime GenAI of andere indelingen, afhankelijk van de workflow |
| **Hardwaredoelen** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN en meer |
| **Kwantiseringsopties** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, plus graafoptimalisaties en optimalisatie per laag |
| **Modelbereik** | Generatieve AI-modellen (LLM's, SLM's) | Elk model dat naar ONNX kan worden geconverteerd (vision, NLP, audio, multimodaal) |
| **Meest geschikt voor** | Snelle compilatie van één model voor lokale inferentie | Productiepipelines die nauwkeurige controle over optimalisatie vereisen |
| **Afhankelijkheidsvoetafdruk** | Gemiddeld (PyTorch, Transformers, ONNX Runtime) | Groter (voegt het Olive-framework toe, met optionele extra's per workflow) |
| **Integratie met Foundry Local** | Vereist compatibele assets en registratie | Afhankelijk van het geselecteerde recept en de uitvoerindeling |

> **Opmerking:** De uitvoer van Model Builder en hardwareondersteuning variëren per versie en model. De actuele [compilatiehandleiding van Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) gebruikt Olive; raadpleeg deze handleiding en de [documentatie van Olive](https://microsoft.github.io/Olive/) voor een actuele conversieroute. De receptenrepository waarnaar vanuit de compilatiehandleiding wordt verwezen, was niet beschikbaar toen dit werd gecontroleerd.

> **Opmerking:** De conversie van Qwen3 en de daaropvolgende registratie in dit lab zijn niet end-to-end opnieuw gevalideerd met de huidige tools. Raadpleeg bij problemen de actuele compilatiehandleiding van Foundry Local en de daarin ondersteunde recepten.

---

## Lab-oefeningen

### Oefening 1: de ONNX Runtime GenAI Model Builder installeren

Installeer het ONNX Runtime GenAI-pakket, dat de modelbuildertool bevat:

```bash
pip install onnxruntime-genai
```

Controleer de installatie door na te gaan of de model builder beschikbaar is:

```bash
python -m onnxruntime_genai.models.builder --help
```

Je ziet helpuitvoer met parameters zoals `-m` (modelnaam), `-o` (uitvoerpad), `-p` (precisie)en `-e` (execution provider).

> **Opmerking:** De model builder is afhankelijk van PyTorch, Transformers, ONNX IR en andere pakketten. Het `onnxruntime-genai` pakket alleen installeert deze afhankelijkheden van de builder mogelijk niet. Als de helpopdracht meldt dat een module ontbreekt, installeer je de vereiste afhankelijkheden vanuit je goedgekeurde pakketbron en probeer je het opnieuw.

Download modellen alleen van bronnen die je vertrouwt en controleer de licenties. Met de optie `hf_remote=true` van de builder kan code worden uitgevoerd die door het model wordt aangeleverd; laat deze optie uitgeschakeld, tenzij je die code hebt gecontroleerd en vertrouwt. Zie de [documentatie van de builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Oefening 2: Qwen3-0.6B compileren voor CPU

Voer de volgende opdracht uit om het Qwen3-0.6B-model van Hugging Face te downloaden en het te compileren voor CPU-inferentie met int4-kwantisering:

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

#### Wat elke parameter doet

| Parameter | Doel | Gebruikte waarde |
|-----------|---------|------------|
| `-m` | De Hugging Face-model-ID of een lokaal mappad | `Qwen/Qwen3-0.6B` |
| `-o` | Map waarin het gecompileerde ONNX-model wordt opgeslagen | `models/qwen3` |
| `-p` | De kwantiseringsprecisie die tijdens het compileren wordt toegepast | `int4` |
| `-e` | ONNX Runtime execution provider (doelhardware) | `cpu` |
| `--extra_options hf_token=false` | Slaat Hugging Face-verificatie over (prima voor openbare modellen) | `hf_token=false` |

De compilatietijd en het geheugengebruik zijn afhankelijk van de hardware, het model en de versie van de builder.

Zodra de opdracht is voltooid, moet je een `models/qwen3` map met de gecompileerde modelbestanden zien. Controleer de uitvoer:

```bash
ls models/qwen3
```

Controleer op `genai_config.json`, ONNX-modelassets en tokenizerconfiguratie. Namen en ondersteunende bestanden kunnen per model en versie van de builder verschillen.

---

### Oefening 3: compileren voor GPU (Optioneel)

Als je een NVIDIA-GPU met CUDA-ondersteuning hebt, kun je een voor GPU geoptimaliseerde variant compileren voor snellere inferentie:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Opmerking:** Voor GPU-compilatie zijn `onnxruntime-gpu` en een werkende CUDA-installatie vereist. Als deze ontbreken, geeft de model builder een foutmelding. Je kunt deze oefening overslaan en doorgaan met de CPU-variant.

#### Naslaginformatie over hardwaregerichte compilatie

| Doel | Execution provider (`-e`) | Aanbevolen precisie (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA-GPU | `cuda` | `fp16` of `int4` |
| DirectML (Windows-GPU) | `dml` | `fp16` of `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Afwegingen bij precisie

| Precisie | Grootte | Aandachtspunten |
|-----------|------|----------------|
| `fp32` | Groter | Basislijn; vergelijk op je eigen hardware |
| `fp16` | Kleiner dan fp32 | Vaak geschikt voor ondersteunde GPU-hardware |
| `int8` | Kleinere gewichten | Meet de kwaliteit en snelheid voor je model |
| `int4` | Kleinere gewichten | Meet de kwaliteit en snelheid voor je model |

Kwantisering kan de kwaliteit en prestaties verschillend beïnvloeden per model en apparaat. Benchmark de opties die door je model en execution provider worden ondersteund.

Voor ondersteunde CUDA-configuraties biedt de builder ook `--extra_options use_cuda_bf16=true` voor BF16-invoer- en -uitvoertypen. Raadpleeg de [naslaginformatie van de builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) voor beperkingen met betrekking tot modellen en versies; BF16 is geen universele vervanging voor de `-p` bovenstaande waarden.

---

### Oefening 4: de modelconfiguratie inspecteren

De gecompileerde map moet `genai_config.json` en de tokenizer- en chatsjabloonbestanden van het model bevatten. De exacte bestanden en sjabloonindeling zijn afhankelijk van het model en de conversietool. Raadpleeg de [actuele compilatiehandleiding](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) als de uitvoer afwijkt.

#### Stap 1: de gecompileerde uitvoer inspecteren

Geef de inhoud van de map met het gecompileerde model weer:

```bash
ls models/qwen3
```

Controleer op de gegenereerde ONNX-assets, `genai_config.json`en tokenizerbestanden. Een afzonderlijk bestand voor de chatsjabloon is mogelijk niet aanwezig.

#### Stap 2: metagegevens maken voor detectie door de SDK-cache

De actuele compilatiehandleiding gebruikt een `inference_model.json` bestand om een gecompileerd model een naam te geven voor detectie door de SDK-cache. Maak een Python-script met de naam `generate_model_metadata.py` **in de hoofdmap van de repository**:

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

Voer het script uit vanuit de hoofdmap van de repository:

```bash
python generate_model_metadata.py
```

De `Name` identificeert het gecompileerde model voor het SDK-cachevoorbeeld. Bij de CLI-registratie in oefening 6 wordt ook deze unieke naam gebruikt, zodat verwarring met het model uit de catalogus wordt voorkomen `qwen3-0.6b` .

#### Stap 3: de configuratie controleren

Open `models/qwen3/inference_model.json` en controleer of het veld `Name` erin staat. De tokenizer- en chatsjabloonbestanden van het model staan los van deze metagegevens.

---

### Oefening 5: de mapstructuur van het model controleren

De model builder plaatst alle gecompileerde bestanden rechtstreeks in de door jou opgegeven uitvoermap. Controleer of de uiteindelijke structuur er goed uitziet:

```bash
ls models/qwen3
```

De map kan bestanden zoals deze bevatten; namen en ondersteunende assets zijn afhankelijk van de builder en het model:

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

De CLI vereist een compatibele map met `genai_config.json` en de bijbehorende modelassets.

---

### Oefening 6: het model registreren met de CLI

Registreer de gecompileerde map met een unieke model-ID. De registratie verwijst naar de bestaande bestanden; ze kopieert deze niet naar de cache:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Inspecteer het geregistreerde model:

```bash
foundry model info qwen3-workshop:1
```

Laat de gecompileerde map staan zolang de registratie in gebruik is. `foundry cache cd` wijzigt de cachemap; hiermee wordt geen model geregistreerd.

---

### Oefening 7: het aangepaste model uitvoeren met de CLI

Start een interactieve chatsessie met de model-ID die je hebt geregistreerd:

```bash
foundry run qwen3-workshop:1 --verbose
```

De `--verbose` vlag geeft aanvullende diagnostische informatie weer. Dit is handig wanneer je een aangepast model voor het eerst test. Als het model correct wordt geladen, zie je een interactieve prompt. Probeer een paar berichten:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Typ `exit` of druk op `Ctrl+C` om de sessie te beëindigen.

> **Problemen oplossen:** Als het model niet wordt geladen, controleer dan het volgende:
> - Het `genai_config.json` bestand is gegenereerd door de modelbuilder.
> - De gecompileerde map staat nog steeds op het pad dat is doorgegeven aan `foundry model register`.
> - De ONNX-modelbestanden staan in de juiste map.
> - Er is voldoende RAM beschikbaar voor het model, de runtime en de geselecteerde uitvoeringsprovider.
> - Als het model `<think>...</think>` -tags uitvoert, raadpleeg dan de modelspecifieke documentatie en de chatsjabloon voor ondersteunde instellingen voor redeneren.

---

### Oefening 8: Het aangepaste model opvragen via de REST API

Als je de interactieve sessie in Oefening 7 hebt beëindigd, is het model mogelijk niet meer geladen. Start eerst de Foundry Local-service en laad het model:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Controleer op welke poort de service actief is:

```bash
foundry server status
```

Verstuur vervolgens een aanvraag (vervang `5273` door je werkelijke poortnummer als dat anders is):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Opmerking voor Windows:** De `curl` opdracht hierboven gebruikt bash-syntaxis. Gebruik in Windows in plaats daarvan de volgende PowerShell- `Invoke-RestMethod` cmdlet.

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

### Oefening 9: Het aangepaste model gebruiken met de OpenAI SDK

Je kunt verbinding maken met je aangepaste model met exact dezelfde OpenAI SDK-code die je voor de ingebouwde modellen hebt gebruikt (zie [Deel 3](part3-sdk-and-apis.md)). Het enige verschil is de modelnaam.

Vervang in elk voorbeeld `5273` door de poort die is gerapporteerd door `foundry server status` in Oefening 8. Laat de service actief en het geregistreerde model geladen terwijl je de aanvraag doet.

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

> **Belangrijk:** Compatibele geregistreerde modellen gebruiken dezelfde lokale API. Afzonderlijke modellen kunnen verschillende functies en aanvraagparameters ondersteunen.

---

### Oefening 10: Het aangepaste model testen met de Foundry Local SDK

CLI-registratie en een door de SDK beheerde modelcatalogus zijn afzonderlijke manieren om een aangepast model te vinden. Gebruik de Python-, JavaScript- of C-# voorbeelden in de [actuele compilatiehandleiding](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Stel de modelcachemap van de SDK in op de **bovenliggende map** van de map met je gecompileerde model, kies `qwen3-workshop:1` uit de gecachte modellen en laad het model na gebruik weer uit. De voorbeelden in de handleiding gebruiken een andere modelnaam en een ander pad; pas beide dus aan voor deze oefening. Het ontdekken van modellen in de SDK-cache en de Qwen3-conversie zijn voor deze workshop niet opnieuw volledig gevalideerd.

---

## Een model kiezen om te compileren

Qwen3-0.6B dient in dit lab als referentievoorbeeld omdat het klein is, snel compileert en gratis beschikbaar is onder de Apache 2.0-licentie. Je kunt echter nog veel andere modellen compileren. Hier zijn enkele suggesties:

| Model | Hugging Face-ID | Parameters | Licentie | Opmerkingen |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0,6B | Apache 2.0 | Zeer klein, compileert snel, geschikt om te testen |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1,7B | Apache 2.0 | Betere kwaliteit, compileert nog steeds snel |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Hoge kwaliteit, vereist meer RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Vereist acceptatie van de licentie op Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Hoge kwaliteit, grotere download en langere compilatie |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3,8B | MIT | Staat al in de Foundry Local-catalogus (nuttig ter vergelijking) |

> **Licentieherinnering:** Controleer altijd de licentie van het model op Hugging Face voordat je het gebruikt. Voor sommige modellen (zoals Llama) moet je een licentieovereenkomst accepteren en je authenticeren bij `huggingface-cli login` voordat je ze downloadt.

---

## Concepten: wanneer aangepaste modellen gebruiken

| Scenario | Waarom zelf compileren? |
|----------|----------------------|
| **Een model dat je nodig hebt, staat niet in de catalogus** | De Foundry Local-catalogus is samengesteld. Als het gewenste model er niet in staat, compileer je het zelf. |
| **Fijn afgestemde modellen** | Als je een model hebt afgestemd op domeinspecifieke gegevens, moet je je eigen gewichten compileren. |
| **Specifieke kwantisatievereisten** | Misschien wil je een precisie- of kwantisatiestrategie gebruiken die afwijkt van de standaardinstelling van de catalogus. |
| **Nieuwere modelreleases** | Wanneer een nieuw model op Hugging Face wordt uitgebracht, staat het mogelijk nog niet in de Foundry Local-catalogus. Door het zelf te compileren, krijg je er meteen toegang toe. |
| **Onderzoek en experimenten** | Verschillende modelarchitecturen, groottes of configuraties lokaal uitproberen voordat je een keuze maakt voor productie. |

---

## Samenvatting

In dit lab heb je geleerd hoe je:

| Stap | Wat je hebt gedaan |
|------|-------------|
| 1 | De ONNX Runtime GenAI-modelbuilder hebt geïnstalleerd |
| 2 | Van Hugging Face hebt gecompileerd `Qwen/Qwen3-0.6B` tot een geoptimaliseerd ONNX-model |
| 3 | Modelmetadata hebt gemaakt voor het ontdekken van modellen in de SDK-cache |
| 4 | Het gecompileerde model hebt geregistreerd met de CLI |
| 5 | Interactieve chats met het aangepaste model hebt gevoerd via de CLI |
| 6 | Het model hebt opgevraagd via de OpenAI-compatibele REST API |
| 7 | Verbinding hebt gemaakt vanuit Python, JavaScript en C# met behulp van de OpenAI SDK |
| 8 | De actuele SDK-voorbeelden voor aangepaste modellen hebt verkend |

Compatibele modellen vereisen een ondersteunde architectuur, ONNX Runtime GenAI-assets en de juiste configuratie. Met de OpenAI-compatibele API kunnen clients een geregistreerd model via de lokale service gebruiken.

---

## Belangrijkste punten

| Concept | Details |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Converteert Hugging Face-modellen met één opdracht naar ONNX-indeling en past kwantisatie toe |
| ONNX-indeling | Foundry Local vereist ONNX-modellen met ONNX Runtime GenAI-configuratie |
| Chatsjablonen | De tokenizer en sjabloon van het model beschrijven hoe prompts moeten worden opgemaakt |
| Hardwaredoelen | Compileer voor CPU, NVIDIA-GPU (CUDA), DirectML (Windows-GPU)of WebGPU, afhankelijk van je hardware |
| Kwantisatie | Lagere precisie (int4) verkleint de omvang en verhoogt de snelheid ten koste van enige nauwkeurigheid; fp16 behoudt een hoge kwaliteit op GPU's |
| API-compatibiliteit | Aangepaste modellen gebruiken dezelfde OpenAI-compatibele API als ingebouwde modellen |
| Foundry Local SDK | Configureer de cache of lokale catalogus van de SDK om een aangepast model te vinden |

---

## Verder lezen

| Bron | Link |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Handleiding voor aangepaste Foundry Local-modellen | [Modellen compileren voor Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3-modelfamilie | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive-documentatie | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Volgende stappen

Ga verder naar [Deel 11: Toolaanroepen met lokale modellen](part11-tool-calling.md) om te leren hoe je lokale modellen externe functies laat aanroepen.

[← Deel 9: Spraaktranscriptie met Whisper](part9-whisper-voice-transcription.md) | [Deel 11: Toolaanroepen →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->