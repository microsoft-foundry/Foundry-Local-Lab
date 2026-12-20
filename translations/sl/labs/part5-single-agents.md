![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 5. del: Izdelava agentov UI z ogrodjem Agent Framework

> **Cilj:** Izdelajte agenta z navodili in določeno vlogo, ki ga poganja lokalni model Foundry Local.

## Kaj je agent UI?

V 3. delu ste modelu poslali poziv. Agent temu modelu doda navodila in način izvajanja opravil: na primer, lahko ga prosite, naj deluje kot koristen pregledovalnik kode. Nekateri agenti lahko uporabljajo tudi orodja ali ohranjajo zgodovino pogovora, vendar je treba te zmožnosti konfigurirati; beseda »agent« jih ne zagotavlja.

V tej vaji boste zagnali agenta, spremenili njegovo vlogo in raziskali, kako prenesti kontekst med posameznimi sporočili. Odgovor še vedno ustvari model, zato pomembne rezultate preverite.

![Vzorec ChatAgent](../../../translated_images/sl/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) ponuja abstrakcije za agente pri različnih ponudnikih modelov. Python uporablja integracijo Foundry Local. C# ovije splošni odjemalec za klepet, združljiv z OpenAI, usmerjen na lokalno storitev; ogrodje [Vodnik za integracijo Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) trenutno ne navaja izvornega ponudnika .NET. Primer za JavaScript namesto tega implementira majhen **ročno napisan ovoj** `ChatAgent` okoli odjemalca OpenAI; ne gre za integracijo Agent Framework.

| Pojem | V tej delavnici |
|---------|------------------|
| Odjemalec | Poveže agenta z lokalnim modelom. |
| Navodila | Opišejo vlogo in želeno vedenje. |
| Izvajanje | Pošlje opravilo in prejme odgovor. |
| Seja ali zgodovina | Ob izrecni ponovni uporabi ohranja prejšnja sporočila. |

---

## Vaje

### Vaja 1 – Razumevanje vzorca agenta

Agent združuje odjemalca modela z navodili in klicem. Navodila se razlikujejo od uporabniškega sporočila: opisujejo stalno vlogo agenta, uporabniško sporočilo pa mu dodeli opravilo za ta zagon.

Predstavljajte si pregledovalnika kode. Njegova navodila bi ga lahko spodbujala h konstruktivnim povratnim informacijam; uporabniško sporočilo pa bi vsebovalo kodo za pregled. Kako bi se odgovor spremenil, če bi navodila namesto tega zahtevala kratek povzetek?

### Vaja 2 – Zagon primera z enim agentom

Izberite en jezik. Prvi zagon lahko prenese model in izvajalne ponudnike, zato si vzemite dovolj časa in zagotovite dovolj prostora na disku. Vzorci uporabljajo različne vzdevke: Python uporablja `phi-4-mini`; JavaScript in C# uporabljata `phi-3.5-mini`. Če vzdevek ni na voljo, izberite združljiv model za klepet iz `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Uporabite Python 3.11–3.14. V korenu repozitorija pripravite okolje za delavnico:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

V sistemih macOS ali Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Preberite [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Uvozi `Agent` iz `agent_framework` in `FoundryLocalClient` iz `agent_framework.foundry`, ustvari `FoundryLocalClient(model=alias)`in ga posreduje `Agent(client=client, ...)`. Izpiše `result.text`, nato pa uporabi `agent.run(..., stream=True)` za pretočni odgovor. Odjemalec pripravi model in lokalno storitev HTTP; primer ob zaustavitvi zapre odjemalca in upravljalnik. Oglejte si [uradni vodnik za integracijo Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Uporabite Node.js 22 ali novejši. Preberite [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` vrne upravljalnik, ki zažene spletno storitev. Primer naloži model in ustvari odjemalca OpenAI z uporabo najdenega URL-ja ter `/v1`. Njegov `ChatAgent` pošlje navodila, shranjeno zgodovino in uporabniško sporočilo; vsako sporočilo shrani v polje v pomnilniku.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Preberite [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Primer pripravi izvajalne ponudnike in model, zažene lokalno storitev ter ustvari odjemalca OpenAI `ChatClient` z najdenim URL-jem. `AsAIAgent()` ta odjemalec ovije kot agenta Agent Framework `AIAgent`. `RunAsync()` vrne odgovor; `RunStreamingAsync()` posreduje posodobitve. Projekt cilja na .NET 10 in se sklicuje na `Microsoft.Agents.AI.OpenAI` 1.28.0. Za novejše izdaje si oglejte [opombe ob izdaji Agent Framework](https://github.com/microsoft/agent-framework/releases) in [uradno integracijo OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Pričakovani rezultat:** Python in C# izpišeta celotno šalo in pretočni odgovor. Primer za JavaScript izpiše en celoten odgovor. Besedilo se razlikuje glede na model in zagon.

> **Odpravljanje težav:** Če modela ni mogoče najti ali naložiti, preverite razpoložljive vzdevke in strojno opremo v 1.–2. delu. Preverite različice odvisnosti v manifestu izbranega projekta, namesto da bi mešali primere iz starejših SDK-jev.

### Vaja 3 – Spremenite persono

Navodila pomagajo oblikovati odgovor agenta. Preizkusite eno od naslednjih vlog tako, da v izbranem vzorcu zamenjate `instructions` besedilo:

| Persona | Primer navodil |
|---------|----------------------|
| Pregledovalnik kode | »Podajte konstruktivne povratne informacije o berljivosti in pravilnosti.« |
| Potovalni vodnik | »Obiskovalcu predlagajte dejavnosti in na kratko pojasnite vsako izbiro.« |
| Sokratski učitelj | »Učenca usmerjajte z vprašanji, namesto da mu takoj podate odgovor.« |
| Tehnični pisec | »Jasno razložite tehnične zamisli in dodajte kratek primer.« |

1. Spremenite uporabniški poziv, da bo ustrezal vlogi.
2. Znova zaženite primer in primerjajte odgovor z izvirnim.
3. Navodila natančneje opredelite in poskusite še enkrat.

**Pričakovani rezultat:** Odgovor bi moral odražati novo vlogo, vendar navodilo ne zagotavlja pravilnega ali skladnega izhoda.

### Vaja 4 – Prenos konteksta med sporočili

Navodila agenta ne pomenijo samodejno, da neodvisni klici uporabljajo isti pogovor. Objek **seja** hrani kontekst pogovora; za oba klica jo uporabite znova. Vzorci delavnice za Python in C# z enim agentom ne posredujejo skupne seje, zato njunih dveh klicev ne smemo predstavljati kot prikaz pomnjenja. Za to vajo spremenite navodila agenta v »You are a helpful assistant«, preden zamenjate klice.

V vzorcu za Python po ustvarjanju `agent`zamenjajte demonstracijske bloke za nepretočno in pretočno izvajanje znotraj `try` z naslednjo vsebino:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

V vzorcu za C# po ustvarjanju `joker`zamenjajte kodo od `var prompt` do pretočnega izhoda z naslednjo vsebino:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

To so dodatki znotraj obstoječih metod v vzorcu, ne samostojne datoteke. Primer z enim agentom za JavaScript že ohranja `this.history`. Zamenjajte obstoječi klic `agent.run()` in stavek za izpis pred čiščenjem z naslednjo vsebino:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Oba klica uporabljata isti primerek agenta. Njegova zgodovina je shranjena samo v pomnilniku in se izgubi, ko se proces konča.

**Pričakovani rezultat:** Drugi odgovor lahko uporabi ime iz prvega sporočila. Če ga ne, preglejte sporočila ali sejo in poskusite znova; ustvarjeni odgovori niso deterministični. Oglejte si [pogovore in pomnilnik v Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Vaja 5 – Zahteva po strukturiranem izhodu

Agenta prosite, naj vrne objekt JSON s poljema `sentiment` in `summary` za kratek stavek. Naslednja vaja za Python nadgradi obstoječi vzorec z enim agentom: med uvozi dodajte `import json` , navodila agenta spremenite v `Return only JSON with string fields sentiment and summary.`, demonstracijske klice znotraj `try` pa zamenjajte z naslednjo vsebino:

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

V JavaScriptu ali C#enako spremenite navodila in uporabite besedilo, ki ga vrne vzorec, z `JSON.parse` oziroma `System.Text.Json.JsonDocument.Parse`. Obravnavajte napake pri razčlenjevanju in pred uporabo preverite, ali obe polji obstajata in vsebujeta nize. Primer zaženite večkrat in primerjajte neobdelane odgovore, če preverjanje ne uspe.

**Pričakovani rezultat:** Morda boste dobili uporaben objekt JSON, vendar samo navodila ne uveljavljajo sheme in ne zagotavljajo veljavnega odgovora. Nikoli ne obravnavajte modelove lastne navedbe o zaupanju kot umerjene verjetnosti. Za podprte možnosti strukturiranega izhoda si oglejte [vodnik za strukturirani izhod Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Ključne ugotovitve

| Pojem | Kaj ste se naučili |
|---------|-----------------|
| Vloga | Navodila usmerjajo vedenje, vendar ga ne zagotavljajo. |
| Ogrodje in lastna koda | Python in C# uporabljata Agent Framework; JavaScript uporablja lastni ovoj. |
| Pogovor | Za prenos konteksta znova uporabite sejo ali izrecno ohranite zgodovino. |
| Strukturirani izhod | Razčlenite in preverite izhod modela, tudi kadar zahtevate JSON. |
| Lokalno izvajanje | Foundry Local zažene model v napravi; za začetne prenose je potrebna povezava. |

## Naslednji koraki

Nadaljujte na [6. del: Poteki dela z več agenti](part6-multi-agent-workflows.md) in povežite specializirane agente v cevovod.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->