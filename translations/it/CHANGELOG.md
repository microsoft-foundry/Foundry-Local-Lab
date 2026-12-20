# Registro delle modifiche — Foundry Local Workshop

Di seguito sono documentate tutte le modifiche significative apportate a questo workshop.

---

## Non rilasciato — aggiornamento di SDK e workshop

### Modificato
- Migrati gli esempi Python, JavaScript e C# e i backend Zava alle API correnti di Foundry Local SDK, incluso il connettore Python Agent Framework e le sessioni audio native.
- Aggiornati i prerequisiti del workshop a Python 3.11–3.14, Node.js 22+ e .NET 10 e allineati i requisiti del motore dei pacchetti JavaScript.
- Aggiornate le guide di laboratorio in inglese e il README con i comandi CLI correnti, il rilevamento delle funzionalità dei modelli, il ciclo di vita degli SDK e la registrazione di modelli personalizzati.
- Chiarito quali problemi noti storici devono ancora essere verificati con le versioni attuali degli SDK e l'hardware disponibile.
- Aggiunti un rapporto di convalida e ripristinati gli esercizi guidati su SDK e agenti.
- Reso lo script di convalida NPU indipendente da un checkout specifico e dalla descrizione dell'hardware.
- Selezionato Agent Framework 1.28.0 per il progetto C# e annotata la versione nel laboratorio sul singolo agente.
- Aggiornato lo SDK JavaScript alla versione 2.5.0 e utilizzate sessioni native per la chat e la trascrizione.

### Corretto
- Gestite in modo coerente le risposte impreviste dei valutatori in tutti gli esempi di valutazione, senza inventare punteggi predefiniti.
- Sostituito un collegamento non disponibile alle ricette Olive con un collegamento funzionante alla documentazione Olive.
- Corretto il percorso del server Web JavaScript verso l'interfaccia utente Zava condivisa.
- Aggiornato il collegamento alle informazioni sulla piattaforma dopo la modifica dell'ancora a monte.
- Ignorati i nuovi file WAV di esempio generati e le varianti dei file di ambiente locali.
- Segnalati come errori i file audio generati mancanti o vuoti e conteggiati separatamente i file esistenti.
- Risolti i problemi di linting degli esempi Python e del progetto conclusivo.
- Mantenuti correttamente nel formato NDJSON gli eventi di revisione e di valutazione finale del progetto conclusivo Python.
- Rifiutate le decisioni non valide dell'editor del progetto conclusivo, anziché considerarle come accettazione.
- Mantenuto l'audio PCM dei file WAV con chunk RIFF estesi o aggiuntivi negli esempi JavaScript e C# di trascrizione.
- Corrette la parte, le durate e le istruzioni di generazione nella guida audio di esempio.

---

## 2026-03-11 — Parte 12 e 13, interfaccia Web, riscrittura di Whisper, correzione WinML/QNN e convalida

### Aggiunto
- **Parte 12: creazione di un'interfaccia Web per Zava Creative Writer** — nuova guida di laboratorio (`labs/part12-zava-ui.md`) con esercizi su NDJSON in streaming, browser `ReadableStream`, badge di stato dell'agente in tempo reale e streaming in tempo reale del testo degli articoli
- **Parte 13: workshop completato** — nuovo laboratorio riepilogativo (`labs/part13-workshop-complete.md`) con riepilogo di tutte le 12 parti, ulteriori idee e collegamenti a risorse
- **Interfaccia frontend Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — interfaccia browser condivisa in HTML/CSS/JS vanilla, utilizzata da tutti e tre i backend
- **Server HTTP JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — nuovo server HTTP in stile Express che integra l'orchestratore per l'accesso tramite browser
- **Backend ASP.NET Core C# #:** `zava-creative-writer-local/src/csharp-web/Program.cs` e `ZavaCreativeWriterWeb.csproj` — nuovo progetto Minimal API che fornisce l'interfaccia utente e trasmette NDJSON in streaming
- **Generatore di esempi audio:** `samples/audio/generate_samples.py` — script TTS offline che usa `pyttsx3` per generare file WAV a tema Zava per la Parte 9
- **Esempio audio:** `samples/audio/zava-full-project-walkthrough.wav` — nuovo esempio audio più lungo per i test di trascrizione
- **Script di convalida:** `validate-npu-workaround.ps1` — script PowerShell automatizzato per convalidare la soluzione alternativa NPU/QNN in tutti gli esempi C# Diagrammi Mermaid in formato SVG
- **Supporto multipiattaforma WinML:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Tutti e 3 i file C:** ## `.csproj` ora usano TFM condizionale e riferimenti ai pacchetti mutuamente esclusivi per il supporto multipiattaforma. In Windows: (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) TFM + `net9.0-windows10.0.26100` insieme completo `Microsoft.AI.Foundry.Local.WinML` (che include il plug-in QNN EP). In sistemi non Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (SDK di base). Il `win-arm64` RID codificato in modo fisso nei progetti Zava è stato sostituito dal rilevamento automatico. Una soluzione alternativa per una dipendenza transitiva esclude gli asset nativi da `Microsoft.ML.OnnxRuntime.Gpu.Linux` che presenta un riferimento win-arm64 non funzionante. La precedente soluzione NPU basata su try/catch è stata rimossa da tutti e 7 i file C# .

