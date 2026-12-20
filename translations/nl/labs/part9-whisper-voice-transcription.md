![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Deel 9: Spraaktranscriptie met Whisper en Foundry Local

> **Doel:** Gebruik een lokaal Whisper-model om een audio-opname om te zetten in tekst en vergelijk het transcript vervolgens met wat er is gezegd.

## Overzicht

In de eerdere labs stuurde je tekst naar een chatmodel. Hier gebruik je in plaats daarvan een spraak-naar-tekstmodel: het neemt een opname en geeft de woorden terug die het herkent.

De Python-, JavaScript- en C# -voorbeelden laden `whisper-medium` via Foundry Local en transcriberen bestanden op je apparaat. Voor de eerste uitvoering is mogelijk een internetverbinding nodig om de SDK-afhankelijkheden en het model te downloaden.

---

## Leerdoelen

Na afloop van dit lab kun je:

- Het verschil uitleggen tussen chatgeneratie en spraak-naar-tekst.
- Een audiomodel voorbereiden en een transcriptievoorbeeld uitvoeren in de taal van je keuze.
- Een transcript vergelijken met de bron en herkenningsfouten vaststellen.
- De verschillende aanpakken voor lange audio beschrijven die de voorbeelden gebruiken.

---

## Vereisten

Voltooi [Deel 2: Een diepgaande verkenning van de Foundry Local SDK](part2-foundry-local-sdk.md) en [Deel 3: SDK's en API's](part3-sdk-and-apis.md). Kies één taaltrack en zorg dat je apparaat voldoende schijfruimte heeft voor het model.

| Track | Runtime | Voorbeeld |
|-------|---------|--------|
| Python | Python 3.11–3.14 voor de workshopvereisten | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 of hoger | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Opmerking:** Beschikbaarheid van modellen, downloadgrootte en compatibele hardware kunnen variëren. De voorbeelden vragen de `whisper-medium` alias aan; de SDK selecteert een beschikbare variant. Het C# -voorbeeld zoekt ook uitvoeringsproviders op en registreert ze zo nodig.

---

## Hoe transcriptie werkt

Stel je het model voor als een luisteraar die aantekeningen maakt. Een opname wordt naar het spraakmodel gestuurd, dat een teksttranscript oplevert. Anders dan bij de chatvoorbeelden begint deze taak niet met een gebruikersbericht voor een conversatiemodel.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

De voorbeelden maken een audio-item aan op basis van het bestandspad en sturen dit naar een native `AudioSession`. Alle drie vragen om Engelse transcriptie. C# verwerkt intern gestreamde spraaksegmenten en drukt vervolgens voor elk bestand of elke chunk het voltooide transcript af.

| Stap | Python-voorbeeld | JavaScript-voorbeeld | C# -voorbeeld |
|------|---------------|-------------------|-----------|
| Een model selecteren | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Het voorbereiden | `model.download()` en `model.load()` | `model.download()` en `model.load()` | `model.DownloadAsync()` en `model.LoadAsync()` |
| Transcriberen | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Tekst uitlezen | `transcription_text(response)` haalt tekst op uit responsitems | Zoek het `speechResult` -item en lees `result.text` | Het voorbeeld voegt de `SpeechSegmentItem.Text` waarden samen |

> **Opmerking:** [De audiohandleiding van Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) demonstreert native audiosessies en audio-items. Het Python-voorbeeld verwerkt ook tekst in `MessageItem` responses.

---

## Oefening 1 - Audio voorbereiden

Je kunt een korte WAV-opname van jezelf gebruiken of de zes Zava-opnamen van de workshop genereren. De generator gebruikt `pyttsx3` en een geïnstalleerde systeemstem voor tekst-naar-spraak; de gedocumenteerde Windows-configuratie gebruikt SAPI5. De gegenereerde stem en audio-eigenschappen zijn afhankelijk van de machine.

Maak vanuit de hoofdmap van de repository een Python-omgeving aan en genereer de bestanden. Als je al een geschikt WAV-bestand hebt, kun je deze stap overslaan.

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

> **Problemen oplossen:** Een werkende systeemspraakengine en stem zijn vereist. Als het genereren mislukt, gebruik dan je eigen korte PCM WAV-bestand. Bestaande voorbeeldbestanden die niet leeg zijn, worden door de generator overgeslagen.

De bestanden worden opgeslagen in `samples/audio/`:

| Bestand | Scenario |
|------|----------|
| `zava-customer-inquiry.wav` | Een vraag over een accuboormachine |
| `zava-product-review.wav` | Een beoordeling van muurverf voor binnen |
| `zava-support-call.wav` | Een supportverzoek over een gereedschapskist |
| `zava-project-planning.wav` | Een vlonderproject plannen |
| `zava-workshop-setup.wav` | Een werkplaats beschrijven |
| `zava-full-project-walkthrough.wav` | Een langere rondleiding bij een renovatie |

De verwachte woorden staan in `samples/audio/generate_samples.py`. Houd dit bestand bij de hand zodat je kunt controleren wat het model heeft gehoord.

### Je WAV-bestand begrijpen

Een WAV-bestand is een container voor audio. **PCM** is een manier om ongecomprimeerd geluid daarin op te slaan. De **samplefrequentie** is het aantal geluidsmetingen per seconde: 16 kHz betekent 16.000 metingen per seconde. **Mono** betekent één audiokanaal.

Probeer voor een eerste opname een korte, duidelijk ingesproken, mono PCM WAV van 16 kHz en 16 bits. Dit is een praktische testinvoer, geen garantie op compatibiliteit of nauwkeurigheid. De voorbeelden resamplen je invoer niet expliciet. Python leest PCM WAV-bestanden met de standaard `wave` -module. JavaScript en C# lezen de RIFF-chunks van de WAV om de indeling en audiogegevens te vinden, ook wanneer er extra chunks aanwezig zijn.

Je kunt de eigenschappen van een PCM WAV inspecteren met de standaard `wave` -module van Python. Vervang vanuit de hoofdmap van de repository zo nodig het voorbeeldpad door het pad naar je bestand:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Dezelfde opdracht werkt in PowerShell; gebruik schuine strepen in de Python-tekenreeks. Een sample van 16 bits heeft een breedte van twee bytes. Deze controle geeft basisinformatie weer, maar garandeert niet dat het model de audio accepteert of nauwkeurig transcribeert. Als `wave` je opname niet kan openen, exporteer dan een compatibele PCM WAV en probeer het opnieuw.

---

## Oefening 2 - Een voorbeeld uitvoeren

Elk voorbeeld accepteert één bestandspad. Zonder pad zoekt het naar alle `zava-*.wav` -bestanden in `samples/audio/`. Begin met een korte opname, zodat je het resultaat kunt controleren voordat je een langere probeert.

### Python

Installeer de vereisten in de Python-omgeving van je keuze en voer het voorbeeld vervolgens uit vanuit de hoofdmap van de repository:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

Gebruik in PowerShell de overeenkomstige paden met backslashes:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Het programma downloadt het model als het nog niet in de cache staat, laadt het, drukt de herkende tekst af en sluit de audiosessie. Voor bestanden die langer zijn dan 30 seconden maakt het tijdelijke PCM WAV-chunks aan en voegt het de bijbehorende transcripten samen. De tijdelijke map wordt opgeruimd wanneer de chunkcontext wordt afgesloten, en het model wordt ontladen en de manager wordt gesloten in een `finally` -blok.

### JavaScript

Installeer de afhankelijkheden vanuit de JavaScript-map en voer het voorbeeld vervolgens uit vanuit de hoofdmap van de repository:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

Gebruik voor PowerShell dezelfde opdrachten met `javascript\foundry-local-whisper.mjs` en `samples\audio\zava-customer-inquiry.wav` in de laatste opdracht.

Het voorbeeld maakt een `AudioSession`aan, stelt de aanvraagt taal in op `"en"`en drukt de tekst van het `speechResult` -item af. Het sluit de sessie en manager af en ontlaadt het model in `finally`; het start geen webservice.

### C#

Voer het bestaande project uit vanuit de hoofdmap van de repository. `whisper` selecteert deze oefening in de opdrachtrouter van het project:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Het overeenkomstige PowerShell-pad is:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Het voorbeeld maakt een native `AudioSession`aan, stelt de taal in op `"en"` via `RequestOptions`en schakelt streaming in. Het verzamelt `SpeechSegmentItem` tekst voordat het transcript wordt afgedrukt. Na succesvolle verwerking wordt de sessie afgesloten en het model ontladen.

> **Problemen oplossen:** Als het model ontbreekt in de catalogus of niet kan worden geladen, controleer dan je apparaat, runtime, schijfruimte en installatie van Foundry Local. Het downloaden van het eerste model kan enkele minuten duren.

---

## Oefening 3 - De code volgen

Volg nu de opname vanaf de modelselectie tot aan het transcript. De onderstaande fragmenten zijn uittreksels uit de bestaande voorbeelden, geen zelfstandige programma's; voer de bestanden uit Oefening 2 uit om ook de configuratie en opruiming mee te nemen.

### Begin met een model

In Python is de alias de gebruiksvriendelijke naam waarmee het model in de catalogus wordt gevonden:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Het volledige voorbeeld controleert of een model ontbreekt, downloadt het zo nodig en laadt het. Door deze voorbereiding is het model beschikbaar voor een audiosessie.

### Een aanvraag toevoegen

In het Python-voorbeeld wordt een opname of chunk voorgesteld als audio-item. Dit fragment gebruikt een geselecteerd `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` geeft aan welk bestand moet worden getranscribeerd. Het volledige voorbeeld maakt de aanvraag aan en sluit deze af met een contextmanager, zoals hierna wordt getoond.

### De aanvraag verwerken

De sessie beheert de transcriptiebewerking. De `audio_chunks()` -contextmanager levert het oorspronkelijke pad op voor een kort bestand, of paden naar tijdelijke chunks voor een langer bestand; de contextmanagers voor aanvragen en responses geven hun resources na gebruik vrij:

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

De sessieopties vragen om Engelse transcriptie. De helper leest WAV-frames met `wave` en ruimt de tijdelijke map op wanneer de context wordt afgesloten, ook bij een uitzondering. De `transcription_text()` -helper van het voorbeeld voegt tekst samen uit `SpeechResultItem` en `TextItem` responses, evenals `TextItem` -delen in een `MessageItem`. Er wordt een fout gegenereerd als er geen transcriptietekstitems worden teruggegeven.

### De JavaScript-sessie vergelijken

Ook het JavaScript-voorbeeld gebruikt een native sessie. Dit fragment gaat ervan uit dat `AudioSession`, `Request`, en `Item` zijn geïmporteerd en dat het model al is geladen:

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

De `audioPath` verwijst naar de oorspronkelijke korte WAV of naar een van de tijdelijke chunks voor een langere opname. Het volledige voorbeeld maakt één sessie aan en hergebruikt die voor elk bestand of elke chunk.

### De C# -sessie vergelijken

Het C# -voorbeeld gebruikt ook een native sessie, maar vraagt om streamingresultaten. De helper verzamelt elk segment in een transcript in plaats van de segmenten meteen af te drukken. Dit fragment gaat ervan uit dat de sessie al is aangemaakt en streaming is ingeschakeld:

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

De volledige helper retourneert `transcript.ToString()`. Door de response-items, de uiteindelijke response en de sessie af te sluiten, worden de bijbehorende resources vrijgegeven.

---

## Oefening 4 - Korte en lange opnamen vergelijken

Vergelijk eerst het korte transcript met de tekst in de generator. Let vooral op productnamen, getallen en technische termen. De modeluitvoer kan variëren; een aannemelijk transcript is dus niet noodzakelijk correct.

Bij een test op Windows x64 met JavaScript SDK 2.5.0 leverde een korte opname tekst op, maar werden productnamen verkeerd herkend; er werd geen audioduur geretourneerd. De door het voorbeeld afgedrukte verstreken tijd is de verwerkingstijd, niet de duur van de opname.

Probeer daarna een langere opname en noteer de verschillen tussen de implementaties:

| Track | Aanpak voor lange audio in de repository |
|-------|---------------------------------------|
| Python | Gebruikt `wave` om PCM WAV-frames te lezen, schrijft tijdelijke chunks voor bestanden langer dan 30 seconden en voegt de transcripten samen. |
| JavaScript | Zoekt de indelings- en gegevenschunks in een PCM WAV, schrijft tijdelijke chunks voor bestanden langer dan 30 seconden en voegt de transcripten samen. |
| C# | Zoekt de indelings- en gegevenschunks in een PCM WAV en gebruikt tijdelijke chunks van 30 seconden voordat de resultaten worden samengevoegd. |

> **Belangrijk:** Chunking garandeert geen volledig transcript. In een test op Windows x64 bereikten de Python- en JavaScript- `whisper-medium` voorbeelden het einde van de lange opname, maar lieten ze aanzienlijke passages daarin weg. Bij een vergelijking met chunks van 15 seconden werd meer van die opname herkend, maar werden in twee andere opnamen meer woorden gemist. Controleer het volledige transcript aan de hand van de bron, niet alleen het begin en einde. Resultaten kunnen per model en apparaat verschillen.

De JavaScript- en C# -chunkers ondersteunen ongecomprimeerde PCM WAV-bestanden met samples van 8, 16, 24 of 32 bits; ze weigeren ongeldige of niet-ondersteunde indelingen. Van gecomprimeerde audio, MP3 en M4A is niet vastgesteld dat deze door de voorbeelden in deze repository worden ondersteund. Alle drie de voorbeelden ruimen tijdelijke chunkbestanden na verwerking op, ook als de transcriptie mislukt. Gebruik alleen opnamen die je mag verwerken.

### Probeer de batchvoorbeelden

Zodra een kort bestand werkt, voer je het voorbeeld van je keuze uit **zonder bestandsargument** vanuit de hoofdmap van de repository. Het zoekt alle `zava-*.wav` -bestanden, waaronder de langere rondleiding als die aanwezig is:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

Gebruik in PowerShell `python python\foundry-local-whisper.py` of `node javascript\foundry-local-whisper.mjs`; de C# -opdracht is hetzelfde. Deze opdrachten kunnen behoorlijk lang duren: voer alleen de track uit die je wilt verkennen.

### Vergelijk met wat je hebt gehoord

1. Kies een kort voorbeeld en zoek de `text` in `samples/audio/generate_samples.py`. Lees de oorspronkelijke tekst terwijl je naar de opname luistert.
2. Vergelijk het transcript met die tekst. Noteer één productnaam, getal of technische term die het model correct herkende en één die het miste. Probeer een andere opname als er geen fouten zijn.
3. Als je een andere taaltrack hebt ingesteld, voer dan de **zelfde WAV** daarmee uit en vergelijk wat is weggelaten en de formulering. Verschillen kunnen voortkomen uit het aanvraagpad of de modelvariant; dit is een observatieoefening, geen pariteitstest.
4. Transcribeer desgewenst `zava-full-project-walkthrough.wav` expliciet. Let op chunkberichten in de gekozen track en controleer vervolgens het begin, een schijnbare grens en het einde aan de hand van het origineel. Stop en onderzoek het als de verwerking mislukt; geslaagde uitvoer bewijst niet dat alles is verwerkt.

> **Tip:** Een chunk is een kort gedeelte van een opname. Alle drie de voorbeelden splitsen lange audio op vaste grenzen van 30 seconden, niet op zinsgrenzen. Daardoor kunnen woorden of context rond een splitsing verloren gaan of veranderen.

### Vragen om over na te denken

1. Welke woorden heeft het model verkeerd verstaan, en hoe zou je dat kunnen controleren?
2. Welke informatie kan verloren gaan wanneer een zin over een chunkgrens loopt?
3. Waarom moet een transcript mogelijk door iemand worden gecontroleerd voordat het wordt gedeeld?

---

## Oefening 5 - Experimenteren en problemen oplossen

Breng een kleine wijziging aan in je invoer en bekijk het resultaat. In een stille ruimte, met duidelijke spraak en een korte opname, kun je makkelijker vaststellen of de pipeline werkt.

1. **Neem een korte zin op:** Sla een PCM-WAV-bestand op met je gebruikelijke opnametool, bekijk de eigenschappen zoals in oefening 1 en geef het pad door aan een van de voorbeelden. Vergelijk het transcript met je zin.
2. **Verander het onderwerp:** Probeer een ander Zava-voorbeeld of je eigen opname waarvoor je toestemming hebt. Controleer of namen en getallen betrouwbaar worden herkend.
3. **Gebruik de tekst in een chataak:** Plak na controle van het transcript op fouten een kort gedeelte in een chatvoorbeeld uit deel 3 en vraag om een samenvatting. Vergelijk de samenvatting met het transcript; er kunnen extra fouten in staan.

Als het resultaat niet aan je verwachtingen voldoet, gebruik dan het symptoom om de volgende stap te bepalen:

| Symptoom | Wat je moet controleren |
|---------|---------------|
| Bestand niet gevonden of geen voorbeelden | Voer de opdracht uit vanuit de hoofdmap van de repository, controleer het pad en de extensie, of genereer de voorbeeld-WAV-bestanden in oefening 1. |
| Downloaden of laden van het model mislukt | Controleer de verbinding voor de eerste download, de beschikbare schijfruimte, de runtimeversie en de ondersteuning van het apparaat. De C# #-uitvoer meldt ook de status van de configuratie van de uitvoeringsprovider. |
| WAV-bestand kan niet worden gelezen of in chunks worden verdeeld | Controleer de indeling en duur; exporteer een ongecomprimeerd PCM-WAV-bestand en probeer het opnieuw. |
| Leeg of onnauwkeurig transcript | Probeer een korte, duidelijke Engelse opname, controleer de taalinstelling en vergelijk het transcript met het origineel. Python meldt een fout als het antwoord geen items met transcriptietekst bevat. |
| Lange uitvoer lijkt onvolledig | Vergelijk het volledige transcript met de bron. Probeer kortere opnamen of handmatig voorbereide kortere segmenten en controleer ook die resultaten; kortere segmenten zijn niet gegarandeerd volledig. |

---

## Belangrijkste punten

Je bent overgestapt van een tekstprompt naar audio-invoer, terwijl de inferentie lokaal blijft. De catalogus helpt nog steeds bij het vinden en laden van een model, maar voor transcriptie worden audio-specifieke API's gebruikt.

De repositoryvoorbeelden gebruiken verschillende aanvraagpaden voor audio en verschillende manieren om lange bestanden te verwerken. Vergelijk hun resultaten in plaats van ervan uit te gaan dat nauwkeurigheid of dekking gelijkwaardig is.

| Concept | Wat je moet onthouden |
|---------|------------------|
| Model voorbereiden | Selecteren, indien nodig downloaden en laden `whisper-medium`. |
| Taal | Alle drie de voorbeelden vragen om Engels. Controleer de uitvoer altijd. |
| Audioverwerking | Alle drie verwerken langere PCM-WAV-bestanden in chunks; Python gebruikt `wave`, terwijl JavaScript en C# # de RIFF-indeling en gegevenschunks opsporen. |
| Verificatie | Pariteit bij lange audio en de nauwkeurigheid van transcriptie zijn niet vastgesteld. |

---

## Bronnen

- [Microsoft Learn: audiobestanden transcriberen met Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: integreren met inferentie-SDK's](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Volgende stap

Ga verder naar [Deel 10: Aangepaste of Hugging Face-modellen gebruiken](part10-custom-models.md) om te ontdekken hoe je een ander model naar Foundry Local kunt halen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->