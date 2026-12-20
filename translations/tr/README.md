<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local Atölyesi - Cihaz Üzerinde Yapay Z zekâ Uygulamaları Geliştirme

Kendi makinenizde dil modellerini çalıştırmaya ve şu araçlarla akıllı uygulamalar geliştirmeye yönelik uygulamalı bir atölye: [Foundry Local](https://foundrylocal.ai) ve [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local nedir?** Foundry Local, dil modellerini tamamen kendi donanımınıza indirmenize, yönetmenize ve sunmanıza olanak tanıyan hafif bir çalışma zamanıdır. Şu özelliklere sahip bir **OpenAI uyumlu API** sunar; böylece OpenAI ile iletişim kurabilen tüm araçlar veya SDK'lar bulut hesabı gerektirmeden bağlanabilir.

### 🌐 Çok Dilli Destek

#### GitHub Action ile desteklenir (Otomatik ve Her Zaman Güncel)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arapça](../ar/README.md) | [Bengalce](../bn/README.md) | [Bulgarca](../bg/README.md) | [Birmanca (Myanmar)](../my/README.md) | [Çince (Basitleştirilmiş)](../zh-CN/README.md) | [Çince (Geleneksel, Hong Kong)](../zh-HK/README.md) | [Çince (Geleneksel, Makao)](../zh-MO/README.md) | [Çince (Geleneksel, Tayvan)](../zh-TW/README.md) | [Hırvatça](../hr/README.md) | [Çekçe](../cs/README.md) | [Danca](../da/README.md) | [Felemenkçe](../nl/README.md) | [Estonca](../et/README.md) | [Fince](../fi/README.md) | [Fransızca](../fr/README.md) | [Almanca](../de/README.md) | [Yunanca](../el/README.md) | [İbranice](../he/README.md) | [Hintçe](../hi/README.md) | [Macarca](../hu/README.md) | [Endonezce](../id/README.md) | [İtalyanca](../it/README.md) | [Japonca](../ja/README.md) | [Kannada](../kn/README.md) | [Khmerce](../km/README.md) | [Korece](../ko/README.md) | [Litvanca](../lt/README.md) | [Malayca](../ms/README.md) | [Malayalamca](../ml/README.md) | [Marathice](../mr/README.md) | [Nepalce](../ne/README.md) | [Nijerya Pidgincesi](../pcm/README.md) | [Norveççe](../no/README.md) | [Farsça (Farsça)](../fa/README.md) | [Lehçe](../pl/README.md) | [Portekizce (Brezilya)](../pt-BR/README.md) | [Portekizce (Portekiz)](../pt-PT/README.md) | [Pencapça (Gurmukhi)](../pa/README.md) | [Romence](../ro/README.md) | [Rusça](../ru/README.md) | [Sırpça (Kiril)](../sr/README.md) | [Slovakça](../sk/README.md) | [Slovence](../sl/README.md) | [İspanyolca](../es/README.md) | [Svahili](../sw/README.md) | [İsveççe](../sv/README.md) | [Tagalogca (Filipince)](../tl/README.md) | [Tamilce](../ta/README.md) | [Teluguca](../te/README.md) | [Tayca](../th/README.md) | [Türkçe](./README.md) | [Ukraynaca](../uk/README.md) | [Urduca](../ur/README.md) | [Vietnamca](../vi/README.md)

> **Yerel Olarak Klonlamayı Tercih Edin?**
>
> Bu depoda indirme boyutunu önemli ölçüde artıran 50'den fazla dil çevirisi bulunur. Çeviriler olmadan klonlamak için seyrek ödeme kullanın:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Bu yöntem, kursu tamamlamak için gereken her şeyi çok daha hızlı bir indirmeyle sağlar.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Öğrenme Hedefleri

Bu atölyenin sonunda şunları yapabileceksiniz:

| # | Hedef |
|---|-----------|
| 1 | Foundry Local'ı yükleyip CLI ile modelleri yönetmek |
| 2 | Program aracılığıyla model yönetimi için Foundry Local SDK API'sinde uzmanlaşmak |
| 3 | Python, JavaScript ve C# SDK'lerini kullanarak yerel çıkarım sunucusuna bağlanmak |
| 4 | Artırılmış Getirimli Üretim (RAG) hattı oluşturup yanıtları kendi verilerinize dayandırmak |
| 5 | Kalıcı talimatlara ve kişiliklere sahip yapay zekâ aracıları oluşturmak |
| 6 | Geri bildirim döngüleriyle çok aracılı iş akışlarını düzenlemek |
| 7 | Üretim düzeyindeki bir bitirme uygulamasını, Zava Creative Writer'ı keşfetmek |
| 8 | Altın veri kümeleri ve LLM-hakem puanlamasıyla değerlendirme çerçeveleri oluşturmak |
| 9 | Whisper ile sesi yazıya dökmek - Foundry Local SDK kullanarak cihaz üzerinde konuşmayı metne dönüştürmek |
| 10 | ONNX Runtime GenAI ve Foundry Local ile özel veya Hugging Face modellerini derleyip çalıştırmak |
| 11 | Araç çağırma kalıbıyla yerel modellerin harici işlevleri çağırmasını sağlamak |
| 12 | Gerçek zamanlı akışla Zava Creative Writer için tarayıcı tabanlı bir kullanıcı arayüzü oluşturmak |

---

## Ön Koşullar

| Gereksinim | Ayrıntılar |
|-------------|---------|
| **Donanım** | Gereksinimler modele ve yürütme sağlayıcısına göre değişir; seçilen varyant için yeterli bellek ve disk alanı ayırın. |
| **İşletim sistemi** | Windows, Apple silicon tabanlı macOS veya desteklenen Linux. Bkz. [desteklenen platformlar](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Şu yolla yükleyin: `winget install Microsoft.FoundryLocal` (Windows) veya `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Ayrıntılı yükleme bilgileri için bkz. [CLI başvurusu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ve [sürümler](https://github.com/microsoft/Foundry-Local/releases) . |
| **Dil çalışma zamanı** | **Python 3.11–3.14**, **.NET 10 SDK**, veya **Node.js 22+**, seçtiğiniz öğrenim yoluna bağlı olarak |
| **Git** | Bu depoyu klonlamak için |

---

## Başlarken

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Dil | Hızlı Başlangıç |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Atölye Bölümleri

### Bölüm 1: Foundry Local ile Başlangıç

**Laboratuvar kılavuzu:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local nedir ve nasıl çalışır?
- Windows ve macOS'te CLI'ı yükleme
- Modelleri keşfetme - listeleme, indirme, çalıştırma
- Model takma adlarını ve dinamik bağlantı noktalarını anlama

---

### Bölüm 2: Foundry Local SDK'yı Derinlemesine İnceleme

**Laboratuvar kılavuzu:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Uygulama geliştirme için CLI yerine SDK'yı neden kullanmalı?
- Python, JavaScript ve C için güncel SDK kalıpları#
- Hizmet yönetimi, katalogda gezinme, model yaşam döngüsü (indirme, yükleme, kaldırma)
- Hızlı başlangıç kalıpları: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Model meta verileri, takma adlar ve donanıma bağlı varyant seçimi

---

### Bölüm 3: SDK'lar ve API'ler

**Laboratuvar kılavuzu:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Python, JavaScript ve C'den Foundry Local'a bağlanma#
- Hizmeti program aracılığıyla yönetmek için Foundry Local SDK'yı kullanma
- OpenAI uyumlu API üzerinden sohbet tamamlamalarını akış olarak alma
- Her dil için SDK yöntem başvurusu

**Kod örnekleri:**

| Dil | Dosya | Açıklama |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Temel akışlı sohbet |
| C# | `csharp/BasicChat.cs` | .NET ile akışlı sohbet |
| JavaScript | `javascript/foundry-local.mjs` | Node.js ile akışlı sohbet |

---

### Bölüm 4: Artırılmış Getirimli Üretim (RAG)

**Laboratuvar kılavuzu:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG nedir ve neden önemlidir?
- Bellek içi bilgi tabanı oluşturma
- Puanlamayla anahtar kelime örtüşmesine dayalı getirim
- Temellendirilmiş sistem istemleri oluşturma
- Cihaz üzerinde tam bir RAG hattı çalıştırma

**Kod örnekleri:**

| Dil | Dosya |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Bölüm 5: Yapay Zekâ Ajanları Oluşturma

**Laboratuvar kılavuzu:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Yapay zekâ ajanı nedir? (ham bir LLM çağrısına kıyasla)
- kalıbı ve Microsoft Agent Framework `ChatAgent` sistemin
- Sistem talimatları, kişilikler ve çok turlu konuşmalar
- Yapılandırılmış çıktı (JSON) ajanlardan

**Kod örnekleri:**

| Dil | Dosya | Açıklama |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent Framework ile tek ajan |
| C# | `csharp/SingleAgent.cs` | Tek ajan (ChatAgent kalıbı) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Tek ajan (ChatAgent kalıbı) |

---

### Bölüm 6: Çok Ajanlı İş Akışları

**Laboratuvar kılavuzu:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Çok ajanlı hatlar: Araştırmacı → Yazar → Editör
- Sıralı düzenleme ve geri bildirim döngüleri
- Paylaşılan yapılandırma ve yapılandırılmış devirler
- Kendi çok ajanlı iş akışınızı tasarlama

**Kod örnekleri:**

| Dil | Dosya | Açıklama |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Üç ajanlı hat |
| C# | `csharp/MultiAgent.cs` | Üç ajanlı hat |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Üç ajanlı hat |

---

### Bölüm 7: Zava Creative Writer - Bitirme Uygulaması

**Laboratuvar kılavuzu:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- 4 özelleşmiş ajana sahip, üretim tarzı çok ajanlı uygulama
- Değerlendirici tarafından yönlendirilen geri bildirim döngüleriyle sıralı hat
- Akışlı çıktı, ürün kataloğu araması, yapılandırılmış JSON devirleri
- Python'da tam uygulama (FastAPI), JavaScript (Node.js CLI)ve C# (.NET konsolu)

**Kod örnekleri:**

| Dil | Dizin | Açıklama |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Düzenleyici içeren FastAPI web hizmeti |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI uygulaması |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 konsol uygulaması |

---

### Bölüm 8: Değerlendirme Odaklı Geliştirme

**Laboratuvar kılavuzu:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Altın veri kümelerini kullanarak yapay zekâ ajanları için sistematik bir değerlendirme çerçevesi oluşturma
- Kural tabanlı kontroller (uzunluk, anahtar kelime kapsamı, yasaklı terimler) + LLM-hakem puanlaması
- İstem varyantlarının yan yana karşılaştırılması ve toplu puan kartları
- Bölüm 7'deki Zava Editor ajanı kalıbını çevrimdışı bir test paketine genişletir
- Python, JavaScript ve C# öğrenim yolları

**Kod örnekleri:**

| Dil | Dosya | Açıklama |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Değerlendirme çerçevesi |
| C# | `csharp/AgentEvaluation.cs` | Değerlendirme çerçevesi |
| JavaScript | `javascript/foundry-local-eval.mjs` | Değerlendirme çerçevesi |

---

### Bölüm 9: Whisper ile Ses Deşifresi

**Laboratuvar kılavuzu:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Yerel olarak çalışan OpenAI Whisper ile konuşmayı metne dönüştürme
- Gizlilik öncelikli ses işleme - ses cihazınızdan asla ayrılmaz
- Python, JavaScript ve C# öğrenim yolları; JavaScript örneği yerel bir `AudioSession`
- Uygulamalı alıştırmalar için Zava temalı örnek ses dosyaları içerir

**Kod örnekleri:**

| Dil | Dosya | Açıklama |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper ile ses deşifresi |
| C# | `csharp/WhisperTranscription.cs` | Whisper ses transkripsiyonu |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper ses transkripsiyonu |

> **Not:** Örneklerde Whisper modelini indirmek ve yüklemek için Foundry Local SDK kullanılır, ardından yerel ses oturumları veya istemcileri kullanılarak transkripsiyon yapılır. Kullanılabilir Whisper takma adları için kataloğu kontrol edin. Model indirmek için internet erişimi gerekir; çıkarım yerel olarak çalışır.

---

### Bölüm 10: Özel veya Hugging Face Modellerini Kullanma

**Laboratuvar kılavuzu:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ONNX Runtime GenAI model builder kullanarak Hugging Face modellerini optimize edilmiş ONNX biçimine derleme
- Donanıma özgü derleme (CPU, NVIDIA GPU, DirectML, WebGPU) ve niceleme (int4, fp16, bf16)
- Foundry Local için sohbet şablonu yapılandırma dosyaları oluşturma
- Derlenmiş modelleri Foundry Local önbelleğine ekleme
- Özel modelleri CLI, REST API ve OpenAI SDK aracılığıyla çalıştırma
- Başvuru örneği: Qwen'i derleme/Qwen3-0.6B uçtan uca

---

### Bölüm 11: Yerel Modellerle Araç Çağrısı

**Laboratuvar kılavuzu:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Yerel modellerin harici işlevleri çağırmasını etkinleştirme (araç/işlev çağrısı)
- OpenAI işlev çağrısı biçimini kullanarak araç şemaları tanımlama
- Çok turlu araç çağrısı konuşma akışını işleme
- Araç çağrılarını yerel olarak yürütme ve sonuçları modele döndürme
- Araç çağrısını kullanmadan önce model özelliklerini kontrol etme
- Araç çağrısı için OpenAI uyumlu istemcileri kullanma

**Kod örnekleri:**

| Dil | Dosya | Açıklama |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Hava durumu araçlarıyla araç çağrısı/nüfus araçları |
| C# | `csharp/ToolCalling.cs` | .NET ile araç çağrısı |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | OpenAI istemcisiyle araç çağrısı |

---

### Bölüm 12: Zava Creative Writer için Web Kullanıcı Arayüzü Oluşturma

**Laboratuvar kılavuzu:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writer'a tarayıcı tabanlı bir ön uç ekleme
- Paylaşılan kullanıcı arayüzünü Python ile sunma (FastAPI), JavaScript (Node.js HTTP), ve C# (ASP.NET Core)
- Fetch API ve ReadableStream ile tarayıcıda akış hâlindeki NDJSON verilerini kullanma
- Canlı aracı durum rozetleri ve makale metninin gerçek zamanlı akışı

**Kod (paylaşılan kullanıcı arayüzü):**

| Dosya | Açıklama |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Sayfa düzeni |
| `zava-creative-writer-local/ui/style.css` | Stil |
| `zava-creative-writer-local/ui/app.js` | Akış okuyucu ve DOM güncelleme mantığı |

**Arka uç eklemeleri:**

| Dil | Dosya | Açıklama |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Statik kullanıcı arayüzünü sunacak şekilde güncellendi |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Düzenleyiciyi saran yeni HTTP sunucusu |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Yeni ASP.NET Core minimal API projesi |

---

### Bölüm 13: Atölye Tamamlandı

**Laboratuvar kılavuzu:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- 12 bölüm boyunca oluşturduğunuz her şeyin özeti
- Uygulamalarınızı genişletmek için ek fikirler
- Kaynaklara ve belgelere bağlantılar

---

## Proje Yapısı

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## Kaynaklar

| Kaynak | Bağlantı |
|----------|------|
| Foundry Local web sitesi | [foundrylocal.ai](https://foundrylocal.ai) |
| Model kataloğu | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Başlangıç kılavuzu | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK Başvurusu | [Microsoft Learn - SDK Başvurusu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Lisans

Bu proje şu lisansla lisanslanmıştır: [MIT lisansı](../../LICENSE).

---

**Keyifli geliştirmeler! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->