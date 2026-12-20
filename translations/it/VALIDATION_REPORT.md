# Report di convalida: aggiornamento di SDK e contenuti

## Ambito e riepilogo

Questo report riguarda il workshop Foundry Local in lingua inglese, gli esempi e le risorse di distribuzione. Registra i controlli completati e le aree che non è stato possibile convalidare. Le traduzioni generate sono escluse.

- Aggiornati gli esempi Python, JavaScript e C# esempi SDK e indicazioni in inglese; le traduzioni generate non sono state modificate.
- Su Windows x64, sono stati eseguiti diversi esempi Python con un modello di piccole dimensioni memorizzato nella cache. Le valutazioni con il modello predefinito hanno completato entrambe le schede di valutazione da cinque casi in tutti e tre i percorsi; le risposte finali Python e JavaScript alla chiamata degli strumenti erano imprecise, nonostante le chiamate agli strumenti fossero riuscite.
- I test di regressione Python e i test JavaScript delle chiamate agli strumenti basati su mock sono stati superati. Tutti e tre i progetti C# hanno superato le compilazioni rigorose dopo aver selezionato Agent Framework 1.28.0 per il progetto principale. Le esecuzioni JavaScript isolate hanno testato l’SDK, le chiamate agli strumenti e una pipeline Zava limitata con un modello memorizzato nella cache.
- macOS, Windows ARM64/NPU, conversione di modelli personalizzati, copertura completa del modello predefinito e pipeline completa dell’interfaccia utente di Zava restano non verificati.

## Ambiente di test

Le esecuzioni dal vivo osservate sono state effettuate su Windows x64 con un Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 e Python SDK 2.5.0. Python Agent Framework era `1.0.0b261106`, mentre OpenAI Python SDK era alla versione 2.54.0. Il manifest del workshop installato consente un intervallo di versioni; queste sono le versioni effettivamente testate.

Il pacchetto wheel Python SDK 2.3.1, la versione minima indicata nel manifest, dichiara le importazioni audio utilizzate dall’esempio Whisper. Questo controllo statico non dimostra che l’esempio venga eseguito con questa versione precedente.

I controlli JavaScript hanno utilizzato Node.js 24.24.0 e OpenAI JavaScript SDK 4.104.0. Le esecuzioni iniziali hanno utilizzato Foundry Local JavaScript SDK 1.2.4. I controlli successivi, effettuati solo con la cache, hanno usato SDK 2.5.0 con ONNX Runtime 1.32.0 e ONNX Runtime GenAI 0.20.0 ripristinati separatamente in una directory temporanea di sessione. Le verifiche di compilazione C# h hanno utilizzato .NET SDK 10.0.405.

I precedenti test dal vivo delle chat Python hanno sovrascritto in memoria l’alias del modello e la cache per usare la variante `qwen2.5-0.5b` CPU memorizzata nella cache. I file di esempio utilizzano ancora gli alias documentati come predefiniti. I test Whisper riusciti hanno utilizzato `whisper-tiny`, non quello predefinito nell’esempio `whisper-medium`; i successivi tentativi con il modello predefinito sono riportati di seguito.

Le# esecuzioni dal vivo hanno utilizzato una copia del progetto principale specifica della sessione, con le stesse dipendenze del progetto del workshop. Tale copia ha utilizzato modelli `qwen2.5-0.5b` oppure `whisper-tiny` CPU memorizzati nella cache, ha ignorato i download dei provider di esecuzione e ha restituito un errore invece di scaricare un modello mancante. Queste esecuzioni non convalidano gli alias predefiniti né la configurazione di avvio originale.

Su quella copia, `dotnet run --no-build --project <copy> -- <command>` è terminato correttamente per `chat`, `rag`, `agent`, `multi`, `toolcall` e `whisper` (con `samples/audio/zava-customer-inquiry.wav` superato esplicitamente). Il comando `eval` si è interrotto a causa di JSON non valido per il giudice, dopo sei risultati. La corretta terminazione dei processi non dimostra la qualità delle risposte.

Anche la console C# del progetto capstone è stata testata in una copia specifica della sessione, con il modello di piccole dimensioni memorizzato nella cache, download e nuovi tentativi disabilitati e prompt e limiti di token ridotti. La pipeline è stata completata, ma l’articolo è risultato troncato e conteneva affermazioni imprecise. La copia è stata compilata senza metadati SourceLink perché si trovava al di fuori di un checkout Git; il progetto effettivo aveva già superato una compilazione rigorosa.

Le esecuzioni dal vivo JavaScript hanno utilizzato copie isolate e una copia locale di `qwen2.5-0.5b`. Per il progetto capstone, le copie hanno sostituito l’alias predefinito con quel modello CPU, richiesto un modello già presente nella cache, disabilitato download e nuovi tentativi e ridotto prompt e limiti di token. Anche la copia web ha utilizzato una porta loopback effimera. La pipeline CLI limitata è stata ripetuta con SDK 2.5.0. Queste esecuzioni non dimostrano il comportamento con il modello predefinito, il ciclo di feedback completo o la qualità complessiva delle risposte.

## Inventario

L’inventario copre i file tracciati in lingua inglese e individua test mirati, non una copertura di test completa. Le date dell’ultimo commit si riferiscono a questo branch. Le traduzioni generate e le immagini tradotte sono escluse.

| Percorso | Tipo | Lingua/runtime | File delle dipendenze | Test | Ultimo commit |
|---|---|---|---|---|---|
| `.gitignore` | Configurazione | Varie | — | N/A | 2026-03-10 |
| `AGENTS.md` | Documentazione | Markdown/testo | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Documentazione | Markdown/testo | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Documentazione | Markdown/testo | — | N/A | 2026-12-13 |
| `LICENSE` | Documentazione | Markdown/testo | — | N/A | 2026-03-06 |
| `README.md` | Documentazione | Markdown/testo | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Documentazione | Markdown/testo | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Esempio | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/BasicChat.cs` | Esempio | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/MultiAgent.cs` | Esempio | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/Program.cs` | Esempio | .NET | `csharp/csharp.csproj` | No | 2026-03-11 |
| `csharp/RagPipeline.cs` | Esempio | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/SingleAgent.cs` | Esempio | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/ToolCalling.cs` | Esempio | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Esempio | .NET | `csharp/csharp.csproj` | Mirati | 2026-12-13 |
| `csharp/csharp.csproj` | Configurazione | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Risorsa | Immagine | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Risorsa | Immagine | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Risorsa | Immagine | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Risorsa | Immagine | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Risorsa | Immagine | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Risorsa | Immagine | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Risorsa | Immagine | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Risorsa | Immagine | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Risorsa | Immagine | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Risorsa | Immagine | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Risorsa | Immagine | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Risorsa | Immagine | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Risorsa | Immagine | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Risorsa | Immagine | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Risorsa | Immagine | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Risorsa | Immagine | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Risorsa | Immagine | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Risorsa | Immagine | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Esempio | Node.js | `javascript/package.json` | Mirati | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Esempio | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Esempio | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Esempio | Node.js | `javascript/package.json` | Mirati | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Esempio | Node.js | `javascript/package.json` | Mirati | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Esempio | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/foundry-local.mjs` | Esempio | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/package.json` | Configurazione | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `labs/part1-getting-started.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Laboratorio | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Laboratorio | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Configurazione | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Esempio | Python | `python/requirements.txt` | Mirati | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Esempio | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local-rag.py` | Esempio | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Esempio | Python | `python/requirements.txt` | Mirati | 2026-12-13 |
| `python/foundry-local-whisper.py` | Esempio | Python | `python/requirements.txt` | Mirati | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Esempio | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local.py` | Esempio | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/requirements.txt` | Configurazione | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Risorsa | Audio/documentazione | Vedi il README audio | No | 2026-03-11 |
| `samples/audio/generate_samples.py` | Script | Python | Vedi il README audio | Mirato | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Risorsa | Audio/documentazione | Vedi il README audio | No | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Risorsa | Audio/documentazione | Vedi il README audio | No | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Risorsa | Audio/documentazione | Vedi il README audio | No | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Risorsa | Audio/documentazione | Vedi il README audio | No | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Risorsa | Audio/documentazione | Vedi il README audio | No | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Risorsa | Audio/documentazione | Vedi il README audio | No | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Configurazione | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Script | PowerShell | — | Mirato | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Mirato | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Mirato | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Mirato | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Mirato | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Configurazione | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Mirato | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Configurazione | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | No | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Mirato | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Configurazione | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | No | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Mirato | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Configurazione | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Mirato | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | UI | Browser | — | No | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | UI | Browser | — | No | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | UI | Browser | — | No | 2026-03-11 |

Nessuna `.github/` directory, workflow CI del repository, configurazione Dependabot, workflow CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` o `CONTRIBUTING.md` non è stata trovata nel checkout. Le impostazioni del repository e le funzionalità di sicurezza a livello di organizzazione non sono state verificate.

