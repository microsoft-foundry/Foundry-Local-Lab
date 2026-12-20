![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 8. rész: Értékelésvezérelt fejlesztés a Foundry Local használatával

> **Cél:** Építs olyan értékelési keretrendszert, amely szisztematikusan teszteli és pontozza az AI-ügynökeidet. Ehhez ugyanazt a helyi modellt használja az ügynök és az értékelő is, így magabiztosan finomíthatod a promptokat a kiadás előtt.

## Miért értékelésvezérelt fejlesztés?

AI-ügynökök építésekor nem elég, hogy „nagyjából jónak tűnik”. **Az értékelésvezérelt fejlesztés** úgy kezeli az ügynök kimeneteit, mint a kódot: először teszteket írsz, méred a minőséget, és csak akkor adod ki, ha az eredmények elérik a küszöbértéket.

A Zava Creative Writer (7. részében), az **Editor ügynök** már most is egyszerű értékelőként működik: az ACCEPT vagy REVISE (elfogadás vagy átdolgozás) döntést hozza meg. Ez a labor ezt a mintát formalizálja egy megismételhető értékelési keretrendszerré, amely bármely ügynökre vagy folyamatra alkalmazható.

| Probléma | Megoldás |
|---------|----------|
| A promptmódosítások észrevétlenül rontják a minőséget | **Aranyteszt-adatkészlet** segít felismerni a visszaeséseket |
| Az „egy példán működik” torzítása | **Több teszteset** fedi fel a szélső eseteket |
| Szubjektív minőségértékelés | **Szabályalapú és LLM-as-a-judge pontozás** számszerű eredményeket ad |
| Nincs mód a promptváltozatok összehasonlítására | **Egymás melletti értékelési futtatások** összesített pontszámokkal |

---

## Alapfogalmak

### 1. Aranyteszt-adatkészletek

Az **aranyteszt-adatkészlet** válogatott tesztesetekből álló készlet, amelyekhez ismert elvárt kimenetek tartoznak. Minden teszteset tartalmazza a következőket:

- **Bemenet**: Az ügynöknek küldendő prompt vagy kérdés
- **Elvárt kimenet**: Mit kell tartalmaznia egy helyes vagy jó minőségű válasznak (kulcsszavak, szerkezet, tények)
- **Kategória**: Csoportosítás a jelentésekhez (például „tényszerű pontosság”, „hangnem”, „teljesség”)

### 2. Szabályalapú ellenőrzések

Gyors, determinisztikus ellenőrzések, amelyekhez nincs szükség LLM-re:

| Ellenőrzés | Mit vizsgál |
|-------|--------------|
| **Hosszkorlátok** | A válasz nem túl rövid (lusta) vagy túl hosszú (terjengős) |
| **Elvárt kulcsszavak** | A válasz megemlíti az elvárt kifejezéseket vagy entitásokat |
| **Formátum ellenőrzése** | A JSON feldolgozható, a Markdown-fejlécek jelen vannak |
| **Tiltott tartalom** | Nincsenek kitalált márkanevek és versenytárs-említések |

### 3. LLM-as-a-judge

Használd **ugyanazt a helyi modellt** a saját kimenetei pontozására (vagy egy másik promptváltozat kimeneteinek értékelésére). Az értékelő a következőket kapja:

- Az eredeti kérdés
- Az ügynök válasza
- Értékelési szempontok

Ezután strukturált pontszámot ad vissza. Ez a 7. részben bemutatott Editor-mintát tükrözi, de szisztematikusan, egy teljes tesztkészleten alkalmazva.

### 4. Értékelésvezérelt iterációs ciklus

![Értékelésvezérelt iterációs ciklus](../../../images/eval-loop-flowchart.svg)

---

## Előfeltételek

| Követelmény | Részletek |
|-------------|---------|
| **Foundry Local SDK** | A példák közvetlenül az SDK-t használják; a Foundry Local CLI telepítése nem kötelező. A rendszer letölti a modelleket, `phi-3.5-mini` ha azok még nincsenek gyorsítótárazva, ezért az első futtatáskor gondoskodj internet-hozzáférésről és elegendő szabad lemezterületről. |
| **Támogatott platform** | Windows 11, 24H2 verzió (26100-es build) vagy újabb; az SDK a támogatott architektúrákon macOS és Linux rendszereken is működik. Lásd a [Foundry Local SDK referenciáját](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) a platformok részleteiért. |
| **Nyelvi futtatókörnyezet** | A választott fejlesztési irányhoz tartozó futtatókörnyezetet használd: **Python 3.11–3.14**, **Node.js 22 vagy újabb**, vagy a **..NET 10 SDK-t**. |
| **Elvégezve** | [5. rész: Önálló ügynökök](part5-single-agents.md) és [6. rész: Többügynökös munkafolyamatok](part6-multi-agent-workflows.md) |

---

## Laborfeladatok

### 1. feladat – Az értékelési keretrendszer futtatása

A workshop egy teljes értékelési példát tartalmaz, amely egy Foundry Local-ügynököt tesztel a Zava barkácsolással kapcsolatos kérdéseiből álló aranyteszt-adatkészleten.

<details>
<summary><strong>🐍 Python</strong></summary>

**Beállítás:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Futtatás:**
```bash
python foundry-local-eval.py
```

**Mi történik:**
1. Csatlakozik a Foundry Localhoz, és betölti a modellt
2. Létrehoz egy 5 tesztesetből álló aranyteszt-adatkészletet (Zava-termékekkel kapcsolatos kérdések)
3. Két promptváltozatot futtat minden tesztesetre
4. Minden választ pontoz **szabályalapú ellenőrzésekkel** (hossz, kulcsszavak, formátum)
5. Minden választ pontoz **LLM-as-a-judge segítségével** (ugyanaz a modell értékeli a minőséget 1–5-ig)
6. Eredménykártyát jelenít meg a két promptváltozat összehasonlításához

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Beállítás:**
```bash
cd javascript
npm install
```

**Futtatás:**
```bash
node foundry-local-eval.mjs
```

**Ugyanaz az értékelési folyamat:** aranyteszt-adatkészlet, két promptfuttatás, szabályalapú és LLM-es pontozás, eredménykártya.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Beállítás:**
```bash
cd csharp
dotnet restore
```

**Futtatás:**
```bash
dotnet run eval
```

**Ugyanaz az értékelési folyamat:** aranyteszt-adatkészlet, két promptfuttatás, szabályalapú és LLM-es pontozás, eredménykártya.

</details>

---

### 2. feladat – Az aranyteszt-adatkészlet megértése

Vizsgáld meg az értékelési példában meghatározott teszteseteket. Minden teszteset a következőket tartalmazza:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Megfontolandó kérdések:**
1. Miért **kulcsszavak** az elvárt értékek, nem pedig teljes mondatok?
2. Hány tesztesetre van szükség a megbízható értékeléshez?
3. Milyen kategóriákat adnál hozzá a saját alkalmazásodhoz?

---

### 3. feladat – A szabályalapú és az LLM-as-a-judge pontozás megértése

Az értékelési keretrendszer **két pontozási réteget**:

#### Szabályalapú ellenőrzések (gyors, determinisztikus)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM-as-a-judge (árnyalt, minőségi)

Ugyanaz a helyi modell értékelőként működik, strukturált értékelési szempontrendszerrel:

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

**Megfontolandó kérdések:**
1. Mikor bíznál inkább a szabályalapú ellenőrzésekben, mint az LLM-as-a-judge értékelésben?
2. Megbízhatóan tudja egy modell értékelni a saját kimenetét? Milyen korlátai vannak?
3. Hogyan viszonyul ez a 7. részben bemutatott Editor-ügynök mintájához?

---

### 4. feladat – Promptváltozatok összehasonlítása

A példa **két promptváltozatot futtat** ugyanazokon a teszteseteken:

| Változat | Rendszerprompt stílusa |
|---------|-------------------|
| **Alapváltozat** | Általános: „Segítőkész asszisztens vagy” |
| **Specializált** | Részletes: „A Zava barkácsolási szakértője vagy, aki konkrét termékeket ajánl, és lépésről lépésre útmutatást ad” |

A futtatás után egy ehhez hasonló eredménykártyát látsz:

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

Ezek a számok szemléltető jellegűek, nem elvárt eredmények. Ha az értékelő a kért objektum helyett 1 és 5 közötti JSON-számot ad vissza, a példák indoklás nélkül rögzítik a pontszámot. Azokat a nem JSON formátumú válaszokat is jelzik, amelyek egy megnevezett pontszámot tartalmaznak, vagy amelyek első sora egy pontszám. Más érvénytelen válaszok leállítják az értékelést, ahelyett hogy kitalált pontszámot adnának. Egy sikeres futtatás nem garantálja, hogy egy későbbi futtatás is befejeződik, vagy ugyanazokat a pontszámokat adja. A pontszámok nem bizonyítják a tényszerű pontosságot, ezért vizsgáld meg a válaszokat, és hasonlítsd össze őket megbízható forrásokkal.

**Feladatok:**
1. Futtasd az értékelést, és jegyezd fel az egyes változatok pontszámait
2. Módosítsd a specializált promptot, hogy még konkrétabb legyen. Javul a pontszám?
3. Adj hozzá egy harmadik promptváltozatot, és hasonlítsd össze mindhármat.
4. Próbáld megváltoztatni a modellalias-t (például `phi-4-mini` helyett `phi-3.5-mini`) és hasonlítsd össze az eredményeket.

---

### 5. feladat – Értékelés alkalmazása a saját ügynöködre

Használd az értékelési keretrendszert sablonként a saját ügynökeidhez:

1. **Határozd meg az aranyteszt-adatkészletedet**: írj 5–10 tesztesetet elvárt kulcsszavakkal.
2. **Írd meg a rendszerpromptodat**: az ügynök tesztelni kívánt utasításait.
3. **Futtasd az értékelést**: és állapítsd meg az alapértékeket.
4. **Finomítsd**: módosítsd a promptot, futtasd újra, és hasonlítsd össze az eredményeket.
5. **Állíts be egy küszöbértéket**: például: „0,75-ös összesített pontszám alatt ne add ki”.

---

### 6. feladat – Kapcsolat a Zava Editor-mintával

Tekints vissza a Zava Creative Writer Editor-ügynökére (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Ez **ugyanaz a koncepció** mint a 8. rész LLM-as-a-judge megoldása, de az offline tesztkészlet helyett az éles működési folyamatba ágyazva. Mindkét minta:

- Strukturált JSON-kimenetet használ a modelltől.
- A rendszerpromptban meghatározott minőségi szempontokat alkalmazza.
- Megfelelt/vagy nem felelt meg döntést hoz.

**A különbség:** Az Editor éles környezetben fut (minden kérésnél). Az értékelési keretrendszer fejlesztés közben fut, (a kiadás előtt).

---

## Legfontosabb tanulságok

| Fogalom | Tanulság |
|---------|----------|
| **Aranyteszt-adatkészletek** | Korán állíts össze teszteseteket; ezek az AI-hoz tartozó regressziós tesztjeid |
| **Szabályalapú ellenőrzések** | Gyorsak, determinisztikusak, és felismerik a nyilvánvaló hibákat (hossz, kulcsszavak, formátum) |
| **LLM-as-a-judge** | Árnyalt minőségpontozás ugyanazzal a helyi modellel |
| **Promptok összehasonlítása** | Futtass több változatot ugyanazon a tesztkészleten, hogy kiválaszthasd a legjobbat |
| **Eszközön történő futtatás előnye** | Minden értékelés helyben fut: nincs API-költség, nincs sebességkorlátozás, és nem kerülnek ki adatok a gépedről |
| **Értékelés a kiadás előtt** | Állíts be minőségi küszöbértékeket, és kösd a kiadásokat az értékelési pontszámokhoz |

---

## Következő lépések

- **Bővítsd**: az aranyteszt-adatkészletedet további tesztesetekkel és kategóriákkal.
- **Automatizáld**: Integráld az értékelést a CI/CD-folyamatba.
- **Haladó értékelők**: Használj nagyobb modellt egy kisebb modell kimenetének értékelésére.
- **Kövesd nyomon időben**: Mentsd el az értékelési eredményeket, hogy összehasonlíthasd a prompt- és modellverziókat.

---

## Következő labor

Folytasd a [9. résszel: Beszédátírás Whisperrel](part9-whisper-voice-transcription.md) a beszéd eszközön történő szöveggé alakításának megismeréséhez a Foundry Local SDK használatával.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->