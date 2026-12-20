![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 9. rész: Hangátírás Whisperrel és a Foundry Local használatával

> **Cél:** Egy helyi Whisper-modellel alakíts át egy hangfelvételt szöveggé, majd hasonlítsd össze az átiratot az elhangzottakkal.

## Áttekintés

A korábbi gyakorlatokban szöveget küldtél egy csevegőmodellnek. Most ehelyett beszéd-szöveg modell használatára kerül sor: egy felvételt kap bemenetként, és visszaadja az általa felismert szavakat.

A Python-, JavaScript- és C-# példák a `whisper-medium` segítségével töltik be a modellt, majd átiratot készítenek az eszközödön található fájlokról. Az első futtatáshoz internetkapcsolatra lehet szükség az SDK-függőségek és a modell letöltéséhez.

---

## Tanulási célok

A gyakorlat végére képes leszel:

- Elmagyarázni a csevegőmodell általi szöveggenerálás és a beszéd szöveggé alakítása közötti különbséget.
- Előkészíteni egy hangmodellt, és átiratkészítési példát futtatni a választott nyelven.
- Összehasonlítani egy átiratot az eredeti hanganyaggal, és felismerni a beszédfelismerési hibákat.
- Ismertetni a példákban használt, hosszú hanganyagokat kezelő különböző megközelítéseket.

---

## Előfeltételek

Végezd el a [2. rész: A Foundry Local SDK részletes bemutatása](part2-foundry-local-sdk.md) és a [3. rész: SDK-k és API-k](part3-sdk-and-apis.md)részt. Válassz ki egy nyelvi változatot, és gondoskodj róla, hogy elegendő lemezterület álljon rendelkezésre a modellenek.

| Változat | Futtatókörnyezet | Példa |
|-------|---------|--------|
| Python | Python 3.11–3.14 a műhelymunka követelményeihez | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 vagy újabb | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Megjegyzés:** A modellek elérhetősége, letöltési mérete és a kompatibilis hardver változó lehet. A példák a `whisper-medium` álnevet kérik; az SDK választ egy elérhető változatot. A C# példa emellett felderíti és szükség esetén regisztrálja a végrehajtási szolgáltatókat.

---

## A hangátírás működése

Képzeld el úgy a modellt, mint egy hallgatót, aki jegyzetel. A hangfelvétel bekerül a beszédmodellbe, amely szöveges átiratot készít belőle. A csevegőpéldákkal ellentétben ennél a feladatnál nem egy csevegőmodellnek küldött felhasználói üzenettel kezdünk.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

A példák a fájl elérési útjából létrehoznak egy hanganyagelemet, majd elküldik egy natív `AudioSession`rendszernek. Mindhárom angol nyelvű átiratot kér. A C# belsőleg a beszédfolyam szegmenseit dolgozza fel, majd minden fájl vagy darab elkészült átiratát kiírja.

| Lépés | Python-példa | JavaScript-példa | C-# példa |
|------|---------------|-------------------|-----------|
| Modell kiválasztása | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Előkészítése | `model.download()` és `model.load()` | `model.download()` és `model.load()` | `model.DownloadAsync()` és `model.LoadAsync()` |
| Átírás | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Szöveg kiolvasása | `transcription_text(response)` a válaszelemekből nyeri ki a szöveget | Keresd meg a `speechResult` elemet, és olvasd ki belőle `result.text` | A példa összefűzi az `SpeechSegmentItem.Text` értékeket |

> **Megjegyzés:** [A Microsoft Learn hanganyagokkal kapcsolatos útmutatója](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) natív hangmunkameneteket és hanganyagelemeket mutat be. A Python-példa a `MessageItem` válaszokon belüli szöveget is kezeli.

---

## 1. gyakorlat – Hanganyag előkészítése

Használhatsz egy saját, rövid WAV-felvételt, vagy létrehozhatod a műhelymunka hat Zava-felvételét. A generátor a `pyttsx3` és egy telepített rendszerbeli szövegfelolvasó hang használatával működik; a dokumentált Windows-beállítás SAPI5-öt használ. A létrehozott hang és hanganyag jellemzői a géptől függenek.

A fájlokat a Python-környezet létrehozásával és generálásával készítsd el a tárház gyökérkönyvtárából. Ha már van megfelelő WAV-fájlod, ezt a lépést kihagyhatod.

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

> **Hibaelhárítás:** A működéshez egy használható rendszerbeli beszédmotorra és hangra van szükség. Ha a generálás nem sikerül, használj helyette egy saját, rövid PCM WAV-fájlt. A generátor kihagyja a már létező, nem üres mintafájlokat.

A fájlok ide kerülnek: `samples/audio/`:

| Fájl | Forgatókönyv |
|------|----------|
| `zava-customer-inquiry.wav` | Kérdés egy akkumulátoros fúróról |
| `zava-product-review.wav` | Belső falfestékről szóló vélemény |
| `zava-support-call.wav` | Szerszámosládával kapcsolatos ügyfélszolgálati kérés |
| `zava-project-planning.wav` | Teraszburkolási projekt megtervezése |
| `zava-workshop-setup.wav` | Egy műhely leírása |
| `zava-full-project-walkthrough.wav` | Hosszabb felújítási bemutató |

Az elvárt szöveg itt található: `samples/audio/generate_samples.py`. Tartsd kéznél, hogy ellenőrizhesd, mit hallott a modell.

### A WAV-fájl megismerése

A WAV-fájl egy hanganyagot tároló konténer. **A PCM** a tömörítetlen hanganyag tárolásának egyik módja ezen belül. A **mintavételezési frekvencia** azt mutatja meg, másodpercenként hány hangmintát veszünk: 16 kHz esetén másodpercenként 16 000 mintát. **A monó** egy hangcsatornát jelent.

Kiindulásként próbálj ki egy rövid, tisztán felolvasott, 16 kHz-es, monó, 16 bites PCM WAV-fájlt. Ez gyakorlati tesztbemenet, nem pedig a kompatibilitás vagy a pontosság garanciája. A példák nem alakítják át kifejezetten a bemenet mintavételezési frekvenciáját. A Python a PCM WAV-fájlokat a szabványos `wave` modul segítségével olvassa be. A JavaScript- és C-# példák a WAV RIFF-darabjait olvassák be a formátum és a hangadatok megkereséséhez, akkor is, ha további darabok vannak jelen.

A PCM WAV-fájlok tulajdonságait a Python szabványos `wave` moduljával vizsgálhatod meg. Futtasd a tárház gyökérkönyvtárából, és szükség esetén cseréld ki a példában szereplő elérési utat a saját fájlodra:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Ugyanez a parancs PowerShellben is működik; a Python-karakterláncon belül hagyd meg az előre mutató perjeleket. Egy 16 bites minta szélessége két bájt. Ez az ellenőrzés az alapvető tulajdonságokat jelzi; nem garantálja, hogy a modell elfogadja vagy pontosan átírja a hanganyagot. Ha a `wave` nem tudja megnyitni a felvételt, exportáld kompatibilis PCM WAV-fájlként, és próbáld újra.

---

## 2. gyakorlat – Példa futtatása

Minden példa egyetlen fájl elérési útját fogadja. Ha nem adsz meg elérési utat, az összes `zava-*.wav` fájlt keresi itt: `samples/audio/`. Először egy rövid felvétellel próbálkozz, hogy ellenőrizhesd az eredményt, mielőtt hosszabb anyagot próbálnál ki.

### Python

Telepítsd a követelményeket a kiválasztott Python-környezetbe, majd futtasd a példát a tárház gyökérkönyvtárából:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

PowerShellben a megfelelő elérési utak fordított perjeleket használnak:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

A program letölti a modellt, ha még nincs gyorsítótárazva, betölti, kiírja a felismert szöveget, majd bezárja a hangmunkamenetet. A 30 másodpercnél hosszabb fájlokból ideiglenes PCM WAV-darabokat hoz létre, és összefűzi az átiratukat. A darabok kezelésére szolgáló kontextus kilépésekor törli az ideiglenes könyvtárat, a modell betöltését pedig megszünteti, és a kezelőt egy `finally` blokkban zárja le.

### JavaScript

Telepítsd a függőségeket a JavaScript-könyvtárból, majd futtasd a példát a tárház gyökérkönyvtárából:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

PowerShellben ugyanazokat a parancsokat használd, a `javascript\foundry-local-whisper.mjs` és `samples\audio\zava-customer-inquiry.wav` értékekkel a végső parancsban.

A példa létrehoz egy `AudioSession`-t, a kérés nyelvét erre állítja be: `"en"`, majd kiírja a `speechResult` elem szövegét. A `finally`részt követően felszabadítja a munkamenet és a kezelő erőforrásait, és megszünteti a modell betöltését; nem indít webszolgáltatást.

### C#

Futtasd a meglévő projektet a tárház gyökérkönyvtárából. `whisper` a projekt parancsirányítójában választja ki ezt a gyakorlatot:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

A megfelelő PowerShell-elérési út:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

A példa létrehoz egy natív `AudioSession`-t, a nyelvet erre állítja be: `"en"` ezen keresztül: `RequestOptions`, és engedélyezi a streamelést. Összegyűjti a `SpeechSegmentItem` szöveget, mielőtt kiírná az átiratot. A sikeres feldolgozás után felszabadítja a munkamenet erőforrásait, és megszünteti a modell betöltését.

> **Hibaelhárítás:** Ha a modell nem található a katalógusban, vagy nem tölthető be, ellenőrizd az eszközt, a futtatókörnyezetet, a lemezterületet és a Foundry Local telepítését. Az első modellletöltés több percet is igénybe vehet.

---

## 3. gyakorlat – A kód nyomon követése

Most kövesd végig a hangfelvétel útját a modell kiválasztásától az átiratig. Az alábbi kódrészletek a meglévő példák részletei, nem önálló programok; a beállítások és az erőforrások felszabadítása érdekében futtasd a 2. gyakorlatban szereplő fájlokat.

### Kezdd a modell kiválasztásával

A Pythonban az álnév az a felhasználóbarát név, amellyel megkeresheted a modellt a katalógusban:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

A teljes példa ellenőrzi, hogy hiányzik-e a modell, szükség esetén letölti, majd betölti. Az előkészítés révén a modell elérhetővé válik egy hangmunkamenet számára.

### Kérés hozzáadása

A Python-példa a felvételt vagy a hanganyag egy darabját hanganyagelemként jeleníti meg. Ez a részlet egy kiválasztott `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` azonosítja az átírandó fájlt. A teljes példa egy kontextuskezelőben hozza létre és zárja le a kérést, ahogyan az a következő részben látható.

### A kérés feldolgozása

A munkamenet kezeli az átírási műveletet. A `audio_chunks()` kontextuskezelő rövid fájl esetén az eredeti elérési utat, hosszabb fájlnál pedig az ideiglenes darabok elérési útjait adja vissza; a kérés- és válaszkontextus-kezelők használat után felszabadítják az erőforrásaikat:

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

A munkamenet beállításai angol nyelvű átírást kérnek. A segédfüggvény a WAV-kockákat a `wave` segítségével olvassa be, és a kontextus kilépésekor – kivétel esetén is – törli az ideiglenes könyvtárat. A példa `transcription_text()` segédfüggvénye összefűzi a szöveget ezekből: `SpeechResultItem` és `TextItem` válaszok, valamint a `TextItem` elemen belüli `MessageItem`részek. Hibát jelez, ha nem érkezik vissza átírt szöveget tartalmazó elem.

### A JavaScript-munkamenet összehasonlítása

A JavaScript-példa szintén natív munkamenetet használ. Ez a részlet feltételezi, hogy a `AudioSession`, `Request`és a `Item` importálva van, a modell pedig már be van töltve:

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

A `audioPath` az eredeti rövid WAV-fájlra, illetve hosszabb felvétel esetén az egyik ideiglenes darabra mutat. A teljes példa egy munkamenetet hoz létre, majd minden fájlhoz vagy darabhoz újra felhasználja.

### A C# munkamenetének összehasonlítása

A C# példa szintén natív munkamenetet használ, de streamelt eredményeket kér. A segédfüggvénye minden szegmenst az átirathoz fűz, ahelyett hogy a szegmenseket beérkezésükkor kiírná. Ez a részlet feltételezi, hogy a munkamenet már létrejött, és a streamelés engedélyezve van:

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

A teljes segédfüggvény ezt adja vissza: `transcript.ToString()`. A válaszelemek, a végső válasz és a munkamenet felszabadításával az erőforrásaik is felszabadulnak.

---

## 4. gyakorlat – Rövid és hosszú felvételek összehasonlítása

Először hasonlítsd össze a rövid átiratot a generátor szövegével. Különösen figyelj a terméknevekre, a számokra és a műszaki kifejezésekre. A modell kimenete változhat, ezért egy hihető átirat nem feltétlenül helyes.

Egy Windows x64 rendszeren, a JavaScript SDK 2.5.0-s verziójával végzett tesztben egy rövid felvétel szöveget eredményezett, de a termékneveket hibásan ismerte fel; a hanganyag időtartamát nem adta vissza. A példában kiírt eltelt idő a feldolgozási időt jelenti, nem a felvétel időtartamát.

Ezután próbálj ki egy hosszabb felvételt, és jegyezd fel, miben különböznek a megvalósítások:

| Változat | A tárházban alkalmazott megközelítés hosszú hanganyagokhoz |
|-------|---------------------------------------|
| Python | A következőt használja: `wave` a PCM WAV-kockák beolvasásához, 30 másodpercnél hosszabb fájlok esetén ideiglenes darabokat ír ki, majd összefűzi azok átiratát. |
| JavaScript | Megkeresi a formátum- és adatdarabokat a PCM WAV-fájlban, 30 másodpercnél hosszabb fájlok esetén ideiglenes darabokat ír ki, majd összefűzi azok átiratát. |
| C# | Megkeresi a formátum- és adatdarabokat a PCM WAV-fájlban, majd ideiglenes, 30 másodperces darabokat használ az eredmények összefűzése előtt. |

> **Fontos:** A darabolás nem garantálja a teljes átiratot. Egy Windows x64 rendszeren végzett teszt során a Python- és JavaScript- `whisper-medium` példák elérték a hosszú felvétel végét, de annak jelentős részeit kihagyták. Egy 15 másodperces összehasonlítás a felvétel nagyobb részét rögzítette, viszont egy másik két felvételen több szót hagyott ki. Ellenőrizd a teljes átiratot az eredeti hanganyaggal, ne csak az elejét és a végét. Az eredmények modellenként és eszközönként eltérhetnek.

A JavaScript- és C-# daraboló 8, 16, 24 vagy 32 bites mintákat tartalmazó, tömörítetlen PCM WAV-fájlokat támogat; a hibás vagy nem támogatott formátumokat elutasítja. A tárház példái nem igazolják a tömörített hang, az MP3 vagy az M4A támogatását. Mindhárom példa a feldolgozás után törli az ideiglenes darabfájlokat, akkor is, ha az átírás sikertelen. Csak olyan felvételeket használj, amelyek feldolgozására jogosult vagy.

### Próbáld ki a kötegelt példákat

Ha már működik egy rövid fájl, futtasd a kiválasztott példát **fájlargumentum nélkül** a tárház gyökérkönyvtárából. Megkeresi az összes `zava-*.wav` fájlt, beleértve a hosszabb bemutatót is, ha az rendelkezésre áll:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

PowerShellben használd a `python python\foundry-local-whisper.py` vagy a `node javascript\foundry-local-whisper.mjs`lehetőséget; a C# parancsa ugyanaz. Ezek a parancsok sokáig futhatnak: csak azt a változatot futtasd, amelyiket ki szeretnéd próbálni.

### Hasonlítsd össze azzal, amit hallottál

1. Válassz egy rövid mintát, és keresd meg az `text` fájlját itt: `samples/audio/generate_samples.py`. Hallgatás közben olvasd az eredeti szöveget.
2. Hasonlítsd össze az átiratot ezzel a szöveggel. Jegyezz meg egy terméknevet, számot vagy műszaki kifejezést, amelyet a modell helyesen ismert fel, és egyet, amelyet elvétett. Ha nincs hiba, próbálj ki egy másik felvételt.
3. Ha egy másik nyelvi sáv is be van állítva nálad, futtasd le rajta a **ugyanazt a WAV-fájlt** és hasonlítsd össze a kihagyásokat és a megfogalmazást. Az eltéréseket okozhatja a kérés útvonala vagy a modellváltozat; ez megfigyelési gyakorlat, nem paritásteszt.
4. Opcionálisan készíts átiratot `zava-full-project-walkthrough.wav` kifejezetten. Figyeld a kiválasztott sávon megjelenő chunküzeneteket, majd ellenőrizd a felvétel elejét, egy látszólagos határpontját és a végét az eredetihez képest. Ha a feldolgozás sikertelen, állj meg és vizsgáld ki a hibát; a sikeres kimenet nem bizonyítja a teljes lefedettséget.

> **Tipp:** A chunk egy felvétel rövid szakasza. Mindhárom minta rögzített, 30 másodperces határoknál darabolja fel a hosszú hanganyagot, nem mondathatároknál, ezért a határ körüli szavak vagy összefüggések elveszhetnek vagy megváltozhatnak.

### Megfontolandó kérdések

1. Mely szavakat értette félre a modell, és hogyan ellenőrizhetnéd őket?
2. Milyen információ veszhet el, ha egy mondat átnyúlik a chunk határán?
3. Miért lehet szükség az átirat emberi ellenőrzésére a megosztás előtt?

---

## 5. gyakorlat – Kísérletezés és hibaelhárítás

Változtass meg valami apróságot a bemeneten, és figyeld meg az eredményt. Csendes helyiség, tiszta beszéd és rövid felvétel mellett könnyebb megállapítani, hogy megfelelően működik-e a folyamat.

1. **Rögzíts egy rövid mondatot:** Mentsd el PCM WAV-fájlként a szokásos hangrögzítő eszközöddel, vizsgáld meg a tulajdonságait az 1. gyakorlatban leírtak szerint, majd add át az elérési útját valamelyik mintának. Hasonlítsd össze az átiratot az általad mondott mondattal.
2. **Változtass a témán:** Próbálj ki egy másik Zava-mintát vagy egy saját, engedélyezett felvételt. Ellenőrizd, hogy a neveket és a számokat megbízhatóan felismeri-e.
3. **Használd a szöveget egy csevegési feladatban:** Miután ellenőrizted az átiratot a hibák szempontjából, illessz be belőle egy rövid részletet a 3. rész egyik csevegési mintájába, és kérj összefoglalót. Hasonlítsd össze az összefoglalót az átirattal; az összefoglaló további hibákat is tartalmazhat.

Ha az eredmény nem az, amire számítottál, a tünet alapján szűkítsd a következő lépés lehetőségeit:

| Tünet | Mit ellenőrizz |
|---------|---------------|
| A fájl nem található, vagy nincsenek minták | A tároló gyökérkönyvtárából futtasd a programot, ellenőrizd az elérési utat és a kiterjesztést, vagy készítsd el a mintaként szolgáló WAV-fájlokat az 1. gyakorlatban. |
| A modell letöltése vagy betöltése sikertelen | Ellenőrizd az első letöltéshez szükséges hálózati kapcsolatot, a rendelkezésre álló lemezterületet, a futtatókörnyezet verzióját és az eszköz támogatását. A C# kimenet az egyes végrehajtási szolgáltatók beállításának állapotáról is tájékoztat. |
| A WAV nem olvasható be vagy nem darabolható fel | Vizsgáld meg a formátumát és az időtartamát; exportáld tömörítetlen PCM WAV-fájlként, és próbáld újra. |
| Üres vagy pontatlan átirat | Próbálj ki egy rövid, tiszta angol nyelvű felvételt, ellenőrizd a nyelvi beállítást, és hasonlítsd össze az eredetivel. A Python hibát jelez, ha a válasza nem tartalmaz átírt szöveget. |
| A hosszú kimenet hiányosnak tűnik | Hasonlítsd össze a teljes átiratot a forrással. Próbálkozz rövidebb felvételekkel vagy kézzel előkészített rövidebb szakaszokkal, majd az azokból kapott eredményeket is ellenőrizd; a rövidebb szakaszok sem garantáltan teljesek. |

---

## Legfontosabb tudnivalók

A szöveges prompttól eljutottál a hangbemenetig úgy, hogy a következtetés továbbra is helyben történik. A katalógus továbbra is segít megtalálni és betölteni a modellt, az átíráshoz azonban hangspecifikus API-k szükségesek.

A tároló példái különböző hangkérés-útvonalakat és a hosszú fájlok kezelésére szolgáló módszereket használnak. Hasonlítsd össze az eredményeiket, ahelyett hogy azonos pontosságot vagy lefedettséget feltételeznél.

| Fogalom | Amit érdemes észben tartani |
|---------|------------------|
| A modell előkészítése | Kiválasztás, szükség esetén letöltés és betöltés `whisper-medium`. |
| Nyelv | Mindhárom minta angolt kér. Mindig ellenőrizd a kimenetet. |
| Hangkezelés | Mindhárom minta darabolja a hosszabb PCM WAV-fájlokat; a Python ezt használja `wave`, míg a JavaScript és a C# a RIFF-formátum és az adatblokkok helyét keresi meg. |
| Ellenőrzés | A hosszú hanganyagok feldolgozásának paritása és az átírás pontossága nincs igazolva. |

---

## Források

- [Microsoft Learn: Hangfájlok átírása a Foundry Local használatával](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integráció a következtetési SDK-kkal](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Következő lépés

Folytasd a következővel: [10. rész: Egyéni vagy Hugging Face-modellek használata](part10-custom-models.md) hogy megtudd, hogyan vihetsz be egy másik modellt a Foundry Localba.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->