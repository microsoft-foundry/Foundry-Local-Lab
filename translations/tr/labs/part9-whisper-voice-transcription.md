![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bölüm 9: Whisper ve Foundry Local ile Ses Deşifresi

> **Amaç:** Bir ses kaydını metne dönüştürmek için yerel bir Whisper modeli kullanın, ardından deşifreyi söylenenlerle karşılaştırın.

## Genel Bakış

Önceki laboratuvar çalışmalarında bir sohbet modeline metin gönderdiniz. Burada bunun yerine bir konuşmadan metne model kullanacaksınız: Bu model bir kaydı alır ve tanıdığı sözcükleri döndürür.

Python, JavaScript ve C# örnekleri `whisper-medium` Foundry Local üzerinden yüklenir ve cihazınızdaki dosyaların deşifresini yapar. İlk çalıştırmada SDK bağımlılıklarını ve modeli indirmek için internet bağlantısı gerekebilir.

---

## Öğrenme Hedefleri

Bu laboratuvar çalışmasının sonunda şunları yapabileceksiniz:

- Sohbet üretimi ile konuşmadan metne dönüştürme arasındaki farkı açıklamak.
- Bir ses modelini hazırlamak ve seçtiğiniz dilde bir deşifre örneği çalıştırmak.
- Bir deşifreyi kaynak kayıtla karşılaştırmak ve tanıma hatalarını belirlemek.
- Örneklerde kullanılan uzun ses kayıtlarına yönelik farklı yaklaşımları açıklamak.

---

## Ön Koşullar

Şunları tamamlayın: [Bölüm 2: Foundry Local SDK'ya Derinlemesine Bakış](part2-foundry-local-sdk.md) ve [Bölüm 3: SDK'lar ve API'ler](part3-sdk-and-apis.md). Bir dil izleme yolu seçin ve cihazınızda model için yeterli disk alanı olduğundan emin olun.

| İzleme yolu | Çalışma zamanı | Örnek |
|-------|---------|--------|
| Python | Atölye çalışması gereksinimleri için Python 3.11–3.14 | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 veya üzeri | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Not:** Modelin kullanılabilirliği, indirme boyutu ve uyumlu donanım değişiklik gösterebilir. Örnekler `whisper-medium` diğer adını ister; SDK kullanılabilir bir varyant seçer. C# örneği ayrıca yürütme sağlayıcılarını bulur ve gerekirse kaydeder.

---

## Deşifre Nasıl Çalışır?

Modeli not alan bir dinleyici gibi düşünebilirsiniz. Bir kayıt konuşma modeline girer ve model bir metin dökümü oluşturur. Sohbet örneklerinden farklı olarak bu görev, konuşma modeli için bir kullanıcı iletisiyle başlamaz.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Örnekler dosya yolundan bir ses öğesi oluşturur ve bunu yerel bir `AudioSession`öğesine gönderir. Üçü de İngilizce deşifre ister. C# akış hâlindeki konuşma parçalarını dahili olarak işler, ardından her dosya veya parça için tamamlanmış deşifreyi yazdırır.

| Adım | Python örneği | JavaScript örneği | C# örneği |
|------|---------------|-------------------|-----------|
| Model seçme | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Hazırlama | `model.download()` ve `model.load()` | `model.download()` ve `model.load()` | `model.DownloadAsync()` ve `model.LoadAsync()` |
| Deşifre etme | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Metni okuma | `transcription_text(response)` yanıt öğelerinden metin çıkarır | öğesini bulur `speechResult` ve okur `result.text` | Örnek, `SpeechSegmentItem.Text` değerlerini birleştirir |

> **Not:** [Microsoft Learn ses kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) yerel ses oturumlarını ve ses öğelerini gösterir. Python örneği ayrıca `MessageItem` yanıtlarının içindeki metni de işler.

---

## Alıştırma 1 - Sesi Hazırlama

Kendi kısa WAV kaydınızı kullanabilir veya atölye çalışmasının altı Zava kaydını oluşturabilirsiniz. Oluşturucu, `pyttsx3` ve yüklenmiş bir sistem metinden konuşmaya sesini kullanır; Windows için belgelenen kurulumda SAPI5 kullanılır. Oluşturulan ses ve ses özellikleri makineye bağlıdır.

Depo kök dizininden bir Python ortamı oluşturun ve dosyaları üretin. Uygun bir WAV dosyanız varsa bu adımı atlayabilirsiniz.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Sorun giderme:** Çalışan bir sistem konuşma altyapısı ve ses gerekir. Oluşturma başarısız olursa kendi kısa PCM WAV dosyanızı kullanın. Oluşturucu mevcut ve boş olmayan örnek dosyaları atlar.

Dosyalar şu konuma yazılır: `samples/audio/`:

| Dosya | Senaryo |
|------|----------|
| `zava-customer-inquiry.wav` | Akülü matkap hakkında bir soru |
| `zava-product-review.wav` | İç cephe boyası hakkında bir değerlendirme |
| `zava-support-call.wav` | Takım sandığı hakkında bir destek talebi |
| `zava-project-planning.wav` | Bir ahşap döşeme projesinin planlanması |
| `zava-workshop-setup.wav` | Bir atölyenin tanımlanması |
| `zava-full-project-walkthrough.wav` | Daha uzun bir tadilat turu |

Beklenen sözcükler `samples/audio/generate_samples.py`içindedir. Modelin ne duyduğunu kontrol edebilmek için bu sözcükleri elinizin altında bulundurun.

### WAV dosyanızı anlayın

WAV dosyası, ses için bir kapsayıcıdır. **PCM** içindeki sıkıştırılmamış sesi depolamanın bir yoludur. **Örnekleme hızı** saniyedeki ses ölçümü sayısıdır: 16 kHz, saniyede 16.000 ölçüm anlamına gelir. **Mono** tek bir ses kanalı olduğu anlamına gelir.

Başlangıç kaydı olarak kısa, net konuşulmuş, 16 kHz, mono, 16 bit PCM WAV deneyin. Bu, pratik bir test girdisidir; uyumluluk veya doğruluk garantisi değildir. Örnekler girdinizi açıkça yeniden örneklemez. Python, PCM WAV dosyalarını standart `wave` modülüyle okur. JavaScript ve C# ek parçalar bulunsa bile biçim ve ses verilerini bulmak için WAV dosyasının RIFF parçalarını okur.

Bir PCM WAV dosyasının özelliklerini Python'ın standart `wave` modülünü kullanarak inceleyebilirsiniz. Depo kök dizininden, gerekirse örnek yolu kendi dosyanızla değiştirin:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Aynı komut PowerShell'de de çalışır; Python dizesindeki eğik çizgileri olduğu gibi bırakın. 16 bitlik bir örneğin genişliği iki bayttır. Bu denetim temel özellikleri bildirir; modelin sesi kabul edeceğini veya doğru biçimde deşifre edeceğini garanti etmez. Eğer `wave` kaydı açamazsa, uyumlu bir PCM WAV olarak dışa aktarın ve yeniden deneyin.

---

## Alıştırma 2 - Bir Örneği Çalıştırma

Her örnek tek bir dosya yolu kabul eder. Yol verilmezse `zava-*.wav` konumundaki tüm `samples/audio/`dosyaları aranır. Daha uzun bir kaydı denemeden önce sonucu kontrol edebilmek için kısa bir kayıtla başlayın.

### Python

Seçtiğiniz Python ortamına gereksinimleri yükleyin ve ardından örneği depo kök dizininden çalıştırın:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

PowerShell'de eşdeğer yollar ters eğik çizgi kullanır:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Program modeli önbelleğe alınmamışsa indirir, yükler, tanınan metni yazdırır ve ses oturumunu kapatır. 30 saniyeden uzun dosyalar için geçici PCM WAV parçaları oluşturur ve deşifrelerini birleştirir. Parça bağlamı sona erdiğinde geçici dizini temizler; modeli kaldırır ve yöneticiyi bir `finally` bloğunda kapatır.

### JavaScript

Bağımlılıkları JavaScript dizininden yükleyin ve ardından örneği depo kök dizininden çalıştırın:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

PowerShell'de aynı komutları kullanın; son komutta `javascript\foundry-local-whisper.mjs` ve `samples\audio\zava-customer-inquiry.wav` kullanın.

Örnek bir `AudioSession`oluşturur, istek dilini `"en"`olarak ayarlar ve `speechResult` öğesinin metnini yazdırır. Oturumu ve yöneticiyi elden çıkarır, modeli de `finally`içinde kaldırır; bir web hizmeti başlatmaz.

### C#

Mevcut projeyi depo kök dizininden çalıştırın. `whisper` projenin komut yönlendiricisinde bu alıştırmayı seçer:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

PowerShell'deki eşdeğer yol şöyledir:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Örnek yerel bir `AudioSession`oluşturur, dili `"en"` üzerinden `RequestOptions`olarak ayarlar ve akışı etkinleştirir. Deşifreyi yazdırmadan önce `SpeechSegmentItem` metnini toplar. Başarılı işlemden sonra oturum elden çıkarılır ve model kaldırılır.

> **Sorun giderme:** Model katalogda yoksa veya yüklenemiyorsa cihazınızı, çalışma zamanını, disk alanını ve Foundry Local kurulumunu kontrol edin. İlk model indirme işlemi birkaç dakika sürebilir.

---

## Alıştırma 3 - Kodu İzleme

Şimdi kaydın model seçiminden deşifreye kadar olan yolunu izleyin. Aşağıdaki parçalar mevcut örneklerden alınmıştır; bağımsız programlar değildir. Kurulum ve temizleme adımlarını da içeren dosyaları çalıştırmak için Alıştırma 2'yi kullanın.

### Bir modelle başlayın

Python'da diğer ad, katalogda modeli bulmak için kullanılan kolay anlaşılır addır:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Tam örnek, modelin eksik olup olmadığını denetler, gerekiyorsa indirir ve yükler. Bu hazırlık modeli bir ses oturumu için kullanılabilir hâle getirir.

### İstek ekleme

Python örneği bir kaydı veya parçayı ses öğesi olarak gösterir. Bu parçada seçilmiş bir `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` deşifre edilecek dosyayı belirtir. Tam örnek, sonraki bölümde gösterildiği gibi isteği bir bağlam yöneticisi içinde oluşturur ve kapatır.

### İsteği işleme

Oturum, deşifre işlemini yönetir. `audio_chunks()` bağlam yöneticisi, kısa bir dosya için özgün yolu, daha uzun bir dosya içinse geçici parça yollarını sağlar; istek ve yanıt bağlam yöneticileri kullanımdan sonra kaynaklarını serbest bırakır:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Oturum seçenekleri İngilizce deşifre ister. Yardımcı, WAV karelerini `wave` ile okur ve istisna durumunda da bağlam sona erdiğinde geçici dizinini temizler. Örneğin `transcription_text()` yardımcısı, `SpeechResultItem` ve `TextItem` yanıtlarının yanı sıra `TextItem` içindeki `MessageItem`bölümlerden gelen metni de birleştirir. Deşifre metni öğesi döndürülmezse hata verir.

### JavaScript oturumunu karşılaştırın

JavaScript örneği de yerel bir oturum kullanır. Bu parça, `AudioSession`, `Request`ve `Item` içe aktarılmış ve modelin zaten yüklenmiş olduğunu varsayar:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

öğesi `audioPath` özgün kısa WAV dosyasını veya daha uzun bir kayıt için geçici parçalardan birini gösterir. Tam örnek bir oturum oluşturur ve her dosya ya da parça için yeniden kullanır.

### C# oturumunu karşılaştırın

C# örneği de yerel bir oturum kullanır ancak akış sonuçları ister. Yardımcısı, parçalar geldikçe yazdırmak yerine her parçayı bir deşifrede toplar. Bu parça, oturumun zaten oluşturulmuş ve akışın etkinleştirilmiş olduğunu varsayar:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

Tam yardımcı `transcript.ToString()`döndürür. Yanıt öğelerinin, son yanıtın ve oturumun elden çıkarılması kaynaklarını serbest bırakır.

---

## Alıştırma 4 - Kısa ve Uzun Kayıtları Karşılaştırma

Önce kısa deşifreyi oluşturucudaki metinle karşılaştırın. Ürün adlarına, sayılara ve teknik terimlere özellikle dikkat edin. Model çıktısı değişiklik gösterebilir; bu nedenle makul görünen bir deşifre mutlaka doğru değildir.

JavaScript SDK 2.5.0 ile yapılan bir Windows x64 denetiminde kısa bir kayıt metin üretti ancak ürün adlarını yanlış tanıdı; ses süresi döndürülmedi. Örneğin yazdırdığı geçen süre, kaydın süresi değil, işleme süresidir.

Ardından daha uzun bir kayıt deneyin ve uygulamaların nasıl farklılaştığını not edin:

| İzleme yolu | Depodaki uzun ses yaklaşımı |
|-------|---------------------------------------|
| Python | PCM WAV karelerini okumak için `wave` kullanır; 30 saniyeden uzun dosyalar için geçici parçalar yazar ve deşifrelerini birleştirir. |
| JavaScript | PCM WAV'daki biçim ve veri parçalarını bulur, 30 saniyeden uzun dosyalar için geçici parçalar yazar ve deşifrelerini birleştirir. |
| C# | PCM WAV'daki biçim ve veri parçalarını bulur ve sonuçları birleştirmeden önce geçici 30 saniyelik parçalar kullanır. |

> **Önemli:** Parçalara bölmek eksiksiz bir deşifreyi garanti etmez. Windows x64 testinde Python ve JavaScript `whisper-medium` örnekleri uzun kaydın sonuna ulaştı ancak aradaki önemli bölümleri atladı. 15 saniyelik bir karşılaştırmada bu kaydın daha büyük bir kısmı elde edildi, ancak diğer iki kayıtta daha fazla sözcük kaçırıldı. Deşifreyi yalnızca başı ve sonuyla değil, tamamını kaynak kayıtla karşılaştırarak inceleyin. Sonuçlar modele ve cihaza göre değişebilir.

JavaScript ve C# parçalayıcıları, 8, 16, 24 veya 32 bit örnekli sıkıştırılmamış PCM WAV dosyalarını destekler; hatalı veya desteklenmeyen biçimleri reddeder. Sıkıştırılmış ses, MP3 ve M4A'nın bu depo örneklerinde desteklendiği doğrulanmamıştır. Her üç örnek de deşifre başarısız olduğunda bile işlemden sonra geçici parça dosyalarını temizler. Yalnızca işleme yetkiniz olan kayıtları kullanın.

### Toplu işlem örneklerini deneyin

Kısa bir dosya çalıştıktan sonra seçtiğiniz örneği **dosya bağımsız değişkeni olmadan** depo kök dizininden çalıştırın. Örnek, mevcutsa uzun tur kaydı da dâhil olmak üzere her `zava-*.wav` dosyasını bulur:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

PowerShell'de `python python\foundry-local-whisper.py` veya `node javascript\foundry-local-whisper.mjs`kullanın; C# komutu aynıdır. Bu komutların çalışması epey zaman alabilir: yalnızca incelemek istediğiniz izleme yolunu çalıştırın.

### Duyduklarınızı karşılaştırın

1. Kısa bir örnek seçin ve onun `text` içindeki `samples/audio/generate_samples.py`dosyasını bulun. Kaydı dinlerken özgün metni okuyun.
2. Transkripti bu metinle karşılaştırın. Modelin doğru tanıdığı bir ürün adını, sayıyı veya teknik terimi ve gözden kaçırdığı birini not edin. Hata yoksa farklı bir kayıt deneyin.
3. Başka bir dil kanalı yapılandırdıysanız, **aynı WAV dosyasını** bu kanalda çalıştırın ve atlanan kısımları ve ifadeleri karşılaştırın. Farklılıklar istek yolundan veya model çeşidinden kaynaklanabilir; bu bir gözlem çalışmasıdır, eşdeğerlik testi değildir.
4. İsteğe bağlı olarak `zava-full-project-walkthrough.wav` seçeneğini açıkça kullanarak transkripsiyon alın. Seçtiğiniz kanaldaki parça mesajlarına dikkat edin, ardından başlangıcı, görünür bir sınır noktasını ve bitişi orijinaliyle karşılaştırın. İşleme başarısız olursa durup araştırın; başarılı çıktı, kapsamın eksiksiz olduğunu kanıtlamaz.

> **İpucu:** Parça, kaydın kısa bir bölümüdür. Üç örnek de uzun sesleri cümle sınırlarında değil, sabit 30 saniyelik sınırlarda parçalara ayırır; bu nedenle bir bölme noktasının yakınındaki sözcükler veya bağlam kaybolabilir ya da değişebilir.

### Üzerinde düşünülecek sorular

1. Model hangi sözcükleri yanlış duydu ve bunları nasıl kontrol edebilirsiniz?
2. Bir cümle parça sınırını geçtiğinde hangi bilgiler kaybolabilir?
3. Bir transkript paylaşılmadan önce neden insan tarafından incelenmesi gerekebilir?

---

## Alıştırma 5 - Deney Yapma ve Sorun Giderme

Girdinizde küçük bir değişiklik deneyin ve sonucu gözlemleyin. Sessiz bir ortam, net konuşma ve kısa bir kayıt, işlem hattının çalışıp çalışmadığını anlamayı kolaylaştırır.

1. **Kısa bir cümle kaydedin:** Alışık olduğunuz kayıt aracıyla bir PCM WAV dosyası kaydedin, özelliklerini Alıştırma 1'deki gibi inceleyin ve dosya yolunu bir örneğe verin. Transkripti söylediğiniz cümleyle karşılaştırın.
2. **Konuyu değiştirin:** Farklı bir Zava örneğini veya kullanma izniniz olan kendi kaydınızı deneyin. Özel adların ve sayıların güvenilir biçimde tanınıp tanınmadığını kontrol edin.
3. **Metni bir sohbet görevinde kullanın:** Transkripti hatalar açısından inceledikten sonra kısa bir bölümünü 3. Bölümdeki bir sohbet örneğine yapıştırın ve özetlemesini isteyin. Özeti transkriptle karşılaştırın; özet ek hatalar içerebilir.

Sonuç beklediğiniz gibi değilse, sonraki adımı belirlemek için belirtiden yararlanın:

| Belirti | Kontrol edilecekler |
|---------|---------------|
| Dosya bulunamadı veya örnek yok | Depo kök dizininden çalıştırın, yolu ve uzantıyı kontrol edin ya da Alıştırma 1'de örnek WAV dosyalarını oluşturun. |
| Model indirme veya yükleme başarısız oluyor | İlk indirme için bağlantıyı, kullanılabilir disk alanını, çalışma zamanı sürümünü ve cihaz desteğini kontrol edin. C# çıktısı ayrıca yürütme sağlayıcısının kurulum durumunu bildirir. |
| WAV okunamıyor veya parçalara ayrılamıyor | Biçimini ve süresini inceleyin; sıkıştırılmamış bir PCM WAV dosyası dışa aktarın ve yeniden deneyin. |
| Transkript boş veya hatalı | Kısa ve net bir İngilizce kayıt deneyin, dil ayarını kontrol edin ve orijinaliyle karşılaştırın. Yanıtta transkripsiyon metni öğesi yoksa Python hata bildirir. |
| Uzun çıktı eksik görünüyor | Transkriptin tamamını kaynakla karşılaştırın. Daha kısa kayıtlar veya elle hazırlanmış daha kısa bölümler deneyin, ardından bu sonuçları da inceleyin; daha kısa bölümlerin eksiksiz olması garanti değildir. |

---

## Önemli Çıkarımlar

Yerel çıkarım kullanmaya devam ederken bir metin isteminden ses girdisine geçtiniz. Katalog hâlâ model bulmaya ve yüklemeye yardımcı olur, ancak transkripsiyon ses için özel API'ler kullanır.

Depo örnekleri farklı ses isteği yolları ve uzun dosyaları işleme yöntemleri kullanır. Sonuçlarının eşdeğer doğruluk veya kapsama sahip olduğunu varsaymak yerine sonuçları karşılaştırın.

| Kavram | Hatırlanması gerekenler |
|---------|------------------|
| Model hazırlığı | Seçin, gerekiyorsa indirin ve yükleyin `whisper-medium`. |
| Dil | Üç örnek de İngilizce ister. Çıktıyı daima inceleyin. |
| Ses işleme | Üç örnek de daha uzun PCM WAV dosyalarını parçalara ayırır; Python `wave`kullanırken JavaScript ve C# RIFF biçimini ve veri parçalarını bulur. |
| Doğrulama | Uzun seslerde eşdeğerlik ve transkripsiyon doğruluğu kanıtlanmış değildir. |

---

## Kaynaklar

- [Microsoft Learn: Foundry Local ile ses dosyalarını yazıya dökme](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Çıkarım SDK'larıyla tümleştirme](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Sonraki Adım

Şuraya devam edin: [Bölüm 10: Özel veya Hugging Face Modellerini Kullanma](part10-custom-models.md) Foundry Local'a farklı bir model getirmeyi keşfetmek için.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->