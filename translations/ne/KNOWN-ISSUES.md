# ज्ञात समस्याहरू — Foundry Local Workshop

यस कार्यशाला निर्माण र परीक्षण गर्दा भेटिएका समस्याहरू **Snapdragon X Elite (ARM64)** चलिरहेको Windows उपकरणमा, Foundry Local SDK v0.9.0, CLI v0.8.117, र .NET SDK 10.0 प्रयोग गर्दा।

> **हार्डवेयरमा अन्तिम प्रमाणीकरण:** 2026-03-11। यी विवरणहरू तल सूचीबद्ध संस्करणहरूका हुन्, हालको SDK का हुनैपर्छ भन्ने छैन। SDK माइग्रेसनपछि Snapdragon हार्डवेयरमा तिनको पुनःप्रमाणीकरण गरिएको छैन। हालका JavaScript नमुनाहरूले SDK 2.5.0 प्रयोग गर्छन्।

Windows मा, चलाउनुहोस् `.\validate-npu-workaround.ps1` C निर्माण र परीक्षण गर्न repository root बाट# नमुनाहरू। नमुनाहरूले मोडेलहरू डाउनलोड गर्न सक्छन्। स्क्रिप्टले NPU सम्बन्धित लग सङ्केतहरू अभिलेख गर्छ, तर ती सङ्केतहरूले मात्र कुन हार्डवेयरले इन्फरेन्स चलायो भन्ने प्रमाणित गर्दैनन्।

---

## 1. ONNX Runtime ले Snapdragon X Elite CPU पहिचान गर्दैन

**स्थिति:** ऐतिहासिक upstream रिपोर्ट [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) बन्द गरिएको थियो; हालको व्यवहार पुनःप्रमाणित गरिएको छैन
**गम्भीरता:** चेतावनी (अवरोधरहित)
**घटक:** ONNX Runtime / cpuinfo
**ऐतिहासिक पुनरुत्पादन:** परीक्षण गरिएको Snapdragon X Elite उपकरणमा Foundry Local सेवा सुरु हुने प्रत्येक पटक

पहिलेको SDK मा, Foundry Local सेवा सुरु हुने प्रत्येक पटक दुईवटा चेतावनी देखिन्थे:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**ऐतिहासिक प्रभाव:** चेतावनीहरूका बाबजुद इन्फरेन्सले काम गर्‍यो। हालको SDK र उपकरणको संयोजन जाँचिएको छैन।

**अपेक्षित:** Snapdragon X Elite लाई समर्थित ARM64 CPU का रूपमा पहिचान गरिनुपर्छ र त्रुटि-स्तरका सन्देशहरू देखिनु हुँदैन।

---

## 2. पहिलो पटक चलाउँदा SingleAgent NullReferenceException

**स्थिति:** ऐतिहासिक upstream रिपोर्ट [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) बन्द गरिएको थियो; हालको व्यवहार पुनःप्रमाणित गरिएको छैन
**गम्भीरता:** गम्भीर (क्र्यास)
**घटक:** Foundry Local C# SDK + Microsoft Agent Framework
**ऐतिहासिक पुनरुत्पादन:** तल सूचीबद्ध संस्करणहरूमा, `dotnet run agent` मोडेल लोड भएपछि तुरुन्तै क्र्यास भयो।

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**सन्दर्भ:** ऐतिहासिक संस्करणमा, लाइन 37 ले `model.IsCachedAsync(default)`लाई कल गर्‍यो। सेवा बन्द गरेपछि पहिलो पटक चलाउँदा क्र्यास भयो। उही कोड प्रयोग गरी पछिल्ला पटक चलाउँदा सफल भयो। नमुना र CLI आदेशहरू त्यसयता परिवर्तन भएका छन्; हालको संस्करणलाई अझै हार्डवेयरमा प्रमाणीकरण गर्न बाँकी छ।

