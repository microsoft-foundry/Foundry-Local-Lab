# Bilinen Sorunlar — Foundry Local Atölyesi

Bu atölyeyi bir **Snapdragon X Elite (ARM64)** cihazında Windows üzerinde, Foundry Local SDK v0.9.0, CLI v0.8.117 ve .NET SDK 10.0 ile oluşturup test ederken karşılaşılan sorunlar.

> **Donanımın son doğrulaması:** 2026-03-11. Bu raporlar aşağıda listelenen sürümleri açıklamaktadır; mevcut SDK sürümüyle ilgili olmayabilir. SDK geçişinden sonra Snapdragon donanımında henüz yeniden doğrulanmamışlardır. Mevcut JavaScript örnekleri SDK 2.5.0 kullanmaktadır.

Windows'ta, depodaki kök dizinden derlemek ve `.\validate-npu-workaround.ps1` C# örneklerini çalıştırıp denemek için komutunu çalıştırın. Örnekler modelleri indirebilir. Betik, NPU'yla ilgili günlük göstergelerini kaydeder; ancak bu göstergeler tek başına çıkarımın hangi donanımda çalıştırıldığını kanıtlamaz.

---

## 1. ONNX Runtime Snapdragon X Elite CPU'sunu Tanımıyor

**Durum:** Geçmişteki üst proje raporu [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) kapatıldı; mevcut davranış yeniden doğrulanmadı
**Önem derecesi:** Uyarı (engelleyici değil)
**Bileşen:** ONNX Runtime / cpuinfo
**Geçmişteki yeniden oluşturma adımları:** Test edilen Snapdragon X Elite cihazında Foundry Local hizmetinin her başlatılışı

Önceki SDK sürümünde, Foundry Local hizmetinin her başlatılışında iki uyarı veriliyordu:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Geçmişteki etki:** Uyarılara rağmen çıkarım çalışıyordu. Mevcut SDK ve cihaz bileşimi kontrol edilmedi.

**Beklenen:** Snapdragon X Elite, hata düzeyindeki iletiler vermeden desteklenen bir ARM64 CPU olarak tanınmalıdır.

---

## 2. İlk Çalıştırmada SingleAgent NullReferenceException Hatası

**Durum:** Geçmişteki üst proje raporu [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) kapatıldı; mevcut davranış yeniden doğrulanmadı
**Önem derecesi:** Kritik (çökme)
**Bileşen:** Foundry Local C# SDK + Microsoft Agent Framework
**Geçmişteki yeniden oluşturma adımları:** Aşağıda listelenen sürümlerde, `dotnet run agent` model yüklendikten hemen sonra çöktü.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Bağlam:** Geçmiş sürümde 37. satır `model.IsCachedAsync(default)`işlevini çağırıyordu. Çökme, hizmet durdurulduktan sonraki ilk çalıştırmada meydana geldi. Aynı kodla yapılan sonraki çalıştırmalar başarılı oldu. Örnek ve CLI komutları o zamandan beri değişti; mevcut sürümün donanımda doğrulanması gerekiyor.

**Etki:** Aralıklı — SDK'nın hizmet başlatma veya katalog sorgulama işlemlerinde bir yarış durumuna işaret ediyor. `GetModelAsync()` çağrısı, hizmet tamamen hazır olmadan dönebilir.

**Beklenen:** `GetModelAsync()` hizmet hazır olana kadar beklemeli veya hizmet başlatılmayı tamamlamadıysa açık bir hata iletisi döndürmelidir.

---

## 3. C# SDK, Açıkça Belirtilmiş RuntimeIdentifier Gerektiriyor

**Durum:** Geçmişteki üst proje raporu [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) kapatıldı. Windows x64'te, SDK 2.5.0 kullanan bir örnek kopyası açık bir RID belirtmeden derlendi ve önbelleğe alınmış modelle sohbet çalıştırdı. ARM64 ve macOS doğrulanmadı.
**Önem derecesi:** Belgelendirme eksiği
**Bileşen:** `Microsoft.AI.Foundry.Local` NuGet paketi
**Geçmişteki yeniden oluşturma adımları:** Şunu içermeyen bir .NET 8+ projesi oluşturun: `<RuntimeIdentifier>` içinde `.csproj`

Derleme şu hatayla başarısız oluyor:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Geçmişteki bağlam:** Önceki SDK yerel ikili dosyalarla birlikte geliyordu ve platforma özgü varlıkların çözümlenmesini gerektiriyordu. Yukarıdaki Windows x64 kontrolü, aynı geçici çözümün diğer platformlarda veya diğer SDK sürümlerinde de gerekli olup olmadığını ortaya koymaz.

Bu konu MS Learn'de belgelenmiştir: ([Yerel sohbet tamamlamalarını kullanma](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)); burada çalıştırma yönergeleri şöyle gösterilir:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Ancak kullanıcıların `-r` bayrağını her seferinde hatırlaması gerekir; bunu unutmak kolaydır.

