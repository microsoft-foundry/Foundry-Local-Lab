![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partea 5: Construirea agenților AI cu Agent Framework

> **Obiectiv:** Construiți un agent cu instrucțiuni și un rol definit, bazat pe un model Foundry Local local.

## Ce este un agent AI?

În Partea 3, ați trimis un prompt unui model. Un agent adaugă instrucțiuni și o modalitate de a executa sarcini folosind acel model: de exemplu, îi puteți cere să acționeze ca un recenzor de cod de ajutor. Unii agenți pot folosi și instrumente sau pot păstra istoricul conversației, dar aceste capabilități trebuie configurate; simplul cuvânt „agent” nu le garantează.

În acest laborator, veți rula un agent, îi veți schimba rolul și veți explora cum să păstrați contextul între schimburile de replici. Modelul generează în continuare răspunsul, așa că verificați rezultatele importante.

![Modelul ChatAgent](../../../translated_images/ro/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) oferă abstracții pentru agenți pentru diferiți furnizori de modele. Python folosește integrarea Foundry Local. C# învelește un client de chat generic compatibil cu OpenAI, direcționat către serviciul local; documentația [ghidului de integrare Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) nu listează în prezent un furnizor .NET nativ. În schimb, exemplul JavaScript implementează un mic **scris manual** `ChatAgent` în jurul clientului OpenAI; nu este o integrare Agent Framework.

| Concept | În acest atelier |
|---------|------------------|
| Client | Conectează agentul la un model local. |
| Instrucțiuni | Descriu rolul și comportamentul dorit. |
| Rulare | Trimite o sarcină și primește un răspuns. |
| Sesiune sau istoric | Păstrează schimburile anterioare când este reutilizat în mod explicit. |

---

## Exerciții

### Exercițiul 1 - Înțelegeți modelul agentului

Un agent combină un client de model cu instrucțiuni și o invocare. Instrucțiunile diferă de mesajul utilizatorului: ele descriu rolul permanent al agentului, în timp ce mesajul utilizatorului îi atribuie o sarcină pentru rularea respectivă.

Luați în considerare un recenzor de cod. Instrucțiunile sale i-ar putea cere să ofere feedback constructiv; mesajul utilizatorului îi furnizează codul de analizat. Cum s-ar putea schimba răspunsul dacă instrucțiunile i-ar cere, în schimb, un rezumat scurt?

### Exercițiul 2 - Rulați exemplul cu un singur agent

Alegeți un limbaj. Prima rulare poate descărca un model și furnizori de execuție, așa că alocați suficient timp și spațiu pe disc. Exemplele folosesc aliasuri diferite: Python folosește `phi-4-mini`; JavaScript și C# folosesc `phi-3.5-mini`. Dacă un alias nu este disponibil, alegeți un model de chat compatibil din `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Folosiți Python 3.11–3.14. Din rădăcina depozitului, configurați mediul atelierului:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Pe macOS sau Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Citiți [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Acesta importă `Agent` din `agent_framework` și `FoundryLocalClient` din `agent_framework.foundry`, creează `FoundryLocalClient(model=alias)`și îl transmite către `Agent(client=client, ...)`. Afișează `result.text`, apoi folosește `agent.run(..., stream=True)` pentru un răspuns transmis în flux. Clientul pregătește modelul și serviciul HTTP local; exemplul închide clientul și managerul la oprire. Consultați [integrarea oficială Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Folosiți Node.js 22 sau o versiune ulterioară. Citiți [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` returnează managerul, care pornește serviciul web. Exemplul încarcă modelul și construiește un client OpenAI folosind adresa URL descoperită, împreună cu `/v1`. Metoda sa `ChatAgent` transmite instrucțiunile, istoricul salvat și mesajul utilizatorului; salvează fiecare schimb de replici într-un tablou păstrat în memorie.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Citiți [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Exemplul pregătește furnizorii de execuție și un model, pornește un serviciu local și creează un client OpenAI `ChatClient` direcționat către adresa URL descoperită a serviciului. `AsAIAgent()` încapsulează clientul respectiv într-un agent Agent Framework `AIAgent`. `RunAsync()` returnează un răspuns; `RunStreamingAsync()` generează actualizări. Proiectul vizează .NET 10 și face referire la `Microsoft.Agents.AI.OpenAI` 1.28.0. Pentru versiunile mai noi, consultați [notele de lansare Agent Framework](https://github.com/microsoft/agent-framework/releases) și [integrarea oficială OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Rezultatul așteptat:** Python și C# afișează o glumă completă și un răspuns transmis în flux. Exemplul JavaScript afișează un singur răspuns complet. Formularea diferă în funcție de model și de rulare.

> **Depanare:** Dacă modelul nu este găsit sau nu se încarcă, verificați aliasurile disponibile și hardware-ul din Părțile 1–2. Verificați versiunile dependențelor în manifestul proiectului ales, în loc să combinați exemple din SDK-uri mai vechi.

### Exercițiul 3 - Schimbați persona

Instrucțiunile contribuie la modelarea răspunsului unui agent. Încercați unul dintre rolurile următoare înlocuind `instructions` textul din exemplul ales:

| Persona | Exemplu de instrucțiuni |
|---------|----------------------|
| Recenzor de cod | „Oferă feedback constructiv despre lizibilitate și corectitudine.” |
| Ghid de călătorie | „Sugerează activități pentru un vizitator și explică pe scurt fiecare alegere.” |
| Tutor socratic | „Ghidează cursantul prin întrebări, în loc să dai răspunsul imediat.” |
| Redactor tehnic | „Explică limpede ideile tehnice și include un exemplu scurt.” |

1. Schimbați promptul utilizatorului pentru a se potrivi rolului.
2. Rulați din nou exemplul și comparați răspunsul cu cel inițial.
3. Faceți instrucțiunile mai specifice și încercați încă o dată.

**Rezultatul așteptat:** Răspunsul ar trebui să reflecte noul rol, deși o instrucțiune nu garantează un rezultat corect sau conform.

### Exercițiul 4 - Păstrați contextul între schimburile de replici

Instrucțiunile unui agent nu înseamnă automat că apelurile independente partajează o conversație. O **sesiune** păstrează contextul unei conversații; reutilizați-o pentru ambele apeluri. Exemplele atelierului cu un singur agent pentru Python și C# nu transmit o sesiune partajată, așa că cele două apeluri nu trebuie prezentate ca o demonstrație de memorie. Pentru acest exercițiu, schimbați instrucțiunile agentului în „Ești un asistent de ajutor” înainte de a înlocui apelurile.

În exemplul Python, după crearea `agent`, înlocuiți blocurile demonstrative fără transmitere în flux și cu transmitere în flux din interiorul `try` cu:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

În exemplul C# , după crearea `joker`, înlocuiți codul începând de la `var prompt` până la ieșirea transmisă în flux cu:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Acestea sunt adăugiri în metodele existente ale exemplului, nu fișiere autonome. În JavaScript, exemplul cu un singur agent păstrează deja `this.history`. Înlocuiți apelul existent `agent.run()` și instrucțiunea de afișare, înainte de curățare, cu:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Ambele apeluri folosesc aceeași instanță de agent. Istoricul acesteia există doar în memorie și se pierde la încheierea procesului.

**Rezultatul așteptat:** Al doilea răspuns poate folosi numele din primul schimb de replici. Dacă nu o face, inspectați mesajele sau sesiunea și încercați din nou; răspunsurile generate nu sunt deterministe. Consultați [conversațiile și memoria Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Exercițiul 5 - Solicitați un rezultat structurat

Cereți agentului să returneze un obiect JSON cu câmpurile `sentiment` și `summary` pentru o propoziție scurtă. Următorul exercițiu Python se bazează pe exemplul existent cu un singur agent: adăugați `import json` lângă importuri, schimbați instrucțiunile agentului în `Return only JSON with string fields sentiment and summary.`și înlocuiți apelurile demonstrative din interiorul `try` cu:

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

În JavaScript sau C#, aplicați aceeași modificare instrucțiunilor și folosiți textul returnat de exemplu cu `JSON.parse` sau `System.Text.Json.JsonDocument.Parse`, respectiv. Gestionați erorile de analizare și verificați dacă ambele câmpuri există și conțin șiruri înainte de a le folosi. Rulați exemplul de mai multe ori și comparați răspunsurile brute dacă validarea eșuează.

**Rezultatul așteptat:** Puteți obține un obiect JSON util, dar instrucțiunile singure nu impun o schemă și nu garantează un răspuns valid. Nu considerați niciodată încrederea declarată de model ca fiind o probabilitate calibrată. Pentru opțiunile acceptate de ieșire structurată, consultați [ghidul de ieșire structurată Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Idei principale

| Concept | Ce ați învățat |
|---------|-----------------|
| Rol | Instrucțiunile ghidează comportamentul, dar nu îl garantează. |
| Framework și cod personalizat | Python și C# folosesc Agent Framework; JavaScript își implementează propriul wrapper. |
| Conversație | Reutilizați o sesiune sau păstrați explicit istoricul pentru a conserva contextul. |
| Ieșire structurată | Analizați și validați rezultatul modelului, chiar și atunci când solicitați JSON. |
| Execuție locală | Foundry Local rulează modelul pe dispozitiv; descărcările inițiale necesită conectivitate. |

## Pașii următori

Continuați cu [Partea 6: Fluxuri de lucru cu mai mulți agenți](part6-multi-agent-workflows.md) pentru a conecta agenți specializați într-un flux de lucru.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->