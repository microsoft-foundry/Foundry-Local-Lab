![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partea 10: Utilizarea modelelor personalizate sau Hugging Face cu Foundry Local

> **Obiectiv:** Aflați cum să compilați un model Hugging Face compatibil în format ONNX, să îl înregistrați în Foundry Local și să utilizați CLI-ul și un API compatibil cu OpenAI.

## Prezentare generală

Foundry Local include un catalog de modele precompilate, dar nu sunteți limitați la această listă. Unele modele lingvistice disponibile pe [Hugging Face](https://huggingface.co/) sau stocate local în format PyTorch / Safetensors pot fi convertite într-un model ONNX Runtime GenAI compatibil. Compatibilitatea depinde de arhitectura modelului, instrumentele de conversie și hardware-ul țintă.

Exercițiile de mai jos explorează **ONNX Runtime GenAI Model Builder**. Microsoft documentează și [Olive pentru compilarea modelelor](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) și recomandă verificarea rețetelor actuale specifice modelului. Comenzile de conversie și arhitecturile acceptate se pot schimba de la o versiune la alta.

Acest laborator folosește **Qwen/Qwen3-0.6B** de pe Hugging Face ca exemplu. Exemplul necesită descărcarea modelului și nu a fost reverificat cu fiecare versiune actuală a instrumentului de compilare a modelelor. Dacă conversia eșuează, consultați ghidul actual de compilare pentru [Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) și rețeta modelului înainte de a continua.

---

## Obiective de învățare

La finalul acestui laborator, veți putea:

- Să explicați de ce este utilă compilarea modelelor personalizate și când ați putea avea nevoie de ea
- Să instalați instrumentul de compilare a modelelor ONNX Runtime GenAI
- Să compilați un model Hugging Face într-un format ONNX optimizat cu o singură comandă
- Să înțelegeți parametrii principali ai compilării (furnizor de execuție, precizie)
- Să creați metadate pentru descoperirea memoriei cache a SDK-ului
- Să înregistrați un model compilat compatibil în CLI-ul Foundry Local
- Să rulați inferențe folosind modelul personalizat prin CLI, API-ul REST și SDK-ul OpenAI

---

## Cerințe preliminare

| Cerință | Detalii |
|-------------|---------|
| **CLI-ul Foundry Local** | Instalat și disponibil în `PATH` ([Partea 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Intervalul de versiuni Python acceptat de atelier; instrumentul de compilare are și propriile cerințe privind versiunea |
| **pip** | Managerul de pachete Python |
| **Spațiu pe disc** | Cel puțin 5 GB liberi pentru fișierele modelului sursă și ale celui compilat |
| **Cont Hugging Face** | Pentru unele modele trebuie să acceptați o licență înainte de descărcare. Qwen3-0.6B folosește licența Apache 2.0 și este disponibil gratuit. |

---

## Configurarea mediului

Compilarea modelelor necesită mai multe pachete Python de dimensiuni mari (PyTorch, ONNX Runtime GenAI, Transformers). Creați un mediu virtual dedicat pentru a evita interferențele cu Python-ul sistemului sau cu alte proiecte.

```bash
# From the repository root
python -m venv .venv
```

Activați mediul:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Actualizați pip pentru a evita problemele de rezolvare a dependențelor:

```bash
python -m pip install --upgrade pip
```

> **Sfat:** Dacă aveți deja un `.venv` din laboratoarele anterioare, îl puteți reutiliza. Asigurați-vă doar că este activat înainte de a continua.

---

## Concept: fluxul de compilare

Foundry Local necesită modele în format ONNX cu o configurație ONNX Runtime GenAI. Majoritatea modelelor open source de pe Hugging Face sunt distribuite ca ponderi PyTorch sau Safetensors, așadar este necesar un pas de conversie.

![Fluxul de compilare a modelului personalizat](../../../images/custom-model-pipeline.svg)

### Ce face Model Builder?

1. **Descarcă** modelul sursă de pe Hugging Face (sau îl citește dintr-o cale locală).
2. **Convertește** ponderile PyTorch / sau Safetensors în format ONNX.
3. **Cuantizează** modelul la o precizie mai mică (de exemplu, int4) pentru a reduce utilizarea memoriei și a îmbunătăți debitul.
4. **Generează** configurația ONNX Runtime GenAI (`genai_config.json`), șablonul de chat (`chat_template.jinja`)și toate fișierele tokenizerului, astfel încât Foundry Local să poată încărca și servi modelul.

### ONNX Runtime GenAI Model Builder comparativ cu Microsoft Olive

Este posibil să întâlniți referiri la **Microsoft Olive** ca instrument alternativ pentru optimizarea modelelor. Ambele instrumente pot produce modele ONNX, dar servesc unor scopuri diferite și implică compromisuri diferite:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Pachet** | `onnxruntime-genai` | `olive-ai` |
| **Scop principal** | Convertește și cuantizează modele de IA generativă pentru inferență cu ONNX Runtime GenAI | Cadru complet de optimizare a modelelor, cu suport pentru numeroase backend-uri și ținte hardware |
| **Ușurință în utilizare** | O singură comandă — conversie și cuantizare într-un singur pas | Bazat pe fluxuri de lucru — conducte configurabile cu mai multe etape, folosind YAML/JSON |
| **Format de ieșire** | Format ONNX Runtime GenAI | ONNX generic, ONNX Runtime GenAI sau alte formate, în funcție de fluxul de lucru |
| **Ținte hardware** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN și altele |
| **Opțiuni de cuantizare** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, plus optimizări ale grafului și reglare pe straturi |
| **Domeniul modelelor** | Modele de IA generativă (LLM-uri, SLM-uri) | Orice model convertibil în ONNX (viziune, NLP, audio, multimodal) |
| **Recomandat pentru** | Compilarea rapidă a unui singur model pentru inferență locală | Conducte de producție care necesită control detaliat asupra optimizării |
| **Amprenta dependențelor** | Moderată (PyTorch, Transformers, ONNX Runtime) | Mai mare (adaugă cadrul Olive și extensii opționale pentru fiecare flux de lucru) |
| **Integrarea cu Foundry Local** | Necesită resurse compatibile și înregistrare | Depinde de rețeta selectată și de formatul de ieșire |

> **Notă:** Rezultatele Model Builder și compatibilitatea hardware variază în funcție de versiune și model. Ghidul actual de compilare pentru [Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) folosește Olive; consultați-l, precum și [documentația Olive](https://microsoft.github.io/Olive/) pentru o metodă de conversie actualizată. Depozitul de rețete indicat în ghidul de compilare nu era disponibil la momentul verificării.

> **Notă:** Conversia Qwen3 și înregistrarea ulterioară descrise în acest laborator nu au fost reverificate cap-coadă cu instrumentele actuale. Dacă nu funcționează, folosiți ghidul actual de compilare pentru Foundry Local și rețeta acceptată de acesta.

---

## Exerciții de laborator

### Exercițiul 1: Instalați ONNX Runtime GenAI Model Builder

Instalați pachetul ONNX Runtime GenAI, care include instrumentul Model Builder:

```bash
pip install onnxruntime-genai
```

Verificați instalarea confirmând că Model Builder este disponibil:

```bash
python -m onnxruntime_genai.models.builder --help
```

Ar trebui să vedeți rezultatul de ajutor cu parametri precum `-m` (numele modelului), `-o` (calea de ieșire), `-p` (precizia)și `-e` (furnizorul de execuție).

> **Notă:** Model Builder depinde de PyTorch, Transformers, ONNX IR și alte pachete. Este posibil ca doar pachetul `onnxruntime-genai` să nu instaleze dependențele necesare pentru Model Builder. Dacă comanda de ajutor semnalează un modul lipsă, instalați dependențele necesare din sursa de pachete aprobată și încercați din nou.

Descărcați modele numai din surse de încredere și verificați licențele acestora. Opțiunea `hf_remote=true` a instrumentului permite rularea codului furnizat de model; lăsați-o dezactivată dacă nu ați examinat și nu aveți încredere în acel cod. Consultați [documentația instrumentului de compilare](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Exercițiul 2: Compilați Qwen3-0.6B pentru CPU

Rulați următoarea comandă pentru a descărca modelul Qwen3-0.6B de pe Hugging Face și a-l compila pentru inferență pe CPU cu cuantizare int4:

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

#### Rolul fiecărui parametru

| Parametru | Scop | Valoare utilizată |
|-----------|---------|------------|
| `-m` | ID-ul modelului Hugging Face sau calea către un director local | `Qwen/Qwen3-0.6B` |
| `-o` | Directorul în care va fi salvat modelul ONNX compilat | `models/qwen3` |
| `-p` | Precizia de cuantizare aplicată în timpul compilării | `int4` |
| `-e` | Furnizorul de execuție ONNX Runtime (hardware țintă) | `cpu` |
| `--extra_options hf_token=false` | Omite autentificarea Hugging Face (potrivit pentru modelele publice) | `hf_token=false` |

Durata compilării și utilizarea memoriei depind de hardware, model și versiunea instrumentului de compilare.

După finalizarea comenzii, ar trebui să vedeți un director `models/qwen3` care conține fișierele modelului compilat. Verificați rezultatul:

```bash
ls models/qwen3
```

Verificați dacă există `genai_config.json`, resursele modelului ONNX și configurația tokenizerului. Numele și fișierele auxiliare pot varia în funcție de model și versiunea instrumentului de compilare.

---

### Exercițiul 3: Compilați pentru GPU (Opțional)

Dacă aveți un GPU NVIDIA cu suport CUDA, puteți compila o variantă optimizată pentru GPU, pentru inferențe mai rapide:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Notă:** Compilarea pentru GPU necesită `onnxruntime-gpu` și o instalare CUDA funcțională. Dacă acestea nu sunt disponibile, Model Builder va raporta o eroare. Puteți sări peste acest exercițiu și continua cu varianta pentru CPU.

#### Referință pentru compilarea specifică hardware-ului

| Țintă | Furnizor de execuție (`-e`) | Precizie recomandată (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU NVIDIA | `cuda` | `fp16` sau `int4` |
| DirectML (GPU Windows) | `dml` | `fp16` sau `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Compromisuri privind precizia

| Precizie | Dimensiune | Aspecte de luat în considerare |
|-----------|------|----------------|
| `fp32` | Mai mare | Valoare de referință; comparați pe hardware-ul dvs. |
| `fp16` | Mai mică decât fp32 | Adesea potrivită pentru hardware GPU compatibil |
| `int8` | Ponderi mai mici | Măsurați calitatea și viteza pentru modelul dvs. |
| `int4` | Ponderi mai mici | Măsurați calitatea și viteza pentru modelul dvs. |

Cuantizarea poate afecta diferit calitatea și performanța în funcție de modele și dispozitive. Evaluați prin teste opțiunile acceptate de modelul și furnizorul de execuție folosite.

Pentru configurațiile CUDA compatibile, instrumentul de compilare oferă și `--extra_options use_cuda_bf16=true` pentru tipurile de intrare și ieșire BF16. Consultați [referința instrumentului de compilare](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) pentru restricțiile privind modelul și versiunea; BF16 nu este un înlocuitor universal pentru valorile `-p` de mai sus.

---

### Exercițiul 4: Examinați configurația modelului

Directorul compilat ar trebui să includă `genai_config.json` și fișierele tokenizerului și ale șablonului de chat al modelului. Fișierele exacte și formatul șablonului depind de model și de instrumentul de conversie. Consultați [ghidul actual de compilare](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) dacă rezultatul diferă.

#### Pasul 1: Examinați rezultatul compilării

Listați conținutul directorului modelului compilat:

```bash
ls models/qwen3
```

Verificați dacă există resursele ONNX generate, `genai_config.json`și fișierele tokenizerului. Este posibil să nu existe un fișier separat pentru șablonul de chat.

#### Pasul 2: Creați metadate pentru descoperirea memoriei cache a SDK-ului

Ghidul actual de compilare folosește un fișier `inference_model.json` pentru a denumi un model compilat în vederea descoperirii memoriei cache a SDK-ului. Creați un script Python numit `generate_model_metadata.py` **în rădăcina depozitului**:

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

Rulați scriptul din rădăcina depozitului:

```bash
python generate_model_metadata.py
```

Valoarea `Name` identifică modelul compilat pentru exemplul de memorie cache al SDK-ului. Înregistrarea CLI din Exercițiul 6 folosește și ea acest nume unic pentru a evita confuzia cu modelul `qwen3-0.6b` din catalog.

#### Pasul 3: Verificați configurația

Deschideți `models/qwen3/inference_model.json` și confirmați că acesta conține câmpul `Name` . Fișierele tokenizerului și ale șablonului de chat al modelului sunt separate de aceste metadate.

---

### Exercițiul 5: Verificați structura directorului modelului

Model Builder plasează toate fișierele compilate direct în directorul de ieșire specificat. Verificați dacă structura finală este corectă:

```bash
ls models/qwen3
```

Directorul poate conține fișiere precum acestea; numele și resursele auxiliare depind de instrumentul de compilare și de model:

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

CLI-ul necesită un director compatibil care conține `genai_config.json` și resursele modelului.

---

### Exercițiul 6: Înregistrați modelul în CLI

Înregistrați folderul compilat folosind un ID de model distinct. Înregistrarea face referire la fișierele existente; nu le copiază în memoria cache:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Examinați modelul înregistrat:

```bash
foundry model info qwen3-workshop:1
```

Păstrați directorul compilat la locul său cât timp înregistrarea este utilizată. `foundry cache cd` modifică directorul memoriei cache; nu înregistrează un model.

---

### Exercițiul 7: Rulați modelul personalizat cu CLI-ul

Porniți o sesiune de chat interactivă cu ID-ul modelului pe care l-ați înregistrat:

```bash
foundry run qwen3-workshop:1 --verbose
```

Opțiunea `--verbose` afișează informații suplimentare de diagnosticare, utile atunci când testați pentru prima dată un model personalizat. Dacă modelul se încarcă cu succes, veți vedea un prompt interactiv. Încercați câteva mesaje:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Tastați `exit` sau apăsați `Ctrl+C` pentru a încheia sesiunea.

> **Depanare:** Dacă modelul nu se încarcă, verificați următoarele:
> - Fișierul `genai_config.json` a fost generat de instrumentul de compilare a modelelor.
> - Dosarul compilat se află în continuare la calea transmisă către `foundry model register`.
> - Fișierele modelului ONNX se află în directorul corect.
> - Aveți suficientă memorie RAM disponibilă pentru model, runtime și furnizorul de execuție selectat.
> - Dacă modelul emite `<think>...</think>` etichete, consultați documentația specifică modelului și șablonul de chat pentru setările de raționare acceptate.

---

### Exercițiul 8: Interogați modelul personalizat prin API-ul REST

Dacă ați ieșit din sesiunea interactivă din exercițiul 7, este posibil ca modelul să nu mai fie încărcat. Porniți serviciul Foundry Local și încărcați mai întâi modelul:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Verificați pe ce port rulează serviciul:

```bash
foundry server status
```

Apoi trimiteți o solicitare (înlocuiți `5273` cu portul efectiv, dacă este diferit):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Notă pentru Windows:** Comanda `curl` de mai sus folosește sintaxa bash. În Windows, utilizați cmdletul PowerShell `Invoke-RestMethod` de mai jos.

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

### Exercițiul 9: Utilizați modelul personalizat cu SDK-ul OpenAI

Vă puteți conecta la modelul personalizat folosind exact același cod SDK OpenAI pe care l-ați utilizat pentru modelele încorporate (consultați [Partea 3](part3-sdk-and-apis.md)). Singura diferență este numele modelului.

În fiecare exemplu, înlocuiți `5273` cu portul indicat de `foundry server status` în exercițiul 8. Lăsați serviciul în funcțiune și modelul înregistrat încărcat cât timp trimiteți solicitarea.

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

> **Ideea principală:** Modelele înregistrate compatibile utilizează același API local. Modelele individuale pot accepta funcționalități și parametri de solicitare diferiți.

---

### Exercițiul 10: Testați modelul personalizat cu SDK-ul Foundry Local

Înregistrarea prin CLI și un catalog de modele gestionat de SDK sunt modalități separate de a găsi un model personalizat. Pentru a explora inferența gestionată de SDK, utilizați exemplele Python, JavaScript sau C# din [ghidul actual de compilare](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Setați directorul cache-ului de modele al SDK-ului la directorul **părinte** al directorului modelului compilat, selectați `qwen3-workshop:1` dintre modelele din cache și descărcați-l din memorie după utilizare. Exemplele din ghid folosesc un alt nume și o altă cale pentru model, așa că adaptați-le pe ambele pentru acest exercițiu. Descoperirea modelelor din cache-ul SDK-ului și conversia Qwen3 nu au fost reverificate cap-coadă pentru acest atelier.

---

## Alegerea unui model de compilat

Qwen3-0.6B este folosit ca exemplu de referință în acest laborator, deoarece este mic, se compilează rapid și este disponibil gratuit sub licența Apache 2.0. Totuși, puteți compila multe alte modele. Iată câteva sugestii:

| Model | ID Hugging Face | Parametri | Licență | Note |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Foarte mic, compilare rapidă, potrivit pentru testare |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Calitate mai bună, se compilează în continuare rapid |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Calitate ridicată, necesită mai multă memorie RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Necesită acceptarea licenței pe Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Calitate ridicată, descărcare mai mare și compilare mai îndelungată |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Deja disponibil în catalogul Foundry Local (util pentru comparație) |

> **Memento privind licențele:** Verificați întotdeauna licența modelului pe Hugging Face înainte de a-l utiliza. Pentru unele modele, (cum ar fi Llama,) trebuie să acceptați un acord de licență și să vă autentificați cu `huggingface-cli login` înainte de descărcare.

---

## Concepte: Când să utilizați modele personalizate

| Scenariu | De ce să vă compilați propriul model? |
|----------|----------------------|
| **Modelul de care aveți nevoie nu se află în catalog** | Catalogul Foundry Local este selectiv. Dacă modelul dorit nu este listat, compilați-l chiar dumneavoastră. |
| **Modele ajustate fin** | Dacă ați ajustat fin un model cu date specifice unui domeniu, trebuie să vă compilați propriile ponderi. |
| **Cerințe specifice de cuantizare** | Este posibil să doriți o precizie sau o strategie de cuantizare diferită de cea implicită din catalog. |
| **Versiuni noi ale modelelor** | Când este lansat un model nou pe Hugging Face, este posibil ca acesta să nu se afle încă în catalogul Foundry Local. Compilarea lui proprie vă oferă acces imediat. |
| **Cercetare și experimentare** | Încercarea locală a diferitelor arhitecturi, dimensiuni sau configurații de modele înainte de a opta pentru o soluție de producție. |

---

## Rezumat

În acest laborator ați învățat cum să:

| Pas | Ce ați făcut |
|------|-------------|
| 1 | Ați instalat instrumentul de compilare a modelelor ONNX Runtime GenAI |
| 2 | Ați compilat `Qwen/Qwen3-0.6B` din Hugging Face într-un model ONNX optimizat |
| 3 | Ați creat metadatele modelului pentru descoperirea în cache-ul SDK-ului |
| 4 | Ați înregistrat modelul compilat prin CLI |
| 5 | Ați purtat un chat interactiv cu modelul personalizat prin CLI |
| 6 | Ați interogat modelul prin API-ul REST compatibil cu OpenAI |
| 7 | V-ați conectat din Python, JavaScript și C# folosind SDK-ul OpenAI |
| 8 | Ați explorat exemplele actuale din SDK pentru modele personalizate |

Modelele compatibile necesită o arhitectură acceptată, resurse ONNX Runtime GenAI și o configurație adecvată. API-ul compatibil cu OpenAI permite clienților să utilizeze un model înregistrat prin intermediul serviciului local.

---

## Idei principale

| Concept | Detalii |
|---------|--------|
| Instrumentul de compilare a modelelor ONNX Runtime GenAI | Convertește modelele Hugging Face în format ONNX cu cuantizare, folosind o singură comandă |
| Format ONNX | Foundry Local necesită modele ONNX cu o configurație ONNX Runtime GenAI |
| Șabloane de chat | Tokenizatorul și șablonul modelului descriu modul de formatare a prompturilor |
| Ținte hardware | Compilați pentru CPU, GPU NVIDIA, (CUDA), DirectML (GPU Windows)sau WebGPU, în funcție de hardware-ul dumneavoastră |
| Cuantizare | Precizia mai redusă (int4) reduce dimensiunea și îmbunătățește viteza, cu prețul unei anumite acurateți; fp16 păstrează o calitate ridicată pe GPU-uri |
| Compatibilitate API | Modelele personalizate utilizează același API compatibil cu OpenAI ca modelele încorporate |
| SDK Foundry Local | Configurați cache-ul SDK-ului sau catalogul local pentru a descoperi un model personalizat |

---

## Lecturi suplimentare

| Resursă | Link |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Ghidul Foundry Local pentru modele personalizate | [Compilați modele pentru Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Familia de modele Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Documentația Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Pașii următori

Continuați cu [Partea 11: Apelarea instrumentelor cu modele locale](part11-tool-calling.md) pentru a afla cum să permiteți modelelor locale să apeleze funcții externe.

[← Partea 9: Transcriere vocală cu Whisper](part9-whisper-voice-transcription.md) | [Partea 11: Apelarea instrumentelor →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->