![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 5&#46; Bölüm&#58; Agent Framework ile Yapay Zekâ Ajanları Oluşturma

> **Amaç:** Talimatları ve tanımlı bir rolü olan, yerel bir Foundry Local modeliyle desteklenen bir ajan oluşturun&#46;

## Yapay Zekâ Ajanı Nedir?

3&#46; Bölüm&#39;de bir modele istem gönderdiniz&#46; Bir ajan, bu modelin etrafına talimatlar ve görevleri yürütme yöntemi ekler&#58; örneğin, ondan yardımcı bir kod inceleyicisi gibi davranmasını isteyebilirsiniz&#46; Bazı ajanlar araçları da kullanabilir veya konuşma geçmişini koruyabilir; ancak bu özelliklerin yapılandırılması gerekir ve yalnızca “ajan” sözcüğünün kullanılması bunları garanti etmez&#46;

Bu laboratuvarda bir ajan çalıştıracak, rolünü değiştirecek ve turlar arasında bağlamın nasıl taşınacağını keşfedeceksiniz&#46; Yanıtı yine model ürettiğinden önemli sonuçları kontrol edin&#46;

![ChatAgent Kalıbı](../../../translated_images/tr/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) farklı model sağlayıcıları için ajan soyutlamaları sunar&#46; Python, Foundry Local tümleştirmesini kullanır&#46; C# yerel hizmete yönlendirilmiş, OpenAI ile uyumlu genel bir sohbet istemcisini sarmalar; çerçevenin [Foundry Local tümleştirme kılavuzunda](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) şu anda yerel bir &#46;NET sağlayıcısı listelenmiyor&#46; JavaScript örneği bunun yerine OpenAI istemcisinin etrafında küçük, **elle yazılmış** `ChatAgent` bir sarmalayıcı uygular; bu, Agent Framework tümleştirmesi değildir&#46;

| Kavram | Bu atölyede |
|---------|------------------|
| İstemci | Ajanı yerel bir modele bağlar&#46; |
| Talimatlar | Rolü ve istenen davranışı açıklar&#46; |
| Çalıştırma | Bir görev gönderir ve yanıt alır&#46; |
| Oturum veya geçmiş | Açıkça yeniden kullanıldığında önceki turları taşır&#46; |

---

## Alıştırmalar

### Alıştırma 1 &#45; Ajan Kalıbını Anlama

Bir ajan, model istemcisini talimatlarla ve çağrıyla bir araya getirir&#46; Talimatlar kullanıcı mesajından farklıdır&#58; ajanın devam eden rolünü tanımlarken kullanıcı mesajı bu çalıştırma için bir görev verir&#46;

Bir kod inceleyicisini düşünün&#46; Talimatları yapıcı geri bildirim vermesini isteyebilir; kullanıcının mesajı ise incelenecek kodu sağlar&#46; Talimatlar bunun yerine kısa bir özet istemiş olsaydı yanıt nasıl değişirdi?

### Alıştırma 2 &#45; Tek Ajan Örneğini Çalıştırma

Bir dil seçin&#46; İlk çalıştırma bir modeli ve yürütme sağlayıcılarını indirebilir; bu nedenle yeterli zaman ve disk alanı ayırın&#46; Örneklerde farklı takma adlar kullanılır&#58; Python `phi-4-mini`kullanırken JavaScript ve C# ise `phi-3.5-mini`kullanır&#46; Bir takma ad kullanılamıyorsa şu bölümden uyumlu bir sohbet modeli seçin&#58; `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Python 3&#46;11–3&#46;14 kullanın&#46; Atölye ortamını ayarlamak için depo kök dizininden&#58;

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

macOS veya Linux&#39;ta&#58;

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

dosyasını okuyun&#46; Bu dosya [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py)öğesini içe aktarır `Agent` öğesinden `agent_framework` ve `FoundryLocalClient` öğesinden `agent_framework.foundry`oluşturur `FoundryLocalClient(model=alias)`ve bunu şuraya geçirir&#58; `Agent(client=client, ...)`&#46; Ardından `result.text`yazdırır; sonra akış hâlindeki bir yanıt için `agent.run(..., stream=True)` kullanır&#46; İstemci modeli ve yerel HTTP hizmetini hazırlar; örnek, kapanış sırasında istemcisini ve yöneticisini kapatır&#46; Şuraya bakın&#58; [resmî Foundry Local tümleştirmesi](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Node&#46;js 22 veya üzerini kullanın&#46; Şunu okuyun&#58; [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` Web hizmetini başlatan yöneticiyi döndürür&#46; Örnek modeli yükler ve bulunan URL ile `/v1`kullanarak bir OpenAI istemcisi oluşturur&#46; Örneğin kendi `ChatAgent` öğesi talimatları, kaydedilmiş geçmişi ve kullanıcı mesajını gönderir; her turu bellekteki bir dizide saklar&#46;

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

dosyasını okuyun [`SingleAgent.cs`](../../../csharp/SingleAgent.cs)&#46; Örnek yürütme sağlayıcılarını ve bir modeli hazırlar, yerel bir hizmet başlatır ve bir OpenAI `ChatClient` istemcisini bulunan URL&#39;ye yönlendirir&#46; `AsAIAgent()` bu istemciyi bir Agent Framework `AIAgent`. `RunAsync()` olarak sarar ve bir yanıt döndürür; `RunStreamingAsync()` güncellemeler sağlar&#46; Proje &#46;NET 10&#39;u hedefler ve `Microsoft.Agents.AI.OpenAI` 1&#46;28&#46;0 sürümüne başvurur&#46; Daha yeni sürümler için şuraya bakın&#58; [Agent Framework sürüm notları](https://github.com/microsoft/agent-framework/releases) ve [resmî OpenAI tümleştirmesi](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Beklenen sonuç:** Python ve C# tam bir fıkra ve akış hâlinde bir yanıt yazdırır&#46; JavaScript örneği tek bir tam yanıt yazdırır&#46; İfade biçimi modele ve çalıştırmaya göre değişir&#46;

> **Sorun giderme:** Model bulunamazsa veya yüklenmezse 1–2&#46; Bölümlerde kullanılabilir takma adları ve donanımı kontrol edin&#46; Eski SDK&#39;lardan alınan örnekleri karıştırmak yerine seçilen projenin bildirim dosyasındaki bağımlılık sürümlerini kontrol edin&#46;

### Alıştırma 3 &#45; Kişiliği Değiştirme

Talimatlar, ajanın yanıtını şekillendirmeye yardımcı olur&#46; Seçtiğiniz örnekteki `instructions` metni aşağıdaki rollerden biriyle değiştirerek deneyin&#58;

| Kişilik | Örnek talimatlar |
|---------|----------------------|
| Kod inceleyicisi | “Okunabilirlik ve doğruluk hakkında yapıcı geri bildirim ver&#46;” |
| Seyahat rehberi | “Ziyaretçilere yönelik etkinlikler öner ve her seçimi kısaca açıkla&#46;” |
| Sokratik eğitmen | “Yanıtı hemen vermek yerine sorularla öğrenene rehberlik et&#46;” |
| Teknik yazar | “Teknik fikirleri açıkça anlat ve kısa bir örnek ekle&#46;” |

1. Kullanıcı istemini role uyacak şekilde değiştirin&#46;
2. Örneği yeniden çalıştırın ve yanıtı ilk yanıtla karşılaştırın&#46;
3. Talimatları daha belirgin hâle getirin ve bir kez daha deneyin&#46;

**Beklenen sonuç:** Talimat, doğru veya kurallara uygun bir çıktı alınacağını garanti etmese de yanıt yeni rolü yansıtmalıdır&#46;

### Alıştırma 4 &#45; Turlar Arasında Bağlamı Taşıma

Bir ajanın talimatları, bağımsız çağrıların aynı konuşmayı paylaşacağı anlamına gelmez&#46; Bir **oturum** bir konuşmanın bağlamını tutar; her iki çağrıda da aynı oturumu yeniden kullanın&#46; Atölyedeki Python ve C# tek ajan örnekleri ortak bir oturum geçirmez; bu nedenle iki çağrıları bir bellek gösterimi olarak sunulmamalıdır&#46; Bu alıştırma için çağrıları değiştirmeden önce ajanın talimatlarını “Yardımcı bir asistansın” olarak değiştirin&#46;

Python örneğinde, `agent`oluşturduktan sonra, akışsız ve akışlı gösterim bloklarını `try` içinde aşağıdakilerle değiştirin&#58;

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

C# örneğinde, `joker`oluşturduktan sonra, `var prompt` akışlı çıktıya kadar olan kodu şununla değiştirin&#58;

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Bunlar bağımsız dosyalar değil, mevcut örnek yöntemlerine eklemelerdir&#46; JavaScript&#39;teki tek ajan örneği zaten `this.history`öğesini korur&#46; Mevcut `agent.run()` çağrısını ve yazdırma ifadesini, temizlemeden önce şununla değiştirin&#58;

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Her iki çağrı da aynı ajan örneğini kullanır&#46; Geçmiş yalnızca bellektedir ve işlem sona erdiğinde kaybolur&#46;

**Beklenen sonuç:** İkinci yanıt, ilk turdaki adı kullanabilir&#46; Kullanmazsa iletileri veya oturumu inceleyip yeniden deneyin; üretilen yanıtlar belirlenimci değildir&#46; Şuraya bakın&#58; [Agent Framework konuşmaları ve belleği](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Alıştırma 5 &#45; Yapılandırılmış Çıktı İsteme

Ajandan, şu alanları içeren bir JSON nesnesi döndürmesini isteyin&#58; `sentiment` ve `summary` kısa bir cümle için alanlarını ekleyin&#46; Aşağıdaki Python alıştırması mevcut tek ajan örneğini temel alır&#58; içe aktarmalarının yanına `import json` ekleyin, ajan talimatlarını `Return only JSON with string fields sentiment and summary.`olarak değiştirin ve içindeki gösterim çağrılarını `try` şununla değiştirin&#58;

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

JavaScript veya C#kullanıyorsanız, talimatlarda da aynı değişikliği yapın ve örneğin döndürdüğü metni sırasıyla `JSON.parse` veya `System.Text.Json.JsonDocument.Parse`ile kullanın&#46; Ayrıştırma hatalarını ele alın ve bu alanları kullanmadan önce ikisinin de mevcut olduğunu ve metin içerdiğini kontrol edin&#46; Örneği birkaç kez çalıştırın; doğrulama başarısız olursa ham yanıtları karşılaştırın&#46;

**Beklenen sonuç:** Kullanışlı bir JSON nesnesi elde edebilirsiniz; ancak yalnızca talimatlar bir şemayı zorunlu kılmaz veya geçerli bir yanıtı garanti etmez&#46; Bir modelin kendi bildirdiği güven düzeyini asla kalibre edilmiş bir olasılık olarak değerlendirmeyin&#46; Desteklenen yapılandırılmış çıktı seçenekleri için şuraya bakın&#58; [Agent Framework yapılandırılmış çıktı kılavuzu](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Önemli Noktalar

| Kavram | Öğrendikleriniz |
|---------|-----------------|
| Rol | Talimatlar davranışı yönlendirir ancak garanti etmez&#46; |
| Çerçeve ve özel kod | Python ve C# Agent Framework&#39;ü kullanır; JavaScript kendi sarmalayıcısını uygular&#46; |
| Konuşma | Bağlamı taşımak için bir oturumu yeniden kullanın veya geçmişi açıkça saklayın&#46; |
| Yapılandırılmış çıktı | JSON istenmiş olsa bile model çıktısını ayrıştırıp doğrulayın&#46; |
| Yerel yürütme | Foundry Local modeli cihazda çalıştırır; ilk indirmeler için internet bağlantısı gerekir&#46; |

## Sonraki Adımlar

Şununla devam edin&#58; [6&#46; Bölüm&#58; Çok Ajanlı İş Akışları](part6-multi-agent-workflows.md) uzmanlaşmış ajanları bir işlem hattında birleştirmek için&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->