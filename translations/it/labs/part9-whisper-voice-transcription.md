![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 9: trascrizione vocale con Whisper e Foundry Local

> **Obiettivo:** Usa un modello Whisper locale per convertire una registrazione audio in testo, quindi confronta la trascrizione con ciò che è stato detto.

## Panoramica

Nei laboratori precedenti hai inviato testo a un modello di chat. Qui userai invece un modello di conversione del parlato in testo: gli fornisci una registrazione e lui restituisce le parole riconosciute.

Gli esempi Python, JavaScript e C# caricano gli `whisper-medium` esempi tramite Foundry Local e trascrivono i file sul tuo dispositivo. La prima esecuzione potrebbe richiedere una connessione Internet per scaricare le dipendenze dell’SDK e il modello.

---

## Obiettivi di apprendimento

Al termine di questo laboratorio sarai in grado di:

- Spiegare la differenza tra generazione tramite chat e conversione del parlato in testo.
- Preparare un modello audio ed eseguire un esempio di trascrizione nella lingua scelta.
- Confrontare una trascrizione con la registrazione originale e individuare gli errori di riconoscimento.
- Descrivere i diversi approcci all’elaborazione di audio lunghi usati dagli esempi.

---

## Prerequisiti

Completa [Parte 2: approfondimento dell’SDK Foundry Local](part2-foundry-local-sdk.md) e [Parte 3: SDK e API](part3-sdk-and-apis.md). Scegli un percorso per una lingua e assicurati che il dispositivo disponga di spazio su disco sufficiente per il modello.

| Percorso | Runtime | Esempio |
|-------|---------|--------|
| Python | Python 3.11–3.14, in base ai requisiti del workshop | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 o versione successiva | `javascript/foundry-local-whisper.mjs` |
| C# | SDK .NET 10 | `csharp/WhisperTranscription.cs` |

> **Nota:** La disponibilità del modello, le dimensioni del download e l’hardware compatibile possono variare. Gli esempi richiedono l’ `whisper-medium` alias; l’SDK seleziona una variante disponibile. L’esempio C# individua anche i provider di esecuzione e, se necessario, li registra.

---

## Come funziona la trascrizione

Immagina il modello come un ascoltatore che prende appunti. Una registrazione viene fornita al modello vocale, che produce una trascrizione. A differenza degli esempi di chat, questa attività non inizia con un messaggio dell’utente destinato a un modello conversazionale.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Gli esempi creano un elemento audio a partire dal percorso del file e lo inviano a una sessione nativa `AudioSession`. Tutti e tre richiedono la trascrizione in inglese. C# elabora internamente i segmenti vocali in streaming, quindi stampa la trascrizione completa per ogni file o blocco.

| Passaggio | Esempio Python | Esempio JavaScript | Esempio C# Esempio |
|------|---------------|-------------------|-----------|
| Seleziona un modello | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Preparalo | `model.download()` e `model.load()` | `model.download()` e `model.load()` | `model.DownloadAsync()` e `model.LoadAsync()` |
| Trascrivi | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Leggi il testo | `transcription_text(response)` estrae il testo dagli elementi della risposta | Individua l’ `speechResult` elemento e leggine il testo `result.text` | L’esempio unisce i `SpeechSegmentItem.Text` valori |

> **Nota:** [Indicazioni di Microsoft Learn sull’audio](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) mostra sessioni audio native ed elementi audio. L’esempio Python gestisce anche il testo all’interno delle `MessageItem` risposte.

---

## Esercizio 1 - Preparare l’audio

Puoi usare una breve registrazione WAV personale oppure generare le sei registrazioni Zava del workshop. Il generatore usa `pyttsx3` e una voce di sintesi vocale di sistema installata; la configurazione documentata per Windows usa SAPI5. Le caratteristiche della voce generata e dell’audio dipendono dal computer.

Dalla radice del repository, crea un ambiente Python e genera i file. Se hai già un file WAV adatto, puoi saltare questo passaggio.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Risoluzione dei problemi:** Sono necessari un motore di sintesi vocale di sistema funzionante e una voce. Se la generazione non riesce, usa invece un breve file WAV PCM personale. I file di esempio esistenti e non vuoti vengono ignorati dal generatore.

I file vengono scritti in `samples/audio/`:

| File | Scenario |
|------|----------|
| `zava-customer-inquiry.wav` | Una domanda su un trapano a batteria |
| `zava-product-review.wav` | Una recensione di pittura per interni |
| `zava-support-call.wav` | Una richiesta di assistenza per una cassettiera portautensili |
| `zava-project-planning.wav` | Pianificazione di un progetto per una terrazza |
| `zava-workshop-setup.wav` | Descrizione di un laboratorio |
| `zava-full-project-walkthrough.wav` | Una visita guidata più lunga di un progetto di ristrutturazione |

Le parole previste si trovano in `samples/audio/generate_samples.py`. Tienile a portata di mano per verificare cosa ha riconosciuto il modello.

### Comprendere il file WAV

Un file WAV è un contenitore per l’audio. **PCM** è un modo per memorizzare al suo interno suoni non compressi. La **frequenza di campionamento** è il numero di misurazioni del suono al secondo: 16 kHz significa 16.000 misurazioni al secondo. **Mono** significa un solo canale audio.

Per una registrazione iniziale, prova un file WAV PCM breve, parlato chiaramente, a 16 kHz, mono e 16 bit. È un input di prova pratico, ma non garantisce compatibilità o accuratezza. Gli esempi non ricampionano esplicitamente l’input. Python legge i file WAV PCM usando il modulo standard `wave` di Python. JavaScript e C# leggono i chunk RIFF del WAV per individuare il formato e i dati audio, anche quando sono presenti chunk aggiuntivi.

Puoi esaminare le proprietà di un file WAV PCM usando il modulo standard `wave` di Python. Dalla radice del repository, sostituisci il percorso di esempio con quello del tuo file, se necessario:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Lo stesso comando funziona in PowerShell; mantieni le barre oblique nella stringa Python. Un campione a 16 bit ha una larghezza di due byte. Questo controllo riporta le proprietà di base, ma non garantisce che il modello accetti o trascriva correttamente l’audio. Se `wave` non riesce ad aprire la registrazione, esporta un file WAV PCM compatibile e riprova.

---

## Esercizio 2 - Eseguire un esempio

Ogni esempio accetta un singolo percorso di file. Se non viene specificato alcun percorso, cerca tutti i file `zava-*.wav` in `samples/audio/`. Inizia con una registrazione breve, così potrai controllare il risultato prima di provarne una più lunga.

### Python

Installa i requisiti nell’ambiente Python scelto, quindi esegui l’esempio dalla radice del repository:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

In PowerShell, i percorsi equivalenti usano le barre rovesciate:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Il programma scarica il modello se non è già nella cache, lo carica, stampa il testo riconosciuto e chiude la sessione audio. Per i file più lunghi di 30 secondi, crea chunk temporanei WAV PCM e ne unisce le trascrizioni. Elimina la directory temporanea all’uscita dal contesto dei chunk e scarica il modello e chiude il manager in un blocco `finally` .

### JavaScript

Installa le dipendenze dalla directory JavaScript, quindi esegui l’esempio dalla radice del repository:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

In PowerShell, usa gli stessi comandi con `javascript\foundry-local-whisper.mjs` e `samples\audio\zava-customer-inquiry.wav` nel comando finale.

L’esempio crea un `AudioSession`, imposta la lingua della richiesta su `"en"`e stampa il testo dell’elemento `speechResult` . Elimina la sessione e il manager e scarica il modello in `finally`; non avvia un servizio web.

### C#

Esegui il progetto esistente dalla radice del repository. `whisper` seleziona questo esercizio nel router dei comandi del progetto:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Il percorso equivalente in PowerShell è:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

L’esempio crea una `AudioSession`nativa, imposta la lingua su `"en"` tramite `RequestOptions`e abilita lo streaming. Raccoglie il testo `SpeechSegmentItem` prima di stampare la trascrizione. Al termine dell’elaborazione, la sessione viene eliminata e il modello scaricato.

> **Risoluzione dei problemi:** Se il modello non è presente nel catalogo o non può essere caricato, controlla il dispositivo, il runtime, lo spazio su disco e l’installazione di Foundry Local. Il primo download del modello potrebbe richiedere diversi minuti.

---

## Esercizio 3 - Esaminare il codice

Ora segui il percorso della registrazione, dalla selezione del modello alla trascrizione. Gli snippet seguenti sono estratti dagli esempi esistenti, non programmi autonomi; per includere configurazione e pulizia, esegui i file dell’Esercizio 2.

### Inizia con un modello

In Python, l’alias è il nome intuitivo usato per trovare il modello nel catalogo:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

L’esempio completo verifica se manca un modello, lo scarica se necessario e lo carica. Questa preparazione rende il modello disponibile per una sessione audio.

### Aggiungi una richiesta

L’esempio Python rappresenta una registrazione o un chunk come elemento audio. Questo estratto usa un `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` selezionato per identificare il file da trascrivere. L’esempio completo crea e chiude la richiesta in un gestore di contesto, come mostrato di seguito.

### Elabora la richiesta

La sessione gestisce l’operazione di trascrizione. Il gestore di contesto `audio_chunks()` restituisce il percorso originale per un file breve oppure i percorsi dei chunk temporanei per un file più lungo; i gestori di contesto della richiesta e della risposta rilasciano le risorse al termine dell’utilizzo:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Le opzioni della sessione richiedono la trascrizione in inglese. L’helper legge i frame WAV con `wave` e pulisce la directory temporanea all’uscita dal contesto, anche in caso di eccezione. L’helper dell’esempio `transcription_text()` unisce il testo proveniente dalle `SpeechResultItem` e dalle `TextItem` risposte, oltre alle `TextItem` parti contenute in una `MessageItem`. Genera un errore se non vengono restituiti elementi di testo della trascrizione.

### Confronta la sessione JavaScript

Anche l’esempio JavaScript usa una sessione nativa. Questo estratto presuppone che `AudioSession`, `Request`e `Item` siano importati e che il modello sia già caricato:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

Il `audioPath` fa riferimento al file WAV breve originale oppure a uno dei chunk temporanei per una registrazione più lunga. L’esempio completo crea una sessione e la riutilizza per ogni file o chunk.

### Confronta la sessione C# sessione

L’esempio C# usa anch’esso una sessione nativa, ma richiede risultati in streaming. Il suo helper raccoglie ogni segmento in una trascrizione invece di stampare i segmenti man mano che arrivano. Questo estratto presuppone che la sessione sia già stata creata e che lo streaming sia abilitato:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

L’helper completo restituisce `transcript.ToString()`. L’eliminazione degli elementi di risposta, della risposta finale e della sessione ne rilascia le risorse.

---

## Esercizio 4 - Confrontare registrazioni brevi e lunghe

Per prima cosa, confronta la trascrizione breve con il testo del generatore. Presta particolare attenzione ai nomi dei prodotti, ai numeri e ai termini tecnici. L’output del modello può variare, quindi una trascrizione plausibile non è necessariamente corretta.

In una verifica su Windows x64 con JavaScript SDK 2.5.0, una registrazione breve ha prodotto del testo, ma ha riconosciuto in modo errato i nomi dei prodotti; non è stata restituita la durata dell’audio. Il tempo trascorso stampato dall’esempio è il tempo di elaborazione, non la durata della registrazione.

Poi prova una registrazione più lunga e annota le differenze tra le implementazioni:

| Percorso | Approccio del repository per l’audio lungo |
|-------|---------------------------------------|
| Python | Usa `wave` per leggere i frame WAV PCM, scrive chunk temporanei per i file più lunghi di 30 secondi e ne unisce le trascrizioni. |
| JavaScript | Individua i chunk di formato e dati in un WAV PCM, scrive chunk temporanei per i file più lunghi di 30 secondi e ne unisce le trascrizioni. |
| C# | Individua i chunk di formato e dati in un WAV PCM e usa chunk temporanei di 30 secondi prima di unire i risultati. |

> **Importante:** La suddivisione in chunk non garantisce una trascrizione completa. In una prova su Windows x64, gli esempi Python e JavaScript `whisper-medium` sono arrivati alla fine della registrazione lunga, ma hanno omesso ampi passaggi al suo interno. Un confronto a chunk di 15 secondi ha recuperato una parte maggiore di quella registrazione, ma ha perso più parole in altre due. Esamina l’intera trascrizione confrontandola con la registrazione originale, non solo l’inizio e la fine. I risultati possono variare in base al modello e al dispositivo.

I chunker JavaScript e C# supportano file WAV PCM non compressi con campioni a 8, 16, 24 o 32 bit; rifiutano i formati non validi o non supportati. Questi esempi del repository non attestano il supporto per audio compresso, MP3 o M4A. Tutti e tre gli esempi eliminano i file temporanei dei chunk dopo l’elaborazione, anche in caso di errore di trascrizione. Usa solo registrazioni che sei autorizzato a elaborare.

### Prova gli esempi in batch

Quando un file breve funziona, esegui l’esempio scelto **senza un argomento file** dalla radice del repository. Individua ogni file `zava-*.wav` , incluso il percorso guidato più lungo, se presente:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

In PowerShell, usa `python python\foundry-local-whisper.py` oppure `node javascript\foundry-local-whisper.mjs`; il comando C# è lo stesso. Questi comandi potrebbero richiedere molto tempo: esegui solo il percorso che vuoi esplorare.

### Confronta ciò che hai sentito

1. Scegli un campione breve e individua il relativo `text` in `samples/audio/generate_samples.py`. Leggi il testo originale mentre ascolti la registrazione.
2. Confronta la trascrizione con quel testo. Nota un nome di prodotto, un numero o un termine tecnico riconosciuto correttamente dal modello e uno che non ha riconosciuto. Se non ci sono errori, prova una registrazione diversa.
3. Se hai configurato una traccia audio in un'altra lingua, esegui **lo stesso file WAV** con essa e confronta le omissioni e la formulazione. Le differenze possono dipendere dal percorso della richiesta o dalla variante del modello; è un esercizio di osservazione, non un test di parità.
4. Facoltativamente, trascrivi `zava-full-project-walkthrough.wav` in modo esplicito. Osserva i messaggi relativi ai blocchi nella traccia scelta, quindi confronta l'inizio, un confine apparente e la fine con l'originale. Se l'elaborazione non riesce, interrompila e verifica il problema; un risultato prodotto correttamente non dimostra che l'audio sia stato coperto per intero.

> **Suggerimento:** Un blocco è una breve sezione di una registrazione. Tutti e tre gli esempi suddividono l'audio lungo in corrispondenza di confini fissi di 30 secondi, non in corrispondenza dei confini delle frasi; pertanto, le parole o il contesto vicini a una suddivisione potrebbero andare persi o essere alterati.

### Domande da considerare

1. Quali parole sono state fraintese dal modello e come potresti verificarle?
2. Quali informazioni potrebbero andare perse quando una frase attraversa il confine di un blocco?
3. Perché potrebbe essere necessario far revisionare una trascrizione da una persona prima di condividerla?

---

## Esercizio 5 - Sperimentazione e risoluzione dei problemi

Apporta una piccola modifica al tuo input e osserva il risultato. Una stanza silenziosa, un parlato chiaro e una registrazione breve rendono più facile capire se la pipeline funziona.

1. **Registra una frase breve:** Salvala come WAV PCM usando il tuo consueto strumento di registrazione, controllane le proprietà come nell'Esercizio 1 e passa il relativo percorso a un esempio. Confronta la trascrizione con la frase pronunciata.
2. **Cambia argomento:** Prova un altro esempio Zava o una tua registrazione autorizzata. Verifica se i nomi e i numeri vengono riconosciuti in modo affidabile.
3. **Usa il testo in un'attività di chat:** Dopo aver verificato che la trascrizione non contenga errori, incollane una breve parte in un esempio di chat della Parte 3 e chiedi un riepilogo. Confronta il riepilogo con la trascrizione: potrebbe introdurre ulteriori errori.

Se il risultato non è quello che ti aspettavi, usa il sintomo per individuare il passaggio successivo:

| Sintomo | Cosa controllare |
|---------|---------------|
| File non trovato o nessun esempio disponibile | Esegui il comando dalla directory principale del repository, controlla il percorso e l'estensione oppure genera i file WAV di esempio nell'Esercizio 1. |
| Download o caricamento del modello non riuscito | Verifica la connettività per il download iniziale, lo spazio disponibile su disco, la versione del runtime e il supporto del dispositivo. Anche l'output C# riporta lo stato della configurazione del provider di esecuzione. |
| Impossibile leggere o suddividere in blocchi il file WAV | Controllane il formato e la durata; esportalo come WAV PCM non compresso e riprova. |
| Trascrizione vuota o imprecisa | Prova una registrazione breve e chiara in inglese, controlla l'impostazione della lingua e confronta il risultato con l'originale. Python segnala un errore se la risposta non contiene elementi di testo della trascrizione. |
| L'output lungo sembra incompleto | Confronta l'intera trascrizione con la sorgente. Prova registrazioni più brevi o segmenti brevi preparati manualmente, quindi verifica anche quei risultati; non è garantito che i segmenti più brevi siano completi. |

---

## Concetti chiave

Sei passato da un prompt testuale a un input audio mantenendo l'inferenza in locale. Il catalogo aiuta ancora a trovare e caricare un modello, ma la trascrizione usa API specifiche per l'audio.

Gli esempi del repository usano percorsi diversi per le richieste audio e per la gestione dei file lunghi. Confronta i risultati invece di presumere che accuratezza o copertura siano equivalenti.

| Concetto | Da ricordare |
|---------|------------------|
| Preparazione del modello | Seleziona, scarica se necessario e carica `whisper-medium`. |
| Lingua | Tutti e tre gli esempi richiedono l'inglese. Verifica sempre l'output. |
| Gestione dell'audio | Tutti e tre suddividono in blocchi i file WAV PCM più lunghi; Python usa `wave`, mentre JavaScript e C# individuano il formato RIFF e i blocchi di dati. |
| Verifica | La parità nella gestione dell'audio lungo e l'accuratezza della trascrizione non sono state verificate. |

---

## Risorse

- [Microsoft Learn: trascrivere file audio con Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: integrare gli SDK di inferenza](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [SDK Python di Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Prossimo passaggio

Continua con [Parte 10: Usare modelli personalizzati o di Hugging Face](part10-custom-models.md) per scoprire come aggiungere un modello diverso a Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->