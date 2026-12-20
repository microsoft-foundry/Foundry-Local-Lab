![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 3: Foundry Local SDK:n käyttö OpenAI:n kanssa

> **Tavoite:** Yhdistä paikalliseen malliin ja tarkastele virtaavaa vastausta.

## Yleiskatsaus

Osassa 2 opit, miten Foundry Local SDK valmistelee mallin. Tässä harjoituksessa esität sille kysymyksen natiivin istunnon tai OpenAI-yhteensopivan asiakkaan kautta.

SDK hallitsee **hallintatasoa**: eli mallin etsimistä, lataamista ja lataamista käyttöön. Tietotasolla **tietotaso**, OpenAI-asiakas voi lähettää keskustelupyynnön valinnaiseen paikalliseen verkkopalveluun, kun taas natiivi istunto toimii prosessin sisällä. Valitse Python, JavaScript tai C#.

![SDK:n arkkitehtuuri](../../../translated_images/fi/part3-sdk-architecture.9925e51f20a277e5.webp)

## Oppimistavoitteet

Tämän harjoituksen päätteeksi osaat:

- Valmistella mallin Foundry Local SDK:lla.
- Kuvailla valinnaista verkkopalvelua ja sen paikallista URL-osoitetta.
- Lähettää keskustelun täydennyspyynnön natiivin istunnon tai OpenAI SDK -asiakasohjelman avulla.
- Selittää, miten virtaava vastaus eroaa täydellisen vastauksen vastaanottamisesta.
- Vertailla prosessin sisäistä natiivia keskustelua OpenAI-yhteensopivaan HTTP-käyttöön.

---

## Edellytykset

Suorita [osa 1](part1-getting-started.md) ja [osa 2](part2-foundry-local-sdk.md). Asenna valitsemaasi kehityspolkua varten Python 3.11–3.14, Node.js 22 tai uudempi tai .NET 10 SDK. Python-versioalue kattaa myös työpajan vaatimuksissa olevan Agent Framework -riippuvuuden.

C# -projekti kohdistuu .NET 10:een. Katso [.NETin elinkaari](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Tarvitset Internet-yhteyden ensimmäisiä paketti- ja mallilatauksia varten. Mallien saatavuus ja laitteistotuki vaihtelevat; käytä `foundry model list` nähdäksesi laitteellesi saatavilla olevat aliakset.

---

## Harjoitukset

### Harjoitus 1: Ympäristön määrittäminen

Käytä valitsemaasi esimerkkiä vastaavaa riippuvuusluetteloa. Näin asennettu rajapinta ja esimerkki pysyvät yhteensopivina sen sijaan, että SDK:n eri sukupolvia sekoitettaisiin.

<details>
<summary><b>🐍 Python</b></summary>

Luo ja aktivoi virtuaaliympäristö repositorion juuresta käsin:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS- tai Linux-järjestelmässä:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Nykyinen Foundry-paketti on `foundry-local-sdk`, ja se tuodaan nimellä `foundry_local_sdk`; `openai` tarjoaa asiakkaan. Vanha `foundry_local` tuonti ja `FoundryLocalManager(alias)` bootstrap ovat vanhoja rajapintoja. Katso [siirto-opas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Projekti asentaa `foundry-local-sdk` ja `openai`. Sen `package.json` määrittää SDK-version: tarkista se ennen kuin käytät toisesta julkaisusta peräisin olevaa esimerkkiä.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Projekti käyttää Foundry Local- ja OpenAI NuGet -paketteja. Käytä uudessa projektissa [nykyistä SDK-projektin määritystä](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ja sen alustakohtaisia ohjeita suorituspalvelun valintaan. Vanhat projektitiedostot, joissa viitataan `0.9.x` WinML-pakettiin, ovat vanhentuneita; älä yhdistä niiden asetuksia nykyisiin SDK-ohjeisiin siirtämättä ensin projektia.

</details>

### Harjoitus 2: Virtaavan keskustelun täydennyksen suorittaminen

Avaa valitsemasi kehityspolun täydellinen esimerkki ja käy nämä vaiheet läpi ennen sen suorittamista:

1. **Alusta hallintaohjelma** ja hae malli aliaksen perusteella sen luettelosta.
2. **Lataa malli ja ota se käyttöön** niin, että se on valmis päättelyyn.
3. **Valitse pyynnön käsittelytapa:** Python ja C# käyttävät paikallista verkkopalvelua ja OpenAI-asiakasohjelmaa. JavaScript luo natiivin `ChatSession`, joten se ei käynnistä verkkopalvelua.
4. **Lähetä keskustelun täydennyspyyntö** käyttöön otettua mallia käyttäen. Tulosta jokainen tekstiosa sen saapuessa ja siivoa lopuksi resurssit.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Lue [`foundry-local.py`](../../../python/foundry-local.py)ja suorita sitten tiedosto `python` hakemistosta:

```bash
python foundry-local.py
```

Etsi kohdat `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, ja `model.download()` / `model.load()`. Sen jälkeen, kun `manager.start_web_service()`, esimerkki muodostaa OpenAI-perus-URL-osoitteen kohteesta `manager.urls[0]`. API-avain on paikkamerkki tätä paikallista päätepistettä varten.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Lue [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)ja suorita sitten tiedosto `javascript` hakemistosta:

```bash
node foundry-local.mjs
```

Hallintaohjelma on kohteen `FoundryLocalManager.create()`palautusarvo. Esimerkki hakee ja ottaa mallin käyttöön kohteen `manager.catalog`kautta ja luo sitten `ChatSession` ja `Request`. Sen `for await` silmukka tulostaa kohteesta `processStreamingRequest()`saapuvat tekstialkiot. Istunto, malli ja hallintaohjelma siivotaan kohdassa `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Lue [`BasicChat.cs`](../../../csharp/BasicChat.cs). Repositorion reititin suorittaa tämän esimerkin `csharp` hakemistosta:

```bash
dotnet run chat
```

Käy läpi kohdan `CreateAsync`, luettelosta haun, lataamisen ja käyttöönoton sekä OpenAI `ChatClient` -kutsun. Katso toinen ajantasainen esimerkki [virallisesta C# -verkkopalveluesimerkistä](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Sinun pitäisi nähdä vastaus kysymykseen kultaisesta leikkauksesta. Tarkka sanamuoto vaihtelee. Ensimmäisellä käyttökerralla mallin tai suorituspalvelujen lataaminen voi kestää; jos alias ei ole saatavilla, valitse luettelosta jokin toinen keskustelumalli.

> **Vianmääritys:** Jos OpenAI-asiakas ei saa yhteyttä, tarkista, että verkkopalvelu käynnistyi ennen URL-osoitteen lukemista ja että asiakas käyttää kyseistä URL-osoitetta sekä `/v1`. Älä käytä arvattua porttia. Vertaa nykyisiä määritys- ja suorituspalvelun rekisteröintiohjeita [virallisiin integrointiesimerkkeihin](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Jos Windowsissa uudelleenohjattu Python-tuloste aiheuttaa poikkeuksen `UnicodeEncodeError`, määritä `$env:PYTHONIOENCODING = "utf-8"` PowerShellissä ennen esimerkin suorittamista. Mallien vastaukset voivat sisältää merkkejä, joita päätteen oletusmerkistö ei kata.

### Harjoitus 3: Kokeile kehotteita

Kun esimerkki toimii, muuta yhtä asiaa kerrallaan ja vertaile tuloksia:

1. Muuta käyttäjän kysymystä. Mitä tietoja malli tarvitsee vastatakseen siihen?
2. Lisää järjestelmäviesti, joka määrittää avustajan roolin, ja säilytä sitten sama käyttäjän kysymys.
3. Kokeile täydennystä ilman virtausta: asiakas palauttaa koko vastauksen sen sijaan, että tulostaisi saapuvat tekstiosat. Seuraa kielen [integrointiopasta](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) ja käytössä olevan SDK:n ohjeita.
4. Vaihda alias toiseen saatavilla olevaan keskustelumalliin. Vertaa vastausaikaa ja laatua, älä pelkästään latauksen kokoa.

Alias on lyhyt nimi, jota käytetään mallin hakuun luettelosta; `model.id` tunnistaa valitun muunnelman. HTTP-asiakkaat käyttävät tätä tunnusta pyynnöissään, kun taas JavaScriptin natiivi istunto luodaan mallin oliosta.

### Harjoitus 4: Kokeile natiivia keskustelua

Yllä olevat Python- ja C# -esimerkit käyttävät paikallista HTTP-päätepistettä. JavaScript-esimerkki käyttää natiivia keskustelua, joka toimii prosessin sisällä eikä edellytä kyseisen päätepisteen käynnistämistä. Tämä on hyödyllistä, kun sovelluksesi ei tarvitse ulkoista HTTP-asiakasohjelmaa.

SDK-sukupolvet tarjoavat erilaiset rajapinnat. JavaScript-paketti 2.5.0 tukee `ChatSession`-toimintoa; sen vanhempi suora `ChatClient` on vanhentunut. Opas [natiiviin keskusteluun](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) esittelee natiivit istunnot. Käytä valitsemaasi rajapintaa vastaavaa täydellistä esimerkkiä ja riippuvuusversioita.

---

## Keskeiset opit

| Käsite | Mitä opit |
|---------|------------------|
| Hallintataso | Foundry Local valmistelee ja hallitsee mallia. |
| Tietotaso | Päättelyasiakas lähettää kehotteen ja vastaanottaa vastauksen. |
| Dynaaminen päätepiste | Lue palvelun URL-osoite käynnistyksen jälkeen ja käytä sitä kohteen `/v1`. |
| Virtaava vastaus | Vastaus saapuu osissa yhden kokonaisen viestin sijaan. |
| Yhteensopivuus | Foundry Local tukee OpenAI-yhteensopivia rajapintoja; yksittäiset ominaisuudet ja mallit voivat vaihdella. |
| Natiivi keskustelu | Prosessin sisäinen päättely on vaihtoehto paikalliselle HTTP-asiakasohjelmalle. |

## Resurssit

- [SDK:n ajantasainen viiteopas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK:n siirto-opas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI-yhteensopiva päättelyintegraatio](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Natiivit keskustelun täydennykset](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Seuraavat vaiheet

Jatka [osaan 4: RAG-sovelluksen rakentaminen](part4-rag-fundamentals.md) oppimaan, miten paikallisen mallin vastaukset ankkuroidaan omiin asiakirjoihisi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->