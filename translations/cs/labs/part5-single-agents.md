![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Část 5: Vytváření agentů AI pomocí Agent Framework

> **Cíl:** Vytvořte agenta s instrukcemi a definovanou rolí, kterého pohání místní model Foundry Local.

## Co je agent AI?

V části 3 jste odeslali modelu prompt. Agent k modelu přidává instrukce a způsob spouštění úloh: můžete ho například požádat, aby vystupoval jako užitečný recenzent kódu. Někteří agenti mohou také používat nástroje nebo uchovávat historii konverzace, tyto možnosti je však třeba nakonfigurovat; samotné označení „agent“ je nezaručuje.

V tomto cvičení spustíte agenta, změníte jeho roli a prozkoumáte, jak přenášet kontext mezi jednotlivými tahy. Odpověď stále generuje model, proto důležité výsledky ověřujte.

![Vzor ChatAgent](../../../translated_images/cs/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) poskytuje abstrakce agentů pro různé poskytovatele modelů. Python používá integraci Foundry Local. C# obaluje obecného chatovacího klienta kompatibilního s OpenAI, který je nasměrován na místní službu; průvodce integrací Foundry Local v tomto rámci [průvodce integrací Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) v současnosti neuvádí nativního poskytovatele pro .NET. Příklad v JavaScriptu místo toho implementuje malý **ručně napsaný obal** `ChatAgent` kolem klienta OpenAI; nejde o integraci Agent Framework.

| Pojem | V tomto workshopu |
|---------|------------------|
| Klient | Připojí agenta k místnímu modelu. |
| Instrukce | Popisují roli a požadované chování. |
| Spuštění | Odešle úlohu a přijme odpověď. |
| Relace nebo historie | Při výslovném opětovném použití přenáší předchozí tahy. |

---

## Cvičení

### Cvičení 1 – Seznamte se se vzorem agenta

Agent kombinuje klienta modelu s instrukcemi a vyvoláním. Instrukce se liší od zprávy uživatele: popisují trvalou roli agenta, zatímco zpráva uživatele mu zadává úlohu pro toto spuštění.

Představte si recenzenta kódu. Jeho instrukce mohou požadovat konstruktivní zpětnou vazbu; uživatelova zpráva mu poskytne kód k recenzi. Jak by se mohla odpověď změnit, kdyby instrukce místo toho požadovaly krátké shrnutí?

### Cvičení 2 – Spusťte příklad s jedním agentem

Vyberte jeden jazyk. Při prvním spuštění se může stahovat model a poskytovatelé spuštění, proto počítejte s potřebným časem a místem na disku. Ukázky používají různé aliasy: Python používá `phi-4-mini`; JavaScript a C# používají `phi-3.5-mini`. Pokud některý alias není k dispozici, vyberte kompatibilní chatovací model z nabídky `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Použijte Python 3.11–3.14. V kořenovém adresáři úložiště nastavte prostředí workshopu:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

V systémech macOS nebo Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Projděte si [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Importuje `Agent` z `agent_framework` a `FoundryLocalClient` z `agent_framework.foundry`, vytvoří `FoundryLocalClient(model=alias)`a předá jej do `Agent(client=client, ...)`. Vypíše `result.text`, poté použije `agent.run(..., stream=True)` pro streamovanou odpověď. Klient připraví model a místní službu HTTP; ukázka při ukončení zavře klienta i správce. Viz [oficiální integrace Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Použijte Node.js 22 nebo novější. Projděte si [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` vrátí správce, který spustí webovou službu. Ukázka načte model a vytvoří klienta OpenAI pomocí zjištěné adresy URL a `/v1`. Vlastní metoda `ChatAgent` odešle instrukce, uloženou historii a zprávu uživatele; každý tah uloží do pole v paměti.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Projděte si [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Ukázka připraví poskytovatele spuštění a model, spustí místní službu a vytvoří klienta OpenAI `ChatClient` nasměrovaného na zjištěnou adresu URL. `AsAIAgent()` obalí tohoto klienta jako agenta Agent Framework `AIAgent`. `RunAsync()` vrátí odpověď; `RunStreamingAsync()` poskytuje aktualizace. Projekt cílí na .NET 10 a odkazuje na `Microsoft.Agents.AI.OpenAI` 1.28.0. V novějších verzích se podívejte na [poznámky k vydání Agent Framework](https://github.com/microsoft/agent-framework/releases) a na [oficiální integraci OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Očekávaný výsledek:** Python a C# vypíší celý vtip a streamovanou odpověď. Příklad v JavaScriptu vypíše jednu úplnou odpověď. Formulace se liší podle modelu a jednotlivých spuštění.

> **Řešení problémů:** Pokud model není nalezen nebo se nenačte, zkontrolujte dostupné aliasy a hardware v částech 1–2. Ověřte verze závislostí v manifestu vybraného projektu a nekombinujte příklady ze starších sad SDK.

### Cvičení 3 – Změňte personu

Instrukce pomáhají utvářet odpověď agenta. Vyzkoušejte jednu z následujících rolí nahrazením `instructions` textu ve vybrané ukázce:

| Persona | Příklad instrukcí |
|---------|----------------------|
| Recenzent kódu | „Poskytuj konstruktivní zpětnou vazbu k čitelnosti a správnosti.“ |
| Průvodce po cestách | „Navrhni návštěvníkovi aktivity a každou stručně zdůvodni.“ |
| Sokratovský učitel | „Veď studenta otázkami, místo abys mu hned prozradil odpověď.“ |
| Technický redaktor | „Vysvětluj technické myšlenky jasně a přidej krátký příklad.“ |

1. Změňte prompt uživatele tak, aby odpovídal roli.
2. Znovu spusťte příklad a porovnejte odpověď s původní.
3. Zpřesněte instrukce a zkuste to ještě jednou.

**Očekávaný výsledek:** Odpověď by měla odrážet novou roli, instrukce však nezaručují správný výstup ani dodržení pokynů.

### Cvičení 4 – Přenášejte kontext mezi tahy

Instrukce agenta samy o sobě neznamenají, že nezávislá volání sdílejí konverzaci. Pro konverzaci slouží **relace** ; uchovává kontext, a proto ji použijte opakovaně pro obě volání. Ukázky workshopu s jedním agentem v Pythonu a C# # nepředávají sdílenou relaci, proto jejich dvě volání nelze prezentovat jako ukázku paměti. V tomto cvičení před nahrazením volání změňte instrukce agenta na „Jsi užitečný asistent“.

V ukázce v Pythonu po vytvoření `agent`nahraďte demonstrační bloky pro nestreamované a streamované volání uvnitř `try` tímto kódem:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

V ukázce v C# # po vytvoření `joker`nahraďte kód od `var prompt` až po výstup streamu tímto kódem:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Jde o doplnění do existujících metod ukázek, nikoli o samostatné soubory. Ukázka s jedním agentem v JavaScriptu už uchovává `this.history`. Nahraďte její stávající volání `agent.run()` a příkaz pro výpis (před úklidem) tímto kódem:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Obě volání používají stejnou instanci agenta. Její historie je pouze v paměti a po ukončení procesu se ztratí.

**Očekávaný výsledek:** Druhá odpověď může využít jméno z prvního tahu. Pokud se tak nestane, zkontrolujte zprávy nebo relaci a zkuste to znovu; generované odpovědi nejsou deterministické. Viz [konverzace a paměť v Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Cvičení 5 – Vyžádejte strukturovaný výstup

Požádejte agenta, aby vrátil objekt JSON s poli `sentiment` a `summary` pro krátkou větu. Následující cvičení v Pythonu vychází z existující ukázky s jedním agentem: přidejte `import json` poblíž importů, změňte instrukce agenta na `Return only JSON with string fields sentiment and summary.`a nahraďte demonstrační volání uvnitř `try` tímto kódem:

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

V JavaScriptu nebo C## proveďte stejnou změnu instrukcí a použijte vrácený text z ukázky společně s `JSON.parse` nebo `System.Text.Json.JsonDocument.Parse`podle potřeby. Ošetřete chyby při parsování a před použitím ověřte, že obě pole existují a obsahují řetězce. Spusťte příklad několikrát a při neúspěšném ověření porovnejte nezpracované odpovědi.

**Očekávaný výsledek:** Můžete získat užitečný objekt JSON, ale samotné instrukce nevynucují schéma ani nezaručují platnou odpověď. Sebeuváděnou míru jistoty modelu nikdy nepovažujte za kalibrovanou pravděpodobnost. Informace o podporovaných možnostech strukturovaného výstupu najdete v [průvodci strukturovaným výstupem Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Klíčová shrnutí

| Pojem | Co jste se naučili |
|---------|-----------------|
| Role | Instrukce usměrňují chování, ale nezaručují je. |
| Framework a vlastní kód | Python a C# # používají Agent Framework; JavaScript implementuje vlastní obal. |
| Konverzace | Pro přenos kontextu znovu použijte relaci nebo výslovně uchovávejte historii. |
| Strukturovaný výstup | Výstup modelu parsujte a ověřujte, i když požadujete JSON. |
| Místní spuštění | Foundry Local spouští model v zařízení; počáteční stahování vyžadují připojení k internetu. |

## Další kroky

Pokračujte na [Část 6: Pracovní postupy s více agenty](part6-multi-agent-workflows.md) a propojte specializované agenty do procesu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->