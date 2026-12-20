![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 6: Arbejdsgange med flere agenter

> **Mål:** Forbind specialiserede agenter i en lokal, sekventiel arbejdsgang, og forstå, hvordan information overføres mellem dem.

## Hvorfor flere agenter?

I del 5 gav du én agent en rolle. En arbejdsgang med flere agenter opdeler en større opgave i mindre roller: For eksempel foreslår én agent noter, en anden skriver et udkast, og en tredje gennemgår det.

Denne opdeling gør hvert trin nemmere at kontrollere, men den gør ikke automatisk resultaterne korrekte. Hver agent kan gentage eller introducere fejl, så kontrollér vigtige påstande ved hjælp af pålidelige kilder.

![Arbejdsgang med flere agenter](../../../translated_images/da/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Mønster | Beskrivelse |
|---------|-------------|
| Sekventiel | Outputtet fra ét trin bliver input til det næste. |
| Feedbacksløjfe | Feedback fra en evaluator udløser en revision, der er underlagt en stopregel. |
| Delt model | Agenter bruger den samme lokale model eller det samme slutpunkt, men forskellige instruktioner. Det deler ikke automatisk deres samtalehistorikker. |
| Struktureret overdragelse | En valideret struktur, såsom et JSON-objekt, kan gøre output nemmere at behandle. |

---

## Øvelser

### Øvelse 1 – Kør pipeline med flere agenter

Eksemplerne bruger rækkefølgen Researcher → Writer → Editor. Vælg et sprog, og kør hele eksemplet fra roden af lageret. Førstegangsdownload af modeller og eksekveringsudbydere kan tage tid.

<details>
<summary><strong>🐍 Python</strong></summary>

Konfigurér workshopmiljøet med Python 3.11–3.14:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

På macOS eller Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Læs [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Det opretter tre Agent Framework `Agent` objekter ved hjælp af én `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Læs [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Det bruger tre forekomster af eksemplets egen håndskrevne `ChatAgent`, ikke Microsoft Agent Framework. Forekomsterne deler en OpenAI-klient, der er rettet mod den lokale tjeneste; denne wrapper med flere agenter gemmer ikke samtalehistorik.

Brug Node.js 22 eller nyere som angivet i workshopens `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Læs [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Det bruger `AsAIAgent()` til at oprette tre Agent Framework-agenter fra én lokal OpenAI-chatklient. Projektet er målrettet .NET 10.

</details>

**Forventet resultat:** Programmet udskriver researchnoter, et udkast og en redaktionel vurdering. Python-eksemplet bruger `phi-4-mini`; JavaScript- og C# eksemplerne bruger `phi-3.5-mini`. Output og modeltilgængelighed varierer. Vælg om nødvendigt et andet tilgængeligt chat-alias.

### Øvelse 2 – Følg overdragelserne

Find disse tre kald i dit eksempel, og følg dataene:

1. Den **Researcher** modtager emnet og udarbejder noter.
2. Den **Writer** modtager noterne og skriver et artikeludkast.
3. Den **Editor** modtager både noterne og udkastet og udarbejder en vurdering.

I Python og JavaScript bruger overdragelserne den foregående resultats `.text`; C# interpolerer de returnerede responsobjekter i den næste prompt. Koden kalder udtrykkeligt hver agent i rækkefølge. Selvom Python og C# bruger Agent Framework **agenter**, bygger ingen af disse tre eksempler en Agent Framework-arbejdsgang: rækkefølgen er skrevet direkte i applikationskoden.

**Forventet resultat:** Du kan præcist identificere, hvilken tekst hver agent modtager. Researcher har ikke noget værktøj til websøgning i disse eksempler: dens »research« genereres ud fra modellens eksisterende viden og er ikke verificeret dokumentation. Editor kan sammenligne udkastet med noterne, men kan ikke uafhængigt fastslå, om noterne er sande.

> **Tip:** En vurdering med `ACCEPT` eller `REVISE` er blot genereret tekst her. Eksemplerne udskriver den; de fortolker den ikke, forsøger ikke igen og håndhæver ikke publiceringsregler.

### Øvelse 3 – Tilføj en fjerde agent

Udvid en kopi af det valgte eksempel med en overskriftsforfatter efter editor-kaldet. Giv den instruktioner om at foreslå tre forskellige overskrifter, og send udkastet til den. Brug samme oprettelsesmønster som for de eksisterende agenter: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, eller C# `chatClient.AsAIAgent(...)`.

Indsæt det tilsvarende eksempel efter udskrivningen af Editors vurdering, men før oprydningen. Disse kodestykker bruger de variabler, som eksemplerne allerede har oprettet; de er ikke selvstændige programmer.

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

Behold kodestykket i den eksisterende `try` blok, så klienten stadig er åben.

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

**Forventet resultat:** Det nye trin udskriver forslag til overskrifter baseret på udkastet. I den eksisterende sekvens køres dette uanset Editors vurdering. Hvis det kun skal køres efter godkendelse, skal du implementere og validere den beslutning eksplicit i stedet for at antage, at en tekstvurdering er pålidelig.

Du kan i stedet tilføje en »faktatjekker«, der sammenligner påstande med de angivne noter. Beskriv den som en **konsistenskontrollør** medmindre den har adgang til uafhængige, pålidelige kilder.

### Øvelse 4 – Design en arbejdsgang

Vælg et domæne, og beskriv hver rolles input og output, før du skriver kode:

| Domæne | Eksempel på sekvens |
|--------|------------------|
| Kodegennemgang | Analytiker → Anmelder → Sammenfatter |
| Kundesupport | Klassifikator → Svarer → Kvalitetskontrollør |
| Uddannelse | Quizgenerator → Besvarer → Bedømmer |
| Dataanalyse | Fortolker → Analytiker → Rapportør |

1. Definér tre roller og deres instruktioner.
2. Beslut, hvilke oplysninger der overføres til hvert trin, og hvad der sker, hvis et svar mangler.
3. Implementér en sekventiel version ved hjælp af eksemplet for dit sprog.
4. Tilføj eventuelt en revisionssløjfe med et maksimalt antal forsøg og et tydeligt resultat, når grænsen nås.

**Forventet resultat:** Du kan forklare rækkefølgen af kald, hvilken kontekst hver rolle modtager, og hvornår arbejdsgangen stopper. En feedbacksløjfe er en udvidelse, ikke en funktion, der allerede findes i eksemplet.

---

## Orkestreringsmønstre

### Sekventiel pipeline

![Sekventiel pipeline](../../../translated_images/da/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

I en sekventiel pipeline køres hvert trin efter det foregående. Den er nem at fejlfinde, fordi du kan kontrollere hver overdragelse.

### Feedbacksløjfe

![Feedbacksløjfe](../../../translated_images/da/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

En anmelder kan anmode om et nyt forsøg. Implementér en eksplicit beslutning, en forsøgsgrænse og fejlhåndtering; en models vurdering alene er ikke en pålidelig kontrolmekanisme.

### Delt kontekst

![Delt kontekst](../../../translated_images/da/part6-shared-context.63704188ab4995e4.webp)

En delt klient eller model sparer opsætning, men deler ikke i sig selv samtalehistorikken. Eksemplerne sender udtrykkeligt noter og udkast i prompter. Til større pipelines [sekventiel orkestrering i Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) tilbyder værktøjer til at bygge arbejdsgange; overdragelserne af samtaler adskiller sig fra disse håndskrevne prompter, så læs vejledningen i stedet for at antage, at funktionaliteten er identisk.

---

## Vigtigste pointer

| Begreb | Det har du lært |
|---------|-----------------|
| Specialisering | Instruktioner giver hver agent en særskilt rolle. |
| Overdragelser | Applikationskode sender udvalgte output videre til senere trin. |
| Orkestrering | Eksemplerne kalder agenter sekventielt; de bruger ikke en framework-bygger til arbejdsgange. |
| Verificering | Genereret research og redaktionelle vurderinger kræver uafhængig kontrol. |
| Feedback | Nye forsøg og stopbetingelser skal implementeres eksplicit. |

## Ressourcer

- [Foundry Local-integration til Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [OpenAI-integration til Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sekventiel orkestrering](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Næste trin

Fortsæt til [Del 7: Zava Creative Writer](part7-zava-creative-writer.md) for at udforske en større applikation med flere agenter.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->