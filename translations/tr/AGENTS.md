# Kodlama Aracısı Talimatları

Bu dosya, yapay zekâ kodlama aracılarına bağlam sağlar (GitHub Copilot, Copilot Workspace, Codex vb&#46;) bu depoda çalışırken&#46;

## Projeye Genel Bakış

Bu, **uygulamalı bir atölyedir** kullanarak yapay zekâ uygulamaları geliştirmeye yönelik [Foundry Local](https://foundrylocal.ai) — dil modellerini tamamen cihaz üzerinde OpenAI ile uyumlu bir API aracılığıyla indiren, yöneten ve sunan hafif bir çalışma zamanı&#46; Atölyede adım adım laboratuvar kılavuzları ve Python, JavaScript ve C dillerinde çalıştırılabilir kod örnekleri bulunur#.

## Depo Yapısı

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Dil ve Çerçeve Ayrıntıları

### Python
- **Konum:** `python/`, `zava-creative-writer-local/src/api/`
- **Bağımlılıklar:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Temel paketler:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Desteklenen atölye aralığı:** Python 3.11–3.14 (Agent Framework bağlayıcı gereksinimi)
- **Çalıştırma:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Konum:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Bağımlılıklar:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Temel paketler:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Her iki JavaScript manifesti de `foundry-local-sdk` 2.5.0.
- **Modül sistemi:** ES modülleri (`.mjs` dosyaları, `"type": "module"`)
- **En düşük sürüm:** Node.js 22+
- **Çalıştırma:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Konum:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Proje dosyaları:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Temel paketler:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Hedef:** .NET 10.0 (koşullu TFM&#58; `net10.0-windows10.0.26100` Windows&#39;ta, `net10.0` diğer platformlarda)
- **Çalıştırma:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Kodlama Kuralları

### Genel
- Tüm kod örnekleri **kendi içinde yeterli, tek dosyalı örneklerdir** — ortak yardımcı kitaplıklar veya soyutlamalar içermez&#46;
- Her örnek, kendi bağımlılıkları yüklendikten sonra bağımsız olarak çalışır&#46;
- API anahtarları gibi açıkça sahte yer tutucular kullanılır; örneğin `"foundry-local"` veya `"not-required"`.
- Dinamik yerel hizmet URL&#39;sini çalışma zamanında bulun (`manager.urls[0]` Python ve JavaScript&#39;te)ardından ekleyin `/v1` OpenAI istemcisi için&#46;
- Foundry Local SDK, hizmetin başlatılmasını ve uç noktanın bulunmasını yönetir; sabit kodlanmış bağlantı noktaları yerine SDK kalıplarını tercih edin&#46;

### Python
- Şunu kullanın `openai` SDK ile `OpenAI(base_url=..., api_key="not-required")`.
- Şununla başlatın `FoundryLocalManager` ile `Configuration` şuradan `foundry_local_sdk`ardından kullanın `FoundryLocalManager.instance` SDK tarafından yönetilen yaşam döngüsü için&#46;
- Akış için şu nesneyi yineleyin&#58; `stream` nesnesini şu nesneyle `for chunk in stream:`.
- Örnek dosyalarda tür açıklamaları yoktur (örnekleri atölye katılımcıları için kısa tutar).

### JavaScript
- ES modülü sözdizimi&#58; `import ... from "..."`.
- Yöneticiyi şununla oluşturun `FoundryLocalManager.create({ appName })`ardından şu aracılığıyla bir model alıp yükleyin `manager.catalog`.
- Yerel sohbet için şunları kullanın&#58; `ChatSession`, `Request` ve `Item`; şununla tüketin&#58; `processStreamingRequest()` ile `for await` ve oturumu ve yöneticiyi serbest bırakın&#46;
- Whisper örneği şunları kullanır&#58; `AudioSession` ve `Item.audioFromUri()`; döndürülen değeri inceleyin `speechResult` metin&#46;
- OpenAI ile uyumlu HTTP örneklerinde web hizmetini başlatın ve şunu kullanın&#58; `OpenAI` şuradan `"openai"` bulunan URL ile&#46;
- Üst düzey `await` her yerde kullanılır&#46;

### C#
- Nullable etkin, örtük using yönergeleri, &#46;NET 10&#46;
- Şunu kullanın `FoundryLocalManager.CreateAsync()` ve `manager.StartWebServiceAsync()` SDK tarafından yönetilen yaşam döngüsü için&#46;
- Akış&#58; `CompleteChatStreaming()` ile `foreach (var update in completionUpdates)`.
- Ana `csharp/Program.cs` statik yöntemlere yönlendirme yapan bir CLI yönlendiricisidir `RunAsync()` yöntemlerine&#46;

### Araç Çağrısı
- Araç çağrısı desteği modele ve varyanta göre değişir; güncel katalog meta verilerini kontrol edin&#46;
- Araç şemaları OpenAI işlev çağrısı JSON biçimini izler (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Konuşma, çok turlu bir kalıp kullanır&#58; kullanıcı → asistan (tool_calls) → araç (sonuçları) → asistan (son yanıt).
- Araç sonucu iletilerindeki `tool_call_id` öğesi, modelin araç çağrısındaki `id` değeriyle eşleşmelidir&#46;
- Örneklerde OpenAI ile uyumlu istemciler kullanılır; C# araçları şununla tanımlar `ChatTool.CreateFunctionTool()`.

### Yerel SDK İstemcileri
- JavaScript SDK 2&#46;5&#46;0, yerel `ChatSession` ve `AudioSession`özelliklerini destekler&#46; Eski doğrudan `ChatClient` ve `AudioClient` kullanımları kullanımdan kaldırılmıştır; `completeStreamingChat()` bir async iterable döndürür&#46;
- JavaScript araç çağrısı örneğinde, doğrudan `ChatClient` ileti doğrulaması null içerikli asistan araç çağrılarını reddettiği için OpenAI ile uyumlu HTTP kullanılmaya devam edilir&#46;
- Yerel API&#39;ler SDK sürümüne göre değişir; yüklü paket için [güncel SDK başvuru belgesindeki örnekleri](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) kullanın&#46;

### Akıl Yürütme Modelleri
- Akıl yürütme işaretleri modele özgüdür&#46; Bunları ayrıştırmadan önce seçilen modelin belgelerini kontrol edin&#46;

## Laboratuvar Kılavuzları

Laboratuvar dosyaları Markdown biçiminde `labs/` bulunur&#46; Tutarlı bir yapıyı izlerler&#58;
- Logo başlık görseli
- Başlık ve amaç çağrı kutusu
- Genel Bakış, Öğrenme Hedefleri, Ön Koşullar
- Diyagramlı kavram açıklama bölümleri
- Kod blokları ve beklenen çıktıyla numaralandırılmış alıştırmalar
- Özet tablosu, Önemli Çıkarımlar, Ek Okumalar
- Sonraki bölüme gezinme bağlantısı

Laboratuvar içeriğini düzenlerken&#58;
- Mevcut Markdown biçimlendirme stilini ve bölüm hiyerarşisini koruyun&#46;
- Kod bloklarında dil belirtilmelidir (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- İşletim sisteminin önemli olduğu kabuk komutları için hem bash hem de PowerShell varyantlarını sağlayın&#46;
- Şu `> **Note:**`, `> **Tip:**`, ve `> **Troubleshooting:**` çağrı kutusu stillerini kullanın&#46;
- Tablolar `| Header | Header |` boru biçimini kullanır&#46;

## Derleme ve Test Komutları

| Eylem | Komut |
|--------|---------|
| **Python örnekleri** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS örnekleri** | `cd javascript && npm install && node <script>.mjs` |
| **C# örnekleri** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Diyagram oluştur** | `npx mmdc -i <input>.mmd -o <output>.svg` (root gerektirir `npm install`) |

## Harici Bağımlılıklar

- **Foundry Local CLI** CLI alıştırmalarında kullanılır (`winget install Microsoft.FoundryLocal` veya `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK&#39;nın isteğe bağlı **Foundry Local web hizmeti** dinamik bir bağlantı noktasında OpenAI ile uyumlu bir REST API sunar&#46;
- Hiçbir örneği çalıştırmak için bulut hizmetleri, API anahtarları veya Azure abonelikleri gerekmez&#46;
- 10&#46; Bölüm (özel modeller) ayrıca şunları gerektirir&#58; `onnxruntime-genai` ve model ağırlıklarını Hugging Face&#39;ten indirir&#46;

## Depoya Eklenmemesi Gereken Dosyalar

Dosya `.gitignore` hariç tutmalıdır (ve çoğu için bunu yapar):
- `.venv/` — Python sanal ortamları
- `node_modules/` — npm bağımlılıkları
- `models/` — derlenmiş ONNX model çıktısı (— 10&#46; Bölüm tarafından oluşturulan büyük ikili dosyalar)
- `cache_dir/` — Hugging Face model indirme önbelleği
- `.olive-cache/` — Microsoft Olive çalışma dizini
- `samples/audio/*.wav` — oluşturulan ses örnekleri (şununla yeniden oluşturulur&#58; `python samples/audio/generate_samples.py`)
- Standart Python derleme yapıtları (`__pycache__/`, `*.egg-info/`, `dist/`vb&#46;)

## Lisans

MIT — bkz&#46; `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->