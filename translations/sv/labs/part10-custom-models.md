![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 10: Använda anpassade modeller eller Hugging Face-modeller med Foundry Local

> **Mål:** Utforska hur du kompilerar en kompatibel Hugging Face-modell till ONNX-format, registrerar den med Foundry Local och använder CLI:n och ett OpenAI-kompatibelt API.

## Översikt

Foundry Local levereras med en katalog över förkompilerade modeller, men du är inte begränsad till den listan. Vissa språkmodeller som finns på [Hugging Face](https://huggingface.co/) eller lagras lokalt som PyTorch / Safetensors-format kan konverteras till en kompatibel ONNX Runtime GenAI-modell. Stödet beror på modellarkitekturen, konverteringsverktygen och målmaskinvaran.

Övningarna nedan utforskar **ONNX Runtime GenAI Model Builder**. Microsoft dokumenterar även [Olive för modellkompilering](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) och rekommenderar att du kontrollerar de aktuella modellspecifika instruktionerna. Konverteringskommandon och arkitekturer som stöds kan ändras mellan versioner.

Det här labbet använder **Qwen/Qwen3-0.6B** från Hugging Face som exempel. Exemplet kräver att modellen hämtas och har inte validerats på nytt med alla aktuella versioner av model builder. Om konverteringen misslyckas kan du läsa den aktuella [kompileringsguiden för Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) och modellens instruktioner innan du fortsätter.

---

## Lärandemål

När du är klar med labbet kan du:

- Förklara varför kompilering av anpassade modeller är användbart och när det kan behövas
- Installera ONNX Runtime GenAI model builder
- Kompilera en Hugging Face-modell till optimerat ONNX-format med ett enda kommando
- Förstå de viktigaste kompileringsparametrarna (körningsleverantör, precision)
- Skapa modellmetadata för identifiering i SDK-cachen
- Registrera en kompatibel kompilerad modell med Foundry Local CLI
- Köra inferens med den anpassade modellen via CLI:n, REST API och OpenAI SDK

---

## Förutsättningar

| Krav | Information |
|-------------|---------|
| **Foundry Local CLI** | Installerad och tillgänglig i din `PATH` ([Del 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Workshoppens Python-versioner som stöds; model builder har också egna versionskrav |
| **pip** | Pakethanterare för Python |
| **Diskutrymme** | Minst 5 GB ledigt utrymme för käll- och kompilerade modellfiler |
| **Hugging Face-konto** | För vissa modeller måste du godkänna en licens innan du kan hämta dem. Qwen3-0.6B använder Apache 2.0-licensen och är fritt tillgänglig. |

---

## Miljökonfiguration

Modellkompilering kräver flera stora Python-paket (PyTorch, ONNX Runtime GenAI, Transformers). Skapa en särskild virtuell miljö så att de inte påverkar systemets Python-installation eller andra projekt.

```bash
# From the repository root
python -m venv .venv
```

Aktivera miljön:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Uppgradera pip för att undvika problem med beroendelösning:

```bash
python -m pip install --upgrade pip
```

> **Tips:** Om du redan har en `.venv` från tidigare labb kan du återanvända den. Se bara till att den är aktiverad innan du fortsätter.

---

## Begrepp: kompileringskedjan

Foundry Local kräver modeller i ONNX-format med ONNX Runtime GenAI-konfiguration. De flesta modeller med öppen källkod på Hugging Face distribueras som PyTorch- eller Safetensors-vikter, så de måste konverteras.

![Kompileringskedja för anpassade modeller](../../../images/custom-model-pipeline.svg)

### Vad gör model builder?

1. **Hämtar** källmodellen från Hugging Face (eller läser den från en lokal sökväg).
2. **Konverterar** PyTorch- eller / Safetensors-vikterna till ONNX-format.
3. **Kvantiserar** modellen till en lägre precision (till exempel int4) för att minska minnesanvändningen och öka genomströmningen.
4. **Skapar** ONNX Runtime GenAI-konfigurationen (`genai_config.json`), chattmallen (`chat_template.jinja`)och alla tokenizerfiler så att Foundry Local kan läsa in modellen och tillhandahålla den.

### ONNX Runtime GenAI Model Builder jämfört med Microsoft Olive

Du kan stöta på hänvisningar till **Microsoft Olive** som ett alternativt verktyg för modelloptimering. Båda verktygen kan skapa ONNX-modeller, men de har olika syften och olika avvägningar:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Paket** | `onnxruntime-genai` | `olive-ai` |
| **Huvudsyfte** | Konvertera och kvantisera generativa AI-modeller för inferens med ONNX Runtime GenAI | Ramverk för modelloptimering från början till slut som stöder många bakändar och maskinvarumål |
| **Användarvänlighet** | Ett kommando – konvertering och kvantisering i ett steg | Arbetsflödesbaserat – konfigurerbara pipelines med flera pass och YAML/JSON |
| **Utdataformat** | ONNX Runtime GenAI-format | Generisk ONNX, ONNX Runtime GenAI eller andra format beroende på arbetsflödet |
| **Maskinvarumål** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN med flera |
| **Kvantiseringsalternativ** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 samt grafoptimeringar och justering per lager |
| **Modellomfattning** | Generativa AI-modeller (LLM:er, SLM:er) | Alla modeller som kan konverteras till ONNX (datorseende, NLP, ljud, multimodalt) |
| **Lämpar sig bäst för** | Snabb kompilering av en enskild modell för lokal inferens | Produktionspipelines som kräver finkornig kontroll över optimeringen |
| **Beroendeavtryck** | Måttligt (PyTorch, Transformers, ONNX Runtime) | Större (lägger till Olive-ramverket och valfria tillägg per arbetsflöde) |
| **Integration med Foundry Local** | Kräver kompatibla resurser och registrering | Beror på det valda receptet och utdataformatet |

> **Obs:** Utdata från Model Builder och stöd för maskinvara varierar beroende på version och modell. Den aktuella [kompileringsguiden för Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) använder Olive; kontrollera den och [Olive-dokumentationen](https://microsoft.github.io/Olive/) för en uppdaterad konverteringsmetod. Receptlagringsplatsen som länkas från kompileringsguiden var inte tillgänglig när den kontrollerades.

> **Obs:** Qwen3-konverteringen och den efterföljande registreringen i det här labbet har inte validerats på nytt från början till slut med de aktuella verktygen. Om de misslyckas använder du den aktuella kompileringsguiden för Foundry Local och ett recept som stöds.

---

## Labbövningar

### Övning 1: Installera ONNX Runtime GenAI Model Builder

Installera ONNX Runtime GenAI-paketet, som innehåller verktyget model builder:

```bash
pip install onnxruntime-genai
```

Verifiera installationen genom att kontrollera att model builder är tillgängligt:

```bash
python -m onnxruntime_genai.models.builder --help
```

Du bör se hjälputdata med parametrar som `-m` (modellnamn), `-o` (sökväg för utdata), `-p` (precision), och `-e` (körningsleverantör).

> **Obs:** Model Builder är beroende av PyTorch, Transformers, ONNX IR och andra paket. Själva paketet `onnxruntime-genai` installerar kanske inte dessa beroenden för model builder. Om hjälpkommandot rapporterar en saknad modul installerar du de nödvändiga beroendena från en godkänd paketkälla och försöker igen.

Hämta endast modeller från källor du litar på och kontrollera deras licenser. Alternativet `hf_remote=true` i model builder tillåter körning av kod som tillhandahålls med modellen; låt det vara inaktiverat om du inte har granskat och litar på koden. Se [dokumentationen för model builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Övning 2: Kompilera Qwen3-0.6B för CPU

Kör följande kommando för att hämta Qwen3-0.6B-modellen från Hugging Face och kompilera den för CPU-inferens med int4-kvantisering:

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

#### Vad varje parameter gör

| Parameter | Syfte | Använt värde |
|-----------|---------|------------|
| `-m` | Hugging Face-modellens ID eller en lokal katalogsökväg | `Qwen/Qwen3-0.6B` |
| `-o` | Katalog där den kompilerade ONNX-modellen sparas | `models/qwen3` |
| `-p` | Kvantiseringsprecision som används vid kompileringen | `int4` |
| `-e` | Körningsleverantör för ONNX Runtime (målmaskinvara) | `cpu` |
| `--extra_options hf_token=false` | Hoppar över autentisering med Hugging Face (fungerar bra för offentliga modeller) | `hf_token=false` |

Kompileringstid och minnesanvändning beror på maskinvaran, modellen och versionen av model builder.

När kommandot har slutförts bör du se en `models/qwen3` katalog som innehåller de kompilerade modellfilerna. Verifiera utdata:

```bash
ls models/qwen3
```

Kontrollera om det finns `genai_config.json`, ONNX-modellresurser och tokenizerkonfiguration. Namn och stödfiler kan variera mellan modeller och versioner av model builder.

---

### Övning 3: Kompilera för GPU (Valfritt)

Om du har en NVIDIA-GPU med CUDA-stöd kan du kompilera en GPU-optimerad variant för snabbare inferens:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Obs:** GPU-kompilering kräver `onnxruntime-gpu` och en fungerande CUDA-installation. Om dessa saknas rapporterar model builder ett fel. Du kan hoppa över den här övningen och fortsätta med CPU-varianten.

#### Referens för maskinvaruspecifik kompilering

| Mål | Körningsleverantör (`-e`) | Rekommenderad precision (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA-GPU | `cuda` | `fp16` eller `int4` |
| DirectML (Windows-GPU) | `dml` | `fp16` eller `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Avvägningar för precision

| Precision | Storlek | Att tänka på |
|-----------|------|----------------|
| `fp32` | Större | Utgångspunkt; jämför på din maskinvara |
| `fp16` | Mindre än fp32 | Passar ofta för GPU-maskinvara som stöds |
| `int8` | Mindre vikter | Mät kvalitet och hastighet för din modell |
| `int4` | Mindre vikter | Mät kvalitet och hastighet för din modell |

Kvantiserings påverkan på kvalitet och prestanda kan variera mellan modeller och enheter. Jämför alternativen som stöds av din modell och körningsleverantör.

För konfigurationer med CUDA-stöd exponerar model builder också `--extra_options use_cuda_bf16=true` för BF16-indata- och utdatatyp. Se [referensen för model builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) för begränsningar för modeller och versioner; BF16 är inte en universell ersättning för `-p` värdena ovan.

---

### Övning 4: Granska modellkonfigurationen

Den kompilerade katalogen bör innehålla `genai_config.json` samt modellens tokenizer- och chattmallfiler. De exakta filerna och mallformatet beror på modellen och konverteringsverktyget. Kontrollera den [aktuella kompileringsguiden](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) om utdata skiljer sig åt.

#### Steg 1: Granska kompilerade utdata

Lista innehållet i katalogen för den kompilerade modellen:

```bash
ls models/qwen3
```

Kontrollera om det finns genererade ONNX-resurser, `genai_config.json`och tokenizerfiler. En separat fil för chattmallen kanske inte finns.

#### Steg 2: Skapa metadata för identifiering i SDK-cachen

Den aktuella kompileringsguiden använder en `inference_model.json` fil för att namnge en kompilerad modell så att den kan identifieras i SDK-cachen. Skapa ett Python-skript med namnet `generate_model_metadata.py` **i lagringsplatsens rotkatalog**:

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

Kör skriptet från lagringsplatsens rotkatalog:

```bash
python generate_model_metadata.py
```

Filen `Name` identifierar den kompilerade modellen i SDK-cacheexemplet. CLI-registreringen i övning 6 använder också detta unika namn för att undvika att förväxla den med modellen i katalogen `qwen3-0.6b` .

#### Steg 3: Verifiera konfigurationen

Öppna `models/qwen3/inference_model.json` och bekräfta att den innehåller fältet `Name` . Modellens tokenizer- och chattmallfiler är separata från dessa metadata.

---

### Övning 5: Verifiera modellkatalogens struktur

Model Builder placerar alla kompilerade filer direkt i den utdatakatalog du angav. Kontrollera att den slutliga strukturen ser korrekt ut:

```bash
ls models/qwen3
```

Katalogen kan innehålla filer som dessa; namn och stödtillgångar beror på model builder och modellen:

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

CLI:n kräver en kompatibel katalog som innehåller `genai_config.json` och dess modellresurser.

---

### Övning 6: Registrera modellen med CLI:n

Registrera den kompilerade mappen med ett unikt modell-ID. Registreringen hänvisar till de befintliga filerna; den kopierar dem inte till cachen:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Granska den registrerade modellen:

```bash
foundry model info qwen3-workshop:1
```

Låt den kompilerade katalogen ligga kvar medan registreringen används. `foundry cache cd` ändrar cachekatalogen; det registrerar inte en modell.

---

### Övning 7: Kör den anpassade modellen med CLI:n

Starta en interaktiv chattsession med det modell-ID som du registrerade:

```bash
foundry run qwen3-workshop:1 --verbose
```

Flaggan `--verbose` visar ytterligare diagnostikinformation, vilket är användbart när du testar en anpassad modell för första gången. Om modellen läses in utan problem visas en interaktiv prompt. Prova att skicka några meddelanden:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Skriv `exit` eller tryck på `Ctrl+C` för att avsluta sessionen.

> **Felsökning:** Om modellen inte läses in kontrollerar du följande:
> - `genai_config.json` filen har skapats av modellbyggaren.
> - Den kompilerade mappen finns fortfarande på sökvägen som skickades till `foundry model register`.
> - ONNX-modellfilerna finns i rätt katalog.
> - Du har tillräckligt med tillgängligt RAM-minne för modellen, körningen och den valda körningsprovidern.
> - Om modellen genererar `<think>...</think>` taggar kontrollerar du modellspecifik dokumentation och chattmallen för inställningar för resonemang som stöds.

---

### Övning 8: Skicka en fråga till den anpassade modellen via REST API

Om du avslutade den interaktiva sessionen i övning 7 kanske modellen inte längre är inläst. Starta Foundry Local-tjänsten och läs först in modellen:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Kontrollera vilken port tjänsten körs på:

```bash
foundry server status
```

Skicka sedan en begäran (ersätt `5273` med den faktiska porten om den skiljer sig):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Obs! Windows:** Kommandot `curl` ovan använder bash-syntax. I Windows använder du PowerShell-cmdleten `Invoke-RestMethod` nedan i stället.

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

### Övning 9: Använd den anpassade modellen med OpenAI SDK

Du kan ansluta till din anpassade modell med exakt samma OpenAI SDK-kod som du använde för de inbyggda modellerna (se [del 3](part3-sdk-and-apis.md)). Den enda skillnaden är modellnamnet.

Ersätt `5273` i varje exempel med porten som rapporterades av `foundry server status` i övning 8. Låt tjänsten vara igång och håll den registrerade modellen inläst medan du skickar begäran.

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

> **Viktig punkt:** Kompatibla registrerade modeller använder samma lokala API. Olika modeller kan ha stöd för olika funktioner och parametrar i begäranden.

---

### Övning 10: Testa den anpassade modellen med Foundry Local SDK

Registrering via CLI och en SDK-hanterad modellkatalog är två separata sätt att hitta en anpassad modell. Om du vill utforska SDK-hanterad inferens använder du exemplen för Python, JavaScript eller C# i den [aktuella kompileringsguiden](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Ange SDK:ns katalog för modellcache till den **överordnade** katalogen för din kompilerade modell, välj `qwen3-workshop:1` bland de cachade modellerna och läs ur modellen när du är klar. Exemplen i guiden använder ett annat modellnamn och en annan sökväg, så anpassa båda för den här övningen. Cacheupptäckt via SDK:n och konverteringen av Qwen3 har inte validerats på nytt från början till slut för den här workshopen.

---

## Välja en modell att kompilera

Qwen3-0.6B används som referensexempel i den här labben eftersom modellen är liten, snabb att kompilera och fritt tillgänglig under Apache 2.0-licensen. Du kan dock kompilera många andra modeller. Här är några förslag:

| Modell | Hugging Face-ID | Parametrar | Licens | Kommentarer |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Mycket liten, snabb kompilering, bra för testning |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Bättre kvalitet, fortfarande snabb att kompilera |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Hög kvalitet, kräver mer RAM-minne |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Du måste godkänna licensen på Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Hög kvalitet, större nedladdning och längre kompilering |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Finns redan i Foundry Local-katalogen (användbar för jämförelse) |

> **Påminnelse om licenser:** Kontrollera alltid modellens licens på Hugging Face innan du använder den. Vissa modeller (som Llama) kräver att du godkänner ett licensavtal och autentiserar dig med `huggingface-cli login` innan de laddas ned.

---

## Begrepp: När ska anpassade modeller användas?

| Scenario | Varför kompilera en egen modell? |
|----------|----------------------|
| **En modell du behöver finns inte i katalogen** | Foundry Local-katalogen är noggrant utvald. Om modellen du vill ha inte finns med kan du kompilera den själv. |
| **Finjusterade modeller** | Om du har finjusterat en modell med domänspecifika data behöver du kompilera dina egna vikter. |
| **Särskilda krav på kvantisering** | Du kanske vill använda en precision eller kvantiseringsstrategi som skiljer sig från standardalternativet i katalogen. |
| **Nyare modellversioner** | När en ny modell släpps på Hugging Face kanske den ännu inte finns i Foundry Local-katalogen. Om du kompilerar den själv får du omedelbar tillgång till den. |
| **Forskning och experiment** | Prova olika modellarkitekturer, storlekar eller konfigurationer lokalt innan du bestämmer dig för ett produktionsalternativ. |

---

## Sammanfattning

I den här labben har du lärt dig att:

| Steg | Vad du gjorde |
|------|-------------|
| 1 | Installerade ONNX Runtime GenAI model builder |
| 2 | Kompilerade `Qwen/Qwen3-0.6B` från Hugging Face till en optimerad ONNX-modell |
| 3 | Skapade modellmetadata för upptäckt i SDK-cachen |
| 4 | Registrerade den kompilerade modellen med CLI |
| 5 | Körde interaktiv chatt med den anpassade modellen via CLI |
| 6 | Skickade frågor till modellen via det OpenAI-kompatibla REST API:et |
| 7 | Anslöt från Python, JavaScript och C# med OpenAI SDK |
| 8 | Utforskade de aktuella SDK-exemplen för anpassade modeller |

Kompatibla modeller kräver en arkitektur som stöds, ONNX Runtime GenAI-resurser och lämplig konfiguration. Det OpenAI-kompatibla API:et gör det möjligt för klienter att använda en registrerad modell via den lokala tjänsten.

---

## Viktiga lärdomar

| Begrepp | Detalj |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Konverterar Hugging Face-modeller till ONNX-format med kvantisering i ett enda kommando |
| ONNX-format | Foundry Local kräver ONNX-modeller med ONNX Runtime GenAI-konfiguration |
| Chattmallar | Modellens tokenizer och mall beskriver hur promptar ska formateras |
| Hårdvarumål | Kompilera för CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU)eller WebGPU, beroende på din hårdvara |
| Kvantisering | Lägre precision (int4) minskar storleken och förbättrar hastigheten på bekostnad av viss noggrannhet; fp16 behåller hög kvalitet på GPU:er |
| API-kompatibilitet | Anpassade modeller använder samma OpenAI-kompatibla API som inbyggda modeller |
| Foundry Local SDK | Konfigurera SDK:ns cache eller lokala katalog för att hitta en anpassad modell |

---

## Vidare läsning

| Resurs | Länk |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Guide för anpassade modeller i Foundry Local | [Kompilera modeller för Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Modellfamiljen Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Dokumentation för Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Nästa steg

Fortsätt till [Del 11: Verktygsanrop med lokala modeller](part11-tool-calling.md) om du vill lära dig hur du aktiverar anrop till externa funktioner från dina lokala modeller.

[← Del 9: Rösttranskribering med Whisper](part9-whisper-voice-transcription.md) | [Del 11: Verktygsanrop →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->