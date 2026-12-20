![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 9 dalis. Balso transkribavimas naudojant Whisper ir Foundry Local

> **Tikslas:** Naudoti vietinį Whisper modelį garso įrašui paversti tekstu, tada palyginti transkripciją su tuo, kas buvo pasakyta.

## Apžvalga

Ankstesniuose laboratoriniuose darbuose tekstą siuntėte pokalbių modeliui. Šiame darbe vietoj jo naudosite kalbos atpažinimo tekstu modelį: jis priima įrašą ir grąžina atpažintus žodžius.

Python, JavaScript ir C# pavyzdžiai įkelia `whisper-medium` per Foundry Local ir transkribuoja jūsų įrenginyje esančius failus. Pirmą kartą gali reikėti interneto ryšio, kad būtų atsisiųstos SDK priklausomybės ir modelis.

---

## Mokymosi tikslai

Baigę šį laboratorinį darbą galėsite:

- Paaiškinti skirtumą tarp pokalbio generavimo ir kalbos atpažinimo tekstu.
- Paruošti garso modelį ir paleisti transkribavimo pavyzdį pasirinkta kalba.
- Palyginti transkripciją su šaltiniu ir nustatyti atpažinimo klaidas.
- Apibūdinti skirtingus pavyzdžiuose taikomus ilgo garso apdorojimo būdus.

---

## Būtinosios sąlygos

Užbaikite [2 dalį. Išsami Foundry Local SDK apžvalga](part2-foundry-local-sdk.md) ir [3 dalį. SDK ir API](part3-sdk-and-apis.md). Pasirinkite vienos kalbos užduočių seką ir įsitikinkite, kad įrenginyje yra pakankamai vietos modeliui.

| Užduočių seka | Vykdymo aplinka | Pavyzdys |
|-------|---------|--------|
| Python | Python 3.11–3.14, kaip reikalaujama šiame praktiniame darbe | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 arba naujesnė versija | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Pastaba:** Modelio prieinamumas, atsisiuntimo dydis ir suderinama aparatinė įranga gali skirtis. Pavyzdžiuose nurodomas `whisper-medium` pseudonimas; SDK parenka prieinamą variantą. C# pavyzdys taip pat aptinka vykdymo teikėjus ir, jei reikia, juos užregistruoja.

---

## Kaip veikia transkribavimas

Įsivaizduokite modelį kaip klausytoją, kuris užsirašinėja. Garso įrašas perduodamas kalbos modeliui, o šis sukuria tekstinę transkripciją. Kitaip nei pokalbių pavyzdžiuose, ši užduotis nepradedama naudotojo žinute, skirta pokalbių modeliui.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Pavyzdžiuose iš failo kelio sukuriamas garso elementas ir jis perduodamas vietinei `AudioSession`. Visi trys prašo transkribuoti anglų kalbą. C# viduje apdoroja srautinius kalbos segmentus, o tada išspausdina užbaigtą kiekvieno failo arba dalies transkripciją.

| Veiksmas | Python pavyzdys | JavaScript pavyzdys | C# pavyzdys |
|------|---------------|-------------------|-----------|
| Pasirinkti modelį | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Paruošti jį | `model.download()` ir `model.load()` | `model.download()` ir `model.load()` | `model.DownloadAsync()` ir `model.LoadAsync()` |
| Transkribuoti | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Perskaityti tekstą | `transcription_text(response)` iš atsakymo elementų ištraukia tekstą | Rasti `speechResult` elementą ir perskaityti `result.text` | Pavyzdys sujungia `SpeechSegmentItem.Text` reikšmes |

> **Pastaba:** [„Microsoft Learn“ garso gairės](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) demonstruojamos vietinės garso sesijos ir garso elementai. Python pavyzdyje taip pat apdorojamas tekstas, esantis `MessageItem` atsakymuose.

---

## 1 pratimas – paruoškite garsą

Galite naudoti trumpą savo WAV įrašą arba sugeneruoti šešis praktinio darbo Zava įrašus. Generatorius naudoja `pyttsx3` ir įdiegtą sistemos teksto vertimo į kalbą balsą; dokumentuotoje „Windows“ sąrankoje naudojama SAPI5. Sugeneruoto balso ir garso savybės priklauso nuo kompiuterio.

Iš saugyklos šakninio katalogo sukurkite Python aplinką ir sugeneruokite failus. Jei jau turite tinkamą WAV failą, šį veiksmą galite praleisti.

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

> **Trikčių šalinimas:** Reikalingas veikiantis sistemos kalbos sintezatorius ir balsas. Jei generuoti nepavyksta, naudokite savo trumpą PCM WAV failą. Generatorius praleidžia esamus netuščius pavyzdžių failus.

Failai įrašomi į `samples/audio/`:

| Failas | Scenarijus |
|------|----------|
| `zava-customer-inquiry.wav` | Klausimas apie akumuliatorinį gręžtuvą |
| `zava-product-review.wav` | Vidaus dažų apžvalga |
| `zava-support-call.wav` | Prašymas dėl įrankių dėžės |
| `zava-project-planning.wav` | Terasos įrengimo planavimas |
| `zava-workshop-setup.wav` | Dirbtuvių aprašymas |
| `zava-full-project-walkthrough.wav` | Ilgesnis renovacijos aprašymas |

Tikėtini žodžiai pateikti faile `samples/audio/generate_samples.py`. Laikykite jį po ranka, kad galėtumėte patikrinti, ką modelis išgirdo.

### Supraskite savo WAV failą

WAV failas yra garso talpykla. **PCM** yra vienas iš būdų joje saugoti nesuspaustą garsą. Įrašo **diskretizavimo dažnis** nurodo garso matavimų skaičių per sekundę: 16 kHz reiškia 16 000 matavimų per sekundę. **Mono** reiškia vieną garso kanalą.

Pradžiai išbandykite trumpą, aiškiai ištartą, 16 kHz, mono, 16 bitų PCM WAV įrašą. Tai praktiškas bandomasis įvesties failas, tačiau suderinamumas ar tikslumas negarantuojamas. Pavyzdžiai aiškiai nekeičia įvesties diskretizavimo dažnio. Python nuskaito PCM WAV failus naudodamas standartinį `wave` modulį. JavaScript ir C# nuskaito WAV RIFF dalis, kad rastų formatą ir garso duomenis, taip pat ir tada, kai yra papildomų dalių.

PCM WAV failo savybes galite patikrinti naudodami standartinį Python `wave` modulį. Iš saugyklos šakninio katalogo, jei reikia, pakeiskite pavyzdžio kelią į savo failo kelią:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Ta pati komanda veikia ir „PowerShell“; Python eilutėje palikite pasviruosius brūkšnius. 16 bitų pavyzdžio plotis yra du baitai. Šis patikrinimas pateikia pagrindines savybes, tačiau negarantuoja, kad modelis priims garsą arba tiksliai jį transkribuos. Jei `wave` negali atidaryti jūsų įrašo, eksportuokite suderinamą PCM WAV failą ir bandykite dar kartą.

---

## 2 pratimas – paleiskite pavyzdį

Kiekvienas pavyzdys priima vieną failo kelią. Jei kelias nenurodytas, ieškoma visų `zava-*.wav` failų kataloge `samples/audio/`. Pradėkite nuo trumpo įrašo, kad galėtumėte patikrinti rezultatą prieš bandydami ilgesnį.

### Python

Įdiekite reikalavimus pasirinktoje Python aplinkoje, tada paleiskite pavyzdį iš saugyklos šakninio katalogo:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

„PowerShell“ aplinkoje atitinkamuose keliuose naudojami atvirkštiniai pasvirieji brūkšniai:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Programa atsisiunčia modelį, jei jis dar nėra talpykloje, įkelia jį, išspausdina atpažintą tekstą ir uždaro garso sesiją. Ilgesniems nei 30 sekundžių failams ji sukuria laikinas PCM WAV dalis ir sujungia jų transkripcijas. Laikinasis katalogas išvalomas pasibaigus dalių apdorojimo kontekstui, o modelis iškraunamas ir tvarkyklė uždaroma bloke `finally` .

### JavaScript

Įdiekite priklausomybes iš JavaScript katalogo, tada paleiskite pavyzdį iš saugyklos šakninio katalogo:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

„PowerShell“ aplinkoje naudokite tas pačias komandas su `javascript\foundry-local-whisper.mjs` ir `samples\audio\zava-customer-inquiry.wav` paskutinėje komandoje.

Pavyzdys sukuria `AudioSession`, nustato užklausos kalbą į `"en"`, ir išspausdina `speechResult` elemento tekstą. Sesija ir tvarkyklė sutvarkomos, o modelis iškraunamas naudojant `finally`; žiniatinklio tarnyba nepaleidžiama.

### C#

Paleiskite esamą projektą iš saugyklos šakninio katalogo. `whisper` projekto komandų maršrutizatoriuje parenka šį pratimą:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Atitinkamas „PowerShell“ kelias:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Pavyzdys sukuria vietinę `AudioSession`, nustato kalbą į `"en"` naudodamas `RequestOptions`, ir įjungia srautinį apdorojimą. Jis surenka `SpeechSegmentItem` tekstą prieš išspausdindamas transkripciją. Sėkmingai apdorojus įrašą, sesija sutvarkoma, o modelis iškraunamas.

> **Trikčių šalinimas:** Jei kataloge nėra modelio arba jo nepavyksta įkelti, patikrinkite įrenginį, vykdymo aplinką, vietą diske ir Foundry Local diegimą. Pirmasis modelio atsisiuntimas gali užtrukti kelias minutes.

---

## 3 pratimas – išnagrinėkite kodą

Dabar stebėkite įrašo kelią nuo modelio pasirinkimo iki transkripcijos. Toliau pateikti fragmentai yra ištraukos iš esamų pavyzdžių, o ne savarankiškos programos; norėdami įtraukti sąranką ir išvalymo veiksmus, paleiskite 2 pratimo failus.

### Pradėkite nuo modelio

Python aplinkoje pseudonimas yra patogus pavadinimas, pagal kurį modelis randamas kataloge:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Visas pavyzdys patikrina, ar modelio nėra, prireikus jį atsisiunčia ir įkelia. Taip modelis paruošiamas garso sesijai.

### Pridėkite užklausą

Python pavyzdyje įrašas arba jo dalis pateikiama kaip garso elementas. Šioje ištraukoje naudojamas pasirinktas `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` nurodo transkribuotiną failą. Kaip parodyta toliau, visas pavyzdys sukuria ir uždaro užklausą konteksto valdyklėje.

### Apdorokite užklausą

Sesija valdo transkribavimo operaciją. Konteksto valdyklė `audio_chunks()` pateikia pradinio failo kelią trumpam failui arba laikinų dalių kelius ilgesniam failui; panaudojus užklausos ir atsakymo konteksto valdykles jų ištekliai atlaisvinami:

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

Sesijos parinktyse prašoma transkribuoti anglų kalbą. Pagalbinė funkcija skaito WAV kadrus naudodama `wave` ir pasibaigus kontekstui išvalo laikinąjį katalogą, taip pat ir įvykus išimčiai. Pavyzdžio `transcription_text()` pagalbinė funkcija sujungia tekstą iš `SpeechResultItem` ir `TextItem` atsakymų, taip pat iš `TextItem` dalių, esančių `MessageItem`. Jei negrąžinama jokių transkripcijos teksto elementų, iškeliama klaida.

### Palyginkite JavaScript sesiją

JavaScript pavyzdyje taip pat naudojama vietinė sesija. Šioje ištraukoje daroma prielaida, kad `AudioSession`, `Request`, o `Item` yra importuoti ir modelis jau įkeltas:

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

Šis `audioPath` nurodo pradinį trumpą WAV failą arba vieną iš laikinų dalių ilgesniam įrašui. Visame pavyzdyje sukuriama viena sesija, kuri pakartotinai naudojama kiekvienam failui arba jo daliai.

### Palyginkite C# sesiją

C# pavyzdyje taip pat naudojama vietinė sesija, tačiau prašoma srautinių rezultatų. Pagalbinė funkcija surenka kiekvieną segmentą į transkripciją, užuot išspausdinusi segmentus jiems atėjus. Šioje ištraukoje daroma prielaida, kad sesija jau sukurta ir srautinis apdorojimas įjungtas:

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

Visa pagalbinė funkcija grąžina `transcript.ToString()`. Sunaikinus atsakymo elementus, galutinį atsakymą ir sesiją, jų ištekliai atlaisvinami.

---

## 4 pratimas – palyginkite trumpus ir ilgus įrašus

Pirmiausia palyginkite trumpą transkripciją su generatoriaus tekstu. Ypač atkreipkite dėmesį į produktų pavadinimus, skaičius ir techninius terminus. Modelio išvestis gali skirtis, todėl įtikinama transkripcija nebūtinai yra teisinga.

Atlikus patikrą „Windows x64“ aplinkoje su JavaScript SDK 2.5.0, trumpas įrašas buvo paverstas tekstu, tačiau produktų pavadinimai atpažinti klaidingai; garso trukmė nebuvo pateikta. Pavyzdyje išspausdintas praėjęs laikas yra apdorojimo, o ne įrašo trukmė.

Tada išbandykite ilgesnį įrašą ir atkreipkite dėmesį į įgyvendinimų skirtumus:

| Užduočių seka | Ilgo garso apdorojimo būdas saugykloje |
|-------|---------------------------------------|
| Python | Naudojamas `wave` PCM WAV kadrams skaityti, ilgesniems nei 30 sekundžių failams įrašomos laikinos dalys, o jų transkripcijos sujungiamos. |
| JavaScript | PCM WAV faile randamos formato ir duomenų dalys, ilgesniems nei 30 sekundžių failams įrašomos laikinos dalys, o jų transkripcijos sujungiamos. |
| C# | PCM WAV faile randamos formato ir duomenų dalys, naudojamos laikinos 30 sekundžių trukmės dalys, o rezultatai sujungiami. |

> **Svarbu:** Skaidymas į dalis negarantuoja, kad transkripcija bus visa. „Windows x64“ bandymo metu Python ir JavaScript `whisper-medium` pavyzdžiai apdorojo visą ilgą įrašą, tačiau praleido nemažus jo fragmentus. Palyginus 15 sekundžių trukmės įrašą, atkurta didesnė dalis to įrašo, tačiau dviejuose kituose praleista daugiau žodžių. Visą transkripciją tikrinkite pagal šaltinį, o ne vien jos pradžią ir pabaigą. Rezultatai gali skirtis priklausomai nuo modelio ir įrenginio.

JavaScript ir C# dalių skaidymo funkcijos palaiko nesuspaustus PCM WAV failus su 8, 16, 24 arba 32 bitų pavyzdžiais; jos atmeta netaisyklingus arba nepalaikomus formatus. Šios saugyklos pavyzdžiais nepatvirtinamas suspausto garso, MP3 ir M4A palaikymas. Visi trys pavyzdžiai po apdorojimo išvalo laikinus dalių failus, taip pat ir nepavykus transkribuoti. Apdorokite tik tuos įrašus, kuriuos turite teisę apdoroti.

### Išbandykite paketinio apdorojimo pavyzdžius

Kai trumpas failas veikia, paleiskite pasirinktą pavyzdį **nenurodydami failo argumento** iš saugyklos šakninio katalogo. Jis aptinka kiekvieną `zava-*.wav` failą, įskaitant ilgesnį aprašomąjį įrašą, jei jis yra:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

„PowerShell“ aplinkoje naudokite `python python\foundry-local-whisper.py` arba `node javascript\foundry-local-whisper.mjs`; C# komanda yra tokia pati. Šios komandos gali užtrukti gana ilgai: paleiskite tik tą užduočių seką, kurią norite išbandyti.

### Palyginkite su tuo, ką girdėjote

1. Pasirinkite trumpą pavyzdį ir raskite jo `text` faile `samples/audio/generate_samples.py`. Klausydamiesi įrašo skaitykite originalą.
2. Palyginkite transkripciją su tuo tekstu. Atkreipkite dėmesį į vieną produkto pavadinimą, skaičių ar techninį terminą, kurį modelis atpažino teisingai, ir vieną, kurio neatpažino. Jei klaidų nėra, išbandykite kitą įrašą.
3. Jei sukonfigūravote kitą kalbos takelį, paleiskite **tą patį WAV failą** su juo ir palyginkite praleidimus bei formuluotes. Skirtumai gali priklausyti nuo užklausos kelio arba modelio varianto; tai stebėjimo užduotis, o ne lygiavertiškumo testas.
4. Pasirinktinai nurodykite `zava-full-project-walkthrough.wav` aiškiai. Stebėkite pasirinkto takelio dalių pranešimus, tada palyginkite pradžią, tariamą ribą ir pabaigą su originalu. Jei apdorojimas nepavyksta, sustokite ir išsiaiškinkite priežastį; sėkmingas rezultatas dar neįrodo, kad apdorotas visas įrašas.

> **Patarimas:** Dalis – tai trumpa įrašo atkarpa. Visi trys pavyzdžiai ilgą garsą skaido fiksuotomis 30 sekundžių ribomis, o ne pagal sakinių ribas, todėl žodžiai ar kontekstas ties padalijimu gali būti prarasti arba pakeisti.

### Klausimai apmąstymui

1. Kuriuos žodžius modelis išgirdo klaidingai ir kaip galėtumėte tai patikrinti?
2. Kokia informacija gali būti prarasta, kai sakinys peržengia dalies ribą?
3. Kodėl prieš bendrinant transkripciją ją gali reikėti peržiūrėti žmogui?

---

## 5 pratimas – eksperimentavimas ir trikčių šalinimas

Šiek tiek pakeiskite įvestį ir stebėkite rezultatą. Tylioje patalpoje, aiškiai kalbant ir naudojant trumpą įrašą, lengviau nustatyti, ar duomenų apdorojimo grandinė veikia.

1. **Įrašykite trumpą sakinį:** Naudodami įprastą įrašymo įrankį išsaugokite PCM WAV failą, patikrinkite jo ypatybes, kaip nurodyta 1 pratime, ir vienam pavyzdžiui pateikite jo kelią. Palyginkite transkripciją su savo sakiniu.
2. **Pakeiskite temą:** Išbandykite kitą „Zava“ pavyzdį arba savo įrašą, kurį turite teisę naudoti. Patikrinkite, ar vardai ir skaičiai atpažįstami patikimai.
3. **Naudokite tekstą pokalbio užduotyje:** Peržiūrėję transkripciją ir ištaisę klaidas, įklijuokite trumpą jos ištrauką į 3 dalies pokalbio pavyzdį ir paprašykite santraukos. Palyginkite santrauką su transkripcija; joje gali atsirasti papildomų klaidų.

Jei rezultatas neatitiko lūkesčių, pagal požymį nustatykite, ką tikrinti toliau:

| Požymis | Ką patikrinti |
|---------|---------------|
| Failas nerastas arba nėra pavyzdžių | Paleiskite iš saugyklos šakninio katalogo, patikrinkite kelią ir plėtinį arba sugeneruokite pavyzdinius WAV failus atlikdami 1 pratimą. |
| Nepavyksta atsisiųsti arba įkelti modelio | C# išvestyje taip pat nurodoma vykdymo teikėjo sąrankos būsena. |
| Nepavyksta perskaityti arba suskaidyti WAV failo | Patikrinkite jo formatą ir trukmę; eksportuokite nesuglaudintą PCM WAV failą ir bandykite dar kartą. |
| Tuščia arba netiksli transkripcija | Išbandykite trumpą, aiškų įrašą anglų kalba, patikrinkite kalbos nustatymą ir palyginkite su originalu. Jei atsakyme nėra transkripcijos teksto elementų, Python pateikia klaidą. |
| Ilga išvestis atrodo neužbaigta | Palyginkite visą transkripciją su šaltiniu. Išbandykite trumpesnius įrašus arba rankiniu būdu paruoštas trumpesnes atkarpas, tada peržiūrėkite ir jų rezultatus; trumpesnės atkarpos nebūtinai bus apdorotos iki galo. |

---

## Svarbiausios išvados

Nuo tekstinės užklausos perėjote prie garso įvesties, o išvados vis dar atliekamos lokaliai. Katalogas ir toliau padeda rasti bei įkelti modelį, tačiau transkripcijai naudojamos specialios garso API.

Saugyklos pavyzdžiuose naudojami skirtingi garso užklausų būdai ir ilgo failo apdorojimas. Palyginkite jų rezultatus, užuot manę, kad tikslumas ar aprėptis yra vienodi.

| Sąvoka | Ką verta prisiminti |
|---------|------------------|
| Modelio paruošimas | Pasirinkite modelį, jei reikia – atsisiųskite, tada įkelkite `whisper-medium`. |
| Kalba | Visuose trijuose pavyzdžiuose prašoma atpažinti anglų kalbą. Visada peržiūrėkite išvestį. |
| Garso apdorojimas | Visi trys pavyzdžiai ilgesnius PCM WAV failus apdoroja dalimis; Python naudoja `wave`, o JavaScript ir C# nustato RIFF formato ir duomenų dalis. |
| Patikra | Ilgo garso apdorojimo lygiavertiškumas ir transkripcijos tikslumas nebuvo nustatyti. |

---

## Ištekliai

- [„Microsoft Learn“: garso failų transkribavimas naudojant „Foundry Local“](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [„Microsoft Learn“: integravimas su išvadų SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [„Foundry Local“ Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [„OpenAI Whisper“](https://github.com/openai/whisper)

---

## Kitas žingsnis

Tęskite į [10 dalį: pasirinktinių arba „Hugging Face“ modelių naudojimas](part10-custom-models.md) ir sužinokite, kaip į „Foundry Local“ įtraukti kitą modelį.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->