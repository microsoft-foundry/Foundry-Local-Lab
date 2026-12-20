![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bölüm 3&#58; Foundry Local SDK&#39;sini OpenAI ile kullanma

> **Amaç:** Yerel bir modele bağlanıp akış yanıtını gözlemlemek&#46;

## Genel Bakış

2&#46; Bölümde Foundry Local SDK&#39;sinin bir modeli nasıl hazırladığını öğrendiniz&#46; Bu laboratuvarda modele yerel bir oturum veya OpenAI uyumlu bir istemci üzerinden soru soracaksınız&#46;

SDK, **kontrol düzlemini**: modeli bulma, indirme ve yükleme işlemlerini yönetir&#46; **veri düzlemi**, için bir OpenAI istemcisi isteğe bağlı yerel web hizmetine sohbet isteği gönderebilir; yerel oturum ise süreç içinde çalışır&#46; Python, JavaScript veya C&#39;yi seçin#.

![SDK Mimarisi](../../../translated_images/tr/part3-sdk-architecture.9925e51f20a277e5.webp)

## Öğrenme Hedefleri

Bu laboratuvarın sonunda şunları yapabileceksiniz&#58;

- Foundry Local SDK&#39;siyle bir model hazırlamak&#46;
- İsteğe bağlı web hizmetini ve yerel URL&#39;sini açıklamak&#46;
- Yerel oturum veya OpenAI SDK istemcisi kullanarak sohbet tamamlama isteği göndermek&#46;
- Akış ile tam yanıt alma arasındaki farkı açıklamak&#46;
- Süreç içi yerel sohbeti OpenAI uyumlu HTTP ile karşılaştırmak&#46;

---

## Ön Koşullar

Tamamlayın&#58; [1&#46; Bölüm](part1-getting-started.md) ve [2&#46; Bölüm](part2-foundry-local-sdk.md)&#46; Seçtiğiniz iz için Python 3&#46;11–3&#46;14, Node&#46;js 22 veya üzeri ya da &#46;NET 10 SDK&#39;sini yükleyin&#46; Python sürüm aralığı, atölye gereksinimlerindeki Agent Framework bağımlılığını da kapsar&#46;

C# projesi &#46;NET 10&#39;u hedefler&#46; Bkz&#46; [&#46;NET yaşam döngüsü](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

İlk paket ve model indirmeleri için internet erişimi gerekir&#46; Model kullanılabilirliği ve donanım desteği farklılık gösterir; cihazınızda kullanılabilen takma adları görmek için `foundry model list` kullanın&#46;

---

## Laboratuvar Alıştırmaları

### Alıştırma 1&#58; Ortamınızı Kurun

Seçtiğiniz örnekle birlikte gelen bağımlılık bildirim dosyasını kullanın&#46; Böylece farklı SDK nesillerini karıştırmak yerine yüklenen API ile örnek birbiriyle uyumlu olur&#46;

<details>
<summary><b>🐍 Python</b></summary>

Depo kök dizininden sanal ortam oluşturup etkinleştirin&#58;

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS veya Linux&#39;ta&#58;

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Güncel Foundry paketi `foundry-local-sdk`olarak içe aktarılır `foundry_local_sdk`; `openai` istemciyi sağlar&#46; Eski `foundry_local` içe aktarma ve `FoundryLocalManager(alias)` bootstrap API&#39;leri artık kullanılmıyor&#46; Bkz&#46; [geçiş kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Proje şunları yükler&#58; `foundry-local-sdk` ve `openai`&#46; SDK sürümünü `package.json` belirler&#58; başka bir sürümden alınan bir örneği kullanmadan önce bunu kontrol edin&#46;

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Proje Foundry Local ve OpenAI NuGet paketlerini kullanır&#46; Yeni bir proje için [güncel SDK proje yapılandırmasını](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ve platforma özgü yürütme sağlayıcısı yönergelerini kullanın&#46; `0.9.x` WinML paketine başvuran eski proje dosyaları artık kullanılmıyor; geçiş yapmadan bu ayarları güncel SDK yönergeleriyle birleştirmeyin&#46;

</details>

### Alıştırma 2&#58; Akış Sohbet Tamamlamasını Çalıştırın

İziniz için eksiksiz örneği açın ve çalıştırmadan önce şu adımları izleyin&#58;

1. **Yöneticiyi başlatın** ve kataloğundaki takma ada göre bir model alın&#46;
2. **Modeli indirip yükleyin** böylece çıkarım için hazır olur&#46;
3. **İstek yolunu seçin:** Python ve C# yerel web hizmetini ve bir OpenAI istemcisini kullanır&#46; JavaScript yerel bir `ChatSession`oluşturur, bu nedenle web hizmetini başlatmaz&#46;
4. **Sohbet tamamlama isteği gönderin** yüklenen modeli kullanarak&#46; Gelen her metin parçasını yazdırın, ardından temizleme işlemini yapın&#46;

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Okuyun [`foundry-local.py`](../../../python/foundry-local.py), ardından dosyayı `python` dizininden çalıştırın&#58;

```bash
python foundry-local.py
```

Şunları arayın&#58; `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, ve `model.download()` / `model.load()`&#46; Ardından `manager.start_web_service()`örnek, OpenAI temel URL&#39;sini `manager.urls[0]`değerinden oluşturur&#46; API anahtarı bu yerel uç nokta için bir yer tutucudur&#46;

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Okuyun [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), ardından dosyayı `javascript` dizininden çalıştırın&#58;

```bash
node foundry-local.mjs
```

Yönetici, `FoundryLocalManager.create()`işlevinin dönüş değeridir&#46; Örnek, modeli `manager.catalog`aracılığıyla alıp yükler, ardından bir `ChatSession` ve bir `Request`oluşturur&#46; `for await` döngüsü, `processStreamingRequest()`öğesinden gelen metinleri yazdırır&#46; Oturum, model ve yönetici şu konumda temizlenir&#58; `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Okuyun [`BasicChat.cs`](../../../csharp/BasicChat.cs)&#46; Depodaki yönlendirici bu örneği `csharp` dizininden çalıştırır&#58;

```bash
dotnet run chat
```

Şunları izleyin&#58; `CreateAsync`, katalog araması, indirme ve yükleme, ardından OpenAI `ChatClient` çağrısı&#46; Güncel başka bir örnek için bkz&#46; [resmî C# web sunucusu örneği](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Altın oranla ilgili bir sorunun yanıtını görmeniz gerekir&#46; Yanıtın tam ifadesi değişebilir&#46; İlk çalıştırmada modelin veya yürütme sağlayıcılarının indirilmesi zaman alabilir; bir takma ad kullanılamıyorsa katalogdan başka bir sohbet modeli seçin&#46;

> **Sorun Giderme:** OpenAI istemcisi bağlanamıyorsa URL okunmadan önce web hizmetinin başlatıldığını ve istemcinin bu URL&#39;yi `/v1`ile kullandığını kontrol edin&#46; Tahminî bir bağlantı noktası kullanmayın&#46; Güncel kurulum ve sağlayıcı kaydı için [resmî tümleştirme örneklerini](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

karşılaştırın&#46; Windows&#39;ta yönlendirilen Python çıktısı `UnicodeEncodeError`hatasına neden oluyorsa örneği çalıştırmadan önce PowerShell&#39;de `$env:PYTHONIOENCODING = "utf-8"` ayarlayın&#46; Model yanıtları, terminalin varsayılan kodlamasının dışındaki karakterleri içerebilir&#46;

### Alıştırma 3&#58; İstemlerle Denemeler Yapın

Örneğiniz çalıştıktan sonra her seferinde tek bir şeyi değiştirin ve sonuçları karşılaştırın&#58;

1. Kullanıcı sorusunu değiştirin&#46; Modelin yanıtlayabilmesi için hangi bilgilere ihtiyacı var?
2. Asistanın rolünü açıklayan bir sistem mesajı ekleyin, ardından kullanıcı sorusunu değiştirmeyin&#46;
3. Akışsız bir tamamlama deneyin&#58; istemci, yanıtı geldikçe parçalar halinde yazdırmak yerine tamamını döndürür&#46; Diliniz ve yüklü SDK&#39;niz için [tümleştirme kılavuzunu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) izleyin&#46;
4. Takma adı, kullanılabilir başka bir sohbet modeliyle değiştirin&#46; Yalnızca indirme boyutunu değil, yanıt süresini ve kalitesini de karşılaştırın&#46;

Takma ad, katalog aramasında kullanılan kısa addır; `model.id` seçilen varyantı tanımlar&#46; HTTP istemcileri isteklerinde bu kimliği kullanırken JavaScript yerel oturumu model nesnesinden oluşturulur&#46;

### Alıştırma 4&#58; Yerel Sohbeti Deneyin

Yukarıdaki Python ve C# örnekleri yerel bir HTTP uç noktası kullanır&#46; JavaScript örneği, süreç içinde çalışan ve bu uç noktanın başlatılmasını gerektirmeyen yerel sohbeti kullanır&#46; Uygulamanızın harici bir HTTP istemcisine ihtiyacı olmadığında bu yöntem kullanışlıdır&#46;

API&#39;ler SDK nesline göre farklılık gösterir&#46; JavaScript 2&#46;5&#46;0 paketi `ChatSession`özelliğini destekler; eski doğrudan `ChatClient` kullanımı kullanımdan kaldırılmıştır&#46; [yerel sohbet kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) yerel oturumları gösterir&#46; Seçtiğiniz API&#39;ye ait eksiksiz örneği ve bağımlılık sürümlerini kullanın&#46;

---

## Önemli Noktalar

| Kavram | Öğrendikleriniz |
|---------|------------------|
| Kontrol düzlemi | Foundry Local modeli hazırlar ve yönetir&#46; |
| Veri düzlemi | Çıkarım istemcisi bir istem gönderir ve yanıt alır&#46; |
| Dinamik uç nokta | Hizmet başladıktan sonra URL&#39;yi okuyun ve URL&#39;yi `/v1`. |
| ile kullanın&#46; | Akış |
| Yanıt, tek bir tam mesaj yerine parçalar halinde gelir&#46; | Uyumluluk |
| Foundry Local, OpenAI uyumlu arabirimleri destekler; özellikler ve modeller farklılık gösterebilir&#46; | Yerel sohbet |

## Süreç içi çıkarım, yerel HTTP istemcisine bir alternatiftir&#46;

- [Kaynaklar](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Güncel SDK başvurusu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [SDK geçiş kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [OpenAI uyumlu çıkarım tümleştirmesi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Yerel sohbet tamamlamaları

Sonraki Adımlar [Şuraya geçin&#58;](part4-rag-fundamentals.md) Kendi belgelerinizle yerel model yanıtlarını temellendirmeyi öğrenmek için Bölüm 4&#58; RAG Uygulaması&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->