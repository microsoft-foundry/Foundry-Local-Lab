![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 3: Använda Foundry Local SDK med OpenAI

> **Mål:** Anslut till en lokal modell och observera ett strömmande svar.

## Översikt

I del 2 upptäckte du hur Foundry Local SDK förbereder en modell. I den här labben ställer du en fråga till den via en inbyggd session eller en OpenAI-kompatibel klient.

SDK:t hanterar **kontrollplanet**: för att hitta, ladda ned och läsa in modellen. För **dataplanet**, kan en OpenAI-klient skicka en chattförfrågan till den valfria lokala webbtjänsten, medan en inbyggd session körs i processen. Välj Python, JavaScript eller C##.

![SDK-arkitektur](../../../translated_images/sv/part3-sdk-architecture.9925e51f20a277e5.webp)

## Lärandemål

När du är klar med den här labben kommer du att kunna:

- Förbereda en modell med Foundry Local SDK.
- Beskriva den valfria webbtjänsten och dess lokala URL.
- Skicka en begäran om chattkomplettering med en inbyggd session eller en OpenAI SDK-klient.
- Förklara hur strömning skiljer sig från att ta emot ett komplett svar.
- Jämföra inbyggd chatt i processen med OpenAI-kompatibel HTTP.

---

## Förkunskaper

Slutför [del 1](part1-getting-started.md) och [del 2](part2-foundry-local-sdk.md). Installera Python 3.11–3.14, Node.js 22 eller senare, eller .NET 10 SDK för det spår du valt. Python-intervallet omfattar även beroendet Agent Framework i workshopens krav.

C#-# projektet använder .NET 10. Se [.NETs livscykel](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Du behöver internetåtkomst för att ladda ned paket och modeller första gången. Modelltillgänglighet och maskinvarustöd varierar; använd `foundry model list` för att se vilka alias som är tillgängliga för din enhet.

---

## Labövningar

### Övning 1: Konfigurera din miljö

Använd beroendemanifestet som hör till det exempel du valt. Då hålls det installerade API:t och exemplet ihop, i stället för att blanda SDK-generationer.

<details>
<summary><b>🐍 Python</b></summary>

Skapa och aktivera en virtuell miljö från lagringsplatsens rot:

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

Det aktuella Foundry-paketet är `foundry-local-sdk`, importerat som `foundry_local_sdk`; `openai` tillhandahåller klienten. De äldre `foundry_local` import- och `FoundryLocalManager(alias)` bootstrap-API:erna är föråldrade. Se [migreringsguiden](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Projektet installerar `foundry-local-sdk` och `openai`. Dess `package.json` avgör SDK-versionen: kontrollera den innan du använder ett exempel från en annan version.

</details>

<details>
<summary><b>💜 C##</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Projektet använder Foundry Local- och OpenAI NuGet-paket. För ett nytt projekt använder du [den aktuella SDK-projektkonfigurationen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) och dess vägledning för plattformsspecifika körningsprovidrar. Äldre projektfiler som refererar till `0.9.x` WinML-paketet är föråldrade. Blanda inte deras inställningar med aktuella SDK-instruktioner utan att migrera dem.

</details>

### Övning 2: Kör en strömmande chattkomplettering

Öppna det kompletta exemplet för ditt spår och följ stegen innan du kör det:

1. **Initiera hanteraren** och hämta en modell med ett alias från dess katalog.
2. **Ladda ned och läs in modellen** så att den är redo för inferens.
3. **Välj sökväg för begäran:** Python och C## använder den lokala webbtjänsten och en OpenAI-klient. JavaScript skapar en inbyggd `ChatSession`, så webbtjänsten startas inte.
4. **Skicka en chattkomplettering** med den inlästa modellen. Skriv ut varje textdel när den kommer och städa sedan upp.

<details>
<summary><b>🐍 Python – <code>python/foundry-local.py</code></b></summary>

Läs [`foundry-local.py`](../../../python/foundry-local.py)och kör sedan filen från `python` katalogen:

```bash
python foundry-local.py
```

Håll utkik efter `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, och `model.download()` / `model.load()`. Efter `manager.start_web_service()`bygger exemplet OpenAI-bas-URL:en från `manager.urls[0]`. API-nyckeln är en platshållare för den här lokala slutpunkten.

</details>

<details>
<summary><b>📘 JavaScript – <code>javascript/foundry-local.mjs</code></b></summary>

Läs [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)och kör sedan filen från `javascript` katalogen:

```bash
node foundry-local.mjs
```

Hanteraren är returvärdet från `FoundryLocalManager.create()`. Exemplet hämtar och läser in en modell via `manager.catalog`och skapar sedan en `ChatSession` och en `Request`. Dess `for await` loop skriver ut textobjekt från `processStreamingRequest()`. Sessionen, modellen och hanteraren städas upp i `finally`.

</details>

<details>
<summary><b>💜 C## - <code>csharp/BasicChat.cs</code></b></summary>

Läs [`BasicChat.cs`](../../../csharp/BasicChat.cs). Lagringsplatsens router kör det här exemplet från `csharp` katalogen:

```bash
dotnet run chat
```

Följ `CreateAsync`, katalogsökning, nedladdning och inläsning, och sedan OpenAI- `ChatClient` anropet. Ett annat aktuellt exempel finns i [det officiella C#-# webbserverexemplet](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Du bör få ett svar på en fråga om det gyllene snittet. Den exakta formuleringen varierar. Första gången kan det ta tid att ladda ned en modell eller körningsprovidrar. Om ett alias inte är tillgängligt väljer du en annan chattmodell från katalogen.

> **Felsökning:** Om OpenAI-klienten inte kan ansluta kontrollerar du att webbtjänsten startade innan dess URL lästes in och att klienten använder den URL:en med `/v1`. Gissa inte en port. Jämför [de officiella integreringsexemplen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

för aktuell konfiguration och registrering av providrar. I Windows kan omdirigerad Python-utdata ge felet `UnicodeEncodeError`. Ange `$env:PYTHONIOENCODING = "utf-8"` i PowerShell innan du kör exemplet. Modellsvar kan innehålla tecken som inte stöds av terminalens standardkodning.

### Övning 3: Experimentera med promptar

När exemplet körs ändrar du en sak i taget och jämför resultaten:

1. Ändra användarfrågan. Vilken information behöver modellen för att kunna besvara den?
2. Lägg till ett systemmeddelande som beskriver assistentens roll och behåll sedan samma användarfråga.
3. Prova en komplettering utan strömning: klienten returnerar hela svaret i stället för att skriva ut delar allt eftersom de kommer. Följ [integreringsguiden](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) för ditt språk och den SDK-version du har installerat.
4. Ändra aliaset till en annan tillgänglig chattmodell. Jämför svarstid och kvalitet, inte bara nedladdningsstorlek.

Ett alias är det kortnamn som används för att söka i katalogen; `model.id` identifierar den valda varianten. HTTP-klienter använder det ID:t i sina begäranden, medan den inbyggda JavaScript-sessionen skapas från modellobjektet.

### Övning 4: Prova inbyggd chatt

Exemplen i Python och C## ovan använder en lokal HTTP-slutpunkt. JavaScript-exemplet använder inbyggd chatt, som körs i processen och inte kräver att slutpunkten startas. Det är användbart när programmet inte behöver en extern HTTP-klient.

API:erna skiljer sig mellan SDK-generationerna. JavaScript-paket 2.5.0 stöder `ChatSession`; dess äldre direkta `ChatClient` är föråldrat. I [guiden för inbyggd chatt](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) visas inbyggda sessioner. Använd det kompletta exemplet och de beroendeversioner som hör till det API du väljer.

---

## Viktiga slutsatser

| Begrepp | Vad du har lärt dig |
|---------|------------------|
| Kontrollplan | Foundry Local förbereder och hanterar modellen. |
| Dataplan | Inferensklienten skickar en prompt och tar emot ett svar. |
| Dynamisk slutpunkt | Läs av tjänstens URL efter start och använd den med `/v1`. |
| Strömning | Ett svar kommer i delar i stället för som ett enda komplett meddelande. |
| Kompatibilitet | Foundry Local stöder OpenAI-kompatibla gränssnitt; enskilda funktioner och modeller kan skilja sig åt. |
| Inbyggd chatt | Inferens i processen är ett alternativ till en lokal HTTP-klient. |

## Resurser

- [Aktuell SDK-referens](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK-migreringsguide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrering för OpenAI-kompatibel inferens](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Inbyggda chattkompletteringar](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Nästa steg

Fortsätt till [Del 4: Bygga ett RAG-program](part4-rag-fundamentals.md) för att lära dig hur du förankrar en lokal modells svar i dina egna dokument.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->