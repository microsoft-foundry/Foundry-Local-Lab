![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग 2&#58; Foundry Local SDK की गहन जानकारी

> **लक्ष्य:** स्थानीय मॉडल खोजने और प्रबंधित करने के लिए Foundry Local SDK का उपयोग करें, और समझें कि स्थानीय वेब सेवा का उपयोग कब करना चाहिए।

## अवलोकन

भाग 1 में आपने Foundry Local कमांड&#45;लाइन इंटरफ़ेस (CLI) का उपयोग करके मॉडल खोजे थे। अब आप सॉफ़्टवेयर डेवलपमेंट किट (SDK)का उपयोग करके किसी एप्लिकेशन से वही काम कर सकते हैं। SDK को अपने एप्लिकेशन का वह हिस्सा समझें जो मॉडल तैयार करता है; इसके बाद आपका चैट कोड उससे सवालों के जवाब दिला सकता है।

आप Python, JavaScript या C#&#46; में मॉडल का जीवनचक्र जानेंगे। एक भाषा चुनें और अपनी गति से अभ्यास करें। पूरा API देखने के लिए [मौजूदा SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ही प्रामाणिक संदर्भ है।

## सीखने के उद्देश्य

इस लैब के अंत तक आप ये कर सकेंगे&#58;

- CLI और SDK के बीच अंतर समझाना।
- एक मैनेजर को आरंभ करना और उसकी सूची में मॉडल ढूँढ़ना।
- मॉडल डाउनलोड करने, लोड करने और अनलोड करने के बीच अंतर बताना।
- उपनामों, हार्डवेयर वेरिएंट और एक्ज़ीक्यूशन प्रोवाइडर को समझाना।
- नेटिव इनफ़रेंस और वैकल्पिक स्थानीय वेब सेवा में से चुनना।

---

## पूर्वापेक्षाएँ

पूरा करें [भाग 1](part1-getting-started.md)&#46; कार्यशाला के उदाहरणों के लिए Python 3&#46;11–3&#46;14, Node&#46;js 22 या उसके बाद का संस्करण, अथवा &#46;NET 10 SDK इस्तेमाल करें। Python की यह सीमा आगे के अभ्यासों में उपयोग की जाने वाली Agent Framework निर्भरता को भी ध्यान में रखती है।

कैटलॉग खोजने के लिए CLI उपयोगी है, लेकिन मौजूदा SDK के लिए किसी एप्लिकेशन के अंतिम&#45;उपयोगकर्ता डिवाइस पर CLI होना ज़रूरी नहीं है। पैकेज, मॉडल और संभवतः एक्ज़ीक्यूशन प्रोवाइडर को पहली बार डाउनलोड करने के लिए इंटरनेट कनेक्शन चाहिए।

> **ध्यान दें:** कार्यशाला का C&#35;# प्रोजेक्ट &#46;NET 10 को लक्षित करता है, जो दीर्घकालिक समर्थन वाला रिलीज़ है। &#46;NET 9 का समर्थन 10 नवंबर 2026 को समाप्त हो गया; देखें [&#46;NET जीवनचक्र](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## अवधारणा&#58; SDK और CLI

दोनों टूल स्थानीय मॉडल प्रबंधित करते हैं, लेकिन उनकी ज़रूरतें अलग&#45;अलग हैं। इंटरैक्टिव रूप से काम करने के लिए CLI का उपयोग करें; जब आपके प्रोग्राम को स्वयं मॉडल प्रबंधित करने हों, तब SDK का उपयोग करें।

| कार्य | CLI | SDK |
|------|-----|-----|
| मॉडल खोजें | `foundry model list` | मैनेजर का कैटलॉग देखें |
| मॉडल डाउनलोड करें | `foundry model download <alias>` | मॉडल ऑब्जेक्ट के ज़रिए डाउनलोड करें |
| सर्वर की जाँच करें | `foundry server status` | वैकल्पिक वेब सेवा शुरू करें और उसके URL पढ़ें |
| इनफ़रेंस चलाएँ | CLI कमांड | प्रक्रिया के भीतर नेटिव इनफ़रेंस या OpenAI&#45;संगत स्थानीय एंडपॉइंट |

&#42;&#42;कंट्रोल प्लेन&#42;&#42; **मॉडल तैयार करता है&#58; उसे खोजता, डाउनलोड करता, लोड करता और अनलोड करता है। &#42;&#42;डेटा प्लेन&#42;&#42;** इनफ़रेंस संभालता है&#58; प्रॉम्प्ट भेजना और जनरेट किया गया जवाब पाना। नेटिव इनफ़रेंस के लिए HTTP सर्वर की ज़रूरत नहीं होती; बाहरी इनफ़रेंस SDK वैकल्पिक स्थानीय वेब सेवा का उपयोग करता है। **डेटा प्लेन** इनफ़रेंस संभालता है&#58; प्रॉम्प्ट भेजना और जनरेट किया गया जवाब पाना। नेटिव इनफ़रेंस के लिए HTTP सर्वर की ज़रूरत नहीं होती; बाहरी इनफ़रेंस SDK वैकल्पिक स्थानीय वेब सेवा का उपयोग करता है।

---

## लैब अभ्यास

### अभ्यास 1&#58; SDK इंस्टॉल करें

अलग&#45;अलग SDK पीढ़ियों के कोड को मिलाने के बजाय, कार्यशाला प्रोजेक्ट की निर्भरता फ़ाइल का उपयोग करें। अपने चेकआउट में फ़ाइलें देखकर इंस्टॉल किए गए वास्तविक संस्करण जाँचें।

<details>
<summary><h3>🐍 Python</h3></summary>

रिपॉज़िटरी के रूट से वर्चुअल एनवायरनमेंट बनाएँ और उसे सक्रिय करें&#58;

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS या Linux पर यह इस्तेमाल करें&#58;

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

मौजूदा पैकेज है `foundry-local-sdk`, जिसे इस नाम से इंपोर्ट किया जाता है `foundry_local_sdk`&#46; पुराना `foundry_local` इंपोर्ट और कंस्ट्रक्टर बूटस्ट्रैप पुराने SDK के लिए हैं; देखें [माइग्रेशन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

कार्यशाला का `package.json` पिन करता है `foundry-local-sdk` 2&#46;5&#46;0। v2 JavaScript स्रोत यहाँ है [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); पुरानी `sdk/js` डायरेक्टरी पुराने इम्प्लीमेंटेशन का वर्णन करती है। अलग&#45;अलग प्रमुख पैकेज संस्करणों के उदाहरणों को न मिलाएँ।

</details>

<details>
<summary><h3>💜 C&#35;#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

नए प्रोजेक्ट के लिए, [मौजूदा SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) इसका उपयोग करता है `Microsoft.AI.Foundry.Local`&#46; इसके प्लेटफ़ॉर्म&#45;विशिष्ट प्रोजेक्ट सेटिंग, रनटाइम आइडेंटिफ़ायर और वैकल्पिक Linux GPU निर्भरताएँ महत्वपूर्ण हैं&#58; उस संदर्भ और [आधिकारिक वेब&#45;सर्वर प्रोजेक्ट](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)का पालन करें, न कि पुराने WinML पैकेज संस्करण&#45;सीमा की नकल करें। [NuGet पैकेज पृष्ठ](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) प्रकाशित संस्करणों की सूची देता है।

> **ध्यान दें:** आधिकारिक सैंपल का प्रोजेक्ट कॉन्फ़िगरेशन स्वयं &#46;NET 9 को लक्षित कर सकता है। नए प्रोजेक्ट के रूप में इस्तेमाल करने से पहले उसका लक्ष्य जाँचें और उसे किसी समर्थित फ़्रेमवर्क के अनुरूप बनाएँ; अपने प्लेटफ़ॉर्म पर नतीजे की पुष्टि करें।

</details>

### अभ्यास 2&#58; कैटलॉग देखें

एक **कैटलॉग** SDK के लिए उपलब्ध मॉडल सूचीबद्ध करता है; इसका अर्थ यह नहीं कि हर मॉडल डाउनलोड हो चुका है। अपनी भाषा के लिए संक्षिप्त क्विकस्टार्ट यहाँ से शुरू करें [मौजूदा SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)&#46; यह मैनेजर बनाता है और कोई मॉडल लोड किए बिना मॉडल सूचीबद्ध करता है।

| भाषा | आरंभीकरण और कैटलॉग |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, फिर `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, फिर `await manager.catalog.getModels()` |
| C&#35;# | `CreateAsync(config, logger)`, फिर `FoundryLocalManager.Instance.GetCatalogAsync()` और `ListModelsAsync()` |

Python सिंगलटन एक्सेस, मौजूदा Python API का हिस्सा है। JavaScript 2&#46;5&#46;0 में, इससे मिला मैनेजर इस्तेमाल करें `create()` और काम पूरा होने पर उसे डिस्पोज़ करें।

<details>
<summary><h3>🐍 Python</h3></summary>

इस उदाहरण को इस नाम से सेव करें `inspect_catalog.py` में `python`, फिर इसे उस डायरेक्टरी से चलाएँ&#58; `python inspect_catalog.py` उस डायरेक्टरी से&#58;

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**अपेक्षित परिणाम:** गिनती और अधिकतम दस उपनाम दिखाई देंगे। इस सूची से कोई मॉडल डाउनलोड नहीं होता। सूची बनाने में विफलता होने पर भी मैनेजर बंद हो जाता है।

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

कार्यशाला की निर्भरताएँ इंस्टॉल करने के बाद यह पूरा JavaScript 2&#46;5&#46;0 उदाहरण आज़माएँ। इसे इस नाम से सेव करें `inspect-catalog.mjs` में `javascript`, फिर चलाएँ `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**अपेक्षित परिणाम:** आपको उपनामों की संख्या, चुनी गई ID और उस उपनाम के वेरिएंट की ID तथा उपलब्ध मेटाडेटा दिखाई देंगे। संख्या और फ़ील्ड डिवाइस और कैटलॉग के अनुसार अलग&#45;अलग होते हैं। यदि वह उपनाम उपलब्ध न हो, तो इनमें से कोई चुनें `foundry model list`&#46; कैटलॉग का निरीक्षण करने से मॉडल डाउनलोड नहीं होता। यह उदाहरण [संस्करणित JavaScript मॉडल API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) और [मेटाडेटा प्रकारों](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C&#35;#</h3></summary>

में [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), इसके तुरंत बाद निम्नलिखित जोड़ें `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

चलाएँ `dotnet run chat` से `csharp`. **अपेक्षित परिणाम:** सैंपल आगे बढ़कर चुने गए मॉडल को डाउनलोड और लोड करने से पहले, गिनती और अधिकतम दस उपनाम दिखाई देंगे। यह स्निपेट मौजूदा मेथड में जोड़ने के लिए है, अलग से चलने वाला प्रोग्राम नहीं।

</details>

कई ट्रैक में मेटाडेटा देखने के लिए, इस्तेमाल करें `foundry model info phi-3.5-mini` और `foundry model list --variants` पुराने `FoundryModelInfo` API

### अभ्यास 3&#58; डाउनलोड करें, लोड करें और अनलोड करें

अब मॉडल की यात्रा पर चलें। एक **कैश** डिस्क पर मौजूद संग्रहण है; लोड करने से चुना गया मॉडल इनफ़रेंस के लिए रनटाइम में आता है। अनलोड करने से वह मेमोरी से हट जाता है, लेकिन कैश में मौजूद डाउनलोड मिटता नहीं है।

1. इनमें से कोई उपनाम चुनें `foundry model list` या SDK कैटलॉग से। एक **उपनाम** एक छोटा नाम है, जैसे `phi-4-mini`, `phi-3.5-mini`, या `qwen2.5-0.5b`.
2. इससे मॉडल ऑब्जेक्ट प्राप्त करें `manager.catalog.get_model(alias)` Python में, `await manager.catalog.getModel(alias)` JavaScript में, या `await catalog.GetModelAsync(alias)` C&#35; में#.
3. जाँचें कि लुकअप सफल हुआ। ज़रूरत हो तो डाउनलोड करें, फिर लोड करें। उपयोग के बाद उसे अनलोड करें और संसाधनों की सफ़ाई करें।

पूरा चैट उदाहरण देखने के लिए, संबंधित कार्यशाला सैंपल पढ़ें&#58; [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), या [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)&#46; भाग 3 में इसे चलाने का तरीका बताया गया है। Python और JavaScript सैंपल सफ़ाई के लिए `finally` का उपयोग करते हैं; C&#35;# सैंपल सामान्य स्थिति में अनलोड करता है, इसलिए इसे अपनाते समय त्रुटि&#45;सुरक्षित सफ़ाई जोड़ें।

| चरण | Python | JavaScript | C&#35;# |
|------|--------|------------|----|
| डाउनलोड करें | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| लोड करें | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| अनलोड करें | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

ये चरण 2 में प्राप्त मॉडल पर किए जाने वाले अलग&#45;अलग ऑपरेशन हैं, अपने आप में चलने वाले प्रोग्राम नहीं। अनलोड करने के बाद डाउनलोड की गई प्रति कैश में बनी रहती है, इसलिए अगली बार उसका फिर से उपयोग किया जा सकता है।

पहले CLI के साथ पूरा जीवनचक्र आज़माएँ; यदि उपनाम उपलब्ध न हो, तो उसे बदल दें&#58;

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**अपेक्षित परिणाम:** मॉडल अनलोड होने के बाद भी कैश में सूचीबद्ध रहता है। पहली बार डाउनलोड होने में समय लग सकता है। ये कमांड CLI के डेमन को प्रबंधित करते हैं; SDK एप्लिकेशन अपना इन&#45;प्रोसेस रनटाइम प्रबंधित करते हैं और उनका कॉन्फ़िगरेशन या कैश स्थान अलग हो सकता है। यह न मानें कि डेमन में लोड किए गए मॉडल की सूची, SDK एप्लिकेशन में लोड किए गए मॉडल की सूची जैसी ही है। देखें [CLI संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

इसी जीवनचक्र को SDK के नज़रिए से देखने के लिए, नीचे अभ्यास 5 में दिया पूरा JavaScript उदाहरण इस्तेमाल करें। ऑपरेशन से पहले और बाद में यह अपने मैनेजर के ज़रिए कैश किए गए और लोड किए गए मॉडल जाँचता है।

> **सुझाव:** पहले डाउनलोड में कई मिनट लग सकते हैं और काफ़ी डिस्क स्थान चाहिए। उपलब्धता, मॉडल का आकार और संगत हार्डवेयर बदल सकते हैं, इसलिए किसी तय सूची पर निर्भर रहने के बजाय लाइव कैटलॉग देखें। [अपस्ट्रीम प्रोजेक्ट](https://github.com/microsoft/Foundry-Local) GPT&#45;OSS, Qwen, DeepSeek, Mistral और Phi सहित मॉडल परिवारों का वर्णन करता है; हर मॉडल या वेरिएंट हर डिवाइस पर उपलब्ध नहीं होता।

### अभ्यास 4&#58; वेरिएंट और हार्डवेयर को समझें

एक **वेरिएंट** किसी खास रनटाइम या डिवाइस के लिए तैयार किया गया मॉडल होता है। एक **एक्ज़ीक्यूशन प्रोवाइडर** (EP) इनफ़रेंस को CPU, GPU या NPU जैसे हार्डवेयर से जोड़ता है। उपनाम से SDK को उपयुक्त उपलब्ध वेरिएंट चुनने में मदद मिलती है; यह किसी खास डिवाइस या हर कॉन्फ़िगरेशन में सर्वोत्तम प्रदर्शन की गारंटी नहीं देता।

चलाएँ `foundry model list --variants` और `foundry model info <alias>` उपलब्ध विकल्पों का निरीक्षण करने के लिए। SDK&#45;विशिष्ट मेटाडेटा और चयन के तरीकों के लिए, इंस्टॉल किए गए संस्करण का संदर्भ देखें।

डाउनलोड करने से पहले, मेटाडेटा मॉडल के कार्य, आकार, लाइसेंस और उपलब्ध वेरिएंट की तुलना करने में मदद कर सकता है। लाइव कैटलॉग में ये विवरण जाँचें; चैट के लिए उपयुक्त मॉडल ज़रूरी नहीं कि स्पीच ट्रांसक्रिप्शन या टूल कॉलिंग के लिए भी उपयुक्त हो।

मौजूदा [इनफ़रेंस इंटीग्रेशन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) के उदाहरणों में एक्ज़ीक्यूशन प्रोवाइडर का रजिस्ट्रेशन शामिल है। हार्डवेयर समर्थन और सेटअप प्लेटफ़ॉर्म तथा पैकेज संस्करण के अनुसार अलग&#45;अलग होते हैं। अलग WinML पैकेज या किसी खास NPU प्रोवाइडर की मौजूदगी न मानें&#58; आधिकारिक प्रोजेक्ट कॉन्फ़िगरेशन और अपने डिवाइस पर उपलब्ध प्रोवाइडर जाँचें।

### अभ्यास 5&#58; नेटिव इनफ़रेंस या स्थानीय HTTP?

नेटिव इनफ़रेंस एप्लिकेशन की प्रक्रिया में चलता है। जब मॉडल की ज़रूरत केवल उसी एप्लिकेशन को हो, तो यह शुरुआत करने का एक अच्छा तरीका है। [नेटिव चैट गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) हर भाषा के लिए पूरे और मौजूदा उदाहरण देता है।

स्थानीय वेब सेवा OpenAI&#45;संगत REST एंडपॉइंट उपलब्ध कराती है। इसका उपयोग तब करें जब OpenAI SDK या किसी अन्य HTTP क्लाइंट को मॉडल कॉल करना हो। सेवा शुरू करने के बाद ही उसका दिया गया URL पढ़ें, और OpenAI क्लाइंट के लिए उसमें यह जोड़ें `/v1` जैसा कि भाग 3 में दिखाया गया है। गतिशील रूप से दिया गया पोर्ट यह मानने से बचाता है कि कोई तय पोर्ट खाली होगा।

> **ध्यान दें:** JavaScript SDK 2&#46;5&#46;0 नेटिव उदाहरण के लिए `ChatSession` का उपयोग करता है। इसका पुराना प्रत्यक्ष `ChatClient` अप्रचलित है और इसका रिस्पॉन्स फ़ॉर्मैट अलग है। देखें [नेटिव चैट गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

नेटिव स्ट्रीमिंग और SDK जीवनचक्र का निरीक्षण एक साथ आज़माएँ। इस पूरे JavaScript 2&#46;5&#46;0 उदाहरण को इस नाम से सेव करें `native-lifecycle.mjs` में `javascript` और चलाएँ `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**अपेक्षित परिणाम:** टेक्स्ट टुकड़ों में आता है। अनलोड करने के बाद, इस मैनेजर की लोड की गई मॉडल सूची में मॉडल नहीं दिखता, लेकिन कैश में बना रहता है। सूचियों में दूसरे मॉडल भी दिखाई दे सकते हैं। यह उदाहरण वेब सेवा शुरू नहीं करता। यदि आपके डिवाइस को एक्ज़ीक्यूशन प्रोवाइडर के अतिरिक्त सेटअप की ज़रूरत हो, तो देखें [आधिकारिक इंटीग्रेशन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **समस्या निवारण:** मॉडल के संदर्भ कैश के लिए नेटिव जनरेशन में काफी मेमोरी की आवश्यकता हो सकती है। यदि मेमोरी आवंटित न हो पाए, तो मेमोरी का अधिक उपयोग करने वाले अन्य ऐप्लिकेशन बंद करें या छोटा मॉडल आज़माएँ, जैसे `qwen2.5-0.5b`, उपनाम बदलकर। परिणाम और मेमोरी की आवश्यकताएँ मॉडल और डिवाइस के अनुसार अलग-अलग होती हैं।

Python और C# सीखने वाले इसमें दिए गए पूरे उदाहरणों का अनुसरण कर सकते हैं [नेटिव चैट गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), फिर परिणामों की तुलना अपने भाग 3 के HTTP नमूने से कर सकते हैं।

### अभ्यास 6: मॉडल के संस्करण और कैटलॉग अपडेट जाँचें

उपलब्ध मॉडल कैटलॉग समय के साथ बदलता रहता है। JavaScript 2.5.0 के कैटलॉग अभ्यास में, प्राप्त करने के बाद निम्नलिखित जोड़ें `model` चयनित वैरिएंट की कैटलॉग के नवीनतम मेल खाते संस्करण से तुलना करने के लिए:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**अपेक्षित परिणाम:** ID मेल भी खा सकते हैं और अलग भी हो सकते हैं। इससे SDK का कैटलॉग मेटाडेटा जाँचा जाता है; यह किसी मॉडल को रीफ़्रेश, डाउनलोड, लोड या अपग्रेड करने के लिए बाध्य नहीं करता। कोई दूसरा संस्करण चुनने से पहले वैरिएंट, आकार, लाइसेंस और हार्डवेयर संगतता की समीक्षा करें। यह विधि यहाँ प्रलेखित है [संस्करणयुक्त कैटलॉग स्रोत](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

पुराने Python `refresh_catalog()`, `is_model_upgradeable()`और `upgrade_model()` उदाहरण पुराने API के हैं। स्पष्ट रीफ़्रेश या अपग्रेड करने का प्रयास करने से पहले, इंस्टॉल किए गए संस्करण का [वर्तमान संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) और माइग्रेशन गाइड देखें; सत्यापित API के बिना यह लैब किसी समकक्ष सार्वजनिक ऑपरेशन का दावा नहीं करती।

### अभ्यास 7: रीजनिंग मॉडल की तुलना करें

अपने डिवाइस पर उपलब्ध दूसरा चैट-मॉडल उपनाम आज़माएँ। यदि कैटलॉग में आपके हार्डवेयर के लिए `phi-4-mini-reasoning` उपलब्ध हो, तो उसी गणित के प्रश्न का उपयोग करके इसकी तुलना किसी अन्य उपलब्ध चैट मॉडल से करें। Microsoft का [मॉडल कार्ड](https://huggingface.co/microsoft/Phi-4-mini-reasoning) गणितीय तर्क पर इसके फ़ोकस का वर्णन करता है।

उदाहरण के लिए, इसमें उपलब्ध उपनामों की जाँच करने के बाद `foundry model list`, इसे अलग से चलाएँ:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**अपेक्षित परिणाम:** उत्तर की तुलना 391 से करें और प्रतिक्रिया समय तथा आउटपुट की लंबाई पर ध्यान दें। मॉडल अलग या गलत उत्तर दे सकते हैं। रीजनिंग मॉडल में मॉडल-विशिष्ट मार्कर शामिल हो सकते हैं; यह न मानें कि सभी मॉडल रीजनिंग दिखाते हैं या समान टैग का उपयोग करते हैं। यदि रीजनिंग उपनाम उपलब्ध न हो, तो इसके बजाय दो उपलब्ध चैट मॉडलों की तुलना करें।

यदि कोई मॉडल न मिले या लोड न हो, तो कैटलॉग की सूची फिर से देखें और संगत वैरिएंट आज़माएँ। [CLI संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) और हार्डवेयर सेटिंग बदलने से पहले, अपने इंस्टॉल किए गए संस्करण के लिए SDK संदर्भ देखें।

---

## मुख्य बातें

| अवधारणा | आपने क्या सीखा |
|---------|------------------|
| कैटलॉग और कैश | उपलब्ध मॉडल और डाउनलोड किए गए मॉडल अलग-अलग सूचियाँ हैं। |
| जीवनचक्र | खोजें → डाउनलोड करें → लोड करें → उपयोग करें → अनलोड करें। |
| उपनाम | छोटे नाम उपयुक्त उपलब्ध हार्डवेयर वैरिएंट चुनने में मदद करते हैं। |
| नेटिव और REST | इन-प्रोसेस इन्फ़रेंस के लिए वेब सेवा की आवश्यकता नहीं होती; OpenAI-संगत क्लाइंट वैकल्पिक स्थानीय एंडपॉइंट का उपयोग करते हैं। |
| संस्करण | SDK के अलग-अलग संस्करणों में अलग API होते हैं; अपने इंस्टॉल किए गए पैकेज के अनुरूप उदाहरणों का उपयोग करें। |

## संसाधन

- [वर्तमान SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK माइग्रेशन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [इन्फ़रेंस SDK एकीकरण](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [नेटिव चैट कंप्लीशन](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## अगले चरण

आगे बढ़ें [भाग 3: OpenAI के साथ SDK का उपयोग](part3-sdk-and-apis.md) किसी OpenAI क्लाइंट को स्थानीय मॉडल से जोड़ने के लिए।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->