# Masuala Yanayojulikana — Warsha ya Foundry Local

Masuala yaliyokumbana nayo wakati wa kuunda na kujaribu warsha hii kwenye **Snapdragon X Elite (ARM64)** kifaa kinachoendesha Windows, chenye Foundry Local SDK v0.9.0, CLI v0.8.117, na .NET SDK 10.0.

> **Uthibitishaji wa mwisho wa maunzi:** 2026-03-11. Ripoti hizi zinaeleza matoleo yaliyoorodheshwa hapa chini, na huenda zisionyeshe SDK ya sasa. Bado hazijathibitishwa tena kwenye maunzi ya Snapdragon baada ya uhamishaji wa SDK. Sampuli za sasa za JavaScript zinatumia SDK 2.5.0.

Kwenye Windows, endesha `.\validate-npu-workaround.ps1` kutoka kwenye mzizi wa hazina ili kujenga na kujaribu sampuli za C## Sampuli zinaweza kupakua modeli. Hati hurekodi viashiria vyovyote vya kumbukumbu vinavyohusiana na NPU, lakini viashiria hivyo pekee havithibitishi ni maunzi gani yaliyotumika kuendesha inference.

---

## 1. CPU ya Snapdragon X Elite Haitambuliwi na ONNX Runtime

**Hali:** Ripoti ya awali ya upstream [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) ilifungwa; tabia ya sasa haijathibitishwa tena
**Ukali:** Onyo (isiyozuia utendaji)
**Kipengele:** ONNX Runtime / cpuinfo
**Uzalishaji upya wa awali:** Kila mara huduma ya Foundry Local ilipoanzishwa kwenye kifaa cha Snapdragon X Elite kilichojaribiwa

Kwa SDK ya awali, kila mara huduma ya Foundry Local ilipoanzishwa, ilitoa maonyo mawili:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Athari ya awali:** Inference ilifanya kazi licha ya maonyo hayo. Mchanganyiko wa SDK na kifaa cha sasa haujajaribiwa.

**Kilichotarajiwa:** Snapdragon X Elite inapaswa kutambuliwa kama CPU ya ARM64 inayotumika bila kutoa ujumbe wa kiwango cha hitilafu.

---

## 2. SingleAgent NullReferenceException Inapotumika kwa Mara ya Kwanza

**Hali:** Ripoti ya awali ya upstream [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) ilifungwa; tabia ya sasa haijathibitishwa tena
**Ukali:** Muhimu (kuacha kufanya kazi)
**Kipengele:** Foundry Local C## SDK + Microsoft Agent Framework
**Uzalishaji upya wa awali:** Kwa matoleo yaliyoorodheshwa hapa chini, `dotnet run agent` ilianguka mara tu baada ya modeli kupakiwa.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Muktadha:** Katika toleo la awali, mstari wa 37 uliita `model.IsCachedAsync(default)`. Kuanguka kulitokea mara ya kwanza baada ya kusimamisha huduma. Uendeshaji uliofuata kwa kutumia msimbo uleule ulifaulu. Sampuli na amri za CLI zimebadilika tangu wakati huo; toleo la sasa bado linahitaji kuthibitishwa kwenye maunzi.

**Athari:** Hutokea mara kwa mara — huashiria hali ya race katika uanzishaji wa huduma au uulizaji wa katalogi wa SDK. Wito wa `GetModelAsync()` unaweza kurudi kabla huduma haijawa tayari kabisa.

**Kilichotarajiwa:** `GetModelAsync()` inapaswa kusubiri hadi huduma iwe tayari au irudishe ujumbe wazi wa hitilafu ikiwa huduma haijamaliza kujianzisha.

---

## 3. C## SDK Inahitaji RuntimeIdentifier Iwekwe Wazi

**Hali:** Ripoti ya awali ya upstream [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) ilifungwa. Kwenye Windows x64, nakala ya sampuli iliyotumia SDK 2.5.0 ilijengwa na kuendesha mazungumzo kwa modeli iliyohifadhiwa kwenye kache bila RID iliyowekwa wazi. ARM64 na macOS bado hazijathibitishwa.
**Ukali:** Pengo la nyaraka
**Kipengele:** `Microsoft.AI.Foundry.Local` Kifurushi cha NuGet
**Uzalishaji upya wa awali:** Unda mradi wa .NET 8+ bila `<RuntimeIdentifier>` kwenye `.csproj`

Ujenzi unashindwa kwa ujumbe huu:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Muktadha wa awali:** SDK ya awali ilisambaza faili asilia na ilihitaji vipengee maalum vya jukwaa vitatuliwe. Jaribio la Windows x64 lililotajwa hapo juu halithibitishi kama suluhisho lilelile linahitajika kwenye majukwaa mengine au matoleo mengine ya SDK.

Hili limeandikwa kwenye MS Learn ([Jinsi ya kutumia ukamilishaji wa mazungumzo asilia](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), ambapo maagizo ya uendeshaji yanaonyesha:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Hata hivyo, watumiaji lazima wakumbuke `-r` bendera hiyo kila mara, jambo ambalo ni rahisi kusahau.

**Suluhisho la muda:** Ongeza njia mbadala ya utambuzi otomatiki kwenye `.csproj` ili `dotnet run` ifanye kazi bila bendera zozote:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` ni sifa iliyojengewa ndani ya MSBuild inayotatua RID ya mashine mwenyeji kiotomatiki. Miradi ya majaribio ya SDK yenyewe tayari hutumia muundo huu. Bendera za `-r` wazi bado hutumika zinapotolewa.

> **Dokezo:** Warsha `.csproj` inajumuisha njia hii mbadala ili `dotnet run` ifanye kazi moja kwa moja kwenye jukwaa lolote.

**Kilichotarajiwa:** Kiolezo cha `.csproj` kwenye nyaraka za MS Learn kinapaswa kujumuisha muundo huu wa utambuzi otomatiki ili watumiaji wasihitaji kukumbuka bendera ya `-r` .

---

## 4. JavaScript Whisper — Unukuzi wa Sauti Unarudisha Matokeo Tupu/ya Nambari Pacha

**Hali:** Matokeo tupu ya awali ya/nambari pacha hayakujirudia kwenye Windows x64 kwa JavaScript SDK 1.2.4 na `whisper-tiny`iliyohifadhiwa kwenye kache; faili tofauti fupi ya WAV ilitoa maandishi yenye baadhi ya makosa ya utambuzi na kuripoti muda wa sifuri kwa rekodi ya sekunde 23.4. Jaribio la SDK 2.5.0 kwenye faili fupi `AudioSession` pia lilirudisha maandishi, lakini lilikosea kutambua majina ya bidhaa na halikurudisha muda. Faili ya awali ya kihistoria bado haijathibitishwa.
**Ukali:** Kubwa
**Kipengele:** Utekelezaji wa JavaScript Whisper (`foundry-local-whisper.mjs`) / `AudioSession`
**Uzalishaji upya wa awali:** Kwa JavaScript SDK v0.9.x, `node foundry-local-whisper.mjs` ilirudisha matokeo tupu au ya nambari pacha badala ya unukuzi wa maandishi.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Mwanzoni, faili ya sauti ya 5 pekee ndiyo ilirudisha matokeo tupu; kufikia v0.9.x, faili zote 5 zilirudisha baiti moja (`\ufffd`) badala ya maandishi yaliyonukuliwa. Katika jaribio la baadaye la x64, `zava-customer-inquiry.wav` ilitoa unukuzi usio tupu bila vibambo vya kubadilisha, ingawa majina ya bidhaa hayakutambuliwa vizuri. Faili ya kihistoria ya `zava-product-description.wav` haipo kwenye faili za majaribio za sasa.

**Kilichotarajiwa:** `AudioSession` inapaswa kurudisha unukuzi wa maandishi unaoweza kutumika. Linganisha majina na maelezo mengine na rekodi; usahihi unaweza kutofautiana kulingana na modeli na nyimbo.

---

## 5. C# ya Kihistoria# Mfumo Lengwa wa SDK 0.9.0

**Hali:** Uchunguzi wa kihistoria wa SDK 0.9.0; ripoti inayohusiana ya upstream [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) ilifungwa
**Ukali:** Pengo la nyaraka
**Kipengele:** `Microsoft.AI.Foundry.Local` Kifurushi cha NuGet v0.9.0
**Amri ya usakinishaji:** `dotnet add package Microsoft.AI.Foundry.Local`

Kifurushi cha NuGet kina mfumo lengwa mmoja tu:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Hakuna `net9.0` au `net10.0` TFM iliyojumuishwa. Kinyume chake, kifurushi shirikishi `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) kinajumuisha `net8.0`, `net9.0`, `net10.0`, `net472`, na `netstandard2.0`.

### Majaribio ya Utangamano

| Mfumo lengwa | Jenga | Endesha | Maelezo |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Inatumika rasmi |
| net9.0 | ✅ | ✅ | Hujengwa kwa kutumia utangamano wa matoleo yajayo — limetumika kwenye sampuli za warsha |
| net10.0 | ✅ | ✅ | Hujengwa na kuendeshwa kwa kutumia utangamano wa matoleo yajayo pamoja na .NET 10.0.3 runtime |

Assembly ya net8.0 hupakiwa kwenye runtimes mpya kupitia utaratibu wa .NET wa utangamano wa matoleo yajayo, kwa hiyo ujenzi hufaulu. Hata hivyo, hili halijaandikwa wala kujaribiwa na timu ya SDK.

Kifurushi cha SDK 2.5.0 kilichosakinishwa kina `net8.0`, `net9.0` na `netstandard2.0` assembly. Warsha inalenga .NET 10; miradi yote mitatu ilijengwa kwenye Windows x64, lakini tabia ya sasa ya runtime kwenye kifaa cha kihistoria cha ARM64 haijathibitishwa tena. Jedwali linaonyesha majaribio ya awali pekee.

---

## Maelezo ya Mazingira

| Kipengele | Toleo |
|-----------|---------|
| Mfumo wa uendeshaji | Windows 11 ARM64 |
| Maunzi | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C##) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C## SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->