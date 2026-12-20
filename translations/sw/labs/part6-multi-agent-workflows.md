![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Sehemu ya 6: Michakato ya Mawakala Wengi

> **Lengo:** Unganisha mawakala maalumu katika mchakato wa ndani unaofuatana na uelewe jinsi taarifa zinavyopita kati yao.

## Kwa Nini Mawakala Wengi?

Katika Sehemu ya 5 ulimpa wakala mmoja jukumu. Mchakato wa mawakala wengi hugawanya kazi kubwa katika majukumu madogo: kwa mfano, wakala mmoja anapendekeza madokezo, mwingine anaandika rasimu, na wa tatu anaipitia.

Mgawanyo huu hurahisisha kukagua kila hatua, lakini haufanyi matokeo kuwa sahihi moja kwa moja. Kila wakala anaweza kurudia au kuanzisha makosa, kwa hiyo hakiki madai muhimu dhidi ya vyanzo vya kuaminika.

![Mchakato wa Mawakala Wengi](../../../translated_images/sw/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Muundo | Maelezo |
|---------|-------------|
| Mfuatano | Matokeo ya hatua moja huwa ingizo la hatua inayofuata. |
| Mzunguko wa mrejesho | Mrejesho wa mtathmini huanzisha marekebisho, kulingana na kanuni ya kusimamisha. |
| Modeli inayoshirikiwa | Mawakala hutumia modeli au endpoint ileile ya ndani lakini maelekezo tofauti. Hii haishiriki historia zao za mazungumzo moja kwa moja. |
| Uhamishaji wenye muundo | Muundo uliothibitishwa, kama vile kitu cha JSON, unaweza kurahisisha uchakataji wa matokeo. |

---

## Mazoezi

### Zoezi la 1 - Endesha Mlolongo wa Mawakala Wengi

Mifano inatumia mfuatano wa Mtafiti → Mwandishi → Mhariri. Chagua lugha na uendeshe mfano kamili kutoka kwenye mzizi wa repository. Upakuaji wa modeli na mtoa huduma wa utekelezaji kwa mara ya kwanza unaweza kuchukua muda.

<details>
<summary><strong>🐍 Python</strong></summary>

Ukitumia Python 3.11–3.14, sanidi mazingira ya warsha:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Kwenye macOS au Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Soma [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Inaunda vitu vitatu vya Agent Framework `Agent` kwa kutumia `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Soma [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Inatumia instances tatu za `ChatAgent`iliyoandikwa kwa mkono katika mfano, si Microsoft Agent Framework. Instances hizo zinashiriki kiteja cha OpenAI kinachoelekezwa kwenye huduma ya ndani; wrapper hii ya mawakala wengi haihifadhi historia ya mazungumzo.

Tumia Node.js 22 au toleo la baadaye, kama ilivyobainishwa na `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Soma [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Inatumia `AsAIAgent()` kuunda mawakala watatu wa Agent Framework kutoka kwa kiteja kimoja cha mazungumzo cha OpenAI cha ndani. Mradi unalenga .NET 10.

</details>

**Matokeo yanayotarajiwa:** Programu inaonyesha madokezo ya utafiti, rasimu na uamuzi wa mhariri. Mfano wa Python unatumia `phi-4-mini`; mifano ya JavaScript na C# inatumia `phi-3.5-mini`. Matokeo na upatikanaji wa modeli hutofautiana. Chagua alias nyingine ya mazungumzo inayopatikana ikiwa inahitajika.

### Zoezi la 2 - Fuatilia Uhamishaji

Tafuta miito hii mitatu katika mfano wako na ufuatilie data:

1. Wakala **Mtafiti** anapokea mada na kutoa madokezo.
2. Wakala **Mwandishi** anapokea madokezo hayo na kuandika rasimu ya makala.
3. Wakala **Mhariri** anapokea madokezo na rasimu na kutoa uamuzi.

Katika Python na JavaScript uhamishaji hutumia sehemu hii ya matokeo ya awali: `.text`; C# huingiza vitu vya majibu vilivyorejeshwa katika prompt inayofuata. Msimbo humwita kila wakala kwa mpangilio wa wazi. Ingawa Python na C# zinatumia **mawakala**, wa Agent Framework, hakuna kati ya mifano hii mitatu inayojenga mchakato wa Agent Framework: mfuatano huo ni msimbo wa programu ulioandikwa kwa mkono.

**Matokeo yanayotarajiwa:** Unaweza kutambua kwa usahihi maandishi ambayo kila wakala anapokea. Mtafiti hana zana ya kutafuta kwenye wavuti katika mifano hii: “utafiti” wake unatokana na maarifa yaliyopo ya modeli, si ushahidi uliothibitishwa. Mhariri anaweza kulinganisha rasimu na madokezo, lakini hawezi kuthibitisha kwa kujitegemea kwamba madokezo hayo ni ya kweli.

> **Kidokezo:** Uamuzi wa `ACCEPT` au `REVISE` ni maandishi yaliyotolewa tu hapa. Mifano hiyo inauonyesha; haiuchanganui, haijaribu tena wala kutekeleza kanuni za uchapishaji.

### Zoezi la 3 - Ongeza Wakala wa Nne

Panua nakala ya mfano uliochagua kwa kuongeza mwandishi wa vichwa vya habari baada ya kumwita mhariri. Mpe maelekezo ya kupendekeza vichwa vitatu tofauti na umpe rasimu. Tumia muundo uleule wa kuunda kama mawakala waliopo: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, au C# `chatClient.AsAIAgent(...)`.

Ingiza mfano unaolingana baada ya uamuzi wa mhariri kuonyeshwa, lakini kabla ya kusafisha rasilimali. Vipande hivi vya msimbo vinatumia variables ambazo tayari zimeundwa na mifano; si programu zinazojitegemea.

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

Weka kipande cha msimbo ndani ya block iliyopo ya `try` ili kiteja kiendelee kuwa wazi.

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

**Matokeo yanayotarajiwa:** Hatua mpya inaonyesha mapendekezo ya vichwa vya habari kulingana na rasimu. Katika mfuatano uliopo, hatua hii inaendeshwa bila kujali uamuzi wa mhariri. Ikiwa unataka iendeshwe tu baada ya kukubaliwa, tekeleza na uthibitishe uamuzi huo waziwazi badala ya kudhani kuwa uamuzi wa maandishi unaaminika.

Badala yake unaweza kuongeza “mhakiki wa ukweli” anayelinganisha madai na madokezo yaliyotolewa. Mweleze kama **mhakiki wa uthabiti** isipokuwa awe na ufikiaji wa vyanzo huru na vya kuaminika.

### Zoezi la 4 - Buni Mchakato

Chagua eneo na ueleze maingizo na matokeo ya kila jukumu kabla ya kuandika msimbo:

| Eneo | Mfano wa mfuatano |
|--------|------------------|
| Mapitio ya msimbo | Mchambuzi → Mpitiaji → Mtoa muhtasari |
| Huduma kwa wateja | Mwanishaji → Mjibuji → Mhakiki wa ubora |
| Elimu | Mtunga maswali → Mjibuji → Mkadiriaji |
| Uchambuzi wa data | Mfasiri → Mchambuzi → Mtoa taarifa |

1. Bainisha majukumu matatu na maelekezo yake.
2. Amua ni taarifa gani zinazopita kwenda kwa kila hatua na nini hutokea ikiwa jibu halipo.
3. Tekeleza toleo la mfuatano ukitumia mfano wa lugha yako.
4. Kwa hiari, ongeza mzunguko wa marekebisho wenye idadi ya juu ya majaribio na matokeo yaliyo wazi kikomo kinapofikiwa.

**Matokeo yanayotarajiwa:** Unaweza kueleza mpangilio wa miito, muktadha ambao kila jukumu linapokea, na wakati mchakato unasimama. Kuongeza mzunguko wa mrejesho ni upanuzi, si kipengele kilichopo tayari katika mfano.

---

## Mifumo ya Uratibu

### Mlolongo wa Mfuatano

![Mlolongo wa Mfuatano](../../../translated_images/sw/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Katika mlolongo wa mfuatano kila hatua inaendeshwa baada ya hatua iliyotangulia. Hii ni rahisi kutambua na kurekebisha makosa kwa sababu unaweza kukagua kila uhamishaji.

### Mzunguko wa Mrejesho

![Mzunguko wa Mrejesho](../../../translated_images/sw/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Mpitiaji anaweza kuomba jaribio lingine. Tekeleza uamuzi wa wazi, kikomo cha majaribio na ushughulikiaji wa makosa; uamuzi wa modeli pekee si njia ya kudhibiti inayotegemewa.

### Muktadha Unaoshirikiwa

![Muktadha Unaoshirikiwa](../../../translated_images/sw/part6-shared-context.63704188ab4995e4.webp)

Kiteja au modeli inayoshirikiwa hupunguza kazi ya usanidi, lakini yenyewe haishiriki historia ya mazungumzo. Mifano hupitisha madokezo na rasimu waziwazi katika prompts. Kwa milolongo mikubwa zaidi, [uratibu wa mfuatano wa Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) hutoa zana za kujenga michakato; uhamishaji wake wa mazungumzo unatofautiana na prompts hizi zilizoandikwa kwa mkono, kwa hiyo angalia mwongozo badala ya kudhani kuwa tabia ni sawa.

---

## Mambo Muhimu ya Kukumbuka

| Dhana | Ulichojifunza |
|---------|-----------------|
| Utaalamu maalumu | Maelekezo humpa kila wakala jukumu tofauti. |
| Uhamishaji | Msimbo wa programu hupitisha matokeo yaliyochaguliwa kwa hatua zinazofuata. |
| Uratibu | Mifano inawaita mawakala kwa mfuatano; haitumii zana ya framework ya kujenga michakato. |
| Uthibitishaji | Utafiti unaozalishwa na maamuzi ya uhariri yanahitaji ukaguzi wa kujitegemea. |
| Mrejesho | Majaribio ya kurudia na masharti ya kusimamisha lazima yatekelezwe waziwazi. |

## Nyenzo

- [Muunganisho wa Foundry Local kwa Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Muunganisho wa OpenAI kwa Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Uratibu wa mfuatano](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Hatua Zinazofuata

Endelea hadi [Sehemu ya 7: Zava Creative Writer](part7-zava-creative-writer.md) ili kuchunguza programu kubwa zaidi ya mawakala wengi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->