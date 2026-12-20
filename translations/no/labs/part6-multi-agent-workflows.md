![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 6: Arbeidsflyter med flere agenter

> **Mål:** Koble spesialiserte agenter sammen i en lokal, sekvensiell arbeidsflyt, og forstå hvordan informasjon sendes mellom dem.

## Hvorfor flere agenter?

I del 5 ga du én agent en rolle. En arbeidsflyt med flere agenter deler en større oppgave inn i mindre roller: For eksempel foreslår én agent notater, en annen skriver et utkast, og en tredje gjennomgår det.

Denne oppdelingen gjør hvert trinn enklere å undersøke, men den gjør ikke resultatene automatisk nøyaktige. Hver agent kan gjenta eller innføre feil, så kontroller viktige påstander mot pålitelige kilder.

![Arbeidsflyt med flere agenter](../../../translated_images/no/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Mønster | Beskrivelse |
|---------|-------------|
| Sekvensiell | Resultatet fra ett trinn blir inndata til det neste. |
| Tilbakemeldingssløyfe | Tilbakemeldinger fra en evaluator utløser en ny versjon, underlagt en stoppregel. |
| Delt modell | Agentene bruker samme lokale modell eller endepunkt, men ulike instruksjoner. Dette deler ikke automatisk samtalehistorikken deres. |
| Strukturert overlevering | En validert struktur, for eksempel et JSON-objekt, kan gjøre det enklere å behandle utdata. |

---

## Øvelser

### Øvelse 1 – Kjør fleragent-pipelinen

Eksemplene bruker sekvensen Researcher → Writer → Editor. Velg et språk og kjør hele eksemplet fra repository-roten. Nedlasting av modell og kjøringsleverandør kan ta tid første gang.

<details>
<summary><strong>🐍 Python</strong></summary>

Konfigurer verkstedmiljøet med Python 3.11–3.14:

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

Les [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Det oppretter tre Agent Framework `Agent` -objekter som bruker én `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Les [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Det bruker tre forekomster av eksemplets egenhåndsskrevne `ChatAgent`, ikke Microsoft Agent Framework. Forekomstene deler en OpenAI-klient som peker på den lokale tjenesten. Denne fleragent-wrapperen beholder ikke samtalehistorikk.

Bruk Node.js 22 eller nyere, som angitt i verkstedets `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Les [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Det bruker `AsAIAgent()` til å opprette tre Agent Framework-agenter fra én lokal OpenAI-chatklient. Prosjektet er rettet mot .NET 10.

</details>

**Forventet resultat:** Programmet skriver ut forskningsnotater, et utkast og en redaksjonell vurdering. Python-eksemplet bruker `phi-4-mini`; JavaScript- og C# -eksemplene bruker `phi-3.5-mini`. Utdata og tilgjengelige modeller varierer. Velg et annet tilgjengelig chat-alias ved behov.

### Øvelse 2 – Følg overleveringene

Finn disse tre kallene i eksemplet ditt, og følg dataene:

1. Den **Researcher** mottar temaet og lager notater.
2. Den **Writer** mottar notatene og skriver et utkast til en artikkel.
3. Den **Editor** mottar både notatene og utkastet og lager en vurdering.

I Python og JavaScript bruker overleveringene `.text`fra det foregående resultatet; C# interpolerer de returnerte svarobjektene inn i neste ledetekst. Koden kaller hver agent eksplisitt i rekkefølge. Selv om Python og C# bruker Agent Framework **agenter**, bygger ingen av disse tre eksemplene en Agent Framework-arbeidsflyt: sekvenseringen er håndskrevet applikasjonskode.

**Forventet resultat:** Du kan identifisere nøyaktig hvilken tekst hver agent mottar. Researcher har ikke noe nettsøkeverktøy i disse eksemplene: «forskningen» genereres fra modellens eksisterende kunnskap, og er ikke verifiserte bevis. Editor kan sammenligne utkastet med notatene, men kan ikke uavhengig fastslå at notatene er sanne.

> **Tips:** En vurdering som `ACCEPT` eller `REVISE` er bare generert tekst her. Eksemplene skriver den ut; de analyserer den ikke, prøver ikke på nytt og håndhever ikke publiseringsregler.

### Øvelse 3 – Legg til en fjerde agent

Utvid en kopi av eksemplet du valgte, med en overskriftsskribent etter kallet til Editor. Be den foreslå tre ulike overskrifter, og gi den utkastet. Bruk samme opprettingsmønster som for de eksisterende agentene: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, eller C# `chatClient.AsAIAgent(...)`.

Sett inn det tilsvarende eksemplet etter at vurderingen fra Editor er skrevet ut, men før oppryddingen. Disse kodebitene bruker variablene som allerede er opprettet i eksemplene; de er ikke frittstående programmer.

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

Plasser kodebiten i den eksisterende `try` blokken, slik at klienten fortsatt er åpen.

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

**Forventet resultat:** Det nye trinnet skriver ut forslag til overskrifter basert på utkastet. I den eksisterende sekvensen kjøres dette uavhengig av vurderingen fra Editor. Hvis du bare vil kjøre det ved godkjenning, må du implementere og validere avgjørelsen eksplisitt i stedet for å anta at en tekstlig vurdering er pålitelig.

Du kan i stedet legge til en «faktasjekker» som sammenligner påstander med oppgitte notater. Beskriv den som en **konsistenskontroll** med mindre den har tilgang til uavhengige, pålitelige kilder.

### Øvelse 4 – Utform en arbeidsflyt

Velg et domene og beskriv inndataene og utdataene til hver rolle før du skriver kode:

| Domene | Eksempel på sekvens |
|--------|------------------|
| Kodegjennomgang | Analytiker → Gjennomleser → Oppsummerer |
| Kundestøtte | Klassifiserer → Svarer → Kvalitetskontrollør |
| Utdanning | Quizgenerator → Besvarer → Sensor |
| Dataanalyse | Fortolker → Analytiker → Rapportør |

1. Definer tre roller og instruksjonene deres.
2. Bestem hvilken informasjon som sendes til hvert trinn, og hva som skjer hvis et svar mangler.
3. Implementer en sekvensiell versjon ved å bruke eksemplet for språket ditt.
4. Legg eventuelt til en revisjonssløyfe med et maksimalt antall forsøk og et tydelig resultat når grensen nås.

**Forventet resultat:** Du kan forklare rekkefølgen på kallene, konteksten hver rolle mottar, og når arbeidsflyten stopper. Å legge til en tilbakemeldingssløyfe er en utvidelse, ikke en funksjon som allerede finnes i eksemplet.

---

## Orkestreringsmønstre

### Sekvensiell pipeline

![Sekvensiell pipeline](../../../translated_images/no/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

I en sekvensiell pipeline kjøres hvert trinn etter det forrige. Dette er enkelt å feilsøke fordi du kan undersøke hver overlevering.

### Tilbakemeldingssløyfe

![Tilbakemeldingssløyfe](../../../translated_images/no/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

En gjennomleser kan be om et nytt forsøk. Implementer en eksplisitt avgjørelse, en forsøksgrense og feilhåndtering. En vurdering fra en modell alene er ikke en pålitelig kontrollmekanisme.

### Delt kontekst

![Delt kontekst](../../../translated_images/no/part6-shared-context.63704188ab4995e4.webp)

En delt klient eller modell sparer oppsett, men deler ikke i seg selv samtalehistorikk. Eksemplene sender notater og utkast eksplisitt i ledetekstene. For større pipelines [sekvensiell orkestrering i Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) tilbyr arbeidsflytbyggere; overlevering av samtaler der fungerer annerledes enn i disse håndskrevne ledetekstene, så se veiledningen i stedet for å anta at oppførselen er identisk.

---

## Viktig å huske

| Konsept | Dette lærte du |
|---------|-----------------|
| Spesialisering | Instruksjoner gir hver agent en egen rolle. |
| Overleveringer | Applikasjonskode sender utvalgte resultater videre til senere trinn. |
| Orkestrering | Eksemplene kaller agentene sekvensielt; de bruker ikke en rammeverksbasert arbeidsflytbygger. |
| Verifisering | Generert forskning og redaksjonelle vurderinger krever uavhengig kontroll. |
| Tilbakemelding | Nye forsøk og stoppbetingelser må implementeres eksplisitt. |

## Ressurser

- [Foundry Local-integrasjon for Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [OpenAI-integrasjon for Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sekvensiell orkestrering](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Neste steg

Fortsett til [Del 7: Zava Creative Writer](part7-zava-creative-writer.md) for å utforske en større applikasjon med flere agenter.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->