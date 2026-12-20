![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 6 dalis. Kelių agentų darbo sekos

> **Tikslas:** Sujungti specializuotus agentus į vietinę nuoseklią darbo seką ir suprasti, kaip tarp jų perduodama informacija.

## Kodėl keli agentai?

5 dalyje vienam agentui priskyrėte vaidmenį. Kelių agentų darbo seka didesnę užduotį suskaido į mažesnius vaidmenis: pavyzdžiui, vienas agentas parengia pastabas, kitas parašo juodraštį, o trečias jį peržiūri.

Taip kiekvieną žingsnį lengviau patikrinti, tačiau tai savaime neužtikrina rezultatų tikslumo. Kiekvienas agentas gali pakartoti arba įterpti klaidų, todėl svarbius teiginius tikrinkite pagal patikimus šaltinius.

![Kelių agentų darbo seka](../../../translated_images/lt/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Šablonas | Aprašymas |
|---------|-------------|
| Nuosekli | Vieno žingsnio išvestis tampa kito žingsnio įvestimi. |
| Grįžtamojo ryšio ciklas | Vertintojo pastabos paskatina pataisyti rezultatą, laikantis sustabdymo taisyklės. |
| Bendras modelis | Agentai naudoja tą patį vietinį modelį arba galinį punktą, bet skirtingas instrukcijas. Dėl to jų pokalbių istorijos automatiškai nebendrinamos. |
| Struktūruotas perdavimas | Patvirtinta struktūra, pavyzdžiui, JSON objektas, gali palengvinti išvesčių apdorojimą. |

---

## Pratimai

### 1 pratimas – paleiskite kelių agentų konvejerį

Pavyzdžiuose naudojama seka „Tyrėjas → Rašytojas → Redaktorius“. Pasirinkite kalbą ir paleiskite visą pavyzdį iš saugyklos šakninio katalogo. Pirmą kartą atsisiunčiant modelį ir vykdymo teikėją gali tekti palaukti.

<details>
<summary><strong>🐍 Python</strong></summary>

Naudodami Python 3.11–3.14, paruoškite praktinio užsiėmimo aplinką:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

macOS arba Linux sistemoje:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Perskaitykite [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Jis sukuria tris Agent Framework `Agent` objektus, naudodamas vieną `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Perskaitykite [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Jame naudojami trys pavyzdyje rankiniu būdu sukurti `ChatAgent`, o ne Microsoft Agent Framework. Šie egzemplioriai naudoja bendrą OpenAI klientą, nukreiptą į vietinę paslaugą; ši kelių agentų apvalkalo programa nesaugo pokalbių istorijos.

Naudokite Node.js 22 arba naujesnę versiją, kaip nurodyta praktinio užsiėmimo `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Perskaitykite [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Jame naudojama `AsAIAgent()` trims Agent Framework agentams sukurti iš vieno vietinio OpenAI pokalbių kliento. Projektas skirtas .NET 10.

</details>

**Tikėtinas rezultatas:** Programa išveda tyrimo pastabas, juodraštį ir redakcinį vertinimą. Python pavyzdyje naudojama `phi-4-mini`; JavaScript ir C# pavyzdžiuose naudojama `phi-3.5-mini`. Išvestis ir modelio pasiekiamumas gali skirtis. Jei reikia, pasirinkite kitą pasiekiamą pokalbių pseudonimą.

### 2 pratimas – atsekite perdavimus

Savo pavyzdyje raskite šiuos tris iškvietimus ir sekite perduodamus duomenis:

1. Agentas **Tyrėjas** gauna temą ir parengia pastabas.
2. Agentas **Rašytojas** gauna tas pastabas ir parengia straipsnio juodraštį.
3. Agentas **Redaktorius** gauna ir pastabas, ir juodraštį, o tada pateikia vertinimą.

Python ir JavaScript versijose perduodama ankstesnio rezultato `.text`; C# į kitą užklausą įterpia grąžintus atsakymo objektus. Kode aiškiai paeiliui iškviečiamas kiekvienas agentas. Nors Python ir C# naudoja Agent Framework **agentus**, nė viename iš šių trijų pavyzdžių nesukuriama Agent Framework darbo seka: seką rankiniu būdu apibrėžia programos kodas.

**Tikėtinas rezultatas:** Galite tiksliai nustatyti, kokį tekstą gauna kiekvienas agentas. Šiuose pavyzdžiuose Tyrėjas neturi žiniatinklio paieškos įrankio: jo „tyrimas“ sugeneruojamas iš modelio turimų žinių, o ne iš patikrintų įrodymų. Redaktorius gali palyginti juodraštį su pastabomis, bet negali savarankiškai nustatyti, ar pastabos teisingos.

> **Patarimas:** Vertinimas `ACCEPT` arba `REVISE` čia tėra sugeneruotas tekstas. Pavyzdžiai jį išveda, bet jo neapdoroja, nekartoja užklausos ir netaiko publikavimo taisyklių.

### 3 pratimas – pridėkite ketvirtą agentą

Pasirinkto pavyzdžio kopiją papildykite antraščių kūrėju po redaktoriaus iškvietimo. Nurodykite jam pasiūlyti tris skirtingas antraštes ir perduokite juodraštį. Naudokite tą patį kūrimo šabloną kaip esamiems agentams: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`arba C# `chatClient.AsAIAgent(...)`.

Įterpkite atitinkamą pavyzdį po to, kai išvedamas redaktoriaus vertinimas, bet prieš valymo veiksmus. Šiuose fragmentuose naudojami pavyzdžiuose jau sukurti kintamieji; tai nėra atskiros programos.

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

Palikite fragmentą esamame `try` bloke, kad klientas liktų atidarytas.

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

**Tikėtinas rezultatas:** Naujasis žingsnis išveda juodraščiu pagrįstus antraščių pasiūlymus. Esamoje sekoje šis žingsnis vykdomas nepriklausomai nuo redaktoriaus vertinimo. Jei norite, kad jis būtų vykdomas tik patvirtinus, aiškiai įgyvendinkite ir patikrinkite šį sprendimą, o ne manykite, kad tekstinis vertinimas yra patikimas.

Vietoj to galite pridėti „faktų tikrintoją“, kuris palygina teiginius su pateiktomis pastabomis. Vadinkite jį **nuoseklumo tikrintuvu** nebent jis turi prieigą prie nepriklausomų ir patikimų šaltinių.

### 4 pratimas – suprojektuokite darbo seką

Prieš rašydami kodą pasirinkite sritį ir aprašykite kiekvieno vaidmens įvestis bei išvestis:

| Sritis | Sekos pavyzdys |
|--------|------------------|
| Kodo peržiūra | Analitikas → Recenzentas → Santraukos rengėjas |
| Klientų aptarnavimas | Klasifikatorius → Atsakymo rengėjas → Kokybės tikrintojas |
| Švietimas | Viktorinos kūrėjas → Atsakytojas → Vertintojas |
| Duomenų analizė | Interpretatorius → Analitikas → Ataskaitos rengėjas |

1. Apibrėžkite tris vaidmenis ir jų instrukcijas.
2. Nuspręskite, kokia informacija perduodama kiekvienam žingsniui ir kas daroma, jei atsakymo nėra.
3. Įgyvendinkite nuoseklią versiją, naudodami savo kalbos pavyzdį.
4. Pasirinktinai pridėkite taisymų ciklą su maksimaliu bandymų skaičiumi ir aiškiu rezultatu, kai riba pasiekiama.

**Tikėtinas rezultatas:** Galite paaiškinti iškvietimų tvarką, kiekvieno vaidmens gaunamą kontekstą ir tai, kada darbo seka sustoja. Grįžtamojo ryšio ciklas yra papildymas, o ne jau pavyzdyje esanti funkcija.

---

## Orkestravimo šablonai

### Nuoseklus konvejeris

![Nuoseklus konvejeris](../../../translated_images/lt/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Nuosekliame konvejeryje kiekvienas etapas vykdomas po ankstesniojo. Jį paprasta derinti, nes galite patikrinti kiekvieną perdavimą.

### Grįžtamojo ryšio ciklas

![Grįžtamojo ryšio ciklas](../../../translated_images/lt/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Recenzentas gali paprašyti bandyti dar kartą. Įgyvendinkite aiškų sprendimą, bandymų ribą ir klaidų apdorojimą; vien modelio vertinimas nėra patikimas valdymo mechanizmas.

### Bendras kontekstas

![Bendras kontekstas](../../../translated_images/lt/part6-shared-context.63704188ab4995e4.webp)

Bendras klientas arba modelis leidžia išvengti pakartotinio parengimo, bet savaime nebendrina pokalbių istorijos. Pavyzdžiuose pastabos ir juodraštis aiškiai perduodami užklausose. Didesnėms darbo sekoms [Agent Framework nuoseklusis orkestravimas](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) siūlo darbo sekų kūrimo priemones; pokalbių perdavimas jose skiriasi nuo šių rankiniu būdu parašytų užklausų, todėl nesitikėkite, kad veikimas bus toks pat, ir skaitykite vadovą.

---

## Svarbiausios išvados

| Sąvoka | Ką sužinojote |
|---------|-----------------|
| Specializacija | Instrukcijos kiekvienam agentui suteikia atskirą vaidmenį. |
| Perdavimai | Programos kodas perduoda pasirinktas išvestis vėlesniems žingsniams. |
| Orkestravimas | Pavyzdžiuose agentai iškviečiami nuosekliai; juose nenaudojama darbo sekų kūrimo priemonė. |
| Tikrinimas | Sugeneruotus tyrimus ir redakcinius vertinimus reikia patikrinti nepriklausomai. |
| Grįžtamasis ryšys | Pakartojimus ir sustabdymo sąlygas reikia įgyvendinti aiškiai. |

## Ištekliai

- [Foundry Local integravimas su Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [OpenAI integravimas su Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Nuoseklusis orkestravimas](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Tolesni veiksmai

Pereikite prie [7 dalis. Zava kūrybinis rašytojas](part7-zava-creative-writer.md) ir susipažinkite su didesne kelių agentų programa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->