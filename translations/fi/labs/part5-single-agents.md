![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 5: Tekoälyagenttien rakentaminen Agent Frameworkilla

> **Tavoite:** Rakenna agentti, jolla on ohjeet ja määritelty rooli ja jota käyttää paikallinen Foundry Local -malli.

## Mikä on tekoälyagentti?

Osassa 3 lähetit kehotteen mallille. Agentti lisää mallin ympärille ohjeet ja tavan suorittaa tehtäviä: voit esimerkiksi pyytää sitä toimimaan avuliaana koodintarkastajana. Jotkin agentit voivat myös käyttää työkaluja tai ylläpitää keskusteluhistoriaa, mutta nämä ominaisuudet on määritettävä erikseen; pelkkä sana ”agentti” ei takaa niitä.

Tässä harjoituksessa ajat agentin, muutat sen roolia ja tutkit, miten kontekstia voi siirtää vuorojen välillä. Malli tuottaa vastauksen edelleen, joten tarkista tärkeät tulokset.

![ChatAgent-malli](../../../translated_images/fi/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) tarjoaa agenttirajapintoja eri mallipalveluntarjoajille. Python käyttää Foundry Local -integraatiota. C# käärii yleisen OpenAI-yhteensopivan keskusteluasiakkaan, joka osoittaa paikalliseen palveluun; kehyksen [Foundry Local -integraatio-oppaassa](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) ei tällä hetkellä mainita natiivia .NET-palveluntarjoajaa. JavaScript-esimerkissä sen sijaan toteutetaan pieni **itse kirjoitettu kääre** `ChatAgent` OpenAI-asiakkaan ympärille; kyseessä ei ole Agent Framework -integraatio.

| Käsite | Tässä työpajassa |
|---------|------------------|
| Asiakas | Yhdistää agentin paikalliseen malliin. |
| Ohjeet | Kuvaavat roolin ja halutun toimintatavan. |
| Suoritus | Lähettää tehtävän ja vastaanottaa vastauksen. |
| Istunto tai historia | Siirtää aiemmat vuorot mukaan, kun sitä käytetään uudelleen nimenomaisesti. |

---

## Harjoitukset

### Harjoitus 1 – Agenttimallin ymmärtäminen

Agentissa yhdistyvät malliasiakas, ohjeet ja kutsu. Ohjeet eroavat käyttäjän viestistä: ne kuvaavat agentin jatkuvaa roolia, kun taas käyttäjän viesti antaa sille suoritettavan tehtävän.

Ajatellaan koodintarkastajaa. Sen ohjeissa voidaan pyytää rakentavaa palautetta, ja käyttäjän viestissä annetaan tarkistettava koodi. Miten vastaus voisi muuttua, jos ohjeissa pyydettäisiinkin lyhyttä yhteenvetoa?

### Harjoitus 2 – Yhden agentin esimerkin suorittaminen

Valitse yksi kieli. Ensimmäinen suoritus voi ladata mallin ja suorituspalveluntarjoajat, joten varaa siihen aikaa ja levytilaa. Esimerkeissä käytetään eri aliaksia: Python käyttää `phi-4-mini`; JavaScript ja C# käyttävät `phi-3.5-mini`. Jos alias ei ole käytettävissä, valitse yhteensopiva keskustelumalli osoitteesta `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Käytä Python-versiota 3.11–3.14. Määritä työpajaympäristö repositorion juuresta käsin:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

macOS- tai Linux-käyttöjärjestelmässä:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Lue [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Siinä tuodaan `Agent` moduulista `agent_framework` ja `FoundryLocalClient` moduulista `agent_framework.foundry`, luodaan `FoundryLocalClient(model=alias)`ja annetaan se `Agent(client=client, ...)`-kutsulle. Se tulostaa `result.text`, minkä jälkeen `agent.run(..., stream=True)` käytetään virtaavan vastauksen käsittelyyn. Asiakas valmistelee mallin ja paikallisen HTTP-palvelun; esimerkki sulkee asiakkaan ja hallinnan ohjelman sammutuksen yhteydessä. Katso [virallinen Foundry Local -integraatio](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Käytä Node.js-versiota 22 tai uudempaa. Lue [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` palauttaa hallinnan, joka käynnistää verkkopalvelun. Esimerkki lataa mallin ja luo OpenAI-asiakkaan löydettyä URL-osoitetta sekä `/v1`käyttäen. Sen oma `ChatAgent` lähettää ohjeet, tallennetun historian ja käyttäjän viestin; se tallentaa jokaisen vuoron muistissa olevaan taulukkoon.

</details>

<details>
<summary><strong>💜 C##</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Lue [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Esimerkki valmistelee suorituspalveluntarjoajat ja mallin, käynnistää paikallisen palvelun ja luo OpenAI-asiakkaan, `ChatClient` joka osoittaa löydettyyn URL-osoitteeseen. `AsAIAgent()` käärii tämän asiakkaan Agent Framework -agentiksi `AIAgent`. `RunAsync()` palauttaa vastauksen; `RunStreamingAsync()` tuottaa päivityksiä. Projekti kohdistuu .NET 10:een ja viittaa versioon `Microsoft.Agents.AI.OpenAI` 1.28.0. Tarkista uudempien versioiden kohdalla [Agent Frameworkin julkaisutiedot](https://github.com/microsoft/agent-framework/releases) ja [virallinen OpenAI-integraatio](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Odotettu tulos:** Python ja C# tulostavat kokonaisen vitsin ja virtaavan vastauksen. JavaScript-esimerkki tulostaa yhden kokonaisen vastauksen. Sanamuoto vaihtelee mallin ja suorituskerran mukaan.

> **Vianmääritys:** Jos mallia ei löydy tai se ei lataudu, tarkista osissa 1–2 saatavilla olevat aliakset ja laitteisto. Tarkista valitun projektin manifestista riippuvuuksien versiot sen sijaan, että yhdistäisit eri esimerkkejä vanhemmista SDK-versioista.

### Harjoitus 3 – Persoonan vaihtaminen

Ohjeet auttavat muovaamaan agentin vastausta. Kokeile jotakin seuraavista rooleista korvaamalla `instructions` teksti valitsemassasi esimerkissä:

| Persoona | Esimerkkiohjeet |
|---------|----------------------|
| Koodintarkastaja | ”Anna rakentavaa palautetta luettavuudesta ja oikeellisuudesta.” |
| Matkaopas | ”Ehdota vierailijalle tekemistä ja selitä lyhyesti jokainen valinta.” |
| Sokraattinen opettaja | ”Ohjaa oppijaa kysymyksillä sen sijaan, että antaisit vastauksen heti.” |
| Tekninen kirjoittaja | ”Selitä tekniset ideat selkeästi ja anna lyhyt esimerkki.” |

1. Muuta käyttäjän kehotetta rooliin sopivaksi.
2. Suorita esimerkki uudelleen ja vertaa vastausta alkuperäiseen.
3. Tarkenna ohjeita ja kokeile vielä kerran.

**Odotettu tulos:** Vastauksen pitäisi heijastaa uutta roolia, vaikka ohje ei takaa, että tulos olisi oikea tai ohjeiden mukainen.

### Harjoitus 4 – Kontekstin siirtäminen vuorojen välillä

Agentin ohjeet eivät tarkoita automaattisesti sitä, että erilliset kutsut jakaisivat saman keskustelun. Keskustelun **istunto** säilyttää kontekstin; käytä sitä uudelleen molemmissa kutsuissa. Työpajan Python- ja C# -esimerkeissä yhdelle agentille ei välitetä jaettua istuntoa, joten niiden kahta kutsua ei pidä esittää muistinäytteenä. Muuta tätä harjoitusta varten agentin ohjeiksi ”Olet avulias avustaja” ennen kutsujen vaihtamista.

Lisää Python-esimerkissä kohdan `agent`luomisen jälkeen seuraava koodi korvaamaan ei-virtaavan ja virtaavan esimerkin lohkot kohdassa `try` :

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

C# -esimerkissä korvaa `joker`kohdasta `var prompt` virtaavan tulosteen loppuun ulottuva koodi seuraavalla sen jälkeen, kun olet luonut

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Nämä lisätään olemassa oleviin esimerkkimetodeihin, eivätkä ne ole erillisiä tiedostoja. JavaScriptin yhden agentin esimerkki säilyttää jo `this.history`. Korvaa sen nykyinen `agent.run()` kutsu ja tulostuslause ennen siivousta seuraavalla:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Molemmat kutsut käyttävät samaa agentti-instanssia. Sen historia on vain muistissa ja katoaa prosessin päättyessä.

**Odotettu tulos:** Toinen vastaus voi hyödyntää ensimmäisellä vuorolla annettua nimeä. Jos niin ei käy, tarkista viestit tai istunto ja yritä uudelleen; tuotetut vastaukset eivät ole deterministisiä. Katso [Agent Frameworkin keskustelut ja muisti](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Harjoitus 5 – Jäsennellyn tulosteen pyytäminen

Pyydä agenttia palauttamaan JSON-objekti, jossa on kentät `sentiment` ja `summary` lyhyttä lausetta varten. Seuraava Python-harjoitus perustuu olemassa olevaan yhden agentin esimerkkiin: lisää `import json` tuontien lähelle, muuta agentin ohjeiksi `Return only JSON with string fields sentiment and summary.`ja korvaa esimerkkikutsut kohdassa `try` seuraavalla:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

JavaScriptissä tai C##:ssä tee sama muutos ohjeisiin ja käytä esimerkin palautettua tekstiä yhdessä `JSON.parse` tai `System.Text.Json.JsonDocument.Parse`:n kanssa. Käsittele jäsennysvirheet ja tarkista, että molemmat kentät ovat olemassa ja sisältävät merkkijonoja ennen niiden käyttöä. Suorita esimerkki useita kertoja ja vertaa raakavastauksia, jos validointi epäonnistuu.

**Odotettu tulos:** Saatat saada hyödyllisen JSON-objektin, mutta pelkät ohjeet eivät pakota skeemaa eivätkä takaa kelvollista vastausta. Älä koskaan pidä mallin itse ilmoittamaa varmuutta kalibroituna todennäköisyytenä. Katso tuetuista jäsennellyn tulosteen asetuksista [Agent Frameworkin jäsennellyn tulosteen opas](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Keskeiset huomiot

| Käsite | Mitä opit |
|---------|-----------------|
| Rooli | Ohjeet ohjaavat toimintaa, mutta eivät takaa sitä. |
| Kehys ja oma koodi | Python ja C# käyttävät Agent Frameworkia; JavaScript toteuttaa oman kääreensä. |
| Keskustelu | Kontekstin siirtämiseksi käytä istuntoa uudelleen tai säilytä historia nimenomaisesti. |
| Jäsennelty tuloste | Jäsennä ja validoi mallin tuloste, vaikka pyytäisit JSON-muotoa. |
| Paikallinen suoritus | Foundry Local suorittaa mallin laitteessa; ensimmäiset lataukset edellyttävät verkkoyhteyttä. |

## Seuraavat vaiheet

Jatka kohtaan [Osa 6: Moniagenttityönkulut](part6-multi-agent-workflows.md) yhdistääksesi erikoistuneet agentit putkeksi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->