![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 6: Moniagenttityönkulut

> **Tavoite:** Yhdistä erikoistuneet agentit paikalliseksi, peräkkäin suoritettavaksi työnkuluksi ja ymmärrä, miten tieto siirtyy niiden välillä.

## Miksi moniagenttinen työnkulku?

Osassa 5 annoit yhdelle agentille roolin. Moniagenttinen työnkulku jakaa laajemman tehtävän pienempiin rooleihin: esimerkiksi yksi agentti laatii muistiinpanot, toinen kirjoittaa luonnoksen ja kolmas tarkistaa sen.

Tämä erottelu helpottaa kunkin vaiheen tarkastelua, mutta se ei tee tuloksista automaattisesti paikkansapitäviä. Kukin agentti voi toistaa virheitä tai tuoda niitä mukanaan, joten tarkista tärkeät väitteet luotettavista lähteistä.

![Moniagenttinen työnkulku](../../../translated_images/fi/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Malli | Kuvaus |
|---------|-------------|
| Peräkkäinen | Yhden vaiheen tulosteesta tulee seuraavan vaiheen syöte. |
| Palautesilmukka | Arvioijan palaute käynnistää tarkistuksen, jota rajoittaa pysäytysehto. |
| Jaettu malli | Agentit käyttävät samaa paikallista mallia tai päätepistettä mutta eri ohjeita. Tämä ei automaattisesti jaa niiden keskusteluhistoriaa. |
| Rakenteinen siirto | Vahvistettu rakenne, kuten JSON-objekti, voi helpottaa tulosteiden käsittelyä. |

---

## Harjoitukset

### Harjoitus 1 – Suorita moniagenttiputki

Esimerkeissä käytetään tutkija → kirjoittaja → toimittaja -järjestystä. Valitse kieli ja suorita koko esimerkki tietovaraston juuresta. Mallien ja suorituspalveluntarjoajan lataaminen voi kestää ensimmäisellä kerralla.

<details>
<summary><strong>🐍 Python</strong></summary>

Määritä työpajan ympäristö Python-versioilla 3.11–3.14:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

macOS:ssa tai Linuxissa:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Lue [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Se luo kolme Agent Framework `Agent` -oliota, jotka käyttävät yhtä `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Lue [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Se käyttää kolmea esimerkissä käsin kirjoitettua `ChatAgent`-oliota, ei Microsoft Agent Frameworkia. Oliot käyttävät yhdessä OpenAI-asiakasohjelmaa, joka osoittaa paikalliseen palveluun; tämä moniagenttikääre ei säilytä keskusteluhistoriaa.

Käytä Node.js-versiota 22 tai uudempaa, kuten työpajan `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Lue [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Se käyttää `AsAIAgent()` -kirjastoa luodakseen kolme Agent Framework -agenttia yhdestä paikallisesta OpenAI-keskusteluasiakasohjelmasta. Projekti on kohdistettu .NET 10:een.

</details>

**Odotettu tulos:** Ohjelma tulostaa tutkimusmuistiinpanot, luonnoksen ja toimituksellisen arvion. Python-esimerkissä käytetään `phi-4-mini`; JavaScript- ja C# -esimerkeissä käytetään `phi-3.5-mini`. Tuloste ja mallien saatavuus vaihtelevat. Valitse tarvittaessa jokin muu käytettävissä oleva keskustelualias.

### Harjoitus 2 – Jäljitä tiedonsiirrot

Etsi esimerkistäsi nämä kolme kutsua ja seuraa tiedonkulkua:

1. -agentti **Tutkija** saa aiheen ja tuottaa muistiinpanot.
2. -agentti **Kirjoittaja** saa muistiinpanot ja laatii artikkelin luonnoksen.
3. -agentti **Toimittaja** saa sekä muistiinpanot että luonnoksen ja tuottaa arvion.

Pythonissa ja JavaScriptissä tiedonsiirroissa käytetään edellisen tuloksen `.text`; C# interpoloi palautetut vastausoliot seuraavaan kehotteeseen. Koodi kutsuu kutakin agenttia nimenomaisesti järjestyksessä. Vaikka Python- ja C# käyttävät Agent Frameworkin **agentteja**, , mikään näistä kolmesta esimerkistä ei muodosta Agent Framework -työnkulkua: järjestys määritellään käsin sovelluskoodissa.

**Odotettu tulos:** Pystyt tunnistamaan tarkasti, minkä tekstin kukin agentti saa. Näissä esimerkeissä tutkijalla ei ole verkkohakutyökalua: sen ”tutkimus” tuotetaan mallin olemassa olevasta tietämyksestä, eikä kyse ole vahvistetusta näytöstä. Toimittaja voi verrata luonnosta muistiinpanoihin, mutta se ei voi itsenäisesti varmistaa, pitävätkö muistiinpanot paikkansa.

> **Vinkki:** Arvio `ACCEPT` tai `REVISE` on tässä vain tuotettua tekstiä. Esimerkit tulostavat sen, mutta eivät jäsennä sitä, yritä uudelleen tai valvo julkaisusääntöjen noudattamista.

### Harjoitus 3 – Lisää neljäs agentti

Laajenna valitsemaasi esimerkkiä kopiolla lisäämällä otsikoiden kirjoittaja toimittajan kutsun jälkeen. Ohjeista sitä ehdottamaan kolmea erilaista otsikkoa ja anna sille luonnos. Käytä samaa luontitapaa kuin olemassa olevissa agenteissa: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`tai C# `chatClient.AsAIAgent(...)`.

Lisää vastaava esimerkki sen jälkeen, kun toimittajan arvio on tulostettu, mutta ennen siivousta. Nämä katkelmat käyttävät esimerkeissä jo luotuja muuttujia; ne eivät ole itsenäisiä ohjelmia.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Sijoita katkelma olemassa olevan `try` lohkon sisään, jotta asiakasohjelma pysyy avoinna.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Odotettu tulos:** Uusi vaihe tulostaa luonnoksen pohjalta ehdotuksia otsikoiksi. Nykyisessä järjestyksessä se suoritetaan toimittajan arviosta riippumatta. Jos haluat sen suoritettavan vain hyväksynnän jälkeen, toteuta ja vahvista päätös nimenomaisesti sen sijaan, että olettaisit tekstimuotoisen arvion olevan luotettava.

Voit sen sijaan lisätä ”faktantarkistajan”, joka vertaa väitteitä annettuihin muistiinpanoihin. Kutsu sitä **johdonmukaisuuden tarkistajaksi** , ellei sillä ole käytettävissään riippumattomia ja luotettavia lähteitä.

### Harjoitus 4 – Suunnittele työnkulku

Valitse toimiala ja kuvaile kunkin roolin syötteet ja tulosteet ennen koodin kirjoittamista:

| Toimiala | Esimerkkijärjestys |
|--------|------------------|
| Koodin katselmointi | Analysoija → tarkastaja → tiivistäjä |
| Asiakastuki | Luokittelija → vastaaja → laaduntarkastaja |
| Koulutus | Tietovisantekijä → vastaaja → arvioija |
| Data-analyysi | Tulkitsija → analyytikko → raportoija |

1. Määrittele kolme roolia ja niiden ohjeet.
2. Päätä, mitä tietoa kuhunkin vaiheeseen siirtyy ja mitä tapahtuu, jos vastaus puuttuu.
3. Toteuta peräkkäinen versio käyttäen kielesi esimerkkiä.
4. Voit halutessasi lisätä tarkistussilmukan, jossa on enimmäisyritysmäärä ja selkeä lopputulos rajan täyttyessä.

**Odotettu tulos:** Pystyt selittämään kutsujen järjestyksen, kunkin roolin saaman kontekstin ja sen, milloin työnkulku pysähtyy. Palautesilmukan lisääminen on laajennus, ei esimerkissä jo oleva ominaisuus.

---

## Orkestrointimallit

### Peräkkäinen putki

![Peräkkäinen putki](../../../translated_images/fi/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Peräkkäisessä putkessa kukin vaihe suoritetaan edellisen vaiheen jälkeen. Tämä on helppo selvittää, koska voit tarkastella jokaista tiedonsiirtoa.

### Palautesilmukka

![Palautesilmukka](../../../translated_images/fi/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Tarkastaja voi pyytää uutta yritystä. Toteuta nimenomainen päätös, yritysten enimmäismäärä ja virheenkäsittely; pelkkä mallin arvio ei ole luotettava ohjausmekanismi.

### Jaettu konteksti

![Jaettu konteksti](../../../translated_images/fi/part6-shared-context.63704188ab4995e4.webp)

Jaettu asiakasohjelma tai malli vähentää alustustyötä, mutta se ei itsessään jaa keskusteluhistoriaa. Esimerkeissä muistiinpanot ja luonnos välitetään kehotteissa nimenomaisesti. Suurempia putkia varten [Agent Frameworkin peräkkäinen orkestrointi](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) tarjoaa työnkulun rakentajia; sen keskustelun siirtotavat eroavat näistä käsin kirjoitetuista kehotteista, joten tutustu oppaaseen sen sijaan, että olettaisit toiminnan olevan samanlaista.

---

## Keskeiset opit

| Käsite | Mitä opit |
|---------|-----------------|
| Erikoistuminen | Ohjeet antavat kullekin agentille oman roolin. |
| Tiedonsiirrot | Sovelluskoodi välittää valitut tulosteet seuraaville vaiheille. |
| Orkestrointi | Esimerkeissä agentteja kutsutaan peräkkäin; niissä ei käytetä kehyksen työnkulun rakentajaa. |
| Varmistaminen | Tuotettu tutkimus ja toimitukselliset arviot on tarkistettava riippumattomasti. |
| Palaute | Uudelleenyritykset ja pysäytysehdot on toteutettava nimenomaisesti. |

## Resurssit

- [Foundry Local -integrointi Agent Frameworkiin](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [OpenAI-integrointi Agent Frameworkiin](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Peräkkäinen orkestrointi](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Seuraavat vaiheet

Jatka osaan [Osa 7: Zava Creative Writer](part7-zava-creative-writer.md) ja tutustu laajempaan moniagenttisovellukseen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->