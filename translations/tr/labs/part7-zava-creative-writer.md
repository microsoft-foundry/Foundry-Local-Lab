![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bölüm 7: Zava Yaratıcı Yazar - Bitirme Uygulaması

> **Amaç:** Zava Retail DIY için makaleler hazırlamak üzere dört uzmanlaşmış ajanın iş birliği yaptığı çok ajanlı bir uygulamayı yerel bir modelle keşfedin.

Bu, **atölyenin bitirme laboratuvarıdır** . Öğrendiklerinizi bir araya getirir: SDK entegrasyonu (Bölüm 3), yerel verilerden bilgi getirme (Bölüm 4), ajan kişilikleri (Bölüm 5), ve çok ajanlı orkestrasyon (Bölüm 6) — tümü şu dillerde kullanılabilen eksiksiz bir uygulamada **Python**, **JavaScript**, ve **C#**.

---

## Keşfedecekleriniz

| Kavram | Zava Writer'daki yeri |
|---------|----------------------------|
| Model hazırlama | Paylaşılan yapılandırma yerel bir modeli seçer, indirir ve yükler |
| RAG tarzı bilgi getirme | Ürün ajanı yerel bir katalogda arama yapar |
| Ajan uzmanlaşması | Farklı sistem istemlerine sahip 4 ajan |
| Akış çıktısı | Yazar gerçek zamanlı olarak belirteçler üretir |
| Yapılandırılmış devirler | Araştırmacı → JSON, Editör → JSON kararı |
| Geri bildirim döngüleri | Editör en fazla iki düzeltme isteyebilir |

---

## Mimari

Zava Yaratıcı Yazar, **değerlendirici odaklı geri bildirim içeren sıralı bir işlem hattı kullanır**. Üç dildeki uygulama da aynı mimariyi izler:

![Zava Yaratıcı Yazar Mimarisi](../../../translated_images/tr/part7-zava-architecture.6abd0d700b667bf6.webp)

### Dört Ajan

| Ajan | Girdi | Çıktı | Amaç |
|-------|-------|--------|---------|
| **Araştırmacı** | Konu + isteğe bağlı geri bildirim | `{"web": [{url, name, description}, ...]}` | LLM aracılığıyla arka plan araştırması yapar |
| **Ürün Arama** | Ürün bağlamı dizisi | Eşleşen ürünlerin listesi | LLM tarafından oluşturulan sorgular + yerel katalogda anahtar kelime araması |
| **Yazar** | Araştırma + ürünler + görev + geri bildirim | Akış hâlinde makale metni (şu noktadan bölünür: `---`) | Gerçek zamanlı olarak dergi kalitesinde bir makale taslağı hazırlar |
| **Editör** | Makale + yazarın öz geri bildirimi | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Kaliteyi inceler, gerekirse yeniden denemeyi başlatır |

### İşlem Hattı Akışı

1. **Araştırmacı** konuyu alır ve yapılandırılmış araştırma notları üretir (JSON)
2. **Ürün Arama** LLM tarafından oluşturulan arama terimlerini kullanarak yerel ürün kataloğunda sorgulama yapar
3. **Yazar** araştırmayı + ürünleri + görevi birleştirerek akış hâlinde bir makale oluşturur ve öz geri bildirimi bir `---` ayırıcıdan
4. **Editör** makaleyi inceler ve bir JSON kararı döndürür:
   - `"accept"` → işlem hattı tamamlanır
   - `"revise"` → geri bildirim Araştırmacı ve Yazara gönderilir (en fazla 2 yeniden deneme)

> **Önemli:** Araştırmacı, modeli kullanarak notlar oluşturur; web'de arama yapmaz veya kaynakları doğrulamaz. Bir makaleyi kullanmadan önce tüm olguları ve alıntıları kontrol edin. Editörün kararı da model tarafından oluşturulur ve kaliteyi garanti etmez.

Editör geçersiz JSON veya tanınmayan bir karar döndürürse, işlem hattı makaleyi kabul edilmiş saymak yerine hata bildirir.

---

## Önkoşullar

- Tamamlayın: [Bölüm 6: Çok Ajanlı İş Akışları](part6-multi-agent-workflows.md)
- Desteklenen bir cihaz ve şu öğe için yeterli disk alanı: `phi-3.5-mini` örneklerin gerekirse indirdiği model
- Python hizmeti için Python 3.11–3.14; JavaScript için Node.js 22 veya üzeri; ya da C için .NET 10 SDK#

---

## Alıştırmalar

### Alıştırma 1 - Zava Yaratıcı Yazar'ı Çalıştırma

Dilinizi seçin ve uygulamayı çalıştırın:

<details>
<summary><strong>🐍 Python - FastAPI Web Hizmeti</strong></summary>

Python sürümü yerel bir **web hizmeti** olarak çalışır ve REST API sunar. Bu, atölye amaçlı bir örnektir; üretim ortamı için güçlendirilmiş bir arka uç değildir.

**Kurulum (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Kurulum (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Çalıştırma:**
```bash
uvicorn main:app --reload
```

**Başka bir terminalden test edin (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Başka bir terminalden test edin (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Uç nokta `text/event-stream` tanımlar; ancak Sunucu Tarafından Gönderilen Olaylar yerine satır sonlarıyla ayrılmış JSON üretir. PowerShell yanıtı arabelleğe alabilir. Editör düzeltmeleri ve son değerlendirme kayıtlarının her biri ayrı bir JSON satırında görünür.

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript sürümü bir **CLI uygulaması**, olarak çalışır ve ajan ilerlemesini ve makaleyi doğrudan konsola yazdırır.

**Kurulum:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Çalıştırma:**
```bash
node main.mjs
```

Şunları görürsünüz:
1. Foundry Local modelinin indirilme ve yüklenme durumu
2. Durum iletileriyle sırayla çalışan her ajan
3. Konsola gerçek zamanlı olarak akıtılan makale
4. Editörün kabul/veya düzeltme kararı

</details>

<details>
<summary><strong>💜 C# - .NET Konsol Uygulaması</strong></summary>

C# sürümü bir **..NET konsol uygulaması** olarak aynı işlem hattı ve akış çıktısıyla çalışır.

**Kurulum:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Çalıştırma:**
```bash
dotnet run
```

JavaScript sürümüyle aynı çıktı düzeni: ajan durum iletileri, akış hâlinde makale ve editör kararı.

</details>

---

### Alıştırma 2 - Kod Yapısını İnceleme

Her dil uygulaması aynı mantıksal bileşenlere sahiptir. Yapıları karşılaştırın:

**Python** (`src/api/`):
| Dosya | Amaç |
|------|---------|
| `foundry_config.py` | Paylaşılan Foundry Local yöneticisi, model ve istemci |
| `orchestrator.py` | Geri bildirim döngüsüyle işlem hattı koordinasyonu |
| `main.py` | FastAPI uç noktaları (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON çıktılı LLM tabanlı araştırma |
| `agents/product/product.py` | LLM tarafından oluşturulan sorgular + anahtar kelime araması |
| `agents/writer/writer.py` | Akış hâlinde makale oluşturma |
| `agents/editor/editor.py` | JSON tabanlı kabul/veya düzeltme kararı |

**JavaScript** (`src/javascript/`):
| Dosya | Amaç |
|------|---------|
| `foundryConfig.mjs` | Paylaşılan Foundry Local yapılandırması ve indirme durumu |
| `main.mjs` | Düzenleyici + CLI giriş noktası |
| `researcher.mjs` | LLM tabanlı araştırma ajanı |
| `product.mjs` | LLM sorgu oluşturma + anahtar kelime araması |
| `writer.mjs` | Akış hâlinde makale oluşturma (async generator) |
| `editor.mjs` | JSON kabul/veya düzeltme kararı |
| `products.mjs` | Ürün kataloğu verileri |

**C#** (`src/csharp/`):
| Dosya | Amaç |
|------|---------|
| `Program.cs` | Eksiksiz işlem hattı: model yükleme, ajanlar, düzenleyici, geri bildirim döngüsü |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI paketlerini kullanan .NET 10 projesi |

> **Tasarım notu:** Python, her ajanı ayrı bir/dizine (yerleştirir; bu, büyük ekipler için uygundur). JavaScript her ajan için bir modül kullanır (; bu, orta ölçekli projeler için uygundur). C# her şeyi yerel işlevlerle tek bir dosyada tutar (; bu, kendi içinde bütünlüklü örnekler için uygundur). Üretimde ekibinizin kurallarına uyan düzeni seçin.

---

### Alıştırma 3 - Paylaşılan Yapılandırmanın İzini Sürme

İşlem hattındaki her ajan tek bir Foundry Local model istemcisini paylaşır. Bunun her dilde nasıl kurulduğunu inceleyin:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

Bu alıntı, takma adın yüklenmiş bir modele ve yerel bir HTTP istemcisine nasıl dönüştüğünü gösterir. Tüm ajanlar `client` ve `model_id`i içe aktarır; dosyanın tamamı ayrıca başarısız kurulumları yönetir ve kapanışta istemciyi, hizmeti, modeli ve yöneticiyi kapatır.

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

Bu alıntı, hizmeti başlatır ve istemciyi oluşturmadan önce bir model hazırlar. Tüm ajanlar `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs dosyasının başı</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

Ajan işlevleri aynı dosyadaki paylaşılan `chatClient` öğesini kullanır. Tam örnek ayrıca çalışma zamanı bileşenleri olan ve donanım hızlandırmasını etkinleştirebilen yürütme sağlayıcılarını keşfeder.

</details>

> **Temel kalıp:** Bir model seçin, gerekiyorsa indirin ve istek göndermeden önce yükleyin. Python örneği web hizmetini yüklemeden sonra başlatır; JavaScript ve C# örnekleri ise önce başlatır. Her biri dinamik olarak atanan hizmet URL'sini kullanır.

---

### Alıştırma 4 - Geri Bildirim Döngüsünü Anlama

Geri bildirim döngüsü, bu işlem hattını "akıllı" kılan şeydir: Editör, çalışmanın düzeltilmek üzere geri gönderilmesini sağlayabilir. Mantığın izini sürün:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**Üzerinde düşünülmesi gereken sorular:**
- Yeniden deneme sınırı neden 2 olarak belirlenmiş? Artırırsanız ne olur?
- Araştırmacı neden `researchFeedback` alırken Yazar `editorFeedback`?
- alıyor? Editör her zaman "düzelt" derse ne olur?

---

### Alıştırma 5 - Bir Ajanı Değiştirme

Bir ajanın davranışını değiştirmeyi deneyin ve bunun işlem hattını nasıl etkilediğini gözlemleyin:

| Değişiklik | Değiştirilecek öğe |
|-------------|----------------|
| **Daha katı editör** | Editörün sistem istemini, en az bir düzeltme isteyecek şekilde değiştirin |
| **Daha uzun makaleler** | Yazarın istemindeki "800-1000 kelime" ifadesini "1500-2000 kelime" olarak değiştirin |
| **Farklı ürünler** | Ürün kataloğuna ürün ekleyin veya katalogdaki ürünleri değiştirin |
| **Yeni araştırma konusu** | Varsayılan `researchContext` konuyu farklı bir konuyla değiştirin |
| **Yalnızca JSON üreten araştırmacı** | Araştırmacının 3-5 yerine 10 öğe döndürmesini sağlayın |

> **İpucu:** Üç dilin tümü aynı mimariyi uyguladığından, en rahat ettiğiniz dilde aynı değişikliği yapabilirsiniz.

---

### Alıştırma 6 - Beşinci Bir Ajan Ekleme

İşlem hattını yeni bir ajanla genişletin. Bazı fikirler:

| Ajan | İşlem hattındaki yeri | Amaç |
|-------|-------------------|---------|
| **Bilgi Doğrulayıcı** | Yazardan sonra, Editörden önce | İddiaları araştırma verilerine göre doğrula |
| **SEO İyileştirici** | Editör kabul ettikten sonra | Meta açıklaması, anahtar kelimeler ve kısa adres ekle |
| **İllüstratör** | Editör kabul ettikten sonra | Makale için görsel istemleri oluştur |
| **Çevirmen** | Editör kabul ettikten sonra | Makaleyi başka bir dile çevir |

**Adımlar:**
1. Ajanın sistem istemini yazın
2. Ajan işlevini oluşturun (kullandığınız dildeki mevcut kalıba uygun biçimde)
3. Ajanı düzenleyicide uygun noktaya ekleyin
4. Çıktı/günlüğünü yeni ajanın katkısını gösterecek şekilde güncelleyin

---

## Foundry Local ve Ajanlar Birlikte Nasıl Çalışır?

Bu uygulama, uzmanlaşmış ajanlar oluşturmak için standart sohbet çağrıları ve odaklı istemler kullanır. Orkestrasyon, bir ajan çerçevesi tarafından sağlanmaz; uygulamanın içinde yazılır:

| Katman | Bileşen | Rol |
|-------|-----------|------|
| **Çalışma zamanı** | Foundry Local | Modeli yerel olarak indirir, yönetir ve sunar |
| **İstemci** | OpenAI SDK | Yerel uç noktaya sohbet tamamlamaları gönderir |
| **Ajan** | Sistem istemi + sohbet çağrısı | Odaklı yönergeler aracılığıyla uzmanlaşmış davranış |
| **Düzenleyici** | İşlem hattı koordinatörü | Veri akışını, sıralamayı ve geri bildirim döngülerini yönetir |

Temel fikir: Aynı genel orkestrasyon yaklaşımları yerel bir uç noktayla da kullanılabilir. Model yetenekleri, çıktı kalitesi ve desteklenen API'ler bir bulut hizmetindekilerden farklı olabilir. Çerçeve tabanlı farklı bir yaklaşım için şuraya bakın: [Microsoft Agent Framework ile Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Temel Çıkarımlar

| Kavram | Öğrendikleriniz |
|---------|-----------------|
| Uygulama mimarisi | Paylaşılan yapılandırma ve ayrı ajanlarla çok ajanlı bir örneğin nasıl yapılandırılacağı |
| Model hazırlama | Bir modelin nasıl seçileceği, önbelleğe alınacağı, yükleneceği ve modele nasıl bağlanılacağı |
| Ajan uzmanlaşması | 4 ajanın her birinin odaklı yönergeleri ve belirli bir çıktı biçimi vardır |
| Akış hâlinde oluşturma | Yazar, duyarlı kullanıcı arayüzleri sağlayarak belirteçleri gerçek zamanlı olarak üretir |
| Geri bildirim döngüleri | Editörün başlattığı yeniden deneme düzeltme isteyebilir; ancak çıktının yine de incelenmesi gerekir |
| Diller arası kalıplar | Aynı mimari Python, JavaScript ve C dillerinde çalışır# |
| Yerel API | Foundry Local, yerel çıkarım için OpenAI uyumlu bir uç nokta sağlar |

---

## Sonraki Adım

Şuraya devam edin: [Bölüm 8: Değerlendirme Odaklı Geliştirme](part8-evaluation-led-development.md) altın veri kümeleri, kural tabanlı kontroller ve LLM'i hakem olarak kullanan puanlamayla ajanlarınız için sistematik bir değerlendirme çerçevesi oluşturmak üzere.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->