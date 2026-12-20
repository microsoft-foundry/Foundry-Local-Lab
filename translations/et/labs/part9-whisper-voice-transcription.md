![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 9. osa: kõne transkribeerimine Whisperi ja Foundry Localiga

> **Eesmärk:** Kasuta kohalikku Whisperi mudelit helisalvestise tekstiks teisendamiseks ja võrdle seejärel transkriptsiooni öelduga.

## Ülevaade

Varasemates laborites saatsid teksti vestlusmudelile. Siin kasutad selle asemel kõnest tekstiks teisendamise mudelit: see võtab salvestise ja tagastab tuvastatud sõnad.

Pythoni, JavaScripti ja C# näited laadivad `whisper-medium` mudeli Foundry Locali kaudu ja transkribeerivad sinu seadmes olevaid faile. Esimesel käivitamisel võib SDK sõltuvuste ja mudeli allalaadimiseks vaja minna internetiühendust.

---

## Õpieesmärgid

Labori lõpuks oskad:

- Selgitada vestluse genereerimise ja kõnest tekstiks teisendamise erinevust.
- Valmistada ette helimudeli ja käivitada valitud keeles transkriptsiooninäite.
- Võrrelda transkriptsiooni algmaterjaliga ja tuvastada tuvastusvigu.
- Kirjeldada näidetes kasutatavaid pika heli töötlemise eri lähenemisviise.

---

## Eeldused

Läbi [2. osa: Foundry Local SDK põhjalik tutvustus](part2-foundry-local-sdk.md) ja [3. osa: SDK-d ja API-d](part3-sdk-and-apis.md). Vali üks keelevariant ja veendu, et sinu seadmes oleks mudeli jaoks piisavalt kettaruumi.

| Variant | Käituskeskkond | Näide |
|-------|---------|--------|
| Python | Töötoa nõuete jaoks Python 3.11–3.14 | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 või uuem | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Märkus:** Mudeli saadavus, allalaadimise maht ja ühilduv riistvara võivad erineda. Näidetes taotletakse `whisper-medium` pseudonüümi; SDK valib saadaoleva variandi. C# näide tuvastab käitusteenuse pakkujad ja vajaduse korral registreerib need.

---

## Kuidas transkribeerimine töötab

Kujutle mudelit kuulajana, kes teeb märkmeid. Salvestis antakse kõnemudelile, mis koostab tekstilise transkriptsiooni. Erinevalt vestlusnäidetest ei alga see ülesanne vestlusmudelile saadetavast kasutaja sõnumist.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Näited loovad failitee põhjal heliüksuse ja saadavad selle omakeelsele `AudioSession`. Kõik kolm taotlevad ingliskeelset transkriptsiooni. C# töötleb voogedastatavaid kõnesegmente sisemiselt ja prindib seejärel iga faili või lõigu täieliku transkriptsiooni.

| Samm | Pythoni näide | JavaScripti näide | C# näide |
|------|---------------|-------------------|-----------|
| Vali mudel | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Valmista see ette | `model.download()` ja `model.load()` | `model.download()` ja `model.load()` | `model.DownloadAsync()` ja `model.LoadAsync()` |
| Transkribeeri | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Loe tekst | `transcription_text(response)` eraldab vastuseüksustest teksti | Leia `speechResult` üksus ja loe `result.text` | Näide ühendab `SpeechSegmentItem.Text` väärtused |

> **Märkus:** [Microsoft Learn audio juhised](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) tutvustab omakeelseid heliseansse ja heliüksusi. Pythoni näide käsitleb ka teksti `MessageItem` vastustes.

---

## Harjutus 1 – heli ettevalmistamine

Võid kasutada enda lühikest WAV-salvestist või luua töötoa kuus Zava salvestist. Genereerija kasutab `pyttsx3` ja installitud süsteemi tekst-kõneks muutmise häält; dokumenteeritud Windowsi seadistus kasutab SAPI5. Genereeritud hääle ja heli omadused sõltuvad arvutist.

Loo hoidla juurkaustas Pythoni keskkond ja genereeri failid. Kui sul on juba sobiv WAV-fail, võid selle sammu vahele jätta.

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

> **Tõrkeotsing:** Vaja on töötavat süsteemi kõnemootorit ja häält. Kui genereerimine ebaõnnestub, kasuta selle asemel enda lühikest PCM WAV-faili. Generaator jätab olemasolevad mittetühjad näidisfailid vahele.

Failid kirjutatakse asukohta `samples/audio/`:

| Fail | Olukord |
|------|----------|
| `zava-customer-inquiry.wav` | Juhtmeta trelli puudutav küsimus |
| `zava-product-review.wav` | Sisevärvi arvustus |
| `zava-support-call.wav` | Tööriistakasti puudutav tugiteenuse päring |
| `zava-project-planning.wav` | Terrassiprojekti kavandamine |
| `zava-workshop-setup.wav` | Töötoa kirjeldus |
| `zava-full-project-walkthrough.wav` | Pikem renoveerimistööde ülevaade |

Oodatud sõnad leiad failist `samples/audio/generate_samples.py`. Hoia see käepärast, et kontrollida, mida mudel kuulis.

### Tutvu WAV-failiga

WAV-fail on helikonteiner. **PCM** on üks viis tihendamata heli selles salvestada. The **diskreetimissagedus** näitab helimõõtmiste arvu sekundis: 16 kHz tähendab 16 000 mõõtmist sekundis. **Mono** tähendab üht helikanalit.

Alustuseks proovi lühikest, selgelt räägitud, 16 kHz, mono, 16-bitist PCM WAV-faili. See on praktiline testisisend, mitte ühilduvuse ega täpsuse garantii. Näited ei muuda sisendi diskreetimissagedust selgesõnaliselt. Python loeb PCM WAV-faile standardse `wave` mooduli abil. JavaScript ja C# loevad WAV-faili RIFF-tükke, et leida vorming ja heliandmed, ka siis, kui fail sisaldab lisatükke.

PCM WAV-faili omadusi saad kontrollida Pythoni standardse `wave` mooduli abil. Käivita hoidla juurkaustas järgmine käsk ja vajaduse korral asenda näidistee enda failiga:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Sama käsk töötab PowerShellis; jäta Pythoni stringi sisse kaldkriipsud. 16-bitise näidise laius on kaks baiti. See kontroll kuvab põhiomadused, kuid ei taga, et mudel heli vastu võtab või selle täpselt transkribeerib. Kui `wave` ei suuda sinu salvestist avada, ekspordi ühilduv PCM WAV-fail ja proovi uuesti.

---

## Harjutus 2 – näite käivitamine

Iga näide võtab vastu ühe failitee. Kui teed pole antud, otsib see kõiki `zava-*.wav` faile asukohast `samples/audio/`. Alusta lühikese salvestisega, et saaksid tulemust kontrollida, enne kui pikemat proovid.

### Python

Installi nõuded valitud Pythoni keskkonnas ja käivita seejärel näide hoidla juurkaustast:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

PowerShellis kasuta samaväärseid radu, kus eraldajaks on längkriips:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Programm laadib mudeli alla, kui see pole vahemällu salvestatud, laadib selle, prindib tuvastatud teksti ja sulgeb heliseansi. Üle 30 sekundi pikkuste failide puhul loob see ajutised PCM WAV-lõigud ja ühendab nende transkriptsioonid. Ajutine kataloog koristatakse lõikude konteksti sulgemisel ning mudel laaditakse maha ja haldur suletakse plokis `finally` .

### JavaScript

Installi sõltuvused JavaScripti kataloogis ja käivita seejärel näide hoidla juurkaustast:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

PowerShellis kasuta samu käske, kuid lisa `javascript\foundry-local-whisper.mjs` ja `samples\audio\zava-customer-inquiry.wav` lõppkäsule.

Näide loob `AudioSession`ning määrab päringu keeleks `"en"`ja prindib `speechResult` üksuse teksti. See vabastab seansi ja halduri ning laadib mudeli maha kohas `finally`; veebiteenust see ei käivita.

### C#

Käivita olemasolev projekt hoidla juurkaustast. `whisper` valib selle harjutuse projekti käsuruuteri kaudu:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Samaväärne PowerShelli tee on:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Näide loob omakeelse `AudioSession`ja määrab keeleks `"en"` parameetri kaudu `RequestOptions`ning lubab voogedastuse. See kogub `SpeechSegmentItem` teksti enne transkriptsiooni printimist. Pärast edukat töötlemist seanss suletakse ja mudel laaditakse maha.

> **Tõrkeotsing:** Kui mudel kataloogist puudub või seda ei saa laadida, kontrolli oma seadet, käituskeskkonda, kettaruumi ja Foundry Locali installi. Esimese mudeli allalaadimine võib võtta mitu minutit.

---

## Harjutus 3 – koodi jälgimine

Jälgi nüüd salvestise teekonda mudeli valimisest transkriptsioonini. Allolevad koodilõigud on väljavõtted olemasolevatest näidetest, mitte eraldiseisvad programmid; nende seadistuse ja puhastuse nägemiseks käivita harjutuse 2 failid.

### Alusta mudelist

Pythonis on pseudonüüm sõbralik nimi, mille abil mudelit kataloogist otsitakse:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Täielik näide kontrollib, kas mudel puudub, laadib selle vajaduse korral alla ja laadib seejärel kasutamiseks. Nii muutub mudel heliseansi jaoks kättesaadavaks.

### Lisa päring

Pythoni näide esitab salvestise või lõigu heliüksusena. Selles väljavõttes kasutatakse valitud `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` määrab transkribeeritava faili. Täielik näide loob päringu ja sulgeb selle kontekstihalduris, nagu näidatud järgmises osas.

### Töötle päringut

Seanss haldab transkribeerimistoimingut. The `audio_chunks()` kontekstihaldur annab lühikese faili korral algse tee või pikema faili korral ajutiste lõikude teed; päringu ja vastuse kontekstihaldurid vabastavad pärast kasutamist ressursid:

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

Seansisuvandid taotlevad ingliskeelset transkriptsiooni. Abifunktsioon loeb WAV-kaadrid funktsiooniga `wave` ja koristab konteksti sulgemisel ajutise kataloogi, ka erandi korral. Näite `transcription_text()` abifunktsioon ühendab teksti `SpeechResultItem` ja `TextItem` vastustest ning `TextItem` osadest `MessageItem`. See annab vea, kui transkriptsiooniteksti üksusi ei tagastata.

### Võrdle JavaScripti seanssi

Ka JavaScripti näide kasutab omakeelset seanssi. See väljavõte eeldab, et `AudioSession`, `Request`ja `Item` on imporditud ning mudel juba laaditud:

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

The `audioPath` osutab algsele lühikesele WAV-failile või pikema salvestise ühele ajutisele lõigule. Täielik näide loob ühe seansi ja kasutab seda iga faili või lõigu jaoks uuesti.

### Võrdle C# seanssi

C# näide kasutab samuti omakeelset seanssi, kuid taotleb voogedastatavaid tulemusi. Abifunktsioon kogub iga segmendi transkriptsiooniks, selle asemel et segmente nende saabumisel printida. See väljavõte eeldab, et seanss on juba loodud ja voogedastus lubatud:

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

Täielik abifunktsioon tagastab `transcript.ToString()`. Vastuseüksuste, lõpliku vastuse ja seansi sulgemine vabastab nende ressursid.

---

## Harjutus 4 – lühikeste ja pikkade salvestiste võrdlemine

Võrdle esmalt lühikest transkriptsiooni generaatori tekstiga. Pööra erilist tähelepanu tootenimedele, numbritele ja tehnilistele terminitele. Mudeli väljund võib erineda, seega ei pruugi usutav transkriptsioon olla õige.

Windowsi x64 kontrollis JavaScripti SDK versiooniga 2.5.0 andis lühike salvestis teksti, kuid tootenimed tuvastati valesti; heli kestust ei tagastatud. Näite prinditud kulunud aeg näitab töötlemisaega, mitte salvestise kestust.

Proovi seejärel pikemat salvestist ja pane tähele teostuste erinevusi:

| Variant | Hoidlas kasutatav pika heli lähenemisviis |
|-------|---------------------------------------|
| Python | Kasutab `wave` PCM WAV-kaadrite lugemiseks, kirjutab üle 30 sekundi pikkuste failide jaoks ajutised lõigud ja ühendab nende transkriptsioonid. |
| JavaScript | Leiavad PCM WAV-failist vormingu- ja andmetükid, kirjutavad üle 30 sekundi pikkuste failide jaoks ajutised lõigud ja ühendavad nende transkriptsioonid. |
| C# | Leiavad PCM WAV-failist vormingu- ja andmetükid ning kasutavad tulemuste ühendamiseks ajutisi 30-sekundilisi lõike. |

> **Tähtis:** Tükeldamine ei taga täielikku transkriptsiooni. Windowsi x64 testis jõudsid Pythoni ja JavaScripti `whisper-medium` näited pika salvestise lõpuni, kuid jätsid vahelt välja olulisi lõike. 15-sekundiline võrdlus taastas sellest salvestisest rohkem, kuid jättis kahes teises rohkem sõnu vahele. Vaata kogu transkriptsioon algmaterjaliga võrreldes üle, mitte ainult algust ja lõppu. Tulemused võivad mudeli ja seadme järgi erineda.

JavaScripti ja C# tükeldajad toetavad tihendamata PCM WAV-faile 8-, 16-, 24- või 32-bitiste näidistega; vigased või toetamata vormingud lükatakse tagasi. Nende hoidla näidete põhjal pole tihendatud heli, MP3 ja M4A tugi kinnitatud. Kõik kolm näidet puhastavad ajutised lõikefailid pärast töötlemist, ka siis, kui transkribeerimine ebaõnnestub. Kasuta ainult salvestisi, mille töötlemiseks sul on luba.

### Proovi partiitöötluse näiteid

Kui lühike fail töötab, käivita valitud näide **ilma failiparameetrita** hoidla juurkaustast. See leiab kõik `zava-*.wav` failid, sealhulgas pikema ülevaate, kui see on olemas:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

PowerShellis kasuta `python python\foundry-local-whisper.py` või `node javascript\foundry-local-whisper.mjs`; C# käsk on sama. Nende käskude täitmine võib võtta palju aega: käivita ainult variant, mida soovid uurida.

### Võrdle kuulduga

1. Vali lühike näidis ja leia selle `text` asukohast `samples/audio/generate_samples.py`. Loe algteksti salvestist kuulates.
2. Võrdle transkriptsiooni selle tekstiga. Pane tähele üht tootenime, numbrit või tehnilist terminit, mille mudel õigesti ära tundis, ja üht, millest ta valesti aru sai. Kui vigu pole, proovi teist salvestist.
3. Kui sul on konfigureeritud veel üks keelerada, käivita **sama WAV** sellega ning võrdle väljajätte ja sõnastust. Erinevused võivad tuleneda päringuteest või mudeli variandist; see on vaatlusülesanne, mitte vastavustest.
4. Soovi korral transkribeeri `zava-full-project-walkthrough.wav` see eraldi. Jälgi valitud raja tükisõnumeid ning võrdle seejärel algse salvestisega algust, näilist piirikohta ja lõppu. Kui töötlemine ebaõnnestub, peatu ja uuri põhjust; edukas väljund ei tõesta, et kogu salvestis töödeldi.

> **Nõuanne:** Helilõik on salvestise lühike osa. Kõik kolm näidet jagavad pika heli kindlate 30-sekundiliste piiride, mitte lausepiiride järgi, mistõttu võivad lõike lähedal olevad sõnad või kontekst kaduma minna või muutuda.

### Küsimused, mille üle mõelda

1. Milliseid sõnu kuulis mudel valesti ja kuidas saaksid neid kontrollida?
2. Milline teave võib kaduma minna, kui lause ületab lõigu piiri?
3. Miks võib transkriptsioon enne jagamist vajada inimese ülevaatust?

---

## Harjutus 5 – katsetamine ja tõrkeotsing

Muuda sisendis midagi väikest ja jälgi tulemust. Vaikne ruum, selge kõne ja lühike salvestis aitavad paremini aru saada, kas töövoog toimib.

1. **Salvesta lühike lause:** Salvesta PCM WAV oma tavapärase salvestustööriistaga, kontrolli selle omadusi nagu harjutuses 1 ning anna faili asukoht ühele näitele. Võrdle transkriptsiooni oma lausega.
2. **Vaheta teemat:** Proovi teist Zava näidet või enda salvestist, mille kasutamiseks sul on luba. Kontrolli, kas nimed ja numbrid tuntakse usaldusväärselt ära.
3. **Kasuta teksti vestlusülesandes:** Pärast transkriptsiooni vigade kontrollimist kleebi lühike osa 3. osa vestlusnäitesse ja palu sellest kokkuvõtet. Võrdle kokkuvõtet transkriptsiooniga; kokkuvõttesse võib lisanduda uusi vigu.

Kui tulemus pole ootuspärane, kasuta järgmist sümptomit järgmise sammu kitsendamiseks:

| Sümptom | Mida kontrollida |
|---------|---------------|
| Faili ei leita või näiteid pole | Käivita käsk hoidla juurkaustast, kontrolli asukohta ja faililaiendit või loo harjutuses 1 näidis-WAV-failid. |
| Mudeli allalaadimine või laadimine ebaõnnestub | Kontrolli esmakordseks allalaadimiseks internetiühendust, vaba kettaruumi, käituskeskkonna versiooni ja seadme tuge. C# väljund näitab ka täitmisteenuse pakkuja seadistuse olekut. |
| WAV-faili ei saa lugeda ega osadeks jagada | Kontrolli vormingut ja kestust; ekspordi tihendamata PCM WAV-fail ning proovi uuesti. |
| Transkriptsioon on tühi või ebatäpne | Proovi lühikest ja selget ingliskeelset salvestist, kontrolli keeleseadet ning võrdle tulemust algsega. Python annab veateate, kui vastuses pole transkriptsiooniteksti sisaldavaid üksusi. |
| Pikk väljund näib poolik | Võrdle kogu transkriptsiooni algallikaga. Proovi lühemaid salvestisi või käsitsi ettevalmistatud lühemaid lõike ning vaata ka need tulemused üle; lühemad lõigud ei pruugi tingimata olla täielikud. |

---

## Peamised järeldused

Liikusid tekstipäringult helisisendile, hoides järeldamise kohalikuna. Mudelite kataloog aitab endiselt mudelit leida ja laadida, kuid transkriptsioon kasutab helipõhiseid API-sid.

Hoidla näited kasutavad erinevaid heli päringuteid ja pikkade failide käsitlemise viise. Võrdle nende tulemusi, selle asemel et eeldada, et täpsus või katvus on sama.

| Mõiste | Mida meeles pidada |
|---------|------------------|
| Mudeli ettevalmistamine | Vali mudel, laadi see vajaduse korral alla ja laadi see sisse `whisper-medium`. |
| Keel | Kõik kolm näidet kasutavad inglise keelt. Vaata väljund alati üle. |
| Heli käsitlemine | Kõik kolm jagavad pikemad PCM WAV-failid tükkideks; Python kasutab `wave`, JavaScript ja C# tuvastavad RIFF-vormingu ja andmetükid. |
| Kontrollimine | Pika heli töötlemise vastavust ja transkriptsiooni täpsust pole kindlaks tehtud. |

---

## Allikad

- [Microsoft Learn: helifailide transkribeerimine Foundry Localiga](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: järeldamise SDK-dega integreerimine](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Järgmine samm

Jätka jaotisega [10. osa: kohandatud või Hugging Face'i mudelite kasutamine](part10-custom-models.md) et uurida, kuidas tuua Foundry Locali teistsugune mudel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->