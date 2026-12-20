<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Workshop su Foundry Local - Crea app di IA sul dispositivo

Un workshop pratico per eseguire modelli linguistici sul tuo computer e creare applicazioni intelligenti con [Foundry Local](https://foundrylocal.ai) e [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Che cos'è Foundry Local?** Foundry Local è un runtime leggero che ti consente di scaricare, gestire e distribuire modelli linguistici interamente sul tuo hardware. Espone un' **API compatibile con OpenAI** così qualsiasi strumento o SDK compatibile con OpenAI può connettersi, senza bisogno di un account cloud.

### 🌐 Supporto multilingue

#### Supportato tramite GitHub Action (Automatico e sempre aggiornato)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabo](../ar/README.md) | [Bengalese](../bn/README.md) | [Bulgaro](../bg/README.md) | [Birmano (Myanmar)](../my/README.md) | [Cinese (Semplificato)](../zh-CN/README.md) | [Cinese (Tradizionale, Hong Kong)](../zh-HK/README.md) | [Cinese (Tradizionale, Macao)](../zh-MO/README.md) | [Cinese (Tradizionale, Taiwan)](../zh-TW/README.md) | [Croato](../hr/README.md) | [Ceco](../cs/README.md) | [Danese](../da/README.md) | [Olandese](../nl/README.md) | [Estone](../et/README.md) | [Finlandese](../fi/README.md) | [Francese](../fr/README.md) | [Tedesco](../de/README.md) | [Greco](../el/README.md) | [Ebraico](../he/README.md) | [Hindi](../hi/README.md) | [Ungherese](../hu/README.md) | [Indonesiano](../id/README.md) | [Italiano](./README.md) | [Giapponese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malese](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalese](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norvegese](../no/README.md) | [Persiano (Farsi)](../fa/README.md) | [Polacco](../pl/README.md) | [Portoghese (Brasile)](../pt-BR/README.md) | [Portoghese (Portogallo)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumeno](../ro/README.md) | [Russo](../ru/README.md) | [Serbo (Cirillico)](../sr/README.md) | [Slovacco](../sk/README.md) | [Sloveno](../sl/README.md) | [Spagnolo](../es/README.md) | [Swahili](../sw/README.md) | [Svedese](../sv/README.md) | [Tagalog (Filippino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailandese](../th/README.md) | [Turco](../tr/README.md) | [Ucraino](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Preferisci clonare il repository localmente?**
>
> Questo repository include traduzioni in oltre 50 lingue, che aumentano notevolmente le dimensioni del download. Per clonare senza le traduzioni, usa lo sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> In questo modo avrai tutto il necessario per completare il corso con un download molto più rapido.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Obiettivi di apprendimento

Al termine di questo workshop sarai in grado di:

| # | Obiettivo |
|---|-----------|
| 1 | Installare Foundry Local e gestire i modelli con la CLI |
| 2 | Padroneggiare l'API dell'SDK di Foundry Local per la gestione programmatica dei modelli |
| 3 | Connetterti al server di inferenza locale usando gli SDK per Python, JavaScript e C# SDK |
| 4 | Creare una pipeline di generazione aumentata dal recupero (RAG) che fonda le risposte sui tuoi dati |
| 5 | Creare agenti IA con istruzioni e personalità persistenti |
| 6 | Orchestrare flussi di lavoro multiagente con cicli di feedback |
| 7 | Esplorare un'app completa di livello produttivo: Zava Creative Writer |
| 8 | Creare framework di valutazione con set di dati di riferimento e valutazioni LLM-as-judge |
| 9 | Trascrivere audio con Whisper: conversione vocale in testo sul dispositivo usando l'SDK di Foundry Local |
| 10 | Compilare ed eseguire modelli personalizzati o di Hugging Face con ONNX Runtime GenAI e Foundry Local |
| 11 | Consentire ai modelli locali di chiamare funzioni esterne usando il pattern di chiamata degli strumenti |
| 12 | Creare un'interfaccia utente basata su browser per Zava Creative Writer con streaming in tempo reale |

---

## Prerequisiti

| Requisito | Dettagli |
|-------------|---------|
| **Hardware** | I requisiti variano in base al modello e al provider di esecuzione; assicurati di avere memoria e spazio su disco sufficienti per la variante selezionata. |
| **Sistema operativo** | Windows, macOS su Apple silicon o una distribuzione Linux supportata. Consulta [le piattaforme supportate](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **CLI di Foundry Local** | Installa tramite `winget install Microsoft.FoundryLocal` (Windows) oppure `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Consulta la [documentazione di riferimento della CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) e le [release](https://github.com/microsoft/Foundry-Local/releases) per i dettagli sull'installazione. |
| **Runtime del linguaggio** | **Python 3.11–3.14**, **.SDK .NET 10**, oppure **Node.js 22+**, a seconda del percorso scelto |
| **Git** | Per clonare questo repository |

---

## Per iniziare

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Linguaggio | Avvio rapido |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Parti del workshop

### Parte 1: Introduzione a Foundry Local

**Guida al laboratorio:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Che cos'è Foundry Local e come funziona
- Installare la CLI su Windows e macOS
- Esplorare i modelli: elencarli, scaricarli ed eseguirli
- Comprendere gli alias dei modelli e le porte dinamiche

---

### Parte 2: Approfondimento sull'SDK di Foundry Local

**Guida al laboratorio:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Perché usare l'SDK invece della CLI per lo sviluppo di applicazioni
- Pattern attuali degli SDK per Python, JavaScript e C#
- Gestione del servizio, esplorazione del catalogo e ciclo di vita dei modelli (download, caricamento, scaricamento)
- Pattern di avvio rapido: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metadati e alias dei modelli, e selezione delle varianti in base all'hardware

---

### Parte 3: SDK e API

**Guida al laboratorio:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Connettersi a Foundry Local da Python, JavaScript e C#
- Usare l'SDK di Foundry Local per gestire il servizio a livello programmatico
- Trasmettere in streaming i completamenti delle chat tramite l'API compatibile con OpenAI
- Riferimento ai metodi dell'SDK per ogni linguaggio

**Esempi di codice:**

| Linguaggio | File | Descrizione |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Chat di base in streaming |
| C# | `csharp/BasicChat.cs` | Chat in streaming con .NET |
| JavaScript | `javascript/foundry-local.mjs` | Chat in streaming con Node.js |

---

### Parte 4: Generazione aumentata dal recupero (RAG)

**Guida al laboratorio:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Che cos'è la RAG e perché è importante
- Creare una base di conoscenza in memoria
- Recupero basato sulla sovrapposizione di parole chiave con punteggio
- Comporre prompt di sistema fondati sui dati
- Eseguire una pipeline RAG completa sul dispositivo

**Esempi di codice:**

| Linguaggio | File |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Parte 5: Creare agenti IA

**Guida al laboratorio:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Che cos'è un agente IA (rispetto a una chiamata LLM semplice)
- Il pattern `ChatAgent` e Microsoft Agent Framework
- Istruzioni di sistema, personalità e conversazioni su più turni
- Output strutturato (JSON) dagli agenti

**Esempi di codice:**

| Linguaggio | File | Descrizione |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agente singolo con Agent Framework |
| C# | `csharp/SingleAgent.cs` | Agente singolo (pattern ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Agente singolo (pattern ChatAgent) |

---

### Parte 6: Flussi di lavoro multiagente

**Guida al laboratorio:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Pipeline multiagente: ricercatore → autore → revisore
- Orchestrazione sequenziale e cicli di feedback
- Configurazione condivisa e passaggi strutturati
- Progettare un flusso di lavoro multiagente personalizzato

**Esempi di codice:**

| Linguaggio | File | Descrizione |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline con tre agenti |
| C# | `csharp/MultiAgent.cs` | Pipeline con tre agenti |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline con tre agenti |

---

### Parte 7: Zava Creative Writer - Applicazione finale

**Guida al laboratorio:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Un'app multiagente di livello produttivo con 4 agenti specializzati
- Pipeline sequenziale con cicli di feedback guidati dal valutatore
- Output in streaming, ricerca nel catalogo prodotti e passaggi strutturati in JSON
- Implementazione completa in Python (FastAPI), JavaScript (CLI Node.js), e C# (applicazione console .NET)

**Esempi di codice:**

| Linguaggio | Directory | Descrizione |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Servizio web FastAPI con orchestratore |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Applicazione CLI Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Applicazione console .NET 10 |

---

### Parte 8: Sviluppo guidato dalla valutazione

**Guida al laboratorio:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Creare un framework di valutazione sistematico per gli agenti IA usando set di dati di riferimento
- Controlli basati su regole (lunghezza, copertura delle parole chiave, termini vietati) + valutazione LLM-as-judge
- Confronto affiancato delle varianti dei prompt con schede di valutazione aggregate
- Estende il pattern dell'agente Zava Editor della Parte 7, trasformandolo in una suite di test offline
- percorsi Python, JavaScript e C# di sviluppo

**Esempi di codice:**

| Linguaggio | File | Descrizione |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Framework di valutazione |
| C# | `csharp/AgentEvaluation.cs` | Framework di valutazione |
| JavaScript | `javascript/foundry-local-eval.mjs` | Framework di valutazione |

---

### Parte 9: Trascrizione vocale con Whisper

**Guida al laboratorio:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Trascrizione da parlato a testo usando OpenAI Whisper in esecuzione locale
- Elaborazione audio all'insegna della privacy: l'audio non lascia mai il tuo dispositivo
- percorsi Python, JavaScript e C# di sviluppo; l'esempio JavaScript usa un `AudioSession`
- Include file audio di esempio a tema Zava per esercitazioni pratiche

**Esempi di codice:**

| Linguaggio | File | Descrizione |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Trascrizione vocale con Whisper |
| C# | `csharp/WhisperTranscription.cs` | Trascrizione vocale con Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Trascrizione vocale con Whisper |

> **Nota:** Gli esempi usano Foundry Local SDK per scaricare e caricare un modello Whisper, quindi eseguono la trascrizione tramite sessioni audio native o client. Consulta il catalogo per gli alias Whisper disponibili. Per scaricare i modelli è necessario l’accesso a Internet; l’inferenza viene eseguita localmente.

---

### Parte 10: utilizzo di modelli personalizzati o di Hugging Face

**Guida al laboratorio:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Compilazione di modelli Hugging Face nel formato ONNX ottimizzato con ONNX Runtime GenAI model builder
- Compilazione specifica per hardware (CPU, GPU NVIDIA, DirectML, WebGPU) e quantizzazione (int4, fp16, bf16)
- Creazione di file di configurazione dei modelli di chat per Foundry Local
- Aggiunta dei modelli compilati alla cache di Foundry Local
- Esecuzione di modelli personalizzati tramite CLI, API REST e OpenAI SDK
- Esempio di riferimento: compilazione di Qwen/Qwen3-0.6B dall’inizio alla fine

---

### Parte 11: chiamate a strumenti con modelli locali

**Guida al laboratorio:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Abilitare i modelli locali a chiamare funzioni esterne (strumento/chiamate a funzioni)
- Definire gli schemi degli strumenti usando il formato di chiamata a funzioni di OpenAI
- Gestire il flusso di conversazione con chiamate a strumenti su più turni
- Eseguire localmente le chiamate agli strumenti e restituire i risultati al modello
- Verificare le funzionalità del modello prima di usare le chiamate a strumenti
- Usare client compatibili con OpenAI per le chiamate a strumenti

**Esempi di codice:**

| Linguaggio | File | Descrizione |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Chiamate a strumenti per meteo/e popolazione |
| C# | `csharp/ToolCalling.cs` | Chiamate a strumenti con .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Chiamate a strumenti con il client OpenAI |

---

### Parte 12: creazione di un’interfaccia web per Zava Creative Writer

**Guida al laboratorio:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Aggiungere un’interfaccia front-end basata su browser a Zava Creative Writer
- Servire l’interfaccia condivisa da Python (FastAPI), JavaScript (HTTP di Node.js), e C# (ASP.NET Core)
- Usare NDJSON in streaming nel browser con Fetch API e ReadableStream
- Indicatori di stato dell’agente in tempo reale e streaming live del testo dell’articolo

**Codice (interfaccia condivisa):**

| File | Descrizione |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Layout della pagina |
| `zava-creative-writer-local/ui/style.css` | Stili |
| `zava-creative-writer-local/ui/app.js` | Logica di lettura dello stream e aggiornamento del DOM |

**Aggiunte al backend:**

| Linguaggio | File | Descrizione |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Aggiornato per servire un’interfaccia utente statica |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Nuovo server HTTP che avvolge l’orchestratore |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Nuovo progetto API minimale ASP.NET Core |

---

### Parte 13: workshop completato

**Guida al laboratorio:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Riepilogo di tutto ciò che hai realizzato nelle 12 parti
- Altre idee per estendere le tue applicazioni
- Link a risorse e documentazione

---

## Struttura del progetto

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## Risorse

| Risorsa | Link |
|----------|------|
| Sito web di Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Catalogo dei modelli | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local su GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Guida introduttiva | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Riferimento SDK di Foundry Local | [Microsoft Learn - Riferimento SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licenza

Questo progetto è distribuito con la [licenza MIT](../../LICENSE).

---

**Buon lavoro! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->