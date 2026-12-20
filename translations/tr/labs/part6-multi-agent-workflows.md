![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bölüm 6&#58; Çok Etmenli İş Akışları

> **Amaç:** Uzmanlaşmış etmenleri yerel ve sıralı bir iş akışında birleştirin ve bilgilerin aralarında nasıl aktarıldığını anlayın&#46;

## Neden Çok Etmenli?

5&#46; Bölümde tek bir etkene bir rol verdiniz&#46; Çok etmenli bir iş akışı, daha büyük bir görevi daha küçük rollere böler&#58; örneğin bir etmen notlar önerir, diğeri taslak yazar, üçüncüsü de gözden geçirir&#46;

Bu ayrım her adımı incelemeyi kolaylaştırır, ancak sonuçları kendiliğinden doğru hâle getirmez&#46; Her etmen hataları yineleyebilir veya yeni hatalar ekleyebilir; bu nedenle önemli iddiaları güvenilir kaynaklarla doğrulayın&#46;

![Çok Etmenli İş Akışı](../../../translated_images/tr/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Desen | Açıklama |
|---------|-------------|
| Sıralı | Bir adımın çıktısı sonraki adımın girdisi olur&#46; |
| Geri bildirim döngüsü | Değerlendiricinin geri bildirimi, bir durdurma kuralına tabi olarak yeniden düzenlemeyi tetikler&#46; |
| Paylaşılan model | Etmenler aynı yerel modeli veya uç noktayı, ancak farklı talimatlarla kullanır&#46; Bu, konuşma geçmişlerinin otomatik olarak paylaşılacağı anlamına gelmez&#46; |
| Yapılandırılmış devir | JSON nesnesi gibi doğrulanmış bir yapı, çıktıların işlenmesini kolaylaştırabilir&#46; |

---

## Alıştırmalar

### Alıştırma 1 &#45; Çok Etmenli İşlem Hattını Çalıştırın

Örneklerde Araştırmacı → Yazar → Editör sıralaması kullanılır&#46; Bir dil seçin ve deponun kök dizininden örneğin tamamını çalıştırın&#46; İlk model ve yürütme sağlayıcısı indirmeleri zaman alabilir&#46;

<details>
<summary><strong>🐍 Python</strong></summary>

Python 3&#46;11–3&#46;14 ile atölye ortamını kurun&#58;

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

macOS veya Linux&#39;ta&#58;

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Okuyun [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py)&#46; Bu, tek bir `Agent` kullanarak üç Agent Framework `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Okuyun [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs)&#46; Microsoft Agent Framework yerine örnekte elle yazılmış `ChatAgent`uygulamasının üç örneğini kullanır&#46; Örnekler, yerel hizmeti hedefleyen bir OpenAI istemcisini paylaşır; bu çok etmenli sarmalayıcı konuşma geçmişini saklamaz&#46;

Atölyenin `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Okuyun [`MultiAgent.cs`](../../../csharp/MultiAgent.cs)&#46; Yerel bir OpenAI sohbet istemcisinden üç Agent Framework etmeni oluşturmak için `AsAIAgent()` kullanır&#46; Proje &#46;NET 10&#39;u hedefler&#46;

</details>

**Beklenen sonuç:** Program araştırma notlarını, bir taslağı ve editoryal bir kararı yazdırır&#46; Python örneği `phi-4-mini`kullanır; JavaScript ve C# örnekleri ise `phi-3.5-mini`kullanır&#46; Çıktı ve model kullanılabilirliği değişiklik gösterebilir&#46; Gerekirse kullanılabilir başka bir sohbet diğer adı seçin&#46;

### Alıştırma 2 &#45; Devirleri İzleyin

Örneğinizdeki şu üç çağrıyı bulun ve verileri izleyin&#58;

1. “ **Araştırmacı** konuyu alır ve notlar üretir&#46;
2. “ **Yazar** bu notları alır ve bir makale taslağı hazırlar&#46;
3. “ **Editör** hem notları hem de taslağı alır ve bir karar üretir&#46;

Python ve JavaScript&#39;te devirlerde önceki sonucun `.text`özelliği kullanılır; C# dönen yanıt nesnelerini sonraki isteme yerleştirir&#46; Kod her etmeni açıkça sırayla çağırır&#46; Python ve C# Agent Framework **etmenlerini**, kullansa da bu üç örnekten hiçbiri Agent Framework iş akışı oluşturmaz&#58; sıralama, uygulama kodunda elle yazılmıştır&#46;

**Beklenen sonuç:** Her etmenin tam olarak hangi metni aldığını belirleyebilirsiniz&#46; Bu örneklerde Araştırmacının web arama aracı yoktur&#58; “araştırması” doğrulanmış kanıt değil, modelin mevcut bilgisinden üretilir&#46; Editör taslağı notlarla karşılaştırabilir, ancak notların doğruluğunu bağımsız olarak saptayamaz&#46;

> **İpucu:** “ `ACCEPT` ” veya “ `REVISE` ” kararı burada yalnızca üretilmiş bir metindir&#46; Örnekler bunu yazdırır; metni ayrıştırmaz, yeniden denemez veya yayın kurallarını uygulamaz&#46;

### Alıştırma 3 &#45; Dördüncü Bir Etmen Ekleyin

Seçtiğiniz örneğin bir kopyasını genişletip editör çağrısından sonra bir başlık yazarı ekleyin&#46; Üç farklı başlık önermesini söyleyen talimatlar verin ve taslağı bu etkene aktarın&#46; Mevcut etmenlerle aynı oluşturma düzenini kullanın&#58; Python&#39;da `Agent(client=client, ...)`, JavaScript&#39;te `new ChatAgent({ client, modelId: model.id, ... })`veya C&#39;de# `chatClient.AsAIAgent(...)`.

Editörün kararı yazdırıldıktan sonra, temizlikten önce ilgili örneği ekleyin&#46; Bu parçacıklar örneklerde zaten oluşturulmuş değişkenleri kullanır; tek başlarına çalıştırılabilen programlar değildir&#46;

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Parçacığı mevcut `try` bloğunun içinde tutun; böylece istemci açık kalır&#46;

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Beklenen sonuç:** Yeni adım, taslağa dayalı başlık önerilerini yazdırır&#46; Mevcut sıralamada bu adım, editörün kararından bağımsız olarak çalışır&#46; Yalnızca kabul edildiğinde çalışmasını istiyorsanız, metinsel bir kararın güvenilir olduğunu varsaymak yerine bu kararı açıkça uygulayın ve doğrulayın&#46;

Bunun yerine, iddiaları sağlanan notlarla karşılaştıran bir “bilgi denetleyicisi” ekleyebilirsiniz&#46; Bağımsız ve güvenilir kaynaklara erişimi yoksa onu bir **tutarlılık denetleyicisi** olarak tanımlayın&#46;

### Alıştırma 4 &#45; Bir İş Akışı Tasarlayın

Kod yazmadan önce bir alan seçin ve her rolün girdileriyle çıktılarını açıklayın&#58;

| Alan | Örnek sıralama |
|--------|------------------|
| Kod incelemesi | Çözümleyici → İnceleyici → Özetleyici |
| Müşteri desteği | Sınıflandırıcı → Yanıtlayıcı → Kalite denetleyicisi |
| Eğitim | Sınav hazırlayıcı → Yanıtlayıcı → Notlandırıcı |
| Veri analizi | Yorumlayıcı → Analist → Raporlayıcı |

1. Üç rol ve talimatlarını tanımlayın&#46;
2. Her adıma hangi bilgilerin aktarılacağına ve yanıt eksikse ne yapılacağına karar verin&#46;
3. Diliniz için örneği kullanarak sıralı bir sürüm uygulayın&#46;
4. İsteğe bağlı olarak, en fazla deneme sayısı ve sınıra ulaşıldığında ne olacağını belirten bir geri bildirim döngüsü ekleyin&#46;

**Beklenen sonuç:** Çağrıların sırasını, her rolün aldığı bağlamı ve iş akışının ne zaman durduğunu açıklayabilirsiniz&#46; Geri bildirim döngüsü eklemek bir genişletmedir; örnekte zaten bulunan bir özellik değildir&#46;

---

## Düzenleme Desenleri

### Sıralı İşlem Hattı

![Sıralı İşlem Hattı](../../../translated_images/tr/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Sıralı bir işlem hattında her aşama bir önceki aşamadan sonra çalışır&#46; Her devir incelenebildiğinden hata ayıklamak kolaydır&#46;

### Geri Bildirim Döngüsü

![Geri Bildirim Döngüsü](../../../translated_images/tr/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Bir inceleyici yeni bir deneme isteyebilir&#46; Açık bir karar, deneme sınırı ve hata işleme uygulayın; yalnızca modelin kararına güvenmek sağlam bir denetim mekanizması değildir&#46;

### Paylaşılan Bağlam

![Paylaşılan Bağlam](../../../translated_images/tr/part6-shared-context.63704188ab4995e4.webp)

Paylaşılan bir istemci veya model kurulum işini azaltır, ancak kendi başına konuşma geçmişini paylaşmaz&#46; Örnekler notları ve taslağı istemlerde açıkça aktarır&#46; Daha büyük işlem hatları için [Agent Framework sıralı düzenlemesi](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) iş akışı oluşturucuları sağlar; konuşma aktarımları elle yazılmış bu istemlerden farklıdır&#46; Bu nedenle aynı davranışı varsaymak yerine kılavuza bakın&#46;

---

## Önemli Çıkarımlar

| Kavram | Öğrendikleriniz |
|---------|-----------------|
| Uzmanlaşma | Talimatlar her etkene farklı bir rol verir&#46; |
| Devirler | Uygulama kodu, seçilen çıktıları sonraki adımlara aktarır&#46; |
| Düzenleme | Örnekler etmenleri sırayla çağırır; bir çerçeve iş akışı oluşturucusu kullanmaz&#46; |
| Doğrulama | Üretilen araştırma ve editoryal kararlar bağımsız kontroller gerektirir&#46; |
| Geri bildirim | Yeniden denemeler ve durdurma koşulları açıkça uygulanmalıdır&#46; |

## Kaynaklar

- [Agent Framework için Foundry Local tümleştirmesi](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Agent Framework için OpenAI tümleştirmesi](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sıralı düzenleme](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Sonraki Adımlar

Şuraya devam edin&#58; [Bölüm 7&#58; Zava Yaratıcı Yazar](part7-zava-creative-writer.md) daha büyük bir çok etmenli uygulamayı keşfetmek için&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->