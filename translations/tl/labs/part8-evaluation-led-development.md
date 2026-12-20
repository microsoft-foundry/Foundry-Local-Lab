![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagi 8: Pagbuo Batay sa Ebalwasyon gamit ang Foundry Local

> **Layunin:** Bumuo ng balangkas ng ebalwasyon na sistematikong sumusubok at nagbibigay ng marka sa iyong mga AI agent. Gamitin ang parehong lokal na modelo bilang agent na sinusubukan at bilang tagahatol, para may kumpiyansa kang umulit sa mga prompt bago ilabas ang mga ito.

## Bakit Pagbuo Batay sa Ebalwasyon?

Kapag bumubuo ng mga AI agent, hindi sapat ang sabihing “mukhang tama naman.” **pagbuo batay sa ebalwasyon** itinuturing ang mga output ng agent na parang code: sumusulat ka muna ng mga test, sinusukat ang kalidad, at inilalabas lamang kapag naabot ng mga marka ang itinakdang hangganan.

Sa Zava Creative Writer (Bahagi 7), ang **Editor agent** ay nagsisilbi nang magaan na tagasuri; nagpapasya ito kung tatanggapin (ACCEPT) o babaguhin (REVISE) ang output. Ginagawang pormal ng lab na ito ang paraang iyon bilang isang nauulit na balangkas ng ebalwasyon na maaari mong gamitin sa anumang agent o pipeline.

| Suliranin | Solusyon |
|---------|----------|
| Palihim na nakasisira ng kalidad ang mga pagbabago sa prompt | **Golden dataset** ang nakakahuli sa mga regression |
| Pagkiling sa “gumagana sa isang halimbawa” | **Maramihang test case** ang naglalantad ng mga edge case |
| Subhetibong pagtatasa ng kalidad | **Pagmamarka batay sa mga panuntunan + LLM bilang tagahatol** ang nagbibigay ng mga numero |
| Walang paraan para paghambingin ang mga bersyon ng prompt | **Magkatabing pagpapatakbo ng ebalwasyon** na may pinagsama-samang mga marka |

---

## Mahahalagang Konsepto

### 1. Mga Golden Dataset

Ang **golden dataset** ay isang piniling kalipunan ng mga test case na may alam nang inaasahang output. Kabilang sa bawat test case ang:

- **Input**: Ang prompt o tanong na ipapadala sa agent
- **Inaasahang output**: Ang dapat lamanin ng tama o de-kalidad na tugon (mga keyword, estruktura, katotohanan)
- **Kategorya**: Pagpapangkat para sa pag-uulat (hal. “katumpakan ng mga katotohanan,” “tono,” “pagiging kumpleto”)

### 2. Mga Pagsusuring Batay sa Panuntunan

Mabilis at deterministikong mga pagsusuri na hindi nangangailangan ng LLM:

| Pagsusuri | Sinusubok Nito |
|-------|--------------|
| **Mga hangganan ng haba** | Hindi masyadong maikli ang tugon (pabaya) o masyadong mahaba (paligoy-ligoy) |
| **Mga kinakailangang keyword** | Binabanggit sa tugon ang mga inaasahang termino o entity |
| **Pagpapatunay ng format** | Napoproseso ang JSON, at naroon ang mga Markdown header |
| **Ipinagbabawal na nilalaman** | Walang inimbentong pangalan ng brand at walang pagbanggit sa mga kakompetensiya |

### 3. LLM Bilang Tagahatol

Gamitin ang **parehong lokal na modelo** para markahan ang sarili nitong mga output (o ang mga output mula sa ibang bersyon ng prompt). Natatanggap ng tagahatol ang:

- Ang orihinal na tanong
- Ang tugon ng agent
- Pamantayan sa pagmamarka

At nagbabalik ito ng nakabalangkas na marka. Katulad ito ng paraan ng Editor mula sa Bahagi 7, pero sistematikong inilalapat sa isang hanay ng mga test.

### 4. Siklo ng Pag-ulit na Ginagabayan ng Ebalwasyon

![Siklo ng pag-ulit na ginagabayan ng ebalwasyon](../../../images/eval-loop-flowchart.svg)

---

## Mga Kinakailangan

| Kinakailangan | Mga Detalye |
|-------------|---------|
| **Foundry Local SDK** | Direktang ginagamit ng mga sample ang SDK; opsyonal ang pag-install ng Foundry Local CLI. Dina-download nila ang mga ito `phi-3.5-mini` kung wala pa ang mga ito sa cache, kaya tiyaking may internet access at sapat na espasyo sa disk sa unang pagtakbo. |
| **Sinusuportahang platform** | Windows 11, bersyon 24H2 (build 26100) o mas bago; sinusuportahan din ng SDK ang macOS at Linux sa mga sinusuportahang arkitektura. Tingnan ang [sanggunian para sa Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) para sa mga detalye tungkol sa mga platform. |
| **Runtime ng wika** | Gamitin ang runtime para sa track na pinili mo: **Python 3.11–3.14**, **Node.js 22 o mas bago**, o ang **..NET 10 SDK**. |
| **Nakumpleto na** | [Bahagi 5: Mga Iisang Agent](part5-single-agents.md) at [Bahagi 6: Mga Workflow na Maramihang Agent](part6-multi-agent-workflows.md) |

---

## Mga Pagsasanay sa Lab

### Pagsasanay 1 - Patakbuhin ang Balangkas ng Ebalwasyon

May kasamang kumpletong sample ng ebalwasyon ang workshop na sumusubok sa isang Foundry Local agent gamit ang golden dataset ng mga tanong tungkol sa Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Pag-setup:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Pagpapatakbo:**
```bash
python foundry-local-eval.py
```

**Mga mangyayari:**
1. Kumokonekta sa Foundry Local at nilo-load ang modelo
2. Nagtatakda ng golden dataset na may 5 test case (mga tanong tungkol sa mga produkto ng Zava)
3. Nagpapatakbo ng dalawang bersyon ng prompt sa bawat test case
4. Minamarkahan ang bawat tugon gamit ang **mga pagsusuring batay sa panuntunan** (haba, mga keyword, format)
5. Minamarkahan ang bawat tugon gamit ang **LLM bilang tagahatol** (ang parehong modelo ang nagmamarka ng kalidad mula 1–5)
6. Nagpi-print ng scorecard para paghambingin ang dalawang bersyon ng prompt

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Pag-setup:**
```bash
cd javascript
npm install
```

**Pagpapatakbo:**
```bash
node foundry-local-eval.mjs
```

**Parehong pipeline ng ebalwasyon:** golden dataset, dalawang pagpapatakbo ng prompt, pagmamarka batay sa panuntunan + LLM, scorecard.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Pag-setup:**
```bash
cd csharp
dotnet restore
```

**Pagpapatakbo:**
```bash
dotnet run eval
```

**Parehong pipeline ng ebalwasyon:** golden dataset, dalawang pagpapatakbo ng prompt, pagmamarka batay sa panuntunan + LLM, scorecard.

</details>

---

### Pagsasanay 2 - Unawain ang Golden Dataset

Suriin ang mga test case na itinakda sa sample ng ebalwasyon. Taglay ng bawat test case ang:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Mga tanong na dapat isaalang-alang:**
1. Bakit mga **keyword** ang mga inaasahang halaga sa halip na buong pangungusap?
2. Ilang test case ang kailangan mo para sa maaasahang ebalwasyon?
3. Anong mga kategorya ang idaragdag mo para sa sarili mong aplikasyon?

---

### Pagsasanay 3 - Unawain ang Pagmamarka Batay sa Panuntunan kumpara sa LLM Bilang Tagahatol

Gumagamit ang balangkas ng ebalwasyon ng **dalawang patong ng pagmamarka**:

#### Mga Pagsusuring Batay sa Panuntunan (mabilis at deterministiko)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM Bilang Tagahatol (masalimuot at kwalitatibo)

Gumaganap bilang tagahatol ang parehong lokal na modelo gamit ang nakabalangkas na rubrik:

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

**Mga tanong na dapat isaalang-alang:**
1. Kailan mo pagtitiwalaan ang mga pagsusuring batay sa panuntunan kaysa sa LLM bilang tagahatol?
2. Maaasahan bang hatulan ng isang modelo ang sarili nitong output? Ano ang mga limitasyon nito?
3. Paano ito maihahambing sa paraan ng Editor agent mula sa Bahagi 7?

---

### Pagsasanay 4 - Paghambingin ang mga Bersyon ng Prompt

Pinapatakbo ng sample ang **dalawang bersyon ng prompt** sa parehong mga test case:

| Bersyon | Estilo ng System Prompt |
|---------|-------------------|
| **Batayan** | Pangkalahatan: “Isa kang matulunging assistant” |
| **Espesyalisado** | Detalyado: “Isa kang eksperto sa Zava DIY na nagrerekomenda ng mga partikular na produkto at nagbibigay ng sunod-sunod na gabay” |

Pagkatapos patakbuhin ito, makakakita ka ng scorecard na gaya nito:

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

Mga halimbawang bilang lamang ang mga ito, hindi inaasahang resulta. Kung JSON na numero mula 1 hanggang 5 ang ibalik ng tagahatol sa halip na ang hiniling na object, itinatala ng mga sample ang marka nang walang paliwanag. Minamarkahan din ng mga ito ang tugong hindi JSON na may iisang markang may label o markang nasa unang linya. Itinitigil naman ng ibang di-wastong tugon ang ebalwasyon sa halip na mag-imbento ng marka. Hindi ginagarantiya ng matagumpay na pagpapatakbo na matatapos o magbibigay ng kaparehong mga marka ang susunod na pagpapatakbo. Hindi patunay ng katumpakan ng mga katotohanan ang mga marka, kaya siyasatin ang mga tugon at ihambing ang mga ito sa mga mapagkakatiwalaang sanggunian.

**Mga Pagsasanay:**
1. Patakbuhin ang ebalwasyon at itala ang mga marka para sa bawat bersyon
2. Baguhin para maging mas espesipiko pa ang espesyalisadong prompt. Gaganda ba ang marka?
3. Magdagdag ng ikatlong bersyon ng prompt at paghambingin ang tatlo.
4. Subukang baguhin ang alyas ng modelo (hal. `phi-4-mini` kumpara sa `phi-3.5-mini`) at paghambingin ang mga resulta.

---

### Pagsasanay 5 - Ilapat ang Ebalwasyon sa Sarili Mong Agent

Gamitin ang balangkas ng ebalwasyon bilang template para sa sarili mong mga agent:

1. **Tukuyin ang golden dataset mo**: sumulat ng 5 hanggang 10 test case na may mga inaasahang keyword.
2. **Isulat ang system prompt mo**: ang mga tagubilin sa agent na gusto mong subukan.
3. **Patakbuhin ang ebalwasyon**: at kunin ang mga panimulang marka.
4. **Ulitin**: baguhin ang prompt, patakbuhin muli, at paghambingin ang mga resulta.
5. **Magtakda ng hangganan**: hal. “huwag ilabas kapag mas mababa sa 0.75 ang pinagsamang marka.”

---

### Pagsasanay 6 - Kaugnayan sa Paraan ng Zava Editor

Balikan ang Editor agent ng Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Ito ang **kaparehong konsepto** ng LLM bilang tagahatol sa Bahagi 8, pero nakapaloob ito sa pipeline ng produksyon sa halip na sa offline na hanay ng mga test. Magkapareho ang dalawang paraang ito sa mga sumusunod:

- Gumagamit ng nakabalangkas na JSON output mula sa modelo.
- Naglalapat ng pamantayan sa kalidad na tinukoy sa system prompt.
- Nagpapasya kung pumasa/o bumagsak.

**Ang pagkakaiba:** Tumatakbo sa produksyon ang editor (sa bawat kahilingan). Tumatakbo naman ang balangkas ng ebalwasyon habang gumagawa (bago mo ilabas ang produkto).

---

## Mahahalagang Puntos

| Konsepto | Pangunahing Punto |
|---------|----------|
| **Mga golden dataset** | Maagang pumili ng mga test case; magsisilbi ang mga ito bilang mga regression test para sa AI |
| **Mga pagsusuring batay sa panuntunan** | Mabilis at deterministiko, at nakakahuli ng mga halatang pagkabigo (haba, mga keyword, format) |
| **LLM bilang tagahatol** | Masalimuot na pagmamarka ng kalidad gamit ang parehong lokal na modelo |
| **Paghahambing ng mga prompt** | Magpatakbo ng maraming bersyon sa parehong hanay ng mga test para mapili ang pinakamahusay |
| **Bentahe ng pagpapatakbo sa device** | Lokal na isinasagawa ang lahat ng ebalwasyon: walang bayad sa API, walang limitasyon sa rate, at walang datos na lumalabas sa iyong makina |
| **Ebalwasyon bago ilabas** | Magtakda ng mga hangganan sa kalidad at ibatay sa mga marka ng ebalwasyon ang pag-apruba sa mga release |

---

## Mga Susunod na Hakbang

- **Palawakin**: Magdagdag ng higit pang mga test case at kategorya sa golden dataset mo.
- **I-automate**: Isama ang ebalwasyon sa pipeline mo ng CI/CD.
- **Mga advanced na tagahatol**: Gumamit ng mas malaking modelo bilang tagahatol habang sinusubukan ang output ng mas maliit na modelo.
- **Subaybayan sa paglipas ng panahon**: I-save ang mga resulta ng ebalwasyon para maihambing ang iba’t ibang bersyon ng prompt at modelo.

---

## Susunod na Lab

Magpatuloy sa [Bahagi 9: Pag-transcribe ng Boses gamit ang Whisper](part9-whisper-voice-transcription.md) para tuklasin ang speech-to-text sa device gamit ang Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->