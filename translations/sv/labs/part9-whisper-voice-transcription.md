![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 9: Rösttranskribering med Whisper och Foundry Local

> **Mål:** Använd en lokal Whisper-modell för att omvandla en ljudinspelning till text och jämför sedan transkriberingen med det som sades.

## Översikt

I de tidigare laborationerna skickade du text till en chattmodell. Här använder du i stället en tal-till-text-modell: den tar en inspelning och returnerar de ord den känner igen.

Python-, JavaScript- och C# exemplen läser in `whisper-medium` via Foundry Local och transkriberar filer på din enhet. Första körningen kan kräva en internetanslutning för att ladda ned SDK-beroenden och modellen.

---

## Lärandemål

När du har slutfört den här laborationen kan du:

- Förklara skillnaden mellan chattgenerering och tal-till-text.
- Förbereda en ljudmodell och köra ett transkriberingsexempel på det språk du väljer.
- Jämföra en transkribering med källan och identifiera igenkänningsfel.
- Beskriva de olika metoder för långt ljud som exemplen använder.

---

## Förkunskaper

Slutför [Del 2: Fördjupning i Foundry Local SDK](part2-foundry-local-sdk.md) och [Del 3: SDK:er och API:er](part3-sdk-and-apis.md). Välj ett språkspår och kontrollera att enheten har tillräckligt med diskutrymme för modellen.

| Spår | Körmiljö | Exempel |
|-------|---------|--------|
| Python | Python 3.11–3.14 enligt workshopens krav | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 eller senare | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Obs!:** Modelltillgänglighet, nedladdningsstorlek och kompatibel maskinvara kan variera. Exemplen begär `whisper-medium` aliaset; SDK:n väljer en tillgänglig variant. C# -exemplet identifierar också körningsleverantörer och registrerar dem vid behov.

---

## Så fungerar transkribering

Tänk på modellen som en lyssnare som antecknar. En inspelning skickas till talmodellen, som skapar en texttranskribering. Till skillnad från chattexemplen börjar den här uppgiften inte med ett användarmeddelande till en konversationsmodell.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Exemplen skapar ett ljudobjekt från filsökvägen och skickar det till en inbyggd `AudioSession`. Alla tre begär transkribering på engelska. C# bearbetar talsegment i en ström internt och skriver sedan ut den färdiga transkriberingen för varje fil eller segment.

| Steg | Python-exempel | JavaScript-exempel | C# -exempel |
|------|---------------|-------------------|-----------|
| Välj en modell | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Förbered den | `model.download()` och `model.load()` | `model.download()` och `model.load()` | `model.DownloadAsync()` och `model.LoadAsync()` |
| Transkribera | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Läs text | `transcription_text(response)` hämtar text från svarselement | Hitta `speechResult` -elementet och läs `result.text` | Exemplet sammanfogar `SpeechSegmentItem.Text` värden |

> **Obs!:** [Microsoft Learn-vägledning för ljud](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) visar inbyggda ljudsessioner och ljudobjekt. Python-exemplet hanterar även text inuti `MessageItem` svar.

---

## Övning 1 – Förbered ljud

Du kan använda en kort WAV-inspelning du gjort själv eller generera workshopens sex Zava-inspelningar. Generatorn använder `pyttsx3` och en installerad systemröst för text-till-tal; den dokumenterade konfigurationen för Windows använder SAPI5. Den genererade rösten och ljudegenskaperna beror på datorn.

Skapa en Python-miljö och generera filerna från lagringsplatsens rotkatalog. Om du redan har en lämplig WAV-fil kan du hoppa över det här steget.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Felsökning:** Det krävs en fungerande systembaserad talmotor och röst. Om genereringen misslyckas kan du i stället använda en egen kort PCM WAV-fil. Befintliga exempel-filer som inte är tomma hoppas över av generatorn.

Filerna skrivs till `samples/audio/`:

| Fil | Scenario |
|------|----------|
| `zava-customer-inquiry.wav` | En fråga om en batteridriven borrmaskin |
| `zava-product-review.wav` | En recension av väggfärg för inomhusbruk |
| `zava-support-call.wav` | En supportförfrågan om en verktygslåda |
| `zava-project-planning.wav` | Planering av ett altanprojekt |
| `zava-workshop-setup.wav` | Beskrivning av en verkstad |
| `zava-full-project-walkthrough.wav` | En längre genomgång av en renovering |

De förväntade orden finns i `samples/audio/generate_samples.py`. Ha dem nära till hands så att du kan kontrollera vad modellen uppfattade.

### Förstå WAV-filen

En WAV-fil är en behållare för ljud. **PCM** är ett sätt att lagra okomprimerat ljud i den. **Samplingsfrekvensen** är antalet ljudmätningar per sekund: 16 kHz betyder 16 000 mätningar varje sekund. **Mono** betyder en ljudkanal.

Som första inspelning kan du prova en kort, tydligt talad PCM WAV-fil med 16 kHz, mono och 16 bitar. Det här är ett praktiskt testindataformat, inte en garanti för kompatibilitet eller noggrannhet. Exemplen samplar inte om indata uttryckligen. Python läser PCM WAV-filer med standardmodulen `wave` . JavaScript och C# läser WAV-filens RIFF-block för att hitta formatet och ljuddata, även när det finns extra block.

Du kan granska egenskaperna hos en PCM WAV-fil med Pythons standardmodul `wave` . Ersätt exempelsökvägen med sökvägen till din fil om det behövs och kör kommandot från lagringsplatsens rotkatalog:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Samma kommando fungerar i PowerShell; behåll snedstrecken i Python-strängen. Ett 16-bitars samplingsvärde är två byte brett. Den här kontrollen visar grundläggande egenskaper, men garanterar inte att modellen godtar eller transkriberar ljudet korrekt. Om `wave` inte kan öppna inspelningen exporterar du den som en kompatibel PCM WAV-fil och försöker igen.

---

## Övning 2 – Kör ett exempel

Varje exempel tar emot en filsökväg. Om ingen sökväg anges söker det efter alla `zava-*.wav` filer i `samples/audio/`. Börja med en kort inspelning så att du kan kontrollera resultatet innan du provar en längre.

### Python

Installera kraven i den Python-miljö du valt och kör sedan exemplet från lagringsplatsens rotkatalog:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

I PowerShell använder motsvarande sökvägar omvänt snedstreck:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Programmet laddar ned modellen om den inte redan finns i cachen, läser in den, skriver ut den igenkända texten och stänger ljudsessionen. För filer som är längre än 30 sekunder skapar det tillfälliga PCM WAV-segment och sammanfogar deras transkriberingar. Det rensar den tillfälliga katalogen när segmentkontexten avslutas och avläser modellen samt stänger hanteraren i ett `finally` -block.

### JavaScript

Installera beroendena från JavaScript-katalogen och kör sedan exemplet från lagringsplatsens rotkatalog:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

Använd samma kommandon i PowerShell, men med `javascript\foundry-local-whisper.mjs` och `samples\audio\zava-customer-inquiry.wav` i det sista kommandot.

Exemplet skapar en `AudioSession`, ställer in begärt språk till `"en"`och skriver ut texten från `speechResult` -elementet. Det frigör sessionen och hanteraren och avläser modellen i `finally`; det startar ingen webbtjänst.

### C#

Kör det befintliga projektet från lagringsplatsens rotkatalog. `whisper` väljer den här övningen via projektets kommandorouter:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Motsvarande sökväg i PowerShell är:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Exemplet skapar en inbyggd `AudioSession`, anger språket till `"en"` via `RequestOptions`och aktiverar strömning. Det samlar in `SpeechSegmentItem` text innan transkriberingen skrivs ut. Sessionen frigörs och modellen avläses efter en lyckad bearbetning.

> **Felsökning:** Om modellen saknas i katalogen eller inte går att läsa in kontrollerar du enheten, körmiljön, diskutrymmet och Foundry Local-installationen. Den första nedladdningen av modellen kan ta flera minuter.

---

## Övning 3 – Följ koden

Följ nu inspelningen från modellval till transkribering. Kodavsnitten nedan är utdrag ur de befintliga exemplen, inte fristående program; kör filerna i övning 2 för att få med konfiguration och städning.

### Börja med en modell

I Python är aliaset det lättbegripliga namn som används för att hitta modellen i katalogen:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Det fullständiga exemplet kontrollerar om modellen saknas, laddar ned den vid behov och läser in den. Förberedelsen gör modellen tillgänglig för en ljudsession.

### Lägg till en begäran

Python-exemplet representerar en inspelning eller ett segment som ett ljudobjekt. Det här utdraget använder ett valt `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` anger filen som ska transkriberas. Det fullständiga exemplet skapar och stänger begäran i en kontexthanterare, vilket visas härnäst.

### Bearbeta begäran

Sessionen hanterar transkriberingsåtgärden. Kontexthanteraren `audio_chunks()` returnerar den ursprungliga sökvägen för en kort fil eller sökvägar till tillfälliga segment för en längre fil; kontexthanterarna för begäran och svar frigör resurserna när de har använts:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Sessionsalternativen begär transkribering på engelska. Hjälpfunktionen läser WAV-ramar med `wave` och rensar den tillfälliga katalogen när kontexten avslutas, även om ett undantag uppstår. Exemplet sammanfogar text från `transcription_text()` och `SpeechResultItem` svar samt `TextItem` delar inuti ett `TextItem` -objekt. `MessageItem`Det genererar ett fel om inga transkriberingstexter returneras.

### Jämför JavaScript-sessionen

JavaScript-exemplet använder också en inbyggd session. Det här utdraget förutsätter att `AudioSession`, `Request`och `Item` har importerats och att modellen redan har lästs in:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

Den `audioPath` pekar på den ursprungliga korta WAV-filen eller på ett av de tillfälliga segmenten för en längre inspelning. Det fullständiga exemplet skapar en session och återanvänder den för varje fil eller segment.

### Jämför C# -sessionen

C# -exemplet använder också en inbyggd session, men begär strömmade resultat. Hjälpfunktionen samlar varje segment i en transkribering i stället för att skriva ut segmenten allteftersom de anländer. Det här utdraget förutsätter att sessionen redan har skapats och att strömning har aktiverats:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

Den fullständiga hjälpfunktionen returnerar `transcript.ToString()`. När svarselementen, det slutliga svaret och sessionen frigörs släpps deras resurser.

---

## Övning 4 – Jämför korta och långa inspelningar

Jämför först den korta transkriberingen med texten i generatorn. Var särskilt uppmärksam på produktnamn, siffror och tekniska termer. Modellens utdata kan variera, så en rimlig transkribering är inte nödvändigtvis korrekt.

Vid ett Windows x64-test med JavaScript SDK 2.5.0 gav en kort inspelning text, men produktnamnen kändes igen fel; ingen ljudlängd returnerades. Exemplet skriver ut bearbetningstiden, inte inspelningens längd.

Prova sedan en längre inspelning och notera skillnaderna mellan implementationerna:

| Spår | Metod för långt ljud i lagringsplatsen |
|-------|---------------------------------------|
| Python | Använder `wave` för att läsa PCM WAV-ramar, skriver tillfälliga segment för filer som är längre än 30 sekunder och sammanfogar deras transkriberingar. |
| JavaScript | Hittar format- och datablock i en PCM WAV-fil, skriver tillfälliga segment för filer som är längre än 30 sekunder och sammanfogar deras transkriberingar. |
| C# | Hittar format- och datablock i en PCM WAV-fil och använder tillfälliga segment på 30 sekunder innan resultaten sammanfogas. |

> **Viktigt:** Segmentering garanterar inte en fullständig transkribering. I ett Windows x64-test nådde Python- och JavaScript `whisper-medium` exemplen slutet av den långa inspelningen, men utelämnade omfattande avsnitt däremellan. En jämförelse med segment på 15 sekunder återgav mer av den inspelningen, men missade fler ord i två andra. Granska hela transkriberingen mot källan, inte bara början och slutet. Resultaten kan variera beroende på modell och enhet.

JavaScript- och C# -segmenterarna stöder okomprimerade PCM WAV-filer med 8-, 16-, 24- eller 32-bitars samplingsvärden; felaktiga eller format som inte stöds avvisas. Det är inte fastställt att dessa exempel från lagringsplatsen stöder komprimerat ljud, MP3 eller M4A. Alla tre exempel rensar bort tillfälliga segmentfiler efter bearbetning, även om transkriberingen misslyckas. Använd endast inspelningar som du har behörighet att bearbeta.

### Prova batch-exemplen

När en kort fil fungerar kör du exemplet för det valda spåret **utan ett filargument** från lagringsplatsens rotkatalog. Det hittar alla `zava-*.wav` filer, inklusive den längre genomgången om den finns:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

Använd `python python\foundry-local-whisper.py` eller `node javascript\foundry-local-whisper.mjs`i PowerShell; C# -kommandot är detsamma. Dessa kommandon kan ta avsevärd tid: kör endast det spår du vill utforska.

### Jämför med det du hörde

1. Välj ett kort exempel och leta upp dess `text` i `samples/audio/generate_samples.py`. Läs originalet medan du lyssnar på inspelningen.
2. Jämför transkriptionen med den texten. Lägg märke till ett produktnamn, ett nummer eller en teknisk term som modellen kände igen korrekt och en som den missade. Om det inte finns några misstag kan du prova en annan inspelning.
3. Om du har ett annat språkspår konfigurerat kör du **samma WAV-fil** med det och jämför utelämningar och ordval. Skillnader kan bero på anropsvägen eller modellvarianten; det här är en observationsövning, inte ett likvärdighetstest.
4. Transkribera eventuellt `zava-full-project-walkthrough.wav` uttryckligen. Håll utkik efter segmentmeddelanden i det spår du valt och jämför sedan början, en synlig gräns och slutet med originalet. Avbryt och undersök saken om bearbetningen misslyckas; ett lyckat resultat bevisar inte att allt ljud har täckts.

> **Tips:** Ett segment är en kort del av en inspelning. Alla tre exemplen delar upp långt ljud vid fasta 30-sekundersgränser, inte vid meningsgränser, så ord eller sammanhang nära en delning kan gå förlorade eller förändras.

### Frågor att fundera över

1. Vilka ord hörde modellen fel, och hur skulle du kunna kontrollera dem?
2. Vilken information kan gå förlorad när en mening korsar en segmentgräns?
3. Varför kan en transkription behöva granskas av en människa innan den delas?

---

## Övning 5 – Experimentera och felsök

Gör en liten ändring i indata och observera resultatet. Ett tyst rum, tydligt tal och en kort inspelning gör det enklare att avgöra om datapipelinen fungerar.

1. **Spela in en kort mening:** Spara en PCM WAV-fil med det inspelningsverktyg du brukar använda, granska dess egenskaper som i övning 1 och skicka dess sökväg till ett av exemplen. Jämför transkriptionen med din mening.
2. **Byt ämne:** Prova ett annat Zava-exempel eller en egen inspelning som du har behörighet att använda. Kontrollera om namn och nummer känns igen tillförlitligt.
3. **Använd texten i en chattuppgift:** När du har granskat transkriptionen och rättat eventuella fel klistrar du in en kort del i ett chattexempel från del 3 och ber om en sammanfattning. Jämför sammanfattningen med transkriptionen; sammanfattningen kan innehålla ytterligare misstag.

Om resultatet inte motsvarar dina förväntningar kan du använda symtomet för att ringa in nästa steg:

| Symtom | Vad du ska kontrollera |
|---------|---------------|
| Filen hittas inte eller inga exempel finns | Kör från lagringsplatsens rotkatalog, kontrollera sökvägen och filändelsen eller skapa exempel-WAV-filerna i övning 1. |
| Nedladdning eller inläsning av modellen misslyckas | Kontrollera anslutningen vid den första nedladdningen, tillgängligt diskutrymme, körningsversionen och enhetsstödet. C# -utdata rapporterar också status för konfigurationen av körningsleverantören. |
| Det går inte att läsa eller dela upp WAV-filen i segment | Kontrollera formatet och längden; exportera en okomprimerad PCM WAV-fil och försök igen. |
| Tom eller felaktig transkription | Prova en kort och tydlig inspelning på engelska, kontrollera språkinställningen och jämför med originalet. Python rapporterar ett fel om svaret inte innehåller några transkriptionstextobjekt. |
| Lång utdata verkar ofullständig | Jämför hela transkriptionen med källan. Prova kortare inspelningar eller manuellt förberedda kortare segment och granska även de resultaten; kortare segment är inte garanterat fullständiga. |

---

## Viktiga slutsatser

Du har gått från en textprompt till ljudindata och samtidigt behållit inferensen lokalt. Katalogen hjälper fortfarande till att hitta och läsa in en modell, men transkribering använder ljudspecifika API:er.

Exemplen i lagringsplatsen använder olika anropsvägar för ljud och olika hantering av långa filer. Jämför resultaten i stället för att anta att noggrannhet eller täckning är likvärdig.

| Begrepp | Att komma ihåg |
|---------|------------------|
| Modellförberedelser | Välj, ladda ned vid behov och läs in `whisper-medium`. |
| Språk | Alla tre exemplen begär engelska. Granska alltid resultatet. |
| Ljudhantering | Alla tre delar upp längre PCM WAV-filer i segment; Python använder `wave`, medan JavaScript och C# hittar RIFF-formatet och datasegmenten. |
| Verifiering | Likvärdighet för långt ljud och transkriberingsnoggrannhet har inte fastställts. |

---

## Resurser

- [Microsoft Learn: Transkribera ljudfiler med Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrera med inferens-SDK:er](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Nästa steg

Fortsätt till [Del 10: Använda anpassade modeller eller modeller från Hugging Face](part10-custom-models.md) för att utforska hur du tar in en annan modell i Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->