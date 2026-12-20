![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 6: Flussi di lavoro multi-agente

> **Obiettivo:** Collega agenti specializzati in un flusso di lavoro locale e sequenziale e scopri come vengono passate le informazioni.

## Perché usare più agenti?

Nella Parte 5 hai assegnato un ruolo a un agente. Un flusso di lavoro multi-agente suddivide un'attività più ampia in ruoli più piccoli: per esempio, un agente propone appunti, un altro scrive una bozza e un terzo la revisiona.

Questa separazione rende ogni passaggio più facile da esaminare, ma non rende automaticamente accurati i risultati. Ogni agente può ripetere o introdurre errori, quindi verifica le affermazioni importanti consultando fonti affidabili.

![Flusso di lavoro multi-agente](../../../translated_images/it/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Modello | Descrizione |
|---------|-------------|
| Sequenziale | L'output di un passaggio diventa l'input del successivo. |
| Ciclo di feedback | Il feedback di un valutatore avvia una revisione, soggetta a una regola di arresto. |
| Modello condiviso | Gli agenti usano lo stesso modello o endpoint locale, ma istruzioni diverse. Questo non condivide automaticamente le cronologie delle loro conversazioni. |
| Passaggio strutturato | Una struttura convalidata, come un oggetto JSON, può rendere più facile elaborare gli output. |

---

## Esercizi

### Esercizio 1 - Esegui la pipeline multi-agente

Gli esempi usano una sequenza Ricercatore → Scrittore → Editor. Scegli un linguaggio ed esegui l'esempio completo dalla directory principale del repository. Il download iniziale del modello e del provider di esecuzione potrebbe richiedere del tempo.

<details>
<summary><strong>🐍 Python</strong></summary>

Con Python 3.11–3.14, configura l'ambiente del workshop:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Su macOS o Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Leggi [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Crea tre oggetti Agent Framework `Agent` usando un unico `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Leggi [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Usa tre istanze del `ChatAgent`scritto a mano nell'esempio, non Microsoft Agent Framework. Le istanze condividono un client OpenAI configurato per usare il servizio locale; questo wrapper multi-agente non conserva la cronologia delle conversazioni.

Usa Node.js 22 o versione successiva, come specificato nel `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Leggi [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Usa `AsAIAgent()` per creare tre agenti Agent Framework a partire da un unico client di chat OpenAI locale. Il progetto è destinato a .NET 10.

</details>

**Risultato atteso:** Il programma stampa appunti di ricerca, una bozza e un verdetto editoriale. L'esempio Python usa `phi-4-mini`; gli esempi JavaScript e C# usano `phi-3.5-mini`. L'output e la disponibilità dei modelli possono variare. Se necessario, scegli un altro alias di chat disponibile.

### Esercizio 2 - Segui i passaggi di consegne

Individua queste tre chiamate nel tuo esempio e segui il flusso dei dati:

1. Il **Ricercatore** riceve l'argomento e produce appunti.
2. Lo **Scrittore** riceve quegli appunti e prepara una bozza dell'articolo.
3. L' **Editor** riceve sia gli appunti sia la bozza e produce un verdetto.

In Python e JavaScript i passaggi di consegne usano il `.text`; C# interpola gli oggetti di risposta restituiti nel prompt successivo. Il codice chiama esplicitamente ogni agente nell'ordine previsto. Sebbene Python e C# usino agenti **Agent Framework**, nessuno di questi tre esempi crea un flusso di lavoro Agent Framework: la sequenza è gestita da codice applicativo scritto a mano.

**Risultato atteso:** Sai identificare esattamente quale testo riceve ciascun agente. In questi esempi il Ricercatore non dispone di uno strumento di ricerca sul Web: la sua «ricerca» viene generata a partire dalle conoscenze già presenti nel modello, non da prove verificate. L'Editor può confrontare la bozza con gli appunti, ma non può stabilire autonomamente se gli appunti siano veri.

> **Suggerimento:** Un verdetto di `ACCEPT` o `REVISE` qui è solo testo generato. Gli esempi lo stampano, ma non lo analizzano, non riprovano e non applicano regole di pubblicazione.

### Esercizio 3 - Aggiungi un quarto agente

Estendi una copia dell'esempio che hai scelto aggiungendo un autore di titoli dopo la chiamata all'editor. Invitalo a proporre tre titoli distinti e passagli la bozza. Usa lo stesso schema di creazione degli agenti esistenti: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`o C# `chatClient.AsAIAgent(...)`.

Inserisci l'esempio corrispondente dopo la stampa del verdetto dell'editor, ma prima della pulizia. Questi frammenti usano le variabili già create dagli esempi; non sono programmi autonomi.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Mantieni il frammento all'interno del blocco `try` esistente, così il client rimane aperto.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Risultato atteso:** Il nuovo passaggio stampa suggerimenti per i titoli basati sulla bozza. Nella sequenza esistente, viene eseguito indipendentemente dal verdetto dell'editor. Se vuoi eseguirlo solo dopo l'approvazione, implementa e convalida esplicitamente questa decisione, invece di presumere che un verdetto testuale sia affidabile.

In alternativa, potresti aggiungere un «verificatore dei fatti» che confronti le affermazioni con gli appunti forniti. Definiscilo un **verificatore di coerenza** a meno che non abbia accesso a fonti indipendenti e affidabili.

### Esercizio 4 - Progetta un flusso di lavoro

Scegli un ambito e descrivi gli input e gli output di ciascun ruolo prima di scrivere il codice:

| Ambito | Sequenza di esempio |
|--------|------------------|
| Revisione del codice | Analista → Revisore → Riepilogatore |
| Assistenza clienti | Classificatore → Addetto alle risposte → Controllore della qualità |
| Istruzione | Creatore di quiz → Risponditore → Valutatore |
| Analisi dei dati | Interprete → Analista → Redattore |

1. Definisci tre ruoli e le relative istruzioni.
2. Decidi quali informazioni passare a ogni passaggio e cosa fare se manca una risposta.
3. Implementa una versione sequenziale usando l'esempio del tuo linguaggio.
4. Facoltativamente, aggiungi un ciclo di revisione con un numero massimo di tentativi e un esito chiaro al raggiungimento del limite.

**Risultato atteso:** Sai spiegare l'ordine delle chiamate, il contesto ricevuto da ciascun ruolo e quando si interrompe il flusso di lavoro. Aggiungere un ciclo di feedback è un'estensione, non una funzionalità già presente nell'esempio.

---

## Modelli di orchestrazione

### Pipeline sequenziale

![Pipeline sequenziale](../../../translated_images/it/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

In una pipeline sequenziale, ogni fase viene eseguita dopo quella precedente. È facile da sottoporre a debug perché puoi esaminare ogni passaggio di consegne.

### Ciclo di feedback

![Ciclo di feedback](../../../translated_images/it/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Un revisore può richiedere un altro tentativo. Implementa una decisione esplicita, un limite di tentativi e la gestione degli errori; il solo verdetto di un modello non è un meccanismo di controllo affidabile.

### Contesto condiviso

![Contesto condiviso](../../../translated_images/it/part6-shared-context.63704188ab4995e4.webp)

Un client o modello condiviso evita di ripetere la configurazione, ma non condivide di per sé la cronologia delle conversazioni. Negli esempi, gli appunti e la bozza vengono passati esplicitamente nei prompt. Per pipeline più ampie, [l'orchestrazione sequenziale di Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) offre strumenti per creare flussi di lavoro; i passaggi di consegne delle conversazioni sono diversi da quelli di questi prompt scritti a mano, quindi consulta la guida invece di presumere che il comportamento sia identico.

---

## Concetti chiave

| Concetto | Cosa hai imparato |
|---------|-----------------|
| Specializzazione | Le istruzioni assegnano a ogni agente un ruolo distinto. |
| Passaggi di consegne | Il codice applicativo passa gli output selezionati ai passaggi successivi. |
| Orchestrazione | Gli esempi chiamano gli agenti in sequenza; non usano un generatore di flussi di lavoro di un framework. |
| Verifica | La ricerca generata e i verdetti editoriali richiedono verifiche indipendenti. |
| Feedback | I nuovi tentativi e le condizioni di arresto devono essere implementati esplicitamente. |

## Risorse

- [Integrazione di Foundry Local per Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integrazione OpenAI per Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Orchestrazione sequenziale](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Prossimi passi

Continua con [Parte 7: Zava Creative Writer](part7-zava-creative-writer.md) per esplorare un'applicazione multi-agente più ampia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->