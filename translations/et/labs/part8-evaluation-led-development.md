![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 8: hindamispõhine arendus Foundry Localiga

> **Eesmärk:** Koostada hindamisraamistik, mis testib ja hindab süstemaatiliselt sinu tehisintellekti agente, kasutades nii testitava agendi kui ka hindajana sama kohalikku mudelit, et saaksid viipasid kindlalt täiustada enne lahenduse väljalaskmist.

## Miks hindamispõhine arendus?

Tehisintellekti agentide loomisel ei piisa sellest, et „tundub piisavalt hea“. **Hindamispõhine arendus** käsitleb agentide väljundeid nagu koodi: kirjutad esmalt testid, mõõdad kvaliteeti ja lased lahenduse välja alles siis, kui tulemused ületavad seatud lävendi.

Zava Creative Writeri (7. osas), **toimetajaagent** toimib juba kerge hindajana: see otsustab, kas väljund vastu võtta (ACCEPT) või üle vaadata (REVISE). Selles töötoas vormistatakse see lähenemine korratavaks hindamisraamistikuks, mida saad rakendada mis tahes agendi või töövoo puhul.

| Probleem | Lahendus |
|---------|----------|
| Viipade muudatused halvendavad kvaliteeti märkamatult | **Kuldandmestik** aitab regressioone märgata |
| Eelarvamus „ühe näite peal töötab“ | **Mitu testjuhtu** toovad esile erijuhud |
| Subjektiivne kvaliteedihinnang | **Reeglipõhine hindamine + LLM hindajana** annavad mõõdetavad tulemused |
| Viis viibavariante võrrelda puudub | **Kõrvuti hindamiskäivitused** koondtulemustega |

---

## Põhimõisted

### 1. Kuldandmestikud

Üks **kuldandmestik** on valitud testjuhtude kogum, mille eeldatavad väljundid on teada. Iga testjuht sisaldab järgmist:

- **Sisend**: Viip või küsimus, mis agendile saadetakse
- **Eeldatav väljund**: Mida õige või kvaliteetne vastus peaks sisaldama (märksõnad, struktuur, faktid)
- **Kategooria**: Rühmitamine aruandluse jaoks (nt „faktitäpsus“, „toon“, „põhjalikkus“)

### 2. Reeglipõhised kontrollid

Kiired ja deterministlikud kontrollid, mis ei vaja LLM-i:

| Kontroll | Mida kontrollitakse |
|-------|--------------|
| **Pikkuse piirangud** | Vastus pole liiga lühike (pealiskaudne) ega liiga pikk (laialivalguv) |
| **Nõutavad märksõnad** | Vastus sisaldab oodatud termineid või üksusi |
| **Vormingu valideerimine** | JSON on parsitav, Markdowni päised on olemas |
| **Keelatud sisu** | Ei sisalda väljamõeldud brändinimesid ega viiteid konkurentidele |

### 3. LLM hindajana

Kasuta **sama kohalikku mudelit** selle enda väljundeid hindama (või mõne teise viibavariandi väljundeid). Hindaja saab sisendiks:

- Algse küsimuse
- Agendi vastuse
- Hindamiskriteeriumid

ning tagastab struktureeritud hinde. See sarnaneb 7. osa toimetajamustriga, kuid rakendab seda süstemaatiliselt kogu testikomplektile.

### 4. Hindamisel põhinev arendustsükkel

![Hindamisel põhinev arendustsükkel](../../../images/eval-loop-flowchart.svg)

---

## Eeltingimused

| Nõue | Üksikasjad |
|-------------|---------|
| **Foundry Local SDK** | Näidised kasutavad SDK-d otse; Foundry Local CLI installimine on valikuline. Need laadivad alla `phi-3.5-mini` kui seda pole juba vahemällu salvestatud, seega taga esmakordsel käivitamisel internetiühendus ja piisav kettaruum. |
| **Toetatud platvorm** | Windows 11, versioon 24H2 (järk 26100) või uuem; SDK toetab ka macOS-i ja Linuxit toetatud arhitektuuridel. Vaata [Foundry Local SDK viitedokumentatsiooni](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) platvormi üksikasjade kohta. |
| **Keele käituskeskkond** | Kasuta enda valitud raja käituskeskkonda: **Python 3.11–3.14**, **Node.js 22 või uuem**, või **.NET 10 SDK-d**. |
| **Läbitud** | [5. osa: üksikud agendid](part5-single-agents.md) ja [6. osa: mitme agendiga töövood](part6-multi-agent-workflows.md) |

---

## Töötoa harjutused

### Harjutus 1 – käivita hindamisraamistik

Töötuba sisaldab täielikku hindamisnäidist, mis testib Foundry Locali agenti Zava isetegemisega seotud küsimuste kuldandmestiku abil.

<details>
<summary><strong>🐍 Python</strong></summary>

**Seadistamine:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Käivitamine:**
```bash
python foundry-local-eval.py
```

**Mis toimub:**
1. Ühendub Foundry Localiga ja laadib mudeli
2. Määratleb viiest testjuhust koosneva kuldandmestiku (Zava tooteid puudutavad küsimused)
3. Käivitab iga testjuhu puhul kaks viibavarianti
4. Hindab iga vastust **reeglipõhiste kontrollidega** (pikkus, märksõnad, vorming)
5. Hindab iga vastust **LLM-i abil hindajana** (sama mudel hindab kvaliteeti skaalal 1–5)
6. Kuvab hindamistabeli, kus võrreldakse mõlemat viibavarianti

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Seadistamine:**
```bash
cd javascript
npm install
```

**Käivitamine:**
```bash
node foundry-local-eval.mjs
```

**Sama hindamistöövoog:** kuldandmestik, kahe viibavariandi käivitamine, reeglipõhine ja LLM-i abil hindamine, hindamistabel.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Seadistamine:**
```bash
cd csharp
dotnet restore
```

**Käivitamine:**
```bash
dotnet run eval
```

**Sama hindamistöövoog:** kuldandmestik, kahe viibavariandi käivitamine, reeglipõhine ja LLM-i abil hindamine, hindamistabel.

</details>

---

### Harjutus 2 – tutvu kuldandmestikuga

Uuri hindamisnäidises määratletud testjuhte. Iga testjuht sisaldab järgmist:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Mõtisklusküsimused:**
1. Miks on eeldatavad väärtused **märksõnad** mitte terviklaused?
2. Kui palju testjuhte on usaldusväärseks hindamiseks vaja?
3. Milliseid kategooriaid lisaksid enda rakenduse jaoks?

---

### Harjutus 3 – tutvu reeglipõhise ja LLM-i abil hindamisega

Hindamisraamistik kasutab **kahte hindamiskihti**:

#### Reeglipõhised kontrollid (kiired, deterministlikud)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM hindajana (nüansirikkad, kvalitatiivsed)

Sama kohalik mudel toimib hindajana, kasutades struktureeritud hindamisjuhendit:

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

**Mõtisklusküsimused:**
1. Millal usaldaksid reeglipõhiseid kontrolle rohkem kui LLM-i hindajana?
2. Kas mudel suudab oma väljundit usaldusväärselt hinnata? Millised on piirangud?
3. Kuidas see võrdub 7. osa toimetajaagendi mustriga?

---

### Harjutus 4 – võrdle viibavariante

Näidis käivitab **kaks viibavarianti** samade testjuhtude põhjal:

| Variant | Süsteemiviiba stiil |
|---------|-------------------|
| **Baasvariant** | Üldine: „Oled abivalmis assistent“ |
| **Spetsialiseeritud** | Üksikasjalik: „Oled Zava isetegemise ekspert, kes soovitab konkreetseid tooteid ja annab samm-sammulisi juhiseid“ |

Pärast käivitamist näed sellist hindamistabelit:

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

Need arvud on näitlikud, mitte oodatavad tulemused. Kui hindaja tagastab küsitud objekti asemel JSON-arvu vahemikus 1 kuni 5, salvestavad näidised hinde ilma põhjenduseta. Samuti märgivad need ära JSON-välise vastuse, milles on üks sildistatud hinne või hinne esimesel real. Muud vigased vastused peatavad hindamise, selle asemel et hinnet välja mõelda. Ühe hindamiskäivituse lõpulejõudmine ei taga, et hilisem käivitus lõpeb või annab samad hinded. Hinded ei tõesta faktitäpsust, seega vaata vastused üle ja võrdle neid usaldusväärsete allikatega.

**Harjutused:**
1. Käivita hindamine ja pane kirja iga variandi hinded
2. Muuda spetsialiseeritud viip veelgi konkreetsemaks. Kas hinne paraneb?
3. Lisa kolmas viibavariant ja võrdle kõiki kolme.
4. Proovi muuta mudeli aliast (nt `phi-4-mini` versus `phi-3.5-mini`) ja võrdle tulemusi.

---

### Harjutus 5 – rakenda hindamist enda agendile

Kasuta hindamisraamistikku enda agentide mallina:

1. **Määratle kuldandmestik**: kirjuta 5–10 testjuhtu koos eeldatavate märksõnadega.
2. **Kirjuta süsteemiviip**: agendi juhised, mida soovid testida.
3. **Käivita hindamine**: saad baastaseme hinded.
4. **Täienda**: muuda viipa, käivita uuesti ja võrdle tulemusi.
5. **Sea lävend**: nt „ära lase välja, kui koondhinne on alla 0,75“.

---

### Harjutus 6 – seos Zava toimetajamustriga

Vaata üle Zava Creative Writeri toimetajaagent (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

See on **sama põhimõte** nagu 8. osa LLM-i kasutamine hindajana, kuid see on põimitud tootmisvoogu, mitte võrguühenduseta testikomplekti. Mõlemad lähenemised:

- Kasutavad mudeli struktureeritud JSON-väljundit.
- Rakendavad süsteemiviibas määratletud kvaliteedikriteeriume.
- Teevad läbimise/või läbikukkumise otsuse.

**Erinevus:** Toimetaja töötab tootmiskeskkonnas (iga päringu puhul). Hindamisraamistik töötab arenduses (enne lahenduse väljalaskmist).

---

## Peamised järeldused

| Mõiste | Järeldus |
|---------|----------|
| **Kuldandmestikud** | Koosta testjuhud varakult; need on tehisintellekti regressioonitestid |
| **Reeglipõhised kontrollid** | Kiired ja deterministlikud, aitavad märgata ilmselgeid tõrkeid (pikkus, märksõnad, vorming) |
| **LLM hindajana** | Nüansirikas kvaliteedihindamine sama kohaliku mudeli abil |
| **Viipade võrdlemine** | Käivita mitu varianti sama testikomplekti põhjal, et valida parim |
| **Seadmes töötamise eelis** | Kõik hindamised toimuvad kohapeal: API-kulusid ega päringupiiranguid pole ning andmed ei lahku sinu seadmest |
| **Hinda enne väljalaskmist** | Sea kvaliteedilävendid ja otsusta hindamistulemuste põhjal, kas väljalase lubada |

---

## Järgmised sammud

- **Suurenda mahtu**: Lisa kuldandmestikku rohkem testjuhte ja kategooriaid.
- **Automatiseeri**: Lõimi hindamine oma CI-/CD-töövoogu.
- **Täiustatud hindajad**: Kasuta väiksema mudeli väljundi testimisel hindajana suuremat mudelit.
- **Jälgi aja jooksul**: Salvesta hindamistulemused, et võrrelda eri viiba- ja mudeliversioone.

---

## Järgmine töötuba

Jätka teemaga [9. osa: kõne transkribeerimine Whisperiga](part9-whisper-voice-transcription.md) et uurida seadmes toimuvat kõnest tekstiks teisendamist Foundry Local SDK abil.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->