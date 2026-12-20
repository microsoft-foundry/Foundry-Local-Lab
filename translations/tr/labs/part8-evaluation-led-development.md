![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bölüm 8: Foundry Local ile Değerlendirme Odaklı Geliştirme

> **Amaç:** Yapay zekâ aracılarınızı sistematik olarak sınayıp puanlayan bir değerlendirme çerçevesi oluşturun. Test edilen aracı ve hakem olarak aynı yerel modeli kullanın; böylece yayımlamadan önce istemleri güvenle yineleyebilirsiniz.

## Değerlendirme Odaklı Geliştirme Neden Önemli?

Yapay zekâ aracı oluştururken “oldukça doğru görünüyor” yeterli değildir. **Değerlendirme odaklı geliştirme** aracı çıktılarını kod gibi ele alır: önce testleri yazarsınız, kaliteyi ölçersiniz ve yalnızca puanlar bir eşiği karşıladığında yayımlarsınız.

Zava Creative Writer (Bölüm 7), **Editör aracısı** zaten hafif bir değerlendirici görevi görüyor; KABUL ET veya YENİDEN DÜZENLE kararı veriyor. Bu laboratuvar, bu yaklaşımı herhangi bir aracıya veya işlem hattına uygulayabileceğiniz, tekrarlanabilir bir değerlendirme çerçevesine dönüştürüyor.

| Sorun | Çözüm |
|---------|----------|
| İstem değişiklikleri kaliteyi fark ettirmeden bozabilir | **Altın veri kümesi** gerilemeleri yakalar |
| “Tek bir örnekte çalışıyor” yanılgısı | **Birden fazla test durumu** uç durumları ortaya çıkarır |
| Öznel kalite değerlendirmesi | **Kural tabanlı + LLM-as-judge puanlaması** sayısal sonuçlar sağlar |
| İstem varyantlarını karşılaştırmanın yolu yok | **Yan yana değerlendirme çalıştırmaları** toplu puanlarla |

---

## Temel Kavramlar

### 1. Altın Veri Kümeleri

Bir **altın veri kümesi** beklenen çıktıları bilinen, özenle seçilmiş bir test durumu kümesidir. Her test durumu şunları içerir:

- **Girdi**: Aracıya gönderilecek istem veya soru
- **Beklenen çıktı**: Doğru ya da kaliteli bir yanıtın içermesi gerekenler (anahtar kelimeler, yapı, olgular)
- **Kategori**: Raporlama için gruplandırma (ör. “olgusal doğruluk”, “üslup”, “eksiksizlik”)

### 2. Kural Tabanlı Denetimler

LLM gerektirmeyen hızlı ve deterministik denetimler:

| Denetim | Ne Ölçer |
|-------|--------------|
| **Uzunluk sınırları** | Yanıt çok kısa değil (özensiz) veya çok uzun değil (gevezelik eden) |
| **Gerekli anahtar kelimeler** | Yanıtta beklenen terimlerden veya varlıklardan söz edilir |
| **Biçim doğrulama** | JSON ayrıştırılabilir, Markdown başlıkları mevcut |
| **Yasaklı içerik** | Uydurma marka adları yok, rakiplerden söz edilmiyor |

### 3. LLM-as-judge

Kendi çıktılarını puanlamak için **aynı yerel modeli** kullanın (veya farklı bir istem varyantının çıktılarını). Hakeme şunlar verilir:

- Özgün soru
- Aracının yanıtı
- Puanlama ölçütleri

Ardından yapılandırılmış bir puan döndürür. Bu, Bölüm 7'deki Editör yaklaşımını yansıtır; ancak sistematik biçimde bir test paketi genelinde uygulanır.

### 4. Değerlendirme Odaklı Yineleme Döngüsü

![Değerlendirme odaklı yineleme döngüsü](../../../images/eval-loop-flowchart.svg)

---

## Ön Koşullar

| Gereksinim | Ayrıntılar |
|-------------|---------|
| **Foundry Local SDK** | Örnekler doğrudan SDK'yı kullanır; Foundry Local CLI'yi yüklemek isteğe bağlıdır. Örnekler modeli `phi-3.5-mini` önceden önbelleğe alınmamışsa indirir; bu nedenle ilk çalıştırmada internet erişimi ve yeterli disk alanı bulunduğundan emin olun. |
| **Desteklenen platform** | Windows 11, sürüm 24H2 (derleme 26100) veya üzeri; SDK, desteklenen mimarilerde macOS ve Linux'u da destekler. Platform ayrıntıları için bkz. [Foundry Local SDK başvurusu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) . |
| **Dil çalışma zamanı** | Seçtiğiniz iz için uygun çalışma zamanını kullanın: **Python 3.11–3.14**, **Node.js 22 veya üzeri**, veya **.NET 10 SDK**. |
| **Tamamlanan** | [Bölüm 5: Tekil Aracılar](part5-single-agents.md) ve [Bölüm 6: Çok Aracılı İş Akışları](part6-multi-agent-workflows.md) |

---

## Laboratuvar Alıştırmaları

### Alıştırma 1 - Değerlendirme Çerçevesini Çalıştırma

Atölye, Foundry Local aracısını Zava Kendin Yap ile ilgili sorulardan oluşan bir altın veri kümesine göre sınayan eksiksiz bir değerlendirme örneği içerir.

<details>
<summary><strong>🐍 Python</strong></summary>

**Kurulum:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Çalıştırma:**
```bash
python foundry-local-eval.py
```

**Ne olur?:**
1. Foundry Local'a bağlanır ve modeli yükler
2. 5 test durumundan oluşan bir altın veri kümesi tanımlar (Zava ürünleriyle ilgili sorular)
3. Her test durumunda iki istem varyantı çalıştırır
4. Her yanıtı şu yöntemle puanlar: **kural tabanlı denetimler** (uzunluk, anahtar kelimeler, biçim)
5. Her yanıtı şu yöntemle puanlar: **LLM-as-judge** (aynı model kaliteyi 1-5 arasında puanlar)
6. İki istem varyantını karşılaştıran bir puan kartı yazdırır

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Kurulum:**
```bash
cd javascript
npm install
```

**Çalıştırma:**
```bash
node foundry-local-eval.mjs
```

**Aynı değerlendirme işlem hattı:** altın veri kümesi, iki istem çalıştırması, kural tabanlı + LLM puanlaması, puan kartı.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Kurulum:**
```bash
cd csharp
dotnet restore
```

**Çalıştırma:**
```bash
dotnet run eval
```

**Aynı değerlendirme işlem hattı:** altın veri kümesi, iki istem çalıştırması, kural tabanlı + LLM puanlaması, puan kartı.

</details>

---

### Alıştırma 2 - Altın Veri Kümesini Anlama

Değerlendirme örneğinde tanımlanan test durumlarını inceleyin. Her test durumunda şunlar bulunur:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Üzerinde düşünülmesi gereken sorular:**
1. Beklenen değerler neden tam cümleler yerine **anahtar kelimelerdir** ?
2. Güvenilir bir değerlendirme için kaç test durumuna ihtiyacınız var?
3. Kendi uygulamanız için hangi kategorileri eklersiniz?

---

### Alıştırma 3 - Kural Tabanlı Puanlama ile LLM-as-judge Puanlamasını Anlama

Değerlendirme çerçevesi **iki puanlama katmanı**:

#### Kural Tabanlı Denetimler (hızlı, deterministik)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM-as-judge (incelikli, nitel)

kullanır. Aynı yerel model, yapılandırılmış bir değerlendirme ölçütüyle hakem görevi görür:

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Üzerinde düşünülmesi gereken sorular:**
1. Hangi durumlarda kural tabanlı denetimlere LLM-as-judge'dan daha çok güvenirsiniz?
2. Bir model kendi çıktısını güvenilir biçimde değerlendirebilir mi? Sınırlamaları nelerdir?
3. Bu, Bölüm 7'deki Editör aracısı yaklaşımıyla nasıl karşılaştırılır?

---

### Alıştırma 4 - İstem Varyantlarını Karşılaştırma

Örnek, **iki istem varyantını** aynı test durumlarında çalıştırır:

| Varyant | Sistem İstemi Tarzı |
|---------|-------------------|
| **Temel** | Genel: “Yardımcı bir asistansın” |
| **Uzmanlaşmış** | Ayrıntılı: “Belirli ürünler öneren ve adım adım rehberlik sunan bir Zava Kendin Yap uzmanısın” |

Çalıştırdıktan sonra aşağıdakine benzer bir puan kartı görürsünüz:

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

Bu sayılar örnek niteliğindedir; beklenen sonuçlar değildir. Hakem, istenen nesne yerine 1 ile 5 arasında bir JSON sayısı döndürürse örnekler puanı gerekçe olmadan kaydeder. Tek bir etiketli puan içeren veya ilk satırında puan bulunan JSON dışı bir yanıtı da işaretlerler. Diğer geçersiz yanıtlar, puan uydurmak yerine değerlendirmeyi durdurur. Bir çalıştırmanın tamamlanması, sonraki bir çalıştırmanın biteceğini veya aynı puanları üreteceğini garanti etmez. Puanlar olgusal doğruluğun kanıtı değildir; bu nedenle yanıtları inceleyin ve güvenilir kaynaklarla karşılaştırın.

**Alıştırmalar:**
1. Değerlendirmeyi çalıştırın ve her varyantın puanlarını not edin
2. Uzmanlaşmış istemi daha da belirgin hâle getirecek şekilde değiştirin. Puan yükseliyor mu?
3. Üçüncü bir istem varyantı ekleyin ve üçünü karşılaştırın.
4. Model takma adını değiştirmeyi deneyin (ör. `phi-4-mini` ile karşılaştırıldığında `phi-3.5-mini`) ve sonuçları karşılaştırın.

---

### Alıştırma 5 - Değerlendirmeyi Kendi Aracınıza Uygulama

Değerlendirme çerçevesini kendi aracılarınız için bir şablon olarak kullanın:

1. **Altın veri kümenizi tanımlayın**: beklenen anahtar kelimelerle 5 ila 10 test durumu yazın.
2. **Sistem isteminizi yazın**: sınamak istediğiniz aracı yönergelerini oluşturun.
3. **Değerlendirmeyi çalıştırın**: başlangıç puanlarını alın.
4. **Yineleyin**: istemi düzenleyin, yeniden çalıştırın ve karşılaştırın.
5. **Bir eşik belirleyin**: ör. “birleşik puan 0,75'in altındaysa yayımlamayın”.

---

### Alıştırma 6 - Zava Editör Yaklaşımıyla Bağlantı

Zava Creative Writer'ın Editör aracısına geri dönüp bakın (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Bu, **aynı kavramdır** Bölüm 8'deki LLM-as-judge yaklaşımıyla; ancak çevrimdışı bir test paketi yerine üretim işlem hattına gömülüdür. Her iki yaklaşım da:

- Modelden yapılandırılmış JSON çıktısı kullanır.
- Sistem isteminde tanımlanan kalite ölçütlerini uygular.
- Geçti/kaldı kararı verir.

**Fark şu::** Editör üretimde çalışır (her istekte). Değerlendirme çerçevesi ise geliştirme sırasında çalışır (yayımlamadan önce).

---

## Temel Çıkarımlar

| Kavram | Çıkarım |
|---------|----------|
| **Altın veri kümeleri** | Test durumlarını erkenden özenle seçin; bunlar yapay zekâ için gerileme testlerinizdir |
| **Kural tabanlı denetimler** | Hızlı ve deterministiktir; belirgin hataları yakalar (uzunluk, anahtar kelimeler, biçim) |
| **LLM-as-judge** | Aynı yerel modeli kullanarak incelikli kalite puanlaması |
| **İstem karşılaştırması** | En iyisini seçmek için aynı test paketinde birden fazla varyant çalıştırın |
| **Cihaz üzerinde çalışmanın avantajı** | Tüm değerlendirme çalıştırmaları yerel olarak yapılır: API maliyeti yok, hız sınırı yok, veriler makinenizden çıkmaz |
| **Yayımlamadan önce değerlendirme** | Kalite eşikleri belirleyin ve sürüm yayımlamayı değerlendirme puanlarına bağlayın |

---

## Sonraki Adımlar

- **Ölçeği büyütün**: Altın veri kümenize daha fazla test durumu ve kategori ekleyin.
- **Otomatikleştirin**: Değerlendirmeyi CI/CD işlem hattınıza entegre edin.
- **Gelişmiş hakemler**: Daha küçük bir modelin çıktısını sınarken hakem olarak daha büyük bir model kullanın.
- **Zaman içindeki değişimi izleyin**: İstem ve model sürümleri arasındaki karşılaştırmalar için değerlendirme sonuçlarını kaydedin.

---

## Sonraki Laboratuvar

Şununla devam edin: [Bölüm 9: Whisper ile Ses Dökümü](part9-whisper-voice-transcription.md) Foundry Local SDK'yı kullanarak cihaz üzerinde konuşmayı metne dönüştürmeyi keşfetmek için.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->