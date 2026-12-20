![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 6: arbetsflöden med flera agenter

> **Mål:** Koppla samman specialiserade agenter i ett lokalt, sekventiellt arbetsflöde och förstå hur information överförs mellan dem.

## Varför flera agenter?

I del 5 gav du en agent en roll. Ett arbetsflöde med flera agenter delar upp en större uppgift i mindre roller: till exempel föreslår en agent anteckningar, en annan skriver ett utkast och en tredje granskar det.

Den här uppdelningen gör varje steg lättare att granska, men den gör inte resultaten automatiskt korrekta. Varje agent kan upprepa eller introducera fel, så kontrollera viktiga påståenden mot tillförlitliga källor.

![Arbetsflöde med flera agenter](../../../translated_images/sv/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Mönster | Beskrivning |
|---------|-------------|
| Sekventiellt | Utdata från ett steg blir indata till nästa. |
| Återkopplingsloop | En utvärderares återkoppling utlöser en revidering, enligt en stoppregel. |
| Delad modell | Agenter använder samma lokala modell eller slutpunkt men olika instruktioner. Deras konversationshistorik delas inte automatiskt. |
| Strukturerad överlämning | En validerad struktur, till exempel ett JSON-objekt, kan göra utdata enklare att bearbeta. |

---

## Övningar

### Övning 1 – Kör pipeline med flera agenter

Exemplen använder en sekvens med Researcher → Writer → Editor. Välj ett språk och kör hela exemplet från rotkatalogen i lagringsplatsen. Nedladdningar av modeller och körningsleverantörer kan ta tid första gången.

<details>
<summary><strong>🐍 Python</strong></summary>

Konfigurera workshopmiljön med Python 3.11–3.14:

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

Läs [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Den skapar tre Agent Framework `Agent` -objekt med en `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Läs [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Det använder tre instanser av exempelprogrammets handskrivna `ChatAgent`, inte Microsoft Agent Framework. Instanserna delar en OpenAI-klient som pekar på den lokala tjänsten; den här omslutningen för flera agenter behåller ingen konversationshistorik.

Använd Node.js 22 eller senare, enligt workshopens `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Läs [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Det använder `AsAIAgent()` för att skapa tre Agent Framework-agenter från en lokal OpenAI-chattklient. Projektet har som målplattform .NET 10.

</details>

**Förväntat resultat:** Programmet skriver ut forskningsanteckningar, ett utkast och ett redaktionellt utlåtande. Python-exemplet använder `phi-4-mini`; JavaScript- och C#-# exemplen använder `phi-3.5-mini`. Utdata och tillgängliga modeller varierar. Välj vid behov ett annat tillgängligt chattalias.

### Övning 2 – Följ överlämningarna

Hitta de här tre anropen i ditt exempel och följ dataflödet:

1. Den **Researcher** tar emot ämnet och skapar anteckningar.
2. Den **Writer** tar emot anteckningarna och skriver ett utkast till en artikel.
3. Den **Editor** tar emot både anteckningarna och utkastet och ger ett utlåtande.

I Python och JavaScript använder överlämningarna det föregående resultatets `.text`; C## interpolerar de returnerade svarsobjekten i nästa prompt. Koden anropar uttryckligen varje agent i tur och ordning. Även om Python och C## använder Agent Framework **-agenter**, bygger inget av de här tre exemplen ett Agent Framework-arbetsflöde: sekvenseringen är handskriven programkod.

**Förväntat resultat:** Du kan identifiera exakt vilken text varje agent får. Researcher har inget webbsökningsverktyg i de här exemplen: dess ”forskning” genereras utifrån modellens befintliga kunskap och är inte verifierade belägg. Editor kan jämföra utkastet med anteckningarna, men kan inte självständigt fastställa att anteckningarna är sanna.

> **Tips:** Ett utlåtande som `ACCEPT` eller `REVISE` är bara genererad text här. Exemplen skriver ut det, men tolkar det inte, försöker igen eller upprätthåller publiceringsregler.

### Övning 3 – Lägg till en fjärde agent

Utöka en kopia av exemplet du valt genom att lägga till en rubrikförfattare efter anropet till Editor. Ge den instruktioner att föreslå tre olika rubriker och skicka utkastet till den. Använd samma konstruktionsmönster som för de befintliga agenterna: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`eller C## `chatClient.AsAIAgent(...)`.

Infoga det motsvarande exemplet efter att Editors utlåtande har skrivits ut, men före rensningen. Kodsnuttarna använder variabler som redan skapats i exemplen; de är inte fristående program.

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

Låt kodsnutten ligga inuti det befintliga `try` -blocket så att klienten fortfarande är öppen.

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

**Förväntat resultat:** Det nya steget skriver ut rubrikförslag baserade på utkastet. I den befintliga sekvensen körs det oavsett Editors utlåtande. Om du vill att det bara ska köras efter ett godkännande måste du implementera och validera det beslutet uttryckligen i stället för att anta att ett textbaserat utlåtande är tillförlitligt.

Du kan i stället lägga till en ”faktagranskare” som jämför påståenden med tillhandahållna anteckningar. Beskriv den som en **konsekvenskontroll** om den inte har tillgång till oberoende och tillförlitliga källor.

### Övning 4 – Utforma ett arbetsflöde

Välj ett område och beskriv varje rolls indata och utdata innan du skriver kod:

| Område | Exempelsekvens |
|--------|------------------|
| Kodgranskning | Analytiker → Granskare → Sammanfattare |
| Kundsupport | Klassificerare → Svarsagent → Kvalitetskontrollant |
| Utbildning | Frågeskapare → Besvarare → Betygsättare |
| Dataanalys | Tolkare → Analytiker → Rapportör |

1. Definiera tre roller och deras instruktioner.
2. Bestäm vilken information som överförs till varje steg och vad som händer om ett svar saknas.
3. Implementera en sekventiell version med hjälp av språkexemplet.
4. Lägg eventuellt till en revisionsloop med ett maximalt antal försök och ett tydligt resultat när gränsen nås.

**Förväntat resultat:** Du kan förklara anropsordningen, vilket sammanhang varje roll får och när arbetsflödet avslutas. Att lägga till en återkopplingsloop är en utökning, inte en funktion som redan finns i exemplet.

---

## Orkestreringsmönster

### Sekventiell pipeline

![Sekventiell pipeline](../../../translated_images/sv/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

I en sekventiell pipeline körs varje steg efter det föregående. Den är enkel att felsöka eftersom du kan granska varje överlämning.

### Återkopplingsloop

![Återkopplingsloop](../../../translated_images/sv/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

En granskare kan begära ett nytt försök. Implementera ett uttryckligt beslut, en försöksgräns och felhantering; en modells utlåtande räcker inte som tillförlitlig styrmekanism.

### Delat sammanhang

![Delat sammanhang](../../../translated_images/sv/part6-shared-context.63704188ab4995e4.webp)

En delad klient eller modell sparar inställningsarbete, men delar inte i sig konversationshistorik. Exemplen skickar uttryckligen anteckningar och utkast i promptar. För större pipelines [erbjuder Agent Framework sekventiell orkestrering](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) verktyg för att bygga arbetsflöden; dess konversationsöverlämningar skiljer sig från dessa handskrivna promptar, så läs guiden i stället för att anta att beteendet är identiskt.

---

## Viktigaste lärdomarna

| Begrepp | Vad du har lärt dig |
|---------|-----------------|
| Specialisering | Instruktionerna ger varje agent en egen roll. |
| Överlämningar | Programkod skickar utvalda utdata vidare till senare steg. |
| Orkestrering | Exemplen anropar agenter sekventiellt; de använder inte någon ramverksfunktion för att bygga arbetsflöden. |
| Verifiering | Genererad forskning och redaktionella utlåtanden kräver oberoende kontroller. |
| Återkoppling | Nya försök och stoppvillkor måste implementeras uttryckligen. |

## Resurser

- [Integration av Foundry Local med Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [OpenAI-integration med Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sekventiell orkestrering](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Nästa steg

Fortsätt till [Del 7: Zava Creative Writer](part7-zava-creative-writer.md) för att utforska en större applikation med flera agenter.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->