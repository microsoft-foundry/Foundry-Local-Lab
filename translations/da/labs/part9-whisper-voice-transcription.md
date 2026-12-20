![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 9: Transskribering af tale med Whisper og Foundry Local

> **Mål:** Brug en lokal Whisper-model til at omdanne en lydoptagelse til tekst, og sammenlign derefter transskriptionen med det, der blev sagt.

## Oversigt

I de tidligere øvelser sendte du tekst til en chatmodel. Her bruger du i stedet en tale-til-tekst-model: Den modtager en optagelse og returnerer de ord, den genkender.

Python-, JavaScript- og C# -eksemplerne indlæser `whisper-medium` via Foundry Local og transskriberer filer på din enhed. Første gang skal du muligvis have internetforbindelse for at hente SDK-afhængighederne og modellen.

---

## Læringsmål

Når du er færdig med denne øvelse, kan du:

- Forklare forskellen mellem chatgenerering og tale-til-tekst.
- Klargøre en lydmodel og køre et transskriptionseksempel på dit valgte sprog.
- Sammenligne en transskription med dens kilde og finde genkendelsesfejl.
- Beskrive de forskellige tilgange til lang lyd, der bruges i eksemplerne.

---

## Forudsætninger

Gennemfør [Del 2: En dybdegående gennemgang af Foundry Local SDK](part2-foundry-local-sdk.md) og [Del 3: SDK'er og API'er](part3-sdk-and-apis.md). Vælg ét sprogspecifikt forløb, og sørg for, at din enhed har tilstrækkelig diskplads til modellen.

| Forløb | Kørselstid | Eksempel |
|-------|---------|--------|
| Python | Python 3.11–3.14 i henhold til workshopkravene | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 eller nyere | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Bemærk:** Modeltilgængelighed, downloadstørrelse og kompatibel hardware kan variere. Eksemplerne anmoder om `whisper-medium` aliaset; SDK'et vælger en tilgængelig variant. C# -eksemplet finder også eksekveringsudbydere og registrerer dem om nødvendigt.

---

## Sådan fungerer transskribering

Tænk på modellen som en lytter, der tager noter. En optagelse sendes ind i talemodellen, som genererer en teksttransskription. I modsætning til chatteeksemplerne begynder denne opgave ikke med en brugerbesked til en samtalemodel.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Eksemplerne opretter et lydelement ud fra filstien og sender det til en indbygget `AudioSession`. Alle tre anmoder om engelsk transskription. C# behandler internt streamede talesegmenter og udskriver derefter den færdige transskription for hver fil eller hvert segment.

| Trin | Python-eksempel | JavaScript-eksempel | C# -eksempel |
|------|---------------|-------------------|-----------|
| Vælg en model | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Klargør den | `model.download()` og `model.load()` | `model.download()` og `model.load()` | `model.DownloadAsync()` og `model.LoadAsync()` |
| Transskriber | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Læs tekst | `transcription_text(response)` udtrækker tekst fra svarelementer | Find `speechResult` elementet, og læs `result.text` | Eksemplet sammenføjer `SpeechSegmentItem.Text` værdier |

> **Bemærk:** [Microsoft Learn-vejledning til lyd](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) demonstrerer indbyggede lydsessioner og lydelementer. Python-eksemplet håndterer også tekst i `MessageItem` svar.

---

## Øvelse 1 – Klargør lyd

Du kan bruge en kort WAV-optagelse, du selv har lavet, eller generere workshoppenes seks Zava-optagelser. Generatoren bruger `pyttsx3` og en installeret systemstemme til tekst-til-tale; den dokumenterede Windows-opsætning bruger SAPI5. Den genererede stemme og lydens egenskaber afhænger af maskinen.

Opret et Python-miljø fra roden af lageret, og generer filerne. Hvis du allerede har en passende WAV-fil, kan du springe dette trin over.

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

> **Fejlfinding:** Der kræves en fungerende systemtalegenerator og -stemme. Hvis genereringen mislykkes, kan du i stedet bruge din egen korte PCM-WAV-fil. Eksisterende eksempelfiler, der ikke er tomme, springes over af generatoren.

Filerne skrives til `samples/audio/`:

| Fil | Scenarie |
|------|----------|
| `zava-customer-inquiry.wav` | Et spørgsmål om en batteridrevet boremaskine |
| `zava-product-review.wav` | En anmeldelse af indendørsmaling |
| `zava-support-call.wav` | En supportanmodning om en værktøjskasse |
| `zava-project-planning.wav` | Planlægning af et terrasseprojekt |
| `zava-workshop-setup.wav` | Beskrivelse af et værksted |
| `zava-full-project-walkthrough.wav` | En længere gennemgang af en renovering |

De forventede ord findes i `samples/audio/generate_samples.py`. Hav dem ved hånden, så du kan kontrollere, hvad modellen hørte.

### Forstå din WAV-fil

En WAV-fil er en beholder til lyd. **PCM** er en måde at gemme ukomprimeret lyd i den på. « **Samplingsfrekvens** er antallet af lydmålinger pr. sekund: 16 kHz betyder 16.000 målinger hvert sekund. **Mono** betyder én lydkanal.

Til en indledende optagelse kan du prøve en kort, tydeligt udtalt, mono PCM-WAV-fil på 16 kHz og 16 bit. Det er et praktisk testinput, ikke en garanti for kompatibilitet eller nøjagtighed. Eksemplerne omsampler ikke dit input eksplicit. Python læser PCM-WAV-filer ved hjælp af standardmodulet `wave` . JavaScript og C# læser WAV-filens RIFF-blokke for at finde formatet og lyddataene, også når der er ekstra blokke.

Du kan undersøge egenskaberne for en PCM-WAV-fil ved hjælp af Pythons standardmodul `wave` . Erstat om nødvendigt eksempelstien med stien til din fil fra roden af lageret:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Den samme kommando fungerer i PowerShell; behold de fremadrettede skråstreger i Python-strengen. En 16-bit sample har en bredde på to byte. Denne kontrol viser grundlæggende egenskaber, men garanterer ikke, at modellen accepterer eller transskriberer lyden korrekt. Hvis `wave` ikke kan åbne din optagelse, skal du eksportere en kompatibel PCM-WAV-fil og prøve igen.

---

## Øvelse 2 – Kør et eksempel

Hvert eksempel accepterer én filsti. Hvis der ikke angives nogen sti, søger det efter alle `zava-*.wav` filer i `samples/audio/`. Begynd med en kort optagelse, så du kan kontrollere resultatet, før du prøver en længere.

### Python

Installer kravene i det valgte Python-miljø, og kør derefter eksemplet fra roden af lageret:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

I PowerShell bruger de tilsvarende stier omvendte skråstreger:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Programmet downloader modellen, hvis den ikke allerede er cachelagret, indlæser den, udskriver den genkendte tekst og lukker lydsessionen. For filer, der er længere end 30 sekunder, opretter det midlertidige PCM-WAV-segmenter og sammenføjer deres transskriptioner. Det rydder op i den midlertidige mappe, når segmentkonteksten afsluttes, og aflæser modellen og lukker manageren i en `finally` -blok.

### JavaScript

Installer afhængighederne fra JavaScript-mappen, og kør derefter eksemplet fra roden af lageret:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

I PowerShell skal du bruge de samme kommandoer med `javascript\foundry-local-whisper.mjs` og `samples\audio\zava-customer-inquiry.wav` i den sidste kommando.

Eksemplet opretter en `AudioSession`, angiver anmodningens sprog som `"en"`og udskriver `speechResult` elementets tekst. Det frigiver sessionen og manageren og aflæser modellen i `finally`; det starter ikke en webtjeneste.

### C#

Kør det eksisterende projekt fra roden af lageret. `whisper` vælger denne øvelse i projektets kommandorouter:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Den tilsvarende sti i PowerShell er:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Eksemplet opretter en indbygget `AudioSession`, angiver sproget som `"en"` via `RequestOptions`og aktiverer streaming. Det indsamler `SpeechSegmentItem` tekst, før transskriptionen udskrives. Sessionen frigives, og modellen aflæses efter vellykket behandling.

> **Fejlfinding:** Hvis modellen mangler i kataloget eller ikke kan indlæses, skal du kontrollere din enhed, kørselstid, diskplads og Foundry Local-installation. Den første modeldownload kan tage flere minutter.

---

## Øvelse 3 – Følg koden

Følg nu optagelsen fra modelvalg til transskription. Kodestykkerne nedenfor er uddrag fra de eksisterende eksempler, ikke selvstændige programmer; kør filerne fra øvelse 2 for at medtage opsætning og oprydning.

### Begynd med en model

I Python er aliaset det brugervenlige navn, der bruges til at finde modellen i kataloget:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Det komplette eksempel kontrollerer, om modellen mangler, downloader den om nødvendigt og indlæser den. Denne klargøring gør modellen tilgængelig for en lydsession.

### Tilføj en anmodning

Python-eksemplet repræsenterer en optagelse eller et segment som et lydelement. Dette uddrag bruger en valgt `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` angiver den fil, der skal transskriberes. Det fulde eksempel opretter og lukker anmodningen i en konteksthåndtering, som vist nedenfor.

### Behandl anmodningen

Sessionen håndterer transskriptionshandlingen. « `audio_chunks()` -konteksthåndteringen leverer den oprindelige sti for en kort fil eller midlertidige segmentstier for en længere fil; anmodnings- og svarkonteksthåndteringer frigiver deres ressourcer efter brug:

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

Sessionsindstillingerne anmoder om engelsk transskription. Hjælpefunktionen læser WAV-lydrammer med `wave` og rydder op i den midlertidige mappe, når konteksten afsluttes, også hvis der opstår en undtagelse. Eksemplets hjælpefunktion `transcription_text()` sammenføjer tekst fra `SpeechResultItem` og `TextItem` svar samt `TextItem` dele i et `MessageItem`. Den udløser en fejl, hvis der ikke returneres nogen transskriptionstekstelementer.

### Sammenlign JavaScript-sessionen

JavaScript-eksemplet bruger også en indbygget session. Dette uddrag forudsætter, at `AudioSession`, `Request`og `Item` er importeret, og at modellen allerede er indlæst:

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

Den `audioPath` henviser til den oprindelige korte WAV-fil eller et af de midlertidige segmenter fra en længere optagelse. Det fulde eksempel opretter én session og genbruger den til hver fil eller hvert segment.

### Sammenlign C# -sessionen

C# -eksemplet bruger også en indbygget session, men anmoder om streamede resultater. Hjælpefunktionen samler hvert segment i en transskription i stedet for at udskrive segmenterne, efterhånden som de ankommer. Dette uddrag forudsætter, at sessionen allerede er oprettet, og at streaming er aktiveret:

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

Den fulde hjælpefunktion returnerer `transcript.ToString()`. Når svarelementerne, det endelige svar og sessionen frigives, frigøres deres ressourcer.

---

## Øvelse 4 – Sammenlign korte og lange optagelser

Sammenlign først den korte transskription med teksten i generatoren. Vær især opmærksom på produktnavne, tal og tekniske udtryk. Modellens output kan variere, så en plausibel transskription er ikke nødvendigvis korrekt.

I en Windows x64-test med JavaScript SDK 2.5.0 genererede en kort optagelse tekst, men produktnavnene blev genkendt forkert; der blev ikke returneret nogen lydvarighed. Eksemplets udskrevne forløbne tid er behandlingstid, ikke optagelsens varighed.

Prøv derefter en længere optagelse, og læg mærke til forskellene mellem implementeringerne:

| Forløb | Tilgang til lang lyd i lageret |
|-------|---------------------------------------|
| Python | Bruger `wave` til at læse PCM-WAV-lydrammer, skriver midlertidige segmenter for filer, der er længere end 30 sekunder, og sammenføjer deres transskriptioner. |
| JavaScript | Finder format- og datablokkene i en PCM-WAV-fil, skriver midlertidige segmenter for filer, der er længere end 30 sekunder, og sammenføjer deres transskriptioner. |
| C# | Finder format- og datablokkene i en PCM-WAV-fil og bruger midlertidige segmenter på 30 sekunder, før resultaterne sammenføjes. |

> **Vigtigt:** Opdeling i segmenter garanterer ikke en fuldstændig transskription. I en Windows x64-test nåede Python- og JavaScript- `whisper-medium` eksemplerne til slutningen af den lange optagelse, men udelod store passager undervejs. En sammenligning på 15 sekunder genskabte mere af den optagelse, men overså flere ord i to andre. Gennemgå hele transskriptionen i forhold til kilden, ikke kun begyndelsen og slutningen. Resultaterne kan variere afhængigt af model og enhed.

JavaScript- og C# -segmentopdelerne understøtter ukomprimerede PCM-WAV-filer med samples på 8, 16, 24 eller 32 bit; de afviser fejlformaterede eller ikke-understøttede formater. Det er ikke fastslået, at komprimeret lyd, MP3 og M4A understøttes af disse eksempler fra lageret. Alle tre eksempler rydder op i midlertidige segmentfiler efter behandlingen, også hvis transskriberingen mislykkes. Brug kun optagelser, du har tilladelse til at behandle.

### Prøv eksemplerne til batchbehandling

Når en kort fil fungerer, kan du køre det valgte eksempel **uden et filargument** fra roden af lageret. Det finder alle `zava-*.wav` filer, herunder den længere gennemgang, hvis den findes:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

I PowerShell skal du bruge `python python\foundry-local-whisper.py` eller `node javascript\foundry-local-whisper.mjs`; C# -kommandoen er den samme. Disse kommandoer kan tage lang tid: Kør kun det forløb, du vil udforske.

### Sammenlign med det, du hørte

1. Vælg et kort eksempel, og find dets `text` i `samples/audio/generate_samples.py`. Læs originalen, mens du lytter til optagelsen.
2. Sammenlign transskriptionen med teksten. Bemærk ét produktnavn, tal eller teknisk udtryk, som modellen genkendte korrekt, og ét, den overså. Hvis der ikke er fejl, kan du prøve en anden optagelse.
3. Hvis du har konfigureret et lydspor på et andet sprog, skal du køre **den samme WAV** med det og sammenligne udeladelser og formuleringer. Forskelle kan skyldes anmodningsvejen eller modelvarianten; dette er en observationsøvelse, ikke en paritetstest.
4. Transskriber eventuelt `zava-full-project-walkthrough.wav` eksplicit. Hold øje med chunk-meddelelser i det valgte spor, og kontrollér derefter starten, en tilsyneladende grænse og slutningen i forhold til originalen. Stop og undersøg, hvis behandlingen mislykkes; et vellykket output beviser ikke, at alt er dækket.

> **Tip:** En chunk er et kort afsnit af en optagelse. Alle tre eksempler opdeler lange lydoptagelser ved faste grænser på 30 sekunder, ikke ved sætningsgrænser, så ord eller kontekst nær en opdeling kan gå tabt eller blive ændret.

### Spørgsmål til overvejelse

1. Hvilke ord hørte modellen forkert, og hvordan kan du kontrollere dem?
2. Hvilke oplysninger kan gå tabt, når en sætning krydser en chunk-grænse?
3. Hvorfor kan en transskription have brug for menneskelig gennemgang, før den deles?

---

## Øvelse 5 - Eksperimentér og foretag fejlfinding

Prøv en lille ændring af dit input, og observer resultatet. Et stille rum, tydelig tale og en kort optagelse gør det lettere at afgøre, om pipelinen fungerer.

1. **Optag en kort sætning:** Gem en PCM WAV ved hjælp af dit sædvanlige optageværktøj, undersøg dens egenskaber som i øvelse 1, og angiv dens sti til et eksempel. Sammenlign transskriptionen med din sætning.
2. **Skift emne:** Prøv et andet Zava-eksempel eller din egen autoriserede optagelse. Kontrollér, om navne og tal genkendes pålideligt.
3. **Brug teksten i en chatopgave:** Når du har gennemgået transskriptionen for fejl, skal du indsætte et kort uddrag i et chateksempel fra del 3 og bede om et resumé. Sammenlign resuméet med transskriptionen; det kan introducere yderligere fejl.

Hvis et resultat ikke er som forventet, kan du bruge symptomet til at indsnævre det næste trin:

| Symptom | Hvad skal kontrolleres |
|---------|---------------|
| Filen blev ikke fundet, eller der er ingen eksempler | Kør fra rodmappen i repositoryet, kontrollér stien og filtypenavnet, eller generér eksempel-WAV-filerne i øvelse 1. |
| Modeldownload eller indlæsning mislykkes | Kontrollér forbindelsen ved den første download, ledig diskplads, runtime-version og understøttelse af enheden. C# outputtet rapporterer også status for konfiguration af eksekveringsudbyderen. |
| WAV-filen kan ikke læses eller opdeles i chunks | Undersøg formatet og varigheden; eksportér en ukomprimeret PCM WAV, og prøv igen. |
| Tom eller upræcis transskription | Prøv en kort, tydelig engelsk optagelse, kontrollér sprogindstillingen, og sammenlign med originalen. Python rapporterer en fejl, hvis svaret ikke indeholder nogen transskriptionstekstelementer. |
| Langt output ser ufuldstændigt ud | Sammenlign hele transskriptionen med kilden. Prøv kortere optagelser eller manuelt klargjorte kortere segmenter, og gennemgå også disse resultater; kortere segmenter er ikke garanteret komplette. |

---

## Vigtigste pointer

Du er gået fra en tekstprompt til et lydinput, mens inferensen stadig foregår lokalt. Kataloget hjælper stadig med at finde og indlæse en model, men transskription bruger lydspecifikke API'er.

Eksemplerne i repositoryet bruger forskellige anmodningsveje for lyd og håndtering af lange filer. Sammenlign deres resultater i stedet for at antage, at nøjagtighed eller dækning er ens.

| Begreb | Hvad du skal huske |
|---------|------------------|
| Klargøring af modellen | Vælg, download om nødvendigt, og indlæs `whisper-medium`. |
| Sprog | Alle tre eksempler anmoder om engelsk. Gennemgå altid outputtet. |
| Lydhåndtering | Alle tre opdeler længere PCM WAV-filer i chunks; Python bruger `wave`, mens JavaScript og C# finder RIFF-formatet og data-chunkene. |
| Verifikation | Paritet for lang lyd og transskriptionsnøjagtighed er ikke blevet fastslået. |

---

## Ressourcer

- [Microsoft Learn: Transskriber lydfiler med Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrer med inferens-SDK'er](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Næste trin

Fortsæt til [Del 10: Brug af brugerdefinerede modeller eller Hugging Face-modeller](part10-custom-models.md) for at undersøge, hvordan du tilføjer en anden model til Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->