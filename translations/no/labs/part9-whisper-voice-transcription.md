![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 9: Taletranskripsjon med Whisper og Foundry Local

> **Mål:** Bruk en lokal Whisper-modell til å gjøre et lydopptak om til tekst, og sammenlign deretter transkripsjonen med det som ble sagt.

## Oversikt

I de tidligere øvelsene sendte du tekst til en chatmodell. Her skal du i stedet bruke en tale-til-tekst-modell: Den tar et opptak og returnerer ordene den gjenkjenner.

Eksemplene for Python, JavaScript og C# laster inn `whisper-medium` via Foundry Local og transkriberer filer på enheten din. Første gang kan det hende du trenger en internettilkobling for å laste ned SDK-avhengighetene og modellen.

---

## Læringsmål

Når du er ferdig med denne øvelsen, kan du:

- Forklare forskjellen mellom chatgenerering og tale-til-tekst.
- Klargjøre en lydmodell og kjøre et eksempel på transkripsjon på språket du har valgt.
- Sammenligne en transkripsjon med kilden og identifisere gjenkjenningsfeil.
- Beskrive de ulike tilnærmingene eksemplene bruker for lange lydopptak.

---

## Forutsetninger

Fullfør [Del 2: Foundry Local SDK i dybden](part2-foundry-local-sdk.md) og [Del 3: SDK-er og API-er](part3-sdk-and-apis.md). Velg ett språkspor, og sørg for at enheten har tilstrekkelig diskplass til modellen.

| Spor | Kjøretid | Eksempel |
|-------|---------|--------|
| Python | Python 3.11–3.14 i henhold til kravene for workshopen | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 eller nyere | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Merk:** Modelltilgjengelighet, nedlastingsstørrelse og kompatibel maskinvare kan variere. Eksemplene ber om `whisper-medium` aliaset; SDK-en velger en tilgjengelig variant. C# -eksemplet oppdager også kjøringsleverandører og registrerer dem ved behov.

---

## Slik fungerer transkripsjon

Tenk på modellen som en lytter som tar notater. Et opptak sendes inn i talemodellen, som lager en teksttranskripsjon. I motsetning til chatteeksemplene starter ikke denne oppgaven med en brukermelding til en samtalemodell.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Eksemplene oppretter et lydelement fra filbanen og sender det til en innebygd `AudioSession`. Alle tre ber om engelsk transkripsjon. C# behandler strømmede talesegmenter internt og skriver deretter ut den ferdige transkripsjonen for hver fil eller del.

| Trinn | Python-eksempel | JavaScript-eksempel | C# -eksempel |
|------|---------------|-------------------|-----------|
| Velg en modell | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Klargjør den | `model.download()` og `model.load()` | `model.download()` og `model.load()` | `model.DownloadAsync()` og `model.LoadAsync()` |
| Transkriber | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Les teksten | `transcription_text(response)` henter ut tekst fra svarelementer | Finn `speechResult` -elementet, og les `result.text` | Eksemplet slår sammen `SpeechSegmentItem.Text` -verdier |

> **Merk:** [lydveiledningen fra Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) viser innebygde lydøkter og lydelementer. Python-eksemplet håndterer også tekst i `MessageItem` svar.

---

## Øvelse 1 – Klargjør lyd

Du kan bruke et kort WAV-opptak du har laget selv, eller generere workshoppens seks Zava-opptak. Generatoren bruker `pyttsx3` og en installert systemstemme for tekst-til-tale; det dokumenterte Windows-oppsettet bruker SAPI5. Egenskapene til den genererte stemmen og lyden avhenger av maskinen.

Opprett et Python-miljø og generer filene fra rotmappen til repositoriet. Hvis du allerede har en egnet WAV-fil, kan du hoppe over dette trinnet.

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

> **Feilsøking:** Du trenger en fungerende systembasert talemotor og stemme. Hvis genereringen mislykkes, kan du bruke din egen korte PCM-WAV-fil i stedet. Eksisterende eksempelfiler som ikke er tomme, hoppes over av generatoren.

Filene skrives til `samples/audio/`:

| Fil | Scenario |
|------|----------|
| `zava-customer-inquiry.wav` | Et spørsmål om en batteridrill |
| `zava-product-review.wav` | En anmeldelse av interiørmaling |
| `zava-support-call.wav` | En forespørsel til kundestøtte om en verktøykasse |
| `zava-project-planning.wav` | Planlegging av et terrasseprosjekt |
| `zava-workshop-setup.wav` | Beskrivelse av et verksted |
| `zava-full-project-walkthrough.wav` | En lengre gjennomgang av en oppussing |

De forventede ordene finnes i `samples/audio/generate_samples.py`. Ha dem lett tilgjengelig, slik at du kan kontrollere hva modellen oppfattet.

### Forstå WAV-filen din

En WAV-fil er en beholder for lyd. **PCM** er én måte å lagre ukomprimert lyd på i filen. **Samplingsfrekvensen** er antallet lydmålinger per sekund: 16 kHz betyr 16 000 målinger hvert sekund. **Mono** betyr én lydkanal.

Som et utgangspunkt kan du prøve en kort, tydelig innlest, 16 kHz, mono, 16-biters PCM-WAV-fil. Dette er et praktisk testformat, ikke en garanti for kompatibilitet eller nøyaktighet. Eksemplene foretar ingen eksplisitt omsampling av inndataene. Python leser PCM-WAV-filer med standardmodulen `wave` . JavaScript og C# leser WAV-filens RIFF-deler for å finne formatet og lyddataene, også når det finnes ekstra deler.

Du kan undersøke egenskapene til en PCM-WAV-fil med Pythons standardmodul `wave` . Bytt ut eksempelbanen med banen til filen din ved behov, fra rotmappen til repositoriet:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Den samme kommandoen fungerer i PowerShell; behold skråstrekene i Python-strengen. En 16-bits sample har en bredde på to byte. Denne kontrollen rapporterer grunnleggende egenskaper, men garanterer ikke at modellen godtar lyden eller transkriberer den nøyaktig. Hvis `wave` ikke kan åpne opptaket ditt, eksporterer du en kompatibel PCM-WAV-fil og prøver på nytt.

---

## Øvelse 2 – Kjør et eksempel

Hvert eksempel tar én filbane. Hvis ingen bane oppgis, finner det alle `zava-*.wav` filer i `samples/audio/`. Begynn med et kort opptak, slik at du kan kontrollere resultatet før du prøver et lengre opptak.

### Python

Installer kravene i Python-miljøet du har valgt, og kjør deretter eksemplet fra rotmappen til repositoriet:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

I PowerShell bruker du tilsvarende baner med omvendte skråstreker:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Programmet laster ned modellen hvis den ikke allerede er bufret, laster den inn, skriver ut den gjenkjente teksten og lukker lydøkten. For filer som er lengre enn 30 sekunder, oppretter det midlertidige PCM-WAV-deler og slår sammen transkripsjonene. Det rydder opp i den midlertidige mappen når konteksten for delene avsluttes, og laster ut modellen og lukker behandleren i en `finally` -blokk.

### JavaScript

Installer avhengighetene fra JavaScript-mappen, og kjør deretter eksemplet fra rotmappen til repositoriet:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

I PowerShell bruker du de samme kommandoene med `javascript\foundry-local-whisper.mjs` og `samples\audio\zava-customer-inquiry.wav` i den siste kommandoen.

Eksemplet oppretter en `AudioSession`, setter forespørselsspråket til `"en"`og skriver ut teksten i `speechResult` -elementet. Det frigjør økten og behandleren og laster ut modellen i `finally`; det starter ikke en webtjeneste.

### C#

Kjør det eksisterende prosjektet fra rotmappen til repositoriet. `whisper` velger denne øvelsen i prosjektets kommandoruter:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Den tilsvarende banen i PowerShell er:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Eksemplet oppretter en innebygd `AudioSession`, setter språket til `"en"` via `RequestOptions`og aktiverer strømming. Det samler inn `SpeechSegmentItem` -tekst før transkripsjonen skrives ut. Økten frigjøres og modellen lastes ut etter vellykket behandling.

> **Feilsøking:** Hvis modellen mangler i katalogen eller ikke kan lastes inn, kontrollerer du enheten, kjøretiden, diskplassen og Foundry Local-installasjonen. Den første nedlastingen av modellen kan ta flere minutter.

---

## Øvelse 3 – Følg koden

Følg nå opptaket fra modellvalg til transkripsjon. Utdragene nedenfor er hentet fra de eksisterende eksemplene, og er ikke selvstendige programmer. Kjør filene i øvelse 2 for å inkludere oppsett og opprydding.

### Begynn med en modell

I Python er aliaset det beskrivende navnet som brukes til å finne modellen i katalogen:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Hele eksemplet kontrollerer om modellen mangler, laster den ned hvis det er nødvendig, og laster den inn. Denne klargjøringen gjør modellen tilgjengelig for en lydøkt.

### Legg til en forespørsel

Python-eksemplet representerer et opptak eller en del som et lydelement. Dette utdraget bruker en valgt `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` angir filen som skal transkriberes. Hele eksemplet oppretter og lukker forespørselen i en kontekstbehandler, som vist nedenfor.

### Behandle forespørselen

Økten håndterer transkripsjonsoperasjonen. Kontekstbehandleren `audio_chunks()` gir den opprinnelige banen for en kort fil eller baner til midlertidige deler for en lengre fil; kontekstbehandlerne for forespørsel og svar frigjør ressursene når de er brukt:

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

Øktalternativene ber om engelsk transkripsjon. Hjelpefunksjonen leser WAV-rammer med `wave` og rydder opp i den midlertidige mappen når konteksten avsluttes, også ved et unntak. Eksempelets `transcription_text()` hjelpefunksjon slår sammen tekst fra `SpeechResultItem` og `TextItem` svar, samt `TextItem` deler i en `MessageItem`. Den utløser en feil hvis ingen transkripsjonstekstelementer returneres.

### Sammenlign JavaScript-økten

JavaScript-eksemplet bruker også en innebygd økt. Dette utdraget forutsetter at `AudioSession`, `Request`og `Item` er importert, og at modellen allerede er lastet inn:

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

-en `audioPath` viser til den opprinnelige, korte WAV-filen eller en av de midlertidige delene for et lengre opptak. Hele eksemplet oppretter én økt og bruker den på nytt for hver fil eller del.

### Sammenlign C# -økten

C# -eksemplet bruker også en innebygd økt, men ber om strømming av resultater. Hjelpefunksjonen samler hvert segment i en transkripsjon i stedet for å skrive ut segmentene etter hvert som de kommer. Dette utdraget forutsetter at økten allerede er opprettet og strømming aktivert:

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

Hele hjelpefunksjonen returnerer `transcript.ToString()`. Når svarelementene, det endelige svaret og økten frigjøres, ryddes ressursene opp.

---

## Øvelse 4 – Sammenlign korte og lange opptak

Sammenlign først den korte transkripsjonen med teksten i generatoren. Vær særlig oppmerksom på produktnavn, tall og tekniske begreper. Modellresultatet kan variere, så en troverdig transkripsjon er ikke nødvendigvis riktig.

I en kontroll på Windows x64 med JavaScript SDK 2.5.0 produserte et kort opptak tekst, men produktnavn ble feilgjenkjent; ingen lydvarighet ble returnert. Tiden eksemplet skriver ut, er behandlingstid, ikke opptakets varighet.

Prøv deretter et lengre opptak, og legg merke til forskjellene mellom implementasjonene:

| Spor | Tilnærming til lange lydopptak i repositoriet |
|-------|---------------------------------------|
| Python | Bruker `wave` til å lese PCM-WAV-rammer, skriver midlertidige deler for filer som er lengre enn 30 sekunder, og slår sammen transkripsjonene. |
| JavaScript | Finner format- og datadelene i en PCM-WAV-fil, skriver midlertidige deler for filer som er lengre enn 30 sekunder, og slår sammen transkripsjonene. |
| C# | Finner format- og datadelene i en PCM-WAV-fil og bruker midlertidige deler på 30 sekunder før resultatene slås sammen. |

> **Viktig:** Oppdeling i deler garanterer ikke en fullstendig transkripsjon. I en Windows x64-test nådde Python- og JavaScript-eksemplene `whisper-medium` slutten av det lange opptaket, men utelot betydelige passasjer underveis. En sammenligning på 15 sekunder fikk med mer av dette opptaket, men utelot flere ord i to andre opptak. Gå gjennom hele transkripsjonen og sammenlign den med kilden, ikke bare begynnelsen og slutten. Resultatene kan variere etter modell og enhet.

JavaScript- og C# -oppdelingsrutinene støtter ukomprimerte PCM-WAV-filer med 8-, 16-, 24- eller 32-bits samples; de avviser feilformaterte eller ikke-støttede formater. Det er ikke fastslått at komprimert lyd, MP3 og M4A støttes av disse eksemplene fra repositoriet. Alle tre eksemplene rydder opp i midlertidige delfiler etter behandling, også hvis transkripsjonen mislykkes. Bruk bare opptak du har tillatelse til å behandle.

### Prøv eksemplene for flere filer

Når en kort fil fungerer, kjører du det valgte eksemplet **uten et filargument** fra rotmappen til repositoriet. Det finner alle `zava-*.wav` filer, inkludert den lengre gjennomgangen hvis den finnes:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

I PowerShell bruker du `python python\foundry-local-whisper.py` eller `node javascript\foundry-local-whisper.mjs`; C# -kommandoen er den samme. Disse kommandoene kan ta betydelig tid: Kjør bare sporet du vil utforske.

### Sammenlign med det du hørte

1. Velg et kort eksempel, og finn `text` i `samples/audio/generate_samples.py`. Les originalteksten mens du lytter til opptaket.
2. Sammenlign transkripsjonen med teksten. Legg merke til ett produktnavn, tall eller teknisk begrep modellen gjenkjente riktig, og ett den overså. Hvis det ikke er noen feil, kan du prøve et annet opptak.
3. Hvis du har konfigurert et lydspor på et annet språk, kjører du **den samme WAV-filen** med det og sammenligner utelatelser og ordlyd. Forskjeller kan skyldes forespørselsbanen eller modellvarianten. Dette er en øvelse i observasjon, ikke en paritetstest.
4. Transkriber eventuelt `zava-full-project-walkthrough.wav` uttrykkelig. Følg med på meldinger om tekstblokker i det valgte sporet, og kontroller deretter starten, en tilsynelatende grense og slutten mot originalen. Stopp og undersøk saken hvis behandlingen mislykkes. Et vellykket resultat beviser ikke at alt er dekket.

> **Tips:** En tekstblokk er en kort del av et opptak. Alle de tre eksemplene deler opp lange lydopptak ved faste 30-sekundersgrenser, ikke ved setningsgrenser, så ord eller kontekst nær en grense kan gå tapt eller bli endret.

### Spørsmål du kan tenke over

1. Hvilke ord hørte modellen feil, og hvordan kan du kontrollere dem?
2. Hvilken informasjon kan gå tapt når en setning krysser en grense mellom tekstblokker?
3. Hvorfor kan en transkripsjon trenge menneskelig gjennomgang før den deles?

---

## Øvelse 5 – Eksperimenter og feilsøk

Gjør en liten endring i inndataene, og observer resultatet. Et stille rom, tydelig tale og et kort opptak gjør det enklere å se om arbeidsflyten fungerer.

1. **Ta opp en kort setning:** Lagre en PCM WAV-fil med det vanlige opptaksverktøyet ditt, undersøk egenskapene som i øvelse 1, og send filbanen til ett av eksemplene. Sammenlign transkripsjonen med setningen din.
2. **Bytt emne:** Prøv et annet Zava-eksempel eller et eget opptak du har tillatelse til å bruke. Kontroller om navn og tall gjenkjennes pålitelig.
3. **Bruk teksten i en chatoppgave:** Når du har gjennomgått transkripsjonen for feil, limer du inn en kort del i et chateksempel fra del 3 og ber om et sammendrag. Sammenlign sammendraget med transkripsjonen; det kan introdusere flere feil.

Hvis resultatet ikke er som forventet, kan du bruke symptomet til å finne ut hva du bør gjøre videre:

| Symptom | Dette bør du kontrollere |
|---------|---------------|
| Filen ble ikke funnet, eller ingen eksempler er tilgjengelige | Kjør fra rotmappen til repositoriet, kontroller banen og filtypen, eller generer eksempel-WAV-filene i øvelse 1. |
| Nedlasting eller innlasting av modellen mislykkes | Kontroller tilkoblingen for den første nedlastingen, tilgjengelig diskplass, kjøretidsversjonen og enhetsstøtten. C# utdataene rapporterer også status for oppsett av kjøringsleverandøren. |
| WAV-filen kan ikke leses eller deles opp i tekstblokker | Undersøk formatet og varigheten. Eksporter en ukomprimert PCM WAV-fil, og prøv på nytt. |
| Tom eller unøyaktig transkripsjon | Prøv et kort, tydelig engelsk opptak, kontroller språkinnstillingen, og sammenlign med originalen. Python rapporterer en feil hvis svaret ikke inneholder noen transkripsjonstekstelementer. |
| Det lange resultatet ser ufullstendig ut | Sammenlign hele transkripsjonen med kilden. Prøv kortere opptak eller kortere segmenter som er laget manuelt, og gjennomgå også disse resultatene. Kortere segmenter er ikke garantert å være fullstendige. |

---

## Viktig å huske

Du har gått fra en tekstforespørsel til lydinndata, samtidig som inferensen fortsatt skjer lokalt. Katalogen hjelper deg fortsatt med å finne og laste inn en modell, men transkribering bruker lydspesifikke API-er.

Eksemplene i repositoriet bruker ulike baner for lydforespørsler og håndtering av lange filer. Sammenlign resultatene i stedet for å anta at nøyaktigheten eller dekningen er lik.

| Konsept | Dette bør du huske |
|---------|------------------|
| Klargjøring av modell | Velg, last ned ved behov, og last inn `whisper-medium`. |
| Språk | Alle de tre eksemplene ber om engelsk. Gå alltid gjennom resultatet. |
| Lydhåndtering | Alle de tre deler opp lengre PCM WAV-filer i tekstblokker. Python bruker `wave`, mens JavaScript og C# finner RIFF-formatet og datablokkene. |
| Verifisering | Paritet for lange lydopptak og transkripsjonsnøyaktighet er ikke fastslått. |

---

## Ressurser

- [Microsoft Learn: Transkriber lydfiler med Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrer med inferens-SDK-er](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Neste steg

Fortsett til [Del 10: Bruk av egendefinerte modeller eller Hugging Face-modeller](part10-custom-models.md) for å utforske hvordan du kan ta med en annen modell inn i Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->