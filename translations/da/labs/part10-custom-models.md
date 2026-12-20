![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 10: Brug af brugerdefinerede modeller eller Hugging Face-modeller med Foundry Local

> **Mål:** Undersøg, hvordan du kompilerer en kompatibel Hugging Face-model til ONNX-format, registrerer den med Foundry Local og bruger CLI'en og en OpenAI-kompatibel API.

## Oversigt

Foundry Local leveres med et katalog over prækompilerede modeller, men du er ikke begrænset til denne liste. Nogle sprogmodeller, der findes på [Hugging Face](https://huggingface.co/) eller er gemt lokalt i PyTorch-format / eller Safetensors-format, kan konverteres til en kompatibel ONNX Runtime GenAI-model. Understøttelsen afhænger af modelarkitekturen, konverteringsværktøjerne og målhardwaren.

Øvelserne nedenfor undersøger **ONNX Runtime GenAI Model Builder**. Microsoft dokumenterer også [Olive til modelkompilering](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) og anbefaler, at man undersøger de aktuelle modelspecifikke opskrifter. Konverteringskommandoer og understøttede arkitekturer kan ændre sig mellem versioner.

Denne øvelse bruger **Qwen/Qwen3-0.6B** fra Hugging Face som eksempel. Eksemplet kræver download af en model og er ikke blevet efterprøvet med alle aktuelle versioner af model-builderen. Hvis konverteringen mislykkes, skal du se den aktuelle [kompileringsvejledning til Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) og modellens opskrift, før du fortsætter.

---

## Læringsmål

Når du er færdig med denne øvelse, kan du:

- Forklare, hvorfor kompilering af brugerdefinerede modeller er nyttig, og hvornår du kan få brug for den
- Installere ONNX Runtime GenAI-modelbuilderen
- Kompilere en Hugging Face-model til optimeret ONNX-format med en enkelt kommando
- Forstå de vigtigste kompileringsparametre (execution provider, præcision)
- Oprette modelmetadata til SDK-cacheopslag
- Registrere en kompatibel kompileret model med Foundry Locals CLI
- Køre inferens med den brugerdefinerede model ved hjælp af CLI'en, REST API'et og OpenAI SDK'et

---

## Forudsætninger

| Krav | Detaljer |
|-------------|---------|
| **Foundry Local CLI** | Installeret og tilgængelig i din `PATH` ([Del 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Python-versioner, der understøttes i workshoppen; builderen har også sine egne versionskrav |
| **pip** | Pakkehåndtering til Python |
| **Diskplads** | Mindst 5 GB ledig plads til kilde- og kompilerede modelfiler |
| **Hugging Face-konto** | Nogle modeller kræver, at du accepterer en licens, før du downloader dem. Qwen3-0.6B bruger Apache 2.0-licensen og er frit tilgængelig. |

---

## Opsætning af miljøet

Modelkompilering kræver flere store Python-pakker (PyTorch, ONNX Runtime GenAI, Transformers). Opret et dedikeret virtuelt miljø, så de ikke påvirker din systeminstallation af Python eller andre projekter.

```bash
# From the repository root
python -m venv .venv
```

Aktivér miljøet:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Opgrader pip for at undgå problemer med afhængighedsafklaring:

```bash
python -m pip install --upgrade pip
```

> **Tip:** Hvis du allerede har en `.venv` fra tidligere øvelser, kan du genbruge den. Sørg blot for, at den er aktiveret, før du fortsætter.

---

## Begreb: Kompileringspipelinen

Foundry Local kræver modeller i ONNX-format med ONNX Runtime GenAI-konfiguration. De fleste open source-modeller på Hugging Face distribueres som PyTorch- eller Safetensors-vægte, så det er nødvendigt med et konverteringstrin.

![Pipeline til kompilering af brugerdefinerede modeller](../../../images/custom-model-pipeline.svg)

### Hvad gør Model Builder?

1. **Downloader** kildemodellen fra Hugging Face (eller læser den fra en lokal sti).
2. **Konverterer** PyTorch- eller / Safetensors-vægtene til ONNX-format.
3. **Kvantisere** modellen til en lavere præcision (for eksempel int4) for at reducere hukommelsesforbruget og forbedre gennemløbet.
4. **Udsender** ONNX Runtime GenAI-konfigurationen (`genai_config.json`), chat-skabelonen (`chat_template.jinja`)og alle tokeniseringsfiler, så Foundry Local kan indlæse og levere modellen.

### ONNX Runtime GenAI Model Builder sammenlignet med Microsoft Olive

Du kan støde på henvisninger til **Microsoft Olive** som et alternativt værktøj til modeloptimering. Begge værktøjer kan producere ONNX-modeller, men de har forskellige formål og afvejninger:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Pakke** | `onnxruntime-genai` | `olive-ai` |
| **Primært formål** | Konvertering og kvantisering af generative AI-modeller til inferens med ONNX Runtime GenAI | End-to-end-rammeværk til modeloptimering, der understøtter mange backends og hardwaremål |
| **Brugervenlighed** | En enkelt kommando — konvertering og kvantisering i ét trin | Arbejdsgangbaseret — konfigurerbare pipelines med flere gennemløb ved hjælp af YAML/JSON |
| **Outputformat** | ONNX Runtime GenAI-format | Generisk ONNX, ONNX Runtime GenAI eller andre formater afhængigt af arbejdsgangen |
| **Hardwaremål** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN og flere |
| **Kvantiseringstilvalg** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 samt grafoptimeringer og lagvis finjustering |
| **Modelomfang** | Generative AI-modeller (LLM'er, SLM'er) | Alle modeller, der kan konverteres til ONNX (computer vision, NLP, lyd, multimodal) |
| **Bedst til** | Hurtig kompilering af en enkelt model til lokal inferens | Produktionspipelines, der kræver detaljeret kontrol over optimeringen |
| **Afhængighedsomfang** | Moderat (PyTorch, Transformers, ONNX Runtime) | Større (tilføjer Olive-rammeværket og valgfrie tilføjelser for hver arbejdsgang) |
| **Integration med Foundry Local** | Kræver kompatible aktiver og registrering | Afhænger af den valgte opskrift og outputformatet |

> **Bemærk:** Model Builder-output og hardwaresupport varierer efter version og model. Den aktuelle [kompileringsvejledning til Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) bruger Olive; se vejledningen og [Olive-dokumentationen](https://microsoft.github.io/Olive/) for en opdateret konverteringsmetode. Opskriftslageret, der er linket til fra kompileringsvejledningen, var utilgængeligt, da det blev kontrolleret.

> **Bemærk:** Qwen3-konverteringen og den efterfølgende registrering i denne øvelse er ikke blevet efterprøvet fra start til slut med de aktuelle værktøjer. Hvis de mislykkes, skal du bruge den aktuelle kompileringsvejledning til Foundry Local og dens understøttede opskrift.

---

## Øvelser

### Øvelse 1: Installer ONNX Runtime GenAI Model Builder

Installer ONNX Runtime GenAI-pakken, som indeholder værktøjet Model Builder:

```bash
pip install onnxruntime-genai
```

Kontrollér installationen ved at undersøge, om Model Builder er tilgængelig:

```bash
python -m onnxruntime_genai.models.builder --help
```

Du bør se hjælp med en liste over parametre som `-m` (modelnavn), `-o` (outputsti), `-p` (præcision)og `-e` (execution provider).

> **Bemærk:** Model Builder afhænger af PyTorch, Transformers, ONNX IR og andre pakker. Selve `onnxruntime-genai` pakken installerer muligvis ikke disse afhængigheder til builderen. Hvis hjælpekommandoen melder om et manglende modul, skal du installere de nødvendige afhængigheder fra en godkendt pakkekilde og prøve igen.

Download kun modeller fra kilder, du har tillid til, og kontrollér deres licenser. Builderens `hf_remote=true` tilvalg giver modelleveret kode tilladelse til at køre; lad det være deaktiveret, medmindre du har gennemgået koden og har tillid til den. Se [dokumentationen til builderen](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Øvelse 2: Kompilér Qwen3-0.6B til CPU

Kør følgende kommando for at downloade Qwen3-0.6B-modellen fra Hugging Face og kompilere den til CPU-inferens med int4-kvantisering:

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

#### Hvad hver parameter gør

| Parameter | Formål | Anvendt værdi |
|-----------|---------|------------|
| `-m` | Hugging Face-model-id eller sti til en lokal mappe | `Qwen/Qwen3-0.6B` |
| `-o` | Mappe, hvor den kompilerede ONNX-model gemmes | `models/qwen3` |
| `-p` | Kvantiseringens præcision, der anvendes under kompileringen | `int4` |
| `-e` | ONNX Runtime-execution provider (målhardware) | `cpu` |
| `--extra_options hf_token=false` | Springer Hugging Face-godkendelse over (fint for offentlige modeller) | `hf_token=false` |

Kompileringstid og hukommelsesforbrug afhænger af hardwaren, modellen og builderens version.

Når kommandoen er fuldført, bør du se en `models/qwen3` mappe med de kompilerede modelfiler. Kontrollér outputtet:

```bash
ls models/qwen3
```

Kontrollér, at der er `genai_config.json`, ONNX-modelaktiver og tokenizer-konfiguration. Navne og hjælpefiler kan variere efter model og builderversion.

---

### Øvelse 3: Kompilér til GPU (Valgfri)

Hvis du har en NVIDIA GPU med CUDA-understøttelse, kan du kompilere en GPU-optimeret variant for at få hurtigere inferens:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Bemærk:** GPU-kompilering kræver `onnxruntime-gpu` og en fungerende CUDA-installation. Hvis disse mangler, rapporterer Model Builder en fejl. Du kan springe denne øvelse over og fortsætte med CPU-varianten.

#### Reference til hardwaretilpasset kompilering

| Mål | Execution Provider (`-e`) | Anbefalet præcision (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` eller `int4` |
| DirectML (Windows-GPU) | `dml` | `fp16` eller `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Afvejninger ved præcision

| Præcision | Størrelse | Overvejelser |
|-----------|------|----------------|
| `fp32` | Større | Udgangspunkt; sammenlign på din hardware |
| `fp16` | Mindre end fp32 | Ofte velegnet til understøttet GPU-hardware |
| `int8` | Mindre vægte | Mål kvalitet og hastighed for din model |
| `int4` | Mindre vægte | Mål kvalitet og hastighed for din model |

Kvantisering kan påvirke kvalitet og ydeevne forskelligt på tværs af modeller og enheder. Benchmark de valg, som din model og execution provider understøtter.

For understøttede CUDA-konfigurationer tilbyder builderen også `--extra_options use_cuda_bf16=true` til BF16-input- og outputtyper. Se [builderreferencen](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) for begrænsninger vedrørende model og version; BF16 er ikke en universel erstatning for `-p` værdierne ovenfor.

---

### Øvelse 4: Undersøg modelkonfigurationen

Den kompilerede mappe bør indeholde `genai_config.json` samt modellens tokenizer- og chat-skabelonfiler. De nøjagtige filer og skabelonformatet afhænger af modellen og konverteringsværktøjet. Se den [aktuelle kompileringsvejledning](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) hvis outputtet er anderledes.

#### Trin 1: Undersøg det kompilerede output

Vis indholdet af den kompilerede modelmappe:

```bash
ls models/qwen3
```

Kontrollér, at der er genererede ONNX-aktiver, `genai_config.json`og tokenizer-filer. En separat chat-skabelonfil er muligvis ikke til stede.

#### Trin 2: Opret metadata til SDK-cacheopslag

Den aktuelle kompileringsvejledning bruger en `inference_model.json` fil til at navngive en kompileret model til SDK-cacheopslag. Opret et Python-script med navnet `generate_model_metadata.py` **i projektets rodmappe**:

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

Kør scriptet fra projektets rodmappe:

```bash
python generate_model_metadata.py
```

Den `Name` identificerer den kompilerede model til SDK-cacheeksemplet. CLI-registreringen i øvelse 6 bruger også dette unikke navn for at undgå forveksling med katalogets `qwen3-0.6b` model.

#### Trin 3: Kontrollér konfigurationen

Åbn `models/qwen3/inference_model.json` og bekræft, at den indeholder feltet `Name` . Modellens tokenizer- og chat-skabelonfiler er separate fra disse metadata.

---

### Øvelse 5: Kontrollér modelmappens struktur

Model Builder placerer alle kompilerede filer direkte i den outputmappe, du angav. Kontrollér, at den endelige struktur ser korrekt ud:

```bash
ls models/qwen3
```

Mappen kan indeholde filer som disse; navne og hjælpeaktiver afhænger af builderen og modellen:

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

CLI'en kræver en kompatibel mappe, der indeholder `genai_config.json` og dens modelaktiver.

---

### Øvelse 6: Registrér modellen med CLI'en

Registrér den kompilerede mappe med et særskilt model-id. Registreringen henviser til de eksisterende filer; den kopierer dem ikke til cachen:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Undersøg den registrerede model:

```bash
foundry model info qwen3-workshop:1
```

Lad den kompilerede mappe være på plads, mens registreringen er i brug. `foundry cache cd` ændrer cachemappen; den registrerer ikke en model.

---

### Øvelse 7: Kør den brugerdefinerede model med CLI'en

Start en interaktiv chatsession med det model-id, du har registreret:

```bash
foundry run qwen3-workshop:1 --verbose
```

Det `--verbose` flag viser yderligere diagnostiske oplysninger, som er nyttige, når du tester en brugerdefineret model for første gang. Hvis modellen indlæses korrekt, vises en interaktiv prompt. Prøv at sende et par beskeder:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Skriv `exit` eller tryk på `Ctrl+C` for at afslutte sessionen.

> **Fejlfinding:** Hvis modellen ikke indlæses, skal du kontrollere følgende:
> - `genai_config.json` filen blev genereret af modelbuilderen.
> - Den kompilerede mappe findes stadig på den sti, der blev angivet til `foundry model register`.
> - ONNX-modelfilerne ligger i den korrekte mappe.
> - Der er nok ledig RAM til modellen, runtime-miljøet og den valgte eksekveringsudbyder.
> - Hvis modellen udsender `<think>...</think>` tags, skal du se dokumentationen for den specifikke model og dens chat-skabelon for oplysninger om understøttede indstillinger for tænkning.

---

### Øvelse 8: Forespørg på den brugerdefinerede model via REST API

Hvis du afsluttede den interaktive session i øvelse 7, er modellen muligvis ikke længere indlæst. Start Foundry Local-tjenesten, og indlæs først modellen:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Kontrollér, hvilken port tjenesten kører på:

```bash
foundry server status
```

Send derefter en forespørgsel (erstat `5273` med den faktiske port, hvis den er anderledes):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Bemærkning til Windows:** Kommandoen `curl` ovenfor bruger bash-syntaks. På Windows skal du i stedet bruge PowerShell-cmdlet'en `Invoke-RestMethod` nedenfor.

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

### Øvelse 9: Brug den brugerdefinerede model med OpenAI SDK

Du kan oprette forbindelse til din brugerdefinerede model med præcis den samme OpenAI SDK-kode, som du brugte til de indbyggede modeller (se [del 3](part3-sdk-and-apis.md)). Den eneste forskel er modelnavnet.

I hvert eksempel skal du erstatte `5273` med den port, der blev vist af `foundry server status` i øvelse 8. Lad tjenesten køre, og hold den registrerede model indlæst, mens du sender forespørgslen.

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

> **Vigtigt:** Kompatible, registrerede modeller bruger det samme lokale API. De enkelte modeller understøtter muligvis forskellige funktioner og parametre for forespørgsler.

---

### Øvelse 10: Test den brugerdefinerede model med Foundry Local SDK

Registrering via CLI og et SDK-administreret modelkatalog er to separate måder at finde en brugerdefineret model på. Hvis du vil udforske inferens, der administreres af SDK'et, skal du bruge eksemplerne i Python, JavaScript eller C# i den [aktuelle kompileringsvejledning](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Angiv SDK'ets model-cachemappe til **overmappen** for din kompilerede modelmappe, vælg `qwen3-workshop:1` blandt de cachelagrede modeller, og fjern den fra hukommelsen efter brug. Eksemplerne i vejledningen bruger et andet modelnavn og en anden sti, så tilpas begge dele til denne øvelse. SDK'ets cacheopdagelse og Qwen3-konverteringen er ikke blevet valideret igen fra start til slut i forbindelse med denne workshop.

---

## Valg af en model, der skal kompileres

Qwen3-0.6B bruges som referenceeksempel i dette laboratorieforløb, fordi den er lille, hurtig at kompilere og frit tilgængelig under Apache 2.0-licensen. Du kan dog kompilere mange andre modeller. Her er nogle forslag:

| Model | Hugging Face-id | Parametre | Licens | Bemærkninger |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Meget lille, hurtig kompilering, god til test |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Bedre kvalitet, stadig hurtig at kompilere |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Høj kvalitet, kræver mere RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Kræver accept af licensen på Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Høj kvalitet, større download og længere kompileringstid |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Findes allerede i Foundry Local-kataloget (nyttig til sammenligning) |

> **Påmindelse om licens:** Kontrollér altid modellens licens på Hugging Face, før du bruger den. Nogle modeller (såsom Llama) kræver, at du accepterer en licensaftale og logger på `huggingface-cli login` før download.

---

## Begreber: Hvornår skal man bruge brugerdefinerede modeller?

| Scenarie | Hvorfor kompilere sin egen? |
|----------|----------------------|
| **En model, du har brug for, findes ikke i kataloget** | Foundry Local-kataloget er kurateret. Hvis den ønskede model ikke er på listen, kan du selv kompilere den. |
| **Finjusterede modeller** | Hvis du har finjusteret en model med domænespecifikke data, skal du kompilere dine egne vægte. |
| **Særlige krav til kvantisering** | Du ønsker måske en præcisions- eller kvantiseringsstrategi, der adskiller sig fra katalogets standardindstilling. |
| **Nyere modeludgivelser** | Når en ny model udgives på Hugging Face, er den muligvis endnu ikke i Foundry Local-kataloget. Hvis du selv kompilerer den, får du øjeblikkelig adgang. |
| **Forskning og eksperimentering** | Afprøv forskellige modelarkitekturer, størrelser eller konfigurationer lokalt, før du beslutter dig for en løsning til produktion. |

---

## Opsummering

I dette laboratorieforløb har du lært, hvordan du:

| Trin | Det, du gjorde |
|------|-------------|
| 1 | Installerede ONNX Runtime GenAI-modelbuilderen |
| 2 | Kompilerede `Qwen/Qwen3-0.6B` fra Hugging Face til en optimeret ONNX-model |
| 3 | Oprettede modelmetadata til opdagelse i SDK-cachen |
| 4 | Registrerede den kompilerede model med CLI |
| 5 | Kørte interaktiv chat med den brugerdefinerede model via CLI |
| 6 | Sendte forespørgsler til modellen via det OpenAI-kompatible REST API |
| 7 | Oprettede forbindelse fra Python, JavaScript og C# med OpenAI SDK |
| 8 | Udforskede de aktuelle SDK-eksempler på brugerdefinerede modeller |

Kompatible modeller kræver en understøttet arkitektur, ONNX Runtime GenAI-aktiver og passende konfiguration. Det OpenAI-kompatible API gør det muligt for klienter at bruge en registreret model via den lokale tjeneste.

---

## Vigtigste pointer

| Begreb | Detalje |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Konverterer Hugging Face-modeller til ONNX-format med kvantisering i én kommando |
| ONNX-format | Foundry Local kræver ONNX-modeller med ONNX Runtime GenAI-konfiguration |
| Chat-skabeloner | Modellens tokenizer og skabelon beskriver, hvordan prompts skal formateres |
| Hardwaremål | Kompilér til CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU)eller WebGPU afhængigt af din hardware |
| Kvantisering | Lavere præcision (int4) reducerer størrelsen og øger hastigheden på bekostning af en vis nøjagtighed; fp16 bevarer høj kvalitet på GPU'er |
| API-kompatibilitet | Brugerdefinerede modeller bruger det samme OpenAI-kompatible API som indbyggede modeller |
| Foundry Local SDK | Konfigurer SDK'ets cache eller lokale katalog, så en brugerdefineret model kan findes |

---

## Yderligere læsning

| Ressource | Link |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Vejledning til brugerdefinerede modeller i Foundry Local | [Kompilér modeller til Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3-modelserien | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive-dokumentation | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Næste trin

Fortsæt til [Del 11: Værktøjskald med lokale modeller](part11-tool-calling.md) for at lære, hvordan du aktiverer dine lokale modeller, så de kan kalde eksterne funktioner.

[← Del 9: Whisper-stemmetransskription](part9-whisper-voice-transcription.md) | [Del 11: Værktøjskald →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->