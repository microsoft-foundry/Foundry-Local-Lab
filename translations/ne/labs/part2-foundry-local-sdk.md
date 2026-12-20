![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग २: Foundry Local SDK को विस्तृत अध्ययन

> **उद्देश्य:** स्थानीय मोडेलहरू पत्ता लगाउन र व्यवस्थापन गर्न Foundry Local SDK प्रयोग गर्नुहोस्, र स्थानीय वेब सेवाको प्रयोग कहिले गर्ने भन्ने बुझ्नुहोस्।

## परिचय

भाग १ मा तपाईंले Foundry Local कमान्ड-लाइन इन्टरफेस (CLI) प्रयोग गरेर मोडेलहरू अन्वेषण गर्नुभयो। अब तपाईं सफ्टवेयर विकास किट (SDK)प्रयोग गरेर कुनै अनुप्रयोगबाट पनि यही काम गर्न सक्नुहुन्छ। SDK लाई आफ्नो अनुप्रयोगको मोडेल तयार गर्ने भागका रूपमा लिनुहोस्; त्यसपछि तपाईंको च्याट कोडले प्रश्नहरूको जवाफ दिन त्यसलाई प्रयोग गर्न सक्छ।

तपाईं Python, JavaScript वा C#भाषामा मोडेलको जीवनचक्र अन्वेषण गर्नुहुनेछ। एउटा भाषा छान्नुहोस् र आफ्नो गतिमा अभ्यासहरू गर्नुहोस्। [हालको SDK सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) सम्पूर्ण API का लागि आधिकारिक सन्दर्भ हो।

## सिकाइका उद्देश्यहरू

यो प्रयोगशाला पूरा गरेपछि तपाईं निम्न कार्य गर्न सक्षम हुनुहुनेछ:

- CLI र SDK बीचको भिन्नता व्याख्या गर्नुहोस्।
- प्रबन्धक सुरु गर्नुहोस् र यसको सूचीमा मोडेलहरू फेला पार्नुहोस्।
- मोडेल डाउनलोड गर्ने, लोड गर्ने र अनलोड गर्ने बीचको भिन्नता वर्णन गर्नुहोस्।
- उपनाम, हार्डवेयर भेरियन्ट र कार्यान्वयन प्रदायकहरू व्याख्या गर्नुहोस्।
- नेटिभ इन्फरेन्स र वैकल्पिक स्थानीय वेब सेवा बीच छनोट गर्नुहोस्।

---

## पूर्वापेक्षाहरू

पूरा गर्नुहोस् [भाग १](part1-getting-started.md)। कार्यशालाका उदाहरणहरूका लागि Python 3.11–3.14, Node.js 22 वा पछिल्लो संस्करण, अथवा .NET 10 SDK प्रयोग गर्नुहोस्। Python को संस्करण दायरामा पछिल्ला अभ्यासहरूमा प्रयोग हुने Agent Framework निर्भरता पनि समेटिएको छ।

सूची अन्वेषण गर्न CLI उपयोगी छ, तर हालको SDK लाई अनुप्रयोगका अन्तिम प्रयोगकर्ताको यन्त्रमा CLI आवश्यक पर्दैन। प्रारम्भिक प्याकेज, मोडेल र सम्भवतः कार्यान्वयन प्रदायक डाउनलोड गर्न इन्टरनेट पहुँच आवश्यक हुन्छ।

> **टिप्पणी:** परियोजनाले .NET 10 लाई लक्षित गर्छ, जुन दीर्घकालीन समर्थन भएको संस्करण हो। .NET 9 को समर्थन १० नोभेम्बर २०२६ मा समाप्त भयो; हेर्नुहोस्# .NET को जीवनचक्र [।](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## अवधारणा: SDK र CLI

दुवै उपकरणले स्थानीय मोडेलहरू व्यवस्थापन गर्छन्, तर तिनका प्रयोजन फरक छन्। अन्तरक्रियात्मक रूपमा काम गर्दा CLI प्रयोग गर्नुहोस्; तपाईंको कार्यक्रमले मोडेलहरू आफैँ व्यवस्थापन गर्नुपर्ने बेला SDK प्रयोग गर्नुहोस्।

| कार्य | CLI | SDK |
|------|-----|-----|
| मोडेलहरू पत्ता लगाउने | `foundry model list` | प्रबन्धकको सूची ब्राउज गर्ने |
| मोडेल डाउनलोड गर्ने | `foundry model download <alias>` | मोडेल वस्तुबाट डाउनलोड गर्ने |
| सर्भर निरीक्षण गर्ने | `foundry server status` | वैकल्पिक वेब सेवा सुरु गर्ने र त्यसका URL पढ्ने |
| इन्फरेन्स चलाउने | CLI कमान्डहरू | इन-प्रोसेस नेटिभ इन्फरेन्स वा OpenAI-सँग मिल्ने स्थानीय एन्डपोइन्ट |

नियन्त्रण **तह** ले मोडेल तयार गर्छ: यसले मोडेल पत्ता लगाउँछ, डाउनलोड गर्छ, लोड गर्छ र अनलोड गर्छ। **डेटा** तहले इन्फरेन्स सम्हाल्छ: प्रम्प्ट पठाउने र उत्पन्न जवाफ प्राप्त गर्ने। नेटिभ इन्फरेन्सलाई HTTP सर्भर आवश्यक पर्दैन; बाह्य इन्फरेन्स SDK ले वैकल्पिक स्थानीय वेब सेवा प्रयोग गर्छ।

---

## प्रयोगशाला अभ्यासहरू

### अभ्यास १: SDK स्थापना गर्नुहोस्

विभिन्न SDK पुस्ताका कोड मिसाउनुको सट्टा कार्यशालाको परियोजना निर्भरता फाइल प्रयोग गर्नुहोस्। वास्तवमा स्थापित संस्करणहरू थाहा पाउन आफ्नो checkout का फाइलहरू जाँच गर्नुहोस्।

<details>
<summary><h3>🐍 Python</h3></summary>

रिपोजिटरीको मूल डाइरेक्टरीबाट भर्चुअल वातावरण सिर्जना गरी सक्रिय गर्नुहोस्:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS वा Linux मा यो चलाउनुहोस्:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

हालको प्याकेज `foundry-local-sdk`हो, र यसलाई यसरी आयात गरिन्छ: `foundry_local_sdk`। पुरानो `foundry_local` आयात र कन्स्ट्रक्टर बुटस्ट्र्याप पुरानो SDK का हुन्; हेर्नुहोस् [माइग्रेसन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

कार्यशालाको `package.json` संस्करण निश्चित गर्छ `foundry-local-sdk` 2.5.0। v2 JavaScript स्रोत यहाँ छ: [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); पुरानो `sdk/js` डाइरेक्टरीले पुरानो कार्यान्वयनको वर्णन गर्छ। विभिन्न प्रमुख प्याकेज संस्करणका उदाहरणहरू नमिसाउनुहोस्।

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

नयाँ परियोजनाका लागि, [हालको SDK सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ले `Microsoft.AI.Foundry.Local`प्रयोग गर्छ। यसका प्लेटफर्मअनुसारका परियोजना सेटिङहरू, रनटाइम पहिचानकर्ता र वैकल्पिक Linux GPU निर्भरताहरू महत्त्वपूर्ण छन्: उक्त सन्दर्भ र [आधिकारिक वेब-सर्भर परियोजना](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)अनुसार अघि बढ्नुहोस्, पुरानो WinML प्याकेजको संस्करण दायरा नक्कल नगर्नुहोस्। [NuGet प्याकेज पृष्ठ](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) मा प्रकाशित संस्करणहरू सूचीकृत छन्।

> **टिप्पणी:** आधिकारिक नमुना परियोजनाको कन्फिगरेसनले नै .NET 9 लाई लक्षित गरेको हुन सक्छ। नयाँ परियोजनाका रूपमा प्रयोग गर्नुअघि यसको लक्षित संस्करण जाँच गर्नुहोस् र समर्थित फ्रेमवर्कअनुसार मिलाउनुहोस्; आफ्नो प्लेटफर्ममा नतिजा प्रमाणित गर्नुहोस्।

</details>

### अभ्यास २: सूची अन्वेषण गर्नुहोस्

एउटा **सूचीले** SDK का लागि उपलब्ध मोडेलहरू देखाउँछ; यसको अर्थ हरेक मोडेल डाउनलोड गरिएको छ भन्ने होइन। आफ्नो भाषाको छोटो द्रुत सुरुआतका लागि [हालको SDK सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)हेर्नुहोस्। यसले एउटा प्रबन्धक बनाउँछ र कुनै मोडेल लोड नगरी मोडेलहरूको सूची देखाउँछ।

| भाषा | प्रारम्भिकरण र सूची |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`र त्यसपछि `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`र त्यसपछि `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`र त्यसपछि `FoundryLocalManager.Instance.GetCatalogAsync()` र `ListModelsAsync()` |

। Python singleton पहुँच हालको Python API को भाग हो। JavaScript 2.5.0 मा, `create()` बाट प्राप्त प्रबन्धक प्रयोग गर्नुहोस् र काम सकिएपछि त्यसलाई डिस्पोज गर्नुहोस्।

<details>
<summary><h3>🐍 Python</h3></summary>

यो उदाहरणलाई यस नामले `inspect_catalog.py` मा `python`सुरक्षित गर्नुहोस्, त्यसपछि त्यही डाइरेक्टरीबाट चलाउनुहोस्: `python inspect_catalog.py` बाट:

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

**अपेक्षित नतिजा:** गन्ती र बढीमा दसवटा उपनाम देखिन्छन्। यो सूची बनाउँदा कुनै मोडेल डाउनलोड हुँदैन। सूची बनाउने क्रममा त्रुटि आए पनि प्रबन्धक बन्द गरिन्छ।

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

कार्यशालाका निर्भरताहरू स्थापना गरेपछि यो पूर्ण JavaScript 2.5.0 उदाहरण चलाएर हेर्नुहोस्। यसलाई `inspect-catalog.mjs` मा `javascript`सुरक्षित गर्नुहोस्, त्यसपछि चलाउनुहोस् `node inspect-catalog.mjs`:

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

**अपेक्षित नतिजा:** उपनामहरूको सङ्ख्या, छानिएको ID, अनि उक्त उपनामका भेरियन्टहरूको ID र उपलब्ध मेटाडेटा देखिन्छ। सङ्ख्या र क्षेत्रहरू यन्त्र तथा सूचीअनुसार फरक हुन्छन्। उक्त उपनाम उपलब्ध नभए, `foundry model list`बाट अर्को उपनाम छान्नुहोस्। सूची निरीक्षण गर्दा मोडेल डाउनलोड हुँदैन। यो उदाहरण [संस्करणबद्ध JavaScript मोडेल API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) र [मेटाडेटा प्रकारहरू](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

मा [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)पछि तुरुन्तै निम्न कोड घुसाउनुहोस्: `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

चलाउनुहोस् `dotnet run chat` बाट `csharp`. **अपेक्षित नतिजा:** नमुना अघि बढेर छनोट गरिएको मोडेल डाउनलोड र लोड गर्नुअघि गन्ती र बढीमा दसवटा उपनाम देखिन्छन्। यो स्निपेट विद्यमान मेथडमा थपिने सामग्री हो, छुट्टै चल्ने कार्यक्रम होइन।

</details>

विभिन्न ट्र्याकका मेटाडेटा निरीक्षण गर्न, `foundry model info phi-3.5-mini` र `foundry model list --variants` प्रयोग गर्नुहोस्; पुरानो `FoundryModelInfo` API का क्षेत्रहरूमा निर्भर नहुनुहोस्।

### अभ्यास ३: डाउनलोड, लोड र अनलोड गर्नुहोस्

अब मोडेलको यात्रा पछ्याउनुहोस्। एउटा **क्यास** डिस्कमा रहेको भण्डारण हो; लोड गर्दा छानिएको मोडेललाई इन्फरेन्सका लागि रनटाइममा ल्याइन्छ। अनलोड गर्दा मोडेल मेमोरीबाट हट्छ, तर क्यासमा रहेको डाउनलोड मेटिँदैन।

1. बाट वा SDK सूचीबाट एउटा उपनाम छान्नुहोस्। `foundry model list` एउटा **उपनाम** जस्तै छोटो नाम हो `phi-4-mini`, `phi-3.5-mini`वा `qwen2.5-0.5b`.
2. मार्फत मोडेल वस्तु प्राप्त गर्नुहोस्: `manager.catalog.get_model(alias)` Python मा, `await manager.catalog.getModel(alias)` JavaScript मा, वा `await catalog.GetModelAsync(alias)` C मा#.
3. खोज सफल भयो कि भएन जाँच गर्नुहोस्। आवश्यक परे डाउनलोड गर्नुहोस्, त्यसपछि लोड गर्नुहोस्। प्रयोग गरेपछि अनलोड गरी स्रोतहरू सफा गर्नुहोस्।

पूर्ण च्याट उदाहरणका लागि, मिल्दो कार्यशाला नमुना पढ्नुहोस्: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)वा [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)। भाग ३ मा यसलाई चलाउने प्रक्रिया देखाइन्छ। Python र JavaScript नमुनाहरूले सफाइका लागि `finally` प्रयोग गर्छन्; C# नमुनाले सामान्य अवस्थामा अनलोड गर्छ, त्यसैले त्यसलाई रूपान्तरण गर्दा त्रुटि-सुरक्षित सफाइ थप्नुहोस्।

| चरण | Python | JavaScript | C# |
|------|--------|------------|----|
| डाउनलोड | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| लोड | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| अनलोड | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

यी चरण २ मा प्राप्त गरेको मोडेलमाथि गरिने अलग-अलग सञ्चालन हुन्, छुट्टै चल्ने कार्यक्रम होइनन्। अनलोड गरेपछि डाउनलोड गरिएको प्रति क्यासमै रहन्छ, त्यसैले पछिल्लो पटक चलाउँदा पुनः प्रयोग गर्न सकिन्छ।

पहिले CLI प्रयोग गरेर पूरा जीवनचक्र चलाएर हेर्नुहोस्; उपलब्ध नभए उपनाम बदल्नुहोस्:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**अपेक्षित नतिजा:** अनलोड गरेपछि पनि क्यास गरिएको मोडेल सूचीमा रहन्छ। पहिलो डाउनलोडमा समय लाग्न सक्छ। यी कमान्डहरूले CLI को डेमन व्यवस्थापन गर्छन्; SDK अनुप्रयोगहरूले आफ्नै इन-प्रोसेस रनटाइम व्यवस्थापन गर्छन् र तिनको कन्फिगरेसन वा क्यास स्थान फरक हुन सक्छ। डेमनमा लोड भएका मोडेलहरूको सूचीलाई SDK अनुप्रयोगमा लोड भएका मोडेलहरूको सूची ठान्नु हुँदैन। हेर्नुहोस् [CLI सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

यही जीवनचक्रलाई SDK बाट हेर्न तलको अभ्यास ५ मा रहेको पूर्ण JavaScript उदाहरण प्रयोग गर्नुहोस्। यसले सञ्चालनअघि र पछि आफ्नै प्रबन्धकमार्फत क्यास भएका र लोड भएका मोडेल जाँच्छ।

> **सुझाव:** पहिलो डाउनलोडमा केही मिनेट र पर्याप्त डिस्क ठाउँ लाग्न सक्छ। उपलब्धता, मोडेलको आकार र मिल्दो हार्डवेयर परिवर्तन हुन सक्छन्, त्यसैले निश्चित सूचीमा भर पर्नुको सट्टा हालको सूची जाँच गर्नुहोस्। [मूल परियोजना](https://github.com/microsoft/Foundry-Local) ले GPT-OSS, Qwen, DeepSeek, Mistral र Phi लगायतका मोडेल परिवारको वर्णन गर्छ; सबै मोडेल वा भेरियन्ट हरेक यन्त्रमा उपलब्ध हुँदैनन्।

### अभ्यास ४: भेरियन्ट र हार्डवेयर बुझ्नुहोस्

एउटा **भेरियन्ट** विशेष रनटाइम वा यन्त्रका लागि तयार गरिएको मोडेल हो। एउटा **कार्यान्वयन प्रदायक** (EP) ले इन्फरेन्सलाई CPU, GPU वा NPU जस्ता हार्डवेयरसँग जोड्छ। उपनामले SDK लाई उपलब्ध उपयुक्त भेरियन्ट छान्न दिन्छ; तर यसले कुनै निश्चित यन्त्र वा हरेक कन्फिगरेसनमा उत्कृष्ट कार्यसम्पादनको प्रत्याभूति गर्दैन।

चलाउनुहोस् `foundry model list --variants` र `foundry model info <alias>` उपलब्ध विकल्पहरू निरीक्षण गर्न। SDK-विशेष मेटाडेटा र छनोट विधिहरूका लागि स्थापित संस्करणको सन्दर्भ हेर्नुहोस्।

मेटाडेटाले डाउनलोड गर्नुअघि मोडेलको कार्य, आकार, इजाजतपत्र र उपलब्ध भेरियन्टहरू तुलना गर्न मद्दत गर्छ। हालको सूचीमा यी विवरण जाँच गर्नुहोस्; च्याटका लागि उपयुक्त मोडेल बोलीको लिप्यन्तरण वा उपकरण आह्वानका लागि आवश्यक रूपमा उपयुक्त नहुन सक्छ।

हालको [इन्फरेन्स एकीकरण गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) का उदाहरणहरूमा कार्यान्वयन प्रदायक दर्ता समावेश छ। हार्डवेयर समर्थन र सेटअप प्लेटफर्म तथा प्याकेज संस्करणअनुसार फरक हुन्छ। छुट्टै WinML प्याकेज छ वा कुनै निश्चित NPU प्रदायक उपलब्ध छ भनेर नमान्नुहोस्: आधिकारिक परियोजना कन्फिगरेसन र आफ्नो यन्त्रमा उपलब्ध प्रदायकहरू जाँच गर्नुहोस्।

### अभ्यास ५: नेटिभ इन्फरेन्स वा स्थानीय HTTP?

नेटिभ इन्फरेन्स अनुप्रयोग प्रक्रियाभित्र चल्छ। मोडेललाई केवल उक्त अनुप्रयोगले प्रयोग गर्ने अवस्थामा यो राम्रो सुरुआती विकल्प हो। [नेटिभ च्याट गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) मा प्रत्येक भाषाका लागि हालका पूर्ण उदाहरणहरू छन्।

स्थानीय वेब सेवाले OpenAI-सँग मिल्ने REST एन्डपोइन्ट उपलब्ध गराउँछ। OpenAI SDK वा अर्को HTTP क्लाइन्टले मोडेललाई अनुरोध गर्नुपर्ने बेला यसको प्रयोग गर्नुहोस्। तोकिएको URL पढ्नुअघि सेवा सुरु गर्नुहोस्, अनि भाग ३ मा देखाएझैँ OpenAI क्लाइन्टका लागि `/v1` थप्नुहोस्। गतिशील रूपमा तोकिएको पोर्टले कुनै निश्चित पोर्ट खाली छ भनी मान्नुपर्ने अवस्था हटाउँछ।

> **टिप्पणी:** JavaScript SDK 2.5.0 ले तलको नेटिभ उदाहरणका लागि `ChatSession` प्रयोग गर्छ। यसको पुरानो प्रत्यक्ष `ChatClient` बहिष्कृत गरिएको छ र यसको जवाफ ढाँचा फरक छ। हेर्नुहोस् [नेटिभ च्याट गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

नेटिभ स्ट्रिमिङ र SDK जीवनचक्र निरीक्षण सँगै गरेर हेर्नुहोस्। यो पूर्ण JavaScript 2.5.0 उदाहरणलाई यस नामले `native-lifecycle.mjs` मा `javascript` सुरक्षित गर्नुहोस् र चलाउनुहोस् `node native-lifecycle.mjs`:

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

**अपेक्षित नतिजा:** पाठ टुक्राटुक्रामा आउँछ। अनलोड गरेपछि यो प्रबन्धकअनुसार मोडेल लोड भएको सूचीमा देखिँदैन, तर क्यासमा रहन्छ। सूचीमा अन्य मोडेलहरू पनि देखिन सक्छन्। यो उदाहरणले वेब सेवा सुरु गर्दैन। तपाईंको यन्त्रलाई थप कार्यान्वयन प्रदायक सेटअप आवश्यक भए, [आधिकारिक एकीकरण गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **समस्या समाधान:** मोडेलको सन्दर्भ क्यासका लागि नेटिभ रूपमा उत्पन्न गर्दा धेरै मेमोरी आवश्यक पर्न सक्छ। मेमोरी बाँडफाँट असफल भएमा, धेरै मेमोरी प्रयोग गर्ने अन्य अनुप्रयोगहरू बन्द गर्नुहोस् वा सानो मोडेल प्रयोग गरेर हेर्नुहोस्, जस्तै `qwen2.5-0.5b`। उपनाम परिवर्तन गरेर यो गर्न सकिन्छ। नतिजा र मेमोरीका आवश्यकताहरू मोडेल र उपकरणअनुसार फरक हुन्छन्।

Python र C# सिक्नेहरूले पूर्ण उदाहरणहरू [नेटिभ च्याट गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)मा हेर्न सक्छन्, त्यसपछि नतिजाहरूलाई आफ्नो भाग ३ को HTTP नमुनासँग तुलना गर्न सक्छन्।

### अभ्यास ६: मोडेलका संस्करण र सूचीका अद्यावधिकहरू जाँच्नुहोस्

उपलब्ध मोडेलहरूको सूची समयसँगै परिवर्तन हुन्छ। JavaScript 2.5.0 को सूचीसम्बन्धी अभ्यासमा, प्राप्त गरेपछि निम्न कुरा थप्नुहोस् `model` चयन गरिएको भेरियन्टलाई सूचीमा हालैको मिल्दो संस्करणसँग तुलना गर्न:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**अपेक्षित नतिजा:** ID हरू मिल्न वा फरक हुन सक्छन्। यसले SDK को सूचीसम्बन्धी मेटाडेटा जाँच्छ; यसले मोडेललाई जबर्जस्ती रिफ्रेस, डाउनलोड, लोड वा अपग्रेड गर्दैन। फरक संस्करण छान्नुअघि भेरियन्ट, आकार, इजाजतपत्र र हार्डवेयर अनुकूलता जाँच्नुहोस्। यो विधि यहाँ दस्तावेजीकृत छ: [संस्करणअनुसारको सूची स्रोत](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

पुराना Python `refresh_catalog()`, `is_model_upgradeable()`र `upgrade_model()` उदाहरणहरू पुरानो API का हुन्। स्पष्ट रूपमा रिफ्रेस वा अपग्रेड गर्ने प्रयास गर्नुअघि स्थापित संस्करणको [हालको सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) र माइग्रेसन गाइड हेर्नुहोस्; प्रमाणित API नभएसम्म यस प्रयोगशालाले समकक्ष सार्वजनिक कार्यक्षमता छ भन्ने दाबी गर्दैन।

### अभ्यास ७: तर्क गर्ने मोडेल तुलना गर्नुहोस्

आफ्नो उपकरणमा उपलब्ध अर्को च्याट-मोडेल उपनाम प्रयोग गरेर हेर्नुहोस्। यदि सूचीमा `phi-4-mini-reasoning` तपाईंको हार्डवेयरका लागि उपलब्ध छ भने, उही गणितको प्रश्न प्रयोग गरेर यसलाई अर्को उपलब्ध च्याट मोडेलसँग तुलना गर्नुहोस्। Microsoft को [मोडेल कार्ड](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ले गणितीय तर्कमा यसको ध्यान केन्द्रित रहेको वर्णन गर्छ।

उदाहरणका लागि, `foundry model list`मा उपनामहरू जाँच गरेपछि, निम्न कुरा छुट्टाछुट्टै चलाउनुहोस्:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**अपेक्षित नतिजा:** उत्तरहरूलाई 391 सँग तुलना गर्नुहोस् र प्रतिक्रियाको समय तथा आउटपुटको लम्बाइ हेर्नुहोस्। मोडेलहरूले फरक वा गलत उत्तर दिन सक्छन्। तर्क गर्ने मोडेलले मोडेलविशेष मार्करहरू समावेश गर्न सक्छ; सबै मोडेलले तर्क देखाउँछन् वा एउटै ट्याग प्रयोग गर्छन् भनी नमान्नुहोस्। तर्क गर्ने उपनाम उपलब्ध नभएमा, यसको सट्टा दुई उपलब्ध च्याट मोडेल तुलना गर्नुहोस्।

मोडेल फेला नपरेमा वा लोड नभएमा, सूची फेरि देखाउनुहोस् र मिल्दो भेरियन्ट प्रयोग गरेर हेर्नुहोस्। हार्डवेयर सेटिङ परिवर्तन गर्नुअघि [CLI सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) र आफ्नो स्थापित संस्करणको SDK सन्दर्भ जाँच्नुहोस्।

---

## मुख्य सिकाइहरू

| अवधारणा | तपाईंले के सिक्नुभयो |
|---------|------------------|
| सूची र क्यास | उपलब्ध मोडेलहरूको सूची र डाउनलोड गरिएका मोडेलहरूको सूची फरक हुन्छन्। |
| जीवनचक्र | पत्ता लगाउनुहोस् → डाउनलोड गर्नुहोस् → लोड गर्नुहोस् → प्रयोग गर्नुहोस् → अनलोड गर्नुहोस्। |
| उपनामहरू | छोटा नामहरूले उपयुक्त उपलब्ध हार्डवेयर भेरियन्ट छान्न सजिलो बनाउँछन्। |
| नेटिभ र REST | प्रक्रियाभित्रको अनुमानका लागि वेब सेवा आवश्यक हुँदैन; OpenAI-सँग मिल्ने क्लाइन्टहरूले वैकल्पिक स्थानीय एन्डपोइन्ट प्रयोग गर्छन्। |
| संस्करणहरू | SDK का विभिन्न पुस्तामा फरक API हुन्छन्; आफ्नो स्थापित प्याकेजसँग मेल खाने उदाहरणहरू प्रयोग गर्नुहोस्। |

## स्रोतहरू

- [हालको SDK सन्दर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK माइग्रेसन गाइड](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [अनुमान SDK एकीकरण](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [नेटिभ च्याट पूरा गर्ने सुविधा](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## अर्का चरणहरू

अगाडि बढ्नुहोस्: [भाग ३: OpenAI सँग SDK प्रयोग गर्दै](part3-sdk-and-apis.md) स्थानीय मोडेलमा OpenAI क्लाइन्ट जडान गर्न।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->