## Mappa dei laboratori e del codice

| Parte | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Esercizi CLI | Esercizi CLI | Esercizi CLI |
| 2–3: SDK e chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Agente singolo | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Più agenti | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Progetto finale Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Valutazione | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Modelli personalizzati | Comandi del laboratorio ed esempi inline | Comandi del laboratorio ed esempi inline | Comandi del laboratorio ed esempi inline |
| 11: Chiamata di strumenti | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Interfaccia web | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Conclusione | Riepilogo | Riepilogo | Riepilogo |

La parte 12 condivide i file in `zava-creative-writer-local/ui/`. La parte 9 usa `samples/audio/`. Le parti 1, 10 e 13 non hanno un file di esempio dedicato in ogni linguaggio. I file indicati esistono; questa verifica non dimostra che ogni frammento sia stato eseguito.

## Risultati per parte e percorso

| Parte | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Comandi della CLI per versione, catalogo e informazioni sui modelli osservati su Windows. L'esecuzione interattiva predefinita del modello non è stata verificata nuovamente. | Stessa CLI. | Stessa CLI. |
| 2–3: SDK e chat | Il gestore SDK, il caricamento del modello, l'endpoint individuato dinamicamente e la chat in streaming sono stati eseguiti con il modello piccolo memorizzato nella cache. | Una copia esclusivamente cache dell'esempio di chat nativo dell'SDK 2.5.0 ha trasmesso una risposta in streaming. L'alias predefinito non è stato testato in quell'esecuzione e la risposta conteneva errori fattuali. | L'esempio di chat predefinito è stato eseguito correttamente dopo la configurazione del provider. |
| 4: RAG | L'esempio è stato eseguito con il modello piccolo memorizzato nella cache. La qualità dell'output non è stata valutata sistematicamente. | Una copia limitata dell'SDK 2.5.0 è stata eseguita con il modello memorizzato nella cache, ma includeva dettagli di installazione assenti dal contesto recuperato. | L'esempio RAG predefinito è stato eseguito dopo la configurazione del provider; la qualità dell'ancoraggio alle fonti non è stata valutata sistematicamente. |
| 5–6: Agenti | Gli esempi con agente singolo e multi-agente sono stati eseguiti con il modello piccolo memorizzato nella cache. Sono state osservate risposte complete e in streaming di Agent Framework; in una sessione di due turni è stato ricordato il nome fornito nel primo turno. | Copie limitate dell'SDK 2.5.0 hanno completato le chiamate con agente singolo e multi-agente usando il modello memorizzato nella cache; l'output multi-agente è stato troncato. | Gli esempi predefiniti con agente singolo e multi-agente sono stati completati dopo la configurazione del provider; la qualità dell'output non è stata valutata sistematicamente. |
| 7: Progetto finale Zava | I test degli agenti simulati verificano l'accettazione e due cicli di revisione. La pipeline completa con API reali non è stata eseguita. | Una copia CLI limitata, con modello memorizzato nella cache, ha completato ricerca, ricerca del prodotto, stesura e revisione con l'SDK 2.5.0. Le impostazioni predefinite e le revisioni non sono state verificate. | Una copia console limitata, con modello memorizzato nella cache, ha completato la pipeline. L'articolo è stato troncato e conteneva inesattezze; le impostazioni predefinite e le revisioni restano da verificare. |
| 8: Valutazione | Il modello predefinito ha completato entrambe le schede di valutazione da cinque casi. Una precedente esecuzione con il modello piccolo si è interrotta dopo sette risultati a causa di un output non valido del valutatore. | Il modello predefinito ha completato entrambe le schede di valutazione da cinque casi. Una precedente esecuzione limitata con il modello piccolo si è interrotta dopo un risultato a causa di un output non valido del valutatore. | Dopo aver configurato correttamente il provider, il modello predefinito ha completato entrambe le schede di valutazione da cinque casi. Una precedente esecuzione con il modello memorizzato nella cache si è interrotta dopo sei risultati a causa di un output non valido del valutatore. |
| 9: Whisper | Il predefinito `whisper-medium` esempio ha restituito il testo per tutti e sei i file WAV con la suddivisione in blocchi, ma la trascrizione lunga conteneva omissioni. L'accuratezza della trascrizione completa non è stata valutata. | Il predefinito `whisper-medium` esempio ha restituito il testo per tutti e sei i file WAV con la suddivisione in blocchi, ma la trascrizione lunga conteneva omissioni. L'accuratezza della trascrizione completa non è stata valutata. | Una versione selezionata per CPU `whisper-medium` di convalida ha trascritto tutti e sei i file nel confronto seguente. La variante CUDA predefinita è stata caricata, ma la trascrizione del primo file non è riuscita perché le dipendenze di runtime non erano disponibili. |
| 10: Modelli personalizzati | La conversione, la registrazione e l'inferenza di Qwen3 non sono state eseguite. | Inferenza con modelli personalizzati non eseguita. | Inferenza con modelli personalizzati non eseguita. |
| 11: Chiamata di strumenti | Il modello memorizzato nella cache ha richiesto `get_weather`; la risposta finale ha dichiarato erroneamente che si era verificato un errore. | I test basati su mock verificano la conversazione con il risultato dello strumento e una risposta diretta. Un'esecuzione con l'SDK 2.5.0 e modello memorizzato nella cache ha richiesto `get_weather`, ma la risposta finale ha dichiarato erroneamente che si era verificato un errore. | La copia di convalida ha richiesto `get_weather`, ma la risposta finale ha dichiarato erroneamente che si era verificato un errore. |
| 12: Interfaccia web | Un'esecuzione FastAPI predefinita ha trasmesso in streaming NDJSON valido e testo dell'autore in Edge, ma non ha raggiunto l'editor entro dieci minuti. | Un'esecuzione web predefinita ha trasmesso in streaming NDJSON valido e testo dell'autore in Edge, ma non ha raggiunto l'editor entro dieci minuti. | Un'esecuzione web predefinita ha trasmesso in streaming NDJSON valido in Edge e ha raggiunto una revisione richiesta dall'editor. La risposta successiva dell'editor non era valida e l'interfaccia ha mostrato un errore; tutti i badge sono comunque rimasti `done`. Il completamento corretto non è stato verificato. |

