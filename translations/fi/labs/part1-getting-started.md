# Osa 1: Aloitus Foundry Localin käyttöön

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Mikä Foundry Local on?

[Foundry Local](https://foundrylocal.ai) avulla voit suorittaa tekoälymalleja **suoraan tietokoneellasi**, ilman Azure-tilausta. Alkumallien ja suorituspalveluntarjoajien lataamiseen tarvitaan internetyhteys; asennuksen jälkeen päättely suoritetaan paikallisesti. Se:

- **Lataa ja suorittaa malleja paikallisesti** laitteiston automaattisella optimoinnilla (GPU:lla, CPU:lla tai NPU:lla)
- **Tarjoaa OpenAI-yhteensopivan API-rajapinnan** joten voit käyttää tuttuja SDK:ita ja työkaluja
- **Ei vaadi Azure-tilausta** tai rekisteröitymistä – asenna vain ja ala rakentaa

Ajattele sitä omana yksityisenä tekoälynäsi, joka toimii kokonaan omalla tietokoneellasi.

## Oppimistavoitteet

Tämän harjoituksen lopuksi osaat:

- Asentaa Foundry Local CLI:n käyttöjärjestelmääsi
- Ymmärtää, mitä mallialiakset ovat ja miten ne toimivat
- Ladata ja suorittaa ensimmäisen paikallisen tekoälymallisi
- Lähettää komentoriviltä chat-viestin paikalliselle mallille
- Ymmärtää paikallisten ja pilvipalvelussa isännöityjen tekoälymallien eron

---

## Edellytykset

### Järjestelmävaatimukset

| Vaatimus | Vähimmäisvaatimus | Suositus |
|-------------|---------|-------------|
| **RAM-muisti** | Vaihtelee mallin mukaan | Työpajan esimerkkejä varten vähintään 8 Gt |
| **Levytila** | Vaihtelee mallin ja suorituspalveluntarjoajan mukaan | Työpajan latauksia varten 10 Gt vapaata tilaa |
| **CPU / GPU / NPU** | Tuettu laite ja suorituspalveluntarjoaja | Tarkista [laitteisto-ohjeet](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) laitteellesi |
| **Käyttöjärjestelmä** | Windows, macOS Apple Silicon -laitteilla tai tuettu Linux | Katso [alustatiedot](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Huomautus:** Alias valitsee laitteistollesi sopivan käytettävissä olevan vaihtoehdon. Käytettävissä olevat CPU-, GPU- ja NPU-palveluntarjoajat riippuvat laitteestasi, ajureistasi ja mallista.

### Asenna Foundry Local CLI

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Katso [Foundry Local -julkaisut](https://github.com/microsoft/Foundry-Local/releases) saatavilla olevat Linux-paketit ja alustavaatimukset.

Varmista asennus:
```bash
foundry --version
```

---

## Harjoitukset

### Harjoitus 1: Tutustu saatavilla oleviin malleihin

Foundry Local sisältää luettelon valmiiksi optimoiduista avoimen lähdekoodin malleista. Näytä luettelo:

```bash
foundry model list
```

Luettelossa on chat-malleja, kuten `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` ja `qwen3-0.6b`, sekä puhemalleja, kuten `whisper-base` ja `whisper-large-v3-turbo`. Saatavuus, latauskoko ja tuetut ominaisuudet vaihtelevat malliversion mukaan. Käytä komentoja `foundry model info <alias>` ja `foundry model list --variants` tarkistaaksesi ajantasaisen luettelon.

> **Mikä on mallialias?** Alias, kuten `phi-3.5-mini` on lyhyt mallinimi. Foundry Local valitsee laitteistollesi sopivan käytettävissä olevan vaihtoehdon; määritä variantin tunnus, jos tarvitset tietylle laitteelle tarkoitetun vaihtoehdon.

### Harjoitus 2: Suorita ensimmäinen mallisi

Lataa malli ja aloita interaktiivinen keskustelu:

```bash
foundry run phi-3.5-mini
```

Kun suoritat tämän ensimmäistä kertaa, Foundry Local:
1. Tunnistaa laitteistosi
2. Lataa optimaalisen malliversion (tähän voi kulua muutama minuutti)
3. Lataa mallin muistiin
4. Käynnistää interaktiivisen keskusteluistunnon

Kokeile esittää sille kysymyksiä:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Kirjoita `exit` tai poistu painamalla `Ctrl+C` .

### Harjoitus 3: Lataa malli etukäteen

Jos haluat ladata mallin aloittamatta keskustelua:

```bash
foundry model download phi-3.5-mini
```

Tarkista, mitkä mallit on jo ladattu tietokoneellesi:

```bash
foundry cache list
```

### Harjoitus 4: Ymmärrä arkkitehtuuri

SDK voi suorittaa päättelyn sovelluksessasi tai tarjota valinnaisen **paikallisen HTTP-palvelun** OpenAI-yhteensopivalla REST-rajapinnalla. Tässä työpajassa palveluun perustuvissa esimerkeissä:

1. Käynnistä paikallinen palvelu, kun asiakasohjelmasi tarvitsee HTTP-yhteyden.
2. Selvitä sen päätepiste sen sijaan, että olettaisit portin. Käytä `foundry server status` CLI-palvelua varten tai SDK:n hallinnoiman palvelun päätepistetietoja.
3. Lähetä pyyntöjä päätepisteeseen yhteensopivan asiakaskirjaston avulla.

![Foundry Localin arkkitehtuuri](../../../translated_images/fi/part1-architecture.f6887b84d23f9e1d.webp)

> **Tärkeää:** Paikallinen palvelu voi käyttää dynaamista tai määritettyä porttia. Tarkista sen nykyinen päätepiste ennen pyyntöjen lähettämistä; älä oleta esimerkin portin vastaavan tietokonettasi.

---

## Keskeiset opit

| Käsite | Mitä opit |
|---------|------------------|
| Laitteessa toimiva tekoäly | Päättely suoritetaan laitteellasi; mallin ja palveluntarjoajan lataaminen edellyttää aluksi internetyhteyttä |
| Mallialiakset | Aliakset, kuten `phi-3.5-mini` valitsevat automaattisesti laitteistollesi sopivimman vaihtoehdon |
| Palvelun portit | Tarkista palvelun päätepiste sen sijaan, että olettaisit portin |
| CLI ja SDK | Käytä CLI:tä (`foundry run`) tai SDK:ta; SDK:n HTTP-palvelu on valinnainen |

---

## Seuraavat vaiheet

Jatka osaan [Osa 2: Foundry Local SDK:n syväsukellus](part2-foundry-local-sdk.md) oppimaan hallitsemaan ohjelmallisesti malleja, palveluita ja välimuistia SDK-rajapinnan avulla.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->