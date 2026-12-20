![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 6. del: večagentski poteki dela

> **Cilj:** Povežite specializirane agente v lokalni, zaporedni potek dela in spoznajte, kako se informacije prenašajo med njimi.

## Zakaj večagentni pristop?

V 5. delu ste agentu določili vlogo. Večagentni potek dela razdeli večjo nalogo na manjše vloge: na primer, en agent pripravi zapiske, drugi napiše osnutek, tretji pa ga pregleda.

Takšna razdelitev olajša pregled vsakega koraka, vendar rezultatov ne naredi samodejno zanesljivih. Vsak agent lahko ponovi ali vnese napake, zato pomembne trditve preverite v zanesljivih virih.

![Večagentni potek dela](../../../translated_images/sl/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Vzorec | Opis |
|---------|-------------|
| Zaporedni | Izhod enega koraka postane vhod za naslednjega. |
| Povratna zanka | Povratne informacije ocenjevalca sprožijo popravek, pri čemer velja pravilo za ustavitev. |
| Skupni model | Agenti uporabljajo isti lokalni model ali končno točko, vendar različna navodila. S tem se njihove zgodovine pogovorov ne delijo samodejno. |
| Strukturirana predaja | Preverjena struktura, kot je objekt JSON, lahko olajša obdelavo izhodov. |

---

## Vaje

### Vaja 1 – Zaženite večagentni cevovod

Primeri uporabljajo zaporedje Raziskovalec → Pisec → Urednik. Izberite jezik in zaženite celoten primer iz korenske mape repozitorija. Prenosi modela in ponudnika izvajanja ob prvi uporabi lahko trajajo nekaj časa.

<details>
<summary><strong>🐍 Python</strong></summary>

Za Python 3.11–3.14 nastavite okolje delavnice:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

V sistemu macOS ali Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Preberite [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Ustvari tri objekte Agent Framework `Agent` z uporabo enega `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Preberite [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Uporablja tri primerke ročno napisanega `ChatAgent`, ne Microsoft Agent Framework. Primerki si delijo odjemalca OpenAI, usmerjenega na lokalno storitev; ta večagentni ovoj ne ohranja zgodovine pogovorov.

Uporabite Node.js 22 ali novejši, kot določa delavnica v `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Preberite [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Uporablja `AsAIAgent()` za ustvarjanje treh agentov Agent Framework iz enega lokalnega odjemalca za klepet OpenAI. Projekt cilja na .NET 10.

</details>

**Pričakovani rezultat:** Program izpiše raziskovalne zapiske, osnutek in uredniško oceno. Primer Python uporablja `phi-4-mini`; primer JavaScript in C# uporabljata `phi-3.5-mini`. Izhod in razpoložljivost modelov se lahko razlikujeta. Po potrebi izberite drug razpoložljiv vzdevek za klepet.

### Vaja 2 – Sledite predajam

V svojem primeru poiščite te tri klice in sledite podatkom:

1. Agent **Raziskovalec** prejme temo in pripravi zapiske.
2. Agent **Pisec** prejme te zapiske in pripravi osnutek članka.
3. Agent **Urednik** prejme zapiske in osnutek ter pripravi oceno.

V Pythonu in JavaScriptu se pri predajah uporablja lastnost `.text`prejšnjega rezultata; C# vrnjene odzivne objekte vstavi v naslednji poziv. Koda izrecno pokliče vsakega agenta po vrsti. Čeprav Python in C# uporabljata Agent Framework **agente**, noben od teh treh primerov ne uporablja gradnika potekov dela Agent Framework: zaporedje je določeno v ročno napisani aplikacijski kodi.

**Pričakovani rezultat:** Znate natančno določiti, katero besedilo prejme posamezen agent. Raziskovalec v teh primerih nima orodja za spletno iskanje: njegovo »raziskovanje« temelji na obstoječem znanju modela in ne na preverjenih dokazih. Urednik lahko osnutek primerja z zapiski, ne more pa neodvisno ugotoviti, ali so zapiski resnični.

> **Namig:** Ocena `ACCEPT` ali `REVISE` je tukaj zgolj ustvarjeno besedilo. Primeri ga izpišejo, ne razčlenijo, ne poskusijo znova in ne uveljavljajo pravil za objavo.

### Vaja 3 – Dodajte četrtega agenta

Razširite kopijo izbranega primera tako, da za klicem urednika dodate pisca naslovov. Naročite mu, naj predlaga tri različne naslove, in mu posredujte osnutek. Uporabite enak vzorec za ustvarjanje kot pri obstoječih agentih: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`ali C# `chatClient.AsAIAgent(...)`.

Ustrezni primer vstavite za izpisom urednikove ocene, vendar pred čiščenjem. Ti izseki uporabljajo spremenljivke, ki so jih primeri že ustvarili; niso samostojni programi.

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

Izsek naj ostane znotraj obstoječega bloka `try` , da bo odjemalec še vedno odprt.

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

**Pričakovani rezultat:** Novi korak izpiše predloge naslovov na podlagi osnutka. V obstoječem zaporedju se ta korak izvede ne glede na urednikovo oceno. Če želite, da se izvede le ob odobritvi, to odločitev izrecno implementirajte in preverite, namesto da bi predpostavljali, da je besedilna ocena zanesljiva.

Namesto tega lahko dodate »preverjevalnik dejstev«, ki trditve primerja s posredovanimi zapiski. Opišite ga kot **preverjevalnik doslednosti** razen če ima dostop do neodvisnih in zaupanja vrednih virov.

### Vaja 4 – Načrtujte potek dela

Izberite področje in pred pisanjem kode opišite vhode in izhode posamezne vloge:

| Področje | Primer zaporedja |
|--------|------------------|
| Pregled kode | Analitik → Pregledovalec → Povzemalnik |
| Podpora strankam | Klasifikator → Odgovarjalec → Preverjevalnik kakovosti |
| Izobraževanje | Sestavljalec kvizov → Reševalec → Ocenjevalec |
| Analiza podatkov | Tolmač → Analitik → Poročevalec |

1. Določite tri vloge in njihova navodila.
2. Odločite se, katere informacije se posredujejo posameznemu koraku in kaj se zgodi, če odziv manjka.
3. Implementirajte zaporedno različico z uporabo primera za svoj jezik.
4. Po želji dodajte zanko za popravljanje z največjim številom poskusov in jasno opredeljenim izidom, ko je omejitev dosežena.

**Pričakovani rezultat:** Znate pojasniti vrstni red klicev, kontekst, ki ga prejme vsaka vloga, in trenutek, ko se potek dela ustavi. Dodajanje povratne zanke je nadgradnja, ne pa že obstoječa funkcija v primeru.

---

## Vzorci orkestracije

### Zaporedni cevovod

![Zaporedni cevovod](../../../translated_images/sl/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

V zaporednem cevovodu se vsaka stopnja izvede za prejšnjo. Odpravljanje napak je preprosto, saj lahko pregledate vsako predajo.

### Povratna zanka

![Povratna zanka](../../../translated_images/sl/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Pregledovalec lahko zahteva nov poskus. Implementirajte izrecno odločitev, omejitev števila poskusov in obravnavo napak; sama ocena modela ni zanesljiv mehanizem za nadzor.

### Skupni kontekst

![Skupni kontekst](../../../translated_images/sl/part6-shared-context.63704188ab4995e4.webp)

Skupni odjemalec ali model prihrani nastavitev, vendar sam po sebi ne deli zgodovine pogovorov. Primeri izrecno posredujejo zapiske in osnutek v pozivih. Za večje cevovode [zaporedna orkestracija Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) ponuja gradnike potekov dela; predaje pogovorov v njem se razlikujejo od teh ročno napisanih pozivov, zato si oglejte vodnik in ne predpostavljajte enakega delovanja.

---

## Ključne ugotovitve

| Pojem | Kaj ste se naučili |
|---------|-----------------|
| Specializacija | Navodila vsakemu agentu dodelijo posebno vlogo. |
| Predaje | Aplikacijska koda posreduje izbrane izhode poznejšim korakom. |
| Orkestracija | Primeri agente kličejo zaporedno; ne uporabljajo gradnika potekov dela ogrodja. |
| Preverjanje | Raziskovalne rezultate in uredniške ocene, ki jih ustvari model, je treba neodvisno preveriti. |
| Povratne informacije | Ponovne poskuse in pogoje za ustavitev je treba izrecno implementirati. |

## Viri

- [Integracija Foundry Local za Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integracija OpenAI za Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Zaporedna orkestracija](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Naslednji koraki

Nadaljujte na [7. del: Zava, ustvarjalni pisec](part7-zava-creative-writer.md) in spoznajte obsežnejšo večagentno aplikacijo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->