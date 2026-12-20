![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 11: Chiamate agli strumenti con modelli locali

> **Obiettivo:** Consentire al modello locale di chiamare funzioni esterne (strumenti) per recuperare dati in tempo reale, eseguire calcoli o interagire con API, il tutto in modo privato sul tuo dispositivo.

## Che cosa sono le chiamate agli strumenti?

Le chiamate agli strumenti (note anche come **chiamate di funzione**) consentono a un modello linguistico di richiedere l'esecuzione di funzioni da te definite. Invece di indovinare una risposta, il modello riconosce quando uno strumento può essere utile e restituisce una richiesta strutturata che il tuo codice può eseguire. La tua applicazione esegue la funzione, invia il risultato al modello, che integra queste informazioni nella risposta finale.

![Flusso delle chiamate agli strumenti](../../../images/tool-calling-flow.svg)

Questo schema è essenziale per creare agenti in grado di:

- **Cercare dati aggiornati** (meteo, prezzi azionari, query al database)
- **Eseguire calcoli precisi** (matematica, conversioni di unità)
- **Compiere azioni** (inviare email, creare ticket, aggiornare record)
- **Accedere a sistemi privati** (API interne, file system)

---

## Come funzionano le chiamate agli strumenti

Il flusso delle chiamate agli strumenti prevede quattro fasi:

| Fase | Che cosa succede |
|-------|-------------|
| **1. Definisci gli strumenti** | Descrivi le funzioni disponibili usando JSON Schema: nome, descrizione e parametri |
| **2. Il modello decide** | Il modello riceve il tuo messaggio e le definizioni degli strumenti. Se uno strumento può essere utile, restituisce una `tool_calls` risposta invece di una risposta testuale |
| **3. Esegui localmente** | Il tuo codice analizza la chiamata allo strumento, esegue la funzione e raccoglie il risultato |
| **4. Risposta finale** | Invii il risultato dello strumento al modello, che genera la risposta finale |

> **Punto chiave:** Il modello non esegue mai codice. Si limita a *richiedere* che venga chiamato uno strumento. La tua applicazione decide se soddisfare la richiesta: in questo modo mantieni il pieno controllo.

---

## Quali modelli supportano le chiamate agli strumenti?

Non tutti i modelli supportano le chiamate agli strumenti. Il catalogo include modelli come `qwen2.5-0.5b`, `qwen3-0.6b` e `phi-4-mini` che indicano di supportare questa funzionalità. Disponibilità, funzionalità e dimensioni del download possono variare in base alla variante e cambiare con gli aggiornamenti del catalogo.

Controlla il modello che intendi usare:

```bash
foundry model info qwen2.5-0.5b -o json
```

Cerca `supportsToolCalling` e verifica la variante selezionata prima di eseguire un esempio. Questo laboratorio usa `qwen2.5-0.5b`; anche un modello supportato può generare una chiamata allo strumento inaspettata o scegliere di non chiamarne nessuno.

---

## Obiettivi didattici

Al termine di questo laboratorio sarai in grado di:

- Spiegare lo schema delle chiamate agli strumenti e perché è importante per gli agenti di IA
- Definire schemi degli strumenti usando il formato OpenAI per le chiamate di funzione
- Gestire il flusso di conversazione con chiamate agli strumenti su più turni
- Eseguire localmente le chiamate agli strumenti e restituirne i risultati al modello
- Scegliere il modello giusto per gli scenari di chiamata agli strumenti

---

## Prerequisiti

| Requisito | Dettagli |
|-------------|---------|
| **CLI di Foundry Local** | Installata e sulla tua `PATH` ([Parte 1](part1-getting-started.md)) |
| **SDK di Foundry Local** | Python, JavaScript o C# SDK installato ([Parte 2](part2-foundry-local-sdk.md)) |
| **Un modello con supporto alle chiamate agli strumenti** | qwen2.5-0.5b (verrà scaricato automaticamente) |

---

## Esercizi

### Esercizio 1 — Comprendere il flusso delle chiamate agli strumenti

Prima di scrivere codice, esamina questo diagramma di sequenza:

![Diagramma di sequenza delle chiamate agli strumenti](../../../images/tool-calling-sequence.svg)

**Osservazioni chiave:**

1. Definisci gli strumenti in anticipo come oggetti JSON Schema
2. La risposta del modello contiene `tool_calls` invece del contenuto normale
3. Ogni chiamata allo strumento ha un `id` univoco a cui devi fare riferimento quando restituisci i risultati
4. Il modello vede tutti i messaggi precedenti *più* i risultati degli strumenti quando genera la risposta finale
5. In una singola risposta possono verificarsi più chiamate agli strumenti

> **Discussione:** Perché il modello restituisce chiamate agli strumenti invece di eseguire direttamente le funzioni? Quali vantaggi in termini di sicurezza offre questo approccio?

---

### Esercizio 2 — Definire gli schemi degli strumenti

Gli strumenti vengono definiti usando il formato standard OpenAI per le chiamate di funzione. Ogni strumento richiede:

- **`type`**: Sempre `"function"`
- **`function.name`**: Un nome di funzione descrittivo (ad es. `get_weather`)
- **`function.description`**: Una descrizione chiara: il modello la usa per decidere quando chiamare lo strumento
- **`function.parameters`**: Un oggetto JSON Schema che descriva gli argomenti previsti

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **Buone pratiche per le descrizioni degli strumenti:**
> - Sii specifico: «Ottieni il meteo attuale di una determinata città» è meglio di «Ottieni il meteo»
> - Descrivi chiaramente i parametri: il modello legge queste descrizioni per inserire i valori corretti
> - Indica quali parametri sono obbligatori e quali facoltativi: questo aiuta il modello a decidere che cosa chiedere

---

### Esercizio 3 — Eseguire gli esempi di chiamate agli strumenti

Ogni esempio di codice definisce due strumenti (`get_weather` e `get_population`), invia una domanda che può richiedere l'uso di uno strumento, esegue localmente gli strumenti richiesti e invia il risultato al modello per ottenere una risposta finale.

Gli strumenti di esempio restituiscono **dati simulati**: il meteo è codificato direttamente nel programma e i valori della popolazione provengono da una piccola tabella di consultazione. Non contattano un servizio meteorologico né recuperano informazioni in tempo reale. Il modello potrebbe anche scegliere di non usare uno strumento, restituire una risposta vuota o fornire una risposta finale imprecisa: confronta quindi la sua risposta con il risultato mostrato dallo strumento. Una richiesta di funzione stampata come testo normale non è una chiamata strutturata a uno strumento e non viene eseguita dagli esempi.

<details>
<summary><strong>🐍 Python</strong></summary>

**Prerequisiti:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Esecuzione:**
```bash
python foundry-local-tool-calling.py
```

> **Risoluzione dei problemi:** In Windows, se l'output reindirizzato genera `UnicodeEncodeError`, esegui `$env:PYTHONIOENCODING = "utf-8"` in PowerShell prima di avviare l'esempio.

**Output previsto:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Analisi del codice** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**Prerequisiti:**
```bash
cd javascript
npm install
```

**Esecuzione:**
```bash
node foundry-local-tool-calling.mjs
```

**Output previsto:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Analisi del codice** (`javascript/foundry-local-tool-calling.mjs`):

L'SDK di Foundry Local carica il modello e avvia il servizio locale. L'esempio passa `model.id` come `modelId` a una funzione helper, che usa l'SDK OpenAI per inviare i messaggi e le definizioni degli strumenti:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Il resto dell'esempio controlla `assistantMessage.tool_calls`, esegue ogni funzione locale richiesta e invia i risultati al modello. L'output varia in base al modello e all'esecuzione; verifica la risposta finale confrontandola con il risultato dello strumento.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Prerequisiti:**
```bash
cd csharp
dotnet restore
```

**Esecuzione:**
```bash
dotnet run toolcall
```

**Output previsto:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Analisi del codice** (`csharp/ToolCalling.cs`):

C# usa l'helper `ChatTool.CreateFunctionTool` per definire gli strumenti:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### Esercizio 4 — Il flusso di conversazione con chiamate agli strumenti

Comprendere la struttura dei messaggi è fondamentale. Ecco il flusso completo, che mostra l'array `messages` in ogni fase:

**Fase 1 — Richiesta iniziale:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Fase 2 — Il modello risponde con tool_calls (non contenuto):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**Fase 3 — Aggiungi il messaggio dell'assistente E il risultato dello strumento:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**Fase 4 — Il modello genera la risposta finale usando il risultato dello strumento.**

> **Importante:** Il `tool_call_id` nel messaggio dello strumento deve corrispondere a quello `id` della chiamata allo strumento. È così che il modello associa i risultati alle richieste.

---

### Esercizio 5 — Chiamate multiple agli strumenti

Un modello può richiedere più chiamate agli strumenti in un'unica risposta. Prova a modificare il messaggio dell'utente per attivare più chiamate:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

Il modello potrebbe restituire due `tool_calls` : una per `get_weather` e una per `get_population`. L'esempio gestisce più chiamate iterando su di esse, ma il modello potrebbe sceglierne meno o rispondere direttamente.

> **Prova:** Modifica il messaggio dell'utente ed esegui di nuovo l'esempio. Il modello chiama entrambi gli strumenti?

---

### Esercizio 6 — Aggiungere un tuo strumento

Estendi uno degli esempi aggiungendo un nuovo strumento. Per esempio, aggiungi uno strumento `get_time` :

1. Definisci lo schema dello strumento:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. Aggiungi la logica di esecuzione:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Aggiungi lo strumento all'array `tools` e prova con: «Che ore sono a Tokyo?»

> **Sfida:** Aggiungi uno strumento che esegua un calcolo, ad esempio `convert_temperature` che converte Celsius in Fahrenheit e viceversa. Provalo con: «Converti 100°F in Celsius.»

---

### Esercizio 7 — Confrontare i client locali per le chiamate agli strumenti

Gli esempi in Python e JavaScript usano l'SDK OpenAI con l'endpoint REST locale di Foundry Local. L'SDK di Foundry Local offre anche un'API di sessione nativa che non richiede un client HTTP.

Confronta il ciclo di richiesta e restituzione dei risultati degli strumenti dell'esempio con quello dell'esempio JavaScript in [Usare le chiamate agli strumenti con Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). In entrambi gli approcci, la tua applicazione gestisce la funzione richiesta e ne restituisce il risultato al modello.

---

### Esercizio 8 — Comprendere tool_choice

Il parametro `tool_choice` richiede al modello come usare gli strumenti:

| Valore | Comportamento |
|-------|-----------|
| `"auto"` | Il modello decide se chiamare uno strumento (predefinito) |
| `"none"` | Il modello non chiamerà alcuno strumento, anche se ne vengono forniti |
| `"required"` | Richiedi almeno una chiamata a uno strumento (tentativo best effort) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Richiedi lo strumento specificato (tentativo best effort) |

Prova ogni opzione nell'esempio Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Nota:** Il supporto varia da un modello all'altro. Le opzioni `"required"` e della funzione specificata sono best effort, quindi controlla sempre la risposta per verificare la presenza di chiamate agli strumenti prima di elaborarla.

---

## Problemi comuni

| Problema | Soluzione |
|---------|----------|
| Il modello non chiama mai gli strumenti | Controlla che il modello supporti le chiamate agli strumenti e prova una richiesta che richieda uno degli strumenti definiti. |
| `tool_call_id` non corrispondente | Usa sempre quello `id` della risposta alla chiamata dello strumento, non un valore codificato direttamente |
| Il modello restituisce JSON malformato in `arguments` | I modelli più piccoli talvolta generano JSON non valido. Racchiudi `JSON.parse()` in un blocco try/catch |
| Il modello chiama uno strumento inesistente | Aggiungi un gestore predefinito nella funzione `execute_tool` di |
| Ciclo infinito di chiamate agli strumenti | Imposta un numero massimo di turni (ad es. 5) per evitare cicli senza fine |

---

## Concetti chiave

1. **Le chiamate agli strumenti** consentono ai modelli di richiedere l'esecuzione di funzioni invece di indovinare le risposte
2. Il modello **non esegue mai codice**; la tua applicazione decide che cosa eseguire
3. Gli strumenti sono definiti come oggetti **JSON Schema** conformi al formato OpenAI per le chiamate di funzione
4. La conversazione segue uno schema **su più turni**: utente, poi assistente (tool_calls), poi strumento (risultati), poi assistente (risposta finale)
5. Controlla sempre che il **modello e la variante scelti supportino le chiamate agli strumenti**.
6. Usa un endpoint locale compatibile con OpenAI o l'API di sessione nativa dell'SDK per inviare richieste di chiamata agli strumenti

---

Continua con [Parte 12: Creare un'interfaccia web per Zava Creative Writer](part12-zava-ui.md) per aggiungere al flusso multiagente un'interfaccia browser con aggiornamenti in tempo reale.

---

[← Parte 10: Modelli personalizzati](part10-custom-models.md) | [Parte 12: Interfaccia utente di Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->