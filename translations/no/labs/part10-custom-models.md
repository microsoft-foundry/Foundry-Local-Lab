![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 10: Bruke egendefinerte modeller eller Hugging Face-modeller med Foundry Local

> **Mål:** Utforsk hvordan du kompilerer en kompatibel Hugging Face-modell til ONNX-format, registrerer den med Foundry Local og bruker CLI-et og et OpenAI-kompatibelt API.

## Oversikt

Foundry Local leveres med en katalog over forhåndskompilerte modeller, men du er ikke begrenset til denne listen. Noen språkmodeller som er tilgjengelige på [Hugging Face](https://huggingface.co/) eller lagret lokalt som PyTorch- / Safetensors-filer, kan konverteres til en kompatibel ONNX Runtime GenAI-modell. Støtten avhenger av modellarkitekturen, konverteringsverktøyene og målmateriellet.

Øvelsene nedenfor utforsker **ONNX Runtime GenAI Model Builder**. Microsoft dokumenterer også [Olive for modellkompilering](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) og anbefaler at du sjekker gjeldende oppskrifter for den aktuelle modellen. Konverteringskommandoer og støttede arkitekturer kan endres mellom utgivelser.

Denne øvingen bruker **Qwen/Qwen3-0.6B** fra Hugging Face som eksempel. Eksempelet krever at modellen lastes ned, og det er ikke kontrollert på nytt med alle gjeldende versjoner av model builder. Hvis konverteringen mislykkes, bør du se i den gjeldende [kompileringsveiledningen for Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) og modellens oppskrift før du fortsetter.

---

## Læringsmål

Når du er ferdig med denne øvingen, skal du kunne:

- Forklare hvorfor det er nyttig å kompilere egendefinerte modeller, og når du kan ha behov for det
- Installere ONNX Runtime GenAI model builder
- Kompilere en Hugging Face-modell til optimalisert ONNX-format med én enkelt kommando
- Forstå de viktigste kompileringsparameterne (kjøringsleverandør, presisjon)
- Opprette modellmetadata for oppdaging av SDK-hurtigbufferen
- Registrere en kompatibel, kompilert modell med Foundry Local CLI
- Kjøre inferens med den egendefinerte modellen ved hjelp av CLI-et, REST API-et og OpenAI SDK

---

## Forutsetninger

| Krav | Detaljer |
|-------------|---------|
| **Foundry Local CLI** | Installert og tilgjengelig på systemet ditt; se `PATH` ([Del 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Det støttede Python-versjonsområdet for workshopen; model builder har også egne versjonskrav |
| **pip** | Pakkebehandler for Python |
| **Diskplass** | Minst 5 GB ledig til kildefilene og de kompilerte modellfilene |
| **Hugging Face-konto** | For noen modeller må du godta en lisens før nedlasting. Qwen3-0.6B bruker Apache 2.0-lisensen og er fritt tilgjengelig. |

---

## Miljøoppsett

Modellkompilering krever flere store Python-pakker (PyTorch, ONNX Runtime GenAI, Transformers). Opprett et eget virtuelt miljø slik at disse ikke kommer i konflikt med systemets Python-installasjon eller andre prosjekter.

```bash
# From the repository root
python -m venv .venv
```

Aktiver miljøet:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Oppgrader pip for å unngå problemer med avhengighetsoppløsning:

```bash
python -m pip install --upgrade pip
```

> **Tips:** Hvis du allerede har en `.venv` fra tidligere øvinger, kan du bruke den på nytt. Sørg bare for at den er aktivert før du fortsetter.

---

## Konsept: Kompileringsprosessen

Foundry Local krever modeller i ONNX-format med ONNX Runtime GenAI-konfigurasjon. De fleste modeller med åpen kildekode på Hugging Face distribueres som PyTorch- eller Safetensors-vekter, så de må konverteres.

![Kompileringsprosess for egendefinerte modeller](../../../images/custom-model-pipeline.svg)

### Hva gjør model builder?

1. **Laster ned** kildemodellen fra Hugging Face (eller leser den fra en lokal bane).
2. **Konverterer** PyTorch- / Safetensors-vektene til ONNX-format.
3. **Kvantisere** modellen til lavere presisjon (for eksempel int4) for å redusere minnebruken og øke gjennomstrømningen.
4. **Genererer** ONNX Runtime GenAI-konfigurasjonen (`genai_config.json`), chat-malen (`chat_template.jinja`)og alle tokeniseringsfilene, slik at Foundry Local kan laste inn og levere modellen.

### ONNX Runtime GenAI Model Builder sammenlignet med Microsoft Olive

Du kan støte på henvisninger til **Microsoft Olive** som et alternativt verktøy for modelloptimalisering. Begge verktøyene kan produsere ONNX-modeller, men de har ulike formål og forskjellige avveininger:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Pakke** | `onnxruntime-genai` | `olive-ai` |
| **Hovedformål** | Konvertere og kvantisere generative AI-modeller for inferens med ONNX Runtime GenAI | Rammesystem for ende-til-ende-modelloptimalisering som støtter mange bakender og maskinvaremål |
| **Brukervennlighet** | Én enkelt kommando – konvertering og kvantisering i ett trinn | Arbeidsflytbasert – konfigurerbare flertrinnsprosesser med YAML/JSON |
| **Utdataformat** | ONNX Runtime GenAI-format | Generisk ONNX, ONNX Runtime GenAI eller andre formater, avhengig av arbeidsflyten |
| **Maskinvaremål** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN og flere |
| **Kvantiseringstilvalg** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, samt grafoptimaliseringer og justering lag for lag |
| **Modellomfang** | Generative AI-modeller (LLM-er, SLM-er) | Alle modeller som kan konverteres til ONNX (syn, NLP, lyd, multimodalt) |
| **Best egnet for** | Rask kompilering av én modell for lokal inferens | Produksjonsprosesser som krever detaljert kontroll over optimaliseringen |
| **Avhengighetsomfang** | Moderat (PyTorch, Transformers, ONNX Runtime) | Større (legger til Olive-rammeverket og valgfrie tillegg for hver arbeidsflyt) |
| **Integrasjon med Foundry Local** | Krever kompatible ressurser og registrering | Avhenger av den valgte oppskriften og utdataformatet |

> **Merk:** Utdata fra Model Builder og maskinvarestøtte varierer med versjon og modell. Den gjeldende [kompileringsveiledningen for Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) bruker Olive; sjekk den og [Olive-dokumentasjonen](https://microsoft.github.io/Olive/) for en oppdatert konverteringsmåte. Oppskriftslageret det lenkes til fra kompileringsveiledningen, var utilgjengelig da dette ble kontrollert.

> **Merk:** Qwen3-konverteringen og den påfølgende registreringen i denne øvingen er ikke kontrollert på nytt fra ende til ende med de gjeldende verktøyene. Hvis de mislykkes, kan du bruke den gjeldende kompileringsveiledningen for Foundry Local og oppskriftene den støtter.

---

## Øvelser

### Øvelse 1: Installer ONNX Runtime GenAI Model Builder

Installer ONNX Runtime GenAI-pakken, som inkluderer verktøyet model builder:

```bash
pip install onnxruntime-genai
```

Kontroller installasjonen ved å sjekke at model builder er tilgjengelig:

```bash
python -m onnxruntime_genai.models.builder --help
```

Du skal se hjelpetekst med parametere som `-m` (modellnavn), `-o` (utdatabane), `-p` (presisjon), og `-e` (kjøringsleverandør).

> **Merk:** Model builder er avhengig av PyTorch, Transformers, ONNX IR og andre pakker. Det er ikke sikkert at `onnxruntime-genai` pakken alene installerer disse avhengighetene for model builder. Hvis hjelpekommandoen melder om en manglende modul, installerer du de nødvendige avhengighetene fra en godkjent pakkekilde og prøver på nytt.

Last bare ned modeller fra kilder du stoler på, og sjekk lisensene deres. Model builders `hf_remote=true` alternativ tillater at kode fra modellen kjøres; la det være deaktivert med mindre du har gjennomgått og stoler på denne koden. Se [dokumentasjonen for model builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Øvelse 2: Kompiler Qwen3-0.6B for CPU

Kjør følgende kommando for å laste ned Qwen3-0.6B-modellen fra Hugging Face og kompilere den for CPU-inferens med int4-kvantisering:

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

#### Hva hver parameter gjør

| Parameter | Formål | Brukt verdi |
|-----------|---------|------------|
| `-m` | Hugging Face-modell-ID-en eller banen til en lokal mappe | `Qwen/Qwen3-0.6B` |
| `-o` | Mappen der den kompilerte ONNX-modellen lagres | `models/qwen3` |
| `-p` | Kvantiseringens presisjon ved kompilering | `int4` |
| `-e` | ONNX Runtime-kjøringsleverandør (målmaskinvare) | `cpu` |
| `--extra_options hf_token=false` | Hopper over Hugging Face-autentisering (greit for offentlige modeller) | `hf_token=false` |

Kompileringstid og minnebruk avhenger av maskinvaren, modellen og versjonen av model builder.

Når kommandoen er fullført, skal du se en `models/qwen3` mappe som inneholder de kompilerte modelfilene. Kontroller utdataene:

```bash
ls models/qwen3
```

Se etter `genai_config.json`, ONNX-modellressurser og tokeniseringskonfigurasjon. Navn og støttefiler kan variere mellom modeller og versjoner av model builder.

---

### Øvelse 3: Kompiler for GPU (Valgfritt)

Hvis du har en NVIDIA-GPU med CUDA-støtte, kan du kompilere en GPU-optimalisert variant for raskere inferens:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Merk:** GPU-kompilering krever `onnxruntime-gpu` og en fungerende CUDA-installasjon. Hvis disse ikke er tilgjengelige, vil model builder rapportere en feil. Du kan hoppe over denne øvelsen og fortsette med CPU-varianten.

#### Referanse for maskinvarespesifikk kompilering

| Mål | Kjøringsleverandør (`-e`) | Anbefalt presisjon (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA-GPU | `cuda` | `fp16` eller `int4` |
| DirectML (Windows-GPU) | `dml` | `fp16` eller `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Avveininger ved valg av presisjon

| Presisjon | Størrelse | Vurderinger |
|-----------|------|----------------|
| `fp32` | Større | Utgangspunkt; sammenlign på maskinvaren din |
| `fp16` | Mindre enn fp32 | Passer ofte for støttet GPU-maskinvare |
| `int8` | Mindre vekter | Mål kvalitet og hastighet for modellen din |
| `int4` | Mindre vekter | Mål kvalitet og hastighet for modellen din |

Kvantisering kan påvirke kvalitet og ytelse på ulike måter for forskjellige modeller og enheter. Sammenlign alternativene som modellen og kjøringsleverandøren støtter.

For støttede CUDA-konfigurasjoner tilbyr model builder også `--extra_options use_cuda_bf16=true` for BF16-inndata- og utdataformater. Se [referansen for model builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) for begrensninger knyttet til modell og versjon; BF16 er ikke en universell erstatning for `-p` verdiene ovenfor.

---

### Øvelse 4: Undersøk modellkonfigurasjonen

Den kompilerte mappen skal inneholde `genai_config.json` og modellens tokeniserings- og chat-mal-filer. De nøyaktige filene og malformatet avhenger av modellen og konverteringsverktøyet. Sjekk den [gjeldende kompileringsveiledningen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) hvis utdataene er annerledes.

#### Trinn 1: Undersøk de kompilerte utdataene

Vis innholdet i mappen med den kompilerte modellen:

```bash
ls models/qwen3
```

Se etter de genererte ONNX-ressursene, `genai_config.json`og tokeniseringsfilene. Det er ikke sikkert at det finnes en egen chat-mal-fil.

#### Trinn 2: Opprett metadata for oppdaging av SDK-hurtigbufferen

Den gjeldende kompileringsveiledningen bruker en `inference_model.json` fil til å angi navn på en kompilert modell for oppdaging av SDK-hurtigbufferen. Opprett et Python-skript kalt `generate_model_metadata.py` **i rotmappen til repositoriet**:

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

Kjør skriptet fra rotmappen til repositoriet:

```bash
python generate_model_metadata.py
```

Filen `Name` identifiserer den kompilerte modellen i eksempelet på SDK-hurtigbufferen. CLI-registreringen i øvelse 6 bruker også dette unike navnet for å unngå forveksling med modellkatalogens `qwen3-0.6b` modell.

#### Trinn 3: Kontroller konfigurasjonen

Åpne `models/qwen3/inference_model.json` og bekreft at den inneholder feltet `Name` . Modellens tokeniserings- og chat-mal-filer er separate fra disse metadataene.

---

### Øvelse 5: Kontroller mappestrukturen til modellen

Model builder plasserer alle kompilerte filer direkte i utdatamappen du anga. Kontroller at den endelige strukturen ser riktig ut:

```bash
ls models/qwen3
```

Mappen kan inneholde filer som disse; navn og støttefiler avhenger av model builder og modellen:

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

CLI-et krever en kompatibel mappe som inneholder `genai_config.json` og modellressursene.

---

### Øvelse 6: Registrer modellen med CLI-et

Registrer den kompilerte mappen med en egen modell-ID. Registreringen peker på de eksisterende filene; den kopierer dem ikke til hurtigbufferen:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Undersøk den registrerte modellen:

```bash
foundry model info qwen3-workshop:1
```

La den kompilerte mappen være på plass så lenge registreringen er i bruk. `foundry cache cd` endrer hurtigbuffermappen; den registrerer ikke en modell.

---

### Øvelse 7: Kjør den egendefinerte modellen med CLI-et

Start en interaktiv chatøkt med modell-ID-en du registrerte:

```bash
foundry run qwen3-workshop:1 --verbose
```

Flagget `--verbose` viser ytterligere diagnostikkinformasjon, noe som er nyttig når du tester en egendefinert modell for første gang. Hvis modellen lastes inn, ser du en interaktiv ledetekst. Prøv noen meldinger:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Skriv `exit` eller trykk `Ctrl+C` for å avslutte økten.

> **Feilsøking:** Hvis modellen ikke lastes inn, kontroller følgende:
> - `genai_config.json` -filen ble generert av modellbyggeren.
> - Den kompilerte mappen ligger fortsatt på banen som ble sendt til `foundry model register`.
> - ONNX-modellfilene ligger i riktig katalog.
> - Du har nok tilgjengelig RAM til modellen, kjøretiden og den valgte kjøringsleverandøren.
> - Hvis modellen sender ut `<think>...</think>` -tagger, kan du se modellens dokumentasjon og chatmal for innstillinger for tenking som støttes.

---

### Øvelse 8: Spør den egendefinerte modellen via REST API

Hvis du avsluttet den interaktive økten i øvelse 7, er det ikke sikkert at modellen fortsatt er lastet inn. Start Foundry Local-tjenesten og last inn modellen først:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Kontroller hvilken port tjenesten kjører på:

```bash
foundry server status
```

Send deretter en forespørsel (bytt ut `5273` med den faktiske porten din hvis den er en annen):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Merknad for Windows:** Kommandoen `curl` ovenfor bruker bash-syntaks. I Windows bruker du PowerShell- `Invoke-RestMethod` cmdleten nedenfor i stedet.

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

### Øvelse 9: Bruk den egendefinerte modellen med OpenAI SDK

Du kan koble til den egendefinerte modellen med nøyaktig den samme OpenAI SDK-koden som du brukte for de innebygde modellene (se [Del 3](part3-sdk-and-apis.md)). Den eneste forskjellen er modellnavnet.

Bytt ut `5273` i hvert eksempel med porten som ble rapportert av `foundry server status` i øvelse 8. La tjenesten kjøre, og sørg for at den registrerte modellen er lastet inn mens du sender forespørselen.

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

> **Viktig poeng:** Kompatible, registrerte modeller bruker samme lokale API. Ulike modeller kan støtte forskjellige funksjoner og forespørselsparametere.

---

### Øvelse 10: Test den egendefinerte modellen med Foundry Local SDK

CLI-registrering og en SDK-administrert modellkatalog er to separate måter å finne en egendefinert modell på. Hvis du vil utforske inferens som administreres av SDK-en, kan du bruke eksemplene i Python, JavaScript eller C# i [den gjeldende kompileringsveiledningen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Angi SDK-ens modellbufferkatalog til **overordnet mappe** for den kompilerte modellkatalogen, velg `qwen3-workshop:1` blant de bufrede modellene, og last den ut etter bruk. Eksemplene i veiledningen bruker et annet modellnavn og en annen bane, så tilpass begge til denne øvelsen. Oppdagelse via SDK-bufferen og konverteringen av Qwen3 er ikke validert på nytt fra ende til ende for denne workshopen.

---

## Velge en modell for kompilering

Qwen3-0.6B brukes som referanseeksempel i denne øvelsen fordi modellen er liten, kompileres raskt og er fritt tilgjengelig under Apache 2.0-lisensen. Du kan imidlertid kompilere mange andre modeller. Her er noen forslag:

| Modell | Hugging Face-ID | Parametere | Lisens | Merknader |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Svært liten, kompileres raskt, egnet for testing |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Bedre kvalitet, kompileres fortsatt raskt |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Høy kvalitet, krever mer RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Krever at du godtar lisensen på Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Høy kvalitet, større nedlasting og lengre kompilering |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Finnes allerede i Foundry Local-katalogen (nyttig for sammenligning) |

> **Påminnelse om lisens:** Kontroller alltid modellens lisens på Hugging Face før du bruker den. Noen modeller (som Llama) krever at du godtar en lisensavtale og autentiserer deg med `huggingface-cli login` før nedlasting.

---

## Begreper: Når bør du bruke egendefinerte modeller?

| Scenario | Hvorfor kompilere selv? |
|----------|----------------------|
| **En modell du trenger, finnes ikke i katalogen** | Foundry Local-katalogen er kuratert. Hvis modellen du ønsker, ikke er oppført, kan du kompilere den selv. |
| **Finjusterte modeller** | Hvis du har finjustert en modell med domenespesifikke data, må du kompilere dine egne modellvekter. |
| **Spesifikke krav til kvantisering** | Det kan hende du ønsker en presisjons- eller kvantiseringsstrategi som avviker fra standardinnstillingen i katalogen. |
| **Nyere modellversjoner** | Når en ny modell lanseres på Hugging Face, er den kanskje ennå ikke med i Foundry Local-katalogen. Hvis du kompilerer den selv, får du tilgang til den umiddelbart. |
| **Forskning og eksperimentering** | Prøv ulike modellarkitekturer, størrelser eller konfigurasjoner lokalt før du forplikter deg til et valg for produksjon. |

---

## Oppsummering

I denne øvelsen lærte du hvordan du kan:

| Trinn | Hva du gjorde |
|------|-------------|
| 1 | Installerte ONNX Runtime GenAI-modellbyggeren |
| 2 | Kompilerte `Qwen/Qwen3-0.6B` fra Hugging Face til en optimalisert ONNX-modell |
| 3 | Opprettet modellmetadata for oppdagelse via SDK-bufferen |
| 4 | Registrerte den kompilerte modellen med CLI |
| 5 | Kjørte interaktiv chat med den egendefinerte modellen via CLI |
| 6 | Sendte forespørsler til modellen via det OpenAI-kompatible REST API-et |
| 7 | Koblet til fra Python, JavaScript og C# med OpenAI SDK |
| 8 | Utforsket de gjeldende SDK-eksemplene for egendefinerte modeller |

Kompatible modeller krever en arkitektur som støttes, ONNX Runtime GenAI-ressurser og riktig konfigurasjon. Det OpenAI-kompatible API-et gjør det mulig for klienter å bruke en registrert modell via den lokale tjenesten.

---

## Viktige punkter

| Begrep | Detaljer |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Konverterer Hugging Face-modeller til ONNX-format med kvantisering i én enkelt kommando |
| ONNX-format | Foundry Local krever ONNX-modeller med ONNX Runtime GenAI-konfigurasjon |
| Chatmaler | Modellens tokenizer og mal beskriver hvordan ledetekster skal formateres |
| Maskinvaremål | Kompiler for CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU)eller WebGPU, avhengig av maskinvaren din |
| Kvantisering | Lavere presisjon (int4) reduserer størrelsen og øker hastigheten på bekostning av noe nøyaktighet; fp16 opprettholder høy kvalitet på GPU-er |
| API-kompatibilitet | Egendefinerte modeller bruker det samme OpenAI-kompatible API-et som innebygde modeller |
| Foundry Local SDK | Konfigurer SDK-ens buffer eller lokale katalog for å finne en egendefinert modell |

---

## Videre lesning

| Ressurs | Lenke |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Veiledning for egendefinerte modeller i Foundry Local | [Kompiler modeller for Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3-modellfamilien | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive-dokumentasjon | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Neste steg

Fortsett til [Del 11: Verktøykall med lokale modeller](part11-tool-calling.md) for å lære hvordan du aktiverer lokale modeller slik at de kan kalle eksterne funksjoner.

[← Del 9: Whisper-tale-til-tekst](part9-whisper-voice-transcription.md) | [Del 11: Verktøykall →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->