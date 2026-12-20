![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagi 5: Pagbuo ng mga AI Agent gamit ang Agent Framework

> **Layunin:** Bumuo ng agent na may mga tagubilin at tinukoy na papel, na pinapagana ng isang lokal na modelo ng Foundry Local.

## Ano ang AI Agent?

Sa Bahagi 3, nagpadala ka ng prompt sa isang modelo. Nagdaragdag ang agent ng mga tagubilin at paraan para magpatakbo ng mga gawain gamit ang modelong iyon: halimbawa, maaari mo itong utusang kumilos bilang matulunging tagasuri ng code. Maaari ring gumamit ng mga tool o magpanatili ng kasaysayan ng pag-uusap ang ilang agent, pero kailangang i-configure ang mga kakayahang ito; hindi awtomatikong taglay ang mga ito dahil lang tinawag itong “agent”.

Sa lab na ito, magpapatakbo ka ng agent, babaguhin ang papel nito, at susubukan kung paano panatilihin ang konteksto sa pagitan ng mga palitan. Ang modelo pa rin ang bumubuo ng sagot, kaya suriin ang mahahalagang resulta.

![Padron ng ChatAgent](../../../translated_images/tl/part5-agent-pattern.36289d1421169525.webp)

## Ang Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) ay nagbibigay ng mga abstraksiyon para sa agent na gumagana sa iba't ibang provider ng modelo. Ginagamit ng Python ang integrasyon nito sa Foundry Local. Ang C# ay bumabalot sa isang pangkalahatang OpenAI-compatible na chat client na nakaturo sa lokal na serbisyo; sa kasalukuyan, hindi nakalista sa [gabay sa integrasyon ng Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) ng framework ang isang native na .NET provider. Sa halip, nagpapatupad ang halimbawa sa JavaScript ng maliit at **isinulat nang mano-mano** `ChatAgent` na wrapper para sa OpenAI client; hindi ito integrasyon sa Agent Framework.

| Konsepto | Sa workshop na ito |
|---------|------------------|
| Client | Ikinokonekta ang agent sa isang lokal na modelo. |
| Mga tagubilin | Inilalarawan ang papel at inaasahang asal. |
| Pagpapatakbo | Nagpapadala ng gawain at tumatanggap ng tugon. |
| Session o kasaysayan | Nagdadala ng mga naunang palitan kapag tahasang ginamit muli. |

---

## Mga Ehersisyo

### Ehersisyo 1 - Unawain ang Padron ng Agent

Pinagsasama ng agent ang isang model client, mga tagubilin, at isang pagtawag dito. Naiiba ang mga tagubilin sa mensahe ng user: inilalarawan ng mga ito ang patuloy na papel ng agent, samantalang binibigyan ito ng mensahe ng user ng gawain para sa kasalukuyang pagpapatakbo.

Isaalang-alang ang isang tagasuri ng code. Maaaring hilingin ng mga tagubilin nito na magbigay ng nakatutulong na puna; ibinibigay naman ng mensahe ng user ang code na susuriin. Paano kaya magbabago ang sagot kung sa halip ay hihilingin ng mga tagubilin ang isang maikling buod?

### Ehersisyo 2 - Patakbuhin ang Halimbawa ng Iisang Agent

Pumili ng isang wika. Maaaring mag-download ng modelo at mga execution provider sa unang pagpapatakbo, kaya maglaan ng oras at espasyo sa disk. Iba-iba ang ginagamit na alias ng mga halimbawa: ginagamit ng Python ang `phi-4-mini`; ginagamit naman ng JavaScript at C# ang `phi-3.5-mini`. Kung hindi available ang isang alias, pumili ng katugmang chat model mula sa `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Gumamit ng Python 3.11–3.14. Mula sa root ng repository, ihanda ang kapaligiran ng workshop:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Sa macOS o Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Basahin ang [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Ini-import nito ang `Agent` mula sa `agent_framework` at `FoundryLocalClient` mula sa `agent_framework.foundry`, ginagawa ang `FoundryLocalClient(model=alias)`, at ipinapasa ito sa `Agent(client=client, ...)`. Ini-print nito ang `result.text`, pagkatapos ay ginagamit ang `agent.run(..., stream=True)` para sa naka-stream na tugon. Inihahanda ng client ang modelo at lokal na serbisyong HTTP; isinasara ng halimbawa ang client at manager nito kapag nagsasara. Tingnan ang [opisyal na integrasyon ng Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Gumamit ng Node.js 22 o mas bago. Basahin ang [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` na nagbabalik ng manager na nagpapasimula sa web service. Nilo-load ng halimbawa ang modelo at gumagawa ng OpenAI client gamit ang natuklasang URL at `/v1`. Ang sariling `ChatAgent` nito ang nagpapadala ng mga tagubilin, naka-save na kasaysayan, at mensahe ng user; sine-save nito ang bawat palitan sa isang array na nasa memorya.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Basahin ang [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Inihahanda ng halimbawa ang mga execution provider at isang modelo, sinisimulan ang lokal na serbisyo, at gumagawa ng OpenAI `ChatClient` na nakaturo sa natuklasang URL nito. `AsAIAgent()` binabalot ang client na iyon bilang isang Agent Framework `AIAgent`. `RunAsync()` na nagbabalik ng tugon; `RunStreamingAsync()` na nagbibigay ng mga update. Tinatarget ng proyekto ang .NET 10 at tinutukoy ang `Microsoft.Agents.AI.OpenAI` 1.28.0. Para sa mga mas bagong release, tingnan ang [mga tala sa release ng Agent Framework](https://github.com/microsoft/agent-framework/releases) at ang [opisyal na integrasyon ng OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Inaasahang resulta:** Ini-print ng Python at C# ang isang kumpletong biro at naka-stream na tugon. Isang kumpletong tugon naman ang ini-print ng halimbawa sa JavaScript. Nag-iiba ang pananalita depende sa modelo at pagpapatakbo.

> **Pag-troubleshoot:** Kung hindi makita o hindi ma-load ang modelo, tingnan ang mga available na alias at hardware sa Bahagi 1–2. Suriin ang mga bersiyon ng dependency sa manifest ng napiling proyekto sa halip na paghalu-haluin ang mga halimbawa mula sa mas lumang SDK.

### Ehersisyo 3 - Baguhin ang Persona

Nakaaapekto ang mga tagubilin sa tugon ng agent. Subukan ang isa sa mga sumusunod na papel sa pamamagitan ng pagpapalit sa `instructions` teksto sa napili mong halimbawa:

| Persona | Mga halimbawang tagubilin |
|---------|----------------------|
| Tagasuri ng code | “Magbigay ng nakatutulong na puna tungkol sa pagiging madaling basahin at kawastuhan.” |
| Gabay sa paglalakbay | “Magmungkahi ng mga aktibidad para sa isang bisita at ipaliwanag nang maikli ang bawat pagpili.” |
| Gurong Socratic | “Gabayan ang mag-aaral sa pamamagitan ng mga tanong sa halip na ibigay agad ang sagot.” |
| Teknikal na manunulat | “Ipaliwanag nang malinaw ang mga teknikal na ideya at magsama ng maikling halimbawa.” |

1. Baguhin ang prompt ng user upang umangkop sa papel.
2. Patakbuhin muli ang halimbawa at ihambing ang sagot sa orihinal.
3. Gawing mas tiyak ang mga tagubilin at subukan muli.

**Inaasahang resulta:** Dapat ipakita sa tugon ang bagong papel, bagaman hindi ginagarantiyahan ng mga tagubilin ang tama o sumusunod na output.

### Ehersisyo 4 - Panatilihin ang Konteksto sa Pagitan ng mga Palitan

Hindi nangangahulugan ang mga tagubilin ng agent na awtomatikong magbabahagi ng pag-uusap ang magkakahiwalay na pagtawag dito. Ang isang **session** ay nagpapanatili ng konteksto para sa isang pag-uusap; gamitin itong muli sa parehong pagtawag. Hindi nagpapasa ng iisang session ang mga halimbawang iisang agent sa Python at C# ng workshop, kaya hindi dapat ipakita ang dalawang pagtawag ng mga ito bilang pagpapakita ng memorya. Para sa ehersisyong ito, palitan ang mga tagubilin ng agent ng “Isa kang matulunging assistant” bago palitan ang mga pagtawag.

Sa halimbawa sa Python, pagkatapos gawin ang `agent`, palitan ang mga bloke ng demonstrasyon na hindi nag-i-stream at nag-i-stream sa loob ng `try` ng:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

Sa halimbawa sa C# , pagkatapos gawin ang `joker`, palitan ang code mula sa `var prompt` hanggang sa output ng streaming ng:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Mga karagdagan ito sa loob ng mga kasalukuyang pamamaraan ng halimbawa, hindi mga standalone na file. Sa JavaScript, pinananatili na ng halimbawa ng iisang agent ang `this.history`. Palitan ang kasalukuyang pagtawag sa `agent.run()` at pahayag na nagpi-print nito, bago ang paglilinis, ng:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Iisang instance ng agent ang ginagamit ng dalawang pagtawag. Nasa memorya lamang ang kasaysayan nito at mawawala kapag natapos ang proseso.

**Inaasahang resulta:** Maaaring gamitin ng ikalawang tugon ang pangalang ibinigay sa unang palitan. Kung hindi, siyasatin ang mga mensahe o session at subukan muli; hindi deterministiko ang mga nabuong sagot. Tingnan ang [mga pag-uusap at memorya sa Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Ehersisyo 5 - Humiling ng Nakaayos na Output

Hilingin sa agent na magbalik ng JSON object na may mga field na `sentiment` at `summary` para sa isang maikling pangungusap. Nakabatay ang sumusunod na ehersisyo sa Python sa kasalukuyang halimbawa ng iisang agent: idagdag ang `import json` malapit sa mga import nito, palitan ang mga tagubilin ng agent ng `Return only JSON with string fields sentiment and summary.`, at palitan ang mga pagtawag para sa demonstrasyon sa loob ng `try` ng:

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

Sa JavaScript o C#, ilapat ang parehong pagbabago sa mga tagubilin at gamitin ang ibinalik na teksto ng halimbawa kasama ng `JSON.parse` o `System.Text.Json.JsonDocument.Parse`, ayon sa pagkakasunod. Pangasiwaan ang mga error sa pag-parse at tiyaking umiiral ang dalawang field at naglalaman ang mga ito ng mga string bago gamitin. Patakbuhin nang ilang beses ang halimbawa at ihambing ang mga hilaw na tugon kapag pumalya ang validation.

**Inaasahang resulta:** Maaaring makakuha ka ng kapaki-pakinabang na JSON object, pero hindi ipinapatupad ng mga tagubilin lamang ang isang schema o ginagarantiyahan ang wastong tugon. Huwag ituring kailanman na naka-calibrate na probabilidad ang kumpiyansang iniulat mismo ng modelo. Para sa mga sinusuportahang opsyon para sa nakaayos na output, tingnan ang [gabay sa nakaayos na output ng Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Mahahalagang Punto

| Konsepto | Mga Natutuhan Mo |
|---------|-----------------|
| Papel | Ginagabayan ng mga tagubilin ang asal pero hindi ito ginagarantiyahan. |
| Framework at custom na code | Gumagamit ang Python at C# ng Agent Framework; nagpapatupad ang JavaScript ng sarili nitong wrapper. |
| Pag-uusap | Gamitin muli ang isang session o tahasang panatilihin ang kasaysayan upang madala ang konteksto. |
| Nakaayos na output | I-parse at i-validate ang output ng modelo, kahit humiling ka ng JSON. |
| Lokal na pagpapatakbo | Pinapatakbo ng Foundry Local ang modelo sa device; kailangan ng koneksiyon sa internet para sa mga paunang download. |

## Mga Susunod na Hakbang

Magpatuloy sa [Bahagi 6: Mga Workflow na may Maramihang Agent](part6-multi-agent-workflows.md) upang pag-ugnayin ang mga espesyalisadong agent sa isang pipeline.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->