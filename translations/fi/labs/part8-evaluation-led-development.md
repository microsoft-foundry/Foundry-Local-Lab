![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 8: Arviointilähtöinen kehitys Foundry Localilla

> **Tavoite:** Rakenna arviointikehys, joka testaa ja pisteyttää tekoälyagenttejasi järjestelmällisesti käyttäen samaa paikallista mallia sekä testattavana agenttina että arvioijana, jotta voit kehittää kehotteita luottavaisin mielin ennen julkaisua.

## Miksi arviointilähtöistä kehitystä?

Tekoälyagentteja rakennettaessa ”näyttää suunnilleen oikealta” ei riitä. **arviointilähtöinen kehitys** käsittelee agenttien tulosteita kuin koodia: kirjoitat ensin testit, mittaat laadun ja julkaiset vasta, kun pisteet saavuttavat kynnysarvon.

Zava Creative Writerin (osassa 7), **Editor-agentti** toimii jo kevyenä arvioijana: se päättää, hyväksytäänkö vastaus vai pitääkö sitä muokata. Tässä työpajassa tämä toimintamalli virallistetaan toistettavaksi arviointikehykseksi, jota voit soveltaa mihin tahansa agenttiin tai putkeen.

| Ongelma | Ratkaisu |
|---------|----------|
| Kehotemuutokset heikentävät laatua huomaamatta | **Kultainen testiaineisto** paljastaa regressiot |
| ”Toimii yhdessä esimerkissä” -harha | **Useat testitapaukset** paljastavat erikoistilanteet |
| Laadun subjektiivinen arviointi | **Sääntöpohjainen pisteytys + LLM tuomarina** tuottaa numeerisia tuloksia |
| Ei keinoa vertailla kehotemuunnelmia | **Rinnakkaiset arviointiajot** koontipisteineen |

---

## Keskeiset käsitteet

### 1. Kultaiset testiaineistot

Eräs **kultainen testiaineisto** on kuratoitu joukko testitapauksia, joille tunnetaan odotetut tulosteet. Jokainen testitapaus sisältää:

- **Syöte**: Agentille lähetettävä kehote tai kysymys
- **Odotettu tuloste**: Mitä oikean tai laadukkaan vastauksen pitäisi sisältää (avainsanat, rakenne, faktat)
- **Luokka**: Ryhmittely raportointia varten (esim. ”faktatarkkuus”, ”sävy”, ”kattavuus”)

### 2. Sääntöpohjaiset tarkistukset

Nopeita, deterministisiä tarkistuksia, jotka eivät vaadi LLM:ää:

| Tarkistus | Mitä testataan |
|-------|--------------|
| **Pituusrajat** | Vastaus ei ole liian lyhyt (ylimalkaisen) eikä liian pitkä (jaarittelevan) |
| **Pakolliset avainsanat** | Vastauksessa mainitaan odotetut termit tai entiteetit |
| **Muodon validointi** | JSON on jäsennettävissä, Markdown-otsikot ovat mukana |
| **Kielletty sisältö** | Ei hallusinoituja tuotemerkkejä eikä mainintoja kilpailijoista |

### 3. LLM tuomarina

Käytä **samaa paikallista mallia** sen omien tulosteiden arviointiin (tai eri kehotemuunnelman tulosteiden arviointiin). Tuomari saa:

- Alkuperäisen kysymyksen
- Agentin vastauksen
- Arviointikriteerit

Se palauttaa rakenteisen pistemäärän. Tämä vastaa osan 7 Editor-toimintamallia, mutta sitä sovelletaan järjestelmällisesti koko testijoukkoon.

### 4. Arviointiin perustuva kehityssilmukka

![Arviointiin perustuva kehityssilmukka](../../../images/eval-loop-flowchart.svg)

---

## Vaatimukset

| Vaatimus | Tiedot |
|-------------|---------|
| **Foundry Local SDK** | Esimerkeissä käytetään suoraan SDK:ta; Foundry Local CLI:n asentaminen on valinnaista. Ne lataavat mallin `phi-3.5-mini` jos sitä ei ole jo välimuistissa, joten ensimmäisellä suorituskerralla tarvitaan internet-yhteys ja riittävästi levytilaa. |
| **Tuettu alusta** | Windows 11, versio 24H2 (koontiversio 26100) tai uudempi; SDK tukee myös macOS:ää ja Linuxia tuetuissa arkkitehtuureissa. Katso [Foundry Local SDK -viite](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) alustan tiedot. |
| **Kielen suoritusaika** | Käytä valitsemasi harjoituspolun suoritusaikaa: **Python 3.11–3.14**, **Node.js 22 tai uudempi**, tai **..NET 10 SDK**. |
| **Suoritettu** | [Osa 5: Yksittäiset agentit](part5-single-agents.md) ja [Osa 6: Moniagenttityönkulut](part6-multi-agent-workflows.md) |

---

## Harjoitukset

### Harjoitus 1 – Arviointikehyksen suorittaminen

Työpaja sisältää valmiin arviointiesimerkin, joka testaa Foundry Local -agenttia Zavan tee-se-itse-aiheisia kysymyksiä sisältävällä kultaisella testiaineistolla.

<details>
<summary><strong>🐍 Python</strong></summary>

**Määritys:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Suoritus:**
```bash
python foundry-local-eval.py
```

**Mitä tapahtuu:**
1. Yhdistää Foundry Localiin ja lataa mallin
2. Määrittää kultaisen testiaineiston, jossa on 5 testitapausta (Zavan tuotteita koskevat kysymykset)
3. Suorittaa kaksi kehotemuunnelmaa jokaiselle testitapaukselle
4. Pisteyttää jokaisen vastauksen **sääntöpohjaisilla tarkistuksilla** (pituus, avainsanat, muoto)
5. Pisteyttää jokaisen vastauksen **LLM tuomarina** (sama malli arvioi laadun asteikolla 1–5)
6. Tulostaa tuloskortin, jossa kehotemuunnelmia verrataan

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Määritys:**
```bash
cd javascript
npm install
```

**Suoritus:**
```bash
node foundry-local-eval.mjs
```

**Sama arviointiputki:** kultainen testiaineisto, kaksi kehotesuoritusta, sääntöpohjainen + LLM-pisteytys, tuloskortti.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Määritys:**
```bash
cd csharp
dotnet restore
```

**Suoritus:**
```bash
dotnet run eval
```

**Sama arviointiputki:** kultainen testiaineisto, kaksi kehotesuoritusta, sääntöpohjainen + LLM-pisteytys, tuloskortti.

</details>

---

### Harjoitus 2 – Kultaisen testiaineiston ymmärtäminen

Tutki arviointiesimerkissä määritettyjä testitapauksia. Jokaisella testitapauksella on:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Pohdittavia kysymyksiä:**
1. Miksi odotetut arvot ovat **avainsanoja** kokonaisten virkkeiden sijaan?
2. Kuinka monta testitapausta tarvitaan luotettavaan arviointiin?
3. Mitä luokkia lisäisit omaa sovellustasi varten?

---

### Harjoitus 3 – Sääntöpohjaisen ja LLM-tuomaripisteytyksen ymmärtäminen

Arviointikehyksessä käytetään **kahta pisteytyskerrosta**:

#### Sääntöpohjaiset tarkistukset (nopeat, deterministiset)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM tuomarina (vivahteikkaat, laadulliset)

Sama paikallinen malli toimii tuomarina rakenteisen arviointiperustan avulla:

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Pohdittavia kysymyksiä:**
1. Milloin luottaisit sääntöpohjaisiin tarkistuksiin enemmän kuin LLM-tuomarointiin?
2. Voiko malli arvioida luotettavasti omaa tulostettaan? Mitkä ovat rajoitukset?
3. Miten tämä vertautuu osan 7 Editor-agentin toimintamalliin?

---

### Harjoitus 4 – Kehotemuunnelmien vertailu

Esimerkissä suoritetaan **kaksi kehotemuunnelmaa** samoille testitapauksille:

| Muunnelma | Järjestelmäkehotteen tyyli |
|---------|-------------------|
| **Perusversio** | Yleinen: ”Olet avulias avustaja” |
| **Erikoistettu** | Yksityiskohtainen: ”Olet Zavan tee-se-itse-asiantuntija, joka suosittelee tiettyjä tuotteita ja antaa vaiheittaisia ohjeita” |

Suorituksen jälkeen näet esimerkiksi tällaisen tuloskortin:

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

Nämä luvut ovat havainnollistavia, eivät odotettuja tuloksia. Jos tuomari palauttaa pyydetyn objektin sijaan JSON-numeron väliltä 1–5, esimerkit tallentavat pisteen ilman perusteluja. Ne merkitsevät myös muun kuin JSON-vastauksen, jossa on yksi nimetty piste tai piste ensimmäisellä rivillä. Muut virheelliset vastaukset keskeyttävät arvioinnin sen sijaan, että piste keksittäisiin. Suorituksen valmistuminen ei takaa, että myöhempi suoritus valmistuu tai tuottaa samat pisteet. Pisteet eivät todista faktatarkkuutta, joten tarkastele vastauksia ja vertaa niitä luotettaviin lähteisiin.

**Harjoitukset:**
1. Suorita arviointi ja merkitse kunkin muunnelman pisteet
2. Muokkaa erikoistettua kehotetta vielä täsmällisemmäksi. Paraneeko pistemäärä?
3. Lisää kolmas kehotemuunnelma ja vertaile kaikkia kolmea.
4. Kokeile vaihtaa mallin aliasta (esim. `phi-4-mini` verrattuna `phi-3.5-mini`) ja vertaa tuloksia.

---

### Harjoitus 5 – Arvioinnin soveltaminen omaan agenttiin

Käytä arviointikehystä mallina omille agenteillesi:

1. **Määritä kultainen testiaineistosi**: kirjoita 5–10 testitapausta odotettuine avainsanoineen.
2. **Kirjoita järjestelmäkehotteesi**: testattavan agentin ohjeet.
3. **Suorita arviointi**: ja saa perustason pisteet.
4. **Kehitä iteratiivisesti**: hienosäädä kehotetta, suorita uudelleen ja vertaa.
5. **Aseta kynnysarvo**: esim. ”älä julkaise, jos yhdistetty pistemäärä on alle 0,75”.

---

### Harjoitus 6 – Yhteys Zavan Editor-toimintamalliin

Palaa Zava Creative Writerin Editor-agenttiin (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Tämä on **sama käsite** kuin osan 8 LLM tuomarina, mutta tuotantoputkeen sisällytettynä offline-testijoukon sijaan. Molemmat toimintamallit:

- Käyttävät mallin rakenteista JSON-tulostetta.
- Soveltavat järjestelmäkehotteessa määriteltyjä laatukriteerejä.
- hyväksy/hylkää

**Ero::** editori toimii tuotannossa (jokaisella pyynnöllä). Arviointikehys toimii kehitysvaiheessa (ennen julkaisua).

---

## Tärkeimmät opit

| Käsite | Keskeinen huomio |
|---------|----------|
| **Kultaiset testiaineistot** | Kuratoi testitapaukset varhain; ne ovat tekoälyn regressiotestisi |
| **Sääntöpohjaiset tarkistukset** | Nopeat, deterministiset ja paljastavat ilmeiset virheet (pituus, avainsanat, muoto) |
| **LLM tuomarina** | Vivahteikas laadun pisteytys samalla paikallisella mallilla |
| **Kehotteiden vertailu** | Suorita useita muunnelmia samalla testijoukolla parhaan valitsemiseksi |
| **Paikallisen suorituksen etu** | Kaikki arvioinnit suoritetaan paikallisesti: ei API-kuluja, ei nopeusrajoituksia eikä tietojen poistumista koneeltasi |
| **Arvioi ennen julkaisua** | Aseta laatukynnykset ja sido julkaisut arviointipisteisiin |

---

## Seuraavat vaiheet

- **Laajenna**: Lisää kultaisen testiaineiston testitapauksia ja luokkia.
- **Automatisoi**: Integroi arviointi CI//CD-putkeesi.
- **Kehittyneet tuomarit**: Käytä suurempaa mallia tuomarina, kun testaat pienemmän mallin tulostetta.
- **Seuraa ajan mittaan**: Tallenna arviointitulokset, jotta voit vertailla kehotteiden ja mallien eri versioita.

---

## Seuraava harjoitus

Jatka kohtaan [Osa 9: Puheen litterointi Whisperillä](part9-whisper-voice-transcription.md) ja tutki puheen muuntamista tekstiksi laitteessa Foundry Local SDK:n avulla.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->