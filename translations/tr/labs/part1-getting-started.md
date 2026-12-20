# Bölüm 1: Foundry Local ile Başlangıç

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Foundry Local Nedir?

[Foundry Local](https://foundrylocal.ai) yapay zekâ modellerini çalıştırmanızı sağlar **doğrudan bilgisayarınızda**, Azure aboneliği olmadan. İlk model ve yürütme sağlayıcısı indirmeleri için internet bağlantısı gerekir; kurulumdan sonra çıkarım yerel olarak gerçekleştirilir. Şunları yapar:

- **Modelleri yerel olarak indirir ve çalıştırır** donanım optimizasyonunu otomatik olarak yaparak (GPU, CPU veya NPU)
- **OpenAI ile uyumlu bir API sunar** böylece alışık olduğunuz SDK’ları ve araçları kullanabilirsiniz
- **Azure aboneliği gerektirmez** veya kayıt olmanızı istemez; yalnızca yükleyin ve geliştirmeye başlayın

Bunu, tamamen kendi makinenizde çalışan kişisel bir yapay zekânız olması gibi düşünebilirsiniz.

## Öğrenme Hedefleri

Bu laboratuvarın sonunda şunları yapabileceksiniz:

- Foundry Local CLI’ı işletim sisteminize yüklemek
- Model takma adlarının ne olduğunu ve nasıl çalıştığını anlamak
- İlk yerel yapay zekâ modelinizi indirip çalıştırmak
- Komut satırından yerel bir modele sohbet mesajı göndermek
- Yerel ve bulutta barındırılan yapay zekâ modelleri arasındaki farkı anlamak

---

## Ön Koşullar

### Sistem Gereksinimleri

| Gereksinim | Minimum | Önerilen |
|-------------|---------|-------------|
| **RAM** | Modele göre değişir | Atölye örnekleri için en az 8 GB |
| **Disk alanı** | Modele ve yürütme sağlayıcısına göre değişir | Atölye indirmeleri için 10 GB boş alan |
| **CPU / GPU / NPU** | Desteklenen bir cihaz ve yürütme sağlayıcısı | Cihazınızla ilgili [donanım yönergelerine](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) göz atın |
| **İşletim sistemi** | Windows, Apple silicon üzerinde macOS veya desteklenen Linux dağıtımları | Bkz. [platform bilgileri](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Not:** Bir takma ad, donanımınız için kullanılabilir bir varyantı seçer. Kullanılabilir CPU, GPU ve NPU sağlayıcıları cihazınıza, sürücülerinize ve modele bağlıdır.

### Foundry Local CLI’ı Yükleme

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Kullanılabilir Linux paketleri ve platform gereksinimleri için [Foundry Local sürümlerine](https://github.com/microsoft/Foundry-Local/releases) göz atın.

Kurulumu doğrulayın:
```bash
foundry --version
```

---

## Laboratuvar Alıştırmaları

### Alıştırma 1: Kullanılabilir Modelleri Keşfetme

Foundry Local, önceden optimize edilmiş açık kaynaklı modellerden oluşan bir katalog içerir. Modelleri listeleyin:

```bash
foundry model list
```

Katalogda aşağıdaki gibi sohbet modelleri bulunur: `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` ve `qwen3-0.6b`, ayrıca aşağıdaki gibi konuşma modelleri de bulunur: `whisper-base` ve `whisper-large-v3-turbo`Geçerli kataloğu incelemek için `foundry model info <alias>` ve `foundry model list --variants` komutlarını kullanın. Kullanılabilirlik, indirme boyutu ve desteklenen özellikler modele göre değişir.

> **Model takma adı nedir?** Örneğin `phi-3.5-mini` gibi bir takma ad, kısa bir model adıdır. Foundry Local, donanımınız için kullanılabilir bir varyant seçer; belirli bir cihaza ihtiyacınız varsa varyant kimliği belirtin.

### Alıştırma 2: İlk Modelinizi Çalıştırma

Bir modeli indirip etkileşimli olarak sohbet etmeye başlayın:

```bash
foundry run phi-3.5-mini
```

Bu komutu ilk çalıştırışınızda Foundry Local şunları yapar:
1. Donanımınızı algılar
2. En uygun model varyantını indirir (bu işlem birkaç dakika sürebilir)
3. Modeli belleğe yükler
4. Etkileşimli bir sohbet oturumu başlatır

Modele bazı sorular sormayı deneyin:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Çıkmak için `exit` yazın veya `Ctrl+C` tuşuna basın.

### Alıştırma 3: Bir Modeli Önceden İndirme

Sohbet başlatmadan model indirmek istiyorsanız:

```bash
foundry model download phi-3.5-mini
```

Makinenize önceden indirilmiş modelleri kontrol edin:

```bash
foundry cache list
```

### Alıştırma 4: Mimarinin Nasıl Çalıştığını Anlama

SDK, uygulamanızda çıkarım gerçekleştirebilir veya isteğe bağlı bir **yerel HTTP hizmeti** ve OpenAI ile uyumlu bir REST API sunabilir. Bu atölyedeki hizmet tabanlı örneklerde:

1. İstemciniz HTTP erişimine ihtiyaç duyduğunda yerel hizmeti başlatın.
2. Bir bağlantı noktası varsaymak yerine hizmetin uç noktasını bulun. CLI hizmeti için `foundry server status` komutunu, SDK tarafından yönetilen bir hizmet içinse SDK’nın uç nokta bilgilerini kullanın.
3. Bu uç noktaya istek göndermek için uyumlu bir istemci kitaplığı kullanın.

![Foundry Local Mimarisi](../../../translated_images/tr/part1-architecture.f6887b84d23f9e1d.webp)

> **Önemli:** Yerel bir hizmet dinamik veya yapılandırılmış bir bağlantı noktası kullanabilir. İstek göndermeden önce geçerli uç noktasını kontrol edin; örneklerdeki bağlantı noktasının makinenizde de aynı olduğunu varsaymayın.

---

## Önemli Çıkarımlar

| Kavram | Öğrendikleriniz |
|---------|------------------|
| Cihaz üzerinde yapay zekâ | Çıkarım cihazınızda gerçekleştirilir; ilk model ve sağlayıcı indirmeleri için internet erişimi gerekir |
| Model takma adları | gibi takma adlar `phi-3.5-mini` donanımınız için en uygun varyantı otomatik olarak seçer |
| Hizmet bağlantı noktaları | Bir bağlantı noktası varsaymak yerine hizmetin uç noktasını kontrol edin |
| CLI ve SDK | CLI’ı (`foundry run`) veya SDK’yı kullanın; SDK’nın HTTP hizmeti isteğe bağlıdır |

---

## Sonraki Adımlar

Devam ederek [Bölüm 2: Foundry Local SDK’sına Derinlemesine Bakış](part2-foundry-local-sdk.md) modelleri, hizmetleri ve önbelleğe almayı programatik olarak yönetmek için SDK API’sinde uzmanlaşın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->