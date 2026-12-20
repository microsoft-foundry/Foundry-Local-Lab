![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग २: Foundry Local SDK चा सखोल अभ्यास

> **उद्दिष्ट:** स्थानिक मॉडेल शोधण्यासाठी आणि व्यवस्थापित करण्यासाठी Foundry Local SDK वापरा आणि स्थानिक वेब सेवा कधी वापरावी हे समजून घ्या.

## आढावा

भाग १ मध्ये तुम्ही Foundry Local कमांड-लाइन इंटरफेस वापरला (CLI) मॉडेल्सचा शोध घेण्यासाठी. आता सॉफ्टवेअर डेव्हलपमेंट किट वापरून ॲप्लिकेशनमधूनही तेच काम करता येते (SDK). SDK ला तुमच्या ॲप्लिकेशनचा मॉडेल तयार करणारा भाग समजा; त्यानंतर तुमचा चॅट कोड प्रश्नांची उत्तरे देण्यासाठी त्याचा वापर करू शकतो.

तुम्ही Python, JavaScript किंवा C मध्ये मॉडेलचे जीवनचक्र पाहाल#. एक भाषा निवडा आणि तुमच्या गतीने सराव करा. संपूर्ण API साठी [सध्याचा SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) हा अधिकृत संदर्भ आहे.

## अध्ययनाची उद्दिष्टे

या प्रयोगशाळेच्या शेवटी तुम्ही पुढील गोष्टी करू शकाल:

- CLI आणि SDK यांतील फरक स्पष्ट करणे.
- व्यवस्थापक आरंभित करणे आणि त्याच्या कॅटलॉगमधील मॉडेल शोधणे.
- मॉडेल डाउनलोड करणे, लोड करणे आणि अनलोड करणे यांतील फरक सांगणे.
- उपनावे, हार्डवेअर प्रकार आणि एक्झिक्युशन प्रोव्हायडर समजावून सांगणे.
- नेटिव्ह इन्फरन्स आणि ऐच्छिक स्थानिक वेब सेवा यांपैकी निवड करणे.

---

## पूर्वतयारी

पूर्ण करा [भाग १](part1-getting-started.md). कार्यशाळेतील उदाहरणांसाठी Python 3.11–3.14, Node.js 22 किंवा त्यानंतरची आवृत्ती, किंवा .NET 10 SDK वापरा. पुढील सरावांमध्ये वापरल्या जाणाऱ्या Agent Framework अवलंबित्वाचाही Python ची आवृत्ती-श्रेणी विचार करते.

कॅटलॉगचा शोध घेण्यासाठी CLI उपयुक्त आहे, पण सध्याच्या SDK ला ॲप्लिकेशनच्या अंतिम-वापरकर्त्याच्या डिव्हाइसवर CLI असणे आवश्यक नाही. सुरुवातीच्या पॅकेज, मॉडेल आणि कदाचित एक्झिक्युशन-प्रोव्हायडर डाउनलोडसाठी इंटरनेट आवश्यक आहे.

> **टीप:** कार्यशाळेतील C# प्रकल्प .NET 10 लक्ष्य करतो, जी दीर्घकालीन समर्थन असलेली आवृत्ती आहे. .NET 9 चे समर्थन १० नोव्हेंबर २०२६ रोजी संपले; पाहा [.NET जीवनचक्र](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## संकल्पना: SDK आणि CLI

दोन्ही साधने स्थानिक मॉडेल्स व्यवस्थापित करतात, पण त्यांची उद्दिष्टे वेगळी आहेत. परस्परसंवादी वापरासाठी CLI वापरा; तुमच्या प्रोग्रामला स्वतः मॉडेल्स व्यवस्थापित करायचे असतील तेव्हा SDK वापरा.

| कार्य | CLI | SDK |
|------|-----|-----|
| मॉडेल्स शोधणे | `foundry model list` | व्यवस्थापकाचा कॅटलॉग पाहणे |
| मॉडेल डाउनलोड करणे | `foundry model download <alias>` | मॉडेल ऑब्जेक्टद्वारे डाउनलोड करणे |
| सर्व्हरची तपासणी करणे | `foundry server status` | ऐच्छिक वेब सेवा सुरू करणे आणि तिचे URL वाचणे |
| इन्फरन्स चालवणे | CLI कमांड्स | नेटिव्ह इन-प्रोसेस इन्फरन्स किंवा OpenAI-सुसंगत स्थानिक एंडपॉइंट |

या **नियंत्रण स्तरात** मॉडेल तयार केले जाते: ते शोधले, डाउनलोड केले, लोड केले आणि अनलोड केले जाते. **डेटा स्तर** इन्फरन्स हाताळतो: प्रॉम्प्ट पाठवणे आणि तयार झालेले उत्तर मिळवणे. नेटिव्ह इन्फरन्ससाठी HTTP सर्व्हरची गरज नसते; बाह्य इन्फरन्स SDK ऐच्छिक स्थानिक वेब सेवा वापरते.

---

## प्रयोगशाळेतील सराव

### सराव १: SDK स्थापित करा

वेगवेगळ्या SDK पिढ्यांमधील कोड एकत्र करण्याऐवजी कार्यशाळेच्या प्रकल्पाची अवलंबित्व फाइल वापरा. तुमच्या checkout मधील फाइल्स तपासून प्रत्यक्ष स्थापित केलेल्या आवृत्त्या पाहा.

<details>
<summary><h3>🐍 Python</h3></summary>

रिपॉझिटरीच्या मूळ निर्देशिकेतून व्हर्च्युअल एन्व्हायर्नमेंट तयार करा आणि सक्रिय करा:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS किंवा Linux वर हे वापरा:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

सध्याचे पॅकेज `foundry-local-sdk`या नावाने इम्पोर्ट केले जाते `foundry_local_sdk`जुने `foundry_local` इम्पोर्ट आणि कन्स्ट्रक्टरद्वारे बूटस्ट्रॅप करणे हे लेगसी SDK चा भाग आहे; पाहा [मायग्रेशन मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

कार्यशाळेतील `package.json` मध्ये आवृत्ती निश्चित केली आहे `foundry-local-sdk` 2.5.0. v2 JavaScript स्रोत येथे आहे [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); जुनी `sdk/js` डिरेक्टरी लेगसी अंमलबजावणीचे वर्णन करते. वेगवेगळ्या प्रमुख पॅकेज आवृत्त्यांतील उदाहरणे एकत्र वापरू नका.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

नवीन प्रकल्पासाठी [सध्याचा SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) यात वापरतो `Microsoft.AI.Foundry.Local`. त्याच्या प्लॅटफॉर्म-विशिष्ट प्रकल्प सेटिंग्ज, रनटाइम आयडेंटिफायर आणि ऐच्छिक Linux GPU अवलंबित्वे महत्त्वाची आहेत: त्या संदर्भाचे आणि [अधिकृत वेब-सर्व्हर प्रकल्पाचे](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)अनुसरण करा; जुन्या WinML पॅकेजची आवृत्ती-श्रेणी तशीच कॉपी करू नका. या [NuGet पॅकेज पृष्ठावर](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) प्रकाशित आवृत्त्या दिल्या आहेत.

> **टीप:** अधिकृत नमुना प्रकल्पाचे कॉन्फिगरेशन स्वतः .NET 9 लक्ष्य करू शकते. नवीन प्रकल्पासाठी वापरण्यापूर्वी त्याचे लक्ष्य तपासा आणि समर्थित फ्रेमवर्कशी जुळवून घ्या; तुमच्या प्लॅटफॉर्मवर परिणाम पडताळा.

</details>

### सराव २: कॅटलॉगचा शोध घ्या

एक **कॅटलॉग** SDK साठी उपलब्ध मॉडेल्सची यादी देतो; याचा अर्थ प्रत्येक मॉडेल डाउनलोड केलेले आहे असा नाही. तुमच्या भाषेसाठी [सध्याच्या SDK संदर्भातील](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)संक्षिप्त क्विकस्टार्टने सुरुवात करा. तो व्यवस्थापक तयार करतो आणि मॉडेल लोड न करता मॉडेल्सची यादी दाखवतो.

| भाषा | आरंभीकरण आणि कॅटलॉग |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`त्यानंतर `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`त्यानंतर `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`त्यानंतर `FoundryLocalManager.Instance.GetCatalogAsync()` आणि `ListModelsAsync()` |

Python सिंगलटनचा वापर सध्याच्या Python API चा भाग आहे. JavaScript 2.5.0 मध्ये, परत मिळालेला व्यवस्थापक वापरा `create()` आणि काम झाल्यावर तो डिस्पोज करा.

<details>
<summary><h3>🐍 Python</h3></summary>

हे उदाहरण येथे `inspect_catalog.py` मध्ये `python`या नावाने जतन करा, त्यानंतर चालवा `python inspect_catalog.py` त्या निर्देशिकेतून:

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

**अपेक्षित परिणाम:** संख्या आणि जास्तीत जास्त दहा उपनावे दिसतील. या यादीमुळे कोणतेही मॉडेल डाउनलोड होत नाही. यादी तयार करताना त्रुटी आली तरी व्यवस्थापक बंद केला जातो.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

कार्यशाळेतील अवलंबित्वे स्थापित केल्यानंतर हे संपूर्ण JavaScript 2.5.0 उदाहरण वापरून पाहा. हे येथे `inspect-catalog.mjs` मध्ये जतन करा `javascript`आणि चालवा `node inspect-catalog.mjs`:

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

**अपेक्षित परिणाम:** तुम्हाला उपनामांची संख्या, निवडलेला ID आणि त्या उपनामाच्या प्रकारांचे ID व उपलब्ध मेटाडेटा दिसेल. संख्या आणि फील्ड्स डिव्हाइस व कॅटलॉगनुसार बदलतात. ते उपनाम उपलब्ध नसल्यास, येथून एक निवडा `foundry model list`. कॅटलॉगची तपासणी केल्याने मॉडेल डाउनलोड होत नाही. हे उदाहरण [आवृत्तीनुसार असलेल्या JavaScript मॉडेल API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) आणि [मेटाडेटा प्रकारांचे](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>अनुसरण करते#</h3></summary>

मध्ये [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)खालील कोड लगेच जोडा `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

चालवा `dotnet run chat` येथून `csharp`. **अपेक्षित परिणाम:** नमुना निवडलेले मॉडेल डाउनलोड आणि लोड करण्यापूर्वी संख्या आणि जास्तीत जास्त दहा उपनावे दिसतील. हा स्निपेट सध्याच्या पद्धतीत जोडायचा आहे; तो स्वतंत्र प्रोग्राम नाही.

</details>

वेगवेगळ्या ट्रॅकमधील मेटाडेटा पाहण्यासाठी वापरा `foundry model info phi-3.5-mini` आणि `foundry model list --variants` जुन्या `FoundryModelInfo` API मधील फील्ड्सवर अवलंबून न राहता.

### सराव ३: डाउनलोड, लोड आणि अनलोड करा

आता मॉडेलचा प्रवास पाहा. एक **कॅशे** म्हणजे डिस्कवरील साठवण; लोड केल्याने निवडलेले मॉडेल इन्फरन्ससाठी रनटाइममध्ये आणले जाते. अनलोड केल्याने ते मेमरीतून मुक्त होते, पण कॅशेतील डाउनलोड हटत नाही.

1. येथून एखादे उपनाम निवडा `foundry model list` किंवा SDK कॅटलॉगमधून. एक **उपनाम** हे यासारखे छोटे नाव असते `phi-4-mini`, `phi-3.5-mini`किंवा `qwen2.5-0.5b`.
2. मॉडेल ऑब्जेक्ट मिळवा `manager.catalog.get_model(alias)` Python मध्ये, `await manager.catalog.getModel(alias)` JavaScript मध्ये, किंवा `await catalog.GetModelAsync(alias)` C मध्ये#.
3. शोध यशस्वी झाला आहे याची खात्री करा. गरज असल्यास डाउनलोड करा, त्यानंतर लोड करा. वापर झाल्यावर ते अनलोड करा आणि संसाधने साफ करा.

संपूर्ण चॅट उदाहरणासाठी, संबंधित कार्यशाळेचा नमुना वाचा: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)किंवा [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). भाग ३ मध्ये ते चालवण्याचे मार्गदर्शन आहे. Python आणि JavaScript नमुने `finally` साफसफाईसाठी वापरतात; C# नमुना सामान्य प्रक्रियेत अनलोड करतो, त्यामुळे त्यात बदल करताना त्रुटी-सुरक्षित साफसफाई जोडा.

| टप्पा | Python | JavaScript | C# |
|------|--------|------------|----|
| डाउनलोड | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| लोड | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| अनलोड | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

या स्वतंत्र प्रोग्राम्स नसून टप्पा २ मध्ये मिळवलेल्या मॉडेलवरील स्वतंत्र क्रिया आहेत. अनलोड केल्यानंतरही डाउनलोड केलेली प्रत कॅशेमध्ये राहते, त्यामुळे पुढील वेळी ती पुन्हा वापरता येते.

आधी CLI वापरून संपूर्ण जीवनचक्र आजमावा; उपलब्ध नसल्यास उपनाम बदला:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**अपेक्षित परिणाम:** अनलोड केल्यानंतरही कॅशे केलेले मॉडेल सूचीमध्ये राहते. पहिल्या डाउनलोडला वेळ लागू शकतो. या कमांड्स CLI चे डेमन व्यवस्थापित करतात; SDK ॲप्लिकेशन्स स्वतःचा इन-प्रोसेस रनटाइम व्यवस्थापित करतात आणि त्यांचे कॉन्फिगरेशन किंवा कॅशे स्थान वेगळे असू शकते. डेमनमधील लोड केलेल्या मॉडेल्सची यादी SDK ॲप्लिकेशनमधील यादीच असेल असे गृहीत धरू नका. पाहा [CLI संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

SDK मधून हेच जीवनचक्र पाहण्यासाठी खालील सराव ५ मधील संपूर्ण JavaScript उदाहरण वापरा. ते क्रियेपूर्वी आणि नंतर स्वतःच्या व्यवस्थापकाद्वारे कॅशे केलेली आणि लोड केलेली मॉडेल्स तपासते.

> **सूचना:** पहिल्या डाउनलोडला काही मिनिटे आणि डिस्कवरील बरीच जागा लागू शकते. उपलब्धता, मॉडेलचा आकार आणि सुसंगत हार्डवेअर बदलू शकतात, म्हणून ठरावीक यादीवर अवलंबून न राहता सध्याचा कॅटलॉग तपासा. हा [मूळ प्रकल्प](https://github.com/microsoft/Foundry-Local) GPT-OSS, Qwen, DeepSeek, Mistral आणि Phi यांसारख्या मॉडेल कुटुंबांचे वर्णन करतो; प्रत्येक डिव्हाइसवर प्रत्येक मॉडेल किंवा प्रकार उपलब्ध असेलच असे नाही.

### सराव ४: प्रकार आणि हार्डवेअर समजून घ्या

एक **प्रकार** म्हणजे विशिष्ट रनटाइम किंवा डिव्हाइससाठी तयार केलेले मॉडेल. एक **एक्झिक्युशन प्रोव्हायडर** (EP) इन्फरन्सला CPU, GPU किंवा NPU सारख्या हार्डवेअरशी जोडतो. उपनामामुळे SDK योग्य उपलब्ध प्रकार निवडू शकतो; परंतु त्यामुळे विशिष्ट डिव्हाइस किंवा प्रत्येक कॉन्फिगरेशनमध्ये सर्वोत्तम कामगिरीची हमी मिळत नाही.

चालवा `foundry model list --variants` आणि `foundry model info <alias>` उपलब्ध पर्याय तपासण्यासाठी. SDK-विशिष्ट मेटाडेटा आणि निवड पद्धतींसाठी स्थापित आवृत्तीचा संदर्भ पाहा.

डाउनलोड करण्यापूर्वी मॉडेलचे कार्य, आकार, परवाना आणि उपलब्ध प्रकार यांची तुलना करण्यासाठी मेटाडेटा मदत करू शकते. सध्याच्या कॅटलॉगमध्ये हे तपशील तपासा; चॅटसाठी योग्य असलेले मॉडेल भाषणाचे लिप्यंतरण किंवा टूल कॉलिंगसाठी आवश्यकच योग्य असेल असे नाही.

सध्याच्या [इन्फरन्स एकत्रीकरण मार्गदर्शकात](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) उदाहरणांमध्ये एक्झिक्युशन-प्रोव्हायडरची नोंदणी समाविष्ट आहे. हार्डवेअर समर्थन आणि सेटअप प्लॅटफॉर्म व पॅकेज आवृत्तीनुसार वेगळे असतात. स्वतंत्र WinML पॅकेज आहे किंवा विशिष्ट NPU प्रोव्हायडर उपलब्ध आहे असे गृहीत धरू नका: अधिकृत प्रकल्प कॉन्फिगरेशन आणि तुमच्या डिव्हाइसवरील उपलब्ध प्रोव्हायडर तपासा.

### सराव ५: नेटिव्ह इन्फरन्स की स्थानिक HTTP?

नेटिव्ह इन्फरन्स ॲप्लिकेशन प्रक्रियेतच चालतो. फक्त त्या ॲप्लिकेशनला मॉडेलची गरज असेल, तेव्हा सुरुवात करण्यासाठी हा उपयुक्त पर्याय आहे. हा [नेटिव्ह चॅट मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) प्रत्येक भाषेसाठी सध्याची संपूर्ण उदाहरणे देतो.

स्थानिक वेब सेवा OpenAI-सुसंगत REST एंडपॉइंट उपलब्ध करून देते. OpenAI SDK किंवा अन्य HTTP क्लायंटला मॉडेल कॉल करायचे असल्यास ती वापरा. नेमका URL वाचण्यापूर्वी सेवा सुरू करा आणि भाग ३ मध्ये दाखवल्याप्रमाणे OpenAI क्लायंटसाठी शेवटी `/v1` जोडा. आपोआप दिलेला पोर्ट वापरल्याने एखादा ठरावीक पोर्ट मोकळा असेल असे गृहीत धरण्याची गरज राहत नाही.

> **टीप:** JavaScript SDK 2.5.0 खालील नेटिव्ह उदाहरणासाठी `ChatSession` वापरते. त्याचे जुने थेट `ChatClient` बहिष्कृत केले आहे आणि त्याचा प्रतिसादाचा फॉरमॅट वेगळा आहे. पाहा [नेटिव्ह चॅट मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

नेटिव्ह स्ट्रीमिंग आणि SDK जीवनचक्राची तपासणी एकत्र करून पाहा. हे संपूर्ण JavaScript 2.5.0 उदाहरण येथे जतन करा `native-lifecycle.mjs` मध्ये `javascript` आणि चालवा `node native-lifecycle.mjs`:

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

**अपेक्षित परिणाम:** मजकूर तुकड्यांमध्ये येतो. अनलोड केल्यानंतर या व्यवस्थापकाच्या लोड केलेल्या मॉडेल्सच्या यादीत मॉडेल दिसत नाही, पण ते कॅशेमध्ये राहते. यादीत इतर मॉडेल्सही दिसू शकतात. हे उदाहरण वेब सेवा सुरू करत नाही. तुमच्या डिव्हाइसला अतिरिक्त एक्झिक्युशन-प्रोव्हायडर सेटअपची गरज असल्यास, पाहा [अधिकृत एकत्रीकरण मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **समस्यानिवारण:** मॉडेलच्या संदर्भ कॅशेसाठी नेटिव्ह जनरेशनमध्ये मोठ्या प्रमाणात मेमरीची आवश्यकता असू शकते. मेमरीचे वाटप अयशस्वी झाल्यास, मेमरीचा जास्त वापर करणारे इतर ॲप्लिकेशन्स बंद करा किंवा यासारखे लहान मॉडेल वापरून पाहा `qwen2.5-0.5b`, उपनाम बदलून. परिणाम आणि मेमरीची आवश्यकता मॉडेलनुसार आणि डिव्हाइसनुसार बदलते.

Python आणि C# शिकणारे [नेटिव्ह चॅट मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)मधील संपूर्ण उदाहरणांचे अनुसरण करू शकतात आणि नंतर त्यातील परिणामांची Part 3 मधील HTTP नमुन्याशी तुलना करू शकतात.

### सराव 6: मॉडेलच्या आवृत्त्या आणि कॅटलॉगमधील अद्यतने तपासा

उपलब्ध मॉडेलचा कॅटलॉग कालांतराने बदलतो. JavaScript 2.5.0 कॅटलॉगच्या सरावात, `model` निवडलेल्या व्हेरिएंटची कॅटलॉगमधील सर्वात अलीकडील जुळणाऱ्या आवृत्तीशी तुलना करण्यासाठी ते मिळवल्यानंतर पुढील कोड जोडा:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**अपेक्षित परिणाम:** ID जुळू शकतात किंवा वेगळे असू शकतात. यात SDK च्या कॅटलॉग मेटाडेटाची तपासणी होते; मॉडेल रिफ्रेश, डाउनलोड, लोड किंवा अपग्रेड करण्याची सक्ती होत नाही. वेगळी आवृत्ती निवडण्यापूर्वी व्हेरिएंट, आकार, परवाना आणि हार्डवेअरशी सुसंगतता तपासा. ही पद्धत येथे दस्तऐवजीकरण केलेली आहे: [आवृत्तीनुसार उपलब्ध कॅटलॉग स्रोत](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

जुने Python `refresh_catalog()`, `is_model_upgradeable()`, आणि `upgrade_model()` उदाहरणे जुन्या API शी संबंधित आहेत. स्पष्टपणे रिफ्रेश किंवा अपग्रेड करण्याचा प्रयत्न करण्यापूर्वी स्थापित आवृत्तीचा [सध्याचा संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) आणि स्थलांतर मार्गदर्शक तपासा; पडताळलेला API नसताना या प्रयोगशाळेत समतुल्य सार्वजनिक ऑपरेशन उपलब्ध असल्याचा दावा केलेला नाही.

### सराव 7: रिझनिंग मॉडेलची तुलना करा

तुमच्या डिव्हाइसवर उपलब्ध असलेले दुसरे चॅट-मॉडेल उपनाम वापरून पाहा. कॅटलॉगमध्ये `phi-4-mini-reasoning` तुमच्या हार्डवेअरसाठी उपलब्ध असल्यास, त्याची त्याच गणिताच्या प्रश्नाचा वापर करून अन्य उपलब्ध चॅट मॉडेलशी तुलना करा. Microsoft चे [मॉडेल कार्ड](https://huggingface.co/microsoft/Phi-4-mini-reasoning) गणिती तर्कशक्तीवर त्याचा भर असल्याचे वर्णन करते.

उदाहरणार्थ, `foundry model list`मधील उपनामे तपासल्यानंतर, पुढील कोड स्वतंत्रपणे चालवा:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**अपेक्षित परिणाम:** उत्तरे 391 शी तुलना करा आणि प्रतिसादाचा वेळ व आउटपुटची लांबी पाहा. मॉडेल्सची उत्तरे वेगळी किंवा चुकीची असू शकतात. रिझनिंग मॉडेलमध्ये त्या मॉडेलसाठी विशिष्ट मार्कर असू शकतात; सर्व मॉडेल्स रिझनिंग दाखवतात किंवा समान टॅग वापरतात असे गृहीत धरू नका. रिझनिंगचे उपनाम उपलब्ध नसल्यास, त्याऐवजी दोन उपलब्ध चॅट मॉडेल्सची तुलना करा.

मॉडेल सापडले नाही किंवा लोड होत नसेल, तर कॅटलॉग पुन्हा दाखवा आणि सुसंगत व्हेरिएंट वापरून पाहा. हार्डवेअर सेटिंग्ज बदलण्यापूर्वी [CLI संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) आणि स्थापित आवृत्तीसाठी SDK संदर्भ तपासा.

---

## मुख्य मुद्दे

| संकल्पना | तुम्ही काय शिकलात |
|---------|------------------|
| कॅटलॉग आणि कॅशे | उपलब्ध मॉडेल्स आणि डाउनलोड केलेली मॉडेल्स या वेगवेगळ्या याद्या आहेत. |
| जीवनचक्र | शोधा → डाउनलोड करा → लोड करा → वापरा → अनलोड करा. |
| उपनामे | लहान नावे हार्डवेअरसाठी योग्य उपलब्ध व्हेरिएंट निवडण्यास मदत करतात. |
| नेटिव्ह आणि REST | प्रक्रियेतील अनुमानासाठी वेब सेवा आवश्यक नसते; OpenAI-सुसंगत क्लायंट पर्यायी स्थानिक एंडपॉइंट वापरतात. |
| आवृत्त्या | SDK च्या वेगवेगळ्या पिढ्यांमध्ये वेगवेगळे API असतात; स्थापित पॅकेजशी जुळणारी उदाहरणे वापरा. |

## संसाधने

- [सध्याचा SDK संदर्भ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK स्थलांतर मार्गदर्शक](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Inference SDK एकत्रीकरण](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [नेटिव्ह चॅट पूर्णता](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## पुढील पायऱ्या

पुढे जा: [Part 3: OpenAI सह SDK वापरणे](part3-sdk-and-apis.md) OpenAI क्लायंटला स्थानिक मॉडेलशी जोडण्यासाठी.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->