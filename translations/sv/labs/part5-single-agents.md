![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 5: Bygg AI-agenter med Agent Framework

> **Mål:** Bygg en agent med instruktioner och en definierad roll, som drivs av en lokal Foundry Local-modell.

## Vad är en AI-agent?

I del 3 skickade du en prompt till en modell. En agent lägger till instruktioner och ett sätt att köra uppgifter med den modellen: du kan till exempel be den att agera som en hjälpsam kodgranskare. Vissa agenter kan också använda verktyg eller bevara konversationshistorik, men de funktionerna måste konfigureras – de följer inte automatiskt av ordet ”agent”.

I den här laborationen kör du en agent, ändrar dess roll och utforskar hur du kan föra med dig kontext mellan turer. Modellen genererar fortfarande svaret, så kontrollera viktiga resultat.

![ChatAgent-mönstret](../../../translated_images/sv/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) tillhandahåller agentabstraktioner för olika modellleverantörer. Python använder dess Foundry Local-integrering. C# omsluter en generisk OpenAI-kompatibel chattklient som pekar på den lokala tjänsten; ramverkets [integreringsguide för Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) listar för närvarande ingen inbyggd .NET-leverantör. JavaScript-exemplet implementerar i stället en liten **egenhändigt skriven** `ChatAgent` kring OpenAI-klienten; det är inte en Agent Framework-integrering.

| Begrepp | I den här workshopen |
|---------|------------------|
| Klient | Ansluter agenten till en lokal modell. |
| Instruktioner | Beskriver rollen och det önskade beteendet. |
| Körning | Skickar en uppgift och tar emot ett svar. |
| Session eller historik | För med sig tidigare turer när den uttryckligen återanvänds. |

---

## Övningar

### Övning 1 – Förstå agentmönstret

En agent kombinerar en modellklient med instruktioner och ett anrop. Instruktionerna skiljer sig från användarmeddelandet: de beskriver agentens fortlöpande roll, medan användarmeddelandet ger den en uppgift för den här körningen.

Tänk dig en kodgranskare. Dess instruktioner kan be den att ge konstruktiv återkoppling, medan användarens meddelande innehåller koden som ska granskas. Hur skulle svaret kunna förändras om instruktionerna i stället bad om en kort sammanfattning?

### Övning 2 – Kör exemplet med en enda agent

Välj ett språk. Första körningen kan hämta en modell och körningsleverantörer, så räkna med att det tar tid och kräver diskutrymme. Exemplen använder olika alias: Python använder `phi-4-mini`; JavaScript och C# använder `phi-3.5-mini`. Om ett alias inte är tillgängligt väljer du en kompatibel chattmodell från `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Använd Python 3.11–3.14. Konfigurera workshopmiljön från lagringsplatsens rotkatalog:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

På macOS eller Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Läs [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Den importerar `Agent` från `agent_framework` och `FoundryLocalClient` från `agent_framework.foundry`, skapar `FoundryLocalClient(model=alias)`, och skickar den till `Agent(client=client, ...)`. Den skriver ut `result.text`, och använder sedan `agent.run(..., stream=True)` för ett strömmat svar. Klienten förbereder modellen och den lokala HTTP-tjänsten; exemplet stänger klienten och hanteraren vid avslut. Se [den officiella Foundry Local-integreringen](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Använd Node.js 22 eller senare. Läs [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` returnerar hanteraren, som startar webbtjänsten. Exemplet läser in modellen och skapar en OpenAI-klient med den identifierade URL:en samt `/v1`. Dess egen `ChatAgent` skickar instruktionerna, den sparade historiken och användarmeddelandet; den sparar varje tur i en minnesbaserad array.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Läs [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Exemplet förbereder körningsleverantörer och en modell, startar en lokal tjänst och skapar en OpenAI-klient `ChatClient` som pekar på den identifierade URL:en. `AsAIAgent()` omsluter den klienten som en Agent Framework-agent `AIAgent`. `RunAsync()` returnerar ett svar; `RunStreamingAsync()` ger uppdateringar. Projektet riktar sig till .NET 10 och refererar till `Microsoft.Agents.AI.OpenAI` 1.28.0. För nyare versioner kan du läsa [versionsinformationen för Agent Framework](https://github.com/microsoft/agent-framework/releases) och den [officiella OpenAI-integreringen](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Förväntat resultat:** Python och C# skriver ut ett fullständigt skämt och ett strömmat svar. JavaScript-exemplet skriver ut ett fullständigt svar. Formuleringen varierar mellan modeller och körningar.

> **Felsökning:** Om modellen inte hittas eller inte kan läsas in kontrollerar du tillgängliga alias och maskinvara i del 1–2. Kontrollera beroendeversionerna i manifestet för det valda projektet i stället för att blanda exempel från äldre SDK:er.

### Övning 3 – Ändra personligheten

Instruktioner hjälper till att forma agentens svar. Prova någon av följande roller genom att ersätta `instructions` texten i det exempel du valt:

| Personlighet | Exempel på instruktioner |
|---------|----------------------|
| Kodgranskare | ”Ge konstruktiv återkoppling om läsbarhet och korrekthet.” |
| Reseguide | ”Föreslå aktiviteter för en besökare och förklara kort varje val.” |
| Sokratisk handledare | ”Vägled eleven med frågor i stället för att genast ge svaret.” |
| Teknisk skribent | ”Förklara tekniska idéer tydligt och ta med ett kort exempel.” |

1. Ändra användarprompten så att den passar rollen.
2. Kör exemplet igen och jämför svaret med det ursprungliga.
3. Gör instruktionerna mer specifika och prova en gång till.

**Förväntat resultat:** Svaret bör återspegla den nya rollen, även om en instruktion inte garanterar ett korrekt eller regelrätt resultat.

### Övning 4 – För vidare kontext mellan turer

En agents instruktioner innebär inte automatiskt att separata anrop delar en konversation. En **session** bevarar kontexten för en konversation; återanvänd den för båda anropen. Workshopens Python- och C# -exempel med en enda agent skickar inte med en gemensam session, så deras två anrop ska inte framställas som en demonstration av minne. Ändra agentens instruktioner till ”Du är en hjälpsam assistent” innan du ersätter anropen i den här övningen.

I Python-exemplet, efter att du har skapat `agent`, ersätter du demonstrationsblocken för anrop utan strömning och med strömning inuti `try` med följande:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

I C# -exemplet, efter att du har skapat `joker`, ersätter du koden från `var prompt` till och med utdata för strömning med följande:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Det här är tillägg i de befintliga exempelfunktionerna, inte fristående filer. JavaScript-exemplet med en enda agent bevarar redan `this.history`. Ersätt dess befintliga `agent.run()` anrop och utskriftssats före rensningen med följande:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Båda anropen använder samma agentinstans. Historiken finns bara i minnet och försvinner när processen avslutas.

**Förväntat resultat:** Det andra svaret kan använda namnet från den första turen. Om det inte gör det kontrollerar du meddelandena eller sessionen och försöker igen; genererade svar är inte deterministiska. Se [konversationer och minne i Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Övning 5 – Begär strukturerade utdata

Be agenten att returnera ett JSON-objekt med fälten `sentiment` och `summary` för en kort mening. Följande Python-övning bygger vidare på det befintliga exemplet med en enda agent: lägg till `import json` nära dess importsatser, ändra agentens instruktioner till `Return only JSON with string fields sentiment and summary.`, och ersätt demonstrationsanropen inuti `try` med följande:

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

I JavaScript eller C#gör du samma ändring i instruktionerna och använder exempelns returnerade text med `JSON.parse` respektive `System.Text.Json.JsonDocument.Parse`. Hantera parsningsfel och kontrollera att båda fälten finns och innehåller strängar innan du använder dem. Kör exemplet flera gånger och jämför råsvaren om valideringen misslyckas.

**Förväntat resultat:** Du kan få ett användbart JSON-objekt, men instruktioner ensamma tillämpar inte ett schema och garanterar inte ett giltigt svar. Behandla aldrig en modells självrapporterade konfidens som en kalibrerad sannolikhet. Information om alternativ för strukturerade utdata som stöds finns i [guiden för strukturerade utdata i Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Viktigaste lärdomarna

| Begrepp | Det här har du lärt dig |
|---------|-----------------|
| Roll | Instruktioner vägleder beteendet men garanterar det inte. |
| Ramverk och egen kod | Python och C# använder Agent Framework; JavaScript implementerar en egen omslutning. |
| Konversation | Återanvänd en session eller bevara historiken uttryckligen för att föra vidare kontext. |
| Strukturerade utdata | Parsa och validera modellens utdata, även när du begär JSON. |
| Lokal körning | Foundry Local kör modellen på enheten; de första nedladdningarna kräver internetanslutning. |

## Nästa steg

Fortsätt till [Del 6: Arbetsflöden med flera agenter](part6-multi-agent-workflows.md) för att koppla samman specialiserade agenter i en pipeline.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->