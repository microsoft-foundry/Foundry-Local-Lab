![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 2: approfondimento sull'SDK di Foundry Local

> **Obiettivo:** Usare l'SDK di Foundry Local per individuare e gestire modelli locali e capire quando usare un servizio web locale.

## Panoramica

Nella Parte 1 hai usato l'interfaccia a riga di comando di Foundry Local (CLI) per esplorare i modelli. Ora puoi svolgere le stesse operazioni da un'applicazione usando un kit di sviluppo software (SDK). Considera l'SDK come la parte della tua applicazione che prepara un modello; il codice della chat può quindi usarlo per rispondere alle domande.

Esplorerai il ciclo di vita del modello in Python, JavaScript o C#. Scegli una lingua e svolgi gli esercizi al tuo ritmo. Il [riferimento SDK corrente](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) è la fonte autorevole per l'API completa.

## Obiettivi di apprendimento

Al termine di questo laboratorio saprai:

- Spiegare la differenza tra CLI e SDK.
- Inizializzare un gestore e individuare i modelli nel suo catalogo.
- Descrivere la differenza tra scaricare, caricare e scaricare dalla memoria un modello.
- Spiegare gli alias, le varianti hardware e i provider di esecuzione.
- Scegliere tra inferenza nativa e servizio web locale opzionale.

---

## Prerequisiti

Completa la [Parte 1](part1-getting-started.md). Per gli esempi del workshop, usa Python 3.11–3.14, Node.js 22 o versioni successive oppure .NET 10 SDK. L'intervallo di versioni di Python tiene conto anche della dipendenza Agent Framework usata negli esercizi successivi.

La CLI è utile per esplorare il catalogo, ma l'SDK corrente non richiede la CLI sul dispositivo dell'utente finale di un'applicazione. È necessario l'accesso a Internet per scaricare inizialmente i pacchetti, i modelli e, potenzialmente, i provider di esecuzione.

> **Nota:** Il progetto C# del workshop è destinato a .NET 10, una versione con supporto a lungo termine. Il supporto di .NET 9 è terminato il 10 novembre 2026; consulta il [ciclo di vita di .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Concetto: SDK e CLI

Entrambi gli strumenti gestiscono modelli locali, ma rispondono a esigenze diverse. Usa la CLI in modo interattivo; usa l'SDK quando il programma deve gestire autonomamente i modelli.

| Attività | CLI | SDK |
|------|-----|-----|
| Individuare modelli | `foundry model list` | Esplorare il catalogo del gestore |
| Scaricare un modello | `foundry model download <alias>` | Scaricare tramite un oggetto modello |
| Esaminare il server | `foundry server status` | Avviare il servizio web opzionale e leggere i relativi URL |
| Eseguire l'inferenza | Comandi CLI | Inferenza nativa in-process o endpoint locale compatibile con OpenAI |

Il **piano di controllo** prepara il modello: lo individua, lo scarica, lo carica e lo scarica dalla memoria. Il **piano dati** gestisce l'inferenza: invia un prompt e riceve la risposta generata. L'inferenza nativa non richiede un server HTTP; un SDK di inferenza esterno usa il servizio web locale opzionale.

---

## Esercizi di laboratorio

### Esercizio 1: installare l'SDK

Usa il file delle dipendenze del progetto del workshop, invece di combinare codice di diverse generazioni dell'SDK. Controlla i file nel tuo checkout per verificare le versioni effettivamente installate.

<details>
<summary><h3>🐍 Python</h3></summary>

Dalla radice del repository, crea un ambiente virtuale e attivalo:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Su macOS o Linux, usa:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Il pacchetto corrente è `foundry-local-sdk`, importato come `foundry_local_sdk`. L'importazione e l'inizializzazione del costruttore più datate appartengono all'SDK legacy; consulta la `foundry_local` ; consulta la [guida alla migrazione](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Il file del workshop `package.json` fissa `foundry-local-sdk` la versione 2.5.0. Il codice sorgente JavaScript v2 si trova in [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); la cartella più datata `sdk/js` descrive l'implementazione legacy. Non mescolare esempi di versioni principali diverse del pacchetto.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Per un nuovo progetto, il [riferimento SDK corrente](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) usa `Microsoft.AI.Foundry.Local`. Le impostazioni di progetto specifiche della piattaforma, l'identificatore di runtime e le dipendenze GPU Linux opzionali sono importanti: segui quel riferimento e il [progetto ufficiale del server web](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), invece di copiare un vecchio intervallo di versioni del pacchetto WinML. La [pagina del pacchetto NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) elenca le versioni pubblicate.

> **Nota:** La configurazione di progetto dell'esempio ufficiale potrebbe avere come destinazione .NET 9. Prima di usarlo per un nuovo progetto, controlla la versione di destinazione e adattalo a un framework supportato; verifica il risultato sulla tua piattaforma.

</details>

### Esercizio 2: esplorare il catalogo

Un **catalogo** elenca i modelli disponibili per l'SDK; ciò non significa che ogni modello sia stato scaricato. Inizia con la guida rapida breve per la tua lingua nel [riferimento SDK corrente](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Crea un gestore ed elenca i modelli senza caricarne nessuno.

| Lingua | Inizializzazione e catalogo |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, poi `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, poi `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, poi `FoundryLocalManager.Instance.GetCatalogAsync()` e `ListModelsAsync()` |

L'accesso al singleton di Python fa parte dell'API Python corrente. In JavaScript 2.5.0, usa il gestore restituito da `create()` e rilascialo al termine.

<details>
<summary><h3>🐍 Python</h3></summary>

Salva questo esempio come `inspect_catalog.py` in `python`, poi esegui `python inspect_catalog.py` da quella directory:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**Risultato previsto:** Vengono visualizzati il numero e fino a dieci alias. Questo elenco non scarica alcun modello. Il gestore viene chiuso anche se l'elenco non riesce.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Prova questo esempio JavaScript 2.5.0 completo dopo aver installato le dipendenze del workshop. Salvalo come `inspect-catalog.mjs` in `javascript`, poi esegui `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**Risultato previsto:** Vedrai il numero di alias, l'ID selezionato e gli ID e i metadati disponibili per le varianti di quell'alias. Il numero e i campi variano in base al dispositivo e al catalogo. Se l'alias non è presente, scegline uno da `foundry model list`. L'esame del catalogo non scarica il modello. Questo esempio segue l' [API dei modelli JavaScript con versione](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) e i [tipi di metadati](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

In [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), inserisci quanto segue subito dopo `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Esegui `dotnet run chat` da `csharp`. **Risultato previsto:** Il numero e fino a dieci alias vengono visualizzati prima che l'esempio continui a scaricare e caricare il modello scelto. Questo frammento va aggiunto al metodo esistente, non è un programma autonomo.

</details>

Per esaminare i metadati tra le diverse versioni, usa `foundry model info phi-3.5-mini` e `foundry model list --variants` senza dipendere dai campi della vecchia `FoundryModelInfo` API.

### Esercizio 3: scaricare, caricare e scaricare dalla memoria

Ora segui il percorso del modello. Una **cache** è uno spazio di archiviazione su disco; il caricamento trasferisce il modello selezionato nel runtime per l'inferenza. Scaricarlo dalla memoria la libera, ma non elimina il download memorizzato nella cache.

1. Scegli un alias da `foundry model list` o dal catalogo dell'SDK. Un **alias** è un nome breve come `phi-4-mini`, `phi-3.5-mini`, oppure `qwen2.5-0.5b`.
2. Ottieni l'oggetto modello con `manager.catalog.get_model(alias)` in Python, `await manager.catalog.getModel(alias)` in JavaScript o `await catalog.GetModelAsync(alias)` in C#.
3. Verifica che la ricerca sia riuscita. Scarica il modello se necessario, quindi caricalo. Dopo averlo usato, scaricalo dalla memoria e libera le risorse.

Per un esempio completo di chat, consulta l'esempio corrispondente del workshop: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), oppure [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). La Parte 3 ti guiderà nell'esecuzione. Gli esempi Python e JavaScript usano `finally` per la pulizia; l'esempio C# scarica il modello dalla memoria nel normale flusso di esecuzione, quindi aggiungi una pulizia sicura in caso di errore quando lo adatti.

| Passaggio | Python | JavaScript | C# |
|------|--------|------------|----|
| Scarica | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Carica | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Scarica dalla memoria | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Sono operazioni singole sul modello ottenuto nel passaggio 2, non programmi autonomi. La copia scaricata rimane nella cache dopo essere stata scaricata dalla memoria, quindi può essere riutilizzata in un'esecuzione successiva.

Prova prima il ciclo di vita completo con la CLI; sostituisci l'alias se non è disponibile:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Risultato previsto:** Il modello memorizzato nella cache rimane nell'elenco dopo essere stato scaricato dalla memoria. Il primo download potrebbe richiedere tempo. Questi comandi gestiscono il daemon della CLI; le applicazioni SDK gestiscono il proprio runtime in-process e potrebbero avere configurazioni o posizioni della cache diverse. Non dare per scontato che l'elenco dei modelli caricati del daemon corrisponda a quello dell'applicazione SDK. Consulta il [riferimento della CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Per osservare lo stesso ciclo di vita tramite l'SDK, usa l'esempio JavaScript completo dell'Esercizio 5 qui sotto. Prima e dopo l'operazione, verifica i modelli memorizzati nella cache e quelli caricati tramite il proprio gestore.

> **Suggerimento:** Un primo download può richiedere diversi minuti e una notevole quantità di spazio su disco. La disponibilità, le dimensioni dei modelli e l'hardware compatibile possono cambiare, quindi consulta il catalogo aggiornato invece di basarti su un elenco statico. Il [progetto upstream](https://github.com/microsoft/Foundry-Local) descrive famiglie di modelli tra cui GPT-OSS, Qwen, DeepSeek, Mistral e Phi; non tutti i modelli o le varianti sono disponibili su ogni dispositivo.

### Esercizio 4: comprendere varianti e hardware

Una **variante** è un modello preparato per un runtime o un dispositivo specifico. Un **provider di esecuzione** (EP) collega l'inferenza all'hardware, come CPU, GPU o NPU. Un alias consente all'SDK di selezionare una variante disponibile adatta; non garantisce un dispositivo specifico né le prestazioni migliori in ogni configurazione.

Esegui `foundry model list --variants` e `foundry model info <alias>` per esaminare le opzioni disponibili. Per i metadati e i metodi di selezione specifici dell'SDK, consulta il riferimento relativo alla versione installata.

I metadati possono aiutarti a confrontare attività, dimensioni, licenza e varianti disponibili del modello prima di scaricarlo. Verifica questi dettagli nel catalogo aggiornato; un modello adatto alla chat non è necessariamente adatto alla trascrizione vocale o all'uso di strumenti.

L'attuale [guida all'integrazione dell'inferenza](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) include nei suoi esempi la registrazione dei provider di esecuzione. Il supporto hardware e la configurazione variano in base alla piattaforma e alla versione del pacchetto. Non dare per scontata la necessità di un pacchetto WinML separato o la presenza di uno specifico provider NPU: controlla la configurazione del progetto ufficiale e i provider disponibili sul tuo dispositivo.

### Esercizio 5: inferenza nativa o HTTP locale?

L'inferenza nativa viene eseguita nel processo dell'applicazione. È un buon punto di partenza quando solo quell'applicazione deve usare il modello. La [guida alla chat nativa](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) fornisce esempi completi e aggiornati per ogni linguaggio.

Il servizio web locale espone un endpoint REST compatibile con OpenAI. Usalo quando un SDK OpenAI o un altro client HTTP deve chiamare il modello. Avvia il servizio prima di leggere l'URL assegnato e aggiungi `/v1` per il client OpenAI, come mostrato nella Parte 3. Una porta assegnata dinamicamente evita di presumere che una porta fissa sia libera.

> **Nota:** L'SDK JavaScript 2.5.0 usa `ChatSession` per l'esempio nativo seguente. La vecchia chiamata diretta `ChatClient` è deprecata e ha un formato di risposta diverso. Consulta la [guida alla chat nativa](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Prova insieme lo streaming nativo e l'ispezione del ciclo di vita dell'SDK. Salva questo esempio JavaScript 2.5.0 completo come `native-lifecycle.mjs` in `javascript` ed esegui `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**Risultato previsto:** Il testo arriva in blocchi. Dopo aver scaricato il modello dalla memoria, non risulta più caricato da questo gestore, ma rimane nella cache. Negli elenchi potrebbero comparire anche altri modelli. Questo esempio non avvia il servizio web. Se il tuo dispositivo richiede una configurazione aggiuntiva del provider di esecuzione, consulta la [guida ufficiale all'integrazione](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Risoluzione dei problemi:** La generazione nativa può richiedere una quantità considerevole di memoria per la cache del contesto del modello. Se l'allocazione non riesce, chiudi le altre applicazioni che consumano molta memoria o prova un modello più piccolo, ad esempio `qwen2.5-0.5b`, modificando l'alias. I risultati e i requisiti di memoria variano in base al modello e al dispositivo.

Gli utenti Python e C# possono seguire gli esempi completi nella [guida alla chat nativa](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), quindi confrontare i risultati con il loro esempio HTTP della Parte 3.

### Esercizio 6: controllare le versioni dei modelli e gli aggiornamenti del catalogo

Il catalogo dei modelli disponibili cambia nel tempo. Nell'esercizio sul catalogo JavaScript 2.5.0, aggiungi quanto segue dopo aver ottenuto `model` per confrontare la variante selezionata con la versione corrispondente più recente nel catalogo:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Risultato previsto:** Gli ID possono corrispondere o differire. Questo controllo riguarda i metadati del catalogo dell'SDK; non forza l'aggiornamento del catalogo, il download, il caricamento o l'upgrade di un modello. Prima di scegliere una versione diversa, verifica la variante, le dimensioni, la licenza e la compatibilità hardware. Il metodo è documentato nel [codice sorgente del catalogo versionato](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

I vecchi esempi Python `refresh_catalog()`, `is_model_upgradeable()`, e `upgrade_model()` fanno parte di un'API legacy. Prima di tentare un aggiornamento esplicito del catalogo o un upgrade, consulta il [riferimento aggiornato](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) e la guida alla migrazione della versione installata; questo laboratorio non dichiara l'esistenza di un'operazione pubblica equivalente senza un'API verificata.

### Esercizio 7: confrontare un modello di ragionamento

Prova un secondo alias di modello di chat disponibile sul tuo dispositivo. Se il catalogo offre `phi-4-mini-reasoning` per il tuo hardware, confrontalo con un altro modello di chat disponibile usando la stessa domanda di matematica. La [scheda del modello](https://huggingface.co/microsoft/Phi-4-mini-reasoning) di Microsoft descrive la sua attenzione al ragionamento matematico.

Ad esempio, dopo aver controllato gli alias in `foundry model list`, esegui quanto segue separatamente:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Risultato previsto:** Confronta le risposte con 391 e osserva il tempo di risposta e la lunghezza dell'output. I modelli possono fornire risposte diverse o errate. Un modello di ragionamento può includere marcatori specifici del modello; non presumere che tutti i modelli espongano il ragionamento o usino gli stessi tag. Se l'alias del modello di ragionamento non è disponibile, confronta invece due modelli di chat disponibili.

Se un modello non viene trovato o non si carica, elenca di nuovo il catalogo e prova una variante compatibile. Consulta il [riferimento della CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) e il riferimento dell'SDK per la versione installata prima di modificare le impostazioni hardware.

---

## Punti chiave

| Concetto | Cosa hai imparato |
|---------|------------------|
| Catalogo e cache | I modelli disponibili e quelli scaricati sono elenchi diversi. |
| Ciclo di vita | Individuare → scaricare → caricare → usare → scaricare dalla memoria. |
| Alias | I nomi brevi aiutano a scegliere una variante disponibile adatta all'hardware. |
| Nativo e REST | L'inferenza in-process non richiede un servizio web; i client compatibili con OpenAI usano l'endpoint locale opzionale. |
| Versioni | Le diverse generazioni dell'SDK hanno API differenti; usa esempi corrispondenti al pacchetto installato. |

## Risorse

- [Riferimento aggiornato dell'SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guida alla migrazione dell'SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrazione dell'SDK di inferenza](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Completamenti di chat nativi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Prossimi passi

Continua con [Parte 3: usare l'SDK con OpenAI](part3-sdk-and-apis.md) per connettere un client OpenAI a un modello locale.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->