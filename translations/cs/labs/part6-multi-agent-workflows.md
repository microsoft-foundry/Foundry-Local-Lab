![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Část 6: Pracovní postupy s více agenty

> **Cíl:** Propojte specializované agenty do místního sekvenčního pracovního postupu a pochopte, jak se mezi nimi předávají informace.

## Proč více agentů?

V části 5 jste jednomu agentovi přiřadili roli. Pracovní postup s více agenty rozděluje větší úkol na menší role: například jeden agent navrhne poznámky, druhý napíše návrh a třetí ho zkontroluje.

Díky tomuto rozdělení lze jednotlivé kroky snáze kontrolovat, ale výsledky tím nejsou automaticky přesné. Každý agent může opakovat nebo zavést chyby, proto důležitá tvrzení ověřujte ze spolehlivých zdrojů.

![Pracovní postup s více agenty](../../../translated_images/cs/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Vzorec | Popis |
|---------|-------------|
| Sekvenční | Výstup jednoho kroku se stane vstupem dalšího. |
| Zpětnovazební smyčka | Zpětná vazba hodnotitele vyvolá revizi, která se řídí pravidlem pro ukončení. |
| Sdílený model | Agenti používají stejný místní model nebo koncový bod, ale odlišné pokyny. Tím se automaticky nesdílí jejich historie konverzací. |
| Strukturované předání | Ověřená struktura, například objekt JSON, může usnadnit zpracování výstupů. |

---

## Cvičení

### Cvičení 1 – Spuštění víceagentového procesu

Ukázky používají posloupnost Výzkumník → Autor → Redaktor. Vyberte jazyk a spusťte celou ukázku z kořenového adresáře repozitáře. První stažení modelu a poskytovatele provádění může chvíli trvat.

<details>
<summary><strong>🐍 Python</strong></summary>

V Pythonu 3.11–3.14 nastavte prostředí workshopu:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

V systému macOS nebo Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Přečtěte si [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Vytvoří tři objekty Agent Framework `Agent` s použitím jednoho `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Přečtěte si [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Používá tři instance ručně napsaného vzorku `ChatAgent`, nikoli Microsoft Agent Framework. Instance sdílejí klienta OpenAI nasměrovaného na místní službu; tento víceagentový obal neuchovává historii konverzací.

Použijte Node.js 22 nebo novější, jak uvádí `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Přečtěte si [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Používá `AsAIAgent()` k vytvoření tří agentů Agent Framework z jednoho místního chatovacího klienta OpenAI. Projekt cílí na .NET 10.

</details>

**Očekávaný výsledek:** Program vypíše výzkumné poznámky, návrh a redakční verdikt. Ukázka v Pythonu používá `phi-4-mini`; ukázky v JavaScriptu a C# používají `phi-3.5-mini`. Dostupnost výstupu a modelu se může lišit. V případě potřeby zvolte jiný dostupný alias chatu.

### Cvičení 2 – Sledujte předávání informací

Najděte ve své ukázce tato tři volání a sledujte předávaná data:

1. Agent **Výzkumník** obdrží téma a vytvoří poznámky.
2. Agent **Autor** obdrží tyto poznámky a připraví návrh článku.
3. Agent **Redaktor** obdrží poznámky i návrh a vytvoří verdikt.

V Pythonu a JavaScriptu se při předávání používá vlastnost `.text`předchozího výsledku; v C# se vrácené objekty odpovědí interpolují do další výzvy. Kód volá každého agenta výslovně a v daném pořadí. Ačkoli Python a C# používají Agent Framework **agenty**, žádný z těchto tří příkladů nevytváří pracovní postup Agent Framework: řazení kroků za sebou je ručně napsané v aplikačním kódu.

**Očekávaný výsledek:** Dokážete přesně určit, jaký text každý agent obdrží. Výzkumník v těchto ukázkách nemá nástroj pro vyhledávání na webu: jeho „výzkum“ vychází ze stávajících znalostí modelu, nikoli z ověřených důkazů. Redaktor může porovnat návrh s poznámkami, ale nemůže nezávisle zjistit, zda jsou poznámky pravdivé.

> **Tip:** Verdikt typu `ACCEPT` nebo `REVISE` je zde pouze vygenerovaný text. Ukázky ho vypíší; neanalyzují ho, neopakují pokus ani nevynucují pravidla pro publikování.

### Cvičení 3 – Přidejte čtvrtého agenta

Rozšiřte kopii vybrané ukázky o autora nadpisů, kterého zavoláte po volání redaktora. Dejte mu pokyn navrhnout tři různé nadpisy a předejte mu návrh. Použijte stejný způsob vytváření jako u stávajících agentů: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, nebo C# `chatClient.AsAIAgent(...)`.

Vložte odpovídající ukázku po vypsání verdiktu redaktora, ale před úklidem. Tyto úryvky používají proměnné, které již ukázky vytvořily; nejde o samostatné programy.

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

Ponechte úryvek uvnitř stávajícího bloku `try` , aby klient zůstal otevřený.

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

**Očekávaný výsledek:** Nový krok vypíše návrhy nadpisů na základě návrhu článku. V existující posloupnosti se spustí bez ohledu na verdikt redaktora. Pokud chcete, aby se spustil pouze při schválení, toto rozhodnutí výslovně implementujte a ověřte, místo abyste předpokládali, že textový verdikt je spolehlivý.

Místo toho můžete přidat „ověřovač faktů“, který porovnává tvrzení s poskytnutými poznámkami. Označte ho jako **kontrolu konzistence** pokud nemá přístup k nezávislým a důvěryhodným zdrojům.

### Cvičení 4 – Navrhněte pracovní postup

Vyberte obor a před psaním kódu popište vstupy a výstupy každé role:

| Obor | Příklad posloupnosti |
|--------|------------------|
| Kontrola kódu | Analyzátor → Recenzent → Shrnovatel |
| Zákaznická podpora | Klasifikátor → Odpovídající → Kontrolor kvality |
| Vzdělávání | Tvůrce kvízu → Řešitel → Hodnotitel |
| Analýza dat | Interpret → Analytik → Reportér |

1. Definujte tři role a jejich pokyny.
2. Rozhodněte, jaké informace se předávají jednotlivým krokům a co se stane, pokud odpověď chybí.
3. Implementujte sekvenční verzi s použitím ukázky pro svůj jazyk.
4. Volitelně přidejte smyčku revizí s maximálním počtem pokusů a jasně definovaným výsledkem po dosažení limitu.

**Očekávaný výsledek:** Dokážete vysvětlit pořadí volání, kontext, který každá role obdrží, a okamžik, kdy se pracovní postup zastaví. Přidání zpětnovazební smyčky je rozšířením, nikoli funkcí, která je již součástí ukázky.

---

## Vzory orchestrace

### Sekvenční proces

![Sekvenční proces](../../../translated_images/cs/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

V sekvenčním procesu se každá fáze spustí po dokončení předchozí. Snadno se ladí, protože můžete zkontrolovat každé předání.

### Zpětnovazební smyčka

![Zpětnovazební smyčka](../../../translated_images/cs/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Recenzent může požadovat další pokus. Implementujte výslovné rozhodnutí, limit pokusů a ošetření chyb; samotný verdikt modelu není spolehlivým mechanismem řízení.

### Sdílený kontext

![Sdílený kontext](../../../translated_images/cs/part6-shared-context.63704188ab4995e4.webp)

Sdílený klient nebo model šetří práci s nastavením, ale sám o sobě nesdílí historii konverzací. Ukázky výslovně předávají poznámky a návrh ve výzvách. Pro větší procesy [sekvenční orchestrace Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) nabízí nástroje pro sestavování pracovních postupů; předávání konverzací se v ní liší od těchto ručně napsaných výzev, proto si prostudujte příručku a nepředpokládejte totožné chování.

---

## Klíčové poznatky

| Pojem | Co jste se naučili |
|---------|-----------------|
| Specializace | Pokyny dávají každému agentovi odlišnou roli. |
| Předávání | Aplikační kód předává vybrané výstupy dalším krokům. |
| Orchestrace | Ukázky volají agenty postupně; nepoužívají nástroj frameworku pro sestavování pracovních postupů. |
| Ověřování | Vygenerovaný výzkum a redakční verdikty vyžadují nezávislou kontrolu. |
| Zpětná vazba | Opakované pokusy a podmínky ukončení je nutné implementovat výslovně. |

## Zdroje

- [Integrace Foundry Local pro Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integrace OpenAI pro Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sekvenční orchestrace](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Další kroky

Pokračujte na [Část 7: Zava Creative Writer](part7-zava-creative-writer.md) a prozkoumejte rozsáhlejší víceagentovou aplikaci.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->