### Modificato
- **Parte 9 (Whisper):** Riscrittura sostanziale: JavaScript ora usa la funzionalità integrata dello SDK `AudioClient` (`model.createAudioClient()`) anziché l'inferenza manuale di ONNX Runtime; aggiornate le descrizioni dell'architettura, le tabelle comparative e i diagrammi della pipeline per rispecchiare l'approccio JS/C# `AudioClient` rispetto all'approccio Python con ONNX Runtime
- **Parte 11:** Aggiornati i collegamenti di navigazione (ora rimanda alla Parte 12); aggiunti diagrammi SVG renderizzati per il flusso di chiamata degli strumenti e la sequenza
- **Parte 10:** Aggiornata la navigazione affinché passi dalla Parte 12 invece di concludere il workshop
- **Whisper Python (`foundry-local-whisper.py`):** Ampliato con ulteriori esempi audio e una migliore gestione degli errori
- **Whisper JavaScript (`foundry-local-whisper.mjs`):** Riscritto per usare `model.createAudioClient()` con `audioClient.transcribe()` anziché sessioni manuali di ONNX Runtime
- **FastAPI Python (`zava-creative-writer-local/src/api/main.py`):** Aggiornato per fornire file statici dell'interfaccia utente insieme all'API
- **Console C# Zava (`zava-creative-writer-local/src/csharp/Program.cs`):** Rimossa la soluzione alternativa NPU (ora gestita dal pacchetto WinML)
- **README.md:** Aggiunta la sezione Parte 12 con tabelle degli esempi di codice e aggiunte ai backend; aggiunta la sezione Parte 13; aggiornati gli obiettivi di apprendimento e la struttura del progetto
- **KNOWN-ISSUES.md:** Rimosso il problema risolto #7 (C# Variante del modello SDK NPU — ora gestita dal pacchetto WinML). Rinumerati i problemi rimanenti a partire da #1–#6. Aggiornati i dettagli dell'ambiente con .NET SDK 10.0.104
- **AGENTS.md:** Aggiornato l'albero della struttura del progetto con le nuove voci `zava-creative-writer-local` aggiunte (`ui/`, `csharp-web/`, `server.mjs`); aggiornati i pacchetti C# chiave e i dettagli del TFM condizionale
- **laboratori/part2-foundry-local-sdk.md:** Aggiornato `.csproj` l'esempio per mostrare il modello multipiattaforma completo con TFM condizionale, riferimenti ai pacchetti mutuamente esclusivi e nota esplicativa

### Convalidato
- Tutti e 3 i progetti C# # (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) compilati correttamente su Windows ARM64
- Esempio di chat (`dotnet run chat`): il modello viene caricato `phi-3.5-mini-instruct-qnn-npu:1` tramite WinML/QNN: la variante NPU viene caricata direttamente senza fallback alla CPU
- Esempio di agente (`dotnet run agent`): eseguito end-to-end con conversazione su più turni e codice di uscita 0
- Foundry Local CLI v0.8.117 e SDK v0.9.0 su .NET SDK 9.0.312

---

## 2026-03-11 — correzioni del codice, pulizia dei modelli, diagrammi Mermaid e convalida

