![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 3: usare l'SDK Foundry Local con OpenAI

> **Obiettivo:** Connettersi a un modello locale e osservare una risposta in streaming.

## Panoramica

Nella Parte 2 hai scoperto come l'SDK Foundry Local prepara un modello. In questo laboratorio gli porrai una domanda tramite una sessione nativa o un client compatibile con OpenAI.

L'SDK gestisce il **piano di controllo**: individuando, scaricando e caricando il modello. Per il **piano dati**, un client OpenAI può inviare una richiesta di chat al servizio Web locale opzionale, mentre una sessione nativa viene eseguita in-process. Scegli Python, JavaScript o C#.

![Architettura dell'SDK](../../../translated_images/it/part3-sdk-architecture.9925e51f20a277e5.webp)

## Obiettivi di apprendimento

Al termine di questo laboratorio sarai in grado di:

- Preparare un modello con l'SDK Foundry Local.
- Descrivere il servizio Web opzionale e il relativo URL locale.
- Inviare una richiesta di completamento chat usando una sessione nativa o un client SDK OpenAI.
- Spiegare in che modo lo streaming differisce dalla ricezione di una risposta completa.
- Confrontare la chat nativa in-process con HTTP compatibile con OpenAI.

---

## Prerequisiti

Completa [la Parte 1](part1-getting-started.md) e [la Parte 2](part2-foundry-local-sdk.md). Installa Python 3.11–3.14, Node.js 22 o versioni successive oppure l'SDK .NET 10 per il percorso scelto. L'intervallo di versioni Python include anche la dipendenza Agent Framework richiesta dai requisiti del workshop.

Il progetto C# è destinato a .NET 10. Consulta il [ciclo di vita di .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

È necessario l'accesso a Internet per scaricare i pacchetti e i modelli al primo utilizzo. La disponibilità dei modelli e il supporto hardware variano; usa `foundry model list` per visualizzare gli alias disponibili per il tuo dispositivo.

---

## Esercizi del laboratorio

### Esercizio 1: configura l'ambiente

Usa il manifesto delle dipendenze incluso nell'esempio scelto. In questo modo l'API installata e l'esempio sono compatibili, senza mescolare versioni diverse dell'SDK.

<details>
<summary><b>🐍 Python</b></summary>

Dalla radice del repository, crea e attiva un ambiente virtuale:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Su macOS o Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Il pacchetto Foundry attuale è `foundry-local-sdk`, importato come `foundry_local_sdk`; `openai` fornisce il client. Le vecchie API `foundry_local` di importazione e `FoundryLocalManager(alias)` bootstrap sono obsolete. Consulta la [guida alla migrazione](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Il progetto installa `foundry-local-sdk` e `openai`. La sua `package.json` determina la versione dell'SDK: controllala prima di usare un esempio di un'altra versione.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Il progetto usa i pacchetti NuGet Foundry Local e OpenAI. Per un nuovo progetto, usa la [configurazione corrente del progetto SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) e le relative indicazioni sui provider di esecuzione specifici della piattaforma. I file di progetto meno recenti che fanno riferimento al pacchetto `0.9.x` WinML sono obsoleti; non combinarne le impostazioni con le istruzioni dell'SDK attuale senza prima eseguire la migrazione.

</details>

### Esercizio 2: esegui un completamento chat in streaming

Apri l'esempio completo per il tuo percorso e segui questi passaggi prima di eseguirlo:

1. **Inizializza il gestore** e recupera dal catalogo un modello tramite il relativo alias.
2. **Scarica e carica il modello** in modo che sia pronto per l'inferenza.
3. **Scegli il percorso della richiesta:** Python e C# usano il servizio Web locale e un client OpenAI. JavaScript crea una `ChatSession`, quindi non avvia il servizio Web.
4. **Invia un completamento chat** usando il modello caricato. Stampa ogni blocco di testo man mano che arriva, quindi esegui la pulizia.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Leggi [`foundry-local.py`](../../../python/foundry-local.py), quindi eseguilo dalla `python` directory:

```bash
python foundry-local.py
```

Cerca `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, e `model.download()` / `model.load()`. Dopo `manager.start_web_service()`, l'esempio costruisce l'URL di base OpenAI a partire da `manager.urls[0]`. La chiave API è un segnaposto per questo endpoint locale.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Leggi [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), quindi eseguilo dalla `javascript` directory:

```bash
node foundry-local.mjs
```

Il gestore è il valore restituito da `FoundryLocalManager.create()`. L'esempio recupera e carica un modello tramite `manager.catalog`, quindi crea un `ChatSession` e un `Request`. Il suo ciclo `for await` stampa gli elementi di testo da `processStreamingRequest()`. La sessione, il modello e il gestore vengono ripuliti in `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Leggi [`BasicChat.cs`](../../../csharp/BasicChat.cs). Il router del repository esegue questo esempio dalla `csharp` directory:

```bash
dotnet run chat
```

Segui `CreateAsync`, la ricerca nel catalogo, il download e il caricamento, quindi la chiamata OpenAI `ChatClient` . Per un altro esempio aggiornato, consulta l'esempio [ufficiale C# del server Web](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Dovresti vedere una risposta a una domanda sul rapporto aureo. La formulazione esatta può variare. Alla prima esecuzione, il download di un modello o dei provider di esecuzione può richiedere tempo; se un alias non è disponibile, scegli un altro modello di chat dal catalogo.

> **Risoluzione dei problemi:** Se il client OpenAI non riesce a connettersi, verifica che il servizio Web sia stato avviato prima di leggere il relativo URL e che il client usi quell'URL con `/v1`. Non sostituirlo con una porta ipotizzata. Per la configurazione attuale e la registrazione dei provider, confronta gli [esempi ufficiali di integrazione](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Su Windows, se l'output Python reindirizzato genera `UnicodeEncodeError`, imposta `$env:PYTHONIOENCODING = "utf-8"` in PowerShell prima di eseguire l'esempio. Le risposte del modello possono contenere caratteri non supportati dalla codifica predefinita del terminale.

### Esercizio 3: sperimenta con i prompt

Una volta avviato l'esempio, modifica un solo elemento alla volta e confronta i risultati:

1. Modifica la domanda dell'utente. Di quali informazioni ha bisogno il modello per rispondere?
2. Aggiungi un messaggio di sistema per descrivere il ruolo dell'assistente, quindi mantieni invariata la domanda dell'utente.
3. Prova un completamento senza streaming: il client restituisce la risposta completa invece di stampare i blocchi man mano che arrivano. Segui la [guida all'integrazione](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) per la tua lingua e la versione dell'SDK installata.
4. Cambia l'alias scegliendo un altro modello di chat disponibile. Confronta il tempo di risposta e la qualità, non soltanto le dimensioni del download.

Un alias è il nome breve usato per cercare nel catalogo; `model.id` identifica la variante selezionata. I client HTTP usano questo ID nelle richieste, mentre la sessione nativa JavaScript viene creata a partire dall'oggetto modello.

### Esercizio 4: prova la chat nativa

Gli esempi Python e C# qui sopra usano un endpoint HTTP locale. L'esempio JavaScript usa la chat nativa, che viene eseguita in-process e non richiede l'avvio di tale endpoint. È utile quando l'applicazione non necessita di un client HTTP esterno.

Le API differiscono a seconda della generazione dell'SDK. Il pacchetto JavaScript 2.5.0 supporta `ChatSession`; il suo metodo diretto `ChatClient` precedente è deprecato. La [guida alla chat nativa](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) illustra le sessioni native. Usa l'esempio completo e le versioni delle dipendenze corrispondenti all'API scelta.

---

## Punti chiave

| Concetto | Cosa hai imparato |
|---------|------------------|
| Piano di controllo | Foundry Local prepara e gestisce il modello. |
| Piano dati | Il client di inferenza invia un prompt e riceve una risposta. |
| Endpoint dinamico | Leggi l'URL del servizio dopo l'avvio e usalo con `/v1`. |
| Streaming | La risposta arriva in blocchi anziché come un unico messaggio completo. |
| Compatibilità | Foundry Local supporta interfacce compatibili con OpenAI; le singole funzionalità e i modelli possono differire. |
| Chat nativa | L'inferenza in-process è un'alternativa a un client HTTP locale. |

## Risorse

- [Riferimento dell'SDK attuale](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guida alla migrazione dell'SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrazione di inferenza compatibile con OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Completamenti chat nativi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Passaggi successivi

Continua con [Parte 4: creare un'applicazione RAG](part4-rag-fundamentals.md) per scoprire come basare le risposte di un modello locale sui tuoi documenti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->