# 9. Bölüm için örnek ses dosyaları: Whisper ses transkripsiyonu

Bu WAV dosyaları `pyttsx3` metinden sese dönüştürme kullanır ve şu temayı işler: **Zava DIY ürünleri** Creative Writer demosundan. Depoya eklenen dosyalar, Windows üzerinde SAPI5 kullanılarak oluşturulmuştur.

## Örnekleri oluşturma

Kurun `pyttsx3` Python ortamınıza, ardından oluşturucuyu depo kök dizininden çalıştırın:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Oluşturucu, mevcut ve boş olmayan dosyaları atlar. Bir örneği yeniden oluşturmak için önce değiştirmek istediğiniz belirli WAV dosyasını taşıyın veya silin. Yeni WAV dosyaları Git tarafından yok sayılır; izlenen mevcut altı örnek izlenmeye devam eder.

## Örnek dosyalar

| Dosya | Senaryo | Depodaki süre |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Şunu soran müşteri: **Zava ProGrip Akülü Matkap** - tork, pil ömrü, taşıma çantası | 23,4 sn |
| `zava-product-review.wav` | Şunu değerlendiren müşteri: **Zava UltraSmooth İç Cephe Boyası** - kapatıcılık, kuruma süresi, düşük VOC | 34,9 sn |
| `zava-support-call.wav` | Şununla ilgili destek görüşmesi: **Zava TitanLock Alet Sandığı** - yedek anahtarlar, ek çekmece astarları | 30,6 sn |
| `zava-project-planning.wav` | Şu ürünü kullanarak arka bahçesinde teras planlayan bir DIY meraklısı: **Zava EcoBoard Kompozit Deck Kaplaması** ve BrightBeam ışıklar | 38,3 sn |
| `zava-workshop-setup.wav` | Şunları kullanan eksiksiz bir atölyenin tanıtımı: **beş Zava ürününün tamamı** | 48,9 sn |
| `zava-full-project-walkthrough.wav` | Şunlarla yapılan kapsamlı bir garaj yenileme tanıtımı: **tüm Zava ürünleri** (uzun ses testi için bkz. [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 sn |

## Notlar

- Betik, yüklü bir ABD İngilizcesi veya David sesini tercih eder; ikisi de yoksa yüklü ilk sesi ya da motorun varsayılan sesini kullanır. Konuşma hızını dakikada 160 sözcük olarak ayarlar. Oluşturulan sesin süresi ve kullanılan ses, platforma ve yüklü seslere bağlıdır.
- Tüm senaryoların ürünleri şu dosyadandır: [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->