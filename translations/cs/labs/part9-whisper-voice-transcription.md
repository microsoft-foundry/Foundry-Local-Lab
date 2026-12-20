![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Část 9: Přepis hlasu pomocí Whisper a Foundry Local

> **Cíl:** Pomocí místního modelu Whisper převeďte zvukovou nahrávku na text a poté přepis porovnejte s tím, co bylo řečeno.

## Přehled

V předchozích cvičeních jste posílali text chatovacímu modelu. Zde místo toho použijete model pro převod řeči na text: přijme nahrávku a vrátí slova, která rozpozná.

Ukázky pro Python, JavaScript a C# načítají `whisper-medium` prostřednictvím Foundry Local a přepisují soubory ve vašem zařízení. První spuštění může vyžadovat připojení k internetu ke stažení závislostí SDK a modelu.

---

## Cíle výuky

Na konci tohoto cvičení budete umět:

- Vysvětlit rozdíl mezi generováním chatu a převodem řeči na text.
- Připravit zvukový model a spustit ukázku přepisu ve zvoleném jazyce.
- Porovnat přepis se zdrojovou nahrávkou a určit chyby rozpoznávání.
- Popsat různé přístupy k dlouhým nahrávkám použité v ukázkách.

---

## Předpoklady

Dokončete [Část 2: Podrobný průvodce Foundry Local SDK](part2-foundry-local-sdk.md) a [Část 3: SDK a rozhraní API](part3-sdk-and-apis.md). Zvolte si jednu jazykovou variantu a ověřte, že má vaše zařízení pro model dostatek místa na disku.

| Varianta | Modul runtime | Ukázka |
|-------|---------|--------|
| Python | Python 3.11–3.14 podle požadavků workshopu | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 nebo novější | `javascript/foundry-local-whisper.mjs` |
| C# | Sada SDK .NET 10 | `csharp/WhisperTranscription.cs` |

> **Poznámka:** Dostupnost modelu, velikost stahování a kompatibilní hardware se mohou lišit. Ukázky požadují `whisper-medium` alias; SDK vybere dostupnou variantu. Ukázka v C# také vyhledá poskytovatele spuštění a v případě potřeby je zaregistruje.

---

## Jak funguje přepis

Představte si model jako posluchače, který si dělá poznámky. Zvuková nahrávka vstoupí do modelu řeči, který vytvoří textový přepis. Na rozdíl od chatovacích ukázek tento úkol nezačíná uživatelskou zprávou pro konverzační model.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Ukázky vytvoří zvukovou položku z cesty k souboru a odešlou ji nativnímu `AudioSession`. Všechny tři požadují přepis v angličtině. Ukázka v C# interně zpracovává streamované segmenty řeči a poté vytiskne dokončený přepis každého souboru nebo části.

| Krok | Ukázka v Pythonu | Ukázka v JavaScriptu | Ukázka v C# # |
|------|---------------|-------------------|-----------|
| Vybrat model | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Připravit jej | `model.download()` a `model.load()` | `model.download()` a `model.load()` | `model.DownloadAsync()` a `model.LoadAsync()` |
| Přepsat | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Přečíst text | `transcription_text(response)` extrahuje text z položek odpovědi | Najít `speechResult` položku a přečíst `result.text` | Ukázka spojí `SpeechSegmentItem.Text` hodnoty |

> **Poznámka:** [Pokyny Microsoft Learn ke zvuku](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) předvádějí nativní zvukové relace a zvukové položky. Ukázka v Pythonu zpracovává také text uvnitř `MessageItem` odpovědí.

---

## Cvičení 1 – Příprava zvuku

Můžete použít vlastní krátkou nahrávku WAV nebo vygenerovat šest nahrávek Zava pro tento workshop. Generátor používá `pyttsx3` a nainstalovaný systémový hlas převodu textu na řeč; dokumentované nastavení pro Windows používá SAPI5. Vlastnosti generovaného hlasu a zvuku závisí na počítači.

V kořenovém adresáři úložiště vytvořte prostředí Pythonu a vygenerujte soubory. Pokud už máte vhodný soubor WAV, můžete tento krok přeskočit.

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

> **Řešení potíží:** Je potřeba funkční systémový hlasový modul a hlas. Pokud generování selže, použijte místo toho vlastní krátký soubor PCM WAV. Generátor přeskočí existující neprázdné ukázkové soubory.

Soubory se ukládají do `samples/audio/`:

| Soubor | Scénář |
|------|----------|
| `zava-customer-inquiry.wav` | Otázka ohledně akumulátorové vrtačky |
| `zava-product-review.wav` | Recenze interiérové barvy |
| `zava-support-call.wav` | Žádost o podporu ohledně skříňky na nářadí |
| `zava-project-planning.wav` | Plánování projektu stavby terasy |
| `zava-workshop-setup.wav` | Popis dílny |
| `zava-full-project-walkthrough.wav` | Delší prohlídka rekonstrukce |

Očekávané znění najdete v souboru `samples/audio/generate_samples.py`. Mějte jej po ruce a ověřte, co model rozpoznal.

### Seznamte se se souborem WAV

Soubor WAV je kontejner pro zvuk. **PCM** je jedním ze způsobů, jak v něm ukládat nekomprimovaný zvuk. Vzorkovací **frekvence** udává počet zvukových měření za sekundu: 16 kHz znamená 16 000 měření za sekundu. **Mono** znamená jeden zvukový kanál.

Jako výchozí nahrávku zkuste krátký, zřetelně namluvený soubor WAV s parametry 16 kHz, mono a 16bitovým PCM. Jde o praktický testovací vstup, nikoli o záruku kompatibility nebo přesnosti. Ukázky vstup výslovně nepřevzorkují. Python čte soubory PCM WAV pomocí standardního modulu `wave` modul. JavaScript a C# prohledávají bloky RIFF souboru WAV, aby našly jeho formát a zvuková data, a to i v případě přítomnosti dalších bloků.

Vlastnosti souboru PCM WAV můžete zkontrolovat pomocí standardního modulu `wave` . V kořenovém adresáři úložiště nahraďte případně ukázkovou cestu cestou ke svému souboru:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Stejný příkaz funguje i v PowerShellu; uvnitř řetězce Pythonu ponechte lomítka. Vzorek o bitové hloubce 16 bitů má šířku dva bajty. Tato kontrola uvádí základní vlastnosti, ale nezaručuje, že model zvuk přijme nebo správně přepíše. Pokud `wave` nedokáže vaši nahrávku otevřít, exportujte kompatibilní soubor PCM WAV a zkuste to znovu.

---

## Cvičení 2 – Spuštění ukázky

Každá ukázka přijímá jednu cestu k souboru. Pokud cestu nezadáte, vyhledá všechny soubory `zava-*.wav` v adresáři `samples/audio/`. Začněte krátkou nahrávkou, abyste mohli zkontrolovat výsledek, než vyzkoušíte delší.

### Python

Nainstalujte požadavky ve zvoleném prostředí Pythonu a poté spusťte ukázku z kořenového adresáře úložiště:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

V PowerShellu se pro ekvivalentní cesty používají zpětná lomítka:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Program stáhne model, pokud ještě není v mezipaměti, načte jej, vypíše rozpoznaný text a zavře zvukovou relaci. U souborů delších než 30 sekund vytvoří dočasné části PCM WAV a spojí jejich přepisy. Po ukončení kontextu částí odstraní dočasný adresář a v bloku `finally` odpojí model a zavře správce.

### JavaScript

Nainstalujte závislosti z adresáře JavaScriptu a poté spusťte ukázku z kořenového adresáře úložiště:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

V PowerShellu použijte stejné příkazy s `javascript\foundry-local-whisper.mjs` a `samples\audio\zava-customer-inquiry.wav` v posledním příkazu.

Ukázka vytvoří `AudioSession`, nastaví jazyk požadavku na `"en"`a vypíše text položky `speechResult` . V části `finally`uvolní prostředky relace a správce a odpojí model; nespouští webovou službu.

### C#

Spusťte existující projekt z kořenového adresáře úložiště. `whisper` vybere toto cvičení ve směrovači příkazů projektu:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Ekvivalentní cesta v PowerShellu je:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Ukázka vytvoří nativní `AudioSession`, nastaví jazyk na `"en"` prostřednictvím `RequestOptions`a povolí streamování. Shromáždí text `SpeechSegmentItem` před vypsáním přepisu. Po úspěšném zpracování se relace uvolní a model odpojí.

> **Řešení potíží:** Pokud model v katalogu chybí nebo jej nelze načíst, zkontrolujte zařízení, modul runtime, volné místo na disku a instalaci Foundry Local. První stažení modelu může trvat několik minut.

---

## Cvičení 3 – Projděte si kód

Nyní sledujte cestu nahrávky od výběru modelu až po přepis. Následující úryvky pocházejí z existujících ukázek; nejde o samostatné programy. Chcete-li použít jejich přípravu a uvolnění prostředků, spusťte soubory z cvičení 2.

### Nejprve vyberte model

V Pythonu je alias přívětivý název používaný k vyhledání modelu v katalogu:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Kompletní ukázka ověří, zda model nechybí, v případě potřeby jej stáhne a načte. Tím se model zpřístupní zvukové relaci.

### Přidejte požadavek

Ukázka v Pythonu představuje nahrávku nebo její část jako zvukovou položku. Tento úryvek používá vybraný `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` určuje soubor, který se má přepsat. Kompletní ukázka vytvoří a zavře požadavek pomocí správce kontextu, jak je znázorněno dále.

### Zpracujte požadavek

Relace spravuje operaci přepisu. Správce kontextu `audio_chunks()` poskytne původní cestu pro krátký soubor nebo cesty k dočasným částem pro delší soubor; správci kontextu požadavku a odpovědi po použití uvolní své prostředky:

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

Možnosti relace požadují přepis v angličtině. Pomocná funkce čte snímky WAV pomocí `wave` a při ukončení kontextu odstraní dočasný adresář, a to i v případě výjimky. Pomocná funkce `transcription_text()` v ukázce spojuje text z `SpeechResultItem` a `TextItem` odpovědí, stejně jako `TextItem` částí uvnitř `MessageItem`. Pokud nejsou vráceny žádné textové položky přepisu, vyvolá chybu.

### Porovnejte relaci v JavaScriptu

Ukázka v JavaScriptu také používá nativní relaci. Tento úryvek předpokládá, že `AudioSession`, `Request`a `Item` jsou importovány a model je již načten:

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

Položka `audioPath` odkazuje na původní krátký soubor WAV nebo na jednu z dočasných částí delší nahrávky. Kompletní ukázka vytvoří jednu relaci a znovu ji použije pro každý soubor nebo část.

### Porovnejte relaci v C# #

Ukázka v C# také používá nativní relaci, ale požaduje streamované výsledky. Její pomocná funkce shromažďuje jednotlivé segmenty do přepisu, místo aby je vypisovala hned po příchodu. Tento úryvek předpokládá, že relace již byla vytvořena a streamování povoleno:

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

Kompletní pomocná funkce vrací `transcript.ToString()`. Uvolněním položek odpovědi, závěrečné odpovědi a relace se uvolní jejich prostředky.

---

## Cvičení 4 – Porovnejte krátké a dlouhé nahrávky

Nejprve porovnejte krátký přepis s textem vygenerovaným generátorem. Věnujte pozornost názvům produktů, číslům a technickým termínům. Výstup modelu se může lišit, proto nemusí být věrohodně znějící přepis správný.

Při testu na Windows x64 s JavaScript SDK 2.5.0 vytvořila krátká nahrávka text, ale názvy produktů byly rozpoznány chybně; délka zvuku nebyla vrácena. Čas, který ukázka vypíše, je doba zpracování, nikoli délka nahrávky.

Poté vyzkoušejte delší nahrávku a poznamenejte si rozdíly mezi implementacemi:

| Varianta | Přístup k dlouhému zvuku v úložišti |
|-------|---------------------------------------|
| Python | Používá `wave` ke čtení snímků PCM WAV, u souborů delších než 30 sekund zapisuje dočasné části a spojuje jejich přepisy. |
| JavaScript | Vyhledává bloky formátu a dat v souboru PCM WAV, u souborů delších než 30 sekund zapisuje dočasné části a spojuje jejich přepisy. |
| C# | Vyhledává bloky formátu a dat v souboru PCM WAV a před spojením výsledků používá dočasné části o délce 30 sekund. |

> **Důležité:** Rozdělení na části nezaručuje úplný přepis. Při testu na Windows x64 dosáhly ukázky v Pythonu a JavaScriptu `whisper-medium` konce dlouhé nahrávky, ale vynechaly v ní podstatné pasáže. Porovnání s 15sekundovými částmi zachytilo z této nahrávky více, ale u dvou dalších nahrávek vynechalo více slov. Zkontrolujte celý přepis podle zdrojové nahrávky, nejen jeho začátek a konec. Výsledky se mohou lišit podle modelu a zařízení.

Rozdělovací funkce pro JavaScript a C# podporují nekomprimované soubory PCM WAV se vzorky o bitové hloubce 8, 16, 24 nebo 32 bitů; chybné nebo nepodporované formáty odmítnou. Tyto ukázky v úložišti nepotvrzují podporu komprimovaného zvuku, MP3 ani M4A. Všechny tři ukázky po zpracování odstraní dočasné soubory částí, i když přepis selže. Zpracovávejte pouze nahrávky, k jejichž zpracování máte oprávnění.

### Vyzkoušejte dávkové ukázky

Až bude krátký soubor fungovat, spusťte vybranou ukázku **bez argumentu se souborem** z kořenového adresáře úložiště. Vyhledá všechny soubory `zava-*.wav` , včetně delší prohlídky, pokud je k dispozici:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

V PowerShellu použijte `python python\foundry-local-whisper.py` nebo `node javascript\foundry-local-whisper.mjs`; příkaz pro C# je stejný. Spuštění těchto příkazů může trvat dlouho: spusťte pouze variantu, kterou chcete prozkoumat.

### Porovnejte, co jste slyšeli

1. Vyberte krátkou ukázku a najděte její soubor `text` v adresáři `samples/audio/generate_samples.py`. Při poslechu nahrávky čtěte původní text.
2. Porovnejte přepis s tímto textem. Všimněte si jednoho názvu produktu, čísla nebo technického termínu, který model správně rozpoznal, a jednoho, který nerozpoznal. Pokud se neobjevily žádné chyby, zkuste jinou nahrávku.
3. Pokud máte nakonfigurovanou zvukovou stopu v jiném jazyce, spusťte **stejný soubor WAV** s ní a porovnejte vynechané části a formulace. Rozdíly mohou být způsobeny cestou požadavku nebo variantou modelu; jde o pozorovací cvičení, nikoli o test shody.
4. Volitelně přepište `zava-full-project-walkthrough.wav` výslovně. Ve vybrané stopě sledujte zprávy o částech a pak porovnejte začátek, zdánlivou hranici a konec s originálem. Pokud zpracování selže, zastavte se a zjistěte příčinu; úspěšný výstup nedokazuje, že byl záznam zpracován celý.

> **Tip:** Část je krátký úsek nahrávky. Všechny tři ukázky rozdělují dlouhý zvuk na pevné 30sekundové úseky, nikoli na hranice vět, takže slova nebo kontext poblíž rozdělení se mohou ztratit nebo změnit.

### Otázky k zamyšlení

1. Která slova model přeslechl a jak byste je mohli ověřit?
2. Jaké informace se mohou ztratit, když věta překročí hranici části?
3. Proč může být nutné přepis před sdílením zkontrolovat člověkem?

---

## Cvičení 5 – Experimentování a řešení problémů

Zkuste malou změnu vstupu a sledujte výsledek. V tiché místnosti, při zřetelné řeči a s krátkou nahrávkou se snáze pozná, zda proces funguje.

1. **Nahrajte krátkou větu:** Pomocí svého obvyklého nástroje pro nahrávání uložte soubor PCM WAV, zkontrolujte jeho vlastnosti jako ve cvičení 1 a předejte jeho cestu jedné ukázce. Porovnejte přepis se svou větou.
2. **Změňte téma:** Vyzkoušejte jinou ukázku Zava nebo vlastní nahrávku, k jejímuž použití máte oprávnění. Ověřte, zda jsou jména a čísla rozpoznávána spolehlivě.
3. **Použijte text v úloze chatu:** Po kontrole přepisu a opravě případných chyb vložte jeho krátkou část do ukázky chatu z části 3 a požádejte o shrnutí. Porovnejte shrnutí s přepisem; mohou se v něm objevit další chyby.

Pokud výsledek neodpovídá vašemu očekávání, podle příznaku určete další krok:

| Příznak | Co zkontrolovat |
|---------|---------------|
| Soubor nebyl nalezen nebo nejsou k dispozici žádné ukázky | Spusťte příkaz z kořenového adresáře úložiště, zkontrolujte cestu a příponu nebo ve cvičení 1 vygenerujte ukázkové soubory WAV. |
| Stažení nebo načtení modelu selže | Zkontrolujte připojení při prvním stahování, dostupné místo na disku, verzi běhového prostředí a podporu zařízení. Výstup C# také uvádí stav nastavení poskytovatele provádění. |
| Soubor WAV nelze načíst nebo rozdělit na části | Zkontrolujte jeho formát a délku; exportujte nekomprimovaný soubor PCM WAV a zkuste to znovu. |
| Prázdný nebo nepřesný přepis | Zkuste krátkou a zřetelnou nahrávku v angličtině, zkontrolujte nastavení jazyka a porovnejte výsledek s originálem. Python ohlásí chybu, pokud jeho odpověď neobsahuje žádné položky s textem přepisu. |
| Dlouhý výstup se zdá neúplný | Porovnejte celý přepis se zdrojem. Zkuste kratší nahrávky nebo ručně připravené kratší úseky a pak zkontrolujte i jejich výsledky; u kratších úseků není zaručeno, že budou úplné. |

---

## Klíčové poznatky

Přešli jste od textového zadání ke zvukovému vstupu, přičemž odvození zůstalo lokální. Katalog stále pomáhá najít a načíst model, ale přepis využívá rozhraní API specifická pro zvuk.

Příklady v úložišti používají různé cesty pro zvukové požadavky a zpracování dlouhých souborů. Porovnejte jejich výsledky, místo abyste předpokládali stejnou přesnost nebo pokrytí.

| Koncept | Co si zapamatovat |
|---------|------------------|
| Příprava modelu | Vyberte model, v případě potřeby jej stáhněte a načtěte `whisper-medium`. |
| Jazyk | Všechny tři ukázky požadují angličtinu. Výstup vždy zkontrolujte. |
| Zpracování zvuku | Všechny tři ukázky rozdělují delší soubory PCM WAV na části; Python používá `wave`, zatímco JavaScript a C# vyhledávají formát RIFF a datové části. |
| Ověření | Shoda při zpracování dlouhého zvuku ani přesnost přepisu nebyly ověřeny. |

---

## Zdroje

- [Microsoft Learn: Přepis zvukových souborů pomocí Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrace se sadami SDK pro odvození](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Sada SDK Foundry Local pro Python](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Další krok

Pokračujte na [Část 10: Používání vlastních modelů nebo modelů Hugging Face](part10-custom-models.md) a seznamte se s tím, jak do Foundry Local přidat jiný model.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->