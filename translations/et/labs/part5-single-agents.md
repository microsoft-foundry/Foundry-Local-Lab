![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 5&#58; AI&#45;agentide loomine Agent Frameworkiga

> **Eesmärk:** Loo juhiste ja määratletud rolliga agent, mida käitab kohalik Foundry Locali mudel&#46;

## Mis on AI&#45;agent?

3&#46; osas saatsid mudelile viiba&#46; Agent lisab mudeli ümber juhised ja võimaluse ülesandeid täita&#58; näiteks võid paluda tal tegutseda abivalmi koodiülevaatajana&#46; Mõned agendid saavad kasutada ka tööriistu või säilitada vestluse ajalugu, kuid need võimalused tuleb seadistada; sõna „agent” ei taga neid&#46;

Selles laboris käivitad agendi, muudad selle rolli ja uurid, kuidas voorude vahel konteksti edasi kanda&#46; Vastuse loob endiselt mudel, seega kontrolli olulisi tulemusi&#46;

![ChatAgenti muster](../../../translated_images/et/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) pakub agentide abstraktsioone eri mudelipakkujate jaoks&#46; Python kasutab Foundry Locali integratsiooni&#46; C# pakendab üldise OpenAI&#45;ga ühilduva vestlusklienti, mis on suunatud kohalikule teenusele; raamistiku [Foundry Locali integratsioonijuhend](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) ei loetle praegu natiivset &#46;NET&#45;i pakkujat&#46; JavaScripti näide rakendab selle asemel väikese **käsitsi kirjutatud** `ChatAgent` ümbrise OpenAI kliendi ümber; see pole Agent Frameworki integratsioon&#46;

| Mõiste | Selles töötoas |
|---------|------------------|
| Klient | Ühendab agendi kohaliku mudeliga&#46; |
| Juhised | Kirjeldavad rolli ja soovitud käitumist&#46; |
| Käivitamine | Saadab ülesande ja saab vastuse&#46; |
| Seanss või ajalugu | Kannab varasemad voorud edasi, kui seda selgesõnaliselt uuesti kasutatakse&#46; |

---

## Harjutused

### Harjutus 1 – agendi mustri mõistmine

Agent ühendab mudelikliendi juhiste ja käivitamisega&#46; Juhised erinevad kasutaja sõnumist&#58; need kirjeldavad agendi püsivat rolli, samal ajal kui kasutaja sõnum annab talle ülesande selleks käivituseks&#46;

Mõtle koodiülevaataja peale&#46; Selle juhised võivad paluda konstruktiivset tagasisidet; kasutaja sõnum annab ülevaatamiseks koodi&#46; Kuidas võiks vastus muutuda, kui juhised paluksid selle asemel lühikest kokkuvõtet?

### Harjutus 2 – ühe agendi näite käivitamine

Vali üks keel&#46; Esimesel käivitamisel võidakse alla laadida mudel ja käituskeskkonna pakkujad, seega varu aega ja kettaruumi&#46; Näidetes kasutatakse eri aliaseid&#58; Python kasutab `phi-4-mini`; JavaScript ja C# kasutavad `phi-3.5-mini`&#46; Kui alias pole saadaval, vali ühilduv vestlusmudel siit&#58; `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Kasuta Python 3&#46;11–3&#46;14&#46; Seadista töötoa keskkond hoidla juurkaustast&#58;

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

macOS&#45;is või Linuxis&#58;

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Vaata [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py)&#46; See impordib `Agent` moodulist `agent_framework` ja `FoundryLocalClient` moodulist `agent_framework.foundry`, loob `FoundryLocalClient(model=alias)`ning annab selle edasi `Agent(client=client, ...)`&#46; See prindib `result.text`, seejärel kasutab `agent.run(..., stream=True)` voogvastuse jaoks&#46; Klient valmistab ette mudeli ja kohaliku HTTP&#45;teenuse; näidis sulgeb väljumisel kliendi ja halduri&#46; Vaata [ametlikku Foundry Locali integratsiooni](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Kasuta Node&#46;js 22 või uuemat&#46; Vaata [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` tagastab halduri, mis käivitab veebiteenuse&#46; Näidis laadib mudeli ja loob OpenAI kliendi, kasutades leitud URL&#45;i koos `/v1`&#46; Selle enda `ChatAgent` saadab juhised, salvestatud ajaloo ja kasutaja sõnumi; see salvestab iga vooru mälusisesesse massiivi&#46;

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Vaata [`SingleAgent.cs`](../../../csharp/SingleAgent.cs)&#46; Näidis valmistab ette käituskeskkonna pakkujad ja mudeli, käivitab kohaliku teenuse ning loob OpenAI `ChatClient` kliendi, mis osutab leitud URL&#45;ile&#46; `AsAIAgent()` pakendab selle kliendi Agent Frameworki agendiks `AIAgent`. `RunAsync()` tagastab vastuse; `RunStreamingAsync()` väljastab uuendusi&#46; Projekt on suunatud &#46;NET 10&#45;le ja viitab versioonile `Microsoft.Agents.AI.OpenAI` 1&#46;28&#46;0&#46; Uuemate versioonide puhul vaata [Agent Frameworki väljalaskemärkmeid](https://github.com/microsoft/agent-framework/releases) ja [ametlikku OpenAI integratsiooni](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Oodatav tulemus:** Python ja C# prindivad täieliku nalja ja voogvastuse&#46; JavaScripti näide prindib ühe täieliku vastuse&#46; Sõnastus varieerub mudeli ja käivituse järgi&#46;

> **Tõrkeotsing:** Kui mudelit ei leita või see ei laadi, kontrolli saadaolevaid aliaseid ja riistvara osades 1–2&#46; Kontrolli valitud projekti manifestist sõltuvuste versioone, mitte ära sega näiteid vanematest SDK&#45;dest&#46;

### Harjutus 3 – rolli muutmine

Juhised aitavad agendi vastust kujundada&#46; Proovi üht järgmistest rollidest, asendades `instructions` teksti enda valitud näites&#58;

| Roll | Juhiste näide |
|---------|----------------------|
| Koodiülevaataja | „Anna konstruktiivset tagasisidet loetavuse ja korrektsuse kohta&#46;” |
| Reisijuht | „Paku külastajale tegevusi ja selgita lühidalt iga valikut&#46;” |
| Sokraatiline juhendaja | „Juhenda õppijat küsimustega, selle asemel et kohe vastust anda&#46;” |
| Tehniline kirjutaja | „Selgita tehnilisi ideid selgelt ja lisa lühike näide&#46;” |

1. Muuda kasutaja viip rolliga sobivaks&#46;
2. Käivita näide uuesti ja võrdle vastust algsega&#46;
3. Muuda juhised täpsemaks ja proovi veel kord&#46;

**Oodatav tulemus:** Vastus peaks peegeldama uut rolli, kuigi juhis ei taga õiget ega nõuetele vastavat väljundit&#46;

### Harjutus 4 – konteksti edasi kandmine voorude vahel

Agendi juhised ei tähenda automaatselt, et eraldi kutsed jagavad vestlust&#46; Üks **seanss** säilitab vestluse konteksti; kasuta seda mõlema kutse puhul uuesti&#46; Töötoa Pythoni ja C# ühe agendi näidised ei edasta jagatud seanssi, seega ei tohiks nende kahte kutset esitada mälu demonstreerimisena&#46; Selle harjutuse jaoks muuda enne kutsete asendamist agendi juhised kujule „Sa oled abivalmis assistent”&#46;

Pythoni näites lisa pärast `agent`loomist asenda mittevoogedastuse ja voogedastuse näidisplokid osas `try` järgmisega&#58;

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

C# näites lisa pärast `joker`loomist asenda kood alates `var prompt` kuni voogväljundini järgmisega&#58;

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Need on täiendused olemasolevate näidismeetodite sees, mitte eraldiseisvad failid&#46; JavaScripti ühe agendi näide säilitab juba `this.history`&#46; Asenda selle olemasolev `agent.run()` väljakutse ja printimiskäsk enne puhastamist järgmisega&#58;

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Mõlemad kutsed kasutavad sama agendi eksemplari&#46; Selle ajalugu on ainult mälus ja läheb protsessi lõppedes kaotsi&#46;

**Oodatav tulemus:** Teine vastus võib kasutada esimeses voorus öeldud nime&#46; Kui ei kasuta, kontrolli sõnumeid või seanssi ja proovi uuesti; genereeritud vastused pole deterministlikud&#46; Vaata [Agent Frameworki vestluste ja mälu juhendit](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Harjutus 5 – struktureeritud väljundi küsimine

Palu agendil tagastada JSON&#45;objekt, millel on `sentiment` ja `summary` väljad lühikese lause jaoks&#46; Järgnev Pythoni harjutus põhineb olemasoleval ühe agendi näitel&#58; lisa `import json` selle importide lähedale, muuda agendi juhised kujule `Return only JSON with string fields sentiment and summary.`ja asenda näidiskutsed osas `try` järgmisega&#58;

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

JavaScriptis või C#rakenda juhistele sama muudatus ning kasuta näite tagastatud teksti koos `JSON.parse` või `System.Text.Json.JsonDocument.Parse`vastavalt&#46; Käsitle parsimisvigu ja kontrolli enne kasutamist, et mõlemad väljad oleksid olemas ning sisaldaksid stringe&#46; Käivita näide mitu korda ja võrdle valideerimise ebaõnnestumisel töötlemata vastuseid&#46;

**Oodatav tulemus:** Võid saada kasuliku JSON&#45;objekti, kuid ainult juhised ei sunni skeemi järgima ega taga kehtivat vastust&#46; Ära kunagi käsitle mudeli enda raporteeritud kindlust kalibreeritud tõenäosusena&#46; Toetatud struktureeritud väljundi võimaluste kohta vaata [Agent Frameworki struktureeritud väljundi juhendit](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Peamised järeldused

| Mõiste | Mida õppisid |
|---------|-----------------|
| Roll | Juhised suunavad käitumist, kuid ei taga seda&#46; |
| Raamistik ja kohandatud kood | Python ja C# kasutavad Agent Frameworki; JavaScript rakendab oma ümbrise&#46; |
| Vestlus | Konteksti edasi kandmiseks kasuta sama seanssi uuesti või säilita ajalugu selgesõnaliselt&#46; |
| Struktureeritud väljund | Parsi ja valideeri mudeli väljundit ka siis, kui küsitakse JSON&#45;i&#46; |
| Kohalik käitamine | Foundry Local käitab mudelit seadmes; algsed allalaadimised vajavad internetiühendust&#46; |

## Järgmised sammud

Jätka [Osa 6&#58; mitme agendiga töövood](part6-multi-agent-workflows.md) spetsialiseeritud agentide ühendamiseks töövoogu&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->