**प्रभाव:** कहिलेकाहीँ मात्र — SDK को सेवा प्रारम्भीकरण वा क्याटलग क्वेरीमा race condition भएको सङ्केत गर्छ। `GetModelAsync()` कलले सेवा पूर्ण रूपमा तयार हुनुअघि नै फर्काउन सक्छ।

**अपेक्षित:** `GetModelAsync()` सेवा तयार नहुँदासम्म पर्खनुपर्छ वा सेवा प्रारम्भीकरण पूरा नभएको भए स्पष्ट त्रुटि सन्देश दिनुपर्छ।

---

## 3. C# SDK लाई स्पष्ट RuntimeIdentifier आवश्यक पर्छ

**स्थिति:** ऐतिहासिक upstream रिपोर्ट [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) बन्द गरिएको थियो। Windows x64 मा, SDK 2.5.0 प्रयोग गरी नमुनाको प्रतिलिपि बनाउँदा र स्पष्ट RID नदिई क्यास गरिएको मोडेलसँग च्याट चलाउँदा सफल भयो। ARM64 र macOS अझै अप्रमाणित छन्।
**गम्भीरता:** कागजातमा कमी
**घटक:** `Microsoft.AI.Foundry.Local` NuGet प्याकेज
**ऐतिहासिक पुनरुत्पादन:** यसबिना .NET 8+ परियोजना सिर्जना गर्नुहोस् `<RuntimeIdentifier>` मा `.csproj`

निर्माण गर्दा यस्तो त्रुटि आउँछ:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**ऐतिहासिक सन्दर्भ:** पहिलेको SDK मा नेटिभ बाइनरीहरू समावेश थिए र प्लेटफर्मअनुसारका सम्पत्तिहरू समाधान गर्नुपर्ने थियो। माथिको Windows x64 जाँचले अन्य प्लेटफर्म वा SDK संस्करणहरूमा पनि उही उपाय आवश्यक पर्छ भन्ने स्थापित गर्दैन।

