![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Sehemu ya 3: Kutumia SDK ya Foundry Local pamoja na OpenAI

> **Lengo:** Unganisha na modeli ya ndani na uone jibu linalotiririshwa.

## Muhtasari

Katika Sehemu ya 2 uligundua jinsi SDK ya Foundry Local inavyotayarisha modeli. Katika maabara hii utaiuliza swali kupitia kipindi asilia au mteja unaooana na OpenAI.

SDK hudhibiti **ndege ya udhibiti**: kupata, kupakua na kupakia modeli. Kwa **ndege ya data**, mteja wa OpenAI anaweza kutuma ombi la mazungumzo kwa huduma ya wavuti ya ndani ya hiari, huku kipindi asilia kikiendeshwa ndani ya mchakato. Chagua Python, JavaScript, au C#.

![Muundo wa SDK](../../../translated_images/sw/part3-sdk-architecture.9925e51f20a277e5.webp)

## Malengo ya Kujifunza

Mwisho wa maabara hii utaweza:

- Kutayarisha modeli kwa kutumia SDK ya Foundry Local.
- Kueleza huduma ya wavuti ya hiari na URL yake ya ndani.
- Kutuma ombi la ukamilishaji wa mazungumzo kwa kutumia kipindi asilia au mteja wa SDK ya OpenAI.
- Kueleza tofauti kati ya utiririshaji na kupokea jibu kamili.
- Kulinganisha mazungumzo asilia ndani ya mchakato na HTTP inayoana na OpenAI.

---

## Mahitaji ya Awali

Kamilisha [Sehemu ya 1](part1-getting-started.md) na [Sehemu ya 2](part2-foundry-local-sdk.md). Sakinisha Python 3.11–3.14, Node.js 22 au matoleo ya baadaye, au SDK ya .NET 10 kwa mkondo uliochagua. Masafa ya Python pia yanajumuisha utegemezi wa Agent Framework katika mahitaji ya warsha.

Mradi wa C# unalenga .NET 10. Tazama [mzunguko wa maisha wa .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Unahitaji ufikiaji wa intaneti ili kupakua vifurushi na modeli kwa mara ya kwanza. Upatikanaji wa modeli na usaidizi wa maunzi hutofautiana; tumia `foundry model list` ili kuona lakabu zinazopatikana kwa kifaa chako.

---

## Mazoezi ya Maabara

### Zoezi la 1: Sanidi Mazingira Yako

Tumia faili ya orodha ya vitegemezi inayoambatana na sampuli uliyochagua. Hii huhakikisha API iliyosakinishwa na sampuli vinaendana badala ya kuchanganya matoleo tofauti ya SDK.

<details>
<summary><b>🐍 Python</b></summary>

Kutoka kwenye mzizi wa hazina, unda na uwashe mazingira pepe:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS au Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Kifurushi cha sasa cha Foundry ni `foundry-local-sdk`, kinacholetwa kama `foundry_local_sdk`; `openai` hutoa mteja. Uingizaji wa zamani wa `foundry_local` na uanzishaji wa `FoundryLocalManager(alias)` ni API za zamani. Tazama [mwongozo wa uhamishaji](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Mradi husakinisha `foundry-local-sdk` na `openai`. Faili yake ya `package.json` huamua toleo la SDK: likague kabla ya kutumia mfano kutoka toleo jingine.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Mradi hutumia vifurushi vya Foundry Local na OpenAI NuGet. Kwa mradi mpya, tumia [usanidi wa mradi wa SDK wa sasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) na mwongozo wake wa mtoa huduma wa utekelezaji mahususi kwa jukwaa. Faili za zamani za mradi zinazorejelea kifurushi cha `0.9.x` WinML ni za zamani; usichanganye mipangilio yake na maagizo ya sasa ya SDK bila kuihamisha.

</details>

### Zoezi la 2: Endesha Ukamilishaji wa Mazungumzo kwa Utiririshaji

Fungua sampuli kamili ya mkondo wako na ufuatilie hatua hizi kabla ya kuiendesha:

1. **Anzisha kidhibiti** na upate modeli kwa lakabu kutoka kwenye katalogi yake.
2. **Pakua na upakie modeli** ili iwe tayari kwa uelekezaji.
3. **Chagua njia ya ombi:** Python na C# hutumia huduma ya wavuti ya ndani na mteja wa OpenAI. JavaScript huunda `ChatSession`asili, kwa hivyo haiwashi huduma ya wavuti.
4. **Tuma ukamilishaji wa mazungumzo** kwa kutumia modeli iliyopakiwa. Chapisha kila kipande cha maandishi kinapowasili, kisha safisha.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Soma [`foundry-local.py`](../../../python/foundry-local.py), kisha iendeshe kutoka kwenye `python` saraka:

```bash
python foundry-local.py
```

Tafuta `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, na `model.download()` / `model.load()`. Baada ya `manager.start_web_service()`, sampuli huunda URL ya msingi ya OpenAI kutoka kwenye `manager.urls[0]`. Ufunguo wa API ni kishikilia nafasi cha endpoint hii ya ndani.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Soma [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), kisha iendeshe kutoka kwenye `javascript` saraka:

```bash
node foundry-local.mjs
```

Kidhibiti ni thamani inayorejeshwa na `FoundryLocalManager.create()`. Sampuli hupata na kupakia modeli kupitia `manager.catalog`, kisha huunda `ChatSession` na `Request`. Mzunguko wake wa `for await` huchapisha vipengee vya maandishi kutoka `processStreamingRequest()`. Kipindi, modeli na kidhibiti husafishwa katika `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Soma [`BasicChat.cs`](../../../csharp/BasicChat.cs). Kipanga njia cha hazina huendesha sampuli hii kutoka kwenye `csharp` saraka:

```bash
dotnet run chat
```

Fuata `CreateAsync`, utafutaji wa katalogi, upakuaji na upakiaji, kisha `ChatClient` mwito wa OpenAI. Kwa mfano mwingine wa sasa, tazama [C rasmi# sampuli ya seva ya wavuti](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Unapaswa kuona jibu la swali kuhusu uwiano wa dhahabu. Maneno halisi ya jibu hutofautiana. Katika uendeshaji wa kwanza, kupakua modeli au watoa huduma wa utekelezaji kunaweza kuchukua muda; ikiwa lakabu haipatikani, chagua modeli nyingine ya mazungumzo kutoka kwenye katalogi.

> **Utatuzi wa Matatizo:** Ikiwa mteja wa OpenAI hauwezi kuunganisha, hakikisha huduma ya wavuti ilianza kabla ya URL yake kusomwa na kwamba mteja anatumia URL hiyo pamoja na `/v1`. Usibadilishe kwa kubashiri nambari ya mlango. Kwa usanidi wa sasa na usajili wa watoa huduma, linganisha na [mifano rasmi ya ujumuishaji](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Kwenye Windows, ikiwa matokeo yaliyoelekezwa upya ya Python yatasababisha `UnicodeEncodeError`, weka `$env:PYTHONIOENCODING = "utf-8"` katika PowerShell kabla ya kuendesha sampuli. Majibu ya modeli yanaweza kuwa na vibambo ambavyo havimo katika usimbaji chaguomsingi wa terminal.

### Zoezi la 3: Fanya Majaribio kwa Maagizo

Baada ya sampuli yako kufanya kazi, badilisha kitu kimoja kwa wakati mmoja na ulinganishe matokeo:

1. Badilisha swali la mtumiaji. Modeli inahitaji taarifa gani ili kulijibu?
2. Ongeza ujumbe wa mfumo unaoeleza jukumu la msaidizi, kisha udumishe swali lilelile la mtumiaji.
3. Jaribu ukamilishaji usiotiririshwa: mteja hurejesha jibu kamili badala ya kuchapisha vipande linapowasili. Fuata [mwongozo wa ujumuishaji](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) kwa lugha yako na SDK iliyosakinishwa.
4. Badilisha lakabu iwe modeli nyingine ya mazungumzo inayopatikana. Linganisha muda wa kujibu na ubora, si ukubwa wa upakuaji pekee.

Lakabu ni jina fupi linalotumika kutafuta kwenye katalogi; `model.id` hutambulisha lahaja iliyochaguliwa. Wateja wa HTTP hutumia kitambulisho hicho katika maombi yao, huku kipindi asilia cha JavaScript kikiundwa kutoka kwa kitu cha modeli.

### Zoezi la 4: Jaribu Mazungumzo Asilia

Mifano ya Python na C# hapo juu hutumia endpoint ya HTTP ya ndani. Mfano wa JavaScript hutumia mazungumzo asilia, yanayoendeshwa ndani ya mchakato na hayahitaji kuwasha endpoint hiyo. Hii ni muhimu wakati programu yako haihitaji mteja wa HTTP wa nje.

API hutofautiana kulingana na kizazi cha SDK. Kifurushi cha JavaScript 2.5.0 kinaunga mkono `ChatSession`; API yake ya zamani ya moja kwa moja ya `ChatClient` imepitwa na wakati. The [mwongozo wa mazungumzo asilia](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) unaonyesha vipindi asilia. Tumia mfano kamili na matoleo ya vitegemezi yanayolingana na API unayochagua.

---

## Mambo Muhimu ya Kukumbuka

| Dhana | Ulichojifunza |
|---------|------------------|
| Ndege ya udhibiti | Foundry Local hutayarisha na kudhibiti modeli. |
| Ndege ya data | Mteja wa uelekezaji hutuma agizo na kupokea jibu. |
| Endpoint inayobadilika | Soma URL ya huduma baada ya kuanzishwa na uitumie pamoja na `/v1`. |
| Utiririshaji | Jibu huwasili kwa vipande badala ya ujumbe mmoja kamili. |
| Upatanifu | Foundry Local inasaidia violesura vinavyoana na OpenAI; vipengele na modeli mahususi vinaweza kutofautiana. |
| Mazungumzo asilia | Uelekezaji ndani ya mchakato ni mbadala wa kutumia mteja wa HTTP wa ndani. |

## Rasilimali

- [Marejeleo ya SDK ya sasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Mwongozo wa uhamishaji wa SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Ujumuishaji wa uelekezaji unaooana na OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Ukamilishaji wa mazungumzo asilia](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Hatua Zinazofuata

Endelea hadi [Sehemu ya 4: Kujenga Programu ya RAG](part4-rag-fundamentals.md) ili ujifunze jinsi ya kutegemeza majibu ya modeli ya ndani kwa kutumia hati zako.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->