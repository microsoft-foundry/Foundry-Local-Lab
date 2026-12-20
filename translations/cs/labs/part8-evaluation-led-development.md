![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Část 8: Vývoj založený na vyhodnocování s Foundry Local

> **Cíl:** Vytvořte rámec pro vyhodnocování, který systematicky testuje a hodnotí vaše agenty AI. Jako testovaný agent i hodnotitel přitom používá stejný místní model, takže můžete s jistotou iterovat nad prompty ještě před nasazením.

## Proč vývoj založený na vyhodnocování?

Při vytváření agentů AI nestačí, že „to vypadá zhruba správně“. **Vývoj založený na vyhodnocování** přistupuje k výstupům agentů jako ke kódu: nejprve napíšete testy, změříte kvalitu a nasadíte až tehdy, když skóre dosáhne stanovené hranice.

V příběhu Zava Creative Writer (části 7)už **agent Editor** funguje jako jednoduchý hodnotitel; rozhoduje, zda výsledek PŘIJMOUT, nebo UPRAVIT. Tento praktický úkol formalizuje tento vzor do opakovatelného rámce pro vyhodnocování, který můžete použít u libovolného agenta nebo kanálu zpracování.

| Problém | Řešení |
|---------|----------|
| Změny promptů nenápadně zhoršují kvalitu | **Zlatá testovací sada** odhalí regrese |
| Zkreslení ve prospěch „funguje na jednom příkladu“ | **Více testovacích případů** odhalí okrajové případy |
| Subjektivní posuzování kvality | **Pravidlové kontroly + hodnocení LLM** poskytnou číselné výsledky |
| Chybí způsob, jak porovnávat varianty promptů | **Souběžná vyhodnocení** s celkovým skóre |

---

## Klíčové pojmy

### 1. Zlaté testovací sady

Zlatá testovací sada **je pečlivě sestavená kolekce testovacích případů se známými očekávanými výstupy. Každý testovací případ obsahuje:** je pečlivě sestavená kolekce testovacích případů se známými očekávanými výstupy. Každý testovací případ obsahuje:

- **Vstup**: Prompt nebo otázku, kterou agentovi odešlete
- **Očekávaný výstup**: Co by měla obsahovat správná nebo kvalitní odpověď (klíčová slova, strukturu, fakta)
- **Kategorie**: Skupinu pro tvorbu sestav (např. „faktická přesnost“, „tón“, „úplnost“)

### 2. Pravidlové kontroly

Rychlé, deterministické kontroly, které nevyžadují LLM:

| Kontrola | Co testuje |
|-------|--------------|
| **Meze délky** | Odpověď není příliš krátká (odbytá) ani příliš dlouhá (rozvláčná) |
| **Požadovaná klíčová slova** | Odpověď zmiňuje očekávané výrazy nebo entity |
| **Ověření formátu** | JSON lze parsovat, jsou přítomné nadpisy Markdown |
| **Zakázaný obsah** | Žádné vymyšlené názvy značek ani zmínky o konkurenci |

### 3. LLM jako hodnotitel

Použijte **stejný místní model** k hodnocení jeho vlastních výstupů (nebo výstupů z jiné varianty promptu). Hodnotitel obdrží:

- Původní otázku
- Odpověď agenta
- Kritéria hodnocení

A vrátí strukturované skóre. Jde o obdobu vzoru agenta Editor z části 7, která se však systematicky uplatňuje na celou testovací sadu.

### 4. Iterační cyklus řízený vyhodnocováním

![Iterační cyklus řízený vyhodnocováním](../../../images/eval-loop-flowchart.svg)

---

## Požadavky

| Požadavek | Podrobnosti |
|-------------|---------|
| **Foundry Local SDK** | Ukázky používají přímo SDK; instalace rozhraní CLI Foundry Local je volitelná. Stahují model, `phi-3.5-mini` pokud ještě není uložený v mezipaměti, proto při prvním spuštění zajistěte přístup k internetu a dostatek místa na disku. |
| **Podporovaná platforma** | Windows 11, verze 24H2 (sestavení 26100) nebo novější; SDK podporuje také macOS a Linux na podporovaných architekturách. Podrobnosti o platformách najdete v [referenční příručce k Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) . |
| **Jazykové prostředí** | Použijte prostředí odpovídající zvolené variantě: **Python 3.11–3.14**, **Node.js 22 nebo novější**, nebo **.SDK NET 10**. |
| **Dokončené části** | [Část 5: Samostatní agenti](part5-single-agents.md) a [Část 6: Pracovní postupy s více agenty](part6-multi-agent-workflows.md) |

---

## Praktická cvičení

### Cvičení 1 – Spusťte rámec pro vyhodnocování

Workshop obsahuje kompletní ukázku vyhodnocování, která testuje agenta Foundry Local na zlaté testovací sadě otázek o kutilství od Zava.

<details>
<summary><strong>🐍 Python</strong></summary>

**Nastavení:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Spuštění:**
```bash
python foundry-local-eval.py
```

**Co se stane:**
1. Připojí se k Foundry Local a načte model
2. Definuje zlatou testovací sadu s 5 testovacími případy (otázky o produktech Zava)
3. Spustí dvě varianty promptu pro každý testovací případ
4. Ohodnotí každou odpověď pomocí **pravidlových kontrol** (délky, klíčových slov, formátu)
5. Ohodnotí každou odpověď pomocí **LLM jako hodnotitele** (kvalitu ohodnotí na stupnici 1–5 tentýž model)
6. Vypíše srovnávací přehled skóre obou variant promptu

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Nastavení:**
```bash
cd javascript
npm install
```

**Spuštění:**
```bash
node foundry-local-eval.mjs
```

**Stejný proces vyhodnocování:** zlatá testovací sada, dva běhy s prompty, pravidlové kontroly + hodnocení LLM, přehled skóre.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Nastavení:**
```bash
cd csharp
dotnet restore
```

**Spuštění:**
```bash
dotnet run eval
```

**Stejný proces vyhodnocování:** zlatá testovací sada, dva běhy s prompty, pravidlové kontroly + hodnocení LLM, přehled skóre.

</details>

---

### Cvičení 2 – Seznamte se se zlatou testovací sadou

Projděte si testovací případy definované v ukázce vyhodnocování. Každý testovací případ obsahuje:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Otázky k zamyšlení:**
1. Proč jsou očekávanými hodnotami **klíčová slova** a ne celé věty?
2. Kolik testovacích případů potřebujete pro spolehlivé vyhodnocení?
3. Jaké kategorie byste přidali pro vlastní aplikaci?

---

### Cvičení 3 – Seznamte se s pravidlovým hodnocením a hodnocením LLM

Rámec pro vyhodnocování používá **dvě vrstvy hodnocení**:

#### Pravidlové kontroly (rychlé, deterministické)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM jako hodnotitel (nuancované, kvalitativní)

Stejný místní model funguje jako hodnotitel a používá strukturovaná kritéria:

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

**Otázky k zamyšlení:**
1. Kdy byste dali přednost pravidlovým kontrolám před hodnocením LLM?
2. Dokáže model spolehlivě hodnotit vlastní výstup? Jaká jsou omezení?
3. Jak se to liší od vzoru agenta Editor z části 7?

---

### Cvičení 4 – Porovnejte varianty promptů

Ukázka spustí **dvě varianty promptu** pro stejné testovací případy:

| Varianta | Styl systémového promptu |
|---------|-------------------|
| **Základní** | Obecný: „Jsi užitečný asistent“ |
| **Specializovaná** | Podrobný: „Jsi odborník na kutilství Zava, který doporučuje konkrétní produkty a poskytuje postupné pokyny“ |

Po spuštění se zobrazí přehled skóre, například:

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

Tato čísla jsou pouze ilustrativní a nepředstavují očekávané výsledky. Pokud hodnotitel vrátí číslo JSON od 1 do 5 místo požadovaného objektu, ukázky zaznamenají skóre bez odůvodnění. Jako skóre také zaznamenají odpověď, která není ve formátu JSON a obsahuje jediné označené skóre nebo skóre na prvním řádku. Ostatní neplatné odpovědi vyhodnocování zastaví, namísto aby si skóre vymýšlely. Dokončený běh nezaručuje, že pozdější běh doběhne nebo vytvoří stejná skóre. Skóre není důkazem faktické přesnosti, proto si odpovědi prohlédněte a porovnejte je s důvěryhodnými zdroji.

**Cvičení:**
1. Spusťte vyhodnocování a zaznamenejte skóre každé varianty
2. Upravte specializovaný prompt tak, aby byl ještě konkrétnější. Zlepší se skóre?
3. Přidejte třetí variantu promptu a porovnejte všechny tři.
4. Zkuste změnit alias modelu (např. `phi-4-mini` oproti `phi-3.5-mini`) a porovnejte výsledky.

---

### Cvičení 5 – Použijte vyhodnocování u vlastního agenta

Použijte rámec pro vyhodnocování jako šablonu pro vlastní agenty:

1. **Definujte zlatou testovací sadu**: napište 5 až 10 testovacích případů s očekávanými klíčovými slovy.
2. **Napište systémový prompt**: pokyny pro agenta, které chcete otestovat.
3. **Spusťte vyhodnocování**: získejte základní skóre.
4. **Iterujte**: upravte prompt, spusťte vyhodnocení znovu a porovnejte výsledky.
5. **Stanovte prahovou hodnotu**: např. „nenasazujte, pokud kombinované skóre nedosáhne 0,75“.

---

### Cvičení 6 – Souvislost se vzorem Editor od Zava

Vraťte se k agentovi Editor z příběhu Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Jde o **stejný koncept** jako LLM jako hodnotitel v části 8, je však začleněn do produkčního kanálu, nikoli do offline testovací sady. Oba vzory:

- Používají strukturovaný výstup modelu ve formátu JSON.
- Uplatňují kritéria kvality definovaná v systémovém promptu.
- Rozhodují o/úspěchu či neúspěchu.

**Rozdíl spočívá v tom, že:** editor běží v produkci (při každém požadavku). Rámec pro vyhodnocování běží během vývoje (před nasazením).

---

## Klíčová shrnutí

| Pojem | Shrnutí |
|---------|----------|
| **Zlaté testovací sady** | Připravte testovací případy včas; slouží jako regresní testy pro AI |
| **Pravidlové kontroly** | Jsou rychlé a deterministické a odhalují zjevná selhání (délka, klíčová slova, formát) |
| **LLM jako hodnotitel** | Nuancované hodnocení kvality pomocí stejného místního modelu |
| **Porovnávání promptů** | Spusťte více variant na stejné testovací sadě a vyberte nejlepší |
| **Výhoda zpracování v zařízení** | Veškeré vyhodnocování probíhá místně: žádné náklady na API, žádné limity požadavků, žádná data neopouštějí váš počítač |
| **Vyhodnoťte před nasazením** | Stanovte prahové hodnoty kvality a podmiňte vydání skóre z vyhodnocení |

---

## Další kroky

- **Rozšiřujte**: Přidejte do zlaté testovací sady další testovací případy a kategorie.
- **Automatizujte**: Začleňte vyhodnocování do kanálu/CI/CD.
- **Pokročilí hodnotitelé**: Při testování výstupu menšího modelu použijte jako hodnotitele větší model.
- **Sledujte vývoj v čase**: Ukládejte výsledky vyhodnocování a porovnávejte různé verze promptů a modelů.

---

## Další praktický úkol

Pokračujte na [Část 9: Přepis hlasu pomocí Whisper](part9-whisper-voice-transcription.md) a prozkoumejte převod řeči na text přímo v zařízení pomocí Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->