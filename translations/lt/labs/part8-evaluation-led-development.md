![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 8 dalis: vertinimu grindžiamas kūrimas su Foundry Local

> **Tikslas:** Sukurti vertinimo sistemą, kuri sistemingai testuoja ir įvertina jūsų DI agentus, naudodama tą patį vietinį modelį ir kaip testuojamą agentą, ir kaip vertintoją, kad prieš pristatydami galėtumėte užtikrintai tobulinti raginimus.

## Kodėl verta kurti vadovaujantis vertinimu?

Kuriant DI agentus, „atrodo pakankamai gerai“ nėra pakankamai gerai. **Vertinimu grindžiamas kūrimas** agentų rezultatus laiko kodu: pirmiausia rašote testus, matuojate kokybę ir pristatote tik tada, kai įverčiai pasiekia nustatytą ribą.

„Zava Creative Writer“ (7 dalyje), **redaktoriaus agentas** jau veikia kaip lengvas vertintojas; jis nusprendžia ACCEPT arba REVISE. Šiame praktiniame darbe šis modelis formalizuojamas į pakartojamą vertinimo sistemą, kurią galite taikyti bet kuriam agentui ar konvejeriui.

| Problema | Sprendimas |
|---------|----------|
| Pakeitus raginimą, kokybė gali nepastebimai pablogėti | **Etaloninis duomenų rinkinys** padeda aptikti regresijas |
| Šališkumas, kai manoma, kad „veikia pagal vieną pavyzdį“ | **Keli testavimo atvejai** atskleidžia ribinius atvejus |
| Subjektyvus kokybės vertinimas | **Taisyklėmis grindžiamas vertinimas + LLM kaip vertintojas** pateikia skaitinius įverčius |
| Nėra būdo palyginti raginimų variantų | **Vertinimų paleidimas greta** su bendraisiais įverčiais |

---

## Pagrindinės sąvokos

### 1. Etaloniniai duomenų rinkiniai

Etaloninis duomenų rinkinys **yra kruopščiai atrinktas testavimo atvejų rinkinys su žinomais laukiamais rezultatais. Kiekvieną testavimo atvejį sudaro:** Kiekvieną testavimo atvejį sudaro:

- **Įvestis**: Raginimas arba klausimas, kurį reikia pateikti agentui
- **Laukiamas rezultatas**: Tai, ką turėtų apimti teisingas arba kokybiškas atsakymas (raktiniai žodžiai, struktūra, faktai)
- **Kategorija**: Grupavimas ataskaitoms (pvz., „faktinis tikslumas“, „tonas“, „išsamumas“)

### 2. Taisyklėmis grindžiamos patikros

Greitos, deterministinės patikros, kurioms nereikia LLM:

| Patikra | Ką ji tikrina |
|-------|--------------|
| **Ilgio ribos** | Atsakymas nėra per trumpas (paviršutiniškas) arba per ilgas (išplėstas) |
| **Privalomi raktiniai žodžiai** | Atsakyme paminėti laukiami terminai arba objektai |
| **Formato tikrinimas** | JSON galima išanalizuoti, yra Markdown antraštės |
| **Draudžiamas turinys** | Nėra išgalvotų prekių ženklų pavadinimų ar konkurentų paminėjimų |

### 3. LLM kaip vertintojas

Naudokite **tą patį vietinį modelį** savo rezultatams įvertinti (arba kito raginimo varianto rezultatams įvertinti). Vertintojui pateikiama:

- Pradinis klausimas
- Agento atsakymas
- Vertinimo kriterijai

Tada pateikiamas struktūrizuotas įvertis. Tai atitinka 7 dalies redaktoriaus modelį, tačiau nuosekliai taikoma visam testų rinkiniui.

### 4. Vertinimu grindžiamas iteracijų ciklas

![Vertinimu grindžiamas iteracijų ciklas](../../../images/eval-loop-flowchart.svg)

---

## Būtinosios sąlygos

| Reikalavimas | Išsami informacija |
|-------------|---------|
| **Foundry Local SDK** | Pavyzdžiuose SDK naudojamas tiesiogiai; įdiegti Foundry Local CLI nebūtina. Jie atsisiunčia `phi-3.5-mini` jei modelis dar neįrašytas į talpyklą, todėl pirmą kartą paleisdami pasirūpinkite interneto prieiga ir pakankama vieta diske. |
| **Palaikoma platforma** | Windows 11, 24H2 versija (26100 komponavimo versija) arba naujesnė; SDK taip pat palaiko „macOS“ ir „Linux“ naudojant palaikomas architektūras. Žr. [Foundry Local SDK nuorodą](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) daugiau informacijos apie platformas. |
| **Kalbos vykdymo aplinka** | Naudokite pasirinktam scenarijui skirtą vykdymo aplinką: **Python 3.11–3.14**, **Node.js 22 arba naujesnę versiją**, arba **.NET 10 SDK**. |
| **Užbaigta** | [5 dalis: pavieniai agentai](part5-single-agents.md) ir [6 dalis: kelių agentų darbo eigos](part6-multi-agent-workflows.md) |

---

## Praktinės užduotys

### 1 užduotis – paleiskite vertinimo sistemą

Praktiniame darbe pateikiamas visas vertinimo pavyzdys, kuriuo Foundry Local agentas tikrinamas pagal etaloninį duomenų rinkinį, sudarytą iš klausimų apie „Zava“ gaminius „pasidaryk pats“ projektams.

<details>
<summary><strong>🐍 Python</strong></summary>

**Sąranka:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Paleidimas:**
```bash
python foundry-local-eval.py
```

**Kas vyksta:**
1. Prisijungiama prie Foundry Local ir įkeliamas modelis
2. Apibrėžiamas etaloninis duomenų rinkinys iš 5 testavimo atvejų (Klausimai apie „Zava“ gaminius)
3. Kiekvienam testavimo atvejui paleidžiami du raginimų variantai
4. Kiekvienas atsakymas įvertinamas naudojant **taisyklėmis grindžiamas patikras** (ilgį, raktinius žodžius, formatą)
5. Kiekvienas atsakymas įvertinamas naudojant **LLM kaip vertintoją** (tas pats modelis įvertina kokybę skalėje nuo 1 iki 5)
6. Išspausdinama abiejų raginimų variantų įverčių palyginimo lentelė

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Sąranka:**
```bash
cd javascript
npm install
```

**Paleidimas:**
```bash
node foundry-local-eval.mjs
```

**Ta pati vertinimo eiga:** etaloninis duomenų rinkinys, dviejų raginimų paleidimai, taisyklėmis grindžiamas vertinimas + LLM vertinimas, įverčių lentelė.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Sąranka:**
```bash
cd csharp
dotnet restore
```

**Paleidimas:**
```bash
dotnet run eval
```

**Ta pati vertinimo eiga:** etaloninis duomenų rinkinys, dviejų raginimų paleidimai, taisyklėmis grindžiamas vertinimas + LLM vertinimas, įverčių lentelė.

</details>

---

### 2 užduotis – susipažinkite su etaloniniu duomenų rinkiniu

Peržiūrėkite vertinimo pavyzdyje apibrėžtus testavimo atvejus. Kiekvieną testavimo atvejį sudaro:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Apsvarstykite šiuos klausimus:**
1. Kodėl laukiamos reikšmės yra **raktiniai žodžiai** o ne ištisi sakiniai?
2. Kiek testavimo atvejų reikia patikimam vertinimui?
3. Kokias kategorijas pridėtumėte savo programai?

---

### 3 užduotis – supraskite taisyklėmis grindžiamą vertinimą ir LLM kaip vertintoją

Vertinimo sistema naudoja **du vertinimo sluoksnius**:

#### Taisyklėmis grindžiamos patikros (greitos, deterministinės)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM kaip vertintojas (niuansuotos, kokybinės)

Tas pats vietinis modelis veikia kaip vertintojas ir vadovaujasi struktūrizuotais kriterijais:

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

**Apsvarstykite šiuos klausimus:**
1. Kada labiau pasitikėtumėte taisyklėmis grindžiamomis patikromis nei LLM vertinimu?
2. Ar modelis gali patikimai įvertinti savo paties rezultatą? Kokie yra apribojimai?
3. Kaip tai palyginama su 7 dalies redaktoriaus agento modeliu?

---

### 4 užduotis – palyginkite raginimų variantus

Pavyzdyje paleidžiami **du raginimų variantai** su tais pačiais testavimo atvejais:

| Variantas | Sisteminio raginimo stilius |
|---------|-------------------|
| **Bazinis** | Bendrinis: „Esate naudingas asistentas“ |
| **Specializuotas** | Išsamus: „Esate „Zava“ „pasidaryk pats“ ekspertas, kuris rekomenduoja konkrečius gaminius ir pateikia nuoseklias instrukcijas“ |

Paleidę pamatysite įverčių lentelę, panašią į šią:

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

Šie skaičiai yra pavyzdiniai, o ne numatomi rezultatai. Jei vertintojas vietoj prašomo objekto pateikia JSON skaičių nuo 1 iki 5, pavyzdžiuose įrašomas įvertis be paaiškinimo. Taip pat pažymimas JSON formato neatitinkantis atsakymas, kuriame yra vienas įvardytas įvertis arba įvertis pateikiamas pirmoje eilutėje. Kiti netinkami atsakymai sustabdo vertinimą, užuot sugalvojus įvertį. Sėkmingai užbaigtas paleidimas negarantuoja, kad vėlesnis paleidimas bus baigtas arba pateiks tokius pačius įverčius. Įverčiai neįrodo faktinio tikslumo, todėl peržiūrėkite atsakymus ir palyginkite juos su patikimais šaltiniais.

**Praktinės užduotys:**
1. Paleiskite vertinimą ir užsirašykite kiekvieno varianto įverčius
2. Pakeiskite specializuotą raginimą, kad jis būtų dar konkretesnis. Ar įvertis pagerėja?
3. Pridėkite trečią raginimo variantą ir palyginkite visus tris.
4. Pabandykite pakeisti modelio pseudonimą (pvz., `phi-4-mini` palyginti su `phi-3.5-mini`) ir palyginkite rezultatus.

---

### 5 užduotis – pritaikykite vertinimą savo agentui

Naudokite vertinimo sistemą kaip šabloną savo agentams:

1. **Apibrėžkite etaloninį duomenų rinkinį**: parašykite 5–10 testavimo atvejų su laukiamais raktiniais žodžiais.
2. **Parašykite sisteminį raginimą**: agento instrukcijas, kurias norite išbandyti.
3. **Paleiskite vertinimą**: gaukite pradinius įverčius.
4. **Tobulinkite iteracijomis**: pakoreguokite raginimą, paleiskite iš naujo ir palyginkite.
5. **Nustatykite ribinį įvertį**: pvz., „nepristatyti, jei bendras įvertis mažesnis nei 0,75“.

---

### 6 užduotis – sąsaja su „Zava“ redaktoriaus modeliu

Dar kartą peržiūrėkite „Zava Creative Writer“ redaktoriaus agentą (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Tai yra **ta pati koncepcija** kaip 8 dalies LLM vertintojas, tačiau įterpta į gamybos konvejerį, o ne į autonominį testų rinkinį. Abu modeliai:

- Naudoja struktūrizuotą JSON išvestį iš modelio.
- Taiko sistemos raginime apibrėžtus kokybės kriterijus.
- Priima sprendimą, ar/išlaikyta, ar ne.

**Skirtumas:** Redaktorius veikia gamybinėje aplinkoje (kiekvienos užklausos metu). Vertinimo sistema veikia kūrimo metu (prieš pristatant).

---

## Svarbiausios išvados

| Sąvoka | Išvada |
|---------|----------|
| **Etaloniniai duomenų rinkiniai** | Iš anksto paruoškite testavimo atvejus; jie yra DI regresijos testai |
| **Taisyklėmis grindžiamos patikros** | Greitos, deterministinės ir aptinka akivaizdžias klaidas (ilgis, raktiniai žodžiai, formatas) |
| **LLM kaip vertintojas** | Niuansuotas kokybės vertinimas naudojant tą patį vietinį modelį |
| **Raginimų palyginimas** | Paleiskite kelis variantus su tuo pačiu testų rinkiniu ir pasirinkite geriausią |
| **Veikimo įrenginyje pranašumas** | Visi vertinimai vykdomi vietoje: nėra API išlaidų ar užklausų dažnio apribojimų, duomenys nepalieka jūsų įrenginio |
| **Vertinimas prieš pristatant** | Nustatykite kokybės ribas ir leiskite išleisti versijas tik pasiekus vertinimo įverčius |

---

## Tolesni žingsniai

- **Išplėskite**: Pridėkite daugiau testavimo atvejų ir kategorijų į etaloninį duomenų rinkinį.
- **Automatizuokite**: Integruokite vertinimą į savo CI/CD konvejerį.
- **Pažangesni vertintojai**: Naudokite didesnį modelį kaip vertintoją, kai tikrinate mažesnio modelio rezultatus.
- **Stebėkite laikui bėgant**: Išsaugokite vertinimo rezultatus, kad galėtumėte palyginti skirtingas raginimų ir modelių versijas.

---

## Kitas praktinis darbas

Tęskite su [9 dalimi: balso transkribavimas naudojant Whisper](part9-whisper-voice-transcription.md) ir išbandykite kalbos vertimą į tekstą įrenginyje naudodami Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->