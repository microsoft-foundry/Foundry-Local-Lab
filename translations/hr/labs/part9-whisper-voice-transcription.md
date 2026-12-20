![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 9. dio: Transkripcija govora pomoću Whispera i Foundry Locala

> **Cilj:** Upotrijebite lokalni model Whisper za pretvaranje audiozapisa u tekst, a zatim usporedite transkript s izgovorenim riječima.

## Pregled

U prethodnim ste vježbama slali tekst modelu za razgovor. Ovdje ćete umjesto toga upotrijebiti model za pretvorbu govora u tekst: on prima snimku i vraća prepoznate riječi.

Primjeri za Python, JavaScript i C# učitavaju `whisper-medium` putem Foundry Locala i transkribiraju datoteke na vašem uređaju. Pri prvom pokretanju možda će biti potrebna internetska veza za preuzimanje ovisnosti SDK-a i modela.

---

## Ciljevi učenja

Po završetku ove vježbe moći ćete:

- Objasniti razliku između generiranja razgovora i pretvorbe govora u tekst.
- Pripremiti audio model i pokrenuti primjer transkripcije na odabranom jeziku.
- Usporediti transkript s izvornikom i prepoznati pogreške u prepoznavanju.
- Opisati različite pristupe obradi dugih audiozapisa koje koriste primjeri.

---

## Preduvjeti

Dovršite [2. dio: Detaljan pregled SDK-a Foundry Local](part2-foundry-local-sdk.md) i [3. dio: SDK-ovi i API-ji](part3-sdk-and-apis.md). Odaberite jednu jezičnu verziju i provjerite ima li vaš uređaj dovoljno prostora na disku za model.

| Verzija | Okruženje | Primjer |
|-------|---------|--------|
| Python | Python 3.11–3.14 za potrebe radionice | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 ili noviji | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Napomena:** Dostupnost modela, veličina preuzimanja i kompatibilni hardver mogu se razlikovati. Primjeri zatražuju `whisper-medium` alias; SDK odabire dostupnu varijantu. Primjer za C# također pronalazi i, prema potrebi, registrira pružatelje izvršavanja.

---

## Kako funkcionira transkripcija

Zamislite model kao slušatelja koji zapisuje bilješke. Snimka se šalje govornom modelu, koji stvara tekstualni transkript. Za razliku od primjera razgovora, ovaj zadatak ne započinje korisničkom porukom namijenjenom razgovornom modelu.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Primjeri stvaraju audio stavku iz putanje do datoteke i šalju je izvornom `AudioSession`. Sva tri primjera zatražuju transkripciju na engleskom jeziku. Primjer za C# interno obrađuje segmente govora koji se prenose u toku, a zatim ispisuje dovršeni transkript za svaku datoteku ili dio.

| Korak | Primjer za Python | Primjer za JavaScript | Primjer za C# primjer |
|------|---------------|-------------------|-----------|
| Odabir modela | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Priprema | `model.download()` i `model.load()` | `model.download()` i `model.load()` | `model.DownloadAsync()` i `model.LoadAsync()` |
| Transkripcija | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Čitanje teksta | `transcription_text(response)` izdvaja tekst iz stavki odgovora | Pronađite `speechResult` stavku i pročitajte `result.text` | Primjer spaja `SpeechSegmentItem.Text` vrijednosti |

> **Napomena:** [Smjernice za zvuk na usluzi Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) prikazuju izvorne audio sesije i audio stavke. Primjer za Python obrađuje i tekst unutar `MessageItem` .

---

## Vježba 1 – Priprema zvuka

Možete upotrijebiti kratak WAV zapis vlastitog govora ili generirati šest Zava snimki za radionicu. Generator koristi `pyttsx3` i instalirani sistemski glas za pretvorbu teksta u govor; dokumentirane upute za postavljanje u sustavu Windows koriste SAPI5. Glas i karakteristike zvuka ovise o računalu.

U korijenskoj mapi repozitorija stvorite Python okruženje i generirajte datoteke. Ako već imate odgovarajuću WAV datoteku, ovaj korak možete preskočiti.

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

> **Otklanjanje poteškoća:** Potreban je ispravan sistemski govorni mehanizam i glas. Ako generiranje ne uspije, upotrijebite vlastitu kratku PCM WAV datoteku. Generator preskače postojeće datoteke s uzorcima koje nisu prazne.

Datoteke se spremaju u `samples/audio/`:

| Datoteka | Scenarij |
|------|----------|
| `zava-customer-inquiry.wav` | Pitanje o akumulatorskoj bušilici |
| `zava-product-review.wav` | Recenzija unutarnje boje |
| `zava-support-call.wav` | Zahtjev za podršku za alatni sanduk |
| `zava-project-planning.wav` | Planiranje projekta izgradnje drvene terase |
| `zava-workshop-setup.wav` | Opis radionice |
| `zava-full-project-walkthrough.wav` | Dulji obilazak tijekom renovacije |

Očekivane riječi nalaze se u `samples/audio/generate_samples.py`. Imajte ih pri ruci kako biste provjerili što je model prepoznao.

### Upoznajte svoju WAV datoteku

WAV datoteka spremnik je za zvuk. **PCM** jedan je od načina pohrane nekomprimiranog zvuka u njoj. **Frekvencija uzorkovanja** broj je mjerenja zvuka u sekundi: 16 kHz znači 16 000 mjerenja svake sekunde. **Mono** znači da postoji jedan audio kanal.

Za početnu snimku pokušajte upotrijebiti kratku, jasno izgovorenu PCM WAV datoteku, mono, 16 kHz i 16-bitnu. To je praktičan ulazni podatak za testiranje, a ne jamstvo kompatibilnosti ili točnosti. Primjeri ne mijenjaju izričito frekvenciju uzorkovanja ulaznog zvuka. Python čita PCM WAV datoteke pomoću standardnog modula `wave` . Primjeri za JavaScript i C# čitaju RIFF dijelove WAV datoteke kako bi pronašli njezin format i audio podatke, čak i ako datoteka sadrži dodatne dijelove.

Svojstva PCM WAV datoteke možete provjeriti pomoću standardnog Pythonova modula `wave` . U korijenskoj mapi repozitorija zamijenite primjer putanje svojom datotekom ako je potrebno:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Ista naredba radi u PowerShellu; unutar Pythonova niza zadržite kose crte. Uzorak od 16 bita širok je dva bajta. Ova provjera prikazuje osnovna svojstva, ali ne jamči da će model prihvatiti zvuk ili ga točno transkribirati. Ako `wave` ne može otvoriti vašu snimku, izvezite je kao kompatibilnu PCM WAV datoteku i pokušajte ponovno.

---

## Vježba 2 – Pokretanje primjera

Svaki primjer prihvaća jednu putanju do datoteke. Ako ne navedete putanju, tražit će sve datoteke `zava-*.wav` u mapi `samples/audio/`. Započnite s kratkom snimkom kako biste mogli provjeriti rezultat prije nego što pokušate s duljom.

### Python

Instalirajte zahtjeve u odabranom Python okruženju, a zatim pokrenite primjer iz korijenske mape repozitorija:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

U PowerShellu se koriste ekvivalentne putanje s obrnutim kosim crtama:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Program preuzima model ako nije predmemoriran, učitava ga, ispisuje prepoznati tekst i zatvara audio sesiju. Za datoteke dulje od 30 sekundi stvara privremene PCM WAV dijelove i spaja njihove transkripte. Privremenu mapu čisti nakon izlaska iz konteksta dijeljenja na dijelove, a model rasterećuje i upravitelj zatvara u bloku `finally` .

### JavaScript

Instalirajte ovisnosti iz mape JavaScript, a zatim pokrenite primjer iz korijenske mape repozitorija:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

U PowerShellu upotrijebite iste naredbe s `javascript\foundry-local-whisper.mjs` i `samples\audio\zava-customer-inquiry.wav` u završnoj naredbi.

Primjer stvara `AudioSession`, postavlja jezik zahtjeva na `"en"`i ispisuje tekst stavke `speechResult` . Rasterećuje model te odlaže sesiju i upravitelj u `finally`; ne pokreće web-uslugu.

### C#

Pokrenite postojeći projekt iz korijenske mape repozitorija. `whisper` odabire ovu vježbu u usmjerivaču naredbi projekta:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Ekvivalentna putanja za PowerShell glasi:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Primjer stvara izvornu `AudioSession`, postavlja jezik na `"en"` putem `RequestOptions`i omogućuje strujanje. Prikuplja tekst `SpeechSegmentItem` prije ispisa transkripta. Nakon uspješne obrade sesija se odlaže, a model rasterećuje.

> **Otklanjanje poteškoća:** Ako model nedostaje u katalogu ili se ne može učitati, provjerite uređaj, okruženje, prostor na disku i instalaciju Foundry Locala. Prvo preuzimanje modela može potrajati nekoliko minuta.

---

## Vježba 3 – Praćenje koda

Sada pratite put snimke od odabira modela do transkripta. Isječci u nastavku izdvojeni su iz postojećih primjera i nisu samostalni programi; pokrenite datoteke iz 2. vježbe kako bi se izvršilo i njihovo postavljanje te čišćenje.

### Započnite s modelom

U Pythonu je alias prijateljski naziv koji se koristi za pronalaženje modela u katalogu:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Cjeloviti primjer provjerava nedostaje li model, preuzima ga ako je potrebno i učitava ga. Tako pripremljeni model postaje dostupan audio sesiji.

### Dodajte zahtjev

Primjer za Python predstavlja snimku ili dio kao audio stavku. Ovaj isječak koristi odabrani `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` određuje datoteku koju treba transkribirati. Cjeloviti primjer stvara zahtjev i zatvara ga pomoću upravitelja konteksta, kao što je prikazano u nastavku.

### Obradite zahtjev

Sesija upravlja postupkom transkripcije. Upravitelj konteksta `audio_chunks()` vraća izvornu putanju za kratku datoteku ili putanje do privremenih dijelova za dulju; upravitelji konteksta zahtjeva i odgovora oslobađaju svoje resurse nakon upotrebe:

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

Mogućnosti sesije zatražuju transkripciju na engleskom jeziku. Pomoćna funkcija čita WAV okvire pomoću `wave` i čisti privremenu mapu nakon izlaska iz konteksta, čak i u slučaju iznimke. Pomoćna funkcija u primjeru `transcription_text()` spaja tekst iz `SpeechResultItem` i `TextItem` odgovora, kao i `TextItem` dijelove unutar `MessageItem`. Ako se ne vrate stavke s tekstom transkripcije, javlja pogrešku.

### Usporedite sesiju za JavaScript

Primjer za JavaScript također koristi izvornu sesiju. Ovaj isječak pretpostavlja da su `AudioSession`, `Request`, kao i `Item` , uvezeni te da je model već učitan:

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

Pokazuje na izvornu kratku WAV datoteku ili na jedan od privremenih dijelova za dulju snimku. Cjeloviti primjer stvara jednu sesiju i ponovno je koristi za svaku datoteku ili dio. `audioPath` putanju

### Usporedite sesiju za C# sesiju

Primjer za C# također koristi izvornu sesiju, ali zatražuje rezultate u toku. Njegova pomoćna funkcija prikuplja svaki segment u transkript umjesto da ispisuje segmente čim stignu. Ovaj isječak pretpostavlja da je sesija već stvorena i da je strujanje omogućeno:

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

Cjelovita pomoćna funkcija vraća `transcript.ToString()`. Odlaganjem stavki odgovora, završnog odgovora i sesije oslobađaju se njihovi resursi.

---

## Vježba 4 – Usporedba kratkih i dugih snimki

Najprije usporedite kratki transkript s tekstom u generatoru. Posebno obratite pozornost na nazive proizvoda, brojeve i tehničke izraze. Izlaz modela može se razlikovati, stoga uvjerljiv transkript nije nužno i točan.

U provjeri na sustavu Windows x64 s JavaScript SDK-om 2.5.0 kratka snimka dala je tekst, ali su nazivi proizvoda bili pogrešno prepoznati; trajanje zvuka nije vraćeno. Vrijeme izvođenja koje ispisuje primjer predstavlja vrijeme obrade, a ne trajanje snimke.

Zatim isprobajte dulju snimku i zabilježite razlike među implementacijama:

| Verzija | Pristup dugom zvuku u repozitoriju |
|-------|---------------------------------------|
| Python | Koristi `wave` za čitanje PCM WAV okvira, zapisuje privremene dijelove za datoteke dulje od 30 sekundi i spaja njihove transkripte. |
| JavaScript | Pronalazi dijelove formata i podataka u PCM WAV datoteci, zapisuje privremene dijelove za datoteke dulje od 30 sekundi i spaja njihove transkripte. |
| C# | Pronalazi dijelove formata i podataka u PCM WAV datoteci te koristi privremene dijelove od 30 sekundi prije spajanja rezultata. |

> **Važno:** Dijeljenje na dijelove ne jamči potpun transkript. U testu na sustavu Windows x64, uzorci za Python i JavaScript `whisper-medium` dosegnuli su kraj duge snimke, ali su izostavili znatne dijelove njezina sadržaja. Usporedba snimke od 15 sekundi obuhvatila je veći dio te snimke, ali je u dvije druge propustila više riječi. Usporedite cijeli transkript s izvornikom, a ne samo njegov početak i kraj. Rezultati se mogu razlikovati ovisno o modelu i uređaju.

Djelitelji na dijelove za JavaScript i C# podržavaju nekomprimirane PCM WAV datoteke s uzorcima od 8, 16, 24 ili 32 bita; neispravni ili nepodržani formati se odbacuju. Ovi primjeri iz repozitorija ne potvrđuju podršku za komprimirani zvuk, MP3 ni M4A. Sva tri primjera nakon obrade čiste privremene datoteke dijelova, čak i ako transkripcija ne uspije. Koristite samo snimke za čiju ste obradu ovlašteni.

### Isprobajte primjere za skupnu obradu

Nakon što kratka datoteka proradi, pokrenite odabrani primjer **bez argumenta datoteke** iz korijenske mape repozitorija. Pronalazi sve datoteke `zava-*.wav` uključujući i dulji obilazak, ako postoji:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

U PowerShellu upotrijebite `python python\foundry-local-whisper.py` ili `node javascript\foundry-local-whisper.mjs`; za C# naredba je ista. Ove naredbe mogu potrajati; pokrenite samo verziju koju želite isprobati.

### Usporedite s onim što ste čuli

1. Odaberite kratki primjer i pronađite njegov `text` u `samples/audio/generate_samples.py`. Čitajte izvornik dok slušate snimku.
2. Usporedite transkript s tim tekstom. Zabilježite jedan naziv proizvoda, broj ili tehnički izraz koji je model ispravno prepoznao i jedan koji je pogrešno prepoznao. Ako nema pogrešaka, pokušajte s drugom snimkom.
3. Ako imate konfiguriran zapis na drugom jeziku, pokrenite **istu WAV datoteku** s njim i usporedite izostavljene dijelove i formulacije. Razlike mogu nastati zbog putanje zahtjeva ili varijante modela; ovo je vježba opažanja, a ne test jednakosti.
4. Po želji izričito transkribirajte `zava-full-project-walkthrough.wav` . Pratite poruke o segmentima na odabranom zapisu, a zatim usporedite početak, prividnu granicu i kraj s izvornikom. Zaustavite postupak i istražite problem ako obrada ne uspije; uspješan izlaz ne dokazuje da je obuhvaćen cijeli zapis.

> **Savjet:** Segment je kratak dio snimke. Sva tri primjera dijele dugi zvuk na fiksne granice od 30 sekundi, a ne na granice rečenica, pa se riječi ili kontekst blizu granice mogu izgubiti ili promijeniti.

### Pitanja za razmatranje

1. Koje je riječi model pogrešno čuo i kako biste ih mogli provjeriti?
2. Koje se informacije mogu izgubiti kada rečenica prelazi granicu segmenta?
3. Zašto bi transkript možda trebalo pregledati prije dijeljenja?

---

## Vježba 5 – Eksperimentiranje i otklanjanje poteškoća

Unesite malu promjenu u ulaz i promatrajte rezultat. U tihoj prostoriji, uz jasan govor i kratku snimku, lakše ćete utvrditi radi li cjevovod ispravno.

1. **Snimite kratku rečenicu:** S pomoću uobičajenog alata za snimanje spremite PCM WAV datoteku, provjerite njezina svojstva kao u Vježbi 1 i proslijedite njezinu putanju jednom od primjera. Usporedite transkript sa svojom rečenicom.
2. **Promijenite temu:** Isprobajte drugi primjer iz Zave ili vlastitu snimku za koju imate ovlaštenje. Provjerite prepoznaju li se imena i brojevi pouzdano.
3. **Upotrijebite tekst u zadatku za chat:** Nakon što pregledate transkript i ispravite pogreške, zalijepite kratak odlomak u primjer za chat iz 3. dijela i zatražite sažetak. Usporedite sažetak s transkriptom jer se u njemu mogu pojaviti dodatne pogreške.

Ako rezultat nije onakav kakav ste očekivali, na temelju simptoma odredite sljedeći korak:

| Simptom | Što provjeriti |
|---------|---------------|
| Datoteka nije pronađena ili nema primjera | Pokrenite iz korijenskog direktorija spremišta, provjerite putanju i datotečni nastavak ili izradite ogledne WAV datoteke u Vježbi 1. |
| Preuzimanje ili učitavanje modela nije uspjelo | Provjerite vezu za prvo preuzimanje, raspoloživi prostor na disku, verziju okruženja za izvršavanje i podršku za uređaj. Izlaz za C# # također prikazuje status postavljanja davatelja izvršavanja. |
| WAV datoteku nije moguće pročitati ili podijeliti na segmente | Provjerite njezin format i trajanje; izvezite nekomprimiranu PCM WAV datoteku i pokušajte ponovno. |
| Prazan ili netočan transkript | Pokušajte s kratkom i jasnom snimkom na engleskom, provjerite jezičnu postavku i usporedite rezultat s izvornikom. Python prijavljuje pogrešku ako njegov odgovor ne sadrži nijednu stavku teksta transkripcije. |
| Čini se da je dugi izlaz nepotpun | Usporedite cijeli transkript s izvornikom. Pokušajte s kraćim snimkama ili ručno pripremljenim kraćim segmentima, a zatim pregledajte i te rezultate; kraći segmenti nisu nužno potpuni. |

---

## Ključne napomene

Prešli ste s tekstualnog upita na zvučni ulaz, a zaključivanje je i dalje ostalo lokalno. Katalog i dalje pomaže pronaći i učitati model, no za transkripciju se upotrebljavaju API-ji namijenjeni zvuku.

Primjeri u spremištu koriste različite putanje zahtjeva za zvuk i načine obrade dugih datoteka. Usporedite njihove rezultate umjesto da pretpostavite da su točnost i obuhvat jednaki.

| Pojam | Što treba zapamtiti |
|---------|------------------|
| Priprema modela | Odaberite model, po potrebi ga preuzmite i učitajte `whisper-medium`. |
| Jezik | Sva tri primjera zadaju engleski jezik. Uvijek pregledajte izlaz. |
| Obrada zvuka | Sva tri dijele dulje PCM WAV datoteke na segmente; Python upotrebljava `wave`, dok JavaScript i C# pronalaze RIFF format i podatkovne segmente. |
| Provjera | Jednakost obrade dugog zvuka i točnost transkripcije nisu utvrđene. |

---

## Resursi

- [Microsoft Learn: Transkribiranje zvučnih datoteka uz Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integracija sa SDK-ovima za zaključivanje](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Sljedeći korak

Nastavite na [10. dio: Upotreba prilagođenih modela ili modela s Huga Facea](part10-custom-models.md) kako biste istražili kako uvesti drugi model u Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->