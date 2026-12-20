![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Sehemu ya 9: Unukuzi wa Sauti kwa Whisper na Foundry Local

> **Lengo:** Tumia modeli ya Whisper ya ndani kubadilisha rekodi ya sauti kuwa maandishi, kisha ulinganishe nakala ya maandishi na yaliyosemwa.

## Muhtasari

Katika mazoezi yaliyotangulia, ulituma maandishi kwa modeli ya mazungumzo. Hapa, badala yake utatumia modeli ya sauti-hadi-maandishi: inapokea rekodi na kurudisha maneno inayotambua.

Mifano ya Python, JavaScript na C# hupakia `whisper-medium` kupitia Foundry Local na kunakili maandishi kutoka kwenye faili zilizo kwenye kifaa chako. Huenda ukahitaji muunganisho wa intaneti mara ya kwanza ili kupakua vitegemezi vya SDK na modeli.

---

## Malengo ya Kujifunza

Mwisho wa zoezi hili, utaweza:

- Kueleza tofauti kati ya utengenezaji wa mazungumzo na ubadilishaji wa sauti kuwa maandishi.
- Kutayarisha modeli ya sauti na kuendesha mfano wa unukuzi katika lugha uliyochagua.
- Kulinganisha nakala ya maandishi na chanzo chake na kutambua makosa ya utambuzi.
- Kueleza mbinu tofauti za kushughulikia sauti ndefu zinazotumiwa na mifano.

---

## Mahitaji ya Awali

Kamilisha [Sehemu ya 2: Uchunguzi wa Kina wa Foundry Local SDK](part2-foundry-local-sdk.md) na [Sehemu ya 3: SDK na API](part3-sdk-and-apis.md). Chagua mkondo mmoja wa lugha na uhakikishe kuwa kifaa chako kina nafasi ya kutosha ya diski kwa modeli.

| Mkondo | Mazingira ya utekelezaji | Mfano |
|-------|---------|--------|
| Python | Python 3.11–3.14 kwa mahitaji ya warsha | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 au toleo la baadaye | `javascript/foundry-local-whisper.mjs` |
| C# | SDK ya .NET 10 | `csharp/WhisperTranscription.cs` |

> **Kumbuka:** Upatikanaji wa modeli, ukubwa wa upakuaji na maunzi yanayooana vinaweza kutofautiana. Mifano inaomba `whisper-medium` lakabu; SDK huchagua lahaja inayopatikana. Mfano wa C# pia hutafuta watoa huduma za utekelezaji na, ikihitajika, huwasajili.

---

## Jinsi Unukuzi Unavyofanya Kazi

Fikiria modeli kama msikilizaji anayeandika dondoo. Rekodi huingizwa kwenye modeli ya sauti, ambayo hutoa nakala ya maandishi. Tofauti na mifano ya mazungumzo, kazi hii haianzi kwa ujumbe wa mtumiaji kwa modeli ya mazungumzo.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Mifano huunda kipengee cha sauti kutoka kwenye njia ya faili na kukituma kwa `AudioSession`. Mifano yote mitatu huomba unukuzi wa Kiingereza. C# hutumia sehemu za sauti zinazotiririshwa ndani kwa ndani, kisha huchapisha nakala kamili ya maandishi kwa kila faili au kipande.

| Hatua | Mfano wa Python | Mfano wa JavaScript | C# mfano |
|------|---------------|-------------------|-----------|
| Chagua modeli | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Itayarishe | `model.download()` na `model.load()` | `model.download()` na `model.load()` | `model.DownloadAsync()` na `model.LoadAsync()` |
| Nakili maandishi | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Soma maandishi | `transcription_text(response)` hutoa maandishi kutoka kwenye vipengee vya jibu | Tafuta `speechResult` kipengee na usome `result.text` | Mfano huunganisha `SpeechSegmentItem.Text` thamani |

> **Kumbuka:** [Mwongozo wa sauti wa Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) unaonyesha vipindi asilia vya sauti na vipengee vya sauti. Mfano wa Python pia hushughulikia maandishi ndani ya `MessageItem` majibu.

---

## Zoezi la 1 - Tayarisha Sauti

Unaweza kutumia rekodi fupi ya WAV yako mwenyewe au kutengeneza rekodi sita za Zava za warsha. Jenereta hutumia `pyttsx3` na sauti ya mfumo ya kubadilisha maandishi kuwa matamshi iliyosakinishwa; usanidi wa Windows ulioandikwa hutumia SAPI5. Sauti na sifa za rekodi inayozalishwa hutegemea mashine.

Kutoka kwenye mzizi wa hazina, tengeneza mazingira ya Python na faili. Ikiwa tayari una faili ya WAV inayofaa, unaweza kuruka hatua hii.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Utatuzi wa Matatizo:** Inahitajika kuwa na injini ya matamshi ya mfumo na sauti inayofanya kazi. Ikiwa utengenezaji hautafaulu, tumia faili fupi yako ya PCM WAV badala yake. Faili za sampuli zilizopo na zisizo tupu hurukwa na jenereta.

Faili huandikwa kwenye `samples/audio/`:

| Faili | Hali |
|------|----------|
| `zava-customer-inquiry.wav` | Swali kuhusu drili isiyotumia waya |
| `zava-product-review.wav` | Maoni kuhusu rangi ya ndani ya nyumba |
| `zava-support-call.wav` | Ombi la usaidizi kuhusu sanduku la zana |
| `zava-project-planning.wav` | Kupanga mradi wa sitaha |
| `zava-workshop-setup.wav` | Kuelezea karakana |
| `zava-full-project-walkthrough.wav` | Mwongozo mrefu zaidi wa ukarabati |

Maneno yaliyotarajiwa yako kwenye `samples/audio/generate_samples.py`. Yaweke karibu ili uweze kuangalia kile ambacho modeli ilisikia.

### Elewa faili yako ya WAV

Faili ya WAV ni kontena la sauti. **PCM** ni mojawapo ya njia za kuhifadhi sauti isiyobanwa ndani yake. **Kiwango cha sampuli** ni idadi ya vipimo vya sauti kwa sekunde: 16 kHz humaanisha vipimo 16,000 kila sekunde. **Mono** humaanisha chaneli moja ya sauti.

Kwa rekodi ya kuanzia, jaribu faili fupi ya WAV ya PCM ya 16 kHz, mono, biti 16, yenye matamshi yaliyo wazi. Hii ni ingizo la majaribio linalofaa, si hakikisho la uoanifu au usahihi. Mifano haibadili waziwazi kiwango cha sampuli cha ingizo lako. Python husoma faili za PCM WAV kwa kutumia moduli ya kawaida ya `wave` . JavaScript na C# husoma vipande vya RIFF vya WAV ili kupata umbizo lake na data ya sauti, hata ikiwa kuna vipande vya ziada.

Unaweza kukagua sifa za faili ya PCM WAV kwa kutumia moduli ya kawaida ya Python ya `wave` . Kutoka kwenye mzizi wa hazina, badilisha njia ya mfano na ya faili yako ikihitajika:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Amri hiyo hiyo hufanya kazi katika PowerShell; acha vistari vya mbele ndani ya mfuatano wa Python. Sampuli ya biti 16 ina upana wa baiti mbili. Ukaguzi huu huripoti sifa za msingi; hauhakikishi kuwa modeli itakubali au kunakili sauti kwa usahihi. Ikiwa `wave` haiwezi kufungua rekodi yako, ihamishe kama faili ya PCM WAV inayooana na ujaribu tena.

---

## Zoezi la 2 - Endesha Mfano

Kila mfano hupokea njia ya faili moja. Ikiwa hakuna njia iliyotolewa, hutafuta faili zote za `zava-*.wav` ndani ya `samples/audio/`. Anza na rekodi fupi ili uweze kuangalia matokeo kabla ya kujaribu ndefu zaidi.

### Python

Sakinisha mahitaji katika mazingira ya Python uliyochagua, kisha endesha mfano kutoka kwenye mzizi wa hazina:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

Katika PowerShell, njia zinazolingana hutumia vistari vya nyuma:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Programu hupakua modeli ikiwa haijahifadhiwa kwenye akiba, huipakia, huchapisha maandishi yaliyotambuliwa na kufunga kipindi chake cha sauti. Kwa faili ndefu zaidi ya sekunde 30, huunda vipande vya muda vya PCM WAV na kuunganisha nakala zake za maandishi. Husafisha saraka ya muda muktadha wa vipande unapofungwa, na huondoa modeli kwenye kumbukumbu na kufunga kidhibiti katika `finally` kizuizi.

### JavaScript

Sakinisha vitegemezi kutoka kwenye saraka ya JavaScript, kisha endesha mfano kutoka kwenye mzizi wa hazina:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

Kwa PowerShell, tumia amri zilezile pamoja na `javascript\foundry-local-whisper.mjs` na `samples\audio\zava-customer-inquiry.wav` katika amri ya mwisho.

Mfano huunda `AudioSession`, huweka lugha ya ombi kuwa `"en"`, na huchapisha maandishi ya kipengee cha `speechResult` . Hufunga kipindi na kidhibiti na kuondoa modeli kwenye kumbukumbu katika `finally`; hauanzishi huduma ya wavuti.

### C#

Endesha mradi uliopo kutoka kwenye mzizi wa hazina. `whisper` huchagua zoezi hili katika kipanga amri cha mradi:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Njia inayolingana ya PowerShell ni:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Mfano huunda `AudioSession`asili, huweka lugha kuwa `"en"` kupitia `RequestOptions`, na kuwezesha utiririshaji. Hukusanya maandishi ya `SpeechSegmentItem` kabla ya kuchapisha nakala ya maandishi. Kipindi hufungwa na modeli huondolewa kwenye kumbukumbu baada ya uchakataji kufanikiwa.

> **Utatuzi wa Matatizo:** Ikiwa modeli haipo kwenye katalogi au haiwezi kupakiwa, angalia kifaa chako, mazingira ya utekelezaji, nafasi ya diski na usakinishaji wa Foundry Local. Upakuaji wa kwanza wa modeli unaweza kuchukua dakika kadhaa.

---

## Zoezi la 3 - Fuatilia Msimbo

Sasa fuatilia rekodi kuanzia uteuzi wa modeli hadi nakala ya maandishi. Vijisehemu vilivyo hapa chini ni dondoo kutoka kwa mifano iliyopo, si programu zinazojitegemea; endesha faili katika Zoezi la 2 ili kujumuisha usanidi na usafishaji wake.

### Anza na modeli

Katika Python, lakabu ni jina rahisi linalotumiwa kupata modeli kwenye katalogi:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Mfano kamili hukagua ikiwa modeli haipo, huipakua ikihitajika na kuipakia. Maandalizi hayo huifanya modeli ipatikane kwa kipindi cha sauti.

### Ongeza ombi

Mfano wa Python huwakilisha rekodi au kipande kama kipengee cha sauti. Dondoo hili hutumia `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` huelekeza kwenye faili ya kunakili maandishi. Mfano kamili huunda na kufunga ombi katika kidhibiti cha muktadha, kama inavyoonyeshwa baadaye.

### Chakata ombi

Kipindi kinamiliki operesheni ya unukuzi. Kidhibiti cha muktadha cha `audio_chunks()` hutoa njia asilia kwa faili fupi au njia za vipande vya muda kwa faili ndefu; vidhibiti vya muktadha vya ombi na jibu hutoa rasilimali zake baada ya matumizi:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Chaguo za kipindi huomba unukuzi wa Kiingereza. Kisaidizi husoma fremu za WAV kwa kutumia `wave` na husafisha saraka yake ya muda muktadha unapofungwa, hata kunapotokea hitilafu. Kisaidizi cha mfano `transcription_text()` huunganisha maandishi kutoka kwa `SpeechResultItem` na `TextItem` majibu, pamoja na `TextItem` sehemu ndani ya `MessageItem`. Hutoa hitilafu ikiwa hakuna vipengee vya maandishi ya unukuzi vilivyorudishwa.

### Linganisha kipindi cha JavaScript

Mfano wa JavaScript pia hutumia kipindi asilia. Dondoo hili linadhania kuwa `AudioSession`, `Request`na `Item` zimeingizwa na modeli tayari imepakiwa:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

huelekeza `audioPath` kwenye faili fupi ya WAV asilia au mojawapo ya vipande vya muda kwa rekodi ndefu. Mfano kamili huunda kipindi kimoja na kukitumia tena kwa kila faili au kipande.

### Linganisha kipindi cha C# kipindi

Mfano wa C# pia hutumia kipindi asilia, lakini huomba matokeo ya utiririshaji. Kisaidizi chake hukusanya kila sehemu kwenye nakala ya maandishi badala ya kuchapisha sehemu zinapowasili. Dondoo hili linadhania kuwa kipindi tayari kimeundwa na utiririshaji umewashwa:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

Kisaidizi kamili hurejesha `transcript.ToString()`. Kufunga vipengee vya majibu, jibu la mwisho na kipindi hutoa rasilimali zake.

---

## Zoezi la 4 - Linganisha Rekodi Fupi na Ndefu

Kwanza linganisha nakala fupi ya maandishi na maandishi katika jenereta. Zingatia hasa majina ya bidhaa, nambari na istilahi za kiufundi. Matokeo ya modeli yanaweza kutofautiana, kwa hivyo nakala ya maandishi inayosikika kuwa ya kuaminika si lazima iwe sahihi.

Katika jaribio la Windows x64 kwa JavaScript SDK 2.5.0, rekodi fupi ilitoa maandishi lakini ilitambua vibaya majina ya bidhaa; muda wa sauti haukurudishwa. Muda uliochapishwa na mfano ni muda wa uchakataji, si muda wa rekodi.

Kisha jaribu rekodi ndefu zaidi na uangalie tofauti za utekelezaji:

| Mkondo | Mbinu ya kushughulikia sauti ndefu katika hazina |
|-------|---------------------------------------|
| Python | Hutumia `wave` kusoma fremu za PCM WAV, huandika vipande vya muda kwa faili ndefu zaidi ya sekunde 30 na kuunganisha nakala zake za maandishi. |
| JavaScript | Hupata vipande vya umbizo na data katika PCM WAV, huandika vipande vya muda kwa faili ndefu zaidi ya sekunde 30 na kuunganisha nakala zake za maandishi. |
| C# | Hupata vipande vya umbizo na data katika PCM WAV na hutumia vipande vya muda vya sekunde 30 kabla ya kuunganisha matokeo. |

> **Muhimu:** Kugawa katika vipande hakuhakikishi nakala kamili ya maandishi. Katika jaribio la Windows x64, mifano ya Python na JavaScript `whisper-medium` ilifika mwisho wa rekodi ndefu lakini ikaacha sehemu kubwa za katikati. Ulinganisho wa sekunde 15 ulipata sehemu kubwa zaidi za rekodi hiyo lakini ukakosa maneno mengi zaidi katika rekodi nyingine mbili. Kagua nakala yote ya maandishi kwa kuilinganisha na chanzo, si mwanzo na mwisho pekee. Matokeo yanaweza kutofautiana kulingana na modeli na kifaa.

Vigawaji vya vipande vya JavaScript na C# vinaunga mkono faili za PCM WAV zisizobanwa zenye sampuli za biti 8, 16, 24 au 32; hukataa umbizo mbovu au lisiloungwa mkono. Mifano hii ya hazina haithibitishi kuwa sauti iliyobanwa, MP3 na M4A zinaungwa mkono. Mifano yote mitatu husafisha faili za vipande vya muda baada ya uchakataji, hata unukuzi unaposhindwa. Tumia rekodi ambazo umeidhinishwa kuzichakata pekee.

### Jaribu mifano ya kundi

Baada ya faili fupi kufanya kazi, endesha mfano uliouchagua **bila hoja ya faili** kutoka kwenye mzizi wa hazina. Hugundua kila faili ya `zava-*.wav` , ikijumuisha mwongozo mrefu zaidi ikiwa upo:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

Katika PowerShell, tumia `python python\foundry-local-whisper.py` au `node javascript\foundry-local-whisper.mjs`; amri ya C# ni ileile. Amri hizi zinaweza kuchukua muda mrefu sana: endesha mkondo unaotaka kuchunguza pekee.

### Linganisha na ulichosikia

1. Chagua sampuli fupi na utafute `text` yake katika `samples/audio/generate_samples.py`. Soma maandishi asilia huku ukisikiliza rekodi.
2. Linganisha nakala na maandishi hayo. Angalia jina moja la bidhaa, nambari au istilahi ya kiufundi ambayo modeli ilitambua kwa usahihi na moja ambayo haikutambua. Ikiwa hakuna makosa, jaribu rekodi tofauti.
3. Ikiwa umesanidi wimbo wa lugha nyingine, endesha **WAV hiyo hiyo** ukiitumia na ulinganishe sehemu zilizoachwa na maneno yaliyotumika. Tofauti zinaweza kutokana na njia ya ombi au toleo la modeli; huu ni zoezi la uchunguzi, si jaribio la usawa.
4. Kwa hiari, andika sauti `zava-full-project-walkthrough.wav` waziwazi. Angalia ujumbe wa vipande katika wimbo uliochagua, kisha linganisha mwanzo, mpaka unaoonekana na mwisho na rekodi asili. Simama na uchunguze ikiwa uchakataji utashindwa; matokeo yaliyofanikiwa hayathibitishi kuwa sauti yote imeshughulikiwa.

> **Dokezo:** Kipande ni sehemu fupi ya rekodi. Sampuli zote tatu hugawa sauti ndefu katika vipindi visivyobadilika vya sekunde 30, si kwenye mipaka ya sentensi, kwa hiyo maneno au muktadha karibu na mgawanyo unaweza kupotea au kubadilika.

### Maswali ya kuzingatia

1. Ni maneno gani ambayo modeli ilisikia vibaya, na unaweza kuyathibitishaje?
2. Ni taarifa gani inayoweza kupotea sentensi inapovuka mpaka wa kipande?
3. Kwa nini nakala inaweza kuhitaji kukaguliwa na mtu kabla ya kushirikiwa?

---

## Zoezi la 5 - Jaribu na Utatue Matatizo

Jaribu kufanya mabadiliko madogo kwenye ingizo lako na uangalie matokeo. Chumba tulivu, usemi ulio wazi na rekodi fupi hurahisisha kubaini ikiwa mchakato unafanya kazi.

1. **Rekodi sentensi fupi:** Hifadhi PCM WAV ukitumia zana yako ya kawaida ya kurekodi, kagua sifa zake kama katika Zoezi la 1, kisha peleka njia yake kwa sampuli moja. Linganisha nakala na sentensi yako.
2. **Badilisha mada:** Jaribu sampuli tofauti ya Zava au rekodi yako mwenyewe ambayo umeidhinishwa kutumia. Hakikisha majina na nambari zinatambuliwa kwa uhakika.
3. **Tumia maandishi katika kazi ya gumzo:** Baada ya kukagua nakala na kurekebisha makosa, bandika sehemu fupi katika sampuli ya gumzo kutoka Sehemu ya 3 na uombe muhtasari. Linganisha muhtasari na nakala; muhtasari unaweza kuleta makosa ya ziada.

Ikiwa matokeo si yale uliyotarajia, tumia dalili kubaini hatua inayofuata:

| Dalili | Kitu cha kukagua |
|---------|---------------|
| Faili haipatikani au hakuna sampuli | Endesha ukiwa kwenye mzizi wa hifadhi ya msimbo, kagua njia na kiendelezi, au tengeneza sampuli za WAV katika Zoezi la 1. |
| Upakuaji au upakiaji wa modeli unashindwa | Kagua muunganisho wa intaneti kwa upakuaji wa kwanza, nafasi ya diski inayopatikana, toleo la mazingira ya utekelezaji na usaidizi wa kifaa. Matokeo ya C# pia huripoti hali ya usanidi wa mtoa utekelezaji. |
| WAV haiwezi kusomwa au kugawanywa vipande | Kagua umbizo na muda wake; hamisha faili kama PCM WAV isiyobanwa kisha ujaribu tena. |
| Nakala tupu au isiyo sahihi | Jaribu rekodi fupi ya Kiingereza iliyo wazi, kagua mpangilio wa lugha, na ulinganishe na rekodi asili. Python huripoti hitilafu ikiwa jibu lake halina vipengee vya maandishi ya unukuzi. |
| Matokeo marefu yanaonekana kutokamilika | Linganisha nakala yote na chanzo. Jaribu rekodi fupi zaidi au ugawaji wa mikono katika sehemu fupi, kisha kagua matokeo hayo pia; hakuna hakikisho kwamba sehemu fupi zitakuwa kamili. |

---

## Mambo Muhimu ya Kukumbuka

Umehamia kutoka kwa agizo la maandishi hadi ingizo la sauti huku ukidumisha uendeshaji wa ndani. Katalogi bado husaidia kupata na kupakia modeli, lakini unukuzi hutumia API maalum za sauti.

Mifano ya hifadhi ya msimbo hutumia njia tofauti za maombi ya sauti na ushughulikiaji wa faili ndefu. Linganisha matokeo yake badala ya kudhani kuwa usahihi au kiwango cha sauti iliyoshughulikiwa ni sawa.

| Dhana | Jambo la kukumbuka |
|---------|------------------|
| Maandalizi ya modeli | Chagua, pakua ikiwa inahitajika, na upakie `whisper-medium`. |
| Lugha | Sampuli zote tatu huomba Kiingereza. Kagua matokeo kila wakati. |
| Ushughulikiaji wa sauti | Zote tatu hugawa PCM WAV ndefu katika vipande; Python hutumia `wave`, ilhali JavaScript na C# hutambua fomati ya RIFF na vipande vya data. |
| Uthibitishaji | Usawa wa unukuzi wa sauti ndefu na usahihi wa unukuzi havijathibitishwa. |

---

## Rasilimali

- [Microsoft Learn: Unukuzi wa faili za sauti kwa kutumia Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Unganisha na SDK za inference](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [SDK ya Python ya Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Hatua Inayofuata

Endelea hadi [Sehemu ya 10: Kutumia Modeli Maalum au za Hugging Face](part10-custom-models.md) ili kuchunguza jinsi ya kuleta modeli tofauti kwenye Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->