![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Sehemu ya 8: Maendeleo Yanayoongozwa na Tathmini kwa Foundry Local

> **Lengo:** Jenga mfumo wa tathmini unaojaribu na kupima ubora wa mawakala wako wa AI kwa utaratibu, ukitumia modeli ileile ya ndani kama wakala anayojaribiwa na pia kama mtathmini, ili uweze kuboresha vidokezi kwa uhakika kabla ya kusambaza.

## Kwa Nini Maendeleo Yanayoongozwa na Tathmini?

Unapounda mawakala wa AI, kusema “inaonekana sawa” hakutoshi. **Maendeleo yanayoongozwa na tathmini** huchukulia matokeo ya wakala kama msimbo: unaandika majaribio kwanza, unapima ubora, na unasambaza tu pale alama zinapofikia kiwango kinachohitajika.

Katika Zava Creative Writer (Sehemu ya 7), **wakala wa Kihariri** tayari hufanya kazi kama mtathmini wa msingi; huamua KUBALI au REKEBISHA. Maabara hii inarasimisha mtindo huo kuwa mfumo wa tathmini unaoweza kurudiwa na kutumika kwa wakala au mchakato wowote.

| Tatizo | Suluhisho |
|---------|----------|
| Mabadiliko ya vidokezi huharibu ubora bila kutambuliwa | **Seti ya data ya marejeo** hubaini kurudi nyuma kwa ubora |
| Upendeleo wa “inafanya kazi kwa mfano mmoja” | **Visa vingi vya majaribio** hufichua hali za pembeni |
| Tathmini ya ubora ya kibinafsi | **Upimaji unaotegemea kanuni + LLM kama mtathmini** hutoa nambari |
| Hakuna njia ya kulinganisha matoleo ya vidokezi | **Uendeshaji wa tathmini sambamba** wenye alama za jumla |

---

## Dhana Muhimu

### 1. Seti za Data za Marejeo

Seti ya data ya **marejeo** ni mkusanyiko uliopangwa wa visa vya majaribio vyenye matokeo yanayotarajiwa na yanayojulikana. Kila kisa cha jaribio kina:

- **Ingizo**: Kidokezi au swali la kumtumia wakala
- **Matokeo yanayotarajiwa**: Yale ambayo jibu sahihi au la ubora wa juu linapaswa kuwa nayo (maneno muhimu, muundo, ukweli)
- **Aina**: Uwekaji katika makundi kwa ajili ya kuripoti (k.m. “usahihi wa ukweli”, “toni”, “ukamilifu”)

### 2. Ukaguzi Unaotegemea Kanuni

Ukaguzi wa haraka na wenye matokeo thabiti ambao hauhitaji LLM:

| Ukaguzi | Unachopima |
|-------|--------------|
| **Vikomo vya urefu** | Jibu si fupi kupita kiasi (la juu juu) wala refu kupita kiasi (lenye maelezo mengi yasiyo ya lazima) |
| **Maneno muhimu yanayohitajika** | Jibu linataja maneno au huluki zinazotarajiwa |
| **Uthibitishaji wa umbizo** | JSON inaweza kuchanganuliwa, vichwa vya Markdown vipo |
| **Maudhui yaliyokatazwa** | Hakuna majina ya chapa yaliyobuniwa, wala kutajwa kwa washindani |

### 3. LLM kama Mtathmini

Tumia **modeli ileile ya ndani** kutathmini matokeo yake yenyewe (au matokeo kutoka kwa toleo tofauti la kidokezi). Mtathmini hupokea:

- Swali la awali
- Jibu la wakala
- Vigezo vya upimaji

Kisha hutoa alama iliyopangwa. Hii inafanana na mtindo wa Kihariri wa Sehemu ya 7, lakini inatumika kwa utaratibu katika mkusanyiko mzima wa majaribio.

### 4. Mzunguko wa Marudio Unaotokana na Tathmini

![Mzunguko wa marudio unaotokana na tathmini](../../../images/eval-loop-flowchart.svg)

---

## Masharti ya Awali

| Sharti | Maelezo |
|-------------|---------|
| **SDK ya Foundry Local** | Mifano hutumia SDK moja kwa moja; kusakinisha CLI ya Foundry Local ni hiari. Hupakua modeli `phi-3.5-mini` ikiwa bado haijahifadhiwa kwenye akiba, kwa hiyo ruhusu ufikiaji wa intaneti na nafasi ya kutosha kwenye diski kwa mara ya kwanza inapoendeshwa. |
| **Jukwaa linalotumika** | Windows 11, toleo la 24H2 (muundo wa 26100) au toleo jipya zaidi; SDK pia inatumia macOS na Linux kwenye usanifu unaotumika. Tazama [marejeleo ya SDK ya Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) kwa maelezo ya majukwaa. |
| **Mazingira ya lugha** | Tumia mazingira ya lugha ya wimbo uliochagua: **Python 3.11–3.14**, **Node.js 22 au toleo jipya zaidi**, au **.SDK ya NET 10**. |
| **Iliyokamilishwa** | [Sehemu ya 5: Mawakala Binafsi](part5-single-agents.md) na [Sehemu ya 6: Mitiririko ya Kazi ya Mawakala Wengi](part6-multi-agent-workflows.md) |

---

## Mazoezi ya Maabara

### Zoezi la 1 - Endesha Mfumo wa Tathmini

Warsha hii inajumuisha mfano kamili wa tathmini unaojaribu wakala wa Foundry Local dhidi ya seti ya data ya marejeo yenye maswali yanayohusiana na Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Usanidi:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Endesha:**
```bash
python foundry-local-eval.py
```

**Kinachotokea:**
1. Huunganisha na Foundry Local na kupakia modeli
2. Hufafanua seti ya data ya marejeo yenye visa 5 vya majaribio (Maswali kuhusu bidhaa za Zava)
3. Huendesha matoleo mawili ya vidokezi kwa kila kisa cha jaribio
4. Hupima kila jibu kwa kutumia **ukaguzi unaotegemea kanuni** (urefu, maneno muhimu, umbizo)
5. Hupima kila jibu kwa kutumia **LLM kama mtathmini** (modeli ileile hupima ubora kwa alama ya 1–5)
6. Huchapisha jedwali la alama linalolinganisha matoleo yote mawili ya kidokezi

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Usanidi:**
```bash
cd javascript
npm install
```

**Endesha:**
```bash
node foundry-local-eval.mjs
```

**Mchakato uleule wa tathmini:** seti ya data ya marejeo, uendeshaji wa vidokezi viwili, upimaji unaotegemea kanuni + LLM, jedwali la alama.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Usanidi:**
```bash
cd csharp
dotnet restore
```

**Endesha:**
```bash
dotnet run eval
```

**Mchakato uleule wa tathmini:** seti ya data ya marejeo, uendeshaji wa vidokezi viwili, upimaji unaotegemea kanuni + LLM, jedwali la alama.

</details>

---

### Zoezi la 2 - Elewa Seti ya Data ya Marejeo

Chunguza visa vya majaribio vilivyofafanuliwa kwenye mfano wa tathmini. Kila kisa cha jaribio kina:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Maswali ya kuzingatia:**
1. Kwa nini thamani zinazotarajiwa ni **maneno muhimu** badala ya sentensi kamili?
2. Unahitaji visa vingapi vya majaribio ili tathmini iwe ya kuaminika?
3. Ungeongeza aina zipi kwa programu yako mwenyewe?

---

### Zoezi la 3 - Elewa Upimaji Unaotegemea Kanuni dhidi ya LLM kama Mtathmini

Mfumo wa tathmini unatumia **tabaka mbili za upimaji**:

#### Ukaguzi Unaotegemea Kanuni (wa haraka na wenye matokeo thabiti)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM kama Mtathmini (wa kina na wa ubora)

Modeli ileile ya ndani hutumika kama mtathmini kwa kutumia rubriki iliyopangwa:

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

**Maswali ya kuzingatia:**
1. Ni lini ungeamini ukaguzi unaotegemea kanuni zaidi kuliko LLM kama mtathmini?
2. Je, modeli inaweza kutathmini matokeo yake yenyewe kwa kutegemewa? Kuna vikwazo gani?
3. Hii inalinganishwaje na mtindo wa wakala wa Kihariri kutoka Sehemu ya 7?

---

### Zoezi la 4 - Linganisha Matoleo ya Vidokezi

Mfano huu huendesha **matoleo mawili ya vidokezi** kwa kutumia visa vilevile vya majaribio:

| Toleo | Mtindo wa Kidokezi cha Mfumo |
|---------|-------------------|
| **Msingi** | Jumla: “Wewe ni msaidizi mwenye manufaa” |
| **Maalumu** | Yenye maelezo: “Wewe ni mtaalamu wa Zava DIY anayependekeza bidhaa mahususi na kutoa mwongozo wa hatua kwa hatua” |

Baada ya kuendesha, utaona jedwali la alama kama hili:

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

Nambari hizi ni za kuonyesha mfano, si matokeo yanayotarajiwa. Ikiwa mtathmini atarudisha nambari ya JSON kutoka 1 hadi 5 badala ya kitu kilichoombwa, mifano huhifadhi alama bila maelezo ya sababu. Pia huweka alama kwenye jibu lisilo la JSON lenye alama moja iliyopewa lebo au alama iliyo kwenye mstari wake wa kwanza. Majibu mengine batili husimamisha tathmini badala ya kubuni alama. Kukamilika kwa uendeshaji mmoja hakuhakikishi kuwa uendeshaji wa baadaye utakamilika au utatoa alama zilezile. Alama si uthibitisho wa usahihi wa ukweli, kwa hiyo kagua majibu na uyalinganishe na marejeleo yanayoaminika.

**Mazoezi:**
1. Endesha tathmini na uandike alama za kila toleo
2. Badilisha kidokezi maalumu kiwe na maelezo mahususi zaidi. Je, alama inaongezeka?
3. Ongeza toleo la tatu la kidokezi na ulinganishe matoleo yote matatu.
4. Jaribu kubadilisha jina linganishi la modeli (k.m. `phi-4-mini` dhidi ya `phi-3.5-mini`) na ulinganishe matokeo.

---

### Zoezi la 5 - Tumia Tathmini kwa Wakala Wako Mwenyewe

Tumia mfumo wa tathmini kama kiolezo cha mawakala wako mwenyewe:

1. **Fafanua seti yako ya data ya marejeo**: andika visa 5 hadi 10 vya majaribio vyenye maneno muhimu yanayotarajiwa.
2. **Andika kidokezi cha mfumo wako**: maelekezo ya wakala unayotaka kuyajaribu.
3. **Endesha tathmini**: pata alama za msingi.
4. **Fanya marudio**: rekebisha kidokezi, endesha tena na ulinganishe.
5. **Weka kizingiti**: k.m. “usisambaze ikiwa alama ya jumla iko chini ya 0.75”.

---

### Zoezi la 6 - Uhusiano na Mtindo wa Kihariri wa Zava

Angalia tena wakala wa Kihariri wa Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Hii ni **dhana ileile** kama LLM kama mtathmini ya Sehemu ya 8, lakini imejumuishwa kwenye mchakato wa uzalishaji badala ya mkusanyiko wa majaribio ya nje ya mtiririko. Mitindo yote miwili:

- Hutumia matokeo ya JSON yaliyopangwa kutoka kwa modeli.
- Hutumia vigezo vya ubora vilivyofafanuliwa kwenye kidokezi cha mfumo.
- Hufanya uamuzi wa kufaulu/au kufeli.

**Tofauti:** Kihariri huendeshwa kwenye mazingira ya uzalishaji (kwa kila ombi). Mfumo wa tathmini huendeshwa wakati wa uendelezaji (kabla ya kusambaza).

---

## Mambo Muhimu ya Kukumbuka

| Dhana | Jambo la Kukumbuka |
|---------|----------|
| **Seti za data za marejeo** | Panga visa vya majaribio mapema; hivyo ndivyo majaribio yako ya kurudi nyuma kwa AI |
| **Ukaguzi unaotegemea kanuni** | Wa haraka, wenye matokeo thabiti, na hubaini hitilafu zilizo wazi (urefu, maneno muhimu, umbizo) |
| **LLM kama mtathmini** | Upimaji wa ubora wa kina kwa kutumia modeli ileile ya ndani |
| **Ulinganisho wa vidokezi** | Endesha matoleo mengi dhidi ya mkusanyiko uleule wa majaribio ili kuchagua bora zaidi |
| **Faida ya kutumia kifaa chako** | Tathmini zote huendeshwa ndani ya kifaa: hakuna gharama za API, hakuna vikomo vya kasi, na hakuna data inayotoka kwenye mashine yako |
| **Tathmini kabla ya kusambaza** | Weka viwango vya ubora na zuia matoleo yasitolewe ikiwa alama za tathmini hazijafikia kiwango |

---

## Hatua Zinazofuata

- **Panua**: Ongeza visa na aina zaidi za majaribio kwenye seti yako ya data ya marejeo.
- **Fanya otomatiki**: Jumuisha tathmini kwenye mchakato wako wa CI/CD.
- **Watathmini wa hali ya juu**: Tumia modeli kubwa zaidi kama mtathmini unapojaribu matokeo ya modeli ndogo.
- **Fuatilia baada ya muda**: Hifadhi matokeo ya tathmini ili kulinganisha matoleo mbalimbali ya vidokezi na modeli.

---

## Maabara Inayofuata

Endelea na [Sehemu ya 9: Unukuzi wa Sauti kwa Whisper](part9-whisper-voice-transcription.md) ili kuchunguza ubadilishaji wa sauti kuwa maandishi kwenye kifaa kwa kutumia SDK ya Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->