![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bölüm 12: Zava Creative Writer için Web Kullanıcı Arayüzü Oluşturma

> **Amaç:** Zava Creative Writer'a tarayıcı tabanlı bir ön uç ekleyerek çok aracılı işlem hattının gerçek zamanlı çalışmasını izleyin; canlı aracı durum rozetleri ve akış hâlinde gelen makale metni tek bir yerel web sunucusundan sunulsun.

Bölüm [7'de](part7-zava-creative-writer.md) Zava Creative Writer'ı bir **CLI uygulaması** (JavaScript, C#) ve bir **başsız API** (Python)olarak incelediniz. Bu laboratuvarda, kullanıcıların işlem hattıyla terminal yerine tarayıcı üzerinden etkileşim kurabilmesi için her arka uca ortak bir **yalın HTML/CSS/JavaScript** ön ucu bağlayacaksınız.

---

## Öğrenecekleriniz

| Amaç | Açıklama |
|-----------|-------------|
| Bir arka uçtan statik dosyalar sunma | API yolunun yanına bir HTML/CSS/JS dizini bağlama |
| Tarayıcıda akış hâlindeki NDJSON'u tüketme | Satırla ayrılmış JSON'u okumak için `ReadableStream` Fetch API'yi kullanma |
| Akış mesajları | Arka uçların ilerleme mesajlarını ve bilinen farklılıklarını karşılaştırma |
| Aşamalı kullanıcı arayüzü güncellemeleri | Aracı durum rozetlerini güncelleme ve makale metnini belirteç belirteç akıtma |
| Bir CLI uygulamasına HTTP katmanı ekleme | Mevcut düzenleyici mantığını Express tarzı bir sunucuya sarma (JS) veya ASP.NET Core minimal API (C#) |

---

## Mimari

Kullanıcı arayüzü, tüm (`index.html`, `style.css`, `app.js`) üç arka ucun paylaştığı tek bir statik dosya kümesidir. Her arka uç aynı iki yolu sunar:

![Zava kullanıcı arayüzü mimarisi — üç arka ucun paylaştığı ön uç](../../../images/part12-architecture.svg)

| Yol | Yöntem | Amaç |
|-------|--------|---------|
| `/` | GET | Statik kullanıcı arayüzünü sunar |
| `/api/article` | POST | Çok aracılı işlem hattını çalıştırır ve ilerleme mesajlarını akıtır |

Ön uç bir JSON gövdesi gönderir ve yanıtı satırla ayrılmış JSON (NDJSON)olarak okur. Nesne satırlarını bir `type` alanıyla işler, böylece doğru paneli günceller ve diğer JSON satırlarını yok sayar:

İstek gövdesi `research`, `products`ve `assignment` dize alanlarını içerir. Arka uçlar yanıtın medya türünü `text/event-stream`olarak ayarlasa da Sunucu Tarafından Gönderilen Olaylar çerçevelemesini kullanmazlar (`data:` satırlarını ve boş satır sınırlayıcılarını).

Python arka ucu her ilerleme mesajını ve son değerlendirme dizisini kendi JSON satırında gönderir. Üç arka ucun aynı şekilde davrandığı doğrulanmamıştır.

| Mesaj türü | Anlamı |
|-------------|---------|
| `message` | Durum güncellemesi (ör. "Araştırmacı aracının görevi başlatılıyor...") |
| `researcher` | Araştırma sonuçları hazır |
| `marketing` | Ürün arama sonuçları hazır |
| `writer` | Yazar başladı veya tamamlandı (şunu içerir `{ start: true }` veya `{ complete: true }`) |
| `partial` | Yazar'dan akıtılan tek bir belirteç (şunu içerir `{ text: "..." }`) |
| `editor` | Editör kararı hazır |
| `error` | Bir şeyler ters gitti |

![Tarayıcıda mesaj türü yönlendirme](../../../images/part12-message-types.svg)

![Akış sırası — Tarayıcı ile Arka Uç arasındaki iletişim](../../../images/part12-streaming-sequence.svg)

---

## Ön koşullar

- Tamamlayın [Bölüm 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Desteklenen bir Foundry Local platformu: Windows 11, sürüm 24H2 (derleme 26100) veya üzeri ya da macOS/desteklenen bir mimaride Linux. Platform ayrıntıları için [Foundry Local SDK başvuru belgesine](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) bakın.
- Çalıştırmayı planladığınız arka ucun çalışma zamanı: **Python 3.11–3.14**, **Node.js 22 veya üzeri**, ya da **..NET 10 SDK**.
- İnternet erişimi ve ilk çalıştırma için yeterli disk alanı. Her arka uç, `phi-3.5-mini` henüz önbelleğe alınmamışsa modeli indirmek için SDK'yı kullanır; Foundry Local CLI'yi yüklemek veya modeli önceden indirmek gerekmez.
- Modern bir web tarayıcısı (Chrome, Edge, Firefox veya Safari)

---

## Paylaşılan Kullanıcı Arayüzü

Herhangi bir arka uç koduna dokunmadan önce, üç dil yolunun da kullanacağı ön ucu incelemek için biraz zaman ayırın. Dosyalar şurada bulunur: `zava-creative-writer-local/ui/`:

| Dosya | Amaç |
|------|---------|
| `index.html` | Sayfa düzeni: giriş formu, aracı durum rozetleri, makale çıktı alanı, daraltılabilir ayrıntı panelleri |
| `style.css` | Durum rozeti renk durumlarıyla asgari düzeyde biçimlendirme (bekliyor, çalışıyor, tamamlandı, hata) |
| `app.js` | Fetch çağrısı, `ReadableStream` satır okuyucu ve DOM güncelleme mantığı |

> **İpucu:** Düzeni önizlemek için `index.html` dosyasını doğrudan tarayıcınızda açın. Henüz bir arka uç olmadığı için hiçbir şey çalışmayacak, ancak yapıyı görebilirsiniz.

### Akış Okuyucu Nasıl Çalışır

Şu dosyadaki aşağıdaki alıntı `app.js` yanıt gövdesini parça parça okur ve satır sonlarında böler:

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

Ayrıştırılan her mesaj `handleMessage()`öğesine gönderilir; bu öğe, ilgili DOM öğesini `msg.type`temelinde günceller. Kalan arabellek akış sona erdikten sonra nasıl işleniyor görmek için `app.js` dosyasındaki işlevin tamamını okuyun.

---

## Alıştırmalar

### Alıştırma 1: Python Arka Ucunu Kullanıcı Arayüzüyle Çalıştırma

Python (FastAPI) sürümünde zaten akış API uç noktası bulunur. Tek değişiklik, `ui/` klasörünü statik dosyalar olarak bağlamaktır.

**1.1** Python API dizinine gidin ve bağımlılıkları yükleyin:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Sunucuyu başlatın:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Tarayıcınızda `http://localhost:8000`adresini açın. Üç metin alanı ve "Makale Oluştur" düğmesi bulunan Zava Creative Writer kullanıcı arayüzünü görmelisiniz.

**1.4** Varsayılan değerleri kullanarak **Makale Oluştur'a** tıklayın. Çıktı panelinde aracı durum değişikliklerini ve makale metnini izleyin. Editör düzeltme isterse yazar ve editör yeniden çalışır.

Editör geçersiz JSON veya tanınmayan bir karar döndürürse arka uç, makalenin onaylandığını varsaymak yerine bir hata gönderir.

> **Sorun giderme:** Sayfada kullanıcı arayüzü yerine bir JSON yanıtı görünüyorsa statik dosyaları bağlayan güncellenmiş `main.py` dosyasını çalıştırdığınızdan emin olun. Bu `/api/article` uç noktası özgün yolunda çalışmaya devam eder; statik dosya bağlaması diğer tüm yollarda kullanıcı arayüzünü sunar.

**Nasıl çalışır:** Güncellenmiş `main.py` dosyasının en altına tek bir satır ekler:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Bu, `zava-creative-writer-local/ui/` konumundaki her dosyayı statik varlık olarak sunar; varsayılan belge `index.html` olur. POST `/api/article` yolu statik bağlamadan önce kaydedildiğinden önceliklidir.

---

### Alıştırma 2: JavaScript Sürümüne Web Sunucusu Ekleme

JavaScript sürümü şu anda bir CLI uygulamasıdır (`main.mjs`). Yeni bir dosya olan `server.mjs`, aynı aracı modüllerini bir HTTP sunucusunun arkasına sarar ve paylaşılan kullanıcı arayüzünü sunar.

**2.1** JavaScript dizinine gidin ve bağımlılıkları yükleyin:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Web sunucusunu başlatın:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Şunu görmelisiniz:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Tarayıcınızda `http://localhost:3000` adresini açın ve **Makale Oluştur'a tıklayın**. JavaScript arka ucu aynı kullanıcı arayüzünü sunar; durum mesajlarını Python arka ucuyla karşılaştırın.

**Kodu inceleyin:** dosyasını açın `server.mjs` ve temel kalıplara dikkat edin:

- **Statik dosya sunumu** Node.js'in yerleşik `http`, `fs`ve `path` modüllerini kullanır; harici bir çerçeve gerekmez.
- **Yol geçişi koruması** istenen yolu normalleştirir ve yolun `ui/` dizininin içinde kaldığını doğrular.
- **NDJSON akışı** her nesneyi serileştiren, iç satır sonlarını kaldıran ve sonuna yeni satır ekleyen bir `sendLine()` yardımcısı kullanır.
- **Aracı düzenleme** mevcut `researcher.mjs`, `product.mjs`, `writer.mjs`, ve `editor.mjs` modüllerini değiştirmeden yeniden kullanır.

<details>
<summary>server.mjs dosyasından önemli bir alıntı</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### Alıştırma 3: C# Sürümüne Minimal API Ekleme

C# sürümü şu anda bir konsol uygulamasıdır. Yeni bir proje olan `csharp-web`, aynı işlem hattını bir web hizmeti olarak sunmak için ASP.NET Core minimal API'lerini kullanır.

**3.1** C# web projesi dizinine gidin ve paketleri geri yükleyin:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Web sunucusunu çalıştırın:

```bash
dotnet run
```

```powershell
dotnet run
```

Şunu görmelisiniz:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Tarayıcınızda `http://localhost:5000` adresini açın ve **Makale Oluştur'a tıklayın**.

**Kodu inceleyin:** dosyasını açın `Program.cs` dizininin içindeki `csharp-web` ve şunlara dikkat edin:

- Proje dosyası `Microsoft.NET.Sdk.Web` yerine `Microsoft.NET.Sdk`kullanır; bu ASP.NET Core desteği ekler.
- Statik dosyalar `UseDefaultFiles` aracılığıyla sunulur ve `UseStaticFiles` paylaşılan `ui/` dizinine yönlendirilir.
- uç noktası NDJSON satırlarını doğrudan `/api/article` konumuna yazar `HttpContext.Response` ve gerçek zamanlı akış için her satırdan sonra temizleme yapar.
- Tüm aracı mantığı (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) konsol sürümüyle aynıdır.

<details>
<summary>csharp-web dosyasından önemli bir alıntı/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### Alıştırma 4: Aracı Durum Rozetlerini İnceleme

Kullanıcı arayüzünü incelediğinize göre, ön ucun durum rozetlerini nasıl güncellediğine bakın. Gerçek ilerleme arka uca, modele ve akışın başarıyla tamamlanmasına bağlıdır.

**4.1** Düzenleyicinizde `zava-creative-writer-local/ui/app.js` dosyasını açın.

**4.2** işlevini `handleMessage()` bulun. Mesaj türlerini DOM güncellemelerine nasıl eşlediğine dikkat edin:

| Mesaj türü | Kullanıcı arayüzü eylemi |
|-------------|-----------|
| `message` "researcher" içeren | Araştırmacı rozetini "Çalışıyor" olarak ayarlar |
| `researcher` | Araştırmacı rozetini "Tamamlandı" olarak ayarlar ve Araştırma Sonuçları panelini doldurur |
| `marketing` | Ürün Arama rozetini "Tamamlandı" olarak ayarlar ve Ürün Eşleşmeleri panelini doldurur |
| `writer` ile `data.start` | Yazar rozetini "Çalışıyor" olarak ayarlar ve makale çıktısını temizler |
| `partial` | Belirteç metnini makale çıktısına ekler |
| `writer` ile `data.complete` | Yazar rozetini "Tamamlandı" olarak ayarlar |
| `editor` | Editör rozetini "Tamamlandı" olarak ayarlar ve Editör Geri Bildirimi panelini doldurur |

**4.3** Her aracının ürettiği ham JSON'u incelemek için makalenin altındaki daraltılabilir "Araştırma Sonuçları", "Ürün Eşleşmeleri" ve "Editör Geri Bildirimi" panellerini açın.

---

### Alıştırma 5: Kullanıcı Arayüzünü Özelleştirme (İleri seviye)

Bu geliştirmelerden birini veya birkaçını deneyin:

**5.1 Sözcük sayısı ekleme.** Yazar işi bitirdikten sonra makale sözcük sayısını çıktı panelinin altında gösterin. Bunu `handleMessage` içinde `type === "writer"` ve `data.complete` doğru olduğunda hesaplayabilirsiniz:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Yeniden deneme göstergesi ekleme.** Editör düzeltme istediğinde işlem hattı yeniden çalışır. Durum panelinde "Düzeltme 1" veya "Düzeltme 2" başlığı gösterin. "Düzeltme" içeren bir `message` türünü dinleyin ve yeni bir DOM öğesini güncelleyin.

**5.3 Koyu mod.** Bir geçiş düğmesi ve `.dark` sınıfını `<body>`öğesine ekleyin. Arka planı, metni ve panel renklerini `style.css` dosyasında bir `body.dark` seçicisiyle değiştirin.

---

## Özet

| Yaptıklarınız | Nasıl |
|-------------|-----|
| Kullanıcı arayüzünü Python arka ucundan sundunuz | FastAPI'de `ui/` klasörünü `StaticFiles` ile bağladınız |
| JavaScript sürümüne bir HTTP sunucusu eklediniz | Yerleşik Node.js `server.mjs` modülünü kullanarak `http` oluşturdunuz |
| C# varyantına web API eklendi | Yeni bir `csharp-web` ASP.NET Core minimal API'leriyle proje |
| Tarayıcıda akış hâlindeki NDJSON tüketildi | Kullanıldı `fetch()` ile `ReadableStream` ve satır satır JSON ayrıştırma |
| Kullanıcı arayüzü gerçek zamanlı olarak güncellendi | İleti türleri DOM güncellemelerine eşlendi (rozetler, metin ve daraltılabilir paneller) |

---

## Önemli Çıkarımlar

1. Bir **paylaşılan statik ön uç** aynı akış protokolünü kullanan her türlü arka uçla çalışabilir; bu da OpenAI uyumlu API modelinin değerini pekiştirir.
2. **Satır sonuyla ayrılmış JSON (NDJSON)** tarayıcıda doğal olarak çalışan basit bir akış biçimidir `ReadableStream` API'si.
3. Python **varyantı** en az değişiklik gerektirdi; çünkü zaten bir FastAPI uç noktası vardı. JavaScript ve C# varyantları ince bir HTTP sarmalayıcısına ihtiyaç duydu.
4. Arayüzü **yalın HTML/CSS/JS** olarak tutmak, derleme araçlarına, çerçeve bağımlılıklarına ve atölye katılımcıları için ek karmaşıklığa duyulan ihtiyacı ortadan kaldırır.
5. Aynı aracı modülleri (Araştırmacı, Ürün, Yazar, Editör) değiştirilmeden yeniden kullanılır; yalnızca aktarım katmanı değişir.

---

## Ek Okumalar

| Kaynak | Bağlantı |
|----------|------|
| MDN: Readable Streams'i Kullanma | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI Statik Dosyalar | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core Statik Dosyalar | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON Spesifikasyonu | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Şuradan devam edin: [Bölüm 13: Atölye Tamamlandı](part13-workshop-complete.md) bu atölye boyunca oluşturduğunuz her şeyin özetini görmek için.

---

[← Bölüm 11: Araç Çağırma](part11-tool-calling.md) | [Bölüm 13: Atölye Tamamlandı →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->