यो MS Learn मा दस्तावेज गरिएको छ ([नेटिभ च्याट पूरा गर्ने सुविधा कसरी प्रयोग गर्ने](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), जहाँ चलाउने निर्देशनहरूमा यस्तो देखाइएको छ:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

तर, प्रयोगकर्ताहरूले प्रत्येक पटक `-r` फ्ल्याग सम्झनुपर्छ, जुन सजिलै बिर्सन सकिन्छ।

**उपाय:** आफ्नो `.csproj` मा स्वतः-पहिचान fallback थप्नुहोस्, ताकि `dotnet run` कुनै फ्ल्यागबिना काम गरोस्:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` यो होस्ट मेसिनको RID स्वतः समाधान गर्ने, MSBuild मा निर्मित गुण हो। SDK का आफ्नै परीक्षण परियोजनाहरूले पनि यही ढाँचा प्रयोग गर्छन्। स्पष्ट `-r` फ्ल्यागहरू दिइएमा अझै पनि मान्य हुन्छन्।

> **ध्यान दिनुहोस्:** कार्यशालामा `.csproj` यो fallback समावेश छ, त्यसैले `dotnet run` कुनै पनि प्लेटफर्ममा सिधै काम गर्छ।

**अपेक्षित:** MS Learn का कागजातमा रहेको `.csproj` टेम्प्लेटमा यो स्वतः-पहिचान ढाँचा समावेश हुनुपर्छ, ताकि प्रयोगकर्ताहरूले `-r` फ्ल्याग सम्झनु नपरोस्।

---

## 4. JavaScript Whisper — अडियो ट्रान्सक्रिप्सनले खाली/बाइनरी आउटपुट दिन्छ

**स्थिति:** ऐतिहासिक रूपमा खाली/बाइनरी आउटपुट, JavaScript SDK 1.2.4 र क्यास गरिएको `whisper-tiny`प्रयोग गर्दा Windows x64 मा दोहोरिएन; फरक छोटो WAV ले केही पहिचान त्रुटिसहित पाठ दियो र 23.4-सेकेन्डको रेकर्डिङको अवधि शून्य देखायो। छोटो फाइलमा गरिएको SDK 2.5.0 `AudioSession` जाँचले पनि पाठ फर्कायो, तर उत्पादनका नामहरू गलत पहिचान गर्‍यो र अवधि दिएन। ऐतिहासिक मूल फाइल अझै अप्रमाणित छ।
**गम्भीरता:** प्रमुख
**घटक:** JavaScript Whisper कार्यान्वयन (`foundry-local-whisper.mjs`) / `AudioSession`
**ऐतिहासिक पुनरुत्पादन:** JavaScript SDK v0.9.x मा, `node foundry-local-whisper.mjs` ले पाठ ट्रान्सक्रिप्सनको सट्टा खाली वा बाइनरी आउटपुट दियो।

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

सुरुमा पाँचौँ अडियो फाइलले मात्र खाली आउटपुट दियो; v0.9.x सम्म आइपुग्दा सबै 5 फाइलले ट्रान्सक्राइब गरिएको पाठको सट्टा एक बाइट (`\ufffd`) दिए। पछिल्लो x64 जाँचमा, `zava-customer-inquiry.wav` ले प्रतिस्थापन अक्षरबिना गैर-खाली ट्रान्सक्रिप्ट दियो, यद्यपि उत्पादनका नामहरू गलत पहिचान भए। ऐतिहासिक `zava-product-description.wav` हालका fixtures मा छैन।

**अपेक्षित:** `AudioSession` ले प्रयोग गर्न मिल्ने पाठ ट्रान्सक्रिप्सन दिनुपर्छ। नाम र अन्य विवरणहरू रेकर्डिङसँग तुलना गर्नुहोस्; मोडेल र ट्र्याकअनुसार शुद्धता फरक हुन सक्छ।

---

## 5. ऐतिहासिक C# SDK 0.9.0 को Target Framework

**स्थिति:** ऐतिहासिक SDK 0.9.0 को अवलोकन; सम्बन्धित upstream रिपोर्ट [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) बन्द गरिएको थियो
**गम्भीरता:** कागजातमा कमी
**घटक:** `Microsoft.AI.Foundry.Local` NuGet प्याकेज v0.9.0
**स्थापना आदेश:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet प्याकेजमा एउटा मात्र target framework समावेश छ:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

कुनै `net9.0` वा `net10.0` TFM समावेश छैन। यसको विपरीत, साथमा आउने प्याकेज `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) ले `net8.0`, `net9.0`, `net10.0`, `net472`समावेश गर्छ, र `netstandard2.0`.

### अनुकूलता परीक्षण

| Target Framework | निर्माण | चलाउने | टिप्पणीहरू |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | आधिकारिक रूपमा समर्थित |
| net9.0 | ✅ | ✅ | forward-compat मार्फत निर्माण हुन्छ — कार्यशाला नमुनाहरूमा प्रयोग गरिएको |
| net10.0 | ✅ | ✅ | .NET 10.0.3 runtime सँग forward-compat मार्फत निर्माण र सञ्चालन हुन्छ |

net8.0 assembly, .NET को forward-compatibility संयन्त्रमार्फत नयाँ runtime हरूमा लोड हुन्छ, त्यसैले निर्माण सफल हुन्छ। तर, यो दस्तावेज गरिएको छैन र SDK टोलीले परीक्षण गरेको छैन।

स्थापित SDK 2.5.0 प्याकेजमा `net8.0`, `net9.0` र `netstandard2.0` assembly हरू छन्। कार्यशालाले .NET 10 लाई लक्ष्य गर्छ; Windows x64 मा तीनवटै परियोजना निर्माण भए, तर ऐतिहासिक ARM64 उपकरणमा हालको runtime व्यवहार पुनःप्रमाणित गरिएको छैन। तालिकामा पहिलेका परीक्षणहरू मात्र उल्लेख छन्।

---

## वातावरणका विवरण

| घटक | संस्करण |
|-----------|---------|
| OS | Windows 11 ARM64 |
| हार्डवेयर | Snapdragon X Elite (X1E78100) |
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
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->