**Geçici çözüm:** Otomatik algılama yedeğini `.csproj` öğenize ekleyin; böylece `dotnet run` herhangi bir bayrak olmadan çalışır:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` ana makinenin RID'sine otomatik olarak çözümlenen yerleşik bir MSBuild özelliğidir. SDK'nın kendi test projeleri zaten bu yöntemi kullanıyor. Açıkça belirtilen `-r` bayraklar sağlandığında yine dikkate alınır.

> **Not:** atölye `.csproj` bu yedek seçeneği içerir; böylece `dotnet run` her platformda kutudan çıktığı gibi çalışır.

**Beklenen:** MS Learn belgelerindeki `.csproj` şablon, kullanıcıların `-r` bayrağını hatırlamasını gerektirmeyecek şekilde bu otomatik algılama yöntemini içermelidir.

---

## 4. JavaScript Whisper — Ses Transkripsiyonu Boş/İkili Çıktı Döndürüyor

**Durum:** Geçmişteki boş/ikili çıktı, JavaScript SDK 1.2.4 ve önbelleğe alınmış `whisper-tiny`ile Windows x64'te yeniden üretilemedi; farklı bir kısa WAV dosyası bazı tanıma hatalarıyla metin üretti ve 23,4 saniyelik bir kayıt için süreyi sıfır olarak bildirdi. SDK 2.5.0 ile yapılan kısa dosya `AudioSession` kontrolü de metin döndürdü, ancak ürün adlarını yanlış tanıdı ve süre döndürmedi. Geçmişte kullanılan özgün dosya hâlâ doğrulanmadı.
**Önem derecesi:** Yüksek
**Bileşen:** JavaScript Whisper uygulaması (`foundry-local-whisper.mjs`) / `AudioSession`
**Geçmişteki yeniden oluşturma adımları:** JavaScript SDK v0.9.x ile, `node foundry-local-whisper.mjs` metin transkripsiyonu yerine boş veya ikili çıktı döndürdü.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Başlangıçta yalnızca 5. ses dosyası boş dönüyordu; v0.9.x sürümünde 5 dosyanın tümü transkribe edilmiş metin yerine tek bir bayt döndürdü. Daha sonraki x64 kontrolünde, (`\ufffd`) yer değiştirme karakterleri içermeyen, boş olmayan bir transkript üretti; ancak ürün adları yanlış tanındı. Geçmişte kullanılan `zava-customer-inquiry.wav` mevcut test dosyalarında bulunmuyor. `zava-product-description.wav` Geçmişteki

**Beklenen:** `AudioSession` kullanılabilir bir metin transkripsiyonu döndürmelidir. Adları ve diğer ayrıntıları kayıtla karşılaştırın; doğruluk modellere ve kayıtlara göre değişebilir.

---

## 5. Geçmiş C# SDK 0.9.0 Hedef Çerçevesi

**Durum:** Geçmiş SDK 0.9.0 gözlemi; ilgili üst proje raporu [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) kapatıldı
**Önem derecesi:** Belgelendirme eksiği
**Bileşen:** `Microsoft.AI.Foundry.Local` NuGet paketi v0.9.0
**Yükleme komutu:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet paketi yalnızca tek bir hedef çerçeve içeriyor:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Hiçbir `net9.0` veya `net10.0` TFM dahil edilmemiş. Buna karşılık, eşlik eden paket `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) şunları içeriyor: `net8.0`, `net9.0`, `net10.0`, `net472`, ve `netstandard2.0`.

### Uyumluluk Testleri

| Hedef Çerçeve | Derleme | Çalıştırma | Notlar |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Resmî olarak destekleniyor |
| net9.0 | ✅ | ✅ | İleriye dönük uyumluluk sayesinde derleniyor — atölye örneklerinde kullanılıyor |
| net10.0 | ✅ | ✅ | .NET 10.0.3 çalışma zamanı ile ileriye dönük uyumluluk sayesinde derleniyor ve çalışıyor |

net8.0 derlemesi, .NET'in ileriye dönük uyumluluk mekanizması sayesinde daha yeni çalışma zamanlarında yüklenir; dolayısıyla derleme başarılı olur. Ancak bu durum belgelenmemiştir ve SDK ekibi tarafından test edilmemiştir.

Yüklenen SDK 2.5.0 paketi şunları içeriyor: `net8.0`, `net9.0` ve `netstandard2.0` derlemeleri. Atölye .NET 10'u hedefliyor; üç projenin tümü Windows x64'te derlendi, ancak geçmişte kullanılan ARM64 cihazındaki mevcut çalışma zamanı davranışı yeniden doğrulanmadı. Tabloda yalnızca önceki testler kaydedilmiştir.

---

## Ortam Ayrıntıları

| Bileşen | Sürüm |
|-----------|---------|
| İşletim Sistemi | Windows 11 ARM64 |
| Donanım | Snapdragon X Elite (X1E78100) |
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
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->