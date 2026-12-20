![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 6. časť: Pracovné postupy s viacerými agentmi

> **Cieľ:** Prepojiť špecializovaných agentov do sekvenčného pracovného postupu a porozumieť tomu, ako sa medzi nimi odovzdávajú informácie.

## Prečo používať viacero agentov?

V 5. časti ste priradili jednému agentovi určitú rolu. Pracovný postup s viacerými agentmi rozdeľuje väčšiu úlohu na menšie roly: napríklad jeden agent navrhne poznámky, ďalší napíše návrh a tretí ho skontroluje.

Vďaka tomuto rozdeleniu sa každý krok ľahšie kontroluje, výsledky však nie sú automaticky presné. Každý agent môže opakovať alebo zavádzať chyby, preto si dôležité tvrdenia overujte v dôveryhodných zdrojoch.

![Pracovný postup s viacerými agentmi](../../../translated_images/sk/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Vzor | Opis |
|---------|-------------|
| Sekvenčný | Výstup jedného kroku sa stáva vstupom ďalšieho. |
| Spätnoväzbová slučka | Spätná väzba od hodnotiteľa spustí revíziu, ktorá podlieha pravidlu ukončenia. |
| Zdieľaný model | Agenti používajú rovnaký lokálny model alebo koncový bod, ale odlišné pokyny. Tým sa automaticky nezdieľajú ich histórie konverzácií. |
| Štruktúrované odovzdanie | Overená štruktúra, napríklad objekt JSON, môže uľahčiť spracovanie výstupov. |

---

## Cvičenia

### Cvičenie 1 – Spustenie viacagentového procesu

Ukážky používajú postup Výskumník → Autor → Editor. Vyberte si jazyk a spustite celú ukážku z koreňového adresára úložiska. Prvé stiahnutie modelu a poskytovateľa vykonávania môže chvíľu trvať.

<details>
<summary><strong>🐍 Python</strong></summary>

V prostredí Python 3.11–3.14 nastavte prostredie workshopu:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

V systéme macOS alebo Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Prečítajte si [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Vytvára tri objekty Agent Framework `Agent` pomocou jedného `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Prečítajte si [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Používa tri inštancie ručne napísaného `ChatAgent`, nie Microsoft Agent Framework. Inštancie zdieľajú klienta OpenAI nasmerovaného na lokálnu službu; tento obal pre viacerých agentov neuchováva históriu konverzácie.

Použite Node.js 22 alebo novší, ako uvádza `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Prečítajte si [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Používa `AsAIAgent()` na vytvorenie troch agentov Agent Framework z jedného lokálneho chatovacieho klienta OpenAI. Projekt je určený pre .NET 10.

</details>

**Očakávaný výsledok:** Program vypíše poznámky z výskumu, návrh článku a redakčný verdikt. Ukážka v Pythone používa `phi-4-mini`; ukážky v JavaScripte a jazyku C# používajú `phi-3.5-mini`. Výstup aj dostupnosť modelov sa líšia. V prípade potreby vyberte iný dostupný alias chatu.

### Cvičenie 2 – Sledovanie odovzdávania informácií

V ukážke nájdite tieto tri volania a sledujte tok údajov:

1. Agent **Výskumník** dostane tému a vytvorí poznámky.
2. Agent **Autor** dostane tieto poznámky a pripraví návrh článku.
3. Agent **Editor** dostane poznámky aj návrh a vytvorí verdikt.

V Pythone a JavaScripte sa pri odovzdávaní používa vlastnosť `.text`; v jazyku C# sa vracané objekty odpovedí interpolujú do nasledujúcej výzvy. Kód výslovne volá každého agenta v danom poradí. Hoci Python a jazyk C# používajú Agent Framework **agenti**, žiadna z týchto troch ukážok nevytvára pracovný postup Agent Framework: poradie krokov je zadané ručne v aplikačnom kóde.

**Očakávaný výsledok:** Dokážete presne určiť, aký text dostane každý agent. Výskumník v týchto ukážkach nemá nástroj na vyhľadávanie na webe: jeho „výskum“ sa generuje na základe existujúcich znalostí modelu, nejde o overené dôkazy. Editor môže porovnať návrh s poznámkami, no nedokáže nezávisle potvrdiť, že poznámky sú pravdivé.

> **Tip:** Verdikt `ACCEPT` alebo `REVISE` je tu len vygenerovaný text. Ukážky ho vypíšu, ale neanalyzujú, neopakujú pokus ani nevynucujú pravidlá publikovania.

### Cvičenie 3 – Pridanie štvrtého agenta

Rozšírte kópiu vybranej ukážky tak, že za volanie editora pridáte autora nadpisov. Zadajte mu pokyny, aby navrhol tri odlišné nadpisy, a odovzdajte mu návrh článku. Použite rovnaký spôsob vytvárania ako pri existujúcich agentoch: Python `Agent(client=client, ...)`JavaScript `new ChatAgent({ client, modelId: model.id, ... })`alebo jazyk C# `chatClient.AsAIAgent(...)`.

Zodpovedajúcu ukážku vložte po vypísaní verdiktu editora, ale pred vyčistenie prostriedkov. Úryvky používajú premenné, ktoré už ukážky vytvorili; nejde o samostatné programy.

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

Úryvok ponechajte v existujúcom bloku `try` aby klient zostal otvorený.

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

**Očakávaný výsledok:** Nový krok vypíše návrhy nadpisov na základe návrhu článku. V existujúcom postupe sa spustí bez ohľadu na verdikt editora. Ak chcete, aby sa spustil iba po schválení, toto rozhodnutie výslovne implementujte a overte; nepredpokladajte, že textový verdikt je spoľahlivý.

Namiesto toho môžete pridať „kontrolóra faktov“, ktorý porovnáva tvrdenia s poskytnutými poznámkami. Označujte ho ako **kontrolóra konzistentnosti** pokiaľ nemá prístup k nezávislým a dôveryhodným zdrojom.

### Cvičenie 4 – Návrh pracovného postupu

Vyberte si doménu a pred písaním kódu opíšte vstupy a výstupy každej roly:

| Doména | Príklad postupu |
|--------|------------------|
| Kontrola kódu | Analyzátor → Recenzent → Sumarizátor |
| Zákaznícka podpora | Klasifikátor → Respondér → Kontrolór kvality |
| Vzdelávanie | Tvorca kvízu → Riešiteľ → Hodnotiteľ |
| Analýza údajov | Interpretátor → Analytik → Reportér |

1. Definujte tri roly a ich pokyny.
2. Rozhodnite, ktoré informácie sa odovzdávajú jednotlivým krokom a čo sa stane, ak odpoveď chýba.
3. Implementujte sekvenčnú verziu podľa ukážky pre váš jazyk.
4. Voliteľne pridajte slučku revízií s maximálnym počtom pokusov a jasne definovaným výsledkom po dosiahnutí limitu.

**Očakávaný výsledok:** Dokážete vysvetliť poradie volaní, kontext, ktorý dostane každá rola, a okamih, keď sa pracovný postup ukončí. Pridanie spätnej väzby je rozšírenie, nie funkcia, ktorá už je súčasťou ukážky.

---

## Vzory orchestrácie

### Sekvenčný proces

![Sekvenčný proces](../../../translated_images/sk/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

V sekvenčnom procese sa každá fáza spustí po predchádzajúcej. Ľahko sa ladí, pretože môžete skontrolovať každé odovzdanie informácií.

### Spätnoväzbová slučka

![Spätnoväzbová slučka](../../../translated_images/sk/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Recenzent môže požiadať o ďalší pokus. Implementujte výslovné rozhodnutie, limit pokusov a spracovanie chýb; samotný verdikt modelu nie je spoľahlivý mechanizmus riadenia.

### Zdieľaný kontext

![Zdieľaný kontext](../../../translated_images/sk/part6-shared-context.63704188ab4995e4.webp)

Zdieľaný klient alebo model zjednodušuje nastavenie, ale sám osebe nezdieľa históriu konverzácie. Ukážky odovzdávajú poznámky a návrh výslovne vo výzvach. Pri rozsiahlejších procesoch [sekvenčná orchestrácia Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) ponúka nástroje na tvorbu pracovných postupov; odovzdávanie konverzácie v nej sa líši od ručne napísaných výziev v týchto ukážkach, preto si pozrite príručku a nepredpokladajte, že sa správa rovnako.

---

## Kľúčové poznatky

| Pojem | Čo ste sa naučili |
|---------|-----------------|
| Špecializácia | Pokyny priraďujú každému agentovi odlišnú rolu. |
| Odovzdávanie | Aplikačný kód odovzdáva vybrané výstupy ďalším krokom. |
| Orchestrácia | Ukážky volajú agentov postupne; nepoužívajú nástroj na tvorbu pracovných postupov v rámci frameworku. |
| Overovanie | Vygenerované výskumné poznámky a redakčné verdikty vyžadujú nezávislé overenie. |
| Spätná väzba | Opakovanie pokusov a podmienky ukončenia sa musia implementovať výslovne. |

## Zdroje

- [Integrácia Foundry Local pre Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integrácia OpenAI pre Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sekvenčná orchestrácia](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Ďalšie kroky

Pokračujte na [7. časť: Tvorivý autor Zava](part7-zava-creative-writer.md) a preskúmajte rozsiahlejšiu aplikáciu s viacerými agentmi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->