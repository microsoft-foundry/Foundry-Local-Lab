![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bölüm 11: Yerel Modellerle Araç Çağırma

> **Amaç:** Yerel modelinizin harici işlevleri çağırmasını sağlayın (araçları) böylece gerçek zamanlı verileri alabilir, hesaplamalar yapabilir veya API'lerle etkileşim kurabilir; tüm bunlar cihazınızda gizlilik içinde çalışır.

## Araç Çağırma Nedir?

Araç çağırma (olarak da bilinen **işlev çağırma**) bir dil modelinin, tanımladığınız işlevlerin çalıştırılmasını istemesini sağlar. Model, yanıtı tahmin etmek yerine bir aracın yardımcı olabileceğini fark eder ve kodunuzun çalıştırması için yapılandırılmış bir istek döndürür. Uygulamanız işlevi çalıştırır, sonucu geri gönderir ve model bu bilgiyi nihai yanıtına dahil eder.

![Araç çağırma akışı](../../../images/tool-calling-flow.svg)

Bu kalıp, şunları yapabilen aracı sistemler oluşturmak için gereklidir:

- **Canlı verileri arama** (hava durumu, hisse senedi fiyatları, veritabanı sorguları)
- **Hassas hesaplamalar yapma** (matematik, birim dönüşümleri)
- **İşlem yapma** (e-posta gönderme, destek kaydı oluşturma, kayıtları güncelleme)
- **Özel sistemlere erişme** (dahili API'ler, dosya sistemleri)

---

## Araç Çağırma Nasıl Çalışır?

Araç çağırma akışı dört aşamadan oluşur:

| Aşama | Ne Olur |
|-------|-------------|
| **1. Araçları tanımlama** | Kullanılabilir işlevleri JSON Schema kullanarak tanımlarsınız: ad, açıklama ve parametreler |
| **2. Model karar verir** | Model, iletinizi araç tanımlarıyla birlikte alır. Bir araç yardımcı olabilecekse `tool_calls` metin yanıtı yerine bir yanıt döndürür |
| **3. Yerel olarak çalıştırma** | Kodunuz araç çağrısını ayrıştırır, işlevi çalıştırır ve sonucu alır |
| **4. Nihai yanıt** | Araç sonucunu modele geri gönderirsiniz; model de nihai yanıtını oluşturur |

> **Önemli nokta:** Model hiçbir zaman kod çalıştırmaz. Yalnızca bir aracın çağrılmasını *ister* . Bu isteği yerine getirip getirmemeye uygulamanız karar verir; böylece denetim tamamen sizde olur.

---

## Hangi Modeller Araç Çağırmayı Destekler?

Her model araç çağırmayı desteklemez. Katalogda şu tür modeller bulunur: `qwen2.5-0.5b`, `qwen3-0.6b` ve `phi-4-mini` bu özelliği sunduğunu belirten modeller. Kullanılabilirlik, özellikler ve indirme boyutları varyanta göre değişebilir ve katalog güncellendikçe farklılaşabilir.

Kullanmayı planladığınız modeli kontrol edin:

```bash
foundry model info qwen2.5-0.5b -o json
```

şunu arayın: `supportsToolCalling` ve bir örneği çalıştırmadan önce seçilen varyantı inceleyin. Bu laboratuvarda `qwen2.5-0.5b`kullanılır; desteklenen bir model bile beklenmedik bir araç çağrısı yapabilir veya hiç araç çağırmamayı seçebilir.

---

## Öğrenme Hedefleri

Bu laboratuvarın sonunda şunları yapabileceksiniz:

- Araç çağırma kalıbını ve yapay zekâ aracıları için neden önemli olduğunu açıklamak
- OpenAI işlev çağırma biçimini kullanarak araç şemaları tanımlamak
- Çok turlu araç çağırma konuşma akışını yönetmek
- Araç çağrılarını yerel olarak çalıştırmak ve sonuçları modele geri göndermek
- Araç çağırma senaryoları için doğru modeli seçmek

---

## Ön Koşullar

| Gereksinim | Ayrıntılar |
|-------------|---------|
| **Foundry Local CLI** | Yüklü olmalı ve `PATH` ([Bölüm 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript veya C# SDK yüklü olmalı ([Bölüm 2](part2-foundry-local-sdk.md)) |
| **Araç çağırmayı destekleyen bir model** | qwen2.5-0.5b (otomatik olarak indirilecektir) |

---

## Alıştırmalar

### Alıştırma 1 — Araç Çağırma Akışını Anlama

Kod yazmadan önce bu sıralama diyagramını inceleyin:

![Araç çağırma sıralama diyagramı](../../../images/tool-calling-sequence.svg)

**Önemli gözlemler:**

1. Araçları önceden JSON Schema nesneleri olarak tanımlarsınız
2. Modelin yanıtı, normal içerik yerine `tool_calls` içerir
3. Her araç çağrısının benzersiz bir `id` değeri vardır; sonuçları geri gönderirken bu değere başvurmanız gerekir
4. Model, önceki tüm iletileri *ve* nihai yanıtı oluştururken araç sonuçlarını görür
5. Tek bir yanıtta birden fazla araç çağrısı yapılabilir

> **Tartışma:** Model işlevleri doğrudan çalıştırmak yerine neden araç çağrıları döndürür? Bu hangi güvenlik avantajlarını sağlar?

---

### Alıştırma 2 — Araç Şemalarını Tanımlama

Araçlar, standart OpenAI işlev çağırma biçimi kullanılarak tanımlanır. Her araç şunları gerektirir:

- **`type`**: Her zaman `"function"`
- **`function.name`**: Açıklayıcı bir işlev adı (ör. `get_weather`)
- **`function.description`**: Açık bir açıklama — model bunu, aracı ne zaman çağıracağına karar vermek için kullanır
- **`function.parameters`**: Beklenen bağımsız değişkenleri açıklayan bir JSON Schema nesnesi

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **Araç açıklamaları için en iyi uygulamalar:**
> - Açık olun: "Belirli bir şehir için güncel hava durumunu al" ifadesi, "Hava durumunu al" ifadesinden daha iyidir
> - Parametreleri açıkça tanımlayın: model doğru değerleri girmek için bu açıklamaları okur
> - Zorunlu ve isteğe bağlı parametreleri belirtin; bu, modelin ne sorması gerektiğine karar vermesine yardımcı olur

---

### Alıştırma 3 — Araç Çağırma Örneklerini Çalıştırma

Her dil örneği iki araç tanımlar (`get_weather` ve `get_population`), araç kullanımını tetikleyebilecek bir soru gönderir, istenen araçları yerel olarak çalıştırır ve nihai yanıt için sonucu geri gönderir.

Örnek araçlar **simüle edilmiş veriler**: döndürür: hava durumu sabit kodlanmıştır ve nüfus değerleri küçük bir arama tablosundan alınır. Araçlar bir hava durumu hizmetine bağlanmaz veya canlı bilgi almaz. Model ayrıca aracı kullanmamayı seçebilir, boş bir yanıt döndürebilir ya da hatalı bir nihai yanıt verebilir; bu nedenle yanıtını görüntülenen araç sonucuyla karşılaştırın. Normal metin olarak yazdırılan bir işlev isteği, yapılandırılmış bir araç çağrısı değildir ve örnekler tarafından çalıştırılmaz.

<details>
<summary><strong>🐍 Python</strong></summary>

**Ön koşullar:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Çalıştırma:**
```bash
python foundry-local-tool-calling.py
```

> **Sorun giderme:** Windows'ta, yönlendirilen çıktı `UnicodeEncodeError`hatasına yol açarsa, örneği başlatmadan önce PowerShell'de `$env:PYTHONIOENCODING = "utf-8"` çalıştırın.

**Beklenen çıktı:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Kodun açıklaması** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**Ön koşullar:**
```bash
cd javascript
npm install
```

**Çalıştırma:**
```bash
node foundry-local-tool-calling.mjs
```

**Beklenen çıktı:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Kodun açıklaması** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK modeli yükler ve yerel hizmeti başlatır. Örnek, `model.id` değerini, iletileri ve araç tanımlarını göndermek için OpenAI SDK'sını kullanan bir yardımcı işleve `modelId` olarak iletir:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Örneğin geri kalanı `assistantMessage.tool_calls`değerini denetler, istenen her yerel işlevi çalıştırır ve sonuçları modele geri gönderir. Çıktı modele ve çalıştırmaya göre değişir; nihai yanıtı araç sonucuyla karşılaştırarak doğrulayın.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Ön koşullar:**
```bash
cd csharp
dotnet restore
```

**Çalıştırma:**
```bash
dotnet run toolcall
```

**Beklenen çıktı:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Kodun açıklaması** (`csharp/ToolCalling.cs`):

C# araçları tanımlamak için `ChatTool.CreateFunctionTool` yardımcı işlevini kullanır:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### Alıştırma 4 — Araç Çağırma Konuşma Akışı

İleti yapısını anlamak kritik önem taşır. Aşağıda her aşamadaki `messages` dizisini gösteren eksiksiz akış yer alıyor:

**Aşama 1 — İlk istek:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Aşama 2 — Model, tool_calls (içerik değil):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**Aşama 3 — Asistan iletisini VE araç sonucunu ekleme:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**Aşama 4 — Model, araç sonucunu kullanarak nihai yanıtı oluşturur.**

> **Önemli:** Araç iletisindeki `tool_call_id` değeri, araç çağrısındaki `id` değeriyle eşleşmelidir. Model, sonuçları isteklerle bu şekilde ilişkilendirir.

---

### Alıştırma 5 — Birden Fazla Araç Çağrısı

Bir model tek bir yanıtta birden fazla araç çağrısı isteyebilir. Birden fazla çağrıyı tetiklemek için kullanıcı iletisini değiştirmeyi deneyin:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

Model iki `tool_calls` tane döndürebilir — biri `get_weather` için, diğeri `get_population`için. Örnek, birden fazla çağrıyı bunlar arasında döngü kurarak işler; ancak model daha az çağrı yapmayı veya doğrudan yanıt vermeyi seçebilir.

> **Deneyin:** Kullanıcı iletisini değiştirin ve örneği yeniden çalıştırın. Model her iki aracı da çağırıyor mu?

---

### Alıştırma 6 — Kendi Aracınızı Ekleme

Örneklerden birini yeni bir araçla genişletin. Örneğin bir `get_time` aracı ekleyin:

1. Araç şemasını tanımlayın:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. Çalıştırma mantığını ekleyin:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Aracı `tools` dizisine ekleyin ve şu soruyla test edin: "Tokyo'da saat kaç?"

> **Görev:** Örneğin `convert_temperature` Santigrat ile Fahrenhayt arasında dönüşüm yapan bir hesaplama aracı ekleyin. Şu soruyla test edin: "100°F'yi Santigrat'a çevir."

---

### Alıştırma 7 — Yerel Araç Çağırma İstemcilerini Karşılaştırma

Python ve JavaScript örnekleri, Foundry Local'ın yerel REST uç noktasıyla OpenAI SDK'sını kullanır. Foundry Local SDK ayrıca HTTP istemcisi gerektirmeyen yerel bir oturum API'si sunar.

Örnekteki istek ve araç sonucu döngüsünü JavaScript örneğiyle karşılaştırın: [Foundry Local ile araç çağırma](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Her iki yaklaşımda da uygulamanız istenen işlevi işler ve sonucunu modele geri gönderir.

---

### Alıştırma 8 — Anlama tool_choice

parametresi, modelin araçları nasıl kullanması gerektiğini belirtir: `tool_choice` değer

| Davranış | Davranış |
|-------|-----------|
| `"auto"` | Model, araç çağırıp çağırmayacağına karar verir (varsayılan) |
| `"none"` | Model, araç sağlanmış olsa bile hiçbir aracı çağırmaz |
| `"required"` | En az bir araç çağrısı ister (en iyi çaba) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Adı verilen aracı ister (en iyi çaba) |

Python örneğinde her seçeneği deneyin:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Not:** Destek modelden modele değişir. `"required"` ve adı belirtilen işlev seçenekleri en iyi çaba esasına dayanır; bu nedenle işlemeden önce yanıtı daima araç çağrısı olup olmadığını kontrol edin.

---

## Sık Karşılaşılan Sorunlar

| Sorun | Çözüm |
|---------|----------|
| Model hiçbir zaman araç çağırmıyor | Modelin araç çağırma özelliğini kontrol edin ve tanımlanan araçlardan birini gerektiren bir istem deneyin. |
| `tool_call_id` uyuşmazlığı | Her zaman sabit kodlanmış bir değer yerine araç çağrısı yanıtındaki `id` değerini kullanın |
| Model, `arguments` | içinde hatalı JSON döndürüyor. Küçük modeller bazen geçersiz JSON üretebilir. Bir try `JSON.parse()` catch/bloğunun |
| kullanarak | işlevinize varsayılan bir işleyici ekleyin `execute_tool` işlev |
| Sonsuz araç çağırma döngüsü | En fazla tur sayısı belirleyin (ör. 5) kontrolsüz döngüleri önlemek için |

---

## Önemli Çıkarımlar

1. **Araç çağırma** modellerin yanıtları tahmin etmek yerine işlevlerin çalıştırılmasını istemesini sağlar
2. Model **hiçbir zaman kod çalıştırmaz**; ne çalıştırılacağına uygulamanız karar verir
3. Araçlar **JSON Schema** nesneleri olarak, OpenAI işlev çağırma biçimine uygun şekilde tanımlanır
4. Konuşmada bir **çok turlu kalıp**: kullanıcı, ardından asistan (tool_calls), ardından araç (sonuçları), ardından asistanın (nihai yanıtı)
5. Seçtiğiniz **modelin ve varyantın araç çağırmayı desteklediğini**.
6. kontrol edin

---

Araç çağırma istekleri göndermek için OpenAI uyumlu yerel bir uç nokta veya SDK'nın yerel oturum API'sini kullanın [Bölüm 12: Zava Creative Writer için Web Arayüzü](part12-zava-ui.md) çok aracılı işlem hattına gerçek zamanlı akış sunan tarayıcı tabanlı bir ön uç eklemek için.

---

[← Bölüm 10: Özel Modeller](part10-custom-models.md) | [Bölüm 12: Zava Writer Arayüzü →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->