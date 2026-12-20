![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 4. bölüm: Foundry Local ile RAG uygulaması oluşturma

## Genel Bakış

Büyük Dil Modelleri güçlüdür, ancak yalnızca eğitim verilerinde bulunanları bilirler. **Getirme Destekli Üretim (RAG)** sorgu sırasında kendi belgelerinizden, veritabanlarınızdan veya bilgi tabanlarınızdan alınan ilgili bağlamı modele sağlayarak bu sorunu çözer.

Bu laboratuvarda, çalışan eksiksiz bir RAG işlem hattı oluşturacaksınız **tamamen cihazınızda** Foundry Local kullanarak. Bulut hizmeti yok, vektör veritabanı yok, gömme API'si yok; yalnızca yerel getirme ve yerel bir model.

## Öğrenme Hedefleri

Bu laboratuvarın sonunda şunları yapabileceksiniz:

- RAG'nin ne olduğunu ve yapay zekâ uygulamaları için neden önemli olduğunu açıklamak
- Metin belgelerinden yerel bir bilgi tabanı oluşturmak
- İlgili bağlamı bulmak için basit bir getirme işlevi uygulamak
- Modeli getirilen gerçek bilgilere dayandıran bir sistem istemi oluşturmak
- Getir → Zenginleştir → Üret işlem hattının tamamını cihazda çalıştırmak
- Basit anahtar sözcük getirme ile vektör araması arasındaki ödünleşimleri anlamak

---

## Ön Koşullar

- Tamamlayın: [3. bölüm: OpenAI ile Foundry Local SDK'yı kullanma](part3-sdk-and-apis.md)
- Foundry Local CLI yüklü ve `phi-3.5-mini` model indirilmiş olmalı

---

## Kavram: RAG Nedir?

RAG olmadan bir LLM yalnızca eğitim verilerinden yanıt verebilir; bu veriler güncel olmayabilir, eksik olabilir veya özel bilgilerinizi içermeyebilir:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

RAG ile önce **getirirsiniz** ilgili belgeleri, ardından **zenginleştirirsiniz** üretmeden önce istemi bu bağlamla **yanıtı** oluşturmak için:

![RAG İşlem Hattı](../../../translated_images/tr/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Temel fikir: **modelin yanıtı "bilmesi" gerekmez; yalnızca doğru belgeleri okuması yeterlidir.**

---

## Laboratuvar Alıştırmaları

### Alıştırma 1: Bilgi Tabanını Anlama

Kendi diliniz için RAG örneğini açın ve bilgi tabanını inceleyin:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Bilgi tabanı, şu alanları içeren basit bir sözlükler listesidir: `title` ve `content` alanları:

```python
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription..."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model..."
        ),
    },
    # ... more entries
]
```

Her girdi, tek bir konu hakkında odaklı bilgi parçası olan bir "parçayı" temsil eder.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Bilgi tabanı, aynı yapıyı kullanan bir nesne dizisidir:

```javascript
const KNOWLEDGE_BASE = [
  {
    title: "Foundry Local Overview",
    content:
      "Foundry Local brings the power of Azure AI Foundry to your local " +
      "device without requiring an Azure subscription...",
  },
  {
    title: "Supported Hardware",
    content:
      "Foundry Local automatically selects the best model variant for " +
      "your hardware...",
  },
  // ... more entries
];
```

</details>

<details>
<summary><b>💜 C#: <code>csharp/RagPipeline.cs</code></b></summary>

Bilgi tabanı, adlandırılmış demetlerden oluşan bir liste kullanır:

```csharp
private static readonly List<(string Title, string Content)> KnowledgeBase =
[
    ("Foundry Local Overview",
     "Foundry Local brings the power of Azure AI Foundry to your local " +
     "device without requiring an Azure subscription..."),

    ("Supported Hardware",
     "Foundry Local automatically selects the best model variant for " +
     "your hardware..."),

    // ... more entries
];
```

</details>

> **Gerçek bir uygulamada**, bilgi tabanı diskteki dosyalardan, bir veritabanından, arama dizininden veya API'den alınırdı. Bu laboratuvarda işleri basit tutmak için bellekteki bir listeyi kullanıyoruz.

---

### Alıştırma 2: Getirme İşlevini Anlama

Getirme adımı, kullanıcının sorusuyla en ilgili parçaları bulur. Bu örnek **anahtar sözcük örtüşmesi** kullanır; sorgudaki kaç sözcüğün her parçada da bulunduğunu sayar:

<details>
<summary><b>🐍 Python</b></summary>

```python
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to the query."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]
```

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```javascript
function retrieve(query, topK = 2) {
  const queryWords = new Set(query.toLowerCase().split(/\s+/));
  const scored = KNOWLEDGE_BASE.map((chunk) => {
    const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
    let overlap = 0;
    for (const w of queryWords) {
      if (chunkWords.has(w)) overlap++;
    }
    return { overlap, chunk };
  });
  scored.sort((a, b) => b.overlap - a.overlap);
  return scored.slice(0, topK).map((s) => s.chunk);
}
```

</details>

<details>
<summary><b>💜 C#</b></summary>

```csharp
private static List<(string Title, string Content)> Retrieve(string query, int topK = 2)
{
    var queryWords = new HashSet<string>(
        query.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));

    return KnowledgeBase
        .Select(chunk =>
        {
            var chunkWords = new HashSet<string>(
                chunk.Content.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));
            var overlap = queryWords.Intersect(chunkWords).Count();
            return (Overlap: overlap, Chunk: chunk);
        })
        .OrderByDescending(x => x.Overlap)
        .Take(topK)
        .Select(x => x.Chunk)
        .ToList();
}
```

</details>

**Nasıl çalışır?:**
1. Sorguyu tek tek sözcüklere ayırır
2. Her bilgi parçası için sorgudaki kaç sözcüğün o parçada bulunduğunu sayar
3. Örtüşme puanına göre sıralar (en yüksek puan ilk sırada)
4. En ilgili ilk-k parçayı döndürür

> **Ödünleşim:** Anahtar sözcük örtüşmesi basittir ancak sınırlıdır; eş anlamlıları veya anlamı kavramaz. Üretim RAG sistemleri genellikle **gömme vektörleri** ve **vektör veritabanı** kullanarak anlamsal arama yapar. Ancak anahtar sözcük örtüşmesi harika bir başlangıçtır ve ek bağımlılık gerektirmez.

---

### Alıştırma 3: Zenginleştirilmiş İstemi Anlama

Getirilen bağlam, modele gönderilmeden önce **sistem istemine** eklenir:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Temel tasarım kararları:
- **"YALNIZCA sağlanan bilgiler"** - modelin bağlamda bulunmayan gerçekleri uydurmasını önler
- **"Bağlam yeterli bilgi içermiyorsa bunu belirt"** - dürüstçe "Bilmiyorum" yanıtları verilmesini teşvik eder
- Bağlam, tüm yanıtları şekillendirmesi için sistem mesajına yerleştirilir

---

### Alıştırma 4: RAG İşlem Hattını Çalıştırma

Eksiksiz örneği çalıştırın:

**Python:**
```bash
cd python
python foundry-local-rag.py
```

**JavaScript:**
```bash
cd javascript
node foundry-local-rag.mjs
```

**C#:**
```bash
cd csharp
dotnet run rag
```

Yazdırılan üç öğe görmelisiniz:
1. **Sorulan** soru
2. **Getirilen bağlam** - bilgi tabanından seçilen parçalar
3. **Yanıt** - model tarafından yalnızca bu bağlam kullanılarak oluşturulur

Örnek çıktı:
```
Question: How do I install Foundry Local and what hardware does it support?

--- Retrieved Context ---
### Installation
On Windows install Foundry Local with: winget install Microsoft.FoundryLocal...

### Supported Hardware
Foundry Local automatically selects the best model variant for your hardware...
-------------------------

Answer: To install Foundry Local, you can use the following methods depending
on your operating system: On Windows, run `winget install Microsoft.FoundryLocal`.
On macOS, use `brew install microsoft/foundrylocal/foundrylocal`...
```

Model yanıtının **dayandırıldığına** dikkat edin: Yanıt getirilen bağlama dayanır ve yalnızca bilgi tabanı belgelerindeki gerçeklerden söz eder.

---

### Alıştırma 5: Deneyin ve Genişletin

Anlayışınızı derinleştirmek için şu değişiklikleri deneyin:

1. **Soruyu değiştirin** - bilgi tabanında OLAN ve OLMAYAN bir şey sorun:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Yanıt bağlamda yoksa model doğru şekilde "Bilmiyorum" diyor mu?

2. **Yeni bir bilgi parçası ekleyin** - yeni bir girişi şuraya ekleyin: `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Şimdi fiyatlandırma sorusunu yeniden sorun.

3. **Değiştirin `top_k`** - daha fazla veya daha az parça getirin:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Bağlam miktarı yanıt kalitesini nasıl etkiliyor?

4. **Temellendirme yönergesini kaldırın** - sistem istemini yalnızca "Yardımcı bir asistansın." olacak şekilde değiştirin ve modelin gerçekleri uydurmaya başlayıp başlamadığına bakın.

---

## Derinlemesine İnceleme: Cihaz Üzerinde Performans için RAG'yi İyileştirme

RAG'yi cihazda çalıştırmak, bulutta karşılaşmayacağınız kısıtlamalar getirir: sınırlı RAM, özel GPU olmaması (CPU/NPU yürütmesi)ve küçük bir model bağlam penceresi. Aşağıdaki tasarım kararları bu kısıtlamaları doğrudan ele alır ve Foundry Local ile oluşturulan üretim tarzı yerel RAG uygulamalarındaki örüntülere dayanır.

### Parçalama Stratejisi: Sabit Boyutlu Kayan Pencere

Parçalama (belgeleri parçalara ayırma), herhangi bir RAG sistemindeki en etkili kararlardan biridir. Cihaz üzerinde kullanım senaryoları için **örtüşmeli sabit boyutlu kayan pencere** önerilen başlangıç yöntemidir:

| Parametre | Önerilen Değer | Neden |
|-----------|------------------|-----|
| **Parça boyutu** | ~200 belirteç | Getirilen bağlamı derli toplu tutarak sistem istemi, konuşma geçmişi ve oluşturulan çıktı için Phi-3.5 Mini'nin bağlam penceresinde yer bırakır |
| **Örtüşme** | ~25 belirteç (12.5%) | Parça sınırlarındaki bilgi kaybını önler; bu, prosedürler ve adım adım talimatlar için önemlidir |
| **Belirteçleştirme** | Boşluklara göre bölme | Sıfır bağımlılık; belirteçleyici kitaplığı gerekmez. Tüm hesaplama bütçesi LLM'ye kalır |

Örtüşme, kayan pencere gibi çalışır: Her yeni parça bir öncekinin bittiği yerden 25 belirteç önce başlar; böylece parça sınırını aşan cümleler iki parçada da yer alır.

> **Diğer stratejiler neden uygun değil??**
> - **Cümle tabanlı bölme** öngörülemeyen parça boyutları üretir; bazı güvenlik prosedürleri bölünmesi uygun olmayan tek ve uzun cümlelerden oluşur
> - **Bölüm farkındalıklı bölme** (şu öğelere göre: `##` başlıklar) çok farklı boyutlarda parçalar oluşturur; bazıları fazla küçük, bazılarıysa modelin bağlam penceresi için fazla büyük olur
> - **Anlamsal parçalama** (gömme tabanlı konu algılama) en iyi getirme kalitesini sağlar, ancak Phi-3.5 Mini'nin yanında bellekte ikinci bir model gerektirir; 8-16 GB paylaşımlı belleğe sahip donanımlarda risklidir

### Getirmeyi İleri Taşıma: TF-IDF Vektörleri

Bu laboratuvardaki anahtar sözcük örtüşmesi yaklaşımı işe yarar; ancak bir gömme modeli eklemeden daha iyi getirme istiyorsanız, **TF-IDF (Terim Sıklığı-Ters Belge Sıklığı)** mükemmel bir orta yoldur:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF, her sözcüğün o parça içindeki önemine göre her parçayı sayısal bir vektöre dönüştürür *tüm parçalara kıyasla*. Sorgu sırasında soru da aynı şekilde vektörleştirilir ve kosinüs benzerliği kullanılarak karşılaştırılır. Bunu SQLite ve saf JavaScript/Python ile uygulayabilirsiniz; vektör veritabanı veya gömme API'si gerekmez.

> **Performans:** Sabit boyutlu parçalar üzerinde TF-IDF kosinüs benzerliğiyle getirme genellikle **~1 ms'de getirme**, sağlar; buna karşılık ~bir gömme modeli her sorguyu kodladığında bu süre 100-500 ms olur. 20'den fazla belgenin tamamı bir saniyeden kısa sürede parçalara ayrılıp dizine eklenebilir.

### Edge/Kısıtlı Cihazlar için Kompakt Mod

Kaynakları çok kısıtlı donanımlarda çalıştırırken (eski dizüstü bilgisayarlar, tabletler, saha cihazları)üç ayarı küçülterek kaynak kullanımını azaltabilirsiniz:

| Ayar | Standart Mod | Edge/Kompakt Mod |
|---------|--------------|-------------------|
| **Sistem istemi** | ~300 belirteç | ~80 belirteç |
| **Maksimum çıktı belirteci** | 1024 | 512 |
| **Getirilen parçalar (ilk-k)** | 5 | 3 |

Daha az parça getirilmesi, modelin işleyeceği bağlamı azaltarak gecikmeyi ve bellek baskısını düşürür. Daha kısa bir sistem istemi, bağlam penceresinin daha büyük bölümünü gerçek yanıt için serbest bırakır. Bağlam penceresindeki her belirtecin önemli olduğu cihazlarda bu ödünleşime değer.

### Bellekte Tek Model

Cihaz üzerindeki RAG için en önemli ilkelerden biri: **yalnızca bir modeli yüklü tutun**. Getirme için bir gömme modeli *ve* üretim için bir dil modeli kullanırsanız, sınırlı NPU/RAM kaynaklarını iki model arasında paylaştırırsınız. Hafif getirme yöntemleri (anahtar sözcük örtüşmesi, TF-IDF) bu sorunu tamamen ortadan kaldırır:

- LLM ile bellek için rekabet eden bir gömme modeli olmaz
- Daha hızlı soğuk başlatma: yüklenmesi gereken tek model vardır
- Öngörülebilir bellek kullanımı: LLM kullanılabilir tüm kaynakları alır
- 8 GB kadar az RAM'e sahip makinelerde çalışır

### Yerel Vektör Deposu Olarak SQLite

Küçük ve orta ölçekli belge koleksiyonları için (yüzlerce ila birkaç bin parça), **SQLite yeterince hızlıdır** kaba kuvvet kosinüs benzerliği araması için ve hiç altyapı gerektirmez:

- Tek bir `.db` diskteki dosya; sunucu işlemi veya yapılandırma gerekmez
- Tüm başlıca dil çalışma zamanlarıyla birlikte gelir (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Belge parçalarını TF-IDF vektörleriyle birlikte tek bir tabloda depolar
- Bu ölçekte Pinecone, Qdrant, Chroma veya FAISS gerekmez

### Performans Özeti

Bu tasarım tercihleri, tüketici donanımında hızlı yanıt veren RAG sağlar:

| Ölçüt | Cihaz Üzerindeki Performans |
|--------|----------------------|
| **Getirme gecikmesi** | ~1 ms (TF-IDF) ile ~5 ms (anahtar sözcük örtüşmesi) |
| **Veri alma hızı** | 20 belgenin parçalara ayrılıp dizine eklenmesi < 1 saniye |
| **Bellekteki modeller** | 1 (Yalnızca LLM; gömme modeli yok) |
| **Depolama ek yükü** | < SQLite'taki parçalar ve vektörler için 1 MB |
| **Soğuk başlatma** | Tek model yüklemesi; gömme çalışma zamanı başlatılmaz |
| **En düşük donanım gereksinimi** | 8 GB RAM, yalnızca CPU (GPU gerekmez) |

> **Ne zaman yükseltmeli?:** Yüzlerce uzun belgeye, karma içerik türlerine (tablolara, koda, düzyazıya)ölçeklenirseniz veya sorguları anlamsal olarak anlamanız gerekirse, bir gömme modeli eklemeyi ve vektör benzerliği aramasına geçmeyi düşünün. Odaklanmış belge kümelerine sahip çoğu cihaz üzeri kullanım senaryosunda TF-IDF + SQLite, en az kaynak kullanımıyla mükemmel sonuçlar verir.

---

## Temel Kavramlar

| Kavram | Açıklama |
|---------|-------------|
| **Getirme** | Kullanıcının sorgusuna göre bilgi tabanından ilgili belgeleri bulma |
| **Zenginleştirme** | Getirilen belgeleri bağlam olarak isteme ekleme |
| **Üretim** | LLM, sağlanan bağlama dayalı bir yanıt üretir |
| **Parçalama** | Büyük belgeleri daha küçük, odaklı parçalara ayırma |
| **Temellendirme** | Modeli yalnızca sağlanan bağlamı kullanacak şekilde kısıtlama (halüsinasyonları azaltır) |
| **İlk-k** | Getirilecek en ilgili parça sayısı |

---

## Üretimde RAG ve Bu Laboratuvar

| Özellik | Bu Laboratuvar | Cihaz Üzerinde İyileştirilmiş | Bulut Üretimi |
|--------|----------|--------------------|-----------------|
| **Bilgi tabanı** | Bellek içi liste | Diskteki dosyalar, SQLite | Veritabanı, arama dizini |
| **Getirme** | Anahtar sözcük örtüşmesi | TF-IDF + kosinüs benzerliği | Vektör gömmeleri + benzerlik araması |
| **Gömme** | Gerekmez | Gerekmez; TF-IDF vektörleri | Gömme modeli (yerel veya bulut) |
| **Vektör deposu** | Gerekmez | SQLite (tek `.db` dosya) | FAISS, Chroma, Azure AI Search vb. |
| **Parçalama** | El ile | Sabit boyutlu kayan pencere (~200 belirteç, 25 belirteç örtüşme) | Anlamsal veya özyinelemeli parçalama |
| **Bellekteki modeller** | 1 (LLM) | 1 (LLM) | 2+ (gömme + LLM) |
| **Getirme gecikmesi** | ~5ms | ~1ms | ~100-500ms |
| **Ölçek** | 5 belge | Yüzlerce belge | Milyonlarca belge |

Burada öğrendiğiniz kalıplar (getirme, zenginleştirme, üretme) her ölçekte aynıdır. Getirme yöntemi gelişir, ancak genel mimari aynı kalır. Ortadaki sütun, hafif tekniklerle cihaz üzerinde nelerin mümkün olduğunu gösterir. Bu, genellikle bulut ölçeğini gizlilik, çevrimdışı kullanım olanağı ve harici hizmetlere sıfır gecikme karşılığında bıraktığınız yerel uygulamalar için ideal noktadır.

---

## Önemli Çıkarımlar

| Kavram | Öğrendikleriniz |
|---------|------------------|
| RAG kalıbı | Getir + Zenginleştir + Üret: modele doğru bağlamı sağlayın; böylece verilerinizle ilgili soruları yanıtlayabilir |
| Cihaz üzerinde | Her şey, bulut API’leri veya vektör veritabanı abonelikleri olmadan yerel olarak çalışır |
| Temellendirme yönergeleri | Halüsinasyonları önlemek için sistem istemindeki kısıtlamalar kritik önem taşır |
| Anahtar kelime örtüşmesi | Getirme için basit ama etkili bir başlangıç noktası |
| TF-IDF + SQLite | Gömme modeli gerektirmeden getirme işlemini 1ms’nin altında tutan hafif bir yükseltme yolu |
| Bellekte tek model | Kısıtlı donanımlarda LLM’nin yanında bir gömme modeli yüklemekten kaçının |
| Parça boyutu | Üst üste bindirmeyle birlikte yaklaşık 200 token kullanmak, getirme hassasiyeti ile bağlam penceresi verimliliğini dengeler |
| Uç/kompakt mod | Kısıtlı kaynaklara sahip cihazlarda daha az parça ve daha kısa istemler kullanın |
| Evrensel kalıp | Aynı RAG mimarisi her türlü veri kaynağıyla çalışır: belgeler, veritabanları, API’ler veya vikiler |

> **Tamamen cihaz üzerinde çalışan bir RAG uygulamasını görmek?** mi istiyorsunuz? Göz atın: [Gas Field Local RAG](https://github.com/leestott/local-rag), gerçek dünyadan bir belge kolemesiyle bu optimizasyon kalıplarını gösteren, Foundry Local ve Phi-3.5 Mini ile oluşturulmuş üretim kalitesinde çevrimdışı bir RAG aracısı.

---

## Sonraki Adımlar

Şu bölüme geçin: [Bölüm 5: Yapay Zekâ Aracıları Oluşturma](part5-single-agents.md) Microsoft Agent Framework kullanarak kişilikler, yönergeler ve çok turlu konuşmalarla akıllı aracıların nasıl oluşturulacağını öğrenmek için.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->