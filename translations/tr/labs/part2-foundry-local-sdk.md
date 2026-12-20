![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bölüm 2&#58; Foundry Local SDK&#39;ya Derinlemesine Bakış

> **Amaç:** Yerel modelleri keşfetmek ve yönetmek için Foundry Local SDK&#39;yı kullanın ve yerel web hizmetinin ne zaman kullanılacağını anlayın&#46;

## Genel Bakış

1&#46; Bölüm&#39;de Foundry Local komut satırı arayüzünü (CLI) kullanarak modelleri keşfettiniz&#46; Şimdi bir yazılım geliştirme kiti (SDK)kullanarak aynı işleri bir uygulamadan yapabilirsiniz&#46; SDK&#39;yı, modeli hazırlayan uygulama bileşeni olarak düşünün; sohbet kodunuz daha sonra soruları yanıtlamak için bu modeli kullanabilir&#46;

Python, JavaScript veya C dilinde modelin yaşam döngüsünü keşfedeceksiniz#&#46; [güncel SDK başvurusu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) API&#39;nin tamamı için yetkili kaynaktır&#46;

## Öğrenme Hedefleri

Bu laboratuvarın sonunda şunları yapabileceksiniz&#58;

- CLI ile SDK arasındaki farkı açıklamak&#46;
- Bir yönetici başlatmak ve kataloğundaki modelleri bulmak&#46;
- Bir modeli indirme, yükleme ve kaldırma arasındaki farkı açıklamak&#46;
- Takma adları, donanım varyantlarını ve yürütme sağlayıcılarını açıklamak&#46;
- Yerel çıkarım ile isteğe bağlı yerel web hizmeti arasında seçim yapmak&#46;

---

## Ön Koşullar

Tamamlayın&#58; [Bölüm 1](part1-getting-started.md)&#46; Atölye örnekleri için Python 3&#46;11–3&#46;14, Node&#46;js 22 veya üzeri ya da &#46;NET 10 SDK kullanın&#46; Python sürüm aralığı, sonraki alıştırmalarda kullanılan Agent Framework bağımlılığını da kapsar&#46;

CLI kataloğu keşfetmek için kullanışlıdır ancak güncel SDK, uygulamanın son kullanıcısının cihazında CLI bulunmasını gerektirmez&#46; İlk paket, model ve muhtemel yürütme sağlayıcısı indirmeleri için internet erişimi gerekir&#46;

> **Not:** Atölyedeki C# projesi &#46;NET 10&#39;u, uzun süreli destek sürümünü hedefler&#46; &#46;NET 9&#39;un desteği 10 Kasım 2026&#39;da sona erdi; bkz&#46; [&#46;NET yaşam döngüsü](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Kavram&#58; SDK ve CLI

Her iki araç da yerel modelleri yönetir ancak farklı ihtiyaçlara hizmet eder&#46; Etkileşimli kullanım için CLI&#39;ı, programınızın modelleri kendisinin yönetmesi gerektiğinde SDK&#39;yı kullanın&#46;

| Görev | CLI | SDK |
|------|-----|-----|
| Modelleri keşfetme | `foundry model list` | Yöneticinin kataloğuna göz atma |
| Model indirme | `foundry model download <alias>` | Model nesnesi aracılığıyla indirme |
| Sunucuyu inceleme | `foundry server status` | İsteğe bağlı web hizmetini başlatma ve URL&#39;lerini okuma |
| Çıkarım çalıştırma | CLI komutları | Yerel, süreç içi çıkarım veya OpenAI uyumlu yerel uç nokta |

Denetim **düzlemi** modeli hazırlar&#58; modeli keşfeder, indirir, yükler ve kaldırır&#46; Veri **düzlemi** çıkarımı gerçekleştirir&#58; bir istem gönderir ve oluşturulan yanıtı alır&#46; Yerel çıkarım için HTTP sunucusu gerekmez; harici bir çıkarım SDK&#39;sı isteğe bağlı yerel web hizmetini kullanır&#46;

---

## Laboratuvar Alıştırmaları

### Alıştırma 1&#58; SDK&#39;yı Yükleme

Farklı SDK nesillerine ait kodları bir araya getirmek yerine atölye projesinin bağımlılık dosyasını kullanın&#46; Gerçekte yüklenen sürümleri öğrenmek için çalışma kopyanızdaki dosyaları kontrol edin&#46;

<details>
<summary><h3>🐍 Python</h3></summary>

Depo kök dizininden bir sanal ortam oluşturup etkinleştirin&#58;

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS veya Linux&#39;ta şunu kullanın&#58;

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Güncel paketin adı `foundry-local-sdk`ve içe aktarma adı `foundry_local_sdk`&#39;dir&#46; Eski `foundry_local` içe aktarma ve oluşturucuyla önyükleme, eski SDK&#39;ya aittir; bkz&#46; [geçiş kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Atölyenin `package.json` sürümü `foundry-local-sdk` 2&#46;5&#46;0&#39;a sabitler&#46; v2 JavaScript kaynak kodu şu konumdadır&#58; [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); eski `sdk/js` dizini eski uygulamayı açıklar&#46; Farklı ana paket sürümlerine ait örnekleri bir arada kullanmayın&#46;

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Yeni bir proje için [güncel SDK başvurusu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) şunu kullanır&#58; `Microsoft.AI.Foundry.Local`&#46; Platforma özel proje ayarları, çalışma zamanı tanımlayıcısı ve isteğe bağlı Linux GPU bağımlılıkları önemlidir&#58; bu başvuruyu ve [resmî web sunucusu projesini](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)izleyin; eski bir WinML paket aralığını kopyalamayın&#46; [NuGet paket sayfası](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) yayımlanmış sürümleri listeler&#46;

> **Not:** Resmî örneğin proje yapılandırması &#46;NET 9&#39;u hedefliyor olabilir&#46; Yeni bir proje için kullanmadan önce hedef sürümünü kontrol edin ve desteklenen bir çerçeveye uyarlayın; sonucu platformunuzda doğrulayın&#46;

</details>

### Alıştırma 2&#58; Kataloğu Keşfetme

Bir **katalog** SDK&#39;nın kullanabildiği modelleri listeler; bu, her modelin indirilmiş olduğu anlamına gelmez&#46; Dilinize uygun kısa hızlı başlangıç kılavuzuyla başlayın&#58; [güncel SDK başvurusu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)&#46; Bu kılavuz bir yönetici oluşturur ve herhangi bir modeli yüklemeden modelleri listeler&#46;

| Dil | Başlatma ve katalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`ardından `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`ardından `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`ardından `FoundryLocalManager.Instance.GetCatalogAsync()` ve `ListModelsAsync()` |

Python&#39;daki tekil erişimi güncel Python API&#39;sinin bir parçasıdır&#46; JavaScript 2&#46;5&#46;0&#39;da döndürülen yöneticiyi kullanın&#58; `create()` ve işiniz bittiğinde kaynağı serbest bırakın&#46;

<details>
<summary><h3>🐍 Python</h3></summary>

Bu örneği şu adla kaydedin&#58; `inspect_catalog.py` dizinine `python`ardından o dizinden çalıştırın&#58; `python inspect_catalog.py` şu dizinden&#58;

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

**Beklenen sonuç:** Sayı ve en fazla on takma ad görüntülenir&#46; Bu listeleme sırasında hiçbir model indirilmez&#46; Listeleme başarısız olsa bile yönetici kapatılır&#46;

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Atölye bağımlılıklarını yükledikten sonra bu eksiksiz JavaScript 2&#46;5&#46;0 örneğini deneyin&#46; Şu adla kaydedin&#58; `inspect-catalog.mjs` dizinine `javascript`ardından çalıştırın&#58; `node inspect-catalog.mjs`:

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

**Beklenen sonuç:** Takma adların sayısını, seçilen kimliği ve bu takma adın varyantlarına ait kimlikleri ve kullanılabilir meta verileri görürsünüz&#46; Sayı ve alanlar cihaza ve kataloğa göre değişir&#46; Bu takma ad yoksa şu listeden birini seçin&#58; `foundry model list`&#46; Kataloğu incelemek modeli indirmez&#46; Bu örnek, [sürümlenmiş JavaScript model API&#39;sini](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) ve [meta veri türlerini](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

dosyasında, [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)hemen ardından aşağıdakini ekleyin&#58; `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Şunu çalıştırın&#58; `dotnet run chat` konumundan `csharp`. **Beklenen sonuç:** Örnek seçtiği modeli indirmeye ve yüklemeye devam etmeden önce sayı ve en fazla on takma ad görüntülenir&#46; Bu kod parçacığı bağımsız bir program değil, mevcut yönteme eklenen bir bölümdür&#46;

</details>

Farklı izlerdeki meta verileri incelemek için şunları kullanın&#58; `foundry model info phi-3.5-mini` ve `foundry model list --variants` eski `FoundryModelInfo` API&#39;sindeki alanlara güvenmeden&#46;

### Alıştırma 3&#58; İndirme, Yükleme ve Kaldırma

Şimdi modelin izlediği süreci takip edin&#46; Bir **önbellek** diskteki depolama alanıdır; yükleme, seçilen modeli çıkarım için çalışma zamanına taşır&#46; Modeli kaldırmak belleği boşaltır ancak önbelleğe alınmış indirmeyi silmez&#46;

1. Şuradan bir takma ad seçin&#58; `foundry model list` veya SDK kataloğundan&#46; Bir **takma ad** şunun gibi kısa bir addır&#58; `phi-4-mini`, `phi-3.5-mini`ya da `qwen2.5-0.5b`.
2. Şunu kullanarak model nesnesini alın&#58; `manager.catalog.get_model(alias)` Python&#39;da, `await manager.catalog.getModel(alias)` JavaScript&#39;te veya `await catalog.GetModelAsync(alias)` C#.
3. Aramanın başarılı olduğunu kontrol edin&#46; Gerekirse indirin, ardından yükleyin&#46; Kullandıktan sonra modeli kaldırın ve kaynakları temizleyin&#46;

Eksiksiz bir sohbet örneği için eşleşen atölye örneğini okuyun&#58; [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)ya da [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)&#46; Bölüm 3, örneği çalıştırma konusunda size rehberlik eder&#46; Python ve JavaScript örnekleri temizleme için `finally` kullanır; C# örneği normal akışta modeli kaldırır, bu yüzden uyarlarken hatalara karşı güvenli temizleme ekleyin&#46;

| Adım | Python | JavaScript | C# |
|------|--------|------------|----|
| İndir | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Yükle | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Kaldır | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Bunlar, 2&#46; adımda edindiğiniz model üzerinde yapılan tekil işlemlerdir; bağımsız programlar değildir&#46; İndirilen kopya, model kaldırıldıktan sonra da önbellekte kalır ve sonraki çalıştırmalarda yeniden kullanılabilir&#46;

Önce CLI ile tüm yaşam döngüsünü deneyin; kullanılabilir değilse takma adı değiştirin&#58;

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Beklenen sonuç:** Model kaldırıldıktan sonra da önbelleğe alınmış olarak listelenir&#46; İlk indirme zaman alabilir&#46; Bu komutlar CLI arka plan hizmetini yönetir; SDK uygulamaları kendi süreç içi çalışma zamanlarını yönetir ve farklı yapılandırma veya önbellek konumlarına sahip olabilir&#46; Arka plan hizmetinin yüklenmiş model listesinin SDK uygulamasının yüklenmiş modelleriyle aynı olduğunu varsaymayın&#46; Bkz&#46; [CLI başvurusu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Aynı yaşam döngüsünü SDK üzerinden görmek için aşağıdaki 5&#46; Alıştırma&#39;daki eksiksiz JavaScript örneğini kullanın&#46; İşlemden önce ve sonra kendi yöneticisi aracılığıyla önbelleğe alınmış ve yüklenmiş modelleri kontrol eder&#46;

> **İpucu:** İlk indirme birkaç dakika sürebilir ve önemli miktarda disk alanı kullanabilir&#46; Kullanılabilirlik, model boyutu ve uyumlu donanım değişebilir; bu nedenle sabit bir listeye güvenmek yerine güncel kataloğu kontrol edin&#46; [Yukarı akış projesi](https://github.com/microsoft/Foundry-Local) GPT&#45;OSS, Qwen, DeepSeek, Mistral ve Phi gibi model ailelerini açıklar; her model veya varyant her cihazda kullanılamaz&#46;

### Alıştırma 4&#58; Varyantları ve Donanımı Anlama

Bir **varyant** belirli bir çalışma zamanı veya cihaz için hazırlanmış modeldir&#46; Bir **yürütme sağlayıcısı** (&#40;EP&#41;) çıkarımı CPU, GPU veya NPU gibi donanımlara bağlar&#46; Takma ad, SDK&#39;nın uygun ve kullanılabilir bir varyant seçmesini sağlar; her yapılandırmada belirli bir cihazı veya en iyi performansı garanti etmez&#46;

Çalıştırın&#58; `foundry model list --variants` ve `foundry model info <alias>` kullanılabilir seçenekleri incelemek için&#46; SDK&#39;ya özgü meta veriler ve seçim yöntemleri için yüklediğiniz sürüme ait başvuruya bakın&#46;

Meta veriler, indirmeden önce modelin görevini, boyutunu, lisansını ve kullanılabilir varyantlarını karşılaştırmanıza yardımcı olabilir&#46; Bu ayrıntıları güncel katalogda kontrol edin; sohbete uygun bir model, konuşma dökümü veya araç çağırma için mutlaka uygun olmayabilir&#46;

Güncel [çıkarım tümleştirme kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) örneklerinde yürütme sağlayıcısı kaydı da bulunur&#46; Donanım desteği ve kurulum, platforma ve paket sürümüne göre değişir&#46; Ayrı bir WinML paketi bulunduğunu veya belirli bir NPU sağlayıcısının mevcut olduğunu varsaymayın&#58; resmî proje yapılandırmasını ve cihazınızda kullanılabilen sağlayıcıları kontrol edin&#46;

### Alıştırma 5&#58; Yerel Çıkarım mı, Yerel HTTP mi?

Yerel çıkarım uygulama sürecinde çalışır&#46; Modeli yalnızca bu uygulamanın kullanması gerektiğinde iyi bir başlangıç noktasıdır&#46; [yerel sohbet kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) her dil için güncel ve eksiksiz örnekler sunar&#46;

Yerel web hizmeti, OpenAI uyumlu bir REST uç noktası sunar&#46; Bir OpenAI SDK&#39;sı veya başka bir HTTP istemcisi modelle iletişim kuracaksa bunu kullanın&#46; Atanan URL&#39;yi okumadan önce hizmeti başlatın ve 3&#46; Bölüm&#39;de gösterildiği gibi OpenAI istemcisi için sonuna `/v1` ekleyin&#46; Dinamik olarak atanan bir bağlantı noktası, sabit bir bağlantı noktasının boş olduğunu varsayma ihtiyacını ortadan kaldırır&#46;

> **Not:** JavaScript SDK 2&#46;5&#46;0, aşağıdaki yerel örnek için `ChatSession` kullanır&#46; Eski doğrudan `ChatClient` kullanımı kullanımdan kaldırılmıştır ve farklı bir yanıt biçimine sahiptir&#46; Bkz&#46; [yerel sohbet kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Yerel akış özelliğini ve SDK yaşam döngüsü denetimini birlikte deneyin&#46; Bu eksiksiz JavaScript 2&#46;5&#46;0 örneğini şu adla kaydedin&#58; `native-lifecycle.mjs` dizinine `javascript` ve çalıştırın&#58; `node native-lifecycle.mjs`:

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

**Beklenen sonuç:** Metin parçalar hâlinde gelir&#46; Model kaldırıldıktan sonra bu yönetici tarafından yüklenmiş olarak görünmez ancak önbellekte kalır&#46; Listelerde başka modeller de görünebilir&#46; Bu örnek web hizmetini başlatmaz&#46; Cihazınız ek yürütme sağlayıcısı kurulumu gerektiriyorsa şu kaynağa bakın&#58; [resmî tümleştirme kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Sorun Giderme:** Modelin bağlam önbelleği için yerel oluşturma işlemi önemli miktarda bellek gerektirebilir. Bellek ayrılamazsa bellek yoğun kullanan diğer uygulamaları kapatın veya daha küçük bir model deneyin; örneğin `qwen2.5-0.5b`, takma adı değiştirerek. Sonuçlar ve bellek gereksinimleri modele ve cihaza göre değişir.

Python ve C# öğrencileri, [yerel sohbet kılavuzundaki](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)tam örnekleri izleyebilir, ardından sonuçları 3. Bölüm HTTP örnekleriyle karşılaştırabilir.

### Alıştırma 6: Model Sürümlerini ve Katalog Güncellemelerini Kontrol Etme

Kullanılabilir model kataloğu zaman içinde değişir. JavaScript 2.5.0 katalog alıştırmasında, `model` seçilen varyantı katalogdaki en güncel eşleşen sürümle karşılaştırmak için aşağıdakini ekleyin:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Beklenen sonuç:** Kimlikler eşleşebilir veya farklı olabilir. Bu işlem SDK'nın katalog meta verilerini kontrol eder; yenileme, indirme, yükleme veya model yükseltmesini zorlamaz. Farklı bir sürüm seçmeden önce varyantı, boyutu, lisansı ve donanım uyumluluğunu inceleyin. Yöntem şu kaynakta belgelenmiştir: [sürümlenmiş katalog kaynağı](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Eski Python `refresh_catalog()`, `is_model_upgradeable()`, ve `upgrade_model()` örnekleri eski bir API'ye aittir. Açık bir yenileme veya yükseltme denemeden önce yüklü sürümünüzün [güncel başvuru kaynağını](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ve geçiş kılavuzunu inceleyin; bu laboratuvar, doğrulanmış bir API olmadan eşdeğer bir herkese açık işlem bulunduğunu iddia etmez.

### Alıştırma 7: Akıl Yürütme Modelini Karşılaştırma

Cihazınızda bulunan ikinci bir sohbet modeli takma adını deneyin. Katalogda `phi-4-mini-reasoning` donanımınız için varsa, aynı matematik sorusunu kullanarak bunu kullanılabilir başka bir sohbet modeliyle karşılaştırın. Microsoft'un [model kartı](https://huggingface.co/microsoft/Phi-4-mini-reasoning) matematiksel akıl yürütmeye odaklandığını açıklar.

Örneğin, `foundry model list`içindeki takma adları kontrol ettikten sonra aşağıdakileri ayrı ayrı çalıştırın:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Beklenen sonuç:** Yanıtları 391 ile karşılaştırın ve yanıt süresini ve çıktı uzunluğunu gözlemleyin. Modeller farklı veya yanlış yanıtlar verebilir. Bir akıl yürütme modeli kendine özgü işaretleyiciler içerebilir; tüm modellerin akıl yürütme sürecini gösterdiğini veya aynı etiketleri kullandığını varsaymayın. Akıl yürütme takma adı kullanılamıyorsa bunun yerine kullanılabilir iki sohbet modelini karşılaştırın.

Bir model bulunamazsa veya yüklenmezse kataloğu yeniden listeleyip uyumlu bir varyant deneyin. Donanım ayarlarını değiştirmeden önce [CLI başvuru kaynağını](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ve yüklü sürümünüzün SDK başvuru kaynağını kontrol edin.

---

## Temel Çıkarımlar

| Kavram | Öğrendikleriniz |
|---------|------------------|
| Katalog ve önbellek | Kullanılabilir modeller ile indirilmiş modeller farklı listelerdir. |
| Yaşam döngüsü | Keşfet → indir → yükle → kullan → bellekten kaldır. |
| Takma adlar | Kısa adlar, uygun ve kullanılabilir bir donanım varyantı seçmeye yardımcı olur. |
| Yerel ve REST | Süreç içi çıkarım bir web hizmeti gerektirmez; OpenAI uyumlu istemciler isteğe bağlı yerel uç noktayı kullanır. |
| Sürümler | SDK nesillerinin API'leri farklıdır; yüklü paketinizle eşleşen örnekleri kullanın. |

## Kaynaklar

- [Güncel SDK başvuru kaynağı](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK geçiş kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Çıkarım SDK'sı entegrasyonu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Yerel sohbet tamamlama işlemleri](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Sonraki Adımlar

Şuraya devam edin: [3. Bölüm: OpenAI ile SDK'yı Kullanma](part3-sdk-and-apis.md) bir OpenAI istemcisini yerel modele bağlamak için.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->