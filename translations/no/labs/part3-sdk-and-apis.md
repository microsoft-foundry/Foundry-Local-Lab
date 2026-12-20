![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 3: Bruk av Foundry Local SDK med OpenAI

> **Mål:** Koble til en lokal modell og observer en strømmet respons.

## Oversikt

I del 2 så du hvordan Foundry Local SDK klargjør en modell. I denne labøvelsen stiller du modellen et spørsmål gjennom en innebygd økt eller en OpenAI-kompatibel klient.

SDK-et håndterer **kontrollplanet**: for å finne, laste ned og laste inn modellen. For **dataplanet**, kan en OpenAI-klient sende en chatforespørsel til den valgfrie lokale nettjenesten, mens en innebygd økt kjører i prosessen. Velg Python, JavaScript eller C#.

![SDK-arkitektur](../../../translated_images/no/part3-sdk-architecture.9925e51f20a277e5.webp)

## Læringsmål

Når du er ferdig med denne labøvelsen, kan du:

- Klargjøre en modell med Foundry Local SDK.
- Beskrive den valgfrie nettjenesten og den lokale URL-adressen dens.
- Sende en forespørsel om chatfullføring ved hjelp av en innebygd økt eller en OpenAI SDK-klient.
- Forklare forskjellen mellom strømming og mottak av et fullstendig svar.
- Sammenligne innebygd chat i prosessen med OpenAI-kompatibel HTTP.

---

## Forutsetninger

Fullfør [del 1](part1-getting-started.md) og [del 2](part2-foundry-local-sdk.md). Installer Python 3.11–3.14, Node.js 22 eller nyere, eller .NET 10 SDK for sporet du velger. Python-versjonsintervallet dekker også Agent Framework-avhengigheten i kravene til workshopen.

C# prosjektet er rettet mot .NET 10. Se [.NET-livssyklusen](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Du trenger internettilgang for den første nedlastingen av pakker og modeller. Tilgjengelige modeller og maskinvarestøtte varierer. Bruk `foundry model list` for å se aliasene som er tilgjengelige for enheten din.

---

## Labøvelser

### Øvelse 1: Konfigurer miljøet

Bruk avhengighetsmanifestet som følger med eksempelet du har valgt. Da hører den installerte API-en og eksempelet sammen, i stedet for at du blander SDK-generasjoner.

<details>
<summary><b>🐍 Python</b></summary>

Opprett og aktiver et virtuelt miljø fra depotets rotmappe:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS eller Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Den gjeldende Foundry-pakken er `foundry-local-sdk`importert som `foundry_local_sdk`; `openai` tilbyr klienten. Den gamle `foundry_local` importen og `FoundryLocalManager(alias)` oppstartsprosessen er eldre API-er. Se [migreringsveiledningen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Prosjektet installerer `foundry-local-sdk` og `openai`. Filen `package.json` fastsetter SDK-versjonen: sjekk den før du bruker et eksempel fra en annen utgivelse.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Prosjektet bruker Foundry Local- og OpenAI NuGet-pakker. Bruk [gjeldende SDK-prosjektkonfigurasjon](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) for et nytt prosjekt, samt veiledningen for plattformspesifikke kjøringsleverandører. Eldre prosjektfiler som refererer til `0.9.x` WinML-pakken, er utdaterte. Ikke kombiner innstillingene deres med gjeldende SDK-instruksjoner uten å migrere dem.

</details>

### Øvelse 2: Kjør en strømmet chatfullføring

Åpne det fullstendige eksempelet for sporet ditt, og følg disse trinnene før du kjører det:

1. **Initialiser behandleren** og hent en modell etter alias fra katalogen.
2. **Last ned og last inn modellen** slik at den er klar for inferens.
3. **Velg forespørselsmåte:** Python og C# bruker den lokale nettjenesten og en OpenAI-klient. JavaScript oppretter en innebygd `ChatSession`, så nettjenesten startes ikke.
4. **Send en chatfullføring** med den innlastede modellen. Skriv ut hver tekstbit etter hvert som den kommer, og rydd deretter opp.

<details>
<summary><b>🐍 Python – <code>python/foundry-local.py</code></b></summary>

Les [`foundry-local.py`](../../../python/foundry-local.py), og kjør deretter fra `python` mappen:

```bash
python foundry-local.py
```

Se etter `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, og `model.download()` / `model.load()`. Etter `manager.start_web_service()`bygger eksempelet OpenAI-basis-URL-en fra `manager.urls[0]`. API-nøkkelen er en plassholder for dette lokale endepunktet.

</details>

<details>
<summary><b>📘 JavaScript – <code>javascript/foundry-local.mjs</code></b></summary>

Les [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), og kjør deretter fra `javascript` mappen:

```bash
node foundry-local.mjs
```

Behandleren er returverdien fra `FoundryLocalManager.create()`. Eksempelet henter og laster inn en modell gjennom `manager.catalog`, og oppretter deretter en `ChatSession` og en `Request`. Løkken `for await` skriver ut tekstelementer fra `processStreamingRequest()`. Økten, modellen og behandleren ryddes opp i `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Les [`BasicChat.cs`](../../../csharp/BasicChat.cs). Depotets rutingverktøy kjører dette eksempelet fra `csharp` mappen:

```bash
dotnet run chat
```

Følg `CreateAsync`, katalogoppslag, nedlasting og innlasting, og deretter OpenAI- `ChatClient` kallet. Se [det offisielle C# eksempelet med nettserver](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Du skal se et svar på et spørsmål om det gylne snitt. Den nøyaktige formuleringen varierer. Første gang kan det ta tid å laste ned en modell eller kjøringsleverandører. Hvis et alias ikke er tilgjengelig, velger du en annen chatmodell fra katalogen.

> **Feilsøking:** Hvis OpenAI-klienten ikke kan koble til, må du kontrollere at nettjenesten startet før URL-adressen ble lest, og at klienten bruker denne URL-adressen med `/v1`. Ikke bruk en port du bare gjetter deg til. Sammenlign med [de offisielle integrasjonseksemplene](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Hvis omdirigert Python-utdata på Windows gir feilen `UnicodeEncodeError`, angir du `$env:PYTHONIOENCODING = "utf-8"` i PowerShell før du kjører eksempelet. Modellresponser kan inneholde tegn som ikke støttes av terminalens standardkoding.

### Øvelse 3: Eksperimenter med ledetekster

Når eksempelet kjører, kan du endre én ting om gangen og sammenligne resultatene:

1. Endre brukerens spørsmål. Hvilken informasjon trenger modellen for å svare på det?
2. Legg til en systemmelding som beskriver assistentens rolle, og behold deretter det samme brukerspørsmålet.
3. Prøv en fullføring uten strømming: Klienten returnerer hele svaret i stedet for å skrive ut tekstbiter etter hvert som de kommer. Følg [integrasjonsveiledningen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) for språket ditt og den installerte SDK-en.
4. Endre aliaset til en annen tilgjengelig chatmodell. Sammenlign responstid og kvalitet, ikke bare nedlastingsstørrelse.

Et alias er kortnavnet som brukes til oppslag i katalogen; `model.id` identifiserer den valgte varianten. HTTP-klienter bruker denne ID-en i forespørslene sine, mens den innebygde JavaScript-økten opprettes fra modellobjektet.

### Øvelse 4: Prøv innebygd chat

Eksemplene for Python og C# ovenfor bruker et lokalt HTTP-endepunkt. JavaScript-eksempelet bruker innebygd chat, som kjører i prosessen og ikke krever at endepunktet startes. Dette er nyttig når programmet ditt ikke trenger en ekstern HTTP-klient.

API-ene varierer mellom SDK-generasjoner. JavaScript-pakke 2.5.0 støtter `ChatSession`; den eldre, direkte `ChatClient` er avskrevet. Den [innebygde chat-veiledningen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) viser innebygde økter. Bruk det fullstendige eksempelet og avhengighetsversjonene som hører til API-et du velger.

---

## Viktig å huske

| Konsept | Dette har du lært |
|---------|------------------|
| Kontrollplan | Foundry Local klargjør og håndterer modellen. |
| Dataplan | Inferensklienten sender en ledetekst og mottar et svar. |
| Dynamisk endepunkt | Les nettjenestens URL etter oppstart, og bruk den sammen med `/v1`. |
| Strømming | Svaret kommer i tekstbiter i stedet for som én fullstendig melding. |
| Kompatibilitet | Foundry Local støtter OpenAI-kompatible grensesnitt. Enkelte funksjoner og modeller kan variere. |
| Innebygd chat | Inferens i prosessen er et alternativ til en lokal HTTP-klient. |

## Ressurser

- [Gjeldende SDK-referanse](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Veiledning for SDK-migrering](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrasjon for OpenAI-kompatibel inferens](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Innebygde chatfullføringer](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Neste trinn

Fortsett til [Del 4: Bygg en RAG-applikasjon](part4-rag-fundamentals.md) for å lære hvordan du kan forankre svarene fra en lokal modell i dine egne dokumenter.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->