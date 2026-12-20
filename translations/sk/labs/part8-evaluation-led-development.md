![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Časť 8: Vývoj riadený hodnotením s Foundry Local

> **Cieľ:** Vytvorte hodnotiaci rámec, ktorý systematicky testuje a boduje vašich agentov AI. Použite rovnaký lokálny model ako testovaného agenta aj hodnotiteľa, aby ste mohli s istotou iterovať nad promptmi ešte pred nasadením.

## Prečo vývoj riadený hodnotením?

Pri vytváraní agentov AI nestačí, že „to vyzerá celkom dobre“. **Vývoj riadený hodnotením** považuje výstupy agentov za kód: najprv napíšete testy, zmeriate kvalitu a produkt nasadíte až po dosiahnutí stanovenej hranice skóre.

V projekte Zava Creative Writer (časti 7), **agent Editor** už funguje ako jednoduchý hodnotiteľ: rozhoduje, či výstup prijme alebo ho treba upraviť. Toto laboratórne cvičenie formalizuje tento vzor do opakovateľného hodnotiaceho rámca, ktorý môžete použiť s ľubovoľným agentom alebo procesom.

| Problém | Riešenie |
|---------|----------|
| Zmeny promptu nenápadne zhoršujú kvalitu | **Referenčná množina** odhaľuje regresie |
| Skreslenie „funguje na jednom príklade“ | **Viacero testovacích prípadov** odhaľuje okrajové prípady |
| Subjektívne hodnotenie kvality | **Bodovanie založené na pravidlách + LLM ako hodnotiteľ** prináša číselné výsledky |
| Nedá sa porovnať viacero verzií promptu | **Porovnávacie hodnotiace behy** s celkovými skóre |

---

## Kľúčové pojmy

### 1. Referenčné množiny

Referenčná množina **je vybraná množina testovacích prípadov so známymi očakávanými výstupmi. Každý testovací prípad obsahuje:** Referenčná množina

- **Vstup**: Prompt alebo otázka, ktoré sa odošlú agentovi
- **Očakávaný výstup**: Čo by mala obsahovať správna alebo kvalitná odpoveď (kľúčové slová, štruktúra, fakty)
- **Kategória**: Zoskupenie na účely tvorby prehľadov (napr. „faktická presnosť“, „tón“, „úplnosť“)

### 2. Kontroly založené na pravidlách

Rýchle, deterministické kontroly, ktoré nevyžadujú LLM:

| Kontrola | Čo testuje |
|-------|--------------|
| **Rozsah dĺžky** | Odpoveď nie je príliš krátka (odbytá) ani príliš dlhá (rozvláčna) |
| **Povinné kľúčové slová** | Odpoveď spomína očakávané výrazy alebo entity |
| **Overenie formátu** | JSON sa dá parsovať, hlavičky Markdownu sú prítomné |
| **Zakázaný obsah** | Žiadne vymyslené názvy značiek ani zmienky o konkurentoch |

### 3. LLM ako hodnotiteľ

Použite **ten istý lokálny model** na hodnotenie vlastných výstupov (alebo výstupov z inej verzie promptu). Hodnotiteľ dostane:

- Pôvodnú otázku
- Odpoveď agenta
- Kritériá hodnotenia

A vráti štruktúrované skóre. Ide o obdobu vzoru s agentom Editor z časti 7, ktorý sa však systematicky uplatňuje v celej testovacej sade.

### 4. Cyklus iterácie riadený hodnotením

![Cyklus iterácie riadený hodnotením](../../../images/eval-loop-flowchart.svg)

---

## Požiadavky

| Požiadavka | Podrobnosti |
|-------------|---------|
| **Foundry Local SDK** | Ukážky používajú priamo SDK; inštalácia Foundry Local CLI je voliteľná. Modely sa stiahnu `phi-3.5-mini` ak ešte nie sú uložené vo vyrovnávacej pamäti, preto pri prvom spustení zabezpečte prístup na internet a dostatok miesta na disku. |
| **Podporovaná platforma** | Windows 11, verzia 24H2 (zostava 26100) alebo novšia; SDK podporuje aj macOS a Linux na podporovaných architektúrach. Pozrite si [referenčnú príručku Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) s podrobnosťami o platformách. |
| **Jazykové prostredie** | Použite prostredie pre zvolenú cestu: **Python 3.11–3.14**, **Node.js 22 alebo novší**, alebo **.NET 10 SDK**. |
| **Dokončené** | [Časť 5: Samostatní agenti](part5-single-agents.md) a [Časť 6: Pracovné postupy s viacerými agentmi](part6-multi-agent-workflows.md) |

---

## Laboratórne cvičenia

### Cvičenie 1 – Spustenie hodnotiaceho rámca

Súčasťou workshopu je úplná ukážka hodnotenia, ktorá testuje agenta Foundry Local na referenčnej množine otázok o produktoch Zava pre domácich majstrov.

<details>
<summary><strong>🐍 Python</strong></summary>

**Nastavenie:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Spustenie:**
```bash
python foundry-local-eval.py
```

**Čo sa deje:**
1. Pripojí sa k Foundry Local a načíta model
2. Definuje referenčnú množinu s 5 testovacími prípadmi (otázky o produktoch Zava)
3. Spustí dve verzie promptu pre každý testovací prípad
4. Ohodnotí každú odpoveď pomocou **kontrol založených na pravidlách** (dĺžka, kľúčové slová, formát)
5. Ohodnotí každú odpoveď pomocou **LLM ako hodnotiteľa** (ten istý model hodnotí kvalitu známkou 1 až 5)
6. Vypíše hodnotiacu tabuľku porovnávajúcu obe verzie promptu

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Nastavenie:**
```bash
cd javascript
npm install
```

**Spustenie:**
```bash
node foundry-local-eval.mjs
```

**Rovnaký hodnotiaci proces:** referenčná množina, dva behy s promptmi, bodovanie založené na pravidlách a pomocou LLM, hodnotiaca tabuľka.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Nastavenie:**
```bash
cd csharp
dotnet restore
```

**Spustenie:**
```bash
dotnet run eval
```

**Rovnaký hodnotiaci proces:** referenčná množina, dva behy s promptmi, bodovanie založené na pravidlách a pomocou LLM, hodnotiaca tabuľka.

</details>

---

### Cvičenie 2 – Pochopenie referenčnej množiny

Preskúmajte testovacie prípady definované v ukážke hodnotenia. Každý testovací prípad obsahuje:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Otázky na zamyslenie:**
1. Prečo sú očakávané hodnoty **kľúčové slová** namiesto celých viet?
2. Koľko testovacích prípadov potrebujete na spoľahlivé hodnotenie?
3. Aké kategórie by ste pridali pre vlastnú aplikáciu?

---

### Cvičenie 3 – Pochopenie bodovania založeného na pravidlách a pomocou LLM ako hodnotiteľa

Hodnotiaci rámec používa **dve vrstvy bodovania**:

#### Kontroly založené na pravidlách (rýchle, deterministické)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM ako hodnotiteľ (nuansované, kvalitatívne)

Ten istý lokálny model funguje ako hodnotiteľ podľa štruktúrovanej rubriky:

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

**Otázky na zamyslenie:**
1. Kedy by ste viac dôverovali kontrolám založeným na pravidlách než LLM ako hodnotiteľovi?
2. Dokáže model spoľahlivo hodnotiť vlastný výstup? Aké sú obmedzenia?
3. Ako sa to porovnáva so vzorom agenta Editor z časti 7?

---

### Cvičenie 4 – Porovnanie verzií promptu

Ukážka spúšťa **dve verzie promptu** pre rovnaké testovacie prípady:

| Verzia | Štýl systémového promptu |
|---------|-------------------|
| **Základná** | Všeobecná: „Si užitočný asistent“ |
| **Špecializovaná** | Podrobná: „Si odborník na produkty Zava pre domácich majstrov, ktorý odporúča konkrétne produkty a poskytuje pokyny krok za krokom“ |

Po spustení sa zobrazí hodnotiaca tabuľka, napríklad:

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

Tieto čísla sú len ilustračné a nejde o očakávané výsledky. Ak hodnotiteľ namiesto požadovaného objektu vráti číselnú hodnotu JSON od 1 do 5, ukážky zaznamenajú skóre bez zdôvodnenia. Označia aj odpoveď, ktorá nie je vo formáte JSON a obsahuje jedno označené skóre alebo skóre na prvom riadku. Iné neplatné odpovede zastavia hodnotenie, namiesto toho, aby sa skóre vymýšľalo. Dokončený beh nezaručuje, že sa neskorší beh dokončí alebo dosiahne rovnaké skóre. Skóre nie je dôkazom faktickej správnosti, preto si prezrite odpovede a porovnajte ich s dôveryhodnými zdrojmi.

**Cvičenia:**
1. Spustite hodnotenie a zaznamenajte skóre každej verzie
2. Upravte špecializovaný prompt tak, aby bol ešte konkrétnejší. Zlepší sa skóre?
3. Pridajte tretiu verziu promptu a porovnajte všetky tri.
4. Skúste zmeniť alias modelu (napr. `phi-4-mini` oproti `phi-3.5-mini`) a porovnajte výsledky.

---

### Cvičenie 5 – Použitie hodnotenia na vlastného agenta

Použite hodnotiaci rámec ako šablónu pre vlastných agentov:

1. **Definujte referenčnú množinu**: napíšte 5 až 10 testovacích prípadov s očakávanými kľúčovými slovami.
2. **Napíšte systémový prompt**: pokyny pre agenta, ktoré chcete otestovať.
3. **Spustite hodnotenie**: získajte základné skóre.
4. **Iterujte**: upravte prompt, znova ho spustite a porovnajte výsledky.
5. **Nastavte hranicu**: napr. „nenasadzujte, ak je kombinované skóre nižšie ako 0,75“.

---

### Cvičenie 6 – Súvislosť so vzorom Zava Editor

Vráťte sa k agentovi Editor v projekte Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Ide o **rovnaký koncept** ako LLM ako hodnotiteľ v časti 8, ale zabudovaný do produkčného procesu namiesto offline testovacej sady. Oba vzory:

- Používajú štruktúrovaný výstup JSON z modelu.
- Uplatňujú kritériá kvality definované v systémovom prompte.
- Rozhodujú, či výstup prejde/alebo neprejde.

**Rozdiel:** Editor beží v produkcii (pri každej požiadavke). Hodnotiaci rámec sa používa pri vývoji (pred nasadením).

---

## Kľúčové poznatky

| Pojem | Zhrnutie |
|---------|----------|
| **Referenčné množiny** | Vytvorte testovacie prípady včas; sú to vaše regresné testy pre AI |
| **Kontroly založené na pravidlách** | Sú rýchle, deterministické a zachytávajú zjavné zlyhania (dĺžka, kľúčové slová, formát) |
| **LLM ako hodnotiteľ** | Nuansované hodnotenie kvality pomocou toho istého lokálneho modelu |
| **Porovnávanie promptov** | Spustite viacero verzií na rovnakej testovacej sade a vyberte najlepšiu |
| **Výhoda lokálneho zariadenia** | Všetky hodnotiace behy prebiehajú lokálne: bez poplatkov za API, bez obmedzení počtu požiadaviek a bez odosielania údajov mimo vášho zariadenia |
| **Vyhodnotenie pred nasadením** | Nastavte hranice kvality a podmieňte vydania výsledkami hodnotenia |

---

## Ďalšie kroky

- **Rozšírte**: Pridajte do referenčnej množiny ďalšie testovacie prípady a kategórie.
- **Automatizujte**: Integrujte hodnotenie do svojho kanála CI/CD.
- **Pokročilí hodnotitelia**: Pri testovaní výstupu menšieho modelu použite ako hodnotiteľa väčší model.
- **Sledujte vývoj v čase**: Ukladajte výsledky hodnotenia a porovnávajte rôzne verzie promptov a modelov.

---

## Ďalšie laboratórne cvičenie

Pokračujte na [Časť 9: Prepis hlasu pomocou Whisper](part9-whisper-voice-transcription.md) a preskúmajte prevod reči na text priamo v zariadení pomocou Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->