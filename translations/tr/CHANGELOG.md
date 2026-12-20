# Değişiklik Günlüğü — Foundry Local Workshop

Bu atölyedeki tüm önemli değişiklikler aşağıda belgelenmiştir.

---

## Yayınlanmamış — SDK ve atölye yenilemesi

### Değiştirildi
- Python, JavaScript ve C# örnekleri ile Zava arka uçları, Python Agent Framework bağlayıcısı ve yerel ses oturumları da dahil olmak üzere güncel Foundry Local SDK API'lerine geçirildi.
- Atölye önkoşulları Python 3.11–3.14, Node.js 22+ ve .NET 10 olarak güncellendi ve JavaScript paket motoru gereksinimleriyle uyumlu hâle getirildi.
- İngilizce laboratuvar kılavuzları ve README; güncel CLI komutları, model yeteneklerinin keşfi, SDK yaşam döngüsü ve özel model kaydı için yenilendi.
- Geçmişteki bilinen sorunlardan hangilerinin güncel SDK sürümleri ve donanımla doğrulanması gerektiği açıklandı.
- Doğrulama raporu eklendi ve yönlendirmeli SDK ve aracı alıştırmaları geri yüklendi.
- NPU doğrulama betiği belirli bir checkout'a ve donanım açıklamasına bağımlı olmaktan çıkarıldı.
- Ana C# projesi için Agent Framework 1.28.0 seçildi ve sürüm tek aracılı laboratuvarda belirtildi.
- JavaScript SDK 2.5.0'a güncellendi ve sohbet ile döküm için yerel oturumlar kullanıldı.

### Düzeltildi
- Değerlendirme örneklerinde beklenmeyen yargı yanıtlarını, varsayılan puanlar uydurmadan tutarlı biçimde ele al.
- Kullanılamayan Olive tarifleri bağlantısı, erişilebilir Olive belgeleriyle değiştirildi.
- JavaScript web sunucusunun paylaşılan Zava kullanıcı arayüzüne giden yolu düzeltildi.
- Yukarı akıştaki bağlantı noktası değiştikten sonra platform bilgisi bağlantısı güncellendi.
- Yeni oluşturulan örnek WAV dosyalarını ve yerel ortam dosyası varyantlarını yoksay.
- Eksik veya boş oluşturulmuş ses dosyalarını hata olarak bildir ve mevcut dosyaları ayrı say.
- Python örnekleri ile bitirme projesindeki lint bulguları çözüldü.
- Python bitirme projesi revizyonu ve son değerlendirme olaylarının NDJSON biçiminde doğru şekilde çerçevelenmesi sağlandı.
- Geçersiz bitirme projesi düzenleyici kararları kabul olarak değerlendirilmek yerine reddedildi.
- JavaScript ve C# döküm örneklerinde, genişletilmiş veya ek RIFF parçaları içeren WAV dosyalarındaki PCM ses korundu.
- Örnek ses kılavuzundaki bölüm numarası, süreler ve oluşturma yönergeleri düzeltildi.

---

## 2026-03-11 — Bölüm 12 ve 13, Web Kullanıcı Arayüzü, Whisper Yeniden Yazımı, WinML/QNN Düzeltmesi ve Doğrulama

### Eklendi
- **Bölüm 12: Zava Creative Writer için Web Kullanıcı Arayüzü Oluşturma** — yeni laboratuvar kılavuzu (`labs/part12-zava-ui.md`) NDJSON akışı, tarayıcı `ReadableStream`üzerinde canlı aracı durum rozetleri ve makale metninin gerçek zamanlı akışı konularını içeren alıştırmalarla
- **Bölüm 13: Atölye Tamamlandı** — yeni özet laboratuvarı (`labs/part13-workshop-complete.md`) 12 bölümün tamamının özeti, ileriye dönük fikirler ve kaynak bağlantılarıyla
- **Zava kullanıcı arayüzü ön yüzü:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — paylaşılan yalın HTML/CSS/JS tarayıcı arayüzü; üç arka ucun tamamı tarafından kullanılır
- **JavaScript HTTP sunucusu:** `zava-creative-writer-local/src/javascript/server.mjs` — tarayıcı tabanlı erişim için düzenleyiciyi saran yeni Express tarzı HTTP sunucusu
- **C# ASP.NET Core arka ucu:** `zava-creative-writer-local/src/csharp-web/Program.cs` ve `ZavaCreativeWriterWeb.csproj` — kullanıcı arayüzünü sunan ve NDJSON akışı sağlayan yeni minimal API projesi
- **Ses örneği oluşturucu:** `samples/audio/generate_samples.py` — çevrimdışı TTS betiği; `pyttsx3` kullanarak Bölüm 9 için Zava temalı WAV dosyaları oluşturur
- **Ses örneği:** `samples/audio/zava-full-project-walkthrough.wav` — döküm testi için yeni, daha uzun bir ses örneği
- **Doğrulama betiği:** `validate-npu-workaround.ps1` — NPU'yu doğrulayan otomatik PowerShell betiği/QNN geçici çözümünü tüm C# örneklerinde
- **Mermaid diyagramı SVG'leri:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML için platformlar arası destek:** Üç C# `.csproj` dosyanın tamamı (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) platformlar arası destek için artık koşullu TFM ve birbirini dışlayan paket başvuruları kullanıyor. Windows'ta: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (QNN EP eklentisini içeren üst küme). Windows dışındaysa: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (temel SDK). Zava projelerindeki sabit kodlanmış `win-arm64` RID, otomatik algılamayla değiştirildi. Bozuk bir win-arm64 başvurusu olan `Microsoft.ML.OnnxRuntime.Gpu.Linux` dosyasındaki yerel varlıkları hariç tutmak için geçişli bağımlılık geçici çözümü eklendi. Önceki try/catch NPU geçici çözümü yedi C# dosyanın tamamından kaldırıldı.

