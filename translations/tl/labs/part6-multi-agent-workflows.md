![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagi 6: Mga Daloy ng Trabahong Multi-Agent

> **Layunin:** Pag-ugnayin ang mga espesyalisadong agent sa isang lokal at sunod-sunod na daloy ng trabaho, at unawain kung paano ipinapasa ang impormasyon sa pagitan nila.

## Bakit Multi-Agent?

Sa Bahagi 5, binigyan mo ng tungkulin ang isang agent. Hinahati ng daloy ng trabahong multi-agent ang mas malaking gawain sa mas maliliit na tungkulin: halimbawa, may agent na nagmumungkahi ng mga tala, may isa pang sumusulat ng burador, at may ikatlong sumusuri nito.

Dahil sa paghihiwalay na ito, mas madaling siyasatin ang bawat hakbang, pero hindi nito awtomatikong ginagawang tama ang mga resulta. Maaaring maulit o makapagdagdag ng mga pagkakamali ang bawat agent, kaya tiyakin ang mahahalagang pahayag gamit ang mga mapagkakatiwalaang sanggunian.

![Daloy ng Trabahong Multi-Agent](../../../translated_images/tl/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Padron | Paglalarawan |
|---------|-------------|
| Sunod-sunod | Nagiging input ng susunod na hakbang ang output ng naunang hakbang. |
| Ikot ng puna | Nag-uudyok ng rebisyon ang puna ng tagasuri, ayon sa isang tuntunin sa paghinto. |
| Iisang modelo | Iisang lokal na modelo o endpoint ang ginagamit ng mga agent, pero magkaiba ang mga tagubilin sa kanila. Hindi nito awtomatikong pinagsasaluhan ang mga kasaysayan ng kanilang pag-uusap. |
| Nakabalangkas na pagpasa | Maaaring mapadali ng napatunayang istruktura, gaya ng JSON object, ang pagproseso ng mga output. |

---

## Mga Ehersisyo

### Ehersisyo 1 - Patakbuhin ang Multi-Agent Pipeline

Gumagamit ang mga halimbawa ng pagkakasunod-sunod na Researcher → Writer → Editor. Pumili ng wika at patakbuhin ang buong halimbawa mula sa ugat ng repository. Maaaring magtagal ang unang pag-download ng modelo at execution provider.

<details>
<summary><strong>🐍 Python</strong></summary>

Gamit ang Python 3.11–3.14, ihanda ang kapaligiran ng workshop:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Sa macOS o Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Basahin [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py)Lumilikha ito ng tatlong object na Agent Framework `Agent` gamit ang iisang `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Basahin [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs)Gumagamit ito ng tatlong instance ng pasadyang isinulat na `ChatAgent`halimbawa, hindi ng Microsoft Agent Framework. Gumagamit ang mga instance ng iisang OpenAI client na nakaturo sa lokal na serbisyo; hindi nagtatago ng kasaysayan ng pag-uusap ang multi-agent wrapper na ito.

Gamitin ang Node.js 22 o mas bago, gaya ng nakasaad sa `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Basahin [`MultiAgent.cs`](../../../csharp/MultiAgent.cs)Gumagamit ito ng `AsAIAgent()` upang lumikha ng tatlong Agent Framework agent mula sa iisang lokal na OpenAI chat client. .NET 10 ang target ng proyekto.

</details>

**Inaasahang resulta:** Nagpi-print ang programa ng mga tala sa pananaliksik, isang burador, at hatol ng editor. Ginagamit ng halimbawa sa Python ang `phi-4-mini`; ginagamit naman ng JavaScript at C# ang `phi-3.5-mini`. Nag-iiba-iba ang output at kung aling mga modelo ang magagamit. Kung kinakailangan, pumili ng ibang available na chat alias.

### Ehersisyo 2 - Subaybayan ang Pagpasa

Hanapin ang tatlong tawag na ito sa iyong halimbawa at subaybayan ang data:

1. Tumatanggap ang **Researcher** ng paksa at gumagawa ng mga tala.
2. Tumatanggap ang **Writer** ng mga talang iyon at bumubuo ng artikulo.
3. Tumatanggap ang **Editor** ng mga tala at ng burador, at gumagawa ng hatol.

Sa Python at JavaScript, ginagamit ng pagpasa ang `.text`ng naunang resulta; ini-interpolate naman ng C# ang mga response object na ibinalik sa susunod na prompt. Tahasang tinatawag ng code ang bawat agent ayon sa pagkakasunod-sunod. Bagama't ginagamit ng Python at C# ang mga agent ng Agent Framework **,**, wala sa tatlong halimbawang ito ang bumubuo ng workflow ng Agent Framework: manu-manong isinulat na code ng application ang nagtatakda ng pagkakasunod-sunod.

**Inaasahang resulta:** Matutukoy mo nang eksakto kung anong teksto ang natatanggap ng bawat agent. Walang tool para sa paghahanap sa web ang Researcher sa mga halimbawang ito: mula sa dati nang kaalaman ng modelo nabubuo ang “pananaliksik” nito, hindi mula sa napagtibay na ebidensiya. Maaaring ihambing ng Editor ang burador at mga tala, pero hindi nito malayang matitiyak na totoo ang mga tala.

> **Tip:** Ang hatol na `ACCEPT` o `REVISE` ay teksto lang na nabuo ng modelo rito. Ipi-print ito ng mga halimbawa; hindi nila ito binibigyang-kahulugan, inuulit ang pagsubok, o ipinapatupad ang mga tuntunin sa paglalathala.

### Ehersisyo 3 - Magdagdag ng Ikaapat na Agent

Palawakin ang kopya ng napili mong halimbawa sa pamamagitan ng pagdaragdag ng headline writer pagkatapos ng tawag sa editor. Atasan itong magmungkahi ng tatlong magkakaibang headline at ipasa rito ang burador. Gamitin ang kaparehong paraan ng pagbuo sa mga kasalukuyang agent: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, o C# `chatClient.AsAIAgent(...)`.

Ilagay ang katumbas na halimbawa pagkatapos mai-print ang hatol ng editor, pero bago linisin ang mga resource. Ginagamit ng mga snippet na ito ang mga variable na nagawa na ng mga halimbawa; hindi magkakahiwalay na program ang mga ito.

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

Panatilihin ang snippet sa loob ng kasalukuyang `try` block para manatiling bukas ang client.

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

**Inaasahang resulta:** Magpi-print ang bagong hakbang ng mga mungkahing headline batay sa burador. Sa kasalukuyang pagkakasunod-sunod, tatakbo ito anuman ang hatol ng editor. Kung gusto mong tumakbo lamang ito kapag tinanggap ang burador, tahasang ipatupad at patunayan ang pasyang iyon sa halip na ipagpalagay na maaasahan ang hatol na teksto.

Sa halip, maaari kang magdagdag ng “fact checker” na naghahambing ng mga pahayag sa mga ibinigay na tala. Ilarawan ito bilang **tagasuri ng pagkakatugma** maliban kung may access ito sa mga independiyente at mapagkakatiwalaang sanggunian.

### Ehersisyo 4 - Magdisenyo ng Workflow

Pumili ng larangan at ilarawan ang mga input at output ng bawat tungkulin bago magsulat ng code:

| Larangan | Halimbawang pagkakasunod-sunod |
|--------|------------------|
| Pagsusuri ng code | Tagasuri → Reviewer → Tagabuod |
| Suporta sa customer | Classifier → Tagasagot → Tagasuri ng kalidad |
| Edukasyon | Tagagawa ng pagsusulit → Tagasagot → Tagapagmarka |
| Pagsusuri ng datos | Interpreter → Analyst → Reporter |

1. Tukuyin ang tatlong tungkulin at ang mga tagubilin para sa mga ito.
2. Magpasya kung anong impormasyon ang ipinapasa sa bawat hakbang at kung ano ang mangyayari kapag walang natanggap na tugon.
3. Magpatupad ng sunod-sunod na bersyon gamit ang halimbawang para sa iyong wika.
4. Opsyonal na magdagdag ng ikot ng rebisyon na may takdang maximum na bilang ng pagsubok at malinaw na kinalabasan kapag naabot ang limitasyon.

**Inaasahang resulta:** Maipaliliwanag mo ang pagkakasunod-sunod ng mga tawag, ang kontekstong natatanggap ng bawat tungkulin, at kung kailan humihinto ang workflow. Dagdag na hakbang ang pagdaragdag ng ikot ng puna; hindi ito tampok na mayroon na sa halimbawa.

---

## Mga Padron ng Orkestra

### Sunod-sunod na Pipeline

![Sunod-sunod na Pipeline](../../../translated_images/tl/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Sa sunod-sunod na pipeline, tumatakbo ang bawat yugto pagkatapos ng naunang yugto. Madali itong i-debug dahil masusuri mo ang bawat pagpasa.

### Ikot ng Puna

![Ikot ng Puna](../../../translated_images/tl/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Maaaring humiling ang reviewer ng isa pang pagsubok. Magpatupad ng tahasang pasya, limitasyon sa bilang ng pagsubok, at paghawak ng error; hindi maaasahang mekanismo ng pagkontrol ang hatol lang ng isang modelo.

### Pinagsasaluhang Konteksto

![Pinagsasaluhang Konteksto](../../../translated_images/tl/part6-shared-context.63704188ab4995e4.webp)

Nakatitipid sa paghahanda ang iisang client o modelo, pero hindi nito kusang pinagsasaluhan ang kasaysayan ng pag-uusap. Tahasang ipinapasa ng mga halimbawa ang mga tala at burador sa mga prompt. Para sa mas malalaking pipeline, [sunod-sunod na orkestra ng Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) ang nagbibigay ng mga workflow builder; naiiba ang paraan ng pagpasa ng pag-uusap nito sa mga prompt na isinulat nang mano-mano, kaya sumangguni sa gabay sa halip na ipagpalagay na magkapareho ang asal ng mga ito.

---

## Mahahalagang Punto

| Konsepto | Mga Natutuhan Mo |
|---------|-----------------|
| Espesyalisasyon | Nagbibigay ang mga tagubilin sa bawat agent ng natatanging tungkulin. |
| Pagpasa | Ipinapasa ng code ng application ang mga piling output sa mga susunod na hakbang. |
| Orkestra | Sunod-sunod na tinatawag ng mga halimbawa ang mga agent; hindi sila gumagamit ng workflow builder ng isang framework. |
| Pagpapatunay | Kailangang suriin nang hiwalay ang pananaliksik na nabuo ng modelo at ang mga hatol ng editor. |
| Puna | Kailangang tahasang ipatupad ang mga muling pagsubok at kundisyon sa paghinto. |

## Mga Sanggunian

- [Integrasyon ng Foundry Local para sa Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integrasyon ng OpenAI para sa Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sunod-sunod na orkestra](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Mga Susunod na Hakbang

Magpatuloy sa [Bahagi 7: Malikhaing Manunulat na Zava](part7-zava-creative-writer.md) upang tuklasin ang isang mas malaking application na multi-agent.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->