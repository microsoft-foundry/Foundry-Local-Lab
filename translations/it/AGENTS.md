# Istruzioni per gli agenti di programmazione

Questo file fornisce contesto agli agenti di programmazione basati sull'IA (GitHub Copilot, Copilot Workspace, Codex, ecc.) che lavorano in questo repository.

## Panoramica del progetto

Si tratta di un **laboratorio pratico** per creare applicazioni di IA con [Foundry Local](https://foundrylocal.ai) — un runtime leggero che scarica, gestisce e rende disponibili modelli linguistici interamente sul dispositivo tramite un'API compatibile con OpenAI. Il laboratorio include guide dettagliate per le esercitazioni e campioni di codice eseguibili in Python, JavaScript e C#.

## Struttura del repository

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Dettagli su linguaggi e framework

### Python
- **Posizione:** `python/`, `zava-creative-writer-local/src/api/`
- **Dipendenze:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Pacchetti principali:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Intervallo di versioni supportato dal laboratorio:** Python 3.11–3.14 (Requisito del connettore Agent Framework)
- **Esecuzione:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Posizione:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Dipendenze:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Pacchetti principali:** `foundry-local-sdk`, `openai`
- **SDK Foundry Local:** Entrambi i manifest JavaScript fissano la versione di `foundry-local-sdk` 2.5.0.
- **Sistema dei moduli:** Moduli ES (`.mjs` file, `"type": "module"`)
- **Versione minima:** Node.js 22+
- **Esecuzione:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Posizione:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **File del progetto:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Pacchetti principali:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Destinazione:** .NET 10.0 (TFM condizionale: `net10.0-windows10.0.26100` su Windows, `net10.0` altrove)
- **Esecuzione:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Convenzioni di programmazione

### Generale
- Tutti gli esempi di codice sono **esempi autonomi in un singolo file** — senza librerie di utilità condivise o astrazioni.
- Ogni esempio viene eseguito in modo indipendente dopo l'installazione delle proprie dipendenze.
- Le chiavi API sono segnaposto chiaramente fittizi, come `"foundry-local"` oppure `"not-required"`.
- Individua in fase di esecuzione l'URL dinamico del servizio locale (`manager.urls[0]` in Python e JavaScript), quindi aggiungi `/v1` per il client OpenAI.
- L'SDK Foundry Local gestisce l'avvio del servizio e l'individuazione dell'endpoint; preferisci i modelli d'uso dell'SDK alle porte codificate direttamente.

### Python
- Usa `openai` SDK con `OpenAI(base_url=..., api_key="not-required")`.
- Inizializza `FoundryLocalManager` con `Configuration` da `foundry_local_sdk`, quindi usa `FoundryLocalManager.instance` per il ciclo di vita gestito dall'SDK.
- Per lo streaming: esegui un ciclo su `stream` oggetto con `for chunk in stream:`.
- Nessuna annotazione di tipo nei file di esempio (mantieni gli esempi concisi per chi partecipa al laboratorio).

### JavaScript
- Sintassi dei moduli ES: `import ... from "..."`.
- Crea il manager con `FoundryLocalManager.create({ appName })`, quindi recupera e carica un modello tramite `manager.catalog`.
- Per la chat nativa, usa `ChatSession`, `Request` e `Item`; elabora `processStreamingRequest()` con `for await` e rilascia le risorse della sessione e del manager.
- L'esempio Whisper usa `AudioSession` e `Item.audioFromUri()`; esamina il `speechResult` testo restituito.
- Per gli esempi HTTP compatibili con OpenAI, avvia il servizio web e usa `OpenAI` da `"openai"` con l'URL individuato.
- Il livello superiore `await` viene usato in tutto il progetto.

### C#
- Valori null abilitati, using impliciti, .NET 10.
- Usa `FoundryLocalManager.CreateAsync()` e `manager.StartWebServiceAsync()` per il ciclo di vita gestito dall'SDK.
- Streaming: `CompleteChatStreaming()` con `foreach (var update in completionUpdates)`.
- Il metodo principale `csharp/Program.cs` è un router CLI che inoltra alle `RunAsync()` metodi statici.

### Chiamata degli strumenti
- Il supporto alla chiamata degli strumenti varia in base al modello e alla variante; controlla i metadati aggiornati del catalogo.
- Gli schemi degli strumenti seguono il formato JSON di chiamata di funzioni di OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- La conversazione segue uno schema a più turni: utente → assistente (tool_calls) → strumento (risultati) → assistente (risposta finale).
- Il `tool_call_id` nei messaggi dei risultati degli strumenti deve corrispondere a `id` della chiamata allo strumento del modello.
- Gli esempi usano client compatibili con OpenAI; C# definisce gli strumenti con `ChatTool.CreateFunctionTool()`.

### Client SDK nativi
- JavaScript SDK 2.5.0 supporta in modo nativo `ChatSession` e `AudioSession`. I metodi diretti precedenti `ChatClient` e `AudioClient` sono deprecati; `completeStreamingChat()` restituisce un iterabile asincrono.
- L'esempio JavaScript di chiamata degli strumenti mantiene l'uso di HTTP compatibile con OpenAI perché la convalida diretta dei messaggi `ChatClient` rifiuta le chiamate agli strumenti dell'assistente con contenuto null.
- Le API native variano in base alla versione dell'SDK; usa gli esempi della [documentazione di riferimento corrente dell'SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) per il pacchetto installato.