### Değiştirildi
- **Bölüm 9 (Whisper):** Büyük ölçüde yeniden yazıldı — JavaScript artık elle ONNX Runtime çıkarımı yerine SDK'nın yerleşik `AudioClient` (`model.createAudioClient()`) özelliğini kullanıyor; mimari açıklamaları, karşılaştırma tabloları ve işlem hattı diyagramları JS/C# `AudioClient` yaklaşımını Python ONNX Runtime yaklaşımıyla karşılaştıracak şekilde güncellendi
- **Bölüm 11:** Gezinme bağlantıları güncellendi (artık Bölüm 12'ye yönlendiriyor); araç çağırma akışı ve sıralaması için oluşturulmuş SVG diyagramları eklendi
- **Bölüm 10:** Atölyenin sonunda bitmek yerine Bölüm 12 üzerinden devam edecek şekilde gezinme güncellendi
- **Python Whisper (`foundry-local-whisper.py`):** Ek ses örnekleri ve iyileştirilmiş hata işleme ile genişletildi
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Kullanacak şekilde yeniden yazıldı `model.createAudioClient()` ile `audioClient.transcribe()` elle oluşturulan ONNX Runtime oturumları yerine
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** API'nin yanında statik kullanıcı arayüzü dosyalarını da sunacak şekilde güncellendi
- **Zava C# konsolu (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU geçici çözümü kaldırıldı (artık WinML paketi tarafından ele alınıyor)
- **README.md:** Kod örneği tabloları ve arka uç eklemeleriyle Bölüm 12 kısmı eklendi; Bölüm 13 kısmı eklendi; öğrenme hedefleri ve proje yapısı güncellendi
- **KNOWN-ISSUES.md:** Çözülen Sorun kaldırıldı: #7 (C# SDK NPU Model Varyantı — artık WinML paketi tarafından ele alınıyor). Kalan sorunlar yeniden numaralandırılarak #1–#6 olarak güncellendi. Ortam ayrıntıları .NET SDK 10.0.104 ile güncellendi
- **AGENTS.md:** Yeni öğelerle proje yapısı ağacı güncellendi: `zava-creative-writer-local` girdileri (`ui/`, `csharp-web/`, `server.mjs`); C# ana paketleri ve koşullu TFM ayrıntıları güncellendi
- **laboratuvarlar/part2-foundry-local-sdk.md:** Güncellendi `.csproj` koşullu TFM, birbirini dışlayan paket başvuruları ve açıklayıcı not içeren platformlar arası örneğin tamamını gösterecek şekilde

### Doğrulandı
- Üç C# proje (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) Windows ARM64'te başarıyla derleniyor
- Sohbet örneği (`dotnet run chat`): model şu şekilde yükleniyor: `phi-3.5-mini-instruct-qnn-npu:1` WinML üzerinden/QNN — NPU varyantı doğrudan yükleniyor, CPU'ya geri dönüş yok
- Aracı örneği (`dotnet run agent`): çok turlu konuşmayla baştan sona çalışıyor, çıkış kodu 0
- Foundry Local CLI v0.8.117 ve .NET SDK 9.0.312 üzerinde SDK v0.9.0

---

## 2026-03-11 — Kod Düzeltmeleri, Model Temizliği, Mermaid Diyagramları ve Doğrulama

### Düzeltildi
- **21 kod örneğinin tamamı (7 Python, 7 JavaScript, 7 C#):** Çıkışta bellek sızıntısı OGA uyarılarını gidermek için temizleme eklendi `model.unload()` / `unload_model()` / `model.UnloadAsync()` (7 C# örneği) (Bilinen Sorun #4)
- **csharp/WhisperTranscription.cs:** Dayanıksız `AppContext.BaseDirectory` göreli yol, `FindSamplesDirectory()` dosyasını bulmak için dizinlerde yukarı doğru ilerleyen `samples/audio` bir yaklaşımla değiştirildi (Bilinen Sorun #7)
- **csharp/csharp.csproj:** Sabit kodlanmış `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` değeri, `$(NETCoreSdkRuntimeIdentifier)` kullanılarak otomatik algılama geri dönüşüyle değiştirildi; böylece `dotnet run` her platformda `-r` bayrağı olmadan çalışıyor ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Değiştirildi
- **Bölüm 8:** Değerlendirme odaklı yineleme döngüsü ASCII kutu diyagramından oluşturulmuş SVG görseline dönüştürüldü
- **Bölüm 10:** Derleme işlem hattı diyagramı ASCII oklarından oluşturulmuş SVG görseline dönüştürüldü
- **Bölüm 11:** Araç çağırma akışı ve sıralama diyagramları oluşturulmuş SVG görsellerine dönüştürüldü
- **Bölüm 10:** "Atölye Tamamlandı!" bölümü Bölüm 11'e taşındı (son laboratuvar); yerine "Sonraki Adımlar" bağlantısı eklendi
- **KNOWN-ISSUES.md:** Tüm sorunlar CLI v0.8.117 ile yeniden doğrulandı. Çözülenler kaldırıldı: OGA Bellek Sızıntısı (temizleme eklendi), Whisper yolu (FindSamplesDirectory), sürekli HTTP 500 çıkarım hatası (yeniden üretilemedi, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice sınırlamalar (artık şununla çalışıyor: `"required"` ve qwen2.5-0.5b üzerinde belirli işlev hedeflemesi). JS Whisper sorunu güncellendi — artık tüm dosyalar boş/ikili çıktı döndürüyor (v0.9.x'ten kaynaklanan gerileme, önem derecesi Major olarak yükseltildi). Güncellendi: #4 C# otomatik algılama geçici çözümüyle RID ve [#497](https://github.com/microsoft/Foundry-Local/issues/497) bağlantısı. Açık kalan 7 sorun var.
- **javascript/foundry-local-whisper.mjs:** Temizleme değişkeninin adı düzeltildi (`whisperModel` → `model`)

### Doğrulandı
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — temizlemeyle başarıyla çalıştırıldı
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — temizlemeyle başarıyla çalıştırıldı
- C#: `dotnet build` 0 uyarı ve 0 hatayla başarıyla çalışıyor (net9.0 hedefi)
- Yedi Python dosyasının tamamı `py_compile` sözdizimi denetiminden geçiyor
- Yedi JavaScript dosyasının tamamı `node --check` sözdizimi doğrulamasından geçiyor

---

## 2026-03-10 — Bölüm 11: Araç Çağırma, SDK API Genişletmesi ve Model Kapsamı

### Eklendi
- **Bölüm 11: Yerel Modellerle Araç Çağırma** — yeni laboratuvar kılavuzu (`labs/part11-tool-calling.md`) araç şemaları, çok turlu akış, birden fazla araç çağrısı, özel araçlar, ChatClient araç çağırma ve konularını kapsayan 8 alıştırmayla `tool_choice`
- **Python örneği:** `python/foundry-local-tool-calling.py` — araç çağırma; `get_weather`/`get_population` OpenAI SDK kullanılarak araçlarla
- **JavaScript örneği:** `javascript/foundry-local-tool-calling.mjs` — SDK'nın yerel özelliği kullanılarak araç çağırma: `ChatClient` (`model.createChatClient()`)
- **C# örneği:** `csharp/ToolCalling.cs` — araç çağırma; `ChatTool.CreateFunctionTool()` OpenAI C# SDK'sıyla
- **Bölüm 2, Alıştırma 7:** Yerel `ChatClient` — `model.createChatClient()` (JS) ve `model.GetChatClientAsync()` (C#) OpenAI SDK'ya alternatif olarak
- **Bölüm 2, Alıştırma 8:** Model varyantları ve donanım seçimi — `selectVariant()`, `variants`, NPU varyant tablosu (7 model)
- **Bölüm 2, Alıştırma 9:** Model yükseltmeleri ve katalog yenilemesi — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Bölüm 2, Alıştırma 10:** Akıl yürütme modelleri — `phi-4-mini-reasoning` ile `<think>` etiket ayrıştırma örnekleri
- **Bölüm 3, Alıştırma 4:** `createChatClient` OpenAI SDK'ya alternatif; akış geri çağrısı düzeni belgeleriyle
- **AGENTS.md:** Araç Çağırma, ChatClient ve Akıl Yürütme Modelleri için kodlama kuralları eklendi

### Değiştirildi
- **Bölüm 1:** Model kataloğu genişletildi — phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b ve whisper-large-v3-turbo eklendi
- **Bölüm 2:** API başvuru tabloları genişletildi — şunlar eklendi: `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Bölüm 2:** Yeni alıştırmalara yer açmak için 7–9 numaralı alıştırmalar 10–13 olarak yeniden numaralandırıldı
- **Bölüm 3:** Önemli Çıkarımlar tablosu yerel ChatClient'ı içerecek şekilde güncellendi
- **README.md:** Kod örneği tablosu ve öğrenme hedefiyle Bölüm 11 kısmı eklendi #11; proje yapısı ağacı güncellendi
- **csharp/Program.cs:** eklendi `toolcall` CLI yönlendiricisine durumu eklendi ve yardım metni güncellendi

---

## 2026-03-09 — SDK v0.9.0 Güncellemesi, Britanya İngilizcesi ve Doğrulama Turu

### Değiştirildi
- **Tüm kod örnekleri (Python, JavaScript, C#):** Foundry Local SDK v0.9.0 API'sine güncellendi — eksik olan `await catalog.getModel()` (düzeltildi `await`), güncellendi `FoundryLocalManager` başlatma düzenleri ve uç nokta keşfi düzeltildi
- **Tüm laboratuvar kılavuzları (1–10. bölümler):** Britanya İngilizcesine çevrildi (colour, catalogue, optimised vb.)
- **Tüm laboratuvar kılavuzları:** SDK kod örnekleri v0.9.0 API yüzeyiyle eşleşecek şekilde güncellendi
- **Tüm laboratuvar kılavuzları:** API referans tabloları ve alıştırma kod blokları güncellendi
- **JavaScript için kritik düzeltme:** Eksik `await` üzerinde eklendi `catalog.getModel()` — bir `Promise` değil, bir `Model` nesnesi döndürdü; bu da sonraki aşamalarda sessiz hatalara yol açtı

### Doğrulandı
- Tüm Python örnekleri Foundry Local hizmetinde başarıyla çalışıyor
- Tüm JavaScript örnekleri başarıyla çalışıyor (Node.js 18+)
- C# projesi .NET 9.0'da derlenip çalışıyor (net8.0 SDK derlemesiyle ileriye dönük uyumluluk)
- Atölye genelinde 29 dosya değiştirildi ve doğrulandı

---

## Dosya Dizini

| Dosya | Son Güncelleme | Açıklama |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Genişletilmiş model kataloğu |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Yeni 7–10. alıştırmalar, genişletilmiş API tabloları |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Yeni 4. Alıştırma (ChatClient), güncellenmiş çıkarımlar |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + Britanya İngilizcesi |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + Britanya İngilizcesi |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + Britanya İngilizcesi |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + Britanya İngilizcesi |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid diyagramı |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + Britanya İngilizcesi |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid diyagramı, Atölye Tamamlandı bölümü 11. Kısma taşındı |
| `labs/part11-tool-calling.md` | 2026-03-11 | Yeni laboratuvar, Mermaid diyagramları, Atölye Tamamlandı bölümü |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Yeni: araç çağırma örneği |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Yeni: araç çağırma örneği |
| `csharp/ToolCalling.cs` | 2026-03-10 | Yeni: araç çağırma örneği |
| `csharp/Program.cs` | 2026-03-10 | Eklendi `toolcall` CLI komutu |
| `README.md` | 2026-03-10 | 11. Kısım, proje yapısı |
| `AGENTS.md` | 2026-03-10 | Araç çağırma + ChatClient kuralları |
| `KNOWN-ISSUES.md` | 2026-03-11 | Çözüme kavuşan Sorun kaldırıldı #7; geriye 6 açık sorun kaldı |
| `csharp/csharp.csproj` | 2026-03-11 | Çapraz platformlu TFM, WinML/temel SDK koşullu başvuruları |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Çapraz platformlu TFM, RID otomatik algılama |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Çapraz platformlu TFM, RID otomatik algılama |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU try/catch geçici çözümü kaldırıldı |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU try/catch geçici çözümü kaldırıldı |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU try/catch geçici çözümü kaldırıldı |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU try/catch geçici çözümü kaldırıldı |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU try/catch geçici çözümü kaldırıldı |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Çapraz platformlu .csproj örneği |
| `AGENTS.md` | 2026-03-11 | Güncellenmiş C# paket ve TFM ayrıntıları |
| `CHANGELOG.md` | 2026-03-11 | Bu dosya |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->