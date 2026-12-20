![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 6&#46; osa&#58; mitme agendiga töövood

> **Eesmärk:** Ühenda spetsialiseeritud agendid kohalikuks järjestikuseks töövooks ja mõista, kuidas teave nende vahel liigub&#46;

## Miks kasutada mitut agenti?

5&#46; osas andsid ühele agendile rolli&#46; Mitme agendiga töövoog jagab suurema ülesande väiksemateks rollideks&#58; näiteks üks agent pakub välja märkmed, teine kirjutab mustandi ja kolmas vaatab selle üle&#46;

Selline eraldamine muudab iga sammu kontrollimise lihtsamaks, kuid ei taga automaatselt tulemuste täpsust&#46; Iga agent võib vigu korrata või tekitada, seega kontrolli olulisi väiteid usaldusväärsetest allikatest&#46;

![Mitme agendiga töövoog](../../../translated_images/et/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Muster | Kirjeldus |
|---------|-------------|
| Järjestikune | Ühe sammu väljundist saab järgmise sammu sisend&#46; |
| Tagasisideahel | Hindaja tagasiside käivitab parandamise, millele kehtib peatumisreegel&#46; |
| Ühine mudel | Agendid kasutavad sama kohalikku mudelit või lõpp&#45;punkti, kuid erinevaid juhiseid&#46; See ei jaga automaatselt nende vestlusajalugu&#46; |
| Struktureeritud üleandmine | Valideeritud struktuur, näiteks JSON&#45;objekt, võib muuta väljundite töötlemise lihtsamaks&#46; |

---

## Harjutused

### Harjutus 1 – käivita mitme agendiga töötlusahel

Näidetes kasutatakse järjestust Uurija → Kirjutaja → Toimetaja&#46; Vali keel ja käivita kogu näide hoidla juurkataloogist&#46; Mudeli ja käivituskeskkonna pakkuja esmakordne allalaadimine võib võtta aega&#46;

<details>
<summary><strong>🐍 Python</strong></summary>

Python 3&#46;11–3&#46;14 korral seadista töötoa keskkond&#58;

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

macOS&#45;is või Linuxis&#58;

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Loe [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py)&#46; See loob ühe `Agent` abil kolm Agent Frameworki objekti `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Loe [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs)&#46; See kasutab näites käsitsi loodud `ChatAgent`kolme eksemplari, mitte Microsoft Agent Frameworki&#46; Eksemplarid jagavad OpenAI klienti, mis on suunatud kohalikule teenusele; see mitme agendiga ümbris ei säilita vestlusajalugu&#46;

Kasuta Node&#46;js&#45;i versiooni 22 või uuemat, nagu töötoa `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Loe [`MultiAgent.cs`](../../../csharp/MultiAgent.cs)&#46; See kasutab `AsAIAgent()` üht kohalikku OpenAI vestlusklienti, et luua kolm Agent Frameworki agenti&#46; Projekt sihib &#46;NET 10&#45;t&#46;

</details>

**Oodatav tulemus:** Programm väljastab uurimismärkmed, mustandi ja toimetaja hinnangu&#46; Pythoni näide kasutab `phi-4-mini`; JavaScripti ja C# näited kasutavad `phi-3.5-mini`&#46; Väljund ja mudelite saadavus võivad erineda&#46; Vajaduse korral vali mõni muu saadaolev vestlusaliase nimi&#46;

### Harjutus 2 – jälgi üleandmisi

Leia oma näitest need kolm kutset ja jälgi andmete liikumist&#58;

1. “ **Uurija** saab teema ja koostab märkmed&#46;
2. “ **Kirjutaja** saab need märkmed ja kirjutab artikli mustandi&#46;
3. “ **Toimetaja** saab nii märkmed kui ka mustandi ning annab hinnangu&#46;

Pythonis ja JavaScriptis kasutavad üleandmised eelmise tulemuse `.text`; C# põimib tagastatud vastuseobjektid järgmisse viipa&#46; Kood kutsub iga agendi selgesõnaliselt järjest&#46; Kuigi Python ja C# kasutavad Agent Frameworki **agente**, , ei loo ükski neist kolmest näitest Agent Frameworki töövoogu&#58; järjestus on rakenduskoodi sisse käsitsi kirjutatud&#46;

**Oodatav tulemus:** Oskad täpselt kindlaks teha, millise teksti iga agent saab&#46; Nendes näidetes pole uurijal veebist otsimise tööriista&#58; tema „uurimistöö” genereeritakse mudeli olemasolevate teadmiste põhjal, mitte kontrollitud tõendite alusel&#46; Toimetaja saab mustandit märkmetega võrrelda, kuid ei saa iseseisvalt kindlaks teha, kas märkmed on tõesed&#46;

> **Nõuanne:** Hinnang `ACCEPT` või `REVISE` on siin lihtsalt genereeritud tekst&#46; Näited väljastavad selle, kuid ei parsita seda, proovi uuesti ega rakenda avaldamisreegleid&#46;

### Harjutus 3 – lisa neljas agent

Laienda oma valitud näite koopiat nii, et pärast toimetaja kutset lisanduks pealkirjade kirjutaja&#46; Anna sellele juhised pakkuda välja kolm erinevat pealkirja ja edasta sellele mustand&#46; Kasuta sama loomismustrit nagu olemasolevate agentide puhul&#58; Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`või C# `chatClient.AsAIAgent(...)`.

Lisa vastav näide pärast toimetaja hinnangu väljastamist, kuid enne koristamist&#46; Need koodilõigud kasutavad näidetes juba loodud muutujaid; need ei ole iseseisvad programmid&#46;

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

Hoia koodilõik olemasoleva `try` ploki sees, et klient oleks endiselt avatud&#46;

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

**Oodatav tulemus:** Uus samm väljastab mustandil põhinevad pealkirjasoovitused&#46; Olemasolevas järjestuses käivitatakse see toimetaja hinnangust olenemata&#46; Kui soovid, et see käivituks ainult heakskiidu korral, rakenda ja valideeri see otsus sõnaselgelt, selle asemel et eeldada tekstilise hinnangu usaldusväärsust&#46;

Võid selle asemel lisada „faktikontrollija”, kes võrdleb väiteid esitatud märkmetega&#46; Kirjelda seda kui **kooskõlakontrollijat** välja arvatud juhul, kui sellel on juurdepääs sõltumatutele ja usaldusväärsetele allikatele&#46;

### Harjutus 4 – kavanda töövoog

Vali valdkond ning kirjelda iga rolli sisendeid ja väljundeid enne koodi kirjutamist&#58;

| Valdkond | Näidisjärjestus |
|--------|------------------|
| Koodiülevaatus | Analüüsija → Ülevaataja → Kokkuvõtte koostaja |
| Klienditugi | Klassifitseerija → Vastaja → Kvaliteedikontrollija |
| Haridus | Viktoriini koostaja → Vastaja → Hindaja |
| Andmeanalüüs | Tõlgendaja → Analüütik → Raportöör |

1. Määra kolm rolli ja nende juhised&#46;
2. Otsusta, milline teave igale sammule edastatakse ja mis juhtub vastuse puudumisel&#46;
3. Rakenda oma keele näite põhjal järjestikune versioon&#46;
4. Soovi korral lisa parandamistsükkel, millel on maksimaalne katsete arv ja selge tulemus juhuks, kui piir saavutatakse&#46;

**Oodatav tulemus:** Oskad selgitada kutsete järjekorda, iga rolli saadavat konteksti ja töövoo peatumise tingimusi&#46; Tagasisideahela lisamine on laiendus, mitte näites juba olemas olev funktsioon&#46;

---

## Orkestreerimismustrid

### Järjestikune töötlusahel

![Järjestikune töötlusahel](../../../translated_images/et/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Järjestikuses töötlusahelas käivitatakse iga etapp pärast eelmist&#46; Seda on lihtne siluda, sest saad kontrollida iga üleandmist&#46;

### Tagasisideahel

![Tagasisideahel](../../../translated_images/et/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Ülevaataja võib paluda uut katset&#46; Rakenda selgesõnaline otsus, katsete ülempiir ja veakäsitlus; mudeli hinnang üksi pole usaldusväärne juhtmehhanism&#46;

### Jagatud kontekst

![Jagatud kontekst](../../../translated_images/et/part6-shared-context.63704188ab4995e4.webp)

Ühine klient või mudel säästab seadistusaega, kuid ei jaga iseenesest vestlusajalugu&#46; Näited edastavad märkmed ja mustandi viipades selgesõnaliselt&#46; Suuremate töötlusahelate jaoks [Agent Frameworki järjestikune orkestreerimine](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) pakub töövoogude koostajaid; selle vestluste üleandmised erinevad käsitsi kirjutatud viipadest, seega loe juhendit, selle asemel et eeldada samasugust käitumist&#46;

---

## Põhipunktid

| Mõiste | Mida õppisid |
|---------|-----------------|
| Spetsialiseerumine | Juhised annavad igale agendile eraldi rolli&#46; |
| Üleandmised | Rakenduskood edastab valitud väljundid järgmistele sammudele&#46; |
| Orkestreerimine | Näited kutsuvad agente järjest; neis ei kasutata raamistiku töövoogude koostajat&#46; |
| Kontrollimine | Genereeritud uurimistulemused ja toimetaja hinnangud vajavad sõltumatut kontrolli&#46; |
| Tagasiside | Uuesti proovimine ja peatumistingimused tuleb selgesõnaliselt rakendada&#46; |

## Ressursid

- [Agent Frameworki Foundry Locali integratsioon](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Agent Frameworki OpenAI integratsioon](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Järjestikune orkestreerimine](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Järgmised sammud

Jätka [7&#46; osa&#58; Zava loovkirjutaja](part7-zava-creative-writer.md) et uurida suuremat mitme agendiga rakendust&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->