### Corretto
- **Tutti i 21 esempi di codice (7 Python, 7 JavaScript, 7 C#):** Aggiunta `model.unload()` / `unload_model()` / `model.UnloadAsync()` la pulizia all'uscita per risolvere gli avvisi di perdita di memoria OGA (Problema noto #4)
- **csharp/WhisperTranscription.cs:** Sostituito il fragile `AppContext.BaseDirectory` percorso relativo con `FindSamplesDirectory()` che risale le directory per individuare `samples/audio` in modo affidabile (Problema noto #7)
- **csharp/csharp.csproj:** Sostituito il valore `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` codificato in modo fisso con un fallback di rilevamento automatico usando `$(NETCoreSdkRuntimeIdentifier)` così che `dotnet run` funzioni su qualsiasi piattaforma senza il flag `-r` specificato ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Modificato
- **Parte 8:** Convertito il ciclo di iterazione guidato dalla valutazione da diagramma ASCII a riquadri a immagine SVG renderizzata
- **Parte 10:** Convertito il diagramma della pipeline di compilazione da frecce ASCII a immagine SVG renderizzata
- **Parte 11:** Convertiti i diagrammi del flusso e della sequenza di chiamata degli strumenti in immagini SVG renderizzate
- **Parte 10:** Spostata la sezione "Workshop completato!" alla Parte 11 (il laboratorio finale); sostituita con il collegamento "Passaggi successivi"
- **KNOWN-ISSUES.md:** Riconvalida completa di tutti i problemi rispetto a CLI v0.8.117. Rimossi quelli risolti: perdita di memoria OGA (aggiunta la pulizia), percorso Whisper (FindSamplesDirectory), inferenza prolungata con HTTP 500 (non riproducibile, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice limitazioni (ora funziona con `"required"` e il targeting di funzioni specifiche su qwen2.5-0.5b). Aggiornato il problema JS Whisper: ora tutti i file restituiscono un output/binario vuoto (regressione da v0.9.x, gravità aumentata a Major). Aggiornato #4 RID C# con soluzione alternativa basata sul rilevamento automatico e collegamento [#497](https://github.com/microsoft/Foundry-Local/issues/497) . Restano aperti 7 problemi.
- **javascript/foundry-local-whisper.mjs:** Corretto il nome della variabile di pulizia (`whisperModel` → `model`)

### Convalidato
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — eseguito correttamente con pulizia
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — eseguito correttamente con pulizia
- C#: `dotnet build` compila con 0 avvisi e 0 errori (destinazione net9.0)
- Tutti e 7 i file Python superano il `py_compile` controllo della sintassi
- Tutti e 7 i file JavaScript superano la `node --check` convalida della sintassi

---

## 2026-03-10 — Parte 11: chiamata degli strumenti, ampliamento delle API dello SDK e copertura dei modelli

### Aggiunto
- **Parte 11: chiamata degli strumenti con modelli locali** — nuova guida di laboratorio (`labs/part11-tool-calling.md`) con 8 esercizi su schemi degli strumenti, flusso su più turni, chiamate multiple agli strumenti, strumenti personalizzati, chiamata degli strumenti ChatClient e `tool_choice`
- **Esempio Python:** `python/foundry-local-tool-calling.py` — chiamata degli strumenti con strumenti `get_weather`/`get_population` usando OpenAI SDK
- **Esempio JavaScript:** `javascript/foundry-local-tool-calling.mjs` — chiamata degli strumenti usando le funzionalità native dello SDK `ChatClient` (`model.createChatClient()`)
- **Esempio C# #:** `csharp/ToolCalling.cs` — chiamata degli strumenti usando `ChatTool.CreateFunctionTool()` con OpenAI C# SDK
- **Parte 2, esercizio 7:** Client di chat nativo `ChatClient` — `model.createChatClient()` (JS) e `model.GetChatClientAsync()` (C#) come alternative a OpenAI SDK
- **Parte 2, esercizio 8:** Varianti dei modelli e selezione dell'hardware — `selectVariant()`, `variants`, tabella delle varianti NPU (7 modelli)
- **Parte 2, esercizio 9:** Aggiornamenti dei modelli e del catalogo — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Parte 2, esercizio 10:** Modelli di ragionamento — `phi-4-mini-reasoning` con `<think>` esempi di analisi dei tag
- **Parte 3, esercizio 4:** `createChatClient` come alternativa a OpenAI SDK, con documentazione sul modello di callback in streaming
- **AGENTS.md:** Aggiunte convenzioni di programmazione per chiamata degli strumenti, ChatClient e modelli di ragionamento

### Modificato
- **Parte 1:** Catalogo dei modelli ampliato — aggiunti phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Parte 2:** Tabelle di riferimento delle API ampliate — aggiunti `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Parte 2:** Rinumerati gli esercizi da 7-9 a 10-13 per fare spazio ai nuovi esercizi
- **Parte 3:** Aggiornata la tabella dei concetti chiave per includere ChatClient nativo
- **README.md:** Aggiunta la sezione Parte 11 con la tabella degli esempi di codice; aggiunto l'obiettivo di apprendimento #11; aggiornato l'albero della struttura del progetto
- **csharp/Program.cs:** Aggiunto il caso `toolcall` al router CLI e aggiornato il testo della guida

---

## 2026-03-09 — aggiornamento SDK v0.9.0, inglese britannico e ciclo di convalida

### Modificato
- **Tutti gli esempi di codice (Python, JavaScript, C#):** Aggiornati all'API Foundry Local SDK v0.9.0 — corretto `await catalog.getModel()` (mancava `await`), aggiornati `FoundryLocalManager` i modelli di inizializzazione, corretto il rilevamento dell'endpoint
- **Tutte le guide di laboratorio (Parti 1-10):** Convertite all'inglese britannico (colour, catalogue, optimised, ecc.)
- **Tutte le guide di laboratorio:** Esempi di codice dell'SDK aggiornati per corrispondere all'API della versione 0.9.0
- **Tutte le guide di laboratorio:** Tabelle di riferimento dell'API e blocchi di codice degli esercizi aggiornati
- **Correzione critica JavaScript:** Aggiunta la proprietà mancante `await` su `catalog.getModel()` — restituiva un `Promise` non un `Model` oggetto, causando errori silenziosi nelle fasi successive

### Convalidato
- Tutti gli esempi Python vengono eseguiti correttamente con il servizio Foundry Local
- Tutti gli esempi JavaScript vengono eseguiti correttamente (Node.js 18+)
- Il progetto C# viene compilato ed eseguito su .NET 9.0 (compatibilità futura con l'assembly SDK di net8.0)
- 29 file modificati e convalidati in tutto il workshop

---

## Indice dei file

| File | Ultimo aggiornamento | Descrizione |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Catalogo dei modelli ampliato |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nuovi esercizi 7-10, tabelle API ampliate |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Nuovo esercizio 4 (ChatClient), punti chiave aggiornati |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + inglese britannico |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + inglese britannico |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + inglese britannico |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + inglese britannico |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diagramma Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + inglese britannico |
| `labs/part10-custom-models.md` | 2026-03-11 | Diagramma Mermaid, Workshop Complete spostato alla Parte 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Nuovo laboratorio, diagrammi Mermaid, sezione Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Nuovo: esempio di chiamata degli strumenti |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Nuovo: esempio di chiamata degli strumenti |
| `csharp/ToolCalling.cs` | 2026-03-10 | Nuovo: esempio di chiamata degli strumenti |
| `csharp/Program.cs` | 2026-03-10 | Aggiunto `toolcall` comando CLI |
| `README.md` | 2026-03-10 | Parte 11, struttura del progetto |
| `AGENTS.md` | 2026-03-10 | Chiamata degli strumenti + convenzioni ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Rimosso il problema risolto #7; restano 6 problemi aperti |
| `csharp/csharp.csproj` | 2026-03-11 | TFM multipiattaforma, WinML/riferimenti condizionali all'SDK di base |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM multipiattaforma, rilevamento automatico del RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM multipiattaforma, rilevamento automatico del RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Rimosso il workaround try-/catch per NPU |
| `csharp/SingleAgent.cs` | 2026-03-11 | Rimosso il workaround try-/catch per NPU |
| `csharp/MultiAgent.cs` | 2026-03-11 | Rimosso il workaround try-/catch per NPU |
| `csharp/RagPipeline.cs` | 2026-03-11 | Rimosso il workaround try-/catch per NPU |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Rimosso il workaround try-/catch per NPU |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Esempio di .csproj multipiattaforma |
| `AGENTS.md` | 2026-03-11 | Aggiornati i pacchetti C# e i dettagli TFM |
| `CHANGELOG.md` | 2026-03-11 | Questo file |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->