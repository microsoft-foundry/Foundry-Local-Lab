![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 5: Opbygning af AI-agenter med Agent Framework

> **Mål:** Byg en agent med instruktioner og en defineret rolle, drevet af en lokal Foundry Local-model.

## Hvad er en AI-agent?

I del 3 sendte du en prompt til en model. En agent tilføjer instruktioner og en måde at udføre opgaver på omkring modellen: Du kan for eksempel bede den om at fungere som en hjælpsom kodegennemlæser. Nogle agenter kan også bruge værktøjer eller bevare samtalehistorikken, men disse funktioner skal konfigureres; de følger ikke automatisk med ordet “agent”.

I denne øvelse kører du en agent, ændrer dens rolle og undersøger, hvordan du kan videreføre kontekst mellem ture. Modellen genererer stadig svaret, så kontrollér vigtige resultater.

![ChatAgent-mønster](../../../translated_images/da/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) leverer agentabstraktioner til forskellige modeludbydere. Python bruger integrationen med Foundry Local. C# indpakker en generisk OpenAI-kompatibel chatklient, der peger på den lokale tjeneste; frameworkets [integrationsvejledning til Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) angiver i øjeblikket ikke en indbygget .NET-udbyder. JavaScript-eksemplet implementerer i stedet en lille **håndskrevet** `ChatAgent` omkring OpenAI-klienten; det er ikke en integration med Agent Framework.

| Begreb | I denne workshop |
|---------|------------------|
| Klient | Forbinder agenten med en lokal model. |
| Instruktioner | Beskriver rollen og den ønskede adfærd. |
| Kørsel | Sender en opgave og modtager et svar. |
| Session eller historik | Viderefører tidligere ture, når den genbruges eksplicit. |

---

## Øvelser

### Øvelse 1 – Forstå agentmønstret

En agent kombinerer en modelklient med instruktioner og et kald. Instruktioner adskiller sig fra brugerens besked: De beskriver agentens løbende rolle, mens brugerens besked giver den en opgave i denne kørsel.

Tænk på en kodegennemlæser. Dens instruktioner kan bede om konstruktiv feedback; brugerens besked angiver den kode, der skal gennemgås. Hvordan kunne svaret ændre sig, hvis instruktionerne i stedet bad om et kort resumé?

### Øvelse 2 – Kør eksemplet med én agent

Vælg ét sprog. Første kørsel kan hente en model og eksekveringsudbydere, så afsæt tid og diskplads. Eksemplerne bruger forskellige aliaser: Python bruger `phi-4-mini`; JavaScript og C# bruger `phi-3.5-mini`. Hvis et alias ikke er tilgængeligt, skal du vælge en kompatibel chatmodel fra `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Brug Python 3.11–3.14. Klargør workshopmiljøet fra arkivets rodmappe:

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

Læs [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Den importerer `Agent` fra `agent_framework` og `FoundryLocalClient` fra `agent_framework.foundry`, opretter `FoundryLocalClient(model=alias)`, og videregiver den til `Agent(client=client, ...)`. Den udskriver `result.text`, og bruger derefter `agent.run(..., stream=True)` til et streamet svar. Klienten klargør modellen og den lokale HTTP-tjeneste; eksemplet lukker klienten og manageren ved afslutning. Se den [officielle integration med Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Brug Node.js 22 eller nyere. Læs [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` returnerer manageren, som starter webtjenesten. Eksemplet indlæser modellen og opretter en OpenAI-klient ved hjælp af den fundne URL samt `/v1`. Dens egen `ChatAgent` sender instruktionerne, den gemte historik og brugerens besked; den gemmer hver tur i et array i hukommelsen.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Læs [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Eksemplet klargør eksekveringsudbydere og en model, starter en lokal tjeneste og opretter en OpenAI `ChatClient` der peger på den fundne URL. `AsAIAgent()` indpakker klienten som en Agent Framework-agent `AIAgent`. `RunAsync()` returnerer et svar; `RunStreamingAsync()` giver opdateringer. Projektet er målrettet .NET 10 og refererer til `Microsoft.Agents.AI.OpenAI` 1.28.0. Se [udgivelsesnoterne til Agent Framework](https://github.com/microsoft/agent-framework/releases) og den [officielle OpenAI-integration](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Forventet resultat:** Python og C# udskriver en komplet vittighed og et streamet svar. JavaScript-eksemplet udskriver ét komplet svar. Formuleringen varierer efter model og kørsel.

> **Fejlfinding:** Hvis modellen ikke findes eller ikke kan indlæses, skal du kontrollere de tilgængelige aliaser og hardwaren i del 1–2. Kontrollér afhængighedsversionerne i manifestet for det valgte projekt i stedet for at blande eksempler fra ældre SDK'er.

### Øvelse 3 – Skift persona

Instruktioner hjælper med at forme agentens svar. Prøv en af følgende roller ved at erstatte `instructions` teksten i det valgte eksempel:

| Persona | Eksempel på instruktioner |
|---------|----------------------|
| Kodegennemlæser | “Giv konstruktiv feedback om læsbarhed og korrekthed.” |
| Rejseguide | “Foreslå aktiviteter for en besøgende, og forklar kort hvert valg.” |
| Sokratisk underviser | “Vejled den lærende med spørgsmål i stedet for straks at give svaret.” |
| Teknisk skribent | “Forklar tekniske idéer tydeligt, og medtag et kort eksempel.” |

1. Tilpas brugerprompten til rollen.
2. Kør eksemplet igen, og sammenlign svaret med det oprindelige.
3. Gør instruktionerne mere specifikke, og prøv én gang til.

**Forventet resultat:** Svaret bør afspejle den nye rolle, selvom en instruktion ikke garanterer et korrekt eller regelkonformt output.

### Øvelse 4 – Viderefør kontekst mellem ture

En agents instruktioner betyder ikke automatisk, at uafhængige kald deler en samtale. En **session** bevarer konteksten for en samtale; genbrug den til begge kald. Workshoppens Python- og C# eksempler med én agent videregiver ikke en delt session, så deres to kald bør ikke præsenteres som en demonstration af hukommelse. I denne øvelse skal du ændre agentens instruktioner til “Du er en hjælpsom assistent”, før du erstatter kaldende.

I Python-eksemplet skal du, efter at have oprettet `agent`, erstatte demonstrationsblokkene for ikke-streaming og streaming inde i `try` med:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

I C# eksemplet skal du, efter at have oprettet `joker`, erstatte koden fra `var prompt` til og med streamingoutputtet med:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Dette er tilføjelser i de eksisterende eksempelmetoder, ikke selvstændige filer. JavaScript-eksemplet med én agent bevarer allerede `this.history`. Erstat det eksisterende `agent.run()` kald og udskriftsinstruktionen før oprydningen med:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Begge kald bruger den samme agentinstans. Dens historik findes kun i hukommelsen og går tabt, når processen afsluttes.

**Forventet resultat:** Det andet svar kan bruge navnet fra den første tur. Hvis det ikke gør det, skal du undersøge beskederne eller sessionen og prøve igen; genererede svar er ikke deterministiske. Se [samtaler og hukommelse i Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Øvelse 5 – Anmod om struktureret output

Bed agenten om at returnere et JSON-objekt med felterne `sentiment` og `summary` for en kort sætning. Den følgende Python-øvelse bygger videre på det eksisterende eksempel med én agent: Tilføj `import json` ved importerne, ændr agentens instruktioner til `Return only JSON with string fields sentiment and summary.`, og erstat demonstrationskaldene inde i `try` med:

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

I JavaScript eller C#skal du foretage den samme ændring af instruktionerne og bruge eksemplets returnerede tekst med `JSON.parse` eller `System.Text.Json.JsonDocument.Parse`henholdsvis. Håndtér parsefejl, og kontrollér, at begge felter findes og indeholder strenge, før du bruger dem. Kør eksemplet flere gange, og sammenlign de rå svar, hvis valideringen mislykkes.

**Forventet resultat:** Du kan få et brugbart JSON-objekt, men instruktioner alene håndhæver ikke et skema eller garanterer et gyldigt svar. Behandl aldrig en models egen angivelse af sin sikkerhed som en kalibreret sandsynlighed. Se [vejledningen til struktureret output i Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Vigtigste pointer

| Begreb | Det lærte |
|---------|-----------------|
| Rolle | Instruktioner styrer adfærd, men garanterer den ikke. |
| Framework og brugerdefineret kode | Python og C# bruger Agent Framework; JavaScript implementerer sin egen wrapper. |
| Samtale | Genbrug en session, eller gem historikken eksplicit for at videreføre konteksten. |
| Struktureret output | Fortolk og validér modeloutput, også når der anmodes om JSON. |
| Lokal afvikling | Foundry Local kører modellen på enheden; indledende downloads kræver internetforbindelse. |

## Næste trin

Fortsæt til [Del 6: Arbejdsgange med flere agenter](part6-multi-agent-workflows.md) for at forbinde specialiserede agenter i en pipeline.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->