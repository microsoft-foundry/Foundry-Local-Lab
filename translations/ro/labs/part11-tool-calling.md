![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partea 11: Apelarea instrumentelor cu modele locale

> **Obiectiv:** Permiteți modelului local să apeleze funcții externe (instrumente) astfel încât să poată prelua date în timp real, să efectueze calcule sau să interacționeze cu API-uri — totul în mod privat, pe dispozitivul dvs.

## Ce este apelarea instrumentelor?

Apelarea instrumentelor (cunoscută și ca **apelarea funcțiilor**) permite unui model lingvistic să solicite executarea funcțiilor pe care le definiți. În loc să ghicească un răspuns, modelul recunoaște când un instrument ar fi util și returnează o solicitare structurată pe care codul dvs. o poate executa. Aplicația dvs. execută funcția, trimite rezultatul înapoi, iar modelul încorporează acele informații în răspunsul său final.

![Fluxul apelării instrumentelor](../../../images/tool-calling-flow.svg)

Acest tipar este esențial pentru crearea unor agenți care pot:

- **Căuta date actuale** (vremea, cotațiile bursiere, interogări de baze de date)
- **Efectua calcule precise** (matematică, conversii de unități)
- **Întreprinde acțiuni** (trimite e-mailuri, crea tichete, actualiza înregistrări)
- **Accesa sisteme private** (API-uri interne, sisteme de fișiere)

---

## Cum funcționează apelarea instrumentelor

Fluxul apelării instrumentelor are patru etape:

| Etapă | Ce se întâmplă |
|-------|-------------|
| **1. Definirea instrumentelor** | Descrieți funcțiile disponibile folosind JSON Schema — nume, descriere și parametri |
| **2. Modelul decide** | Modelul primește mesajul dvs. împreună cu definițiile instrumentelor. Dacă un instrument ar fi util, returnează un `tool_calls` răspuns în loc de un răspuns text |
| **3. Executare locală** | Codul dvs. analizează apelul instrumentului, execută funcția și colectează rezultatul |
| **4. Răspunsul final** | Trimiteți rezultatul instrumentului înapoi modelului, care generează răspunsul final |

> **Punct esențial:** Modelul nu execută niciodată cod. El doar *solicită* apelarea unui instrument. Aplicația dvs. decide dacă să onoreze această solicitare — astfel, păstrați controlul deplin.

---

## Ce modele acceptă apelarea instrumentelor?

Nu toate modelele acceptă apelarea instrumentelor. Catalogul include modele precum `qwen2.5-0.5b`, `qwen3-0.6b` și `phi-4-mini` care declară că acceptă această funcționalitate. Disponibilitatea, capacitățile și dimensiunile descărcărilor pot varia în funcție de variantă și se pot modifica pe măsură ce catalogul este actualizat.

Verificați modelul pe care intenționați să îl utilizați:

```bash
foundry model info qwen2.5-0.5b -o json
```

Căutați `supportsToolCalling` și inspectați varianta selectată înainte de a rula un exemplu. Acest laborator folosește `qwen2.5-0.5b`; chiar și un model compatibil poate produce un apel neașteptat al unui instrument sau poate alege să nu apeleze niciunul.

---

## Obiective de învățare

La finalul acestui laborator, veți putea:

- Explica tiparul de apelare a instrumentelor și importanța acestuia pentru agenții AI
- Defini scheme pentru instrumente folosind formatul de apelare a funcțiilor OpenAI
- Gestiona fluxul conversației cu apeluri de instrumente în mai multe runde
- Executa instrumente local și returna rezultatele modelului
- Alege modelul potrivit pentru scenarii de apelare a instrumentelor

---

## Cerințe preliminare

| Cerință | Detalii |
|-------------|---------|
| **CLI Foundry Local** | Instalat și pe `PATH` ([Partea 1](part1-getting-started.md)) |
| **SDK Foundry Local** | Python, JavaScript sau C# SDK instalat ([Partea 2](part2-foundry-local-sdk.md)) |
| **Un model care acceptă apelarea instrumentelor** | qwen2.5-0.5b (va fi descărcat automat) |

---

## Exerciții

### Exercițiul 1 — Înțelegerea fluxului de apelare a instrumentelor

Înainte de a scrie cod, studiați această diagramă de secvență:

![Diagramă de secvență pentru apelarea instrumentelor](../../../images/tool-calling-sequence.svg)

**Observații esențiale:**

1. Definiți dinainte instrumentele sub formă de obiecte JSON Schema
2. Răspunsul modelului conține `tool_calls` în loc de conținut obișnuit
3. Fiecare apel de instrument are un `id` unic la care trebuie să faceți referire când returnați rezultatele
4. Modelul vede toate mesajele anterioare *precum și* rezultatele instrumentelor atunci când generează răspunsul final
5. Într-un singur răspuns pot apărea mai multe apeluri de instrumente

> **Discuție:** De ce returnează modelul apeluri de instrumente în loc să execute funcțiile direct? Ce avantaje oferă acest lucru din perspectiva securității?

---

### Exercițiul 2 — Definirea schemelor pentru instrumente

Instrumentele sunt definite folosind formatul standard de apelare a funcțiilor OpenAI. Fiecare instrument are nevoie de:

- **`type`**: Întotdeauna `"function"`
- **`function.name`**: Un nume descriptiv pentru funcție (de exemplu, `get_weather`)
- **`function.description`**: O descriere clară — modelul o folosește pentru a decide când să apeleze instrumentul
- **`function.parameters`**: Un obiect JSON Schema care descrie argumentele așteptate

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

> **Bune practici pentru descrierile instrumentelor:**
> - Fiți specifici: „Obține vremea actuală pentru un anumit oraș” este mai bine decât „Obține vremea”
> - Descrieți clar parametrii: modelul citește aceste descrieri pentru a completa valorile potrivite
> - Indicați parametrii obligatorii și pe cei opționali — astfel, modelul poate decide ce să întrebe

---

### Exercițiul 3 — Rularea exemplelor de apelare a instrumentelor

Fiecare exemplu de cod definește două instrumente (`get_weather` și `get_population`), trimite o întrebare care poate declanșa utilizarea instrumentelor, execută local instrumentele solicitate și trimite rezultatul înapoi pentru a obține un răspuns final.

Instrumentele din exemplu returnează **date simulate**: vremea este definită prin valori fixe, iar valorile populației provin dintr-un tabel mic de căutare. Acestea nu contactează un serviciu meteo și nu preiau informații actuale. De asemenea, un model poate refuza să folosească un instrument, poate returna un răspuns gol sau poate da un răspuns final inexact, așadar comparați răspunsul cu rezultatul instrumentului afișat. O solicitare de funcție afișată ca text obișnuit nu este un apel structurat al unui instrument și nu este executată de exemple.

<details>
<summary><strong>🐍 Python</strong></summary>

**Cerințe preliminare:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Rulare:**
```bash
python foundry-local-tool-calling.py
```

> **Depanare:** În Windows, dacă redirecționarea ieșirii produce `UnicodeEncodeError`, rulați `$env:PYTHONIOENCODING = "utf-8"` în PowerShell înainte de a porni exemplul.

**Rezultatul așteptat:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Explicarea codului** (`python/foundry-local-tool-calling.py`):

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

**Cerințe preliminare:**
```bash
cd javascript
npm install
```

**Rulare:**
```bash
node foundry-local-tool-calling.mjs
```

**Rezultatul așteptat:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Explicarea codului** (`javascript/foundry-local-tool-calling.mjs`):

SDK-ul Foundry Local încarcă modelul și pornește serviciul local. Exemplul transmite `model.id` ca `modelId` unui ajutor, care folosește SDK-ul OpenAI pentru a trimite mesajele și definițiile instrumentelor:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Restul exemplului verifică `assistantMessage.tool_calls`, execută fiecare funcție locală solicitată și trimite rezultatele înapoi modelului. Rezultatul variază în funcție de model și de rulare; verificați răspunsul final comparându-l cu rezultatul instrumentului.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Cerințe preliminare:**
```bash
cd csharp
dotnet restore
```

**Rulare:**
```bash
dotnet run toolcall
```

**Rezultatul așteptat:**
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

**Explicarea codului** (`csharp/ToolCalling.cs`):

C# folosește ajutorul `ChatTool.CreateFunctionTool` pentru a defini instrumentele:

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

### Exercițiul 4 — Fluxul conversației cu apeluri de instrumente

Înțelegerea structurii mesajelor este esențială. Iată fluxul complet, cu afișarea tabloului `messages` în fiecare etapă:

**Etapa 1 — Solicitarea inițială:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Etapa 2 — Modelul răspunde cu tool_calls (nu cu conținut):**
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

**Etapa 3 — Adăugați mesajul asistentului ȘI rezultatul instrumentului:**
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

**Etapa 4 — Modelul generează răspunsul final folosind rezultatul instrumentului.**

> **Important:** Valoarea `tool_call_id` din mesajul instrumentului trebuie să corespundă valorii `id` din apelul instrumentului. Astfel asociază modelul rezultatele cu solicitările.

---

### Exercițiul 5 — Apeluri multiple de instrumente

Un model poate solicita mai multe apeluri de instrumente într-un singur răspuns. Încercați să modificați mesajul utilizatorului pentru a declanșa mai multe apeluri:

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

Modelul poate returna două `tool_calls` — unul pentru `get_weather` și unul pentru `get_population`. Exemplul gestionează mai multe apeluri parcurgându-le într-o buclă, însă modelul poate alege să facă mai puține apeluri sau să răspundă direct.

> **Încercați:** Modificați mesajul utilizatorului și rulați din nou exemplul. Apelează modelul ambele instrumente?

---

### Exercițiul 6 — Adăugarea propriului instrument

Extindeți unul dintre exemple cu un instrument nou. De exemplu, adăugați un instrument `get_time` :

1. Definiți schema instrumentului:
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

2. Adăugați logica de execuție:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Adăugați instrumentul la tabloul `tools` și testați cu: „Cât este ceasul în Tokyo?”

> **Provocare:** Adăugați un instrument care efectuează un calcul, de exemplu unul `convert_temperature` care convertește între Celsius și Fahrenheit. Testați-l cu: „Convertește 100°F în Celsius.”

---

### Exercițiul 7 — Compararea clienților locali pentru apelarea instrumentelor

Exemplele Python și JavaScript folosesc SDK-ul OpenAI împreună cu punctul final REST local al Foundry Local. SDK-ul Foundry Local oferă și un API nativ pentru sesiuni, care nu necesită un client HTTP.

Comparați bucla de solicitare și de returnare a rezultatului instrumentului din exemplu cu exemplul JavaScript din [Utilizarea apelării instrumentelor cu Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). În ambele abordări, aplicația dvs. gestionează funcția solicitată și îi returnează rezultatul modelului.

---

### Exercițiul 8 — Înțelegerea tool_choice

Parametrul `tool_choice` solicită modul în care modelul ar trebui să folosească instrumentele:

| Valoare | Comportament |
|-------|-----------|
| `"auto"` | Modelul decide dacă apelează un instrument (implicit) |
| `"none"` | Modelul nu va apela niciun instrument, chiar dacă îi sunt furnizate |
| `"required"` | Solicită cel puțin un apel de instrument (cu cele mai bune eforturi) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Solicită instrumentul numit (cu cele mai bune eforturi) |

Încercați fiecare opțiune în exemplul Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Notă:** Compatibilitatea variază în funcție de model. Opțiunile `"required"` și pentru funcția numită sunt cu cele mai bune eforturi, așadar verificați întotdeauna dacă răspunsul conține apeluri de instrumente înainte de a-l procesa.

---

## Probleme frecvente

| Problemă | Soluție |
|---------|----------|
| Modelul nu apelează niciodată instrumente | Verificați dacă modelul acceptă apelarea instrumentelor și încercați o solicitare care necesită unul dintre instrumentele definite. |
| `tool_call_id` nepotrivire | Folosiți întotdeauna valoarea `id` din răspunsul apelului instrumentului, nu o valoare codificată direct |
| Modelul returnează JSON malformat în `arguments` | Modelele mai mici generează uneori JSON invalid. Încadrați `JSON.parse()` într-un try/catch |
| Modelul apelează un instrument inexistent | Adăugați un gestionar implicit în funcția `execute_tool` funcție |
| Buclă infinită de apelare a instrumentelor | Stabiliți un număr maxim de runde (de exemplu, 5) pentru a preveni buclele necontrolate |

---

## Idei esențiale

1. **Apelarea instrumentelor** permite modelelor să solicite executarea funcțiilor în loc să ghicească răspunsuri
2. Modelul **nu execută niciodată cod**; aplicația dvs. decide ce să ruleze
3. Instrumentele sunt definite ca obiecte **JSON Schema** care urmează formatul de apelare a funcțiilor OpenAI
4. Conversația folosește un tipar **în mai multe runde**: utilizator, apoi asistent (tool_calls), apoi instrument (rezultate), apoi asistent (răspuns final)
5. Verificați întotdeauna dacă modelul și varianta **alese acceptă apelarea instrumentelor**.
6. Folosiți un punct final local compatibil cu OpenAI sau API-ul nativ pentru sesiuni al SDK-ului, pentru a trimite solicitări de apelare a instrumentelor

---

Continuați la [Partea 12: Crearea unei interfețe web pentru Zava Creative Writer](part12-zava-ui.md) pentru a adăuga o interfață web la conducta cu mai mulți agenți, cu transmitere în flux în timp real.

---

[← Partea 10: Modele personalizate](part10-custom-models.md) | [Partea 12: Interfața Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->