# Tunnetut ongelmat — Foundry Local -työpaja

Ongelmia, joita kohdattiin tämän työpajan rakentamisen ja testaamisen aikana laitteella **Snapdragon X Elite (ARM64)** Windows-käyttöjärjestelmässä, käyttäen Foundry Local SDK:n versiota v0.9.0, CLI:n versiota v0.8.117 ja .NET SDK:n versiota 10.0.

> **Viimeisin laitteistolla tehty validointi:** 2026-03-11. Nämä raportit kuvaavat alla lueteltuja versioita, eivät välttämättä nykyistä SDK:ta. Niitä ei ole vielä validoitu uudelleen Snapdragon-laitteistolla SDK-migraation jälkeen. Nykyisissä JavaScript-esimerkeissä käytetään SDK:n versiota 2.5.0.

Suorita Windowsissa `.\validate-npu-workaround.ps1` repositorion juuresta rakentaaksesi ja testataksesi C# -esimerkkejä. Esimerkit saattavat ladata malleja. Skripti kirjaa NPU:hun liittyvät loki-ilmaisimet, mutta ne eivät yksin todista, millä laitteistolla päättely suoritettiin.

---

## 1. Snapdragon X Elite -suoritinta ei tunnisteta ONNX Runtime -ympäristössä

**Tila:** Historiallinen upstream-raportti [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) suljettiin; nykyistä toimintaa ei ole validoitu uudelleen
**Vakavuus:** Varoitus (ei estävä)
**Komponentti:** ONNX Runtime / cpuinfo
**Historiallinen toistotapa:** Jokainen Foundry Local -palvelun käynnistys testatulla Snapdragon X Elite -laitteella

Aiemmalla SDK:lla jokainen Foundry Local -palvelun käynnistys tuotti kaksi varoitusta:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Historiallinen vaikutus:** Päättely toimi varoituksista huolimatta. Nykyistä SDK:n ja laitteen yhdistelmää ei ole tarkistettu.

**Odotettu toiminta:** Snapdragon X Elite pitäisi tunnistaa tuetuksi ARM64-suorittimeksi ilman virhetason viestejä.

---

## 2. SingleAgentin NullReferenceException ensimmäisellä käyttökerralla

**Tila:** Historiallinen upstream-raportti [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) suljettiin; nykyistä toimintaa ei ole validoitu uudelleen
**Vakavuus:** Kriittinen (kaatuminen)
**Komponentti:** Foundry Local C# SDK + Microsoft Agent Framework
**Historiallinen toistotapa:** Alla luetelluilla versioilla `dotnet run agent` kaatui heti mallin lataamisen jälkeen.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Taustatiedot:** Historiallisessa versiossa rivillä 37 kutsuttiin `model.IsCachedAsync(default)`. Kaatuminen tapahtui ensimmäisellä käyttökerralla palvelun pysäyttämisen jälkeen. Seuraavat suorituskerrat samalla koodilla onnistuivat. Esimerkki ja CLI-komennot ovat sittemmin muuttuneet; nykyinen versio on yhä validoitava laitteistolla.

**Vaikutus:** Satunnainen — viittaa kilpailutilanteeseen SDK:n palvelun alustuksessa tai luettelokyselyssä. Kutsu `GetModelAsync()` saattaa palautua ennen kuin palvelu on täysin valmis.

**Odotettu toiminta:** `GetModelAsync()` pitäisi joko odottaa, kunnes palvelu on valmis, tai palauttaa selkeä virheilmoitus, jos palvelun alustus ei ole valmis.

---

## 3. C# SDK edellyttää RuntimeIdentifierin määrittämistä eksplisiittisesti

**Tila:** Historiallinen upstream-raportti [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) suljettiin. Windows x64:ssä SDK:ta 2.5.0 käyttävä esimerkkikopio rakentui ja suoritti keskustelun välimuistissa olevalla mallilla ilman eksplisiittistä RID-arvoa. ARM64- ja macOS-ympäristöjä ei ole vielä varmennettu.
**Vakavuus:** Dokumentaation puute
**Komponentti:** `Microsoft.AI.Foundry.Local` NuGet-paketti
**Historiallinen toistotapa:** Luo .NET 8+ -projekti ilman `<RuntimeIdentifier>` -arvoa `.csproj`

Käännös epäonnistuu seuraavalla virheellä:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Historiallinen tausta:** Aiempi SDK sisälsi natiivibinaarit ja edellytti alustakohtaisten resurssien ratkaisemista. Yllä oleva Windows x64 -tarkistus ei osoita, tarvitaanko samaa kiertotapaa muilla alustoilla tai muilla SDK-versioilla.