### Modelli di ragionamento
- I marcatori di ragionamento dipendono dal modello. Consulta la documentazione del modello selezionato prima di analizzarli.

## Guide dei laboratori

I file dei laboratori si trovano in `labs/` in formato Markdown. Seguono una struttura uniforme:
- Immagine del logo nell'intestazione
- Titolo e riquadro degli obiettivi
- Panoramica, obiettivi di apprendimento, prerequisiti
- Sezioni esplicative dei concetti con diagrammi
- Esercizi numerati con blocchi di codice e risultati attesi
- Tabella riepilogativa, punti chiave, approfondimenti
- Collegamento di navigazione alla parte successiva

Quando modifichi il contenuto dei laboratori:
- Mantieni lo stile di formattazione Markdown e la gerarchia delle sezioni esistenti.
- I blocchi di codice devono specificare il linguaggio (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Quando il sistema operativo è rilevante, fornisci varianti dei comandi shell sia per bash sia per PowerShell.
- Usa gli stili dei riquadri `> **Note:**`, `> **Tip:**`, nonché `> **Troubleshooting:**` .
- Le tabelle usano il formato `| Header | Header |` con barre verticali.

## Comandi di compilazione e test

| Azione | Comando |
|--------|---------|
| **Esempi Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Esempi JS** | `cd javascript && npm install && node <script>.mjs` |
| **Esempi# C** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Genera diagrammi** | `npx mmdc -i <input>.mmd -o <output>.svg` (richiede i privilegi di root `npm install`) |

## Dipendenze esterne

- **CLI Foundry Local** viene usata per gli esercizi della CLI (`winget install Microsoft.FoundryLocal` oppure `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Il servizio **web Foundry Local** espone un'API REST compatibile con OpenAI su una porta dinamica.
- Per eseguire gli esempi non sono necessari servizi cloud, chiavi API o sottoscrizioni Azure.
- Parte 10 (modelli personalizzati) richiede inoltre `onnxruntime-genai` e scarica i pesi del modello da Hugging Face.

## File da non includere nel commit

Il file `.gitignore` dovrebbe escludere (e lo fa nella maggior parte dei casi):
- `.venv/` — ambienti virtuali Python
- `node_modules/` — dipendenze npm
- `models/` — output dei modelli ONNX compilati (file binari di grandi dimensioni generati dalla Parte 10)
- `cache_dir/` — cache dei modelli scaricati da Hugging Face
- `.olive-cache/` — directory di lavoro di Microsoft Olive
- `samples/audio/*.wav` — campioni audio generati (rigenerati tramite `python samples/audio/generate_samples.py`)
- Artefatti di compilazione Python standard (`__pycache__/`, `*.egg-info/`, `dist/`, ecc.)

## Licenza

MIT — consulta `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->