![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 5: Creare agenti IA con Agent Framework

> **Obiettivo:** Creare un agente con istruzioni e un ruolo definito, basato su un modello Foundry Local in esecuzione localmente.

## Che cos'è un agente IA?

Nella Parte 3 hai inviato un prompt a un modello. Un agente aggiunge istruzioni e un modo per eseguire attività con quel modello: per esempio, puoi chiedergli di comportarsi come un revisore del codice disponibile. Alcuni agenti possono anche usare strumenti o mantenere la cronologia della conversazione, ma queste funzionalità devono essere configurate; la parola «agente» non le garantisce.

In questo laboratorio eseguirai un agente, ne cambierai il ruolo ed esplorerai come mantenere il contesto tra i turni. Il modello genera comunque la risposta, quindi verifica i risultati importanti.

![Schema ChatAgent](../../../translated_images/it/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) fornisce astrazioni per agenti compatibili con diversi provider di modelli. Python usa la sua integrazione con Foundry Local. C# usa un client di chat generico compatibile con OpenAI e indirizzato al servizio locale; la guida [all'integrazione con Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) al momento non elenca un provider .NET nativo. L'esempio JavaScript implementa invece una piccola integrazione **scritta a mano** `ChatAgent` con il client OpenAI; non è un'integrazione con Agent Framework.

| Concetto | In questo workshop |
|---------|------------------|
| Client | Collega l'agente a un modello locale. |
| Istruzioni | Descrivono il ruolo e il comportamento desiderato. |
| Esecuzione | Invia un'attività e riceve una risposta. |
| Sessione o cronologia | Mantiene i turni precedenti quando viene riutilizzata esplicitamente. |

---

## Esercizi

### Esercizio 1 - Comprendere lo schema di un agente

Un agente combina un client del modello con istruzioni e un'invocazione. Le istruzioni sono diverse dal messaggio dell'utente: descrivono il ruolo continuativo dell'agente, mentre il messaggio dell'utente gli assegna un'attività per questa esecuzione.

Considera un revisore del codice. Le sue istruzioni potrebbero richiedere un feedback costruttivo; il messaggio dell'utente gli fornisce il codice da esaminare. Come potrebbe cambiare la risposta se le istruzioni chiedessero invece un breve riepilogo?

### Esercizio 2 - Eseguire l'esempio con un singolo agente

Scegli un linguaggio. La prima esecuzione potrebbe scaricare un modello e i provider di esecuzione, quindi prevedi tempo e spazio su disco sufficienti. Gli esempi usano alias diversi: Python usa `phi-4-mini`; JavaScript e C# usano `phi-3.5-mini`. Se un alias non è disponibile, scegli un modello di chat compatibile da `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Usa Python 3.11–3.14. Dalla radice del repository, configura l'ambiente del workshop:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Su macOS o Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Leggi [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Importa `Agent` da `agent_framework` e `FoundryLocalClient` da `agent_framework.foundry`, crea `FoundryLocalClient(model=alias)`e lo passa a `Agent(client=client, ...)`. Stampa `result.text`, quindi usa `agent.run(..., stream=True)` per una risposta in streaming. Il client prepara il modello e il servizio HTTP locale; al termine, l'esempio chiude il client e il manager. Consulta la [guida ufficiale all'integrazione con Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Usa Node.js 22 o versioni successive. Leggi [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` restituisce il manager, che avvia il servizio web. L'esempio carica il modello e crea un client OpenAI usando l'URL individuato e `/v1`. Il suo `ChatAgent` invia le istruzioni, la cronologia salvata e il messaggio dell'utente; salva ogni turno in un array in memoria.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Leggi [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). L'esempio prepara i provider di esecuzione e un modello, avvia un servizio locale e crea un client OpenAI `ChatClient` indirizzato all'URL individuato. `AsAIAgent()` incapsula quel client come un Agent Framework `AIAgent`. `RunAsync()` restituisce una risposta; `RunStreamingAsync()` produce aggiornamenti. Il progetto è destinato a .NET 10 e fa riferimento a `Microsoft.Agents.AI.OpenAI` 1.28.0. Per le versioni più recenti, consulta le [note di rilascio di Agent Framework](https://github.com/microsoft/agent-framework/releases) e la [guida ufficiale all'integrazione con OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Risultato atteso:** Python e C# stampano una battuta completa e una risposta in streaming. L'esempio JavaScript stampa una risposta completa. La formulazione varia a seconda del modello e dell'esecuzione.

> **Risoluzione dei problemi:** Se il modello non viene trovato o non si carica, controlla gli alias disponibili e l'hardware nelle Parti 1–2. Verifica le versioni delle dipendenze nel manifesto del progetto selezionato, invece di combinare esempi di SDK meno recenti.

### Esercizio 3 - Cambiare la personalità

Le istruzioni contribuiscono a modellare la risposta di un agente. Prova uno dei seguenti ruoli sostituendo il `instructions` testo nell'esempio scelto:

| Personalità | Esempio di istruzioni |
|---------|----------------------|
| Revisore del codice | «Fornisci un feedback costruttivo sulla leggibilità e sulla correttezza.» |
| Guida turistica | «Suggerisci attività per un visitatore e spiega brevemente ogni scelta.» |
| Tutor socratico | «Guida chi apprende ponendo domande, invece di dare subito la risposta.» |
| Redattore tecnico | «Spiega chiaramente le idee tecniche e includi un breve esempio.» |

1. Modifica il prompt dell'utente in modo che corrisponda al ruolo.
2. Esegui di nuovo l'esempio e confronta la risposta con quella originale.
3. Rendi le istruzioni più specifiche e riprova.

**Risultato atteso:** La risposta dovrebbe riflettere il nuovo ruolo, anche se un'istruzione non garantisce che l'output sia corretto o conforme.

### Esercizio 4 - Mantenere il contesto tra i turni

Le istruzioni di un agente non implicano automaticamente che chiamate indipendenti condividano una conversazione. Una **sessione** mantiene il contesto di una conversazione; riutilizzala per entrambe le chiamate. Gli esempi con un singolo agente del workshop in Python e C# non passano una sessione condivisa, quindi le loro due chiamate non vanno presentate come una dimostrazione della memoria. Per questo esercizio, modifica le istruzioni dell'agente in «Sei un assistente disponibile» prima di sostituire le chiamate.

Nell'esempio Python, dopo aver creato `agent`, sostituisci i blocchi dimostrativi non in streaming e in streaming all'interno di `try` con:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

Nell'esempio C# , dopo aver creato `joker`, sostituisci il codice da `var prompt` fino all'output in streaming con:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Queste sono aggiunte ai metodi esistenti dell'esempio, non file autonomi. In JavaScript, l'esempio con un singolo agente conserva già `this.history`. Sostituisci la chiamata esistente a `agent.run()` e l'istruzione di stampa, prima della pulizia, con:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Entrambe le chiamate usano la stessa istanza dell'agente. La cronologia è solo in memoria e va persa quando il processo termina.

**Risultato atteso:** La seconda risposta può usare il nome del primo turno. Se non lo fa, esamina i messaggi o la sessione e riprova; le risposte generate non sono deterministiche. Consulta [Conversazioni e memoria in Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Esercizio 5 - Richiedere un output strutturato

Chiedi all'agente di restituire un oggetto JSON con i campi `sentiment` e `summary` per una frase breve. Il seguente esercizio Python si basa sull'esempio esistente con un singolo agente: aggiungi `import json` vicino alle importazioni, modifica le istruzioni dell'agente in `Return only JSON with string fields sentiment and summary.`e sostituisci le chiamate dimostrative all'interno di `try` con:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

In JavaScript o C#, applica la stessa modifica alle istruzioni e usa il testo restituito dall'esempio con `JSON.parse` o `System.Text.Json.JsonDocument.Parse`, rispettivamente. Gestisci gli errori di analisi e verifica che entrambi i campi esistano e contengano stringhe prima di usarli. Esegui l'esempio più volte e confronta le risposte grezze se la convalida non riesce.

**Risultato atteso:** Potresti ottenere un oggetto JSON utile, ma le sole istruzioni non impongono uno schema né garantiscono una risposta valida. Non considerare mai la sicurezza dichiarata dal modello come una probabilità calibrata. Per le opzioni di output strutturato supportate, consulta la [guida all'output strutturato di Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Concetti chiave

| Concetto | Cosa hai imparato |
|---------|-----------------|
| Ruolo | Le istruzioni guidano il comportamento, ma non lo garantiscono. |
| Framework e codice personalizzato | Python e C# usano Agent Framework; JavaScript implementa un wrapper personalizzato. |
| Conversazione | Riutilizza una sessione o conserva esplicitamente la cronologia per mantenere il contesto. |
| Output strutturato | Analizza e convalida l'output del modello, anche quando viene richiesto JSON. |
| Esecuzione locale | Foundry Local esegue il modello sul dispositivo; per i download iniziali è necessaria una connessione. |

## Passaggi successivi

Continua con [Parte 6: Flussi di lavoro multi-agente](part6-multi-agent-workflows.md) per collegare agenti specializzati in una pipeline.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->