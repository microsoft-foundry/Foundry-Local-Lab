![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 3: Brug af Foundry Local SDK med OpenAI

> **Mål:** Opret forbindelse til en lokal model, og se et streamet svar.

## Oversigt

I del 2 så du, hvordan Foundry Local SDK klargør en model. I denne øvelse stiller du den et spørgsmål via en indbygget session eller en OpenAI-kompatibel klient.

SDK'et håndterer **kontrolplanet**: at finde, downloade og indlæse modellen. For **dataplanet**, kan en OpenAI-klient sende en chatanmodning til den valgfrie lokale webtjeneste, mens en indbygget session kører i processen. Vælg Python, JavaScript eller C#.

![SDK-arkitektur](../../../translated_images/da/part3-sdk-architecture.9925e51f20a277e5.webp)

## Læringsmål

Når du er færdig med denne øvelse, kan du:

- Klargøre en model med Foundry Local SDK.
- Beskrive den valgfrie webtjeneste og dens lokale URL.
- Sende en anmodning om chatfuldførelse med en indbygget session eller en OpenAI SDK-klient.
- Forklare forskellen på streaming og modtagelse af et komplet svar.
- Sammenligne indbygget chat i processen med OpenAI-kompatibel HTTP.

---

## Forudsætninger

Gennemfør [del 1](part1-getting-started.md) og [del 2](part2-foundry-local-sdk.md). Installer Python 3.11–3.14, Node.js 22 eller nyere eller .NET 10 SDK til det spor, du har valgt. Python-versionerne dækker også Agent Framework-afhængigheden i workshopkravene.

C# projektet målretter .NET 10. Se [.NET-livscyklus](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Du skal have internetadgang til de første pakke- og modeldownloads. Tilgængelige modeller og hardwaresupport varierer; brug `foundry model list` for at se de aliasser, der er tilgængelige på din enhed.

---

## Øvelser

### Øvelse 1: Konfigurer dit miljø

Brug afhængighedsmanifestet, der følger med det eksempel, du har valgt. Så passer den installerede API og eksemplet sammen, uden at du blander SDK-generationer.

<details>
<summary><b>🐍 Python</b></summary>

Opret og aktivér et virtuelt miljø fra roden af repository'et:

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

Den aktuelle Foundry-pakke er `foundry-local-sdk`, importeret som `foundry_local_sdk`; `openai` giver klienten. Den gamle `foundry_local` import og `FoundryLocalManager(alias)` bootstrap er forældede API'er. Se [migrationsvejledningen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Projektet installerer `foundry-local-sdk` og `openai`. Dets `package.json` bestemmer SDK-versionen: kontrollér den, før du bruger et eksempel fra en anden udgivelse.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Projektet bruger Foundry Local- og OpenAI-NuGet-pakker. Brug [den aktuelle SDK-projektkonfiguration](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) og dens vejledning i platformspecifikke eksekveringsudbydere til nye projekter. Ældre projektfiler, der refererer til `0.9.x` WinML-pakken, er forældede; kombiner ikke deres indstillinger med aktuelle SDK-vejledninger uden først at migrere dem.

</details>

### Øvelse 2: Kør en streamet chatfuldførelse

Åbn det komplette eksempel til dit spor, og følg disse trin, før du kører det:

1. **Initialisér manageren** og hent en model efter alias fra dens katalog.
2. **Download og indlæs modellen** så den er klar til inferens.
3. **Vælg anmodningsmetoden:** Python og C# bruger den lokale webtjeneste og en OpenAI-klient. JavaScript opretter en indbygget `ChatSession`, så webtjenesten startes ikke.
4. **Send en chatfuldførelse** med den indlæste model. Udskriv hvert tekststykke, efterhånden som det ankommer, og ryd derefter op.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Læs [`foundry-local.py`](../../../python/foundry-local.py), og kør den derefter fra `python` mappen:

```bash
python foundry-local.py
```

Se efter `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, og `model.download()` / `model.load()`. Efter `manager.start_web_service()`opbygger eksemplet OpenAI-basis-URL'en ud fra `manager.urls[0]`. API-nøglen er en pladsholder til dette lokale slutpunkt.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Læs [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), og kør den derefter fra `javascript` mappen:

```bash
node foundry-local.mjs
```

Manageren er returværdien fra `FoundryLocalManager.create()`. Eksemplet henter og indlæser en model via `manager.catalog`, og opretter derefter en `ChatSession` og en `Request`. Dets `for await` løkke udskriver tekstelementer fra `processStreamingRequest()`. Sessionen, modellen og manageren ryddes op i `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Læs [`BasicChat.cs`](../../../csharp/BasicChat.cs). Repository'ets router kører dette eksempel fra `csharp` mappen:

```bash
dotnet run chat
```

Følg `CreateAsync`, katalogopslag, download og indlæsning, og derefter OpenAI- `ChatClient` kaldet. Se [det officielle C# webservereksempel](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Du bør se et svar på et spørgsmål om det gyldne snit. Den præcise formulering varierer. Første gang kan det tage tid at downloade en model eller eksekveringsudbydere. Hvis et alias ikke er tilgængeligt, skal du vælge en anden chatmodel fra kataloget.

> **Fejlfinding:** Hvis OpenAI-klienten ikke kan oprette forbindelse, skal du kontrollere, at webtjenesten blev startet, før dens URL blev læst, og at klienten bruger denne URL med `/v1`. Gæt ikke på en port. Sammenlign den aktuelle konfiguration og registrering af udbydere med [de officielle integrationseksempler](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

På Windows skal du, hvis omdirigeret Python-output udløser `UnicodeEncodeError`, angive `$env:PYTHONIOENCODING = "utf-8"` i PowerShell, før du kører eksemplet. Modelsvaret kan indeholde tegn, der ikke findes i terminalens standardkodning.

### Øvelse 3: Eksperimentér med prompts

Når eksemplet kører, kan du ændre én ting ad gangen og sammenligne resultaterne:

1. Ændr brugerens spørgsmål. Hvilke oplysninger skal modellen bruge for at besvare det?
2. Tilføj en systemmeddelelse, der beskriver assistentens rolle, og behold derefter det samme brugerspørgsmål.
3. Prøv en fuldførelse uden streaming: klienten returnerer hele svaret i stedet for at udskrive tekststykker, efterhånden som de ankommer. Følg [integrationsvejledningen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) for dit sprog og den installerede SDK.
4. Skift alias til en anden tilgængelig chatmodel. Sammenlign svartid og kvalitet, ikke kun downloadstørrelse.

Et alias er det korte navn, der bruges til opslag i kataloget; `model.id` identificerer den valgte variant. HTTP-klienter bruger dette ID i deres anmodninger, mens JavaScripts indbyggede session oprettes ud fra modelobjektet.

### Øvelse 4: Prøv indbygget chat

Python- og C# eksemplerne ovenfor bruger et lokalt HTTP-slutpunkt. JavaScript-eksemplet bruger indbygget chat, der kører i processen og ikke kræver, at slutpunktet startes. Det er nyttigt, når dit program ikke har brug for en ekstern HTTP-klient.

API'erne varierer mellem SDK-generationer. JavaScript-pakke 2.5.0 understøtter `ChatSession`; dens ældre direkte `ChatClient` er forældet. Den [indbyggede chatvejledning](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) viser indbyggede sessioner. Brug det komplette eksempel og de afhængighedsversioner, der hører til den API, du vælger.

---

## Vigtigste pointer

| Begreb | Det, du har lært |
|---------|------------------|
| Kontrolplan | Foundry Local klargør og administrerer modellen. |
| Dataplan | Inferensklienten sender en prompt og modtager et svar. |
| Dynamisk slutpunkt | Læs tjenestens URL efter opstart, og brug den sammen med `/v1`. |
| Streaming | Et svar ankommer i tekststykker i stedet for som én komplet meddelelse. |
| Kompatibilitet | Foundry Local understøtter OpenAI-kompatible grænseflader; de enkelte funktioner og modeller kan variere. |
| Indbygget chat | Inferens i processen er et alternativ til en lokal HTTP-klient. |

## Ressourcer

- [Aktuel SDK-reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Vejledning til SDK-migrering](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integration af OpenAI-kompatibel inferens](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Indbyggede chatfuldførelser](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Næste trin

Fortsæt til [Del 4: Byg en RAG-applikation](part4-rag-fundamentals.md) for at lære, hvordan du forankrer en lokal models svar i dine egne dokumenter.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->