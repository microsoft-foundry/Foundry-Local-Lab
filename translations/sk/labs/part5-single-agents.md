![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Časť 5: Tvorba agentov AI pomocou Agent Framework

> **Cieľ:** Vytvoriť agenta s pokynmi a definovanou úlohou, ktorý využíva lokálny model Foundry Local.

## Čo je agent AI?

V časti 3 ste odoslali modelu prompt. Agent pridáva pokyny a spôsob vykonávania úloh pomocou daného modelu: môžete ho napríklad požiadať, aby sa správal ako užitočný recenzent kódu. Niektoré agenty dokážu používať aj nástroje alebo uchovávať históriu konverzácie, tieto možnosti však treba nakonfigurovať; samotné označenie „agent“ ich nezaručuje.

V tomto laboratórnom cvičení spustíte agenta, zmeníte jeho úlohu a preskúmate, ako prenášať kontext medzi jednotlivými ťahmi. Odpoveď stále generuje model, preto si dôležité výsledky overte.

![Vzor ChatAgent](../../../translated_images/sk/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) poskytuje abstrakcie agentov pre rôznych poskytovateľov modelov. Python používa integráciu Foundry Local. C# obaľuje všeobecného chatovacieho klienta kompatibilného s OpenAI, ktorý je nasmerovaný na lokálnu službu; v príručke [k integrácii Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) sa momentálne neuvádza natívny poskytovateľ pre .NET. Príklad v JavaScripte namiesto toho implementuje malé riešenie **napísané ručne** `ChatAgent` nad klientom OpenAI; nejde o integráciu Agent Framework.

| Pojem | V tomto workshope |
|---------|------------------|
| Klient | Pripája agenta k lokálnemu modelu. |
| Pokyny | Opisujú úlohu a požadované správanie. |
| Spustenie | Odošle úlohu a prijme odpoveď. |
| Relácia alebo história | Pri výslovnom opätovnom použití prenáša predchádzajúce ťahy. |

---

## Cvičenia

### Cvičenie 1 – Pochopenie vzoru agenta

Agent spája klienta modelu s pokynmi a vyvolaním. Pokyny sa líšia od správy používateľa: opisujú trvalú úlohu agenta, zatiaľ čo správa používateľa mu zadáva úlohu pre toto spustenie.

Predstavte si recenzenta kódu. Jeho pokyny môžu požadovať konštruktívnu spätnú väzbu; používateľ mu v správe poskytne kód na kontrolu. Ako by sa odpoveď mohla zmeniť, keby pokyny namiesto toho žiadali krátke zhrnutie?

### Cvičenie 2 – Spustenie príkladu s jedným agentom

Vyberte si jeden jazyk. Pri prvom spustení sa môže sťahovať model a poskytovatelia vykonávania, preto počítajte s potrebným časom a miestom na disku. Ukážky používajú rôzne aliasy: Python používa `phi-4-mini`; JavaScript a C# používajú `phi-3.5-mini`. Ak alias nie je dostupný, vyberte kompatibilný chatovací model z ponuky `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Použite Python 3.11–3.14. V koreňovom adresári úložiska pripravte prostredie workshopu:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

V systéme macOS alebo Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Prečítajte si [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Importuje `Agent` z `agent_framework` a `FoundryLocalClient` z `agent_framework.foundry`, vytvorí `FoundryLocalClient(model=alias)`a odovzdá ho do `Agent(client=client, ...)`. Vypíše `result.text`a potom použije `agent.run(..., stream=True)` na streamovanú odpoveď. Klient pripraví model a lokálnu službu HTTP; ukážka pri vypínaní zatvorí klienta aj správcu. Pozrite si [oficiálnu integráciu Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Použite Node.js 22 alebo novší. Prečítajte si [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` , ktorý vráti správcu a spustí webovú službu. Ukážka načíta model a vytvorí klienta OpenAI pomocou zistenej adresy URL a `/v1`. Vlastné `ChatAgent` odošle pokyny, uloženú históriu a správu používateľa; každý ťah uloží do poľa v pamäti.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Prečítajte si [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Ukážka pripraví poskytovateľov vykonávania a model, spustí lokálnu službu a vytvorí klienta OpenAI `ChatClient` nasmerovaného na zistenú adresu URL. `AsAIAgent()` obalí tohto klienta ako agenta Agent Framework `AIAgent`. `RunAsync()` vráti odpoveď; `RunStreamingAsync()` poskytuje aktualizácie. Projekt používa .NET 10 a odkazuje na `Microsoft.Agents.AI.OpenAI` 1.28.0. V prípade novších vydaní si pozrite [poznámky k vydaniu Agent Framework](https://github.com/microsoft/agent-framework/releases) a [oficiálnu integráciu OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Očakávaný výsledok:** Python a C# vypíšu celý vtip a streamovanú odpoveď. Príklad v JavaScripte vypíše jednu úplnú odpoveď. Formulácia sa líši podľa modelu a spustenia.

> **Riešenie problémov:** Ak sa model nenájde alebo sa nenačíta, skontrolujte dostupné aliasy a hardvér v častiach 1–2. Skontrolujte verzie závislostí v manifeste vybraného projektu a nekombinujte ukážky zo starších súprav SDK.

### Cvičenie 3 – Zmena osobnosti

Pokyny pomáhajú formovať odpoveď agenta. Vyskúšajte jednu z nasledujúcich úloh tak, že v ukážke, ktorú ste si vybrali, nahradíte `instructions` text:

| Osobnosť | Príklad pokynov |
|---------|----------------------|
| Recenzent kódu | „Poskytnite konštruktívnu spätnú väzbu k čitateľnosti a správnosti.“ |
| Sprievodca cestovaním | „Navrhnite aktivity pre návštevníka a stručne vysvetlite každý výber.“ |
| Sokratovský učiteľ | „Veďte študenta pomocou otázok namiesto okamžitého poskytnutia odpovede.“ |
| Technický redaktor | „Jasne vysvetlite technické myšlienky a uveďte krátky príklad.“ |

1. Zmeňte používateľský prompt tak, aby zodpovedal danej úlohe.
2. Znova spustite príklad a porovnajte odpoveď s pôvodnou.
3. Spresnite pokyny a skúste to ešte raz.

**Očakávaný výsledok:** Odpoveď by mala odrážať novú úlohu, pokyny však nezaručujú správny ani vyhovujúci výstup.

### Cvičenie 4 – Prenos kontextu medzi ťahmi

Pokyny agenta automaticky neznamenajú, že samostatné volania zdieľajú konverzáciu. Objekt **relácie** uchováva kontext konverzácie; použite ho opakovane pri oboch volaniach. Ukážky workshopu s jedným agentom v Pythone a C# neodovzdávajú zdieľanú reláciu, preto by sa ich dve volania nemali prezentovať ako ukážka pamäte. V tomto cvičení pred nahradením volaní zmeňte pokyny agenta na „Ste užitočný asistent“.

V ukážke Pythonu po vytvorení `agent`nahraďte bloky ukážky neprestreamovanej a streamovanej odpovede v rámci `try` týmto kódom:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

V ukážke C# po vytvorení `joker`nahraďte kód od `var prompt` až po výstup streamovania týmto kódom:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Ide o doplnenia do existujúcich metód ukážky, nie o samostatné súbory. V JavaScripte už ukážka s jedným agentom uchováva `this.history`. Nahraďte jej existujúce volanie `agent.run()` a príkaz na výpis, pred vyčistením, týmto kódom:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Obe volania používajú tú istú inštanciu agenta. Jeho história existuje iba v pamäti a po ukončení procesu sa stratí.

**Očakávaný výsledok:** Druhá odpoveď môže využiť meno z prvého ťahu. Ak sa tak nestane, skontrolujte správy alebo reláciu a skúste to znova; generované odpovede nie sú deterministické. Pozrite si [konverzácie a pamäť v Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Cvičenie 5 – Požiadanie o štruktúrovaný výstup

Požiadajte agenta, aby vrátil objekt JSON s poľami `sentiment` a `summary` pre krátku vetu. Nasledujúce cvičenie v Pythone nadväzuje na existujúcu ukážku s jedným agentom: pridajte `import json` medzi importy, zmeňte pokyny agenta na `Return only JSON with string fields sentiment and summary.`a nahraďte volania v ukážke v rámci `try` týmto kódom:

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

V JavaScripte alebo C#rovnakým spôsobom upravte pokyny a použite vrátený text ukážky spolu s `JSON.parse` alebo `System.Text.Json.JsonDocument.Parse`, podľa toho, o ktorý jazyk ide. Ošetrite chyby pri parsovaní a pred použitím skontrolujte, či obe polia existujú a obsahujú reťazce. Spustite príklad niekoľkokrát a pri neúspešnej validácii porovnajte nespracované odpovede.

**Očakávaný výsledok:** Môžete dostať užitočný objekt JSON, ale samotné pokyny nevynucujú schému ani nezaručujú platnú odpoveď. Nikdy nepovažujte modelom uvedenú mieru istoty za kalibrovanú pravdepodobnosť. Informácie o podporovaných možnostiach štruktúrovaného výstupu nájdete v [príručke štruktúrovaného výstupu Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Kľúčové poznatky

| Pojem | Čo ste sa naučili |
|---------|-----------------|
| Úloha | Pokyny usmerňujú správanie, ale nezaručujú ho. |
| Framework a vlastný kód | Python a C# používajú Agent Framework; JavaScript implementuje vlastný obal. |
| Konverzácia | Na prenos kontextu opätovne použite reláciu alebo výslovne uchovávajte históriu. |
| Štruktúrovaný výstup | Výstup modelu parsujte a validujte, aj keď požadujete JSON. |
| Lokálne vykonávanie | Foundry Local spúšťa model na zariadení; počiatočné sťahovanie vyžaduje pripojenie. |

## Ďalšie kroky

Pokračujte na [Časť 6: Pracovné postupy s viacerými agentmi](part6-multi-agent-workflows.md) a prepojte špecializovaných agentov do pracovného postupu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->