Tämä on dokumentoitu MS Learnissä ([Natiivien chat-täydennysten käyttäminen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), jossa suoritusohjeissa näytetään:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Käyttäjien on kuitenkin muistettava `-r` -lippu joka kerta, mikä on helppo unohtaa.

**Kiertotapa:** Lisää tiedostoosi automaattisesti tunnistava vararatkaisu `.csproj` jotta `dotnet run` toimii ilman lippuja:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` on sisäänrakennettu MSBuild-ominaisuus, joka ratkaisee automaattisesti isäntäkoneen RID-arvon. SDK:n omissa testiprojekteissa käytetään jo tätä mallia. Eksplisiittisesti annetut `-r` liput huomioidaan edelleen.

> **Huomautus:** Työpaja `.csproj` sisältää tämän vararatkaisun, joten `dotnet run` toimii heti kaikilla alustoilla.

**Odotettu toiminta:** MS Learnin dokumentaation `.csproj` mallin pitäisi sisältää tämä automaattisen tunnistuksen malli, jotta käyttäjien ei tarvitse muistaa `-r` lippua.

---

## 4. JavaScript Whisper — äänitranskriptio palauttaa tyhjän tuloksen/binaarituloste

**Tila:** Historiallinen tyhjä/binaarituloste ei toistunut Windows x64:ssä JavaScript SDK:lla 1.2.4 ja välimuistissa olevalla `whisper-tiny`-tiedostolla; toinen lyhyt WAV-tiedosto tuotti tekstiä joillakin tunnistusvirheillä ja ilmoitti 23,4 sekunnin tallenteen kestoksi nolla. Myös SDK 2.5.0:n lyhyen tiedoston `AudioSession` tarkistus palautti tekstiä, mutta tunnisti tuotenimiä väärin eikä ilmoittanut kestoa. Alkuperäistä historiallista tiedostoa ei ole varmennettu.
**Vakavuus:** Vakava
**Komponentti:** JavaScript Whisper -toteutus (`foundry-local-whisper.mjs`) / `AudioSession`
**Historiallinen toistotapa:** JavaScript SDK:n versiolla v0.9.x `node foundry-local-whisper.mjs` palautti tyhjää tai binaaritulostetta tekstimuotoisen transkription sijaan.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Alun perin vain viides äänitiedosto palautti tyhjän tuloksen; versiosta v0.9.x alkaen kaikki viisi tiedostoa palauttivat yhden tavun (`\ufffd`) transkriboidun tekstin sijaan. Myöhemmässä x64-tarkistuksessa `zava-customer-inquiry.wav` tuotti ei-tyhjän transkription ilman korvausmerkkejä, vaikka tuotenimet tunnistettiin väärin. Historiallinen `zava-product-description.wav` ei sisälly nykyisiin testiaineistoihin.

**Odotettu toiminta:** `AudioSession` pitäisi palauttaa käyttökelpoinen tekstimuotoinen transkriptio. Vertaa nimiä ja muita tietoja tallenteeseen; tarkkuus voi vaihdella mallien ja ääniraitojen mukaan.

---

## 5. Historiallinen C# SDK:n 0.9.0:n kohdekehys

**Tila:** SDK:n versiota 0.9.0 koskeva historiallinen havainto; siihen liittyvä upstream-raportti [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) suljettiin
**Vakavuus:** Dokumentaation puute
**Komponentti:** `Microsoft.AI.Foundry.Local` NuGet-paketti v0.9.0
**Asennuskomento:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet-paketti sisältää vain yhden kohdekehyksen:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Mukana ei ole `net9.0` eikä `net10.0` -kohdekehystä. Sen sijaan oheispaketti `Microsoft.Agents.AI.OpenAI` (versio v1.0.0-rc3) sisältää `net8.0`, `net9.0`, `net10.0`, `net472`, ja `netstandard2.0`.

### Yhteensopivuuden testaus

| Kohdekehys | Käännös | Suoritus | Huomautukset |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Virallisesti tuettu |
| net9.0 | ✅ | ✅ | Kääntyy eteenpäinyhteensopivuuden ansiosta — käytössä työpajan esimerkeissä |
| net10.0 | ✅ | ✅ | Kääntyy ja toimii eteenpäinyhteensopivuuden ansiosta .NET 10.0.3 -suorituksen kanssa |

net8.0-kokoonpano latautuu uudemmissa suoritusympäristöissä .NETin eteenpäinyhteensopivuusmekanismin ansiosta, joten käännös onnistuu. SDK-tiimi ei kuitenkaan ole dokumentoinut eikä testannut tätä.

Asennettu SDK 2.5.0 -paketti sisältää `net8.0`, `net9.0` - ja `netstandard2.0` -kokoonpanot. Työpajan kohteena on .NET 10; kaikki kolme projektia kääntyivät Windows x64:ssä, mutta nykyistä toimintaa aiemmalla ARM64-laitteella ei ole validoitu uudelleen. Taulukossa esitetään vain aiemmat testit.

---

## Ympäristön tiedot

| Komponentti | Versio |
|-----------|---------|
| Käyttöjärjestelmä | Windows 11 ARM64 |
| Laitteisto | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->