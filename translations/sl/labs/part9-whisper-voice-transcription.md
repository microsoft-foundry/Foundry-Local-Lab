![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 9. del: Prepisovanje govora z Whisper in Foundry Local

> **Cilj:** Uporabite lokalni model Whisper za pretvorbo zvočnega posnetka v besedilo, nato pa prepis primerjajte z izgovorjenim.

## Pregled

V prejšnjih vajah ste besedilo pošiljali modelu za klepet. Tukaj boste namesto tega uporabili model za pretvorbo govora v besedilo: ta sprejme posnetek in vrne prepoznane besede.

Primeri za Python, JavaScript in C## naložijo `whisper-medium` prek Foundry Local in prepišejo datoteke v vaši napravi. Prvi zagon bo morda zahteval internetno povezavo za prenos odvisnosti SDK-ja in modela.

---

## Učni cilji

Ob koncu te vaje boste znali:

- razložiti razliko med ustvarjanjem klepeta in pretvorbo govora v besedilo.
- pripraviti zvočni model in zagnati primer prepisa v izbranem jeziku.
- primerjati prepis z izvirnikom in prepoznati napake pri prepoznavanju.
- opisati različne pristope primerov za obdelavo dolgih zvočnih posnetkov.

---

## Predpogoji

Dokončajte [2. del: Poglobljen pregled SDK-ja Foundry Local](part2-foundry-local-sdk.md) in [3. del: SDK-ji in API-ji](part3-sdk-and-apis.md). Izberite eno jezikovno različico in poskrbite, da bo v napravi dovolj prostora na disku za model.

| Različica | Izvajalno okolje | Primer |
|-------|---------|--------|
| Python | Python 3.11–3.14, kot zahtevajo pogoji delavnice | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 ali novejši | `javascript/foundry-local-whisper.mjs` |
| C## | SDK .NET 10 | `csharp/WhisperTranscription.cs` |

> **Opomba:** Razpoložljivost modela, velikost prenosa in združljiva strojna oprema se lahko razlikujejo. Primeri zahtevajo `whisper-medium` vzdevek; SDK izbere razpoložljivo različico. Primer za C## poleg tega poišče in po potrebi registrira ponudnike izvajanja.

---

## Kako deluje prepisovanje

Predstavljajte si model kot poslušalca, ki si zapisuje. Zvočni posnetek vstopi v govorni model, ki ustvari prepis. Za razliko od primerov za klepet se to opravilo ne začne z uporabniškim sporočilom za pogovorni model.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Primeri iz poti do datoteke ustvarijo zvočni element in ga pošljejo izvornemu `AudioSession`. Vsi trije zahtevajo prepis v angleščini. Primer za C## v ozadju obdeluje pretočne govorne segmente, nato pa izpiše dokončani prepis za vsako datoteko ali kos.

| Korak | Primer za Python | Primer za JavaScript | Primer za C## primer |
|------|---------------|-------------------|-----------|
| Izberi model | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Pripravi ga | `model.download()` in `model.load()` | `model.download()` in `model.load()` | `model.DownloadAsync()` in `model.LoadAsync()` |
| Prepiši | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Preberi besedilo | `transcription_text(response)` iz odzivnih elementov pridobi besedilo | Poišči `speechResult` element in preberi `result.text` | Primer združi `SpeechSegmentItem.Text` vrednosti |

> **Opomba:** [smernice za zvok v Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) prikazujejo izvorne zvočne seje in zvočne elemente. Primer za Python obravnava tudi besedilo v `MessageItem` odzivih.

---

## Vaja 1 – Priprava zvoka

Uporabite lahko kratek posnetek WAV, ki ste ga ustvarili sami, ali ustvarite šest zvočnih posnetkov Zava za delavnico. Generator uporablja `pyttsx3` in nameščen sistemski glas za pretvorbo besedila v govor; v dokumentiranih navodilih za Windows je uporabljena tehnologija SAPI5. Značilnosti ustvarjenega glasu in zvoka so odvisne od naprave.

V korenski mapi repozitorija ustvarite okolje Python in generirajte datoteke. Če že imate ustrezno datoteko WAV, lahko ta korak preskočite.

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

> **Odpravljanje težav:** Potreben je delujoč sistemski govorni mehanizem in glas. Če ustvarjanje ne uspe, uporabite svoj kratek zvok PCM WAV. Generator preskoči obstoječe vzorčne datoteke, ki niso prazne.

Datoteke se zapišejo v `samples/audio/`:

| Datoteka | Primer |
|------|----------|
| `zava-customer-inquiry.wav` | Vprašanje o akumulatorskem vrtalniku |
| `zava-product-review.wav` | Ocena notranje barve |
| `zava-support-call.wav` | Zahteva za podporo glede omarice za orodje |
| `zava-project-planning.wav` | Načrtovanje projekta za leseno teraso |
| `zava-workshop-setup.wav` | Opis delavnice |
| `zava-full-project-walkthrough.wav` | Daljši pregled prenove |

Pričakovano besedilo je v datoteki `samples/audio/generate_samples.py`. Imejte jo pri roki, da boste lahko preverili, kaj je model prepoznal.

### Spoznajte svojo datoteko WAV

Datoteka WAV je vsebnik za zvok. **PCM** je eden od načinov shranjevanja nestisnjenega zvoka v njem. Frekvenca **vzorčenja** pove, kolikokrat na sekundo se izmeri zvok: 16 kHz pomeni 16.000 meritev na sekundo. **Mono** pomeni en zvočni kanal.

Za začetek poskusite s kratkim, jasno izgovorjenim posnetkom WAV PCM s frekvenco vzorčenja 16 kHz, enim kanalom in 16-bitno globino. To je praktičen vhodni primer za preizkus, ne pa zagotovilo združljivosti ali natančnosti. Primeri vhodnega zvoka izrecno ne prevzorčijo. Python bere datoteke WAV PCM z uporabo standardnega modula `wave` JavaScript in C## prebereta bloke RIFF v datoteki WAV, da poiščeta obliko in zvočne podatke, tudi kadar so prisotni dodatni bloki.

Lastnosti datoteke WAV PCM lahko pregledate s standardnim modulom za Python `wave` . V korenski mapi repozitorija po potrebi zamenjajte vzorčno pot s svojo:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Isti ukaz deluje v PowerShellu; poševnice naprej v nizu Python pustite nespremenjene. 16-bitni vzorec ima širino dveh bajtov. To preverjanje prikaže osnovne lastnosti, ne zagotavlja pa, da bo model zvok sprejel ali ga natančno prepisal. Če `wave` ne more odpreti vašega posnetka, ga izvozite v združljivi obliki PCM WAV in poskusite znova.

---

## Vaja 2 – Zagon primera

Vsak primer sprejme eno pot do datoteke. Če poti ne navedete, poišče vse datoteke `zava-*.wav` v mapi `samples/audio/`. Začnite s kratkim posnetkom, da lahko preverite rezultat, preden poskusite z daljšim.

### Python

Namestite zahteve v izbranem okolju Python, nato pa zaženite primer iz korenske mape repozitorija:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

V PowerShellu uporabite enakovredne poti z obratnimi poševnicami:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Program prenese model, če še ni shranjen v predpomnilniku, ga naloži, izpiše prepoznano besedilo in zapre zvočno sejo. Za datoteke, daljše od 30 sekund, ustvari začasne kose PCM WAV in združi njihove prepise. Začasni imenik počisti ob izhodu iz konteksta kosov ter v bloku `finally` odstrani model in zapre upravitelja.

### JavaScript

Namestite odvisnosti iz imenika JavaScript, nato pa zaženite primer iz korenske mape repozitorija:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

V PowerShellu uporabite iste ukaze z `javascript\foundry-local-whisper.mjs` in `samples\audio\zava-customer-inquiry.wav` v zadnjem ukazu.

Primer ustvari `AudioSession`, nastavi jezik zahteve na `"en"`in izpiše besedilo `speechResult` elementa. Sejo in upravitelja sprosti ter odstrani model v `finally`; spletne storitve ne zažene.

### C##

Zaženite obstoječi projekt iz korenske mape repozitorija. `whisper` v usmerjevalniku ukazov projekta izbere to vajo:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Enakovredna pot v PowerShellu je:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Primer ustvari izvorni `AudioSession`, nastavi jezik na `"en"` prek `RequestOptions`in omogoči pretakanje. Zbere `SpeechSegmentItem` besedilo, preden izpiše prepis. Po uspešni obdelavi se seja sprosti, model pa odstrani.

> **Odpravljanje težav:** Če modela ni v katalogu ali ga ni mogoče naložiti, preverite napravo, izvajalno okolje, prostor na disku in namestitev Foundry Local. Prvi prenos modela lahko traja več minut.

---

## Vaja 3 – Sledenje kodi

Zdaj sledite posnetku od izbire modela do prepisa. Spodnji izseki so deli obstoječih primerov, ne samostojni programi; za vključitev priprave in čiščenja zaženite datoteke iz 2. vaje.

### Začnite z modelom

V Pythonu je vzdevek prijazno ime, ki se uporablja za iskanje modela v katalogu:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Celoten primer preveri, ali model manjka, ga po potrebi prenese in naloži. Tako je model pripravljen za zvočno sejo.

### Dodajte zahtevo

Primer za Python posnetek ali kos predstavi kot zvočni element. Ta izsek uporablja izbrano `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` določa datoteko za prepis. Celoten primer ustvari in zapre zahtevo v upravitelju konteksta, kot je prikazano v nadaljevanju.

### Obdelajte zahtevo

Seja upravlja operacijo prepisovanja. Upravitelj konteksta `audio_chunks()` vrne izvirno pot za kratko datoteko ali poti do začasnih kosov za daljšo; upravitelja konteksta zahteve in odziva po uporabi sprostita njuna sredstva:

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

Možnosti seje zahtevajo prepis v angleščini. Pomožna funkcija bere zvočne okvire WAV z uporabo `wave` in ob izhodu iz konteksta počisti začasni imenik, tudi če pride do izjeme. Pomožna funkcija v vzorcu `transcription_text()` združi besedilo iz `SpeechResultItem` in `TextItem` odzivov ter tudi iz `TextItem` delov znotraj `MessageItem`. Če ne vrne nobenega besedilnega elementa s prepisom, sproži napako.

### Primerjajte sejo JavaScript

Tudi primer za JavaScript uporablja izvorno sejo. Ta izsek predpostavlja, da sta `AudioSession`, `Request`in `Item` uvožena ter da je model že naložen:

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

Vrednost `audioPath` kaže na izvirno kratko datoteko WAV ali enega od začasnih kosov za daljši posnetek. Celoten primer ustvari eno sejo in jo znova uporabi za vsako datoteko ali kos.

### Primerjajte sejo C## sejo

Tudi primer za C## uporablja izvorno sejo, vendar zahteva pretočne rezultate. Njegova pomožna funkcija zbere vsak segment v prepis, namesto da bi segmente izpisovala sproti. Ta izsek predpostavlja, da je seja že ustvarjena in da je pretakanje omogočeno:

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

Celotna pomožna funkcija vrne `transcript.ToString()`. Sprostitev odzivnih elementov, končnega odziva in seje sprosti njihova sredstva.

---

## Vaja 4 – Primerjava kratkih in dolgih posnetkov

Najprej primerjajte prepis kratkega posnetka z besedilom iz generatorja. Bodite posebej pozorni na imena izdelkov, številke in tehnične izraze. Izhod modela se lahko razlikuje, zato verjeten prepis ni nujno pravilen.

Pri preizkusu v sistemu Windows x64 z JavaScript SDK 2.5.0 je kratek posnetek ustvaril besedilo, vendar so bila imena izdelkov napačno prepoznana; trajanje zvoka ni bilo vrnjeno. Čas, ki ga izpiše primer, je čas obdelave, ne trajanje posnetka.

Nato poskusite z daljšim posnetkom in si zabeležite razlike med izvedbami:

| Različica | Pristop za dolge zvoke v repozitoriju |
|-------|---------------------------------------|
| Python | Za branje zvočnih okvirov PCM WAV uporablja `wave` , za datoteke, daljše od 30 sekund, zapisuje začasne kose in združi njihove prepise. |
| JavaScript | V datoteki PCM WAV poišče bloke oblike in podatkov, za datoteke, daljše od 30 sekund, zapisuje začasne kose in združi njihove prepise. |
| C## | V datoteki PCM WAV poišče bloke oblike in podatkov ter pred združitvijo rezultatov uporabi začasne 30-sekundne kose. |

> **Pomembno:** Razdelitev na kose ne zagotavlja popolnega prepisa. Pri preizkusu v sistemu Windows x64 sta vzorca za Python in JavaScript `whisper-medium` dosegla konec dolgega posnetka, vendar izpustila precejšnje odlomke iz njegove sredine. Pri primerjavi 15-sekundnih kosov je bilo iz tega posnetka obnovljenega več, vendar je bilo v dveh drugih izpuščenih več besed. Celoten prepis primerjajte z izvirnikom, ne le njegovega začetka in konca. Rezultati se lahko razlikujejo glede na model in napravo.

Razdeljevalnika na kose za JavaScript in C## podpirata nestisnjene datoteke PCM WAV z 8-, 16-, 24- ali 32-bitnimi vzorci; neveljavne ali nepodprte oblike zavrneta. Ti vzorčni programi v repozitoriju ne potrjujejo podpore za stisnjen zvok, MP3 ali M4A. Vsi trije primeri po obdelavi počistijo začasne datoteke kosov, tudi če prepisovanje ne uspe. Uporabljajte samo posnetke, za obdelavo katerih imate dovoljenje.

### Preizkusite paketne primere

Ko kratka datoteka deluje, zaženite izbrani primer **brez argumenta za datoteko** iz korenske mape repozitorija. Program poišče vse datoteke `zava-*.wav` , vključno z daljšim pregledom, če je na voljo:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

V PowerShellu uporabite `python python\foundry-local-whisper.py` ali `node javascript\foundry-local-whisper.mjs`; ukaz za C## je enak. Ti ukazi lahko trajajo precej časa: zaženite samo različico, ki jo želite preizkusiti.

### Primerjajte s tem, kar ste slišali

1. Izberite kratek vzorčni posnetek in poiščite njegov `text` v mapi `samples/audio/generate_samples.py`. Med poslušanjem posnetka preberite izvirnik.
2. Primerjajte prepis s tem besedilom. Zabeležite eno ime izdelka, številko ali tehnični izraz, ki ga je model pravilno prepoznal, in enega, ki ga je spregledal. Če ni napak, poskusite z drugim posnetkom.
3. Če imate konfigurirano še eno jezikovno sled, zaženite **isto datoteko WAV** z njo in primerjajte izpuščene dele ter ubeseditev. Razlike so lahko posledica poti zahteve ali različice modela; to je vaja opazovanja, ne preizkus enakovrednosti.
4. Po želji prepišite `zava-full-project-walkthrough.wav` izrecno. V izbrani sledi spremljajte sporočila o kosih, nato pa začetek, navidezno mejo in konec primerjajte z izvirnikom. Če obdelava ne uspe, jo ustavite in raziščite vzrok; uspešen izhod ne dokazuje, da je zajet celoten posnetek.

> **Nasvet:** Kos je kratek odsek posnetka. Vsi trije vzorci dolgo zvočno vsebino razdelijo na fiksnih 30-sekundnih mejah, ne na mejah med stavki, zato se lahko besede ali kontekst ob mestu razdelitve izgubijo ali spremenijo.

### Vprašanja za razmislek

1. Katere besede je model napačno slišal in kako bi jih lahko preverili?
2. Katere informacije se lahko izgubijo, če stavek sega čez mejo med kosoma?
3. Zakaj bo morda treba prepis pred deljenjem pregledati?

---

## Vaja 5 – Eksperimentiranje in odpravljanje težav

Poskusite nekoliko spremeniti vhodne podatke in opazujte rezultat. V tihem prostoru, ob jasnem govoru in s kratkim posnetkom lažje ugotovite, ali cevovod deluje.

1. **Posnemite kratek stavek:** S svojim običajnim orodjem za snemanje shranite datoteko PCM WAV, preglejte njene lastnosti, kot v vaji 1, in njeno pot podajte enemu od vzorcev. Prepis primerjajte s svojim stavkom.
2. **Spremenite temo:** Poskusite drug vzorec Zava ali svoj posnetek, za katerega imate dovoljenje. Preverite, ali so imena in številke zanesljivo prepoznani.
3. **Uporabite besedilo v klepetalni nalogi:** Ko prepis pregledate in popravite morebitne napake, prilepite kratek odlomek v vzorec za klepet iz 3. dela in zahtevajte povzetek. Povzetek primerjajte s prepisom; pri tem se lahko pojavijo dodatne napake.

Če rezultat ni tak, kot ste pričakovali, uporabite simptom, da določite naslednji korak:

| Simptom | Kaj preveriti |
|---------|---------------|
| Datoteke ni mogoče najti ali ni vzorcev | Zaženite iz korenske mape repozitorija, preverite pot in končnico ali ustvarite vzorčne datoteke WAV v vaji 1. |
| Prenos ali nalaganje modela ne uspe | Preverite povezavo za začetni prenos, razpoložljiv prostor na disku, različico izvajalnega okolja in podporo naprave. Izhod C# poroča tudi o stanju nastavitve ponudnika izvajanja. |
| Datoteke WAV ni mogoče prebrati ali razdeliti na kose | Preverite njeno obliko in trajanje; izvozite nestisnjeno datoteko PCM WAV in poskusite znova. |
| Prazen ali netočen prepis | Poskusite s kratkim, jasnim posnetkom v angleščini, preverite jezikovno nastavitev in rezultat primerjajte z izvirnikom. Python javi napako, če njegov odgovor ne vsebuje nobenih elementov z besedilom prepisa. |
| Zdi se, da je dolg izhod nepopoln | Celoten prepis primerjajte z izvirnikom. Poskusite s krajšimi posnetki ali ročno pripravljenimi krajšimi odseki, nato pa preglejte tudi te rezultate; za krajše odseke ni zagotovljeno, da bodo popolni. |

---

## Ključne ugotovitve

Od besedilnega poziva ste prešli na zvočni vhod, pri čemer ste sklepanje še vedno izvajali lokalno. Katalog še vedno pomaga poiskati in naložiti model, vendar se pri prepisovanju uporabljajo posebni zvočni API-ji.

Primeri v repozitoriju uporabljajo različne poti zvočnih zahtev in načine obravnave dolgih datotek. Primerjajte njihove rezultate, namesto da bi predpostavljali enakovredno natančnost ali pokritost.

| Pojem | Kaj si zapomniti |
|---------|------------------|
| Priprava modela | Izberite, po potrebi prenesite in naložite `whisper-medium`. |
| Jezik | Vsi trije vzorci zahtevajo angleščino. Izhod vedno preglejte. |
| Obravnava zvoka | Vsi trije razdelijo daljše datoteke PCM WAV na kose; Python uporablja `wave`, medtem ko JavaScript in C# poiščeta odseka RIFF formata in podatkov. |
| Preverjanje | Enakovrednost pri obdelavi dolgega zvoka in natančnost prepisa nista bili potrjeni. |

---

## Viri

- [Microsoft Learn: Prepisovanje zvočnih datotek s storitvijo Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integracija s SDK-ji za sklepanje](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Python SDK za Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Naslednji korak

Nadaljujte na [10. del: Uporaba modelov po meri ali modelov Hugging Face](part10-custom-models.md) in raziščite, kako v Foundry Local vključiti drug model.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->