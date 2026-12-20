![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 5: Bygge AI-agenter med Agent Framework

> **Mål:** Bygg en agent med instruksjoner og en definert rolle, drevet av en lokal Foundry Local-modell.

## Hva er en AI-agent?

I del 3 sendte du en ledetekst til en modell. En agent legger til instruksjoner og en måte å utføre oppgaver på rundt denne modellen: Du kan for eksempel be den om å opptre som en hjelpsom kodegjennomleser. Noen agenter kan også bruke verktøy eller vedlikeholde samtalehistorikk, men disse funksjonene må konfigureres; de følger ikke automatisk med ordet «agent».

I denne øvingen kjører du en agent, endrer rollen dens og utforsker hvordan kontekst kan videreføres mellom turer. Modellen genererer fortsatt svaret, så kontroller viktige resultater.

![ChatAgent-mønsteret](../../../translated_images/no/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) tilbyr agentabstraksjoner for ulike modelltilbydere. Python bruker Foundry Local-integrasjonen. C# pakker inn en generisk OpenAI-kompatibel chatklient som peker mot den lokale tjenesten; rammeverkets [integrasjonsveiledning for Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) oppgir for øyeblikket ikke en innebygd .NET-leverandør. JavaScript-eksemplet implementerer i stedet en liten, **håndskrevet** `ChatAgent` rundt OpenAI-klienten; dette er ikke en Agent Framework-integrasjon.

| Begrep | I denne workshopen |
|---------|------------------|
| Klient | Kobler agenten til en lokal modell. |
| Instruksjoner | Beskriver rollen og ønsket atferd. |
| Kjøring | Sender en oppgave og mottar et svar. |
| Økt eller historikk | Viderefører tidligere turer når den brukes på nytt eksplisitt. |

---

## Øvelser

### Øvelse 1 – Forstå agentmønsteret

En agent kombinerer en modellklient med instruksjoner og et kall. Instruksjoner er noe annet enn brukermeldingen: De beskriver agentens vedvarende rolle, mens brukermeldingen gir den en oppgave for denne kjøringen.

Tenk på en kodegjennomleser. Instruksjonene kan be om konstruktive tilbakemeldinger, mens brukerens melding inneholder koden som skal gjennomgås. Hvordan kan svaret endre seg hvis instruksjonene i stedet ber om et kort sammendrag?

### Øvelse 2 – Kjør eksemplet med én agent

Velg ett språk. Første kjøring kan laste ned en modell og kjøretidsleverandører, så beregn tid og diskplass. Eksemplene bruker ulike aliaser: Python bruker `phi-4-mini`; JavaScript og C# bruker `phi-3.5-mini`. Hvis et alias ikke er tilgjengelig, velger du en kompatibel chatmodell fra `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Bruk Python 3.11–3.14. Konfigurer workshopmiljøet fra rotmappen til repositoriet:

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

Les [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Den importerer `Agent` fra `agent_framework` og `FoundryLocalClient` fra `agent_framework.foundry`, oppretter `FoundryLocalClient(model=alias)`, og sender den til `Agent(client=client, ...)`. Den skriver ut `result.text`, og bruker deretter `agent.run(..., stream=True)` for et strømmet svar. Klienten klargjør modellen og den lokale HTTP-tjenesten; eksemplet lukker klienten og administratoren ved avslutning. Se [den offisielle integrasjonen for Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Bruk Node.js 22 eller nyere. Les [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` returnerer administratoren, som starter webtjenesten. Eksemplet laster modellen og oppretter en OpenAI-klient ved hjelp av den oppdagede URL-en, pluss `/v1`. Eksempellets egen `ChatAgent` sender instruksjonene, den lagrede historikken og brukermeldingen; den lagrer hver tur i en matrise i minnet.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Les [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Eksemplet klargjør kjøretidsleverandører og en modell, starter en lokal tjeneste og oppretter en OpenAI `ChatClient` som peker mot den oppdagede URL-en. `AsAIAgent()` pakker inn denne klienten som en Agent Framework `AIAgent`. `RunAsync()` returnerer et svar; `RunStreamingAsync()` gir oppdateringer. Prosjektet retter seg mot .NET 10 og refererer til `Microsoft.Agents.AI.OpenAI` 1.28.0. For nyere versjoner kan du sjekke [versjonsmerknadene for Agent Framework](https://github.com/microsoft/agent-framework/releases) og den [offisielle OpenAI-integrasjonen](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Forventet resultat:** Python og C# skriver ut en fullstendig vits og et strømmet svar. JavaScript-eksemplet skriver ut ett fullstendig svar. Ordlyden varierer mellom modeller og kjøringer.

> **Feilsøking:** Hvis modellen ikke blir funnet eller ikke kan lastes inn, kontroller tilgjengelige aliaser og maskinvare i del 1–2. Kontroller avhengighetsversjonene i manifestet til det valgte prosjektet i stedet for å blande eksempler fra eldre SDK-er.

### Øvelse 3 – Endre personaen

Instruksjoner bidrar til å forme agentens svar. Prøv en av følgende roller ved å erstatte `instructions` teksten i eksemplet du har valgt:

| Persona | Eksempel på instruksjoner |
|---------|----------------------|
| Kodegjennomleser | «Gi konstruktive tilbakemeldinger om lesbarhet og korrekthet.» |
| Reiseguide | «Foreslå aktiviteter for en besøkende, og forklar kort hvert valg.» |
| Sokratisk veileder | «Veiled den lærende med spørsmål i stedet for å gi svaret med én gang.» |
| Teknisk skribent | «Forklar tekniske ideer tydelig, og ta med et kort eksempel.» |

1. Endre brukerledeteksten så den passer til rollen.
2. Kjør eksemplet på nytt, og sammenlign svaret med det opprinnelige.
3. Gjør instruksjonene mer spesifikke, og prøv én gang til.

**Forventet resultat:** Svaret bør gjenspeile den nye rollen, selv om en instruksjon ikke garanterer at resultatet er korrekt eller følger instruksjonene.

### Øvelse 4 – Videreføre kontekst mellom turer

Agentens instruksjoner betyr ikke automatisk at uavhengige kall deler en samtale. En **økt** holder på konteksten for en samtale; bruk den på nytt i begge kallene. Workshoppens Python- og C# eksempler med én agent sender ikke med en delt økt, så de to kallene deres bør ikke presenteres som en demonstrasjon av minne. I denne øvelsen endrer du agentens instruksjoner til «Du er en hjelpsom assistent» før du erstatter kallene.

I Python-eksemplet erstatter du, etter at du har opprettet `agent`, demonstrasjonsblokkene for svar uten strømming og med strømming inni `try` med følgende:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

I C# eksemplet erstatter du, etter at du har opprettet `joker`, koden fra `var prompt` til og med utdataene fra strømmingen med følgende:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Dette er tillegg i de eksisterende eksempelmetodene, ikke frittstående filer. JavaScript-eksemplet med én agent beholder allerede `this.history`. Erstatt det eksisterende `agent.run()` kallet og utskriftssetningen før opprydding med følgende:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Begge kallene bruker samme agentinstans. Historikken finnes bare i minnet og går tapt når prosessen avsluttes.

**Forventet resultat:** Det andre svaret kan bruke navnet fra den første turen. Hvis det ikke gjør det, undersøk meldingene eller økten og prøv igjen; genererte svar er ikke deterministiske. Se [samtaler og minne i Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Øvelse 5 – Be om strukturert utdata

Be agenten om å returnere et JSON-objekt med feltene `sentiment` og `summary` for en kort setning. Følgende Python-øvelse bygger videre på det eksisterende eksemplet med én agent: legg til `import json` blant importene, endre agentinstruksjonene til `Return only JSON with string fields sentiment and summary.`og erstatt demonstrasjonskallene inni `try` med følgende:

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

I JavaScript eller C#gjør du den samme endringen i instruksjonene og bruker den returnerte teksten fra eksemplet med `JSON.parse` eller `System.Text.Json.JsonDocument.Parse`, henholdsvis. Håndter analysefeil, og kontroller at begge feltene finnes og inneholder strenger før du bruker dem. Kjør eksemplet flere ganger, og sammenlign råsvarene hvis valideringen mislykkes.

**Forventet resultat:** Du kan få et nyttig JSON-objekt, men instruksjoner alene håndhever ikke et skjema eller garanterer et gyldig svar. Behandle aldri modellens egenrapporterte konfidens som en kalibrert sannsynlighet. Se [veiledningen for strukturert utdata i Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Viktig lærdom

| Begrep | Dette har du lært |
|---------|-----------------|
| Rolle | Instruksjoner veileder atferd, men garanterer den ikke. |
| Rammeverk og egen kode | Python og C# bruker Agent Framework; JavaScript implementerer sin egen innpakning. |
| Samtale | Bruk en økt på nytt eller behold historikken eksplisitt for å videreføre konteksten. |
| Strukturert utdata | Analyser og valider modellutdata, selv når du ber om JSON. |
| Lokal kjøring | Foundry Local kjører modellen på enheten; de første nedlastingene krever nettilkobling. |

## Neste steg

Fortsett til [Del 6: Arbeidsflyter med flere agenter](part6-multi-agent-workflows.md) for å koble spesialiserte agenter sammen i en arbeidsflyt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->