La parte 13 e i restanti contenuti del workshop non modificati non rientravano in questa revisione mirata. Lo stato «non eseguito» non equivale a un risultato positivo.

### Ulteriori verifiche con il modello predefinito

Queste verifiche sono state eseguite su Windows x64 con i download dei modelli e dei provider di esecuzione abilitati. Non dimostrano risultati su altre piattaforme o hardware.

| Area | Risultato osservato |
|---|---|
| Chat e RAG in Python | Gli esempi documentati di `phi-3.5-mini` chat e RAG hanno prodotto risposte. L'output della chat reindirizzato non è stato inizialmente elaborato correttamente a causa della codifica della console Windows; l'impostazione di `PYTHONUTF8=1` ha consentito alla chat di terminare. La qualità della risposta RAG non è stata valutata sistematicamente. |
| Chiamata di strumenti in Python | L'esempio predefinito `qwen2.5-0.5b` ha richiesto lo strumento meteo, ma ha fornito una risposta finale errata. Una copia locale della sessione, modificando solo il prompt, ha richiesto lo strumento per la popolazione e ha restituito 8,8 milioni. L'output reindirizzato ha richiesto UTF-8. |
| Chiamata di strumenti in Python / Qwen3 | Copie in memoria che utilizzano `qwen3-0.6b` hanno richiesto gli strumenti meteo e per la popolazione per i rispettivi prompt. Entrambe hanno inizialmente restituito risposte finali vuote. Una successiva esecuzione sul meteo con l'esempio aggiornato ha mostrato il risultato dello strumento e si è conclusa con un errore esplicito di risposta vuota. |
| Chiamate agli strumenti Python / Phi-4-mini | Una copia in memoria che utilizza `phi-4-mini` ha scaricato e caricato il modello, ma ha restituito come risposta diretta una richiesta di funzione JSON testuale anziché una chiamata strutturata allo strumento. Lo strumento non è stato eseguito. |
| Agente Python e FastAPI | I primi avvii con le impostazioni predefinite non sono riusciti dopo errori di trasporto del catalogo e hanno segnalato che il modello selezionato non era stato trovato. Ciò non dimostra che gli alias non esistano. Un successivo tentativo FastAPI ha caricato il modello predefinito e ha servito l'interfaccia condivisa in Edge senza interfaccia grafica. La richiesta dell'articolo ha restituito HTTP 200 e 789 record NDJSON validi, incluso il testo dello scrittore trasmesso in streaming; i badge di ricercatore e marketing hanno raggiunto `done`, mentre quello dello scrittore è rimasto `running` e quello dell'editor `waiting`. La richiesta non è stata completata entro dieci minuti, quindi il ciclo di feedback del valutatore non è stato verificato. |
| Whisper Python | La prima esecuzione predefinita `whisper-medium` non è riuscita dopo errori di trasporto del catalogo. Un successivo tentativo protetto ha scaricato il modello, restituito testo per tutti e sei i file WAV e terminato correttamente; il file più lungo è stato suddiviso in nove segmenti, ma l'output ometteva passaggi sostanziali. La precisione della trascrizione completa non è stata valutata. |
| Valutazione Python | Dopo aver interrotto un'esecuzione iniziale per pressione sulla memoria, un'esecuzione protetta del modello predefinito `phi-3.5-mini` CPU ha completato entrambe le schede di valutazione da cinque casi. Il punteggio combinato di base era 0,95 e quello specializzato 0,97; il giudice basato sul modello ha assegnato 5/su 5 a tutte e dieci le risposte. Questi punteggi automatici non dimostrano la qualità delle risposte. |
| Chat JavaScript | Il modello predefinito `phi-3.5-mini` è stato scaricato e caricato, ma la generazione nativa non è riuscita ad allocare una cache key-value per il contesto del modello da 131.072 token. Un nuovo tentativo con un limite di output inferiore ha prodotto una risposta, ma è stato interrotto prima di confermarne la terminazione, quando i controlli simultanei hanno quasi esaurito la memoria disponibile. Un ulteriore tentativo protetto è stato interrotto quando la memoria libera è scesa sotto la soglia di sicurezza. Non è stato verificato che il limite risolva il problema. |
| Valutazione JavaScript | Il modello predefinito `phi-3.5-mini` ha completato entrambe le schede di valutazione da cinque casi. Il punteggio combinato di base era 0,95 e quello specializzato 0,97; il giudice basato sul modello ha assegnato 5/su 5 a tutte e dieci le risposte. Questi punteggi automatici non dimostrano la qualità delle risposte. |
| Chiamate agli strumenti JavaScript | L'esempio predefinito `qwen2.5-0.5b` ha richiesto lo strumento meteo e ne ha mostrato il risultato simulato, ma la risposta finale ha dichiarato erroneamente che si era verificato un errore. |
| Chiamate agli strumenti JavaScript / Qwen3 | Una copia isolata che modificava solo l'alias in `qwen3-0.6b` ha richiesto lo strumento meteo e ne ha mostrato il risultato, quindi è terminata con il nuovo errore esplicito di risposta vuota. |
| Chiamate agli strumenti JavaScript / Phi-4-mini | Una copia isolata che modificava solo l'alias in `phi-4-mini` è stata interrotta dopo che il download del modello non si era completato entro otto minuti. Le chiamate agli strumenti non sono state testate. |
| Whisper JavaScript | L'esempio predefinito utilizzava `openai-whisper-medium-generic-cpu:4`, ha restituito testo per tutti e sei i file WAV e si è concluso correttamente. La registrazione più lunga è stata suddivisa in nove segmenti; l'output conteneva omissioni e la precisione della trascrizione completa non è stata valutata. |
| Web JavaScript | Il backend predefinito inizialmente non è riuscito dopo errori di trasporto del catalogo; un nuovo tentativo ha caricato il modello CPU predefinito e servito l'interfaccia condivisa in Edge senza interfaccia grafica. La richiesta dell'articolo ha restituito HTTP 200 e 724 record NDJSON validi, incluso il testo dello scrittore trasmesso in streaming; i badge di ricercatore e marketing hanno raggiunto `done`, mentre quello dello scrittore è rimasto `running` e quello dell'editor `waiting`. La richiesta non è stata completata entro dieci minuti, quindi il ciclo di feedback del valutatore non è stato verificato. |
| C# chat, RAG e agenti | La configurazione iniziale della chat non è riuscita quando l'SDK ha selezionato un modello TensorRT RTX dopo un errore di download del provider CUDA. Dopo aver configurato correttamente il provider, i comandi `chat`, `rag`, `agent` e `multi` non modificati sono stati completati con `phi-3.5-mini-instruct-trtrtx-gpu:2`. La qualità dell'output non è stata valutata sistematicamente. |
| C# web | Un'esecuzione iniziale ha selezionato una variante TensorRT RTX dopo un errore di download del provider CUDA; il caricamento del modello non è riuscito perché mancava la libreria CUDA. Un tentativo successivo ha completato la configurazione del provider e servito l'interfaccia in Edge senza interfaccia grafica. La richiesta dell'articolo ha restituito HTTP 200 e 3.016 record NDJSON validi. L'editor ha richiesto una revisione, che ha riavviato la ricerca e la scrittura, ma la risposta successiva dell'editor non era valida e l'interfaccia ha mostrato un errore, mentre tutti e quattro i badge sono rimasti `done`. |
| C# chiamate agli strumenti | In un'esecuzione successiva, la configurazione del provider di esecuzione è stata segnalata come riuscita e il modello predefinito `qwen2.5-0.5b` è stato scaricato, ma la variante OpenVINO NPU selezionata non è riuscita a caricarsi perché una funzione sperimentale di ONNX Runtime non era disponibile. Non si è arrivati alla chiamata dello strumento né alla risposta finale. |
| C# valutazione | Dopo che la configurazione del provider di esecuzione è stata segnalata come riuscita, il modello predefinito `phi-3.5-mini-instruct-trtrtx-gpu:2` ha completato entrambe le schede di valutazione da cinque casi. Il punteggio combinato di base era 0,93 e quello specializzato 0,94; il giudice basato sul modello ha assegnato 5/su 5 a tutte e dieci le risposte. Questi punteggi automatici non dimostrano la qualità delle risposte. |
| C# Whisper | Il download del modello predefinito `whisper-medium` e il `openai-whisper-medium-cuda-gpu:3` caricamento sono riusciti dopo la configurazione del provider. La trascrizione è fallita sul primo file WAV: il runtime ha segnalato `nvrtc64_120_0.dll` mancante e un errore del grafo Flash Attention di cuDNN. |
| Generatore Part 10 | `onnxruntime-genai` 0.20.0 è stato installato, ma la guida del generatore non è riuscita perché mancava `onnx_ir` . L'installazione dei prerequisiti del generatore dalla sorgente dei pacchetti configurata ha incontrato timeout TLS e una discrepanza nell'integrità di un pacchetto. Un tentativo successivo è fallito di nuovo al controllo d'integrità, che non è stato aggirato. La configurazione del modello Hugging Face era raggiungibile, ma non sono stati eseguiti conversione, registrazione della cache né inferenza. |

### Approfondimento sull'audio lungo, Part 9

Le esecuzioni predefinite originali in Python e JavaScript omettevano entrambe passaggi sostanziali da `zava-full-project-walkthrough.wav` nonostante stampassero la frase finale. Un controllo separato e limitato con Python SDK 2.5.0 ha utilizzato la stessa variante del modello `openai-whisper-medium-generic-cpu:4` e l'opzione inglese sul segmento da 30 a 60 secondi della registrazione. Ha restituito solo `the`. Suddividendo lo stesso intervallo in due richieste da 15 secondi è stata restituita una parte molto più ampia del testo presente nel riferimento del generatore. Questo singolo segmento non ha permesso di stabilire una dimensione affidabile dei segmenti.

Prima di una successiva esecuzione/A/B, il confronto ha definito il **richiamo delle parole in ordine** come la sottosequenza comune più lunga di token di parole alfanumerici ASCII in minuscolo, divisa per il numero di token del testo di riferimento in `samples/audio/generate_samples.py`. Questo ignora maiuscole/minuscole e punteggiatura, ma non normalizza i numeri pronunciati né i nomi dei prodotti; misura la sovrapposizione delle parole, non il significato o l'accuratezza fattuale. Per modificare la durata a 15 secondi era necessario un miglioramento di almeno 0,05 nella media non ponderata dei sei file per ogni percorso completato, senza che alcun file diminuisse di oltre 0,02. Sono verifiche pratiche, non garanzie statistiche.

Copie locali della sessione degli esempi Python, JavaScript e C# hanno elaborato i sei file WAV inclusi nel repository su Windows x64 con SDK 2.5.0, lingua inglese e `openai-whisper-medium-generic-cpu:4`, una volta con segmenti da 30 secondi e una volta con segmenti da 15 secondi. Le copie utilizzavano una cache del modello locale alla sessione; C# ha selezionato esplicitamente la variante CPU e saltato i download dei provider. L'elaborazione in batch a 15 secondi ha raggiunto l'ultimo file prima che il limite di cinque minuti la interrompesse; quel file è stato completato separatamente in una nuova sessione con lo stesso modello e la stessa durata dei segmenti. I punteggi di richiamo arrotondati erano identici nei tre percorsi:

| Registrazione | 30 secondi | 15 secondi |
|---|---:|---:|
| Richiesta di un cliente | 1.000 | 1.000 |
| Presentazione completa del progetto | 0.717 | 0.752 |
| Recensione del prodotto | 0.926 | 0.543 |
| Pianificazione del progetto | 0.876 | 0.570 |
| Chiamata all'assistenza | 0.988 | 0.988 |
| Configurazione del workshop | 0.940 | 0.933 |
| **Media non ponderata** | **0.908** | **0.798** |

I segmenti più brevi hanno migliorato il punteggio del file lungo, ma lo hanno ridotto notevolmente per altri due; la verifica prestabilita non è quindi stata superata e gli esempi mantengono segmenti da 30 secondi. Si tratta di singole esecuzioni per impostazione su una sola variante CPU, con il file finale C# eseguito separatamente; non dimostrano una parità generale, l'accuratezza o la causa delle omissioni. Esaminare le trascrizioni complete confrontandole con le registrazioni.

### Confronto ripetuto, Part 8

Un'ulteriore valutazione sequenziale con il modello predefinito non modificato è stata eseguita per ciascun percorso sulla stessa macchina Windows x64, con lo stesso set di dati, le stesse varianti di prompt, le stesse versioni SDK e le stesse varianti del modello delle esecuzioni completate sopra. Python e JavaScript hanno utilizzato `Phi-3.5-mini-instruct-generic-cpu:2`; C# ha utilizzato `phi-3.5-mini-instruct-trtrtx-gpu:2`. Tutte e tre le ripetizioni sono state completate.

Prima delle ripetizioni, questo controllo ha definito tolleranze pratiche di screening sui punteggi visualizzati e arrotondati: differenza assoluta massima di 0,05 per i punteggi combinati, 0,10 per ciascun punteggio delle regole e un punto per ciascun punteggio del giudice da 1 a 5. La soglia combinata è una verifica di cinque punti percentuali; la soglia delle regole ammette una piccola variazione nella copertura discreta delle parole chiave e quella del giudice consente un passo ordinale. Sono scelte di confronto, non limiti stabiliti statisticamente né garanzie di qualità.

| Percorso | Combinato di base: prima esecuzione → ripetizione | Combinato specializzato: prima esecuzione → ripetizione | Confronto per caso |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Tutti e dieci i punteggi delle regole, i punteggi del giudice, le frazioni di parole chiave e i controlli della lunghezza/e dei termini vietati sono rimasti invariati. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Tutti e dieci i punteggi delle regole, i punteggi del giudice, le frazioni di parole chiave e i controlli della lunghezza/e dei termini vietati sono rimasti invariati. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Sette dei dieci punteggi delle regole sono cambiati; tre hanno superato la tolleranza di 0,10 per caso. Tutti e dieci i punteggi del giudice sono rimasti a 5/su 5 e i controlli della lunghezza sono rimasti invariati. Un controllo dei termini vietati è cambiato da non superato a superato. |

Per C#, i punteggi delle regole modificati erano: casi di base 2: 0,87 → 1,00, 3: 0,93 → 0,87 e 4: 0,87 → 1,00; casi specializzati 1: 1,00 → 0,93, 2: 1,00 → 0,93, 3: 0,87 → 0,93 e 4: 0,67 → 0,93. La variazione del controllo dei termini vietati si è verificata nel caso specializzato 4. Tutte le variazioni del punteggio combinato rientravano nella soglia di 0,05; la variazione per caso di C# ha superato la soglia prevista per il punteggio delle regole, nonostante il risultato aggregato. Gli esempi non definiscono una soglia generale di superamento per singolo caso.

Sono osservazioni basate su due esecuzioni per percorso, non prove di riproducibilità generale o di accuratezza fattuale. Punteggi visualizzati identici non dimostrano che le risposte del modello siano identiche.

## Controlli e limitazioni

| Controllo | Risultato |
|---|---|
| `python -m unittest discover -s python/tests -v` | Sono stati superati quindici test Python mirati, tra cui quelli sull'output dei risultati degli strumenti e sulla gestione delle risposte vuote, sulla gestione degli errori del generatore audio, sull'analisi del giudice, sulla suddivisione dei WAV lunghi in segmenti, sulla pulizia dello stream dello scrittore e sull'inquadramento delle revisioni dell'orchestratore. |
| Controlli di regressione dell'editor Capstone | Due test Python, due test JavaScript e un harness C# coprono le decisioni dell'editor accettate, revisionate e malformate. I test Python e JavaScript coprono anche gli eventi di errore nei percorsi iniziali e di revisione. Entrambi i progetti capstone C# sono stati compilati trattando gli avvisi come errori. |
| Controlli di regressione per la suddivisione dei WAV | Sono stati superati nove test configurati per più percorsi, tra cui quelli sulle intestazioni dei sei file WAV inclusi nel repository, sui segmenti canonici e con padding, sulla conservazione dei dati PCM byte per byte e sul rifiuto degli input malformati in JavaScript e C#. L'esecuzione solo JavaScript ha superato quattro test e saltato cinque casi multipercorso quando gli harness non erano configurati. |
| Compilazione Python | Tutti i 20 file Python del sorgente inglese tracciati sono stati compilati utilizzando percorsi di output isolati e brevi. |
| Controllo rapido del web Python | Con agenti simulati, un client di test FastAPI ha restituito i file dell'interfaccia condivisa corrispondenti e 30 record NDJSON validi per una richiesta di articolo con due revisioni. Non sono stati coinvolti un modello attivo né un browser. |
| `node --test` nei test delle chiamate agli strumenti e della valutazione | Sono stati superati cinque test con un'installazione isolata di SDK 2.5.0, compreso il test di regressione aggiunto per le risposte vuote; le risposte API erano simulate. |
| Controlli delle dipendenze JavaScript | Installazioni temporanee di entrambi i manifest JavaScript hanno risolto SDK 2.5.0 e i vincoli delle dipendenze dichiarate. Le verifiche degli avvisi su entrambi i grafi delle dipendenze risolti non hanno segnalato problemi; non è nota la completezza delle fonti degli avvisi. Non sono stati generati file lock del repository. |
| `node --check` | Tutti i 18 file JavaScript hanno superato i controlli di sintassi. Dopo aver ripristinato il payload nativo corrispondente nell'area temporanea, una verifica isolata dell'SDK e alcune esecuzioni con modelli memorizzati nella cache sono state avviate correttamente. |
| Controllo rapido del web JavaScript | Una copia isolata è stata avviata con `node --no-warnings server.mjs` e un modello memorizzato nella cache. Una richiesta `POST /api/article` limitata ha restituito 200 con eventi di pipeline e di scrittura parziale. Dopo la correzione del percorso, `GET /` e `GET /app.js` hanno restituito 200 e corrispondevano ai file dell'interfaccia condivisa; la richiesta POST non è stata ripetuta. |
| `dotnet build -warnaserror` | Entrambi i progetti capstone sono stati ripristinati e compilati dopo un aggiornamento delle dipendenze di compilazione. Il progetto principale è stato ripristinato e compilato con Agent Framework 1.28.0 e OpenAI 2.15.0. Era stata selezionata la versione 1.29.0 come ultima versione stabile, ma non era disponibile dalla sorgente configurata (`NU1102`); il comportamento in fase di esecuzione non è stato verificato. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Il comando non ha segnalato pacchetti vulnerabili in base alle fonti attuali. Questo non dimostra che le fonti contengano un database completo degli avvisi. |
| Build di compatibilità del progetto principale | Una copia del progetto locale alla sessione è stata compilata con il catalogo della Parte 2, gli snippet di conversazione della Parte 5 e gli snippet dei titoli della Parte 6, usando Agent Framework 1.28.0. Un harness separato ha superato 12 casi del parser di valutazione su questa copia. |
| C# controllo no-RID | Su Windows x64, una copia del progetto locale alla sessione, con la proprietà `RuntimeIdentifier` rimossa, è stata compilata trattando gli avvisi come errori. Ha quindi eseguito una chat con il modello memorizzato nella cache usando SDK 2.5.0; ARM64 e macOS restano non verificati. |
| Ruff | Gli esempi Python, i test, il generatore audio e l'API del progetto finale hanno superato `ruff check` la verifica dopo la risoluzione di nove problemi. |
| Documentazione | Una verifica dei link locali in Markdown e HTML, dei riferimenti alle immagini e delle ancore locali non ha rilevato errori tra i 136 riferimenti. Dopo la correzione del link alla piattaforma, 58 URL pubblici e le relative ancore hanno risposto correttamente. Sono stati esclusi nove esempi locali, tre identificatori di namespace XML e un URL di un servizio di pacchetti. La verifica non copre tutti i formati di link Markdown né esegue ogni snippet. |
| Risorse immagine e audio | Tutte le 18 immagini tracciate sono state analizzate come SVG oppure hanno superato i controlli CRC PNG e dei flussi immagine. Tutti e sei i file WAV tracciati avevano intestazioni leggibili. Un'esecuzione temporanea su Windows ha generato sei file WAV con pyttsx3 2.99; lo script aggiornato ha generato e verificato separatamente un breve file WAV e lo ha correttamente ignorato alla seconda esecuzione. |
| Mermaid CLI | Un'installazione temporanea del manifest radice con gli script disabilitati ha eseguito il rendering di un piccolo diagramma di prova in SVG usando un browser Edge locale già presente. Il repository non contiene file `.mmd` sorgente tracciati. |
| Risorse generate | Nei commit di aggiornamento non sono stati inclusi file tradotti, risorse dei modelli o audio generato. |
| Script di convalida NPU | `tests/validate-npu-workaround.tests.ps1` ha superato i casi simulati di esito positivo e negativo in Windows PowerShell e PowerShell 7. Su Windows x64, il controllo preliminare reale si è interrotto a `NU1102` prima di eseguire gli esempi; l'esecuzione su NPU non è stata verificata. |

La prima richiesta Whisper Python senza suddivisione in blocchi ha troncato una registrazione di 34,9 secondi. Con la suddivisione in blocchi, una registrazione di 251,8 secondi è arrivata alla frase finale. Tutte e tre le tracce hanno restituito testo per tutte e sei le registrazioni incluse usando copie di convalida con solo `whisper-tiny` la cache. Questo dimostra una copertura migliorata, non una verifica completa della qualità della trascrizione o della parità tra linguaggi. JavaScript e C# ora individuano i chunk di formato e dati RIFF; Python usa il parser standard `wave` .

Per i controlli sui sei file, i comandi erano `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` e `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Le copie usavano la directory WAV inclusa e un modello CPU memorizzato nella cache, rifiutando i download dei modelli; non è stata verificata la configurazione `whisper-medium` predefinita. L'esecuzione completa dell'individuazione dei test JavaScript è stata bloccata dalla mancanza delle dipendenze del checkout in altri due test; i test mirati per WAV e editor sono stati superati.

Gli esempi di valutazione ora accettano un punteggio JSON semplice o un punteggio chiaramente identificabile in testo non JSON e segnalano quando manca il ragionamento. Le altre risposte non valide del valutatore interrompono l'esecuzione invece di generare un punteggio predefinito. I laboratori esaminati seguono la struttura esistente del workshop e aggiungono spiegazioni e avvertenze mirate, ma non soddisfano in modo uniforme l'intera checklist per la scrittura destinata ai principianti, che comprende esempi di codice progressivi e introduzioni alle sezioni. Prima di dichiarare la piena conformità stilistica è necessaria un'ulteriore revisione didattica.

## Stato di issue e pull request

La query in sola lettura del 2026-12-13 ha restituito tre issue aperte, nessuna pull request aperta e nessuna issue chiusa nei 90 giorni precedenti. Nessuna delle tre issue aperte aveva etichette o assegnatari; #la 7 non registrava attività da oltre 60 giorni. Le raccomandazioni riportate di seguito non comportano azioni su GitHub.

| Issue | Parte / linguaggio | Categoria | Gravità | Stato | Duplicato / upstream | Azione consigliata |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | SDK Python | SDK/Modifica API | Alta | Confermato rispetto a `origin/main`: la dipendenza 0.x e gli import segnalati sono ancora presenti. Il ramo di aggiornamento migra gli esempi. | — | Esaminare la migrazione prima di decidere se chiudere l'issue. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Installazione / Windows ARM64 | Hardware / programma di installazione | Alta | Il problema di installazione originale non è stato riprodotto su ARM64. Una richiesta HEAD all'asset di rilascio segnalato ha restituito HTTP 200. | Correlata a #30; l'equivalenza sottostante non è confermata. | Richiedere un nuovo risultato di installazione su ARM64 prima di decidere come procedere. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Installazione / Windows x64 | Programma di installazione | Alta | Lo screenshot originale mostra un 404. Una richiesta HEAD all'asset di rilascio segnalato ha restituito HTTP 200; non è stata tentata una nuova installazione. | Correlata a #29; l'architettura è diversa. | Richiedere un nuovo risultato di installazione su x64 prima di decidere come procedere. |

| PR | Titolo | Tipo | CI | Conflitti | Rischio | Azione consigliata |
|---|---|---|---|---|---|---|
| — | Non sono state restituite pull request aperte | — | — | — | — | Nessuna azione. |

Non sono state apportate modifiche a etichette, commenti, chiusure o merge. Gli stati delle issue sopra riportati sono un'istantanea, non una riproduzione esaustiva.

## Risultati relativi ai contenuti e alla convalida

| ID | Area | Risultato | Categoria | Gravità | Decisione / evidenza | Issue collegata |
|---|---|---|---|---|---|---|
| C1 | Parte 8 / tutte le tracce | L'output del valutatore poteva causare un arresto anomalo di Python o generare silenziosamente un punteggio predefinito. | Esempio non funzionante | Media | Analisi corretta e aggiunta di test mirati per Python e JavaScript. Le esecuzioni con il modello predefinito e una ripetizione hanno completato entrambe le schede di valutazione in tutte e tre le tracce; le precedenti esecuzioni con un modello piccolo si interrompevano in presenza di output non valido del valutatore. C# ha mostrato variazioni tra i casi nella ripetizione; la riproducibilità più ampia resta non verificata. | — |
| C2 | Parte 10 | Il repository delle ricette Olive collegato ha restituito HTTP 404. | Link non funzionante | Bassa | Il link è stato sostituito con documentazione Olive raggiungibile; la guida Microsoft Learn attuale rimanda ancora al repository non disponibile. Una segnalazione upstream è possibile, ma non è stata inviata. | — |
| C3 | Script di convalida NPU | Lo script usava un percorso hardcoded per il checkout locale e verificava asserzioni relative a dispositivo, versione ed esecuzione storici. | Script | Media | Percorsi e report sono stati corretti, è stato aggiunto un controllo preliminare di build e gli indicatori nei log sono stati contrassegnati come inconcludenti. L'esecuzione effettiva su NPU resta bloccata. | — |
| C4 | C# / progetto principale | Agent Framework 1.29.0 non era disponibile dall'origine dei pacchetti configurata. | Disponibilità delle dipendenze | Alta | È stata scelta la versione stabile 1.28.0; il progetto effettivo ha ripristinato le dipendenze e compilato, e una copia con modello memorizzato nella cache ha esercitato le chiamate Agent Framework complete e in streaming. Le versioni successive e le esecuzioni con il modello predefinito restano non verificate. | — |
| C5 | JavaScript / tutti gli esempi e il progetto finale | Le installazioni dell'SDK con gli script disabilitati non includevano tutti i payload del runtime nativo. | Ambiente / Installazione dell'SDK | Alta | I payload nativi corrispondenti sono stati ripristinati separatamente in un ambiente temporaneo; l'avvio dell'SDK 2.5.0 e le esecuzioni selezionate con i modelli memorizzati nella cache sono riusciti. L'installazione predefinita e gli esempi restanti restano non verificati. | — |
| C6 | Installazione / Windows | Sono stati segnalati errori 404 del programma di installazione per ARM64 e x64. | Installazione del / runtime del modello | Alta | Entrambi gli URL storici degli asset hanno restituito HTTP 200 alle richieste HEAD; l'installazione del pacchetto e l'esecuzione su ARM64 non sono state verificate di nuovo. | #29, #30 |
| C7 | Parte 12 / JavaScript | Il server web risolveva l'interfaccia utente condivisa in un percorso sotto `src` anziché nella radice del progetto finale, perciò le richieste statiche restituivano 404. | App non funzionante | Media | Il percorso relativo dell'interfaccia utente è stato corretto; un server isolato ha restituito i file HTML e JavaScript corrispondenti. | — |
| C8 | Parte 9 / generatore audio | Lo script segnalava il completamento corretto anche quando un file WAV era mancante o vuoto. | Script non funzionante | Media | Ora viene generato un errore se l'output è mancante o vuoto, il motore viene arrestato in caso di errore e sono stati aggiunti test mirati. | — |
| C9 | Parte 9 / JavaScript | Una trascrizione breve restituiva testo leggibile ma non riportava la durata audio con SDK 1.2.4 e 2.5.0. | SDK / Comportamento dell'API | Bassa | Confrontare i metadati di durata con il contratto dell'SDK attuale prima di valutare una segnalazione upstream. | — |
| C10 | Parti 7 e 12 / Python | Le notifiche di revisione erano tuple e gli array di valutazione finali erano privi di terminatori di riga, interrompendo l'inquadramento NDJSON; inoltre, gli eventi di completamento dell'ultima revisione venivano omessi. | App non funzionante | Media | L'inquadramento e gli eventi di stato finali sono stati corretti; test mirati coprono l'accettazione, due revisioni e la risposta HTTP simulata. Un'esecuzione dal vivo ha trasmesso NDJSON valido, ma non ha raggiunto l'editor entro dieci minuti. | — |
| C11 | Parti 7 e 12 / tutte le tracce | L'output non valido dell'editor veniva trattato come accettazione, consentendo di mostrare come approvato un articolo non revisionato. | App non funzionante | Alta | Rifiutare decisioni non valide o non riconosciute in Python, JavaScript e in entrambe le applicazioni C# ; i backend web generano un errore. Test offline mirati coprono ogni traccia. | — |
| C12 | Parte 9 / JavaScript e C# | I sistemi di suddivisione in blocchi presumevano un'intestazione WAV di 44 byte, ma in tutte e sei le registrazioni incluse i dati audio iniziano al byte 46. | Esempio non funzionante | Media | Analizzare i chunk RIFF e preservare i frame PCM; i test tra le tracce confrontano i dati dei chunk byte per byte e le copie di convalida con modelli memorizzati nella cache hanno trascritto tutti e sei i file. | — |
| C13 | Chat JavaScript nativa | La `phi-3.5-mini` generazione predefinita non è riuscita ad allocare la cache del contesto su Windows x64. | SDK / comportamento del modello | Alta | Sono state aggiunte indicazioni per la risoluzione dei problemi; un limite di output più basso non ha dimostrato che un'esecuzione predefinita sicura potesse concludersi correttamente. Riprodurre e indagare l'allocazione del contesto prima di inviare una segnalazione upstream. | — |
| C14 | C# / provider di esecuzione | La selezione del provider e del modello ha causato errori di inferenza. | SDK / selezione del provider | Alta | La chat predefinita e l'avvio web non sono inizialmente riusciti dopo il fallimento della configurazione del provider CUDA e la selezione di un modello TensorRT RTX; una successiva esecuzione di valutazione è riuscita dopo la configurazione del provider. La variante NPU con OpenVINO per le chiamate agli strumenti è fallita a causa di una funzione del runtime sperimentale non disponibile. Whisper CUDA predefinito è fallito durante l'inferenza con NVRTC mancante e un errore cuDNN. Il download isolato della variante CPU è fallito in tutte e otto le aree candidate, quindi non è stato aggiunto alcun fallback. | — |
| C15 | Parte 11 / tutte le tracce | Il laboratorio chiedeva agli studenti di confrontare la risposta con i risultati degli strumenti, ma gli esempi non mostravano i risultati restituiti. | Output di esempio | Media | Stampare il risultato di ogni strumento simulato prima della risposta finale in tutte e tre le tracce. I test di regressione dell'output Python e JavaScript sono stati superati, l'esecuzione Python predefinita ha mostrato il risultato e C# ha superato una build rigorosa; l'output dal vivo di C# resta non verificato. | — |
| C16 | Parte 11 / tutte le tracce | Un modello può restituire un testo di risposta vuoto dopo una chiamata a uno strumento, mentre gli esempi segnalavano il successo del processo o non mostravano alcuna risposta utile. | Gestione degli errori negli esempi | Media | Segnalare come errori le risposte dirette vuote o quelle vuote dopo l'uso di uno strumento. Test mirati Python e JavaScript coprono entrambi i percorsi e i controlli dal vivo con Qwen3 hanno verificato l'errore successivo alla chiamata allo strumento in entrambe le tracce. C# ha superato una build rigorosa, ma il percorso della risposta dal vivo resta non verificato. | — |
| C17 | Parte 12 / interfaccia utente condivisa | Dopo un errore dell'editor durante una revisione C# , l'interfaccia mostrava l'errore, ma tutti e quattro gli indicatori degli agenti continuavano a mostrare `done`. | Segnalazione dello stato | Media | Sono stati aggiunti eventi di avvio del ricercatore alla revisione in tutte le tracce ed eventi di avvio dell'editor nei flussi di revisione C# e JavaScript. Un flusso JavaScript deterministico di revisione seguita da errore, eseguito in Edge, ha mostrato l'errore e lasciato l'indicatore dell'editor nello stato `running`, non `error`. Restano da implementare la gestione dello stato di errore nell'interfaccia utente condivisa e una regressione del browser superata. | — |
| C18 | Parte 9 / audio lungo | Le trascrizioni predefinite di Python e JavaScript omettevano passaggi sostanziali, pur arrivando alla frase finale. | Comportamento del modello / dell'SDK | Alta | Un confronto CPU su sei file e tre tracce ha rilevato che i blocchi di 15 secondi miglioravano il punteggio di un file lungo, ma peggioravano sensibilmente quello di altri due. Sono stati mantenuti i blocchi di 30 secondi e aggiunte indicazioni per gli studenti; la causa, una strategia affidabile di suddivisione in blocchi e una parità più ampia restano non verificate. | — |

Le issue note storiche 1–3 e 5 rimandano a segnalazioni upstream chiuse come completate; tali chiusure non dimostrano che l'SDK attuale sia stato convalidato su hardware Snapdragon. Il pacchetto SDK 2.5.0 attuale include `net8.0`, `net9.0` e `netstandard2.0` assembly. Il problema di Whisper in JavaScript resta non verificato e non ha un link confermato a un'issue corrispondente.

## Revisione della sicurezza

Una revisione mirata e riservata ha esaminato l'aggiornamento e i confini pertinenti del repository. Non ha accertato la presenza di un problema sfruttabile specifico dell'aggiornamento. Una scansione con espressioni regolari delle patch dei commit del ramo non ha trovato corrispondenze per i pattern testati relativi a chiavi private, token e stringhe di connessione; i contenuti binari e i formati di segreti non riconosciuti non sono stati coperti. Un precedente controllo della cronologia aveva esaminato 1.654 blob di testo, saltando però 611 blob binari e due blob di oltre 2 MiB. Nessuno dei due controlli sostituisce una scansione completa dedicata dei segreti nella cronologia.

Le query al GitHub Advisory Database hanno coperto 359 versioni distinte dall'ambiente locale di convalida Python e dai grafi delle dipendenze npm e NuGet memorizzati nella cache. I risultati sono conservati in privato per la revisione dei responsabili della manutenzione. Si tratta di istantanee delle versioni risolte, non di una verifica di tutte le versioni consentite dai manifest o di tutte le dipendenze specifiche delle piattaforme. Non è stato possibile accertare le impostazioni di sicurezza del repository.

## Riferimenti

- [Riferimento SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guida alla migrazione dell'SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Guida nativa all'audio di Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Guida alla compilazione di modelli personalizzati di Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Generatore di modelli ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Passaggi successivi consigliati

1. Convalidare il progetto principale C# e i modelli predefiniti, quindi valutare le versioni più recenti di Agent Framework dopo averne consultato le note di rilascio.
2. Eseguire ogni esempio con il modello predefinito e tutti i backend Zava su Windows e macOS, includendo streaming, revisioni, valutazione, trascrizione e qualità dei risultati delle chiamate agli strumenti. Annotare la variante del modello e l'hardware.
3. Convalidare end-to-end il percorso di conversione e registrazione di Qwen3 oppure sostituirlo con una procedura attuale verificata.
4. Ricontrollare i problemi noti storici sull'hardware pertinente. Completare i flussi di lavoro separati relativi a problemi, pull request e sicurezza privata prima di dichiarare convalidato l'intero repository.
5. Aggiungere un flusso di lavoro per le pull request che non richieda modelli, su Windows e macOS, che ripristini le dipendenze, compili e analizzi il codice Python, esegua i test mirati di Python e JavaScript, controlli la sintassi JavaScript e compili tutti e tre i progetti C# progetti. Aggiungere uno smoke test C# smoke test.

## Elenco delle azioni per i manutentori

- **Pull request:** Nello snapshot precedente non risultavano pull request aperte. L'aggiornamento è ora aperto come #31; esaminare le lacune di convalida indicate prima di procedere all'unione.
- **Problemi:** Chiedere agli autori di #29 e #30 di riprovare le rispettive installazioni. Esaminare la migrazione #7 prima di decidere se chiuderla. Non si propone alcuna chiusura o unione senza la conferma di un manutentore.
- **Upstream:** La guida ai modelli personalizzati di Microsoft Learn rimanda a un repository di ricette Olive non disponibile. Segnalare il collegamento documentale al progetto upstream dopo aver verificato il canale appropriato; non è stato aperto alcun problema upstream.
- **Stato della community e sicurezza:** Valutare le indicazioni standard di Microsoft `SECURITY.md` e quelle sul supporto/per i contributi. Le impostazioni di sicurezza del repository non sono state verificate. Un manutentore dovrebbe controllare e, se opportuno, abilitare gli avvisi e gli aggiornamenti di sicurezza di Dependabot, la scansione dei segreti con protezione al push e CodeQL.
- **Segreti:** Non era disponibile una scansione completa della cronologia dei segreti, quindi non è possibile trarre conclusioni sulla loro rotazione.
- **Runtime e modelli:** Completare le esecuzioni con i modelli predefiniti, in particolare i casi di allocazione nativa in JavaScript e di selezione del provider C# ; le esecuzioni su macOS e NPU non sono ancora state verificate. Valutare separatamente le versioni più recenti di Agent Framework.

### Bozze di segnalazioni upstream

Queste possibili segnalazioni upstream sono solo bozze. Verificare il repository corretto e riprodurre il comportamento prima di inviarle.

**Allocazione del contesto in JavaScript nativo**

> **Titolo:** Il tentativo di chat nativo predefinito con Phi-3.5 alloca una cache del contesto di grandi dimensioni
>
> Su Windows x64, Foundry Local JavaScript SDK 2.5.0 ha caricato `Phi-3.5-mini-instruct-generic-cpu:2`, ma `ChatSession.processStreamingRequest()` non è riuscito ad allocare una cache key-value per un contesto di 131.072 token. Un limite di output non ha consentito di verificare un'esecuzione completata. Si prega di chiarire come limitare l'allocazione nativa del contesto e se la lunghezza del contesto dichiarata dal modello sia quella prevista.

**Selezione del modello in base al provider# C**

> **Titolo:** Selezionata la variante TensorRT RTX dopo il fallimento della configurazione del provider CUDA
>
> Su Windows x64 con Foundry Local C# SDK 2.5.0, il download del provider CUDA non è riuscito mentre gli altri provider si sono registrati. La ricerca predefinita `phi-3.5-mini` ha selezionato una variante TensorRT RTX, il cui caricamento non è poi riuscito perché `onnxruntime-genai-cuda.dll` non era disponibile. Si prega di chiarire come le applicazioni dovrebbero scegliere una variante utilizzabile dopo una configurazione parziale dei provider.

**Collegamento alla documentazione sui modelli personalizzati**

> **Titolo:** La guida alla compilazione di modelli personalizzati rimanda a ricette Olive non disponibili
>
> La guida alla compilazione di modelli personalizzati di Foundry Local rimanda a un repository di ricette Olive che, al momento della verifica, ha restituito HTTP 404. Si prega di confermare la posizione attuale delle ricette e aggiornare il collegamento. Come alternativa temporanea, il workshop rimanda alla documentazione di Olive.

**Metadati sulla durata dell'audio in JavaScript**

> **Titolo:** Chiarire i metadati sulla durata restituiti dalla trascrizione audio nativa
>
> In una verifica limitata alla cache su Windows x64 con Foundry Local JavaScript SDK 2.5.0 e `whisper-tiny`, un breve file WAV ha restituito il testo della trascrizione senza una durata audio osservabile. Si prega di confermare se siano previsti metadati sulla durata e, in caso affermativo, di documentare come ottenerli. Riprodurre il problema con l'SDK attuale prima di inviare la segnalazione.

**Omissioni negli audio lunghi con Whisper**

> **Titolo:** Whisper medium potrebbe omettere gran parte di una richiesta audio di 30 secondi
>
> Su Windows x64 con Python SDK 2.5.0 e `openai-whisper-medium-generic-cpu:4`, l'intervallo da 30 a 60 secondi del `zava-full-project-walkthrough.wav` del workshop ha restituito soltanto `the` con l'opzione inglese. Due richieste separate di 15 secondi per lo stesso intervallo hanno restituito una quantità di parlato notevolmente maggiore. Anche gli esempi Python e JavaScript non modificati hanno omesso passaggi nei rispettivi risultati completi. Si prega di esaminare la durata prevista delle richieste e se questo comportamento sia specifico della variante del modello o del runtime. Questa è una bozza; non è stato aperto alcun problema upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->