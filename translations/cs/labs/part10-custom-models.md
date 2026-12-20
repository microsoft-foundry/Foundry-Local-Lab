![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Část 10: Používání vlastních modelů nebo modelů Hugging Face s Foundry Local

> **Cíl:** Prozkoumejte, jak zkompilovat kompatibilní model Hugging Face do formátu ONNX, zaregistrovat jej ve Foundry Local a používat CLI a API kompatibilní s OpenAI.

## Přehled

Foundry Local se dodává s katalogem předkompilovaných modelů, ale nejste omezeni pouze na tento seznam. Některé jazykové modely dostupné na [Hugging Face](https://huggingface.co/) nebo lokálně uložené ve formátu PyTorch / Safetensors lze převést na kompatibilní model ONNX Runtime GenAI. Podpora závisí na architektuře modelu, nástrojích pro konverzi a cílovém hardwaru.

Následující cvičení se věnují nástroji **ONNX Runtime GenAI Model Builder**. Microsoft také dokumentuje [nástroj Olive pro kompilaci modelů](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) a doporučuje ověřit aktuální recepty pro konkrétní modely. Příkazy pro konverzi a podporované architektury se mohou mezi jednotlivými vydáními lišit.

Tato praktická lekce používá jako příklad model **Qwen/Qwen3-0.6B** z Hugging Face. Příklad vyžaduje stažení modelu a nebyl znovu ověřen se všemi aktuálními verzemi nástroje Model Builder. Pokud se konverze nezdaří, přečtěte si aktuální [průvodce kompilací pro Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) a recept pro daný model, než budete pokračovat.

---

## Cíle výuky

Na konci této praktické lekce budete umět:

- Vysvětlit, proč je kompilace vlastních modelů užitečná a kdy ji můžete potřebovat
- Nainstalovat nástroj ONNX Runtime GenAI Model Builder
- Zkompilovat model Hugging Face do optimalizovaného formátu ONNX jediným příkazem
- Porozumět hlavním parametrům kompilace (poskytovatel provádění, přesnost)
- Vytvořit metadata pro vyhledávání v mezipaměti SDK
- Zaregistrovat kompatibilní zkompilovaný model pomocí CLI Foundry Local
- Spouštět odvozování s vlastním modelem pomocí CLI, REST API a OpenAI SDK

---

## Předpoklady

| Požadavek | Podrobnosti |
|-------------|---------|
| **CLI Foundry Local** | Nainstalováno podle pokynů v části `PATH` ([Část 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Rozsah verzí Pythonu podporovaný workshopem; samotný nástroj Builder má také vlastní požadavky na verzi |
| **pip** | Správce balíčků Pythonu |
| **Místo na disku** | Alespoň 5 GB volného místa pro zdrojové soubory a soubory zkompilovaného modelu |
| **Účet Hugging Face** | U některých modelů je před stažením nutné přijmout licenční podmínky. Qwen3-0.6B používá licenci Apache 2.0 a je volně dostupný. |

---

## Nastavení prostředí

Kompilace modelu vyžaduje několik rozsáhlých balíčků Pythonu (PyTorch, ONNX Runtime GenAI, Transformers). Vytvořte vyhrazené virtuální prostředí, aby tyto balíčky neovlivňovaly systémový Python ani jiné projekty.

```bash
# From the repository root
python -m venv .venv
```

Aktivujte prostředí:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Aktualizujte pip, abyste předešli problémům s řešením závislostí:

```bash
python -m pip install --upgrade pip
```

> **Tip:** Pokud už máte prostředí `.venv` z předchozích praktických lekcí, můžete ho znovu použít. Před pokračováním se jen ujistěte, že je aktivované.

---

## Koncept: proces kompilace

Foundry Local vyžaduje modely ve formátu ONNX s konfigurací ONNX Runtime GenAI. Většina open source modelů na Hugging Face se distribuuje jako váhy PyTorch nebo Safetensors, a proto je nutné provést konverzi.

![Proces kompilace vlastního modelu](../../../images/custom-model-pipeline.svg)

### Co nástroj Model Builder dělá?

1. **Stáhne** zdrojový model z Hugging Face (nebo jej načte z místní cesty).
2. **Převede** váhy PyTorch / nebo Safetensors do formátu ONNX.
3. **Kvantizuje** model na nižší přesnost (například int4,) aby snížil využití paměti a zvýšil propustnost.
4. **Vygeneruje** konfiguraci ONNX Runtime GenAI (`genai_config.json`), šablonu chatu (`chat_template.jinja`)a všechny soubory tokenizéru, aby Foundry Local mohl model načíst a obsluhovat.

### ONNX Runtime GenAI Model Builder versus Microsoft Olive

Můžete narazit na zmínky o nástroji **Microsoft Olive** jako alternativním nástroji pro optimalizaci modelů. Oba nástroje mohou vytvářet modely ONNX, ale slouží k různým účelům a mají odlišné kompromisy:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Balíček** | `onnxruntime-genai` | `olive-ai` |
| **Hlavní účel** | Převod a kvantizace generativních modelů AI pro odvozování pomocí ONNX Runtime GenAI | Komplexní framework pro optimalizaci modelů podporující mnoho backendů a hardwarových cílů |
| **Snadnost použití** | Jediný příkaz — převod a kvantizace v jednom kroku | Pracovní postup založený na konfigurovatelných vícekrokových sekvencích s YAML/JSON |
| **Výstupní formát** | Formát ONNX Runtime GenAI | Obecný formát ONNX, ONNX Runtime GenAI nebo jiné formáty podle pracovního postupu |
| **Hardwarové cíle** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN a další |
| **Možnosti kvantizace** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 a také optimalizace grafu a ladění po vrstvách |
| **Rozsah modelů** | Modely generativní AI (LLM, SLM) | Libovolný model, který lze převést do ONNX (počítačové vidění, NLP, zvuk, multimodalita) |
| **Nejvhodnější pro** | Rychlou kompilaci jednoho modelu pro lokální odvozování | Produkční pracovní postupy vyžadující podrobnou kontrolu optimalizace |
| **Rozsah závislostí** | Střední (PyTorch, Transformers, ONNX Runtime) | Větší (zahrnuje framework Olive a volitelné doplňky podle pracovního postupu) |
| **Integrace s Foundry Local** | Vyžaduje kompatibilní prostředky a registraci | Závisí na vybraném receptu a výstupním formátu |

> **Poznámka:** Výstup nástroje Model Builder a podpora hardwaru se liší podle verze a modelu. Aktuální [průvodce kompilací pro Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) používá Olive; podívejte se do něj i do [dokumentace k Olive](https://microsoft.github.io/Olive/) kde najdete aktuální postup konverze. Úložiště s recepty odkazované v průvodci kompilací nebylo při kontrole dostupné.

> **Poznámka:** Převod modelu Qwen3 a jeho následná registrace v této praktické lekci nebyly znovu ověřeny od začátku do konce s aktuálními nástroji. Pokud selžou, použijte aktuálního průvodce kompilací pro Foundry Local a jím podporovaný recept.

---

## Praktická cvičení

### Cvičení 1: Instalace nástroje ONNX Runtime GenAI Model Builder

Nainstalujte balíček ONNX Runtime GenAI, který obsahuje nástroj Model Builder:

```bash
pip install onnxruntime-genai
```

Ověřte instalaci kontrolou, zda je nástroj Model Builder dostupný:

```bash
python -m onnxruntime_genai.models.builder --help
```

Měl by se zobrazit výstup nápovědy se seznamem parametrů, jako jsou `-m` (název modelu), `-o` (výstupní cesta), `-p` (přesnost)a `-e` (poskytovatel provádění).

> **Poznámka:** Nástroj Model Builder závisí na PyTorch, Transformers, ONNX IR a dalších balíčcích. Samotný balíček `onnxruntime-genai` nemusí tyto závislosti nástroje Builder nainstalovat. Pokud příkaz nápovědy oznámí chybějící modul, nainstalujte požadované závislosti z vámi schváleného zdroje balíčků a zkuste to znovu.

Modely stahujte pouze z důvěryhodných zdrojů a ověřte si jejich licence. Volba nástroje Builder `hf_remote=true` umožňuje spouštět kód dodaný modelem; ponechte ji vypnutou, pokud jste tento kód nezkontrolovali a nedůvěřujete mu. Viz [dokumentace k nástroji Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Cvičení 2: Kompilace modelu Qwen3-0.6B pro CPU

Spuštěním následujícího příkazu stáhněte model Qwen3-0.6B z Hugging Face a zkompilujte jej pro odvozování na CPU s kvantizací int4:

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

#### Význam jednotlivých parametrů

| Parametr | Účel | Použitá hodnota |
|-----------|---------|------------|
| `-m` | ID modelu Hugging Face nebo cesta k místnímu adresáři | `Qwen/Qwen3-0.6B` |
| `-o` | Adresář, do kterého se uloží zkompilovaný model ONNX | `models/qwen3` |
| `-p` | Přesnost kvantizace použitá při kompilaci | `int4` |
| `-e` | Poskytovatel provádění ONNX Runtime (cílový hardware) | `cpu` |
| `--extra_options hf_token=false` | Přeskočí ověřování Hugging Face (vhodné pro veřejné modely) | `hf_token=false` |

Doba kompilace a využití paměti závisí na hardwaru, modelu a verzi nástroje Builder.

Po dokončení příkazu by se měl zobrazit adresář `models/qwen3` obsahující soubory zkompilovaného modelu. Ověřte výstup:

```bash
ls models/qwen3
```

Zkontrolujte, zda obsahuje `genai_config.json`, prostředky modelu ONNX a konfiguraci tokenizéru. Názvy i doprovodné soubory se mohou lišit podle modelu a verze nástroje Builder.

---

### Cvičení 3: Kompilace pro GPU (Volitelné)

Pokud máte GPU NVIDIA s podporou CUDA, můžete zkompilovat variantu optimalizovanou pro GPU, která umožní rychlejší odvozování:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Poznámka:** Kompilace pro GPU vyžaduje `onnxruntime-gpu` a funkční instalaci CUDA. Pokud nejsou k dispozici, nástroj Model Builder ohlásí chybu. Toto cvičení můžete přeskočit a pokračovat s variantou pro CPU.

#### Přehled kompilace pro konkrétní hardware

| Cíl | Poskytovatel provádění (`-e`) | Doporučená přesnost (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU NVIDIA | `cuda` | `fp16` nebo `int4` |
| DirectML (GPU Windows) | `dml` | `fp16` nebo `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Kompromisy při volbě přesnosti

| Přesnost | Velikost | Poznámky |
|-----------|------|----------------|
| `fp32` | Větší | Referenční hodnota; porovnejte na svém hardwaru |
| `fp16` | Menší než fp32 | Často vhodné pro podporovaný hardware GPU |
| `int8` | Menší váhy | Změřte kvalitu a rychlost svého modelu |
| `int4` | Menší váhy | Změřte kvalitu a rychlost svého modelu |

Kvantizace může u různých modelů a zařízení ovlivnit kvalitu a výkon odlišně. Otestujte možnosti podporované vaším modelem a poskytovatelem provádění.

Pro podporované konfigurace CUDA nástroj Builder zpřístupňuje také možnost `--extra_options use_cuda_bf16=true` pro vstupní a výstupní typy BF16. Omezení týkající se modelů a verzí najdete v [referenční příručce nástroje Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) ; BF16 není univerzální náhradou za hodnoty `-p` uvedené výše.

---

### Cvičení 4: Kontrola konfigurace modelu

Zkompilovaný adresář by měl obsahovat `genai_config.json` a soubory tokenizéru a šablony chatu daného modelu. Přesné soubory a formát šablony závisí na modelu a nástroji pro konverzi. Pokud se výstup liší, podívejte se do [aktuálního průvodce kompilací](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) .

#### Krok 1: Kontrola zkompilovaného výstupu

Vypište obsah adresáře se zkompilovaným modelem:

```bash
ls models/qwen3
```

Zkontrolujte vygenerované prostředky ONNX, `genai_config.json`a soubory tokenizéru. Samostatný soubor šablony chatu nemusí být k dispozici.

#### Krok 2: Vytvoření metadat pro vyhledávání v mezipaměti SDK

Aktuální průvodce kompilací používá soubor `inference_model.json` k pojmenování zkompilovaného modelu pro vyhledávání v mezipaměti SDK. Vytvořte v kořenovém adresáři úložiště skript Pythonu s názvem `generate_model_metadata.py` **v kořenovém adresáři úložiště**:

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

Spusťte skript z kořenového adresáře úložiště:

```bash
python generate_model_metadata.py
```

Hodnota `Name` identifikuje zkompilovaný model v příkladu mezipaměti SDK. Registrace v CLI v cvičení 6 také používá tento jedinečný název, aby nedošlo k záměně s modelem `qwen3-0.6b` z katalogu.

#### Krok 3: Ověření konfigurace

Otevřete soubor `models/qwen3/inference_model.json` a ověřte, že obsahuje pole `Name` . Soubory tokenizéru a šablony chatu modelu jsou od těchto metadat oddělené.

---

### Cvičení 5: Ověření struktury adresáře modelu

Nástroj Model Builder umístí všechny zkompilované soubory přímo do zadaného výstupního adresáře. Ověřte, zda výsledná struktura vypadá správně:

```bash
ls models/qwen3
```

Adresář může obsahovat například následující soubory; jejich názvy a doprovodné prostředky závisejí na nástroji Builder a modelu:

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

CLI vyžaduje kompatibilní adresář obsahující `genai_config.json` a související prostředky modelu.

---

### Cvičení 6: Registrace modelu v CLI

Zaregistrujte zkompilovanou složku pod jedinečným ID modelu. Registrace odkazuje na existující soubory; nekopíruje je do mezipaměti:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Prohlédněte si zaregistrovaný model:

```bash
foundry model info qwen3-workshop:1
```

Během používání registrace ponechte zkompilovaný adresář na místě. `foundry cache cd` mění adresář mezipaměti; neregistruje model.

---

### Cvičení 7: Spuštění vlastního modelu pomocí CLI

Spusťte interaktivní chatovací relaci s ID zaregistrovaného modelu:

```bash
foundry run qwen3-workshop:1 --verbose
```

Příznak `--verbose` zobrazuje další diagnostické informace, které jsou užitečné při prvním testování vlastního modelu. Pokud se model úspěšně načte, zobrazí se interaktivní výzva. Zkuste odeslat několik zpráv:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Zadejte `exit` nebo stisknutím `Ctrl+C` ukončíte relaci.

> **Řešení problémů:** Pokud se model nenačte, zkontrolujte následující:
> - Soubor `genai_config.json` vygeneroval nástroj pro sestavení modelu.
> - Zkompilovaná složka se stále nachází v cestě předané nástroji `foundry model register`.
> - Soubory modelu ONNX jsou ve správném adresáři.
> - Máte dostatek dostupné paměti RAM pro model, běhové prostředí a vybraného poskytovatele provádění.
> - Pokud model generuje `<think>...</think>` značky, zkontrolujte v dokumentaci ke konkrétnímu modelu a šabloně chatu, jaká nastavení přemýšlení podporuje.

---

### Cvičení 8: Dotazování vlastního modelu prostřednictvím rozhraní REST API

Pokud jste v cvičení 7 ukončili interaktivní relaci, model už nemusí být načtený. Nejdříve spusťte službu Foundry Local a načtěte model:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Zjistěte, na kterém portu služba běží:

```bash
foundry server status
```

Poté odešlete požadavek ((nahraďte `5273` skutečným číslem portu, pokud se liší)):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Poznámka pro Windows:** Výše uvedený příkaz `curl` používá syntaxi bash. Ve Windows místo něj použijte rutinu PowerShellu `Invoke-RestMethod` uvedenou níže.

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

### Cvičení 9: Použití vlastního modelu s OpenAI SDK

K vlastnímu modelu se můžete připojit přesně stejným kódem OpenAI SDK, jaký jste použili pro vestavěné modely (viz [část 3](part3-sdk-and-apis.md)). Jediným rozdílem je název modelu.

V každém příkladu nahraďte `5273` portem uvedeným příkazem `foundry server status` v cvičení 8. Během odesílání požadavku nechte službu spuštěnou a zaregistrovaný model načtený.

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

> **Důležité:** Kompatibilní zaregistrované modely používají stejné místní API. Jednotlivé modely mohou podporovat různé funkce a parametry požadavků.

---

### Cvičení 10: Testování vlastního modelu pomocí Foundry Local SDK

Registrace prostřednictvím CLI a katalog modelů spravovaný sadou SDK představují dva odlišné způsoby vyhledání vlastního modelu. Chcete-li prozkoumat odvozování spravované sadou SDK, použijte příklady pro Python, JavaScript nebo C# v [aktuální příručce ke kompilaci](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Nastavte adresář mezipaměti modelů sady SDK na **nadřazený adresář** adresáře se zkompilovaným modelem, vyberte model `qwen3-workshop:1` z modelů v mezipaměti a po použití jej uvolněte. Příklady v příručce používají jiný název a cestu k modelu, proto je v tomto cvičení upravte. Vyhledávání v mezipaměti sady SDK a konverze Qwen3 nebyly pro tento workshop znovu ověřeny od začátku do konce.

---

## Výběr modelu ke kompilaci

Model Qwen3-0.6B slouží v tomto praktickém cvičení jako referenční příklad, protože je malý, rychle se kompiluje a je volně dostupný pod licencí Apache 2.0. Zkompilovat ale můžete i mnoho dalších modelů. Zde je několik návrhů:

| Model | ID na Hugging Face | Počet parametrů | Licence | Poznámky |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0,6B | Apache 2.0 | Velmi malý model, rychlá kompilace, vhodný k testování |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1,7B | Apache 2.0 | Vyšší kvalita, stále rychlá kompilace |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Vysoká kvalita, vyžaduje více paměti RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Na Hugging Face je nutné přijmout licenční podmínky |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Vysoká kvalita, větší stahování a delší kompilace |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3,8B | MIT | Již je v katalogu Foundry Local (užitečný pro srovnání) |

> **Připomenutí ohledně licence:** Před použitím modelu si vždy ověřte jeho licenci na Hugging Face. U některých modelů (například Llama) musíte přijmout licenční smlouvu a ověřit se pomocí `huggingface-cli login` ještě před stažením.

---

## Koncepty: Kdy používat vlastní modely

| Scénář | Proč kompilovat vlastní model? |
|----------|----------------------|
| **Potřebný model není v katalogu** | Katalog Foundry Local je sestavován výběrově. Pokud požadovaný model není uvedený, zkompilujte si ho sami. |
| **Doladěné modely** | Pokud jste model doladili na datech specifických pro danou oblast, musíte zkompilovat vlastní váhy. |
| **Specifické požadavky na kvantizaci** | Možná budete chtít použít přesnost nebo strategii kvantizace, která se liší od výchozího nastavení katalogu. |
| **Novější verze modelů** | Když je na Hugging Face vydán nový model, nemusí být ještě v katalogu Foundry Local. Vlastní kompilace vám k němu zajistí okamžitý přístup. |
| **Výzkum a experimentování** | Místní zkoušení různých architektur, velikostí nebo konfigurací modelů před rozhodnutím o jejich nasazení v produkci. |

---

## Shrnutí

V tomto praktickém cvičení jste se naučili:

| Krok | Provedená činnost |
|------|-------------|
| 1 | Nainstalovali jste nástroj ONNX Runtime GenAI model builder |
| 2 | Zkompilovali jste `Qwen/Qwen3-0.6B` z Hugging Face do optimalizovaného modelu ONNX |
| 3 | Vytvořili jste metadata modelu pro vyhledávání v mezipaměti sady SDK |
| 4 | Zaregistrovali jste zkompilovaný model pomocí CLI |
| 5 | Spustili jste interaktivní chat s vlastním modelem prostřednictvím CLI |
| 6 | Dotazovali jste se modelu prostřednictvím rozhraní REST API kompatibilního s OpenAI |
| 7 | Připojili jste se z prostředí Python, JavaScript a C# pomocí OpenAI SDK |
| 8 | Prozkoumali jste aktuální příklady sady SDK pro vlastní modely |

Kompatibilní modely vyžadují podporovanou architekturu, prostředky ONNX Runtime GenAI a vhodnou konfiguraci. Rozhraní API kompatibilní s OpenAI umožňuje klientům používat zaregistrovaný model prostřednictvím místní služby.

---

## Klíčové poznatky

| Koncept | Podrobnosti |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Převádí modely Hugging Face do formátu ONNX s kvantizací jediným příkazem |
| Formát ONNX | Foundry Local vyžaduje modely ONNX s konfigurací ONNX Runtime GenAI |
| Šablony chatu | Tokenizer a šablona modelu určují, jak formátovat výzvy |
| Cílový hardware | Kompilujte pro procesor, grafický procesor NVIDIA (CUDA), DirectML (grafický procesor Windows)nebo WebGPU podle vašeho hardwaru |
| Kvantizace | Nižší přesnost (int4) zmenšuje velikost a zvyšuje rychlost za cenu určité přesnosti; fp16 zachovává vysokou kvalitu na grafických procesorech |
| Kompatibilita API | Vlastní modely používají stejné rozhraní API kompatibilní s OpenAI jako vestavěné modely |
| Foundry Local SDK | Nakonfigurujte mezipaměť nebo místní katalog sady SDK, aby bylo možné vyhledat vlastní model |

---

## Další informace

| Zdroj | Odkaz |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Průvodce vlastními modely Foundry Local | [Kompilace modelů pro Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Rodina modelů Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Dokumentace Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Další kroky

Pokračujte na [část 11: Volání nástrojů pomocí místních modelů](part11-tool-calling.md) a zjistěte, jak místním modelům umožnit volat externí funkce.

[← Část 9: Přepis hlasu pomocí Whisper](part9-whisper-voice-transcription.md) | [Část 11: Volání nástrojů →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->