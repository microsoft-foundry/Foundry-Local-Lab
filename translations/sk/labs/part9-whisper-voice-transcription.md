![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Časť 9: Prepis reči pomocou Whisper a Foundry Local

> **Cieľ:** Pomocou lokálneho modelu Whisper preveďte zvukovú nahrávku na text a potom porovnajte prepis s tým, čo bolo povedané.

## Prehľad

V predchádzajúcich cvičeniach ste odosielali text chatovaciemu modelu. Tu namiesto toho použijete model prevodu reči na text: prijme nahrávku a vráti rozpoznané slová.

Ukážky v jazykoch Python, JavaScript a C# načítajú `whisper-medium` prostredníctvom Foundry Local a prepíšu súbory vo vašom zariadení. Pri prvom spustení môže byť potrebné internetové pripojenie na stiahnutie závislostí súpravy SDK a modelu.

---

## Ciele vzdelávania

Na konci tohto cvičenia budete vedieť:

- Vysvetliť rozdiel medzi generovaním chatu a prevodom reči na text.
- Pripraviť zvukový model a spustiť ukážku prepisu vo vybranom jazyku.
- Porovnať prepis so zdrojom a rozpoznať chyby rozpoznávania.
- Opísať rôzne prístupy k spracovaniu dlhého zvuku používané v ukážkach.

---

## Predpoklady

Dokončite [Časť 2: Podrobný prehľad súpravy Foundry Local SDK](part2-foundry-local-sdk.md) a [Časť 3: Súpravy SDK a rozhrania API](part3-sdk-and-apis.md). Vyberte si jazykovú verziu a uistite sa, že má vaše zariadenie na model dostatok voľného miesta na disku.

| Jazyk | Runtime | Ukážka |
|-------|---------|--------|
| Python | Python 3.11–3.14 podľa požiadaviek workshopu | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 alebo novší | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Poznámka:** Dostupnosť modelu, veľkosť sťahovania a kompatibilný hardvér sa môžu líšiť. Ukážky požadujú `whisper-medium` alias; súprava SDK vyberie dostupný variant. Ukážka v jazyku C# tiež vyhľadá poskytovateľov vykonávania a v prípade potreby ich zaregistruje.

---

## Ako funguje prepis

Predstavte si model ako poslucháča, ktorý si robí poznámky. Nahrávka vstúpi do modelu reči, ktorý vytvorí textový prepis. Na rozdiel od ukážok chatu sa táto úloha nezačína používateľskou správou určenou konverzačnému modelu.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Ukážky vytvoria zvukovú položku z cesty k súboru a odošlú ju natívnemu `AudioSession`. Vo všetkých troch sa požaduje prepis v angličtine. Ukážka v jazyku C# interne spracúva streamované segmenty reči a potom vypíše dokončený prepis každého súboru alebo bloku.

| Krok | Ukážka v jazyku Python | Ukážka v jazyku JavaScript | Ukážka v jazyku C# ukážka |
|------|---------------|-------------------|-----------|
| Vyberie model | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Pripraví ho | `model.download()` a `model.load()` | `model.download()` a `model.load()` | `model.DownloadAsync()` a `model.LoadAsync()` |
| Prepíše | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Prečíta text | `transcription_text(response)` extrahuje text z položiek odpovede | Nájde `speechResult` položku a prečíta `result.text` | Ukážka spojí `SpeechSegmentItem.Text` hodnoty |

> **Poznámka:** [Pokyny k zvuku v Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) ukazujú natívne zvukové relácie a zvukové položky. Ukážka v jazyku Python spracúva aj text v rámci `MessageItem` odpovedí.

---

## Cvičenie 1 – Príprava zvuku

Môžete použiť vlastnú krátku nahrávku WAV alebo vytvoriť šesť nahrávok Zava pre tento workshop. Generátor používa `pyttsx3` a nainštalovaný systémový hlas prevodu textu na reč; zdokumentované nastavenie pre Windows používa SAPI5. Vlastnosti vytvoreného hlasu a zvuku závisia od počítača.

V koreňovom adresári repozitára vytvorte prostredie Pythonu a vygenerujte súbory. Ak už máte vhodný súbor WAV, tento krok môžete preskočiť.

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

> **Riešenie problémov:** Vyžaduje sa funkčný systémový rečový modul a hlas. Ak generovanie zlyhá, použite vlastný krátky súbor PCM WAV. Existujúce neprázdne ukážkové súbory generátor preskočí.

Súbory sa zapisujú do adresára `samples/audio/`:

| Súbor | Scenár |
|------|----------|
| `zava-customer-inquiry.wav` | Otázka o akumulátorovej vŕtačke |
| `zava-product-review.wav` | Recenzia interiérového náteru |
| `zava-support-call.wav` | Žiadosť o podporu týkajúca sa skrinky na náradie |
| `zava-project-planning.wav` | Plánovanie projektu stavby terasy |
| `zava-workshop-setup.wav` | Opis dielne |
| `zava-full-project-walkthrough.wav` | Dlhší prehľad rekonštrukcie |

Očakávané znenie nájdete v súbore `samples/audio/generate_samples.py`. Majte ho poruke, aby ste mohli skontrolovať, čo model zachytil.

### Spoznajte svoj súbor WAV

Súbor WAV je kontajner pre zvuk. **PCM** je jedným zo spôsobov ukladania nekomprimovaného zvuku v ňom. Frekvencia **vzorkovania** udáva počet meraní zvuku za sekundu: 16 kHz znamená 16 000 meraní za sekundu. **Mono** znamená jeden zvukový kanál.

Ako východiskovú nahrávku skúste krátky, zreteľne nahovorený súbor WAV s frekvenciou 16 kHz, jedným kanálom a 16-bitovým PCM. Ide o praktický testovací vstup, nie o záruku kompatibility alebo presnosti. Ukážky váš vstup výslovne neprevzorkujú. Python číta súbory PCM WAV pomocou štandardného modulu `wave` . Ukážky v jazykoch JavaScript a C# čítajú bloky RIFF súboru WAV, aby našli jeho formát a zvukové údaje, a to aj v prípade, že sú prítomné ďalšie bloky.

Vlastnosti súboru PCM WAV môžete skontrolovať pomocou štandardného modulu `wave` jazyka Python. V koreňovom adresári repozitára v prípade potreby nahraďte ukážkovú cestu cestou k svojmu súboru:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

V PowerShelli funguje rovnaký príkaz; v reťazci Pythonu ponechajte lomky. 16-bitová vzorka má šírku dva bajty. Táto kontrola vypíše základné vlastnosti, ale nezaručuje, že model zvuk prijme alebo ho presne prepíše. Ak `wave` nedokáže otvoriť vašu nahrávku, exportujte kompatibilný súbor PCM WAV a skúste to znova.

---

## Cvičenie 2 – Spustenie ukážky

Každá ukážka prijíma jednu cestu k súboru. Ak cestu nezadáte, vyhľadá všetky súbory `zava-*.wav` v adresári `samples/audio/`. Začnite krátkou nahrávkou, aby ste mohli skontrolovať výsledok pred vyskúšaním dlhšej nahrávky.

### Python

Nainštalujte požiadavky vo vybranom prostredí Pythonu a potom spustite ukážku z koreňového adresára repozitára:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

V PowerShelli použite ekvivalentné cesty s opačnými lomkami:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Program stiahne model, ak ešte nie je uložený v miestnej vyrovnávacej pamäti, načíta ho, vypíše rozpoznaný text a zatvorí zvukovú reláciu. Pri súboroch dlhších ako 30 sekúnd vytvorí dočasné bloky PCM WAV a spojí ich prepisy. Dočasný adresár odstráni pri ukončení kontextu blokov a model odpojí a správcu zatvorí v bloku `finally` .

### JavaScript

Nainštalujte závislosti z adresára JavaScript a potom spustite ukážku z koreňového adresára repozitára:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

V PowerShelli použite rovnaké príkazy s `javascript\foundry-local-whisper.mjs` a `samples\audio\zava-customer-inquiry.wav` v poslednom príkaze.

Ukážka vytvorí `AudioSession`, nastaví jazyk požiadavky na `"en"`a vypíše text položky `speechResult` . Uvoľní zdroje relácie a správcu a odpojí model v `finally`; nespúšťa webovú službu.

### C#

Spustite existujúci projekt z koreňového adresára repozitára. `whisper` vyberie toto cvičenie v smerovači príkazov projektu:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Ekvivalentná cesta v PowerShelli je:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Ukážka vytvorí natívnu reláciu `AudioSession`, nastaví jazyk na `"en"` prostredníctvom `RequestOptions`a povolí streamovanie. Zhromaždí text `SpeechSegmentItem` pred vypísaním prepisu. Po úspešnom spracovaní sa relácia uvoľní a model odpojí.

> **Riešenie problémov:** Ak model v katalógu chýba alebo sa nedá načítať, skontrolujte svoje zariadenie, runtime, voľné miesto na disku a inštaláciu Foundry Local. Prvé stiahnutie modelu môže trvať niekoľko minút.

---

## Cvičenie 3 – Sledovanie kódu

Teraz sledujte cestu od výberu modelu až po prepis. Nasledujúce úryvky pochádzajú z existujúcich ukážok a nie sú samostatnými programami; ak chcete zahrnúť aj nastavenie a čistenie, spustite súbory z cvičenia 2.

### Začnite modelom

V jazyku Python je alias zrozumiteľný názov, ktorý sa používa na vyhľadanie modelu v katalógu:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Úplná ukážka skontroluje, či model nechýba, v prípade potreby ho stiahne a načíta. Takáto príprava sprístupní model zvukovej relácii.

### Pridajte požiadavku

Ukážka v jazyku Python reprezentuje nahrávku alebo blok ako zvukovú položku. Tento úryvok používa vybraný `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` určuje súbor, ktorý sa má prepísať. Úplná ukážka vytvára a zatvára požiadavku pomocou správcu kontextu, ako je uvedené ďalej.

### Spracujte požiadavku

Relácia riadi operáciu prepisu. Správca kontextu `audio_chunks()` poskytne pôvodnú cestu ku krátkemu súboru alebo cesty k dočasným blokom pri dlhšom súbore; správcovia kontextu požiadavky a odpovede po použití uvoľnia svoje zdroje:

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

Možnosti relácie požadujú prepis v angličtine. Pomocná funkcia číta snímky WAV pomocou `wave` a pri ukončení kontextu odstráni dočasný adresár, a to aj v prípade výnimky. Pomocná funkcia v ukážke `transcription_text()` spája text z `SpeechResultItem` a `TextItem` odpovedí, ako aj `TextItem` častí v rámci `MessageItem`. Ak sa nevrátia žiadne položky s textom prepisu, vyvolá chybu.

### Porovnajte reláciu JavaScriptu

Ukážka v jazyku JavaScript tiež používa natívnu reláciu. Tento úryvok predpokladá, že sú importované `AudioSession`, `Request`a `Item` a model je už načítaný:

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

Cesta `audioPath` označuje pôvodný krátky súbor WAV alebo jeden z dočasných blokov dlhšej nahrávky. Úplná ukážka vytvorí jednu reláciu a znovu ju použije pre každý súbor alebo blok.

### Porovnajte reláciu v jazyku C# relácia

Ukážka v jazyku C# tiež používa natívnu reláciu, ale požaduje streamované výsledky. Pomocná funkcia zhromažďuje jednotlivé segmenty do prepisu namiesto toho, aby ich vypisovala hneď po prijatí. Tento úryvok predpokladá, že relácia už bola vytvorená a streamovanie povolené:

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

Úplná pomocná funkcia vráti `transcript.ToString()`. Uvoľnením položiek odpovede, záverečnej odpovede a relácie sa uvoľnia ich zdroje.

---

## Cvičenie 4 – Porovnanie krátkych a dlhých nahrávok

Najprv porovnajte krátky prepis s textom použitým v generátore. Venujte zvláštnu pozornosť názvom produktov, číslam a technickým výrazom. Výstup modelu sa môže líšiť, takže vierohodný prepis nemusí byť správny.

Pri teste v prostredí Windows x64 so súpravou JavaScript SDK 2.5.0 vznikol pri krátkej nahrávke text, ale názvy produktov boli rozpoznané nesprávne; dĺžka zvuku sa nevrátila. Vypísaný čas ukážky označuje čas spracovania, nie dĺžku nahrávky.

Potom vyskúšajte dlhšiu nahrávku a všimnite si rozdiely medzi implementáciami:

| Jazyk | Prístup k dlhému zvuku v repozitári |
|-------|---------------------------------------|
| Python | Používa `wave` na čítanie snímok PCM WAV, pri súboroch dlhších ako 30 sekúnd zapisuje dočasné bloky a spája ich prepisy. |
| JavaScript | Vyhľadáva bloky formátu a údajov v súbore PCM WAV, pri súboroch dlhších ako 30 sekúnd zapisuje dočasné bloky a spája ich prepisy. |
| C# | Vyhľadáva bloky formátu a údajov v súbore PCM WAV a pred spojením výsledkov používa dočasné 30-sekundové bloky. |

> **Dôležité:** Rozdelenie na bloky nezaručuje úplný prepis. Pri teste v prostredí Windows x64 ukážky v jazykoch Python a JavaScript `whisper-medium` dokončili spracovanie dlhej nahrávky, ale vynechali v nej rozsiahle pasáže. Pri 15-sekundových blokoch sa podarilo zachytiť väčšiu časť tejto nahrávky, no v dvoch ďalších sa vynechalo viac slov. Porovnajte so zdrojom celý prepis, nielen jeho začiatok a koniec. Výsledky sa môžu líšiť podľa modelu a zariadenia.

Rozdeľovače na bloky v jazykoch JavaScript a C# podporujú nekomprimované súbory PCM WAV so vzorkami s bitovou hĺbkou 8, 16, 24 alebo 32 bitov; poškodené alebo nepodporované formáty odmietnu. Tieto ukážky v repozitári nepotvrdzujú podporu komprimovaného zvuku, MP3 ani M4A. Všetky tri ukážky po spracovaní odstránia dočasné súbory blokov, a to aj v prípade zlyhania prepisu. Používajte iba nahrávky, ktoré máte oprávnenie spracúvať.

### Vyskúšajte dávkové ukážky

Keď bude krátky súbor fungovať, spustite vybranú ukážku **bez argumentu súboru** z koreňového adresára repozitára. Vyhľadá všetky súbory `zava-*.wav` , vrátane dlhšej prehliadky dielne, ak je k dispozícii:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

V PowerShelli použite `python python\foundry-local-whisper.py` alebo `node javascript\foundry-local-whisper.mjs`; príkaz pre C# je rovnaký. Tieto príkazy môžu trvať dlho: spustite iba jazykovú verziu, ktorú chcete preskúmať.

### Porovnajte s tým, čo ste počuli

1. Vyberte krátku ukážku a nájdite jej súbor `text` v adresári `samples/audio/generate_samples.py`. Počas počúvania nahrávky čítajte pôvodný text.
2. Porovnajte prepis s týmto textom. Všimnite si jeden názov produktu, číslo alebo technický výraz, ktorý model správne rozpoznal, a jeden, ktorý nerozpoznal. Ak sa nevyskytli žiadne chyby, skúste inú nahrávku.
3. Ak máte nakonfigurovanú zvukovú stopu v inom jazyku, spustite **ten istý súbor WAV** s ňou a porovnajte vynechané časti a formulácie. Rozdiely môžu byť spôsobené cestou požiadavky alebo variantom modelu; ide o pozorovacie cvičenie, nie o test rovnocennosti.
4. Voliteľne prepíšte `zava-full-project-walkthrough.wav` výslovne. Sledujte správy o častiach vo vybranej stope a potom porovnajte začiatok, zdanlivú hranicu a koniec s originálom. Ak spracovanie zlyhá, zastavte ho a preskúmajte príčinu; úspešný výstup nedokazuje, že bol spracovaný celý záznam.

> **Tip:** Časť je krátky úsek nahrávky. Všetky tri ukážky rozdeľujú dlhý zvuk na pevné 30-sekundové úseky, nie podľa hraníc viet, takže slová alebo kontext v blízkosti rozdelenia sa môžu stratiť alebo zmeniť.

### Otázky na zamyslenie

1. Ktoré slová model nesprávne zachytil a ako by ste si ich mohli overiť?
2. Aké informácie sa môžu stratiť, keď veta prechádza cez hranicu časti?
3. Prečo môže byť potrebné, aby prepis pred zdieľaním skontroloval človek?

---

## Cvičenie 5 – Experimentovanie a riešenie problémov

Skúste malú zmenu vstupu a pozorujte výsledok. V tichej miestnosti, pri zreteľnej reči a krátkej nahrávke ľahšie zistíte, či postup funguje.

1. **Nahrajte krátku vetu:** Pomocou svojho obvyklého nástroja na nahrávanie uložte súbor PCM WAV, skontrolujte jeho vlastnosti ako v cvičení 1 a zadajte jeho cestu do jednej z ukážok. Porovnajte prepis so svojou vetou.
2. **Zmeňte tému:** Skúste inú ukážku Zava alebo vlastnú nahrávku, na ktorú máte oprávnenie. Overte, či sa mená a čísla rozpoznávajú spoľahlivo.
3. **Použite text v chatovacej úlohe:** Po skontrolovaní prepisu a oprave chýb vložte jeho krátku časť do chatovacej ukážky z časti 3 a požiadajte o zhrnutie. Porovnajte zhrnutie s prepisom; môžu sa v ňom objaviť ďalšie chyby.

Ak výsledok nezodpovedá vašim očakávaniam, podľa príznaku zúžte výber ďalšieho kroku:

| Príznak | Čo skontrolovať |
|---------|---------------|
| Súbor sa nenašiel alebo nie sú k dispozícii žiadne ukážky | Spustite príkaz z koreňového priečinka úložiska, skontrolujte cestu a príponu alebo vytvorte ukážkové súbory WAV podľa cvičenia 1. |
| Stiahnutie alebo načítanie modelu zlyhá | Skontrolujte pripojenie pri prvom sťahovaní, dostupné miesto na disku, verziu runtime a podporu zariadenia. Výstup jazyka C# tiež uvádza stav nastavenia poskytovateľa vykonávania. |
| Súbor WAV sa nedá načítať ani rozdeliť na časti | Skontrolujte jeho formát a trvanie; exportujte nekomprimovaný súbor PCM WAV a skúste to znova. |
| Prázdny alebo nepresný prepis | Skúste krátku, zreteľnú nahrávku v angličtine, skontrolujte nastavenie jazyka a porovnajte výsledok s originálom. Python oznámi chybu, ak jeho odpoveď neobsahuje žiadne položky s textom prepisu. |
| Dlhý výstup sa zdá byť neúplný | Porovnajte celý prepis so zdrojom. Skúste kratšie nahrávky alebo ručne pripravené kratšie úseky a skontrolujte aj ich výsledky; ani pri kratších úsekoch nie je zaručená úplnosť. |

---

## Kľúčové poznatky

Prešli ste od textového zadania k zvukovému vstupu a pritom ste ponechali inferenciu lokálnu. Katalóg stále pomáha nájsť a načítať model, ale pri prepise sa používajú rozhrania API špecifické pre zvuk.

Príklady v úložisku používajú rôzne cesty na odoslanie zvukových požiadaviek a rôzne spôsoby spracovania dlhých súborov. Porovnajte ich výsledky a nepredpokladajte, že presnosť alebo pokrytie sú rovnaké.

| Pojem | Čo si zapamätať |
|---------|------------------|
| Príprava modelu | Vyberte model, v prípade potreby ho stiahnite a načítajte `whisper-medium`. |
| Jazyk | Všetky tri ukážky požadujú angličtinu. Výstup vždy skontrolujte. |
| Spracovanie zvuku | Všetky tri ukážky rozdeľujú dlhšie súbory PCM WAV na časti; Python používa `wave`, zatiaľ čo JavaScript a C# vyhľadávajú formát RIFF a dátové časti. |
| Overenie | Rovnocennosť pri spracovaní dlhého zvuku a presnosť prepisu neboli stanovené. |

---

## Zdroje

- [Microsoft Learn: Prepis zvukových súborov pomocou Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrácia so súpravami SDK na inferenciu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Súprava SDK Foundry Local pre Python](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Ďalší krok

Pokračujte na [Časť 10: Používanie vlastných modelov alebo modelov Hugging Face](part10-custom-models.md) a zistite, ako do Foundry Local pridať iný model.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->