![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 9: Puheen litterointi Whisperillä ja Foundry Localilla

> **Tavoite:** Käytä paikallista Whisper-mallia äänitallenteen muuntamiseen tekstiksi ja vertaa sitten litterointia siihen, mitä sanottiin.

## Yleiskatsaus

Aiemmissa harjoituksissa lähetit tekstiä keskustelumallille. Tässä käytät sen sijaan puheentunnistusmallia: se ottaa tallenteen ja palauttaa tunnistamansa sanat.

Python-, JavaScript- ja C# esimerkit lataavat `whisper-medium` Foundry Localin kautta ja litteroivat laitteellasi olevia tiedostoja. Ensimmäisellä käyttökerralla saatetaan tarvita internetyhteyttä SDK-riippuvuuksien ja mallin lataamiseen.

---

## Oppimistavoitteet

Tämän harjoituksen päätteeksi osaat:

- selittää keskustelutekstin generoinnin ja puheentunnistuksen eron.
- valmistella äänimallin ja suorittaa litterointiesimerkin valitsemallasi kielellä.
- verrata litterointia lähteeseen ja tunnistaa tunnistusvirheitä.
- kuvailla esimerkeissä käytettyjä pitkän äänen käsittelytapoja.

---

## Edellytykset

Suorita ensin [Osa 2: Foundry Local SDK:n perusteellinen tarkastelu](part2-foundry-local-sdk.md) ja [Osa 3: SDK:t ja API:t](part3-sdk-and-apis.md). Valitse yksi kielipolku ja varmista, että laitteellasi on riittävästi levytilaa mallille.

| Polku | Suoritusaika | Esimerkki |
|-------|---------|--------|
| Python | Python 3.11–3.14 työpajan vaatimusten mukaisesti | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 tai uudempi | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Huomautus:** Mallien saatavuus, latauskoko ja yhteensopiva laitteisto voivat vaihdella. Esimerkeissä pyydetään `whisper-medium` aliasta; SDK valitsee saatavilla olevan muunnelman. C# -esimerkki myös etsii suorituksentarjoajia ja rekisteröi ne tarvittaessa.

---

## Miten litterointi toimii

Ajattele mallia kuuntelijana, joka tekee muistiinpanoja. Äänitallenne syötetään puhemallille, joka tuottaa tekstimuotoisen litteroinnin. Toisin kuin keskusteluesimerkeissä, tässä tehtävässä ei aloiteta käyttäjän viestillä keskustelumallille.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Esimerkit luovat tiedostopolusta äänikohteen ja lähettävät sen natiiville `AudioSession`. Kaikki kolme pyytävät litterointia englanniksi. C# käsittelee puhesegmenttejä sisäisesti virtana ja tulostaa sitten kunkin tiedoston tai osan valmiin litteroinnin.

| Vaihe | Python-esimerkki | JavaScript-esimerkki | C# -esimerkki |
|------|---------------|-------------------|-----------|
| Valitse malli | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Valmistele se | `model.download()` ja `model.load()` | `model.download()` ja `model.load()` | `model.DownloadAsync()` ja `model.LoadAsync()` |
| Litteroi | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Lue teksti | `transcription_text(response)` poimii tekstin vastauksen kohteista | Etsi `speechResult` kohde ja lue `result.text` | Esimerkki yhdistää `SpeechSegmentItem.Text` arvot |

> **Huomautus:** [Microsoft Learnin ääniopastus](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) esittelee natiiveja ääni-istuntoja ja äänikohteita. Python-esimerkki käsittelee myös tekstiä `MessageItem` vastauksissa.

---

## Harjoitus 1 – Äänen valmistelu

Voit käyttää omaa lyhyttä WAV-tallennetta tai luoda työpajan kuusi Zava-tallennetta. Generaattori käyttää `pyttsx3` ja järjestelmään asennettua tekstistä puheeksi -ääntä; sen dokumentoidussa Windows-asennuksessa käytetään SAPI5:tä. Luodun äänen ja äänen ominaisuudet riippuvat laitteesta.

Luo Python-ympäristö ja generoi tiedostot repositorion juuresta käsin. Jos sinulla on jo sopiva WAV-tiedosto, voit ohittaa tämän vaiheen.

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

> **Vianmääritys:** Tarvitaan toimiva järjestelmän puhemoottori ja ääni. Jos generointi epäonnistuu, käytä sen sijaan omaa lyhyttä PCM WAV -tiedostoasi. Generaattori ohittaa olemassa olevat, ei-tyhjät esimerkkitiedostot.

Tiedostot kirjoitetaan sijaintiin `samples/audio/`:

| Tiedosto | Tilanne |
|------|----------|
| `zava-customer-inquiry.wav` | Kysymys akkukäyttöisestä porakoneesta |
| `zava-product-review.wav` | Arvostelu sisämaalista |
| `zava-support-call.wav` | Työkalupakkia koskeva tukipyyntö |
| `zava-project-planning.wav` | Terassiprojektin suunnittelu |
| `zava-workshop-setup.wav` | Työpajan kuvailu |
| `zava-full-project-walkthrough.wav` | Pidempi remontin läpikäynti |

Odotetut sanat ovat tiedostossa `samples/audio/generate_samples.py`. Pidä se käden ulottuvilla, jotta voit tarkistaa, mitä malli kuuli.

### Tutustu WAV-tiedostoosi

WAV-tiedosto on äänisäiliö. **PCM** on yksi tapa tallentaa pakkaamatonta ääntä sen sisälle. Näytteenottotaajuus **näytteenottotaajuus** tarkoittaa äänimittausten määrää sekunnissa: 16 kHz tarkoittaa 16 000 mittausta sekunnissa. **Mono** tarkoittaa yhtä äänikanavaa.

Aloitustallenteeksi sopii lyhyt, selkeästi puhuttu 16 kHz:n, monoäänen ja 16-bittisen PCM:n WAV-tiedosto. Tämä on käytännöllinen testisyöte, ei tae yhteensopivuudesta tai tarkkuudesta. Esimerkit eivät erikseen muunna näytteenottotaajuutta. Python lukee PCM WAV -tiedostoja vakiomoduulilla `wave` -moduuli. JavaScript ja C# lukevat WAV-tiedoston RIFF-lohkot löytääkseen sen muodon ja äänidatan, myös silloin, kun mukana on ylimääräisiä lohkoja.

Voit tarkastella PCM WAV -tiedoston ominaisuuksia Pythonin vakiomoduulilla `wave` -moduuli. Korvaa tarvittaessa esimerkkipolku omalla tiedostollasi ja suorita repositorion juuresta:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Sama komento toimii PowerShellissä; säilytä kauttaviivat Python-merkkijonon sisällä. 16-bittisen näytteen leveys on kaksi tavua. Tämä tarkistus näyttää perustiedot, mutta ei takaa, että malli hyväksyy äänen tai litteroi sen tarkasti. Jos `wave` ei pysty avaamaan tallennettasi, vie se yhteensopivana PCM WAV -tiedostona ja yritä uudelleen.

---

## Harjoitus 2 – Esimerkin suorittaminen

Kukin esimerkki hyväksyy yhden tiedostopolun. Jos polkua ei anneta, se etsii kaikki `zava-*.wav` tiedostot sijainnista `samples/audio/`. Aloita lyhyellä tallenteella, jotta voit tarkistaa tuloksen ennen pidemmän kokeilemista.

### Python

Asenna vaatimukset valitsemaasi Python-ympäristöön ja suorita sitten esimerkki repositorion juuresta:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

PowerShellissä vastaavissa poluissa käytetään kenoviivoja:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Ohjelma lataa mallin, jos sitä ei ole välimuistissa, lataa sen käyttöön, tulostaa tunnistetun tekstin ja sulkee ääni-istuntonsa. Yli 30 sekunnin tiedostoista se luo väliaikaisia PCM WAV -osia ja yhdistää niiden litteroinnit. Se siivoaa väliaikaishakemiston osakontekstin päättyessä ja purkaa mallin sekä sulkee hallinnan `finally` -lohkon sisällä.

### JavaScript

Asenna riippuvuudet JavaScript-hakemistosta ja suorita sitten esimerkki repositorion juuresta:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

Käytä PowerShellissä samoja komentoja ja lisää `javascript\foundry-local-whisper.mjs` sekä `samples\audio\zava-customer-inquiry.wav` viimeiseen komentoon.

Esimerkki luo `AudioSession`-kohteen ja asettaa pyynnön kieleksi `"en"`sekä tulostaa `speechResult` kohteen tekstin. Se vapauttaa istunnon ja hallinnan sekä purkaa mallin kohdassa `finally`; se ei käynnistä verkkopalvelua.

### C#

Suorita olemassa oleva projekti repositorion juuresta. `whisper` valitsee tämän harjoituksen projektin komentoreitittimessä:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Vastaava PowerShell-polku on:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Esimerkki luo natiivin `AudioSession`-kohteen, asettaa kieleksi `"en"` arvon kautta `RequestOptions`ja ottaa suoratoiston käyttöön. Se kerää `SpeechSegmentItem` tekstin ennen litteroinnin tulostamista. Istunto vapautetaan ja malli puretaan onnistuneen käsittelyn jälkeen.

> **Vianmääritys:** Jos malli puuttuu luettelosta tai sitä ei voi ladata, tarkista laitteesi, suoritusaikasi, levytilasi ja Foundry Local -asennuksesi. Ensimmäisen mallin lataaminen voi kestää useita minuutteja.

---

## Harjoitus 3 – Koodin jäljittäminen

Seuraa nyt tallenteen matkaa mallin valinnasta litterointiin. Alla olevat katkelmat ovat otteita olemassa olevista esimerkeistä, eivät erillisiä ohjelmia; suorita harjoituksen 2 tiedostot, jotta niiden valmistelu- ja siivousvaiheet tulevat mukaan.

### Aloita mallista

Pythonissa alias on käyttäjäystävällinen nimi, jolla malli etsitään luettelosta:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Koko esimerkki tarkistaa, puuttuuko malli, lataa sen tarvittaessa ja ottaa sen käyttöön. Valmistelun jälkeen malli on ään istunnon käytettävissä.

### Lisää pyyntö

Python-esimerkki esittää tallenteen tai sen osan äänikohteena. Tässä katkelmassa käytetään valittua `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` määrittää litteroitavan tiedoston. Koko esimerkki luo ja sulkee pyynnön kontekstinhallinnassa, kuten seuraavaksi näytetään.

### Käsittele pyyntö

Istunto hallitsee litterointitoimintoa. Kohteen `audio_chunks()` kontekstinhallinta palauttaa lyhyen tiedoston alkuperäisen polun tai pidemmän tiedoston väliaikaisten osien polut; pyyntö- ja vastauskontekstinhallinnat vapauttavat resurssinsa käytön jälkeen:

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

Istunnon asetuksissa pyydetään englanninkielistä litterointia. Aputoiminto lukee WAV-kehykset käyttämällä `wave` ja siivoaa väliaikaishakemistonsa kontekstin päättyessä, myös poikkeustilanteessa. Esimerkin `transcription_text()` aputoiminto yhdistää tekstin lähteistä `SpeechResultItem` ja `TextItem` vastauksista sekä `TextItem` osista kohteen sisällä `MessageItem`. Se nostaa virheen, jos litterointitekstikohteita ei palauteta.

### Vertaa JavaScript-istuntoa

Myös JavaScript-esimerkki käyttää natiivia istuntoa. Tässä katkelmassa oletetaan, että `AudioSession`, `Request`ja `Item` on tuotu ja malli on jo ladattu käyttöön:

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

Osoittaa alkuperäiseen lyhyeen WAV-tiedostoon tai pidemmän tallenteen väliaikaiseen osaan. Koko esimerkki luo yhden istunnon ja käyttää sitä uudelleen kunkin tiedoston tai osan käsittelyyn. `audioPath` -kohde osoittaa alkuperäiseen lyhyeen WAV-tiedostoon tai pidemmän tallenteen väliaikaiseen osaan. Koko esimerkki luo yhden istunnon ja käyttää sitä uudelleen kunkin tiedoston tai osan käsittelyyn.

### Vertaa C# -istuntoa

C# -esimerkki käyttää myös natiivia istuntoa, mutta pyytää tulokset suoratoistona. Sen aputoiminto kerää kunkin segmentin litterointiin tulostamatta segmenttejä niiden saapuessa. Tässä katkelmassa oletetaan, että istunto on jo luotu ja suoratoisto otettu käyttöön:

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

Koko aputoiminto palauttaa `transcript.ToString()`. Vastauskohteiden, lopullisen vastauksen ja istunnon vapauttaminen vapauttaa niiden resurssit.

---

## Harjoitus 4 – Lyhyiden ja pitkien tallenteiden vertailu

Vertaa ensin lyhyttä litterointia generaattorin tekstiin. Kiinnitä erityistä huomiota tuotenimiin, numeroihin ja teknisiin termeihin. Mallin tuloste voi vaihdella, joten uskottava litterointi ei välttämättä ole oikea.

Windows x64 -testissä JavaScript SDK:n versiolla 2.5.0 lyhyestä tallenteesta saatiin tekstiä, mutta tuotenimet tunnistettiin väärin; äänen kestoa ei palautettu. Esimerkin tulostama kulunut aika on käsittelyaika, ei tallenteen kesto.

Kokeile sitten pidempää tallennetta ja merkitse muistiin, miten toteutukset eroavat:

| Polku | Repositoriossa käytetty pitkän äänen käsittelytapa |
|-------|---------------------------------------|
| Python | Käyttää `wave` PCM WAV -kehysten lukemiseen, kirjoittaa yli 30 sekunnin tiedostoista väliaikaisia osia ja yhdistää niiden litteroinnit. |
| JavaScript | Etsii PCM WAV -tiedostosta muoto- ja datalohkot, kirjoittaa yli 30 sekunnin tiedostoista väliaikaisia osia ja yhdistää niiden litteroinnit. |
| C# | Etsii PCM WAV -tiedostosta muoto- ja datalohkot ja käyttää tulosten yhdistämiseen väliaikaisia 30 sekunnin osia. |

> **Tärkeää:** Osien käyttö ei takaa täydellistä litterointia. Windows x64 -testissä Python- ja JavaScript `whisper-medium` -esimerkit pääsivät pitkän tallenteen loppuun, mutta jättivät siitä pois huomattavia kohtia. 15 sekunnin vertailussa saatiin talteen enemmän kyseisestä tallenteesta, mutta kahdesta muusta jäi puuttumaan enemmän sanoja. Tarkista koko litterointi lähdettä vasten, älä vain sen alkua ja loppua. Tulokset voivat vaihdella mallin ja laitteen mukaan.

JavaScriptin ja C:n# osittajat tukevat pakkaamattomia PCM WAV -tiedostoja, joiden näytteen leveys on 8, 16, 24 tai 32 bittiä; virheelliset tai tukemattomat muodot hylätään. Näiden repositoriossa olevien esimerkkien ei ole vahvistettu tukevan pakattua ääntä, MP3- tai M4A-tiedostoja. Kaikki kolme esimerkkiä siivoavat väliaikaiset osatiedostot käsittelyn jälkeen myös silloin, kun litterointi epäonnistuu. Käytä vain tallenteita, joiden käsittelyyn sinulla on lupa.

### Kokeile eräesimerkkejä

Kun lyhyt tiedosto toimii, suorita valitsemasi esimerkki **ilman tiedostoargumenttia** repositorion juuresta. Se etsii kaikki `zava-*.wav` tiedostot, myös pidemmän läpikäynnin, jos se on saatavilla:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

Käytä PowerShellissä komentoa `python python\foundry-local-whisper.py` tai `node javascript\foundry-local-whisper.mjs`; C# -komento on sama. Nämä komennot voivat kestää huomattavan kauan: suorita vain se polku, jota haluat kokeilla.

### Vertaa kuulemaasi

1. Valitse lyhyt näyte ja etsi sen `text` kohdasta `samples/audio/generate_samples.py`. Lue alkuperäinen teksti samalla, kun kuuntelet tallennetta.
2. Vertaa litterointia kyseiseen tekstiin. Huomaa yksi tuotenimi, numero tai tekninen termi, jonka malli tunnisti oikein, ja yksi, jonka se tunnisti väärin. Jos virheitä ei ole, kokeile toista tallennetta.
3. Jos olet määrittänyt käyttöön toisen kieliraidan, suorita **sama WAV-tiedosto** sen kanssa ja vertaa pois jääneitä kohtia ja sanamuotoja. Erot voivat johtua pyyntöreitistä tai malliversiosta; tämä on havainnointiharjoitus, ei vastaavuustesti.
4. Voit halutessasi litteroida `zava-full-project-walkthrough.wav` sen nimenomaisesti. Tarkkaile valitun kieliraidan osaviestejä ja vertaa sitten alkuosaa, oletettua rajakohtaa ja loppua alkuperäiseen. Keskeytä ja selvitä ongelma, jos käsittely epäonnistuu; onnistunut tuloste ei todista, että kaikki sisältö on mukana.

> **Vinkki:** Osio on tallenteen lyhyt jakso. Kaikki kolme esimerkkiä jakavat pitkän äänen kiinteissä 30 sekunnin rajoissa, eivät lauserajoissa, joten sanoja tai asiayhteyttä voi jäädä pois tai muuttua katkaisukohdan lähellä.

### Pohdittavaa

1. Mitkä sanat malli kuuli väärin, ja miten voisit tarkistaa ne?
2. Mitä tietoa voi kadota, kun lause osuu osion rajakohtaan?
3. Miksi litterointi voi vaatia ihmisen tarkistuksen ennen jakamista?

---

## Harjoitus 5 – Kokeile ja selvitä ongelmia

Kokeile tehdä syötteeseen pieni muutos ja tarkkaile tulosta. Hiljainen huone, selkeä puhe ja lyhyt tallenne helpottavat sen arviointia, toimiiko käsittelyketju.

1. **Tallenna lyhyt lause:** Tallenna PCM WAV tavallisella tallennustyökalullasi, tarkista sen ominaisuudet kuten harjoituksessa 1 ja anna sen polku yhdelle esimerkeistä. Vertaa litterointia lausumaasi lauseeseen.
2. **Vaihda aihetta:** Kokeile toista Zava-esimerkkiä tai omaa luvallista tallennettasi. Tarkista, tunnistetaanko nimet ja numerot luotettavasti.
3. **Käytä tekstiä keskustelutehtävässä:** Kun olet tarkistanut litteroinnin virheiden varalta, liitä siitä lyhyt osuus osan 3 keskusteluesimerkkiin ja pyydä yhteenvetoa. Vertaa yhteenvetoa litterointiin; se voi sisältää lisää virheitä.

Jos tulos ei vastaa odotuksiasi, käytä oiretta seuraavan vaiheen rajaamiseen:

| Oire | Tarkistettavaa |
|---------|---------------|
| Tiedostoa ei löydy tai esimerkkejä ei ole | Suorita komento repositorion juuresta, tarkista polku ja tiedostopääte tai luo esimerkkien WAV-tiedostot harjoituksessa 1. |
| Mallin lataaminen tai käyttöönotto epäonnistuu | Tarkista yhteys ensimmäistä latausta varten, käytettävissä oleva levytila, ajonaikaisen ympäristön versio ja laitteen tuki. C# -tuloste ilmoittaa myös suorituspalveluntarjoajan määrityksen tilan. |
| WAV-tiedostoa ei voi lukea tai jakaa osiin | Tarkista tiedoston muoto ja kesto; vie se pakkaamattomana PCM WAV -tiedostona ja yritä uudelleen. |
| Litterointi on tyhjä tai epätarkka | Kokeile lyhyttä ja selkeää englanninkielistä tallennetta, tarkista kieliasetus ja vertaa tulosta alkuperäiseen. Python ilmoittaa virheestä, jos vastauksessa ei ole litterointitekstikohteita. |
| Pitkä tuloste vaikuttaa keskeneräiseltä | Vertaa koko litterointia lähteeseen. Kokeile lyhyempiä tallenteita tai käsin valmisteltuja lyhyempiä osia ja tarkista myös niiden tulokset; lyhyempien osien täydellisyys ei ole taattua. |

---

## Tärkeimmät opit

Olet siirtynyt tekstikehotteesta äänisyötteeseen ja pitänyt päättelyn paikallisena. Luettelo auttaa edelleen mallin löytämisessä ja lataamisessa, mutta litteroinnissa käytetään ääntä varten tarkoitettuja ohjelmointirajapintoja.

Repositorion esimerkit käyttävät erilaisia äänipyyntöreittejä ja pitkien tiedostojen käsittelytapoja. Vertaa niiden tuloksia sen sijaan, että olettaisit tarkkuuden tai kattavuuden olevan sama.

| Käsite | Muistettavaa |
|---------|------------------|
| Mallin valmistelu | Valitse malli, lataa se tarvittaessa ja ota se käyttöön `whisper-medium`. |
| Kieli | Kaikki kolme esimerkkiä pyytävät englantia. Tarkista tuloste aina. |
| Äänen käsittely | Kaikki kolme jakavat pitkät PCM WAV -tiedostot osiin; Python käyttää `wave`, kun taas JavaScript ja C# etsivät RIFF-muodon ja dataosiot. |
| Varmennus | Pitkän äänen käsittelyn vastaavuutta ja litteroinnin tarkkuutta ei ole varmistettu. |

---

## Resurssit

- [Microsoft Learn: Äänitiedostojen litterointi Foundry Localilla](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrointi päättely-SDK:ihin](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Localin Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Seuraava vaihe

Jatka kohtaan [Osa 10: Mukautettujen tai Hugging Face -mallien käyttö](part10-custom-models.md) ja tutustu siihen, miten voit tuoda toisen mallin Foundry Local -ympäristöön.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->