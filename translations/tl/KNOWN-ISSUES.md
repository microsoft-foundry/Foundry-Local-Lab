# Mga Kilalang Isyu — Workshop ng Foundry Local

Mga isyung naranasan habang binubuo at sinusubukan ang workshop na ito sa isang **Snapdragon X Elite (ARM64)** device na nagpapatakbo ng Windows, gamit ang Foundry Local SDK v0.9.0, CLI v0.8.117, at .NET SDK 10.0.

> **Huling pagpapatunay sa hardware:** 2026-03-11. Inilalarawan ng mga ulat na ito ang mga bersyong nakalista sa ibaba, na maaaring hindi tumutugma sa kasalukuyang SDK. Hindi pa muling napatunayan ang mga ito sa Snapdragon hardware matapos ang paglipat ng SDK. Ginagamit ng kasalukuyang mga JavaScript sample ang SDK 2.5.0.

Sa Windows, patakbuhin ang `.\validate-npu-workaround.ps1` mula sa root ng repository upang buuin at subukan ang mga C# sample. Maaaring mag-download ng mga modelo ang mga sample. Itinatala ng script ang anumang palatandaan sa log na may kaugnayan sa NPU, pero hindi sapat ang mga palatandaang iyon lamang upang mapatunayan kung aling hardware ang nagpatakbo ng inference.

---

## 1. Hindi Nakikilala ng ONNX Runtime ang Snapdragon X Elite CPU

**Status:** Makasaysayang ulat sa upstream [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) ay isinara; hindi pa muling napatunayan ang kasalukuyang asal
**Kalubhaan:** Babala (hindi humahadlang sa pagpapatakbo)
**Bahagi:** ONNX Runtime / cpuinfo
**Makasaysayang pag-uulit:** Sa bawat pagsisimula ng serbisyo ng Foundry Local sa nasubok na Snapdragon X Elite device

Sa naunang SDK, naglabas ng dalawang babala ang bawat pagsisimula ng serbisyo ng Foundry Local:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Makasaysayang epekto:** Gumana ang inference sa kabila ng mga babala. Hindi pa nasusubukan ang kasalukuyang kombinasyon ng SDK at device.

**Inaasahan:** Dapat makilala ang Snapdragon X Elite bilang sinusuportahang ARM64 CPU nang hindi naglalabas ng mga mensaheng may antas ng error.

---

## 2. NullReferenceException ng SingleAgent sa Unang Pagpapatakbo

**Status:** Makasaysayang ulat sa upstream [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) ay isinara; hindi pa muling napatunayan ang kasalukuyang asal
**Kalubhaan:** Kritikal (pagka-crash)
**Bahagi:** Foundry Local C# SDK + Microsoft Agent Framework
**Makasaysayang pag-uulit:** Gamit ang mga bersyong nakalista sa ibaba, `dotnet run agent` nag-crash kaagad pagkatapos mai-load ang modelo.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Konteksto:** Sa makasaysayang bersyon, tinawag ng linya 37 ang `model.IsCachedAsync(default)`. Nangyari ang pag-crash sa unang pagpapatakbo matapos ihinto ang serbisyo. Nagtagumpay ang mga sumunod na pagpapatakbo gamit ang parehong code. Nagbago na mula noon ang sample at mga utos ng CLI; kailangan pa ring subukan ang kasalukuyang bersyon sa hardware.

**Epekto:** Paputol-putol — nagpapahiwatig ng race condition sa pagsisimula ng serbisyo o query sa catalog ng SDK. Maaaring bumalik ang `GetModelAsync()` tawag bago pa ganap na maging handa ang serbisyo.

**Inaasahan:** `GetModelAsync()` dapat maghintay hanggang maging handa ang serbisyo o magbalik ng malinaw na mensahe ng error kung hindi pa tapos magsimula ang serbisyo.

---

## 3. C# Nangangailangan ang SDK ng Tahasang RuntimeIdentifier

**Status:** Makasaysayang ulat sa upstream [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) ay isinara. Sa Windows x64, nabuo at nagpatakbo ng chat gamit ang naka-cache na modelo ang isang kopya ng sample na gumagamit ng SDK 2.5.0 nang walang tahasang RID. Hindi pa napatutunayan ang ARM64 at macOS.
**Kalubhaan:** Kulang sa dokumentasyon
**Bahagi:** `Microsoft.AI.Foundry.Local` NuGet package
**Makasaysayang pag-uulit:** Gumawa ng proyektong .NET 8+ nang walang `<RuntimeIdentifier>` sa `.csproj`

Nabigo ang build sa mensaheng:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Makasaysayang konteksto:** Naglalaman ang naunang SDK ng mga native binary at nangangailangan ng pagresolba sa mga asset na partikular sa platform. Hindi pinatutunayan ng pagsusuri sa Windows x64 sa itaas kung kailangan din ang parehong workaround sa ibang platform o bersyon ng SDK.

Nakadokumento ito sa MS Learn ([Paano gumamit ng native chat completions](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), kung saan ipinapakita ng mga tagubilin sa pagpapatakbo ang:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Gayunpaman, kailangang tandaan ng mga user ang `-r` flag sa bawat pagkakataon, na madaling makalimutan.

**Workaround:** Magdagdag ng fallback na awtomatikong tumutukoy sa `.csproj` upang `dotnet run` gumana nang walang anumang flag:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` ay isang built-in na property ng MSBuild na awtomatikong tumutukoy sa RID ng host machine. Ginagamit na ng mga test project ng SDK ang paraang ito. Tinatanggap pa rin ang mga tahasang `-r` flag kapag ibinigay ang mga ito.

> **Tandaan:** Kasama sa workshop `.csproj` ang fallback na ito upang `dotnet run` gumana agad sa anumang platform.

**Inaasahan:** Dapat kasama sa `.csproj` template sa dokumentasyon ng MS Learn ang paraang ito ng awtomatikong pagtukoy upang hindi na kailangang tandaan ng mga user ang `-r` flag.

---

## 4. JavaScript Whisper — Walang laman ang Resulta ng Audio Transcription/Binary

**Status:** Ang makasaysayang walang-lamang/binary output ay hindi naulit sa Windows x64 gamit ang JavaScript SDK 1.2.4 at naka-cache na `whisper-tiny`; nagbalik ng teksto ang ibang maikling WAV, bagaman may ilang error sa pagkilala, at iniulat nito ang tagal na zero para sa recording na 23.4 segundo. Nagbalik din ng teksto ang pagsusuri sa maikling file gamit ang SDK 2.5.0 `AudioSession` ngunit mali ang pagkilala sa mga pangalan ng produkto at walang ibinalik na tagal. Hindi pa nasusuri ang orihinal na makasaysayang file.
**Kalubhaan:** Malubha
**Bahagi:** implementasyon ng JavaScript Whisper (`foundry-local-whisper.mjs`) / `AudioSession`
**Makasaysayang pag-uulit:** Sa JavaScript SDK v0.9.x, `node foundry-local-whisper.mjs` nagbalik ng walang laman o binary na output sa halip na transcription na teksto.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Noong una, ang ikalimang audio file lang ang nagbalik ng walang laman; sa v0.9.x, iisang byte na ang ibinalik ng lahat ng 5 file (`\ufffd`) sa halip na transcription na teksto. Sa sumunod na pagsusuri sa x64, `zava-customer-inquiry.wav` naglabas ng transcript na hindi walang laman at walang mga pamalit na character, bagaman mali ang pagkilala sa mga pangalan ng produkto. Wala sa kasalukuyang fixtures ang makasaysayang `zava-product-description.wav` .

**Inaasahan:** `AudioSession` dapat magbalik ng kapaki-pakinabang na transcription na teksto. Ihambing ang mga pangalan at iba pang detalye sa recording; maaaring mag-iba ang katumpakan depende sa mga modelo at track.

---

## 5. Makasaysayang C# Target Framework ng SDK 0.9.0

**Status:** Makasaysayang obserbasyon sa SDK 0.9.0; isinara na ang kaugnay na ulat sa upstream [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) ay isinara
**Kalubhaan:** Kulang sa dokumentasyon
**Bahagi:** `Microsoft.AI.Foundry.Local` NuGet package v0.9.0
**Utos sa pag-install:** `dotnet add package Microsoft.AI.Foundry.Local`

Iisang target framework lang ang ipinapadala ng NuGet package:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Walang `net9.0` o `net10.0` TFM na kasama. Sa kabilang banda, ipinapadala ng kaugnay na package `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) ang `net8.0`, `net9.0`, `net10.0`, `net472`, at `netstandard2.0`.

### Pagsusuri sa Compatibility

| Target Framework | Build | Pagpapatakbo | Mga Tala |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Opisyal na sinusuportahan |
| net9.0 | ✅ | ✅ | Nabubuo sa pamamagitan ng forward-compat — ginagamit sa mga sample ng workshop |
| net10.0 | ✅ | ✅ | Nabubuo at tumatakbo sa pamamagitan ng forward-compat gamit ang .NET 10.0.3 runtime |

Nilo-load ang net8.0 assembly sa mas bagong runtime sa pamamagitan ng mekanismo ng forward-compatibility ng .NET, kaya nagtatagumpay ang build. Gayunpaman, hindi ito nakadokumento at hindi ito nasubukan ng team ng SDK.

Naglalaman ang naka-install na package ng SDK 2.5.0 ng `net8.0`, `net9.0` at `netstandard2.0` mga assembly. .NET 10 ang target ng workshop; matagumpay na na-build ang tatlong proyekto sa Windows x64, pero hindi pa muling napatunayan ang kasalukuyang asal sa runtime sa dating ARM64 device. Ang mga naunang pagsusuri lamang ang itinatala ng talahanayan.

---

## Mga Detalye ng Kapaligiran

| Bahagi | Bersyon |
|-----------|---------|
| OS | Windows 11 ARM64 |
| Hardware | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->