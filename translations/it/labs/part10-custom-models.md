![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 10: usare modelli personalizzati o di Hugging Face con Foundry Local

> **Obiettivo:** Scoprire come compilare un modello Hugging Face compatibile in formato ONNX, registrarlo con Foundry Local e usare la CLI e un'API compatibile con OpenAI.

## Panoramica

Foundry Local viene fornito con un catalogo di modelli precompilati, ma non sei limitato a quell'elenco. Alcuni modelli linguistici disponibili su [Hugging Face](https://huggingface.co/) o archiviati localmente in formato PyTorch / Safetensors possono essere convertiti in un modello compatibile con ONNX Runtime GenAI. Il supporto dipende dall'architettura del modello, dagli strumenti di conversione e dall'hardware di destinazione.

Gli esercizi seguenti esplorano **ONNX Runtime GenAI Model Builder**. Microsoft documenta anche [Olive per la compilazione dei modelli](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) e consiglia di consultare le ricette specifiche per i modelli aggiornate. I comandi di conversione e le architetture supportate possono cambiare tra una versione e l'altra.

Questo laboratorio usa **Qwen/Qwen3-0.6B** di Hugging Face come esempio. L'esempio richiede il download di un modello e non è stato convalidato nuovamente con tutte le versioni correnti di Model Builder. Se la conversione non riesce, consulta la versione aggiornata della [guida alla compilazione di Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) e la ricetta del modello prima di continuare.

---

## Obiettivi di apprendimento

Al termine di questo laboratorio sarai in grado di:

- Spiegare perché è utile compilare modelli personalizzati e in quali casi potrebbe essere necessario
- Installare ONNX Runtime GenAI Model Builder
- Compilare un modello Hugging Face in formato ONNX ottimizzato con un singolo comando
- Comprendere i principali parametri di compilazione (provider di esecuzione, precisione)
- Creare metadati per l'individuazione della cache dell'SDK
- Registrare un modello compilato compatibile con la CLI di Foundry Local
- Eseguire inferenze sul modello personalizzato usando la CLI, l'API REST e l'SDK OpenAI

---

## Prerequisiti

| Requisito | Dettagli |
|-------------|---------|
| **CLI di Foundry Local** | Installata e presente nel `PATH` ([Parte 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Intervallo di versioni di Python supportato dal workshop; Model Builder ha anche requisiti di versione specifici |
| **pip** | Gestore di pacchetti Python |
| **Spazio su disco** | Almeno 5 GB di spazio libero per i file del modello sorgente e compilato |
| **Account Hugging Face** | Per alcuni modelli è necessario accettare una licenza prima del download. Qwen3-0.6B usa la licenza Apache 2.0 ed è disponibile gratuitamente. |

---

## Configurazione dell'ambiente

La compilazione dei modelli richiede diversi pacchetti Python di grandi dimensioni (PyTorch, ONNX Runtime GenAI, Transformers). Crea un ambiente virtuale dedicato per evitare che interferiscano con Python di sistema o con altri progetti.

```bash
# From the repository root
python -m venv .venv
```

Attiva l'ambiente:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Aggiorna pip per evitare problemi di risoluzione delle dipendenze:

```bash
python -m pip install --upgrade pip
```

> **Suggerimento:** Se hai già un `.venv` dei laboratori precedenti, puoi riutilizzarlo. Assicurati solo che sia attivato prima di continuare.

---

## Concetto: la pipeline di compilazione

Foundry Local richiede modelli in formato ONNX con la configurazione di ONNX Runtime GenAI. La maggior parte dei modelli open source su Hugging Face è distribuita con pesi PyTorch o Safetensors, quindi è necessario un passaggio di conversione.

![Pipeline di compilazione dei modelli personalizzati](../../../images/custom-model-pipeline.svg)

### Cosa fa Model Builder?

1. **Scarica** il modello sorgente da Hugging Face (oppure lo legge da un percorso locale).
2. **Converte** i pesi PyTorch / o Safetensors in formato ONNX.
3. **Quantizza** il modello con una precisione inferiore (ad esempio int4) per ridurre l'uso della memoria e migliorare la velocità di elaborazione.
4. **Genera** la configurazione di ONNX Runtime GenAI (`genai_config.json`), il modello di chat (`chat_template.jinja`)e tutti i file del tokenizer, affinché Foundry Local possa caricare e fornire il modello.

### ONNX Runtime GenAI Model Builder e Microsoft Olive a confronto

Potresti trovare riferimenti a **Microsoft Olive** come strumento alternativo per l'ottimizzazione dei modelli. Entrambi gli strumenti possono generare modelli ONNX, ma hanno scopi diversi e comportano compromessi differenti:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Pacchetto** | `onnxruntime-genai` | `olive-ai` |
| **Scopo principale** | Convertire e quantizzare modelli di IA generativa per l'inferenza con ONNX Runtime GenAI | Framework di ottimizzazione dei modelli end-to-end, compatibile con molti backend e obiettivi hardware |
| **Facilità d'uso** | Un singolo comando: conversione e quantizzazione in un solo passaggio | Basato su flussi di lavoro: pipeline configurabili a più passaggi con YAML/JSON |
| **Formato di output** | Formato ONNX Runtime GenAI | ONNX generico, ONNX Runtime GenAI o altri formati, a seconda del flusso di lavoro |
| **Obiettivi hardware** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN e altro |
| **Opzioni di quantizzazione** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, oltre a ottimizzazioni del grafo e regolazione per livello |
| **Ambito dei modelli** | Modelli di IA generativa (LLM, SLM) | Qualsiasi modello convertibile in ONNX (visione, NLP, audio, multimodale) |
| **Ideale per** | Compilazione rapida di un singolo modello per l'inferenza locale | Pipeline di produzione che richiedono un controllo dettagliato dell'ottimizzazione |
| **Ingombro delle dipendenze** | Moderato (PyTorch, Transformers, ONNX Runtime) | Maggiore (aggiunge il framework Olive e componenti aggiuntivi opzionali per ogni flusso di lavoro) |
| **Integrazione con Foundry Local** | Richiede risorse compatibili e la registrazione | Dipende dalla ricetta selezionata e dal formato di output |

> **Nota:** L'output di Model Builder e il supporto hardware variano in base alla versione e al modello. La versione corrente della [guida alla compilazione di Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) usa Olive; consultala insieme alla [documentazione di Olive](https://microsoft.github.io/Olive/) per seguire un percorso di conversione aggiornato. Al momento della verifica, il repository delle ricette a cui rimanda la guida alla compilazione non era disponibile.

> **Nota:** La conversione di Qwen3 e la successiva registrazione in questo laboratorio non sono state convalidate nuovamente end-to-end con gli strumenti correnti. In caso di problemi, usa la guida alla compilazione di Foundry Local aggiornata e la relativa ricetta supportata.

---

## Esercizi di laboratorio

### Esercizio 1: installare ONNX Runtime GenAI Model Builder

Installa il pacchetto ONNX Runtime GenAI, che include lo strumento Model Builder:

```bash
pip install onnxruntime-genai
```

Verifica l'installazione controllando che Model Builder sia disponibile:

```bash
python -m onnxruntime_genai.models.builder --help
```

Dovresti visualizzare l'output della guida con parametri quali `-m` (nome del modello), `-o` (percorso di output), `-p` (precisione), e `-e` (provider di esecuzione).

> **Nota:** Model Builder dipende da PyTorch, Transformers, ONNX IR e altri pacchetti. Il `onnxruntime-genai` pacchetto da solo potrebbe non installare queste dipendenze di Model Builder. Se il comando di aiuto segnala un modulo mancante, installa le dipendenze richieste dalla fonte di pacchetti approvata e riprova.

Scarica i modelli solo da fonti attendibili e controlla le relative licenze. L'opzione `hf_remote=true` di Model Builder consente l'esecuzione del codice fornito dal modello; lasciala disattivata a meno che tu non abbia esaminato e consideri attendibile quel codice. Consulta la [documentazione di Model Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Esercizio 2: compilare Qwen3-0.6B per CPU

Esegui il comando seguente per scaricare il modello Qwen3-0.6B da Hugging Face e compilarlo per l'inferenza su CPU con quantizzazione int4:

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

#### Funzione di ciascun parametro

| Parametro | Scopo | Valore usato |
|-----------|---------|------------|
| `-m` | ID del modello Hugging Face o percorso di una directory locale | `Qwen/Qwen3-0.6B` |
| `-o` | Directory in cui verrà salvato il modello ONNX compilato | `models/qwen3` |
| `-p` | Precisione di quantizzazione applicata durante la compilazione | `int4` |
| `-e` | Provider di esecuzione ONNX Runtime (hardware di destinazione) | `cpu` |
| `--extra_options hf_token=false` | Salta l'autenticazione Hugging Face (adatto ai modelli pubblici) | `hf_token=false` |

Il tempo di compilazione e l'uso della memoria dipendono dall'hardware, dal modello e dalla versione di Model Builder.

Al termine del comando dovresti vedere una `models/qwen3` directory contenente i file del modello compilato. Verifica l'output:

```bash
ls models/qwen3
```

Controlla la presenza di `genai_config.json`, risorse del modello ONNX e configurazione del tokenizer. I nomi e i file di supporto possono variare in base al modello e alla versione di Model Builder.

---

### Esercizio 3: compilare per GPU (Facoltativo)

Se hai una GPU NVIDIA con supporto CUDA, puoi compilare una variante ottimizzata per GPU per ottenere inferenze più rapide:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Nota:** La compilazione per GPU richiede `onnxruntime-gpu` e un'installazione di CUDA funzionante. Se questi requisiti non sono soddisfatti, Model Builder segnalerà un errore. Puoi saltare questo esercizio e continuare con la variante per CPU.

#### Riferimento per la compilazione specifica per hardware

| Obiettivo | Provider di esecuzione (`-e`) | Precisione consigliata (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU NVIDIA | `cuda` | `fp16` o `int4` |
| DirectML (GPU Windows) | `dml` | `fp16` o `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Compromessi tra i livelli di precisione

| Precisione | Dimensioni | Considerazioni |
|-----------|------|----------------|
| `fp32` | Più grande | Valore di riferimento; confronta i risultati sul tuo hardware |
| `fp16` | Più piccolo di fp32 | Spesso adatto all'hardware GPU supportato |
| `int8` | Pesi più piccoli | Misura la qualità e la velocità per il tuo modello |
| `int4` | Pesi più piccoli | Misura la qualità e la velocità per il tuo modello |

La quantizzazione può influire in modo diverso sulla qualità e sulle prestazioni a seconda dei modelli e dei dispositivi. Confronta le opzioni supportate dal tuo modello e dal provider di esecuzione.

Per le configurazioni CUDA supportate, Model Builder offre anche `--extra_options use_cuda_bf16=true` per i tipi di input e output BF16. Consulta il [riferimento di Model Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) per i vincoli relativi a modelli e versioni; BF16 non è un sostituto universale dei valori `-p` elencati sopra.

---

### Esercizio 4: esaminare la configurazione del modello

La directory compilata dovrebbe includere `genai_config.json` e i file del tokenizer e del modello di chat. I file esatti e il formato del modello dipendono dal modello e dallo strumento di conversione. Consulta la [guida alla compilazione aggiornata](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) se l'output è diverso.

#### Passaggio 1: esaminare l'output compilato

Elenca i contenuti della directory del modello compilato:

```bash
ls models/qwen3
```

Controlla la presenza delle risorse ONNX generate, di `genai_config.json`e dei file del tokenizer. Potrebbe non essere presente un file separato per il modello di chat.

#### Passaggio 2: creare metadati per l'individuazione della cache dell'SDK

La guida alla compilazione aggiornata usa un file `inference_model.json` per assegnare un nome al modello compilato ai fini dell'individuazione della cache dell'SDK. Crea uno script Python chiamato `generate_model_metadata.py` **nella radice del repository**:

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

Esegui lo script dalla radice del repository:

```bash
python generate_model_metadata.py
```

Il `Name` identifica il modello compilato per l'esempio di cache dell'SDK. Anche la registrazione tramite CLI nell'esercizio 6 usa questo nome univoco per distinguerlo dal modello del catalogo `qwen3-0.6b` .

#### Passaggio 3: verificare la configurazione

Apri `models/qwen3/inference_model.json` e verifica che contenga il campo `Name` . I file del tokenizer e del modello di chat sono separati da questi metadati.

---

### Esercizio 5: verificare la struttura della directory del modello

Model Builder inserisce tutti i file compilati direttamente nella directory di output specificata. Verifica che la struttura finale sia corretta:

```bash
ls models/qwen3
```

La directory potrebbe contenere file come questi; nomi e risorse di supporto dipendono da Model Builder e dal modello:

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

La CLI richiede una directory compatibile contenente `genai_config.json` e le relative risorse del modello.

---

### Esercizio 6: registrare il modello con la CLI

Registra la cartella compilata usando un ID modello distinto. La registrazione fa riferimento ai file esistenti, senza copiarli nella cache:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Esamina il modello registrato:

```bash
foundry model info qwen3-workshop:1
```

Mantieni la directory compilata al suo posto mentre la registrazione è in uso. `foundry cache cd` modifica la directory della cache; non registra un modello.

---

### Esercizio 7: eseguire il modello personalizzato con la CLI

Avvia una sessione di chat interattiva con l'ID del modello che hai registrato:

```bash
foundry run qwen3-workshop:1 --verbose
```

Il `--verbose` flag mostra ulteriori informazioni diagnostiche, utili quando si testa per la prima volta un modello personalizzato. Se il modello viene caricato correttamente, verrà visualizzato un prompt interattivo. Prova qualche messaggio:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Digita `exit` oppure premi `Ctrl+C` per terminare la sessione.

> **Risoluzione dei problemi:** Se il modello non viene caricato, controlla quanto segue:
> - Il `genai_config.json` file è stato generato dal generatore di modelli.
> - La cartella compilata si trova ancora nel percorso passato a `foundry model register`.
> - I file del modello ONNX si trovano nella directory corretta.
> - Hai abbastanza RAM disponibile per il modello, il runtime e il provider di esecuzione selezionato.
> - Se il modello genera tag `<think>...</think>` , consulta la documentazione specifica del modello e il modello di chat per verificare quali impostazioni di ragionamento sono supportate.

---

### Esercizio 8: interrogare il modello personalizzato tramite l'API REST

Se hai chiuso la sessione interattiva nell'esercizio 7, il modello potrebbe non essere più caricato. Avvia il servizio Foundry Local e carica prima il modello:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Controlla su quale porta è in esecuzione il servizio:

```bash
foundry server status
```

Quindi invia una richiesta (sostituisci `5273` con la porta effettiva, se è diversa):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Nota per Windows:** Il `curl` comando precedente usa la sintassi bash. In Windows, usa invece il cmdlet PowerShell `Invoke-RestMethod` riportato di seguito.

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

### Esercizio 9: usare il modello personalizzato con OpenAI SDK

Puoi connetterti al tuo modello personalizzato usando esattamente lo stesso codice OpenAI SDK che hai usato per i modelli integrati (consulta [la Parte 3](part3-sdk-and-apis.md)). L'unica differenza è il nome del modello.

In ogni esempio, sostituisci `5273` con la porta indicata da `foundry server status` nell'esercizio 8. Lascia il servizio in esecuzione e il modello registrato caricato mentre invii la richiesta.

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

> **Punto chiave:** I modelli registrati compatibili usano la stessa API locale. I singoli modelli possono supportare funzionalità e parametri di richiesta diversi.

---

### Esercizio 10: testare il modello personalizzato con Foundry Local SDK

La registrazione tramite CLI e un catalogo di modelli gestito dall'SDK sono due modi distinti per individuare un modello personalizzato. Per esplorare l'inferenza gestita dall'SDK, usa gli esempi Python, JavaScript o C# nella [guida alla compilazione attuale](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Imposta la directory della cache dei modelli dell'SDK sulla directory **superiore** a quella del modello compilato, scegli `qwen3-workshop:1` tra i modelli memorizzati nella cache e scaricalo dalla memoria dopo l'uso. Gli esempi della guida usano un nome e un percorso di modello diversi, quindi adattali entrambi a questo esercizio. L'individuazione tramite cache dell'SDK e la conversione di Qwen3 non sono state convalidate nuovamente end-to-end per questo workshop.

---

## Scegliere un modello da compilare

Qwen3-0.6B è usato come esempio di riferimento in questo laboratorio perché è piccolo, si compila rapidamente ed è disponibile gratuitamente con licenza Apache 2.0. Tuttavia, è possibile compilare molti altri modelli. Ecco alcuni suggerimenti:

| Modello | ID Hugging Face | Parametri | Licenza | Note |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Molto piccolo, compilazione rapida, ideale per i test |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Qualità migliore, compilazione ancora rapida |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Ottima qualità, richiede più RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Richiede l'accettazione della licenza su Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Alta qualità, download più grande e compilazione più lunga |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Già presente nel catalogo Foundry Local (utile per il confronto) |

> **Promemoria sulla licenza:** Controlla sempre la licenza del modello su Hugging Face prima di usarlo. Alcuni modelli (come Llama) richiedono di accettare un accordo di licenza e di autenticarti con `huggingface-cli login` prima di scaricarli.

---

## Concetti: quando usare modelli personalizzati

| Scenario | Perché compilare un modello personalizzato? |
|----------|----------------------|
| **Il modello che ti serve non è nel catalogo** | Il catalogo Foundry Local è selezionato. Se il modello che vuoi non è elencato, compilalo autonomamente. |
| **Modelli ottimizzati** | Se hai ottimizzato un modello con dati specifici del dominio, devi compilare i tuoi pesi. |
| **Requisiti specifici di quantizzazione** | Potresti volere una strategia di precisione o quantizzazione diversa da quella predefinita del catalogo. |
| **Versioni più recenti dei modelli** | Quando viene rilasciato un nuovo modello su Hugging Face, potrebbe non essere ancora presente nel catalogo Foundry Local. Compilandolo autonomamente, puoi usarlo subito. |
| **Ricerca e sperimentazione** | Provare localmente diverse architetture, dimensioni o configurazioni dei modelli prima di scegliere quella da usare in produzione. |

---

## Riepilogo

In questo laboratorio hai imparato a:

| Passaggio | Attività svolta |
|------|-------------|
| 1 | Installare ONNX Runtime GenAI model builder |
| 2 | Compilare `Qwen/Qwen3-0.6B` da Hugging Face in un modello ONNX ottimizzato |
| 3 | Creare metadati del modello per l'individuazione nella cache dell'SDK |
| 4 | Registrare il modello compilato tramite la CLI |
| 5 | Avviare una chat interattiva con il modello personalizzato tramite la CLI |
| 6 | Interrogare il modello tramite l'API REST compatibile con OpenAI |
| 7 | Connetterti da Python, JavaScript e C# usando OpenAI SDK |
| 8 | Esplorare gli esempi attuali dell'SDK per i modelli personalizzati |

I modelli compatibili richiedono un'architettura supportata, gli asset di ONNX Runtime GenAI e una configurazione adeguata. L'API compatibile con OpenAI consente ai client di usare un modello registrato tramite il servizio locale.

---

## Concetti chiave

| Concetto | Dettaglio |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Converte i modelli Hugging Face in formato ONNX con quantizzazione, usando un solo comando |
| Formato ONNX | Foundry Local richiede modelli ONNX con la configurazione di ONNX Runtime GenAI |
| Modelli di chat | Il tokenizer e il modello di chat del modello definiscono come formattare i prompt |
| Destinazioni hardware | Compila per CPU, GPU NVIDIA (CUDA), DirectML (GPU Windows)o WebGPU, a seconda dell'hardware |
| Quantizzazione | Una precisione inferiore (int4) riduce le dimensioni e migliora la velocità a scapito di una parte della precisione; fp16 mantiene un'elevata qualità sulle GPU |
| Compatibilità API | I modelli personalizzati usano la stessa API compatibile con OpenAI dei modelli integrati |
| Foundry Local SDK | Configura la cache o il catalogo locale dell'SDK per individuare un modello personalizzato |

---

## Approfondimenti

| Risorsa | Link |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Guida ai modelli personalizzati di Foundry Local | [Compilare modelli per Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Famiglia di modelli Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Documentazione di Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Passaggi successivi

Continua con [Parte 11: chiamate a strumenti con modelli locali](part11-tool-calling.md) per scoprire come consentire ai modelli locali di chiamare funzioni esterne.

[← Parte 9: trascrizione vocale con Whisper](part9-whisper-voice-transcription.md) | [Parte 11: chiamate a strumenti →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->