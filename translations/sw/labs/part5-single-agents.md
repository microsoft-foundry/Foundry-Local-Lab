![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Sehemu ya 5: Kuunda Mawakala wa AI kwa kutumia Agent Framework

> **Lengo:** Unda wakala mwenye maagizo na jukumu lililobainishwa, anayetumia modeli ya ndani ya Foundry Local.

## Wakala wa AI ni Nini?

Katika Sehemu ya 3 ulituma kidokezo kwa modeli. Wakala huongeza maagizo na njia ya kutekeleza kazi kwa kutumia modeli hiyo: kwa mfano, unaweza kumwomba afanye kazi kama mkaguzi wa msimbo anayesaidia. Baadhi ya mawakala wanaweza pia kutumia zana au kuhifadhi historia ya mazungumzo, lakini uwezo huo unahitaji kusanidiwa; hauhakikishwi kwa kutumia neno “wakala”.

Katika zoezi hili la maabara utaendesha wakala, kubadilisha jukumu lake, na kuchunguza jinsi ya kuhamisha muktadha kati ya zamu. Modeli bado ndiyo hutengeneza jibu, kwa hivyo kagua matokeo muhimu.

![Muundo wa ChatAgent](../../../translated_images/sw/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) hutoa mifumo ya mawakala kwa watoa huduma mbalimbali wa modeli. Python hutumia muunganisho wake wa Foundry Local. C# hufunga mteja wa jumla wa gumzo unaooana na OpenAI, unaoelekezwa kwenye huduma ya ndani; mwongozo wa muunganisho wa [Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) kwa sasa hauorodheshi mtoa huduma asilia wa .NET. Badala yake, mfano wa JavaScript hutekeleza **uliotengenezwa kwa mkono** `ChatAgent` mdogo unaotumia mteja wa OpenAI; huu si muunganisho wa Agent Framework.

| Dhana | Katika warsha hii |
|---------|------------------|
| Mteja | Huunganisha wakala na modeli ya ndani. |
| Maagizo | Hueleza jukumu na tabia inayotarajiwa. |
| Utekelezaji | Hutuma kazi na kupokea jibu. |
| Kipindi au historia | Hubeba zamu zilizotangulia inapotumiwa tena waziwazi. |

---

## Mazoezi

### Zoezi la 1 - Elewa Muundo wa Wakala

Wakala huunganisha mteja wa modeli na maagizo pamoja na mwito wa utekelezaji. Maagizo ni tofauti na ujumbe wa mtumiaji: yanaeleza jukumu endelevu la wakala, ilhali ujumbe wa mtumiaji humpa kazi ya kutekeleza katika mwito huu.

Fikiria mkaguzi wa msimbo. Maagizo yake yanaweza kumwomba atoe mrejesho wenye kujenga; ujumbe wa mtumiaji humpa msimbo wa kukagua. Jibu linaweza kubadilikaje ikiwa maagizo badala yake yangemwomba atoe muhtasari mfupi?

### Zoezi la 2 - Endesha Mfano wa Wakala Mmoja

Chagua lugha moja. Uendeshaji wa kwanza unaweza kupakua modeli na watoa huduma wa utekelezaji, kwa hivyo tenga muda na nafasi ya diski. Mifano hutumia majina tofauti ya lakabu: Python hutumia `phi-4-mini`; JavaScript na C# hutumia `phi-3.5-mini`. Ikiwa lakabu haipatikani, chagua modeli ya gumzo inayooana kutoka kwenye `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Tumia Python 3.11–3.14. Ukiwa kwenye mzizi wa hazina, sanidi mazingira ya warsha:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Kwenye macOS au Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Soma [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Inaingiza `Agent` kutoka `agent_framework` na `FoundryLocalClient` kutoka `agent_framework.foundry`, huunda `FoundryLocalClient(model=alias)`, na kuipitisha kwa `Agent(client=client, ...)`. Huchapisha `result.text`, kisha hutumia `agent.run(..., stream=True)` kupokea jibu linalotiririshwa. Mteja huandaa modeli na huduma ya ndani ya HTTP; mfano hufunga mteja na msimamizi wake wakati wa kuzima. Tazama [mwongozo rasmi wa muunganisho wa Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Tumia Node.js 22 au toleo jipya zaidi. Soma [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` hurudisha msimamizi, ambaye huwasha huduma ya wavuti. Mfano hupakia modeli na kuunda mteja wa OpenAI kwa kutumia URL iliyogunduliwa pamoja na `/v1`. Mteja wake wa `ChatAgent` hutuma maagizo, historia iliyohifadhiwa na ujumbe wa mtumiaji; huhifadhi kila zamu katika safu ya kumbukumbu ya muda.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Soma [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Mfano huandaa watoa huduma wa utekelezaji na modeli, huwasha huduma ya ndani, na kuunda mteja wa OpenAI `ChatClient` unaolenga URL iliyogunduliwa. `AsAIAgent()` hufunga mteja huyo kama wakala wa Agent Framework `AIAgent`. `RunAsync()` hurudisha jibu; `RunStreamingAsync()` hutoa masasisho. Mradi unalenga .NET 10 na hutumia rejeleo la `Microsoft.Agents.AI.OpenAI` 1.28.0. Kwa matoleo mapya zaidi, angalia [maelezo ya matoleo ya Agent Framework](https://github.com/microsoft/agent-framework/releases) na [muunganisho rasmi wa OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Matokeo yanayotarajiwa:** Python na C# huchapisha mzaha kamili na jibu linalotiririshwa. Mfano wa JavaScript huchapisha jibu moja kamili. Maneno hutofautiana kulingana na modeli na uendeshaji.

> **Utatuzi wa matatizo:** Ikiwa modeli haipatikani au haiwezi kupakiwa, kagua lakabu na maunzi yanayopatikana katika Sehemu ya 1–2. Kagua matoleo ya vitegemezi kwenye faili ya maelezo ya mradi uliochagua badala ya kuchanganya mifano kutoka SDK za zamani.

### Zoezi la 3 - Badilisha Haiba

Maagizo husaidia kuunda jibu la wakala. Jaribu mojawapo ya majukumu yafuatayo kwa kubadilisha `instructions` maandishi katika mfano uliochagua:

| Haiba | Mfano wa maagizo |
|---------|----------------------|
| Mkaguzi wa msimbo | “Toa mrejesho wenye kujenga kuhusu usomaji na usahihi.” |
| Mwongoza watalii | “Pendekeza shughuli kwa mgeni na ueleze kwa ufupi kila chaguo.” |
| Mwalimu wa Kisokrate | “Mwelekeze mwanafunzi kwa maswali badala ya kumpa jibu mara moja.” |
| Mwandishi wa kiufundi | “Eleza mawazo ya kiufundi kwa uwazi na ujumuishe mfano mfupi.” |

1. Badilisha kidokezo cha mtumiaji ili kilingane na jukumu.
2. Endesha mfano tena na ulinganishe jibu na la awali.
3. Fanya maagizo yawe mahususi zaidi na ujaribu tena.

**Matokeo yanayotarajiwa:** Jibu linapaswa kuakisi jukumu jipya, ingawa maagizo hayahakikishi matokeo sahihi au yanayofuata maagizo.

### Zoezi la 4 - Hamisha Muktadha Kati ya Zamu

Maagizo ya wakala hayamaanishi moja kwa moja kwamba miito huru itashiriki mazungumzo. Kipindi cha **mazungumzo** huhifadhi muktadha wa mazungumzo; kitumie tena katika miito yote miwili. Mifano ya wakala mmoja ya Python na C katika warsha hii# haitumii kipindi cha pamoja, kwa hivyo miito yake miwili haipaswi kuwasilishwa kama onyesho la kumbukumbu. Kwa zoezi hili, badilisha maagizo ya wakala yawe “Wewe ni msaidizi anayesaidia” kabla ya kubadilisha miito.

Katika mfano wa Python, baada ya kuunda `agent`, badilisha sehemu za onyesho zisizotiririsha na zinazotiririsha ndani ya `try` kwa yafuatayo:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

Katika mfano wa C# , baada ya kuunda `joker`, badilisha msimbo kuanzia `var prompt` hadi matokeo ya utiririshaji kwa yafuatayo:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Haya ni nyongeza ndani ya mbinu zilizopo za mfano, si faili zinazojitegemea. Katika JavaScript, mfano wa wakala mmoja tayari huhifadhi `this.history`. Badilisha mwito wake uliopo wa `agent.run()` na kauli ya kuchapisha, kabla ya usafishaji, kwa yafuatayo:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Miito yote miwili hutumia mfano uleule wa wakala. Historia yake huhifadhiwa kwenye kumbukumbu ya muda tu na hupotea mchakato unapoisha.

**Matokeo yanayotarajiwa:** Jibu la pili linaweza kutumia jina kutoka zamu ya kwanza. Ikiwa halitumii, kagua ujumbe au kipindi na ujaribu tena; majibu yanayotengenezwa si ya kubashirika. Tazama [mazungumzo na kumbukumbu katika Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Zoezi la 5 - Omba Matokeo Yenye Muundo

Mwombe wakala arejeshe kitu cha JSON chenye sehemu za `sentiment` na `summary` kwa sentensi fupi. Zoezi lifuatalo la Python linajengwa juu ya mfano uliopo wa wakala mmoja: ongeza `import json` karibu na maagizo yake ya kuingiza vipengee, badilisha maagizo ya wakala yawe `Return only JSON with string fields sentiment and summary.`, na ubadilishe miito ya onyesho ndani ya `try` kwa yafuatayo:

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

Katika JavaScript au C#, tumia mabadiliko yaleyale kwenye maagizo na utumie maandishi yaliyorudishwa na mfano pamoja na `JSON.parse` au `System.Text.Json.JsonDocument.Parse`, mtawalia. Shughulikia hitilafu za uchanganuzi na uhakikishe kuwa sehemu zote mbili zipo na zina thamani za mifuatano kabla ya kuzitumia. Endesha mfano mara kadhaa na ulinganishe majibu ghafi ikiwa uthibitishaji hautafaulu.

**Matokeo yanayotarajiwa:** Huenda ukapata kitu cha JSON kinachofaa, lakini maagizo pekee hayalazimishi muundo wala hayahakikishi jibu halali. Usichukulie kamwe kiwango cha uhakika ambacho modeli inajiripoti kuwa uwezekano uliopimwa. Kwa chaguo zinazotumika za matokeo yenye muundo, tazama [mwongozo wa matokeo yenye muundo wa Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Mambo Muhimu ya Kukumbuka

| Dhana | Ulichojifunza |
|---------|-----------------|
| Jukumu | Maagizo huongoza tabia lakini hayahakikishi. |
| Framework na msimbo maalum | Python na C# hutumia Agent Framework; JavaScript hutekeleza kifungashio chake yenyewe. |
| Mazungumzo | Tumia tena kipindi au hifadhi historia waziwazi ili kuhamisha muktadha. |
| Matokeo yenye muundo | Changanua na uthibitishe matokeo ya modeli, hata unapoomba JSON. |
| Utekelezaji wa ndani | Foundry Local huendesha modeli kwenye kifaa; upakuaji wa awali unahitaji muunganisho wa intaneti. |

## Hatua Zinazofuata

Endelea hadi [Sehemu ya 6: Mitiririko ya Kazi ya Mawakala Wengi](part6-multi-agent-workflows.md) ili kuunganisha mawakala waliobobea kwenye mchakato.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->