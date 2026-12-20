![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bölüm 10: Foundry Local ile Özel veya Hugging Face Modellerini Kullanma

> **Amaç:** Uyumlu bir Hugging Face modelini ONNX biçimine nasıl derleyeceğinizi, Foundry Local'a kaydedeceğinizi ve CLI ile OpenAI uyumlu bir API kullanarak çalıştıracağınızı keşfedin.

## Genel Bakış

Foundry Local, önceden derlenmiş modellerden oluşan bir katalogla birlikte gelir; ancak bu listeyle sınırlı değilsiniz. Şu platformda bulunan bazı dil modelleri [Hugging Face](https://huggingface.co/) veya yerel olarak PyTorch / Safetensors biçiminde depolanan modeller, uyumlu bir ONNX Runtime GenAI modeline dönüştürülebilir. Destek; model mimarisine, dönüştürme araçlarına ve hedef donanıma bağlıdır.

Aşağıdaki alıştırmalarda **ONNX Runtime GenAI Model Builder**. Microsoft ayrıca [model derlemesi için Olive'ı belgeliyor](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ve güncel, modele özel tariflerin kontrol edilmesini öneriyor. Dönüştürme komutları ve desteklenen mimariler sürümler arasında değişebilir.

Bu laboratuvarda örnek olarak Hugging Face'ten **Qwen/Qwen3-0.6B** kullanılıyor. Örnek, modelin indirilmesini gerektirir ve Model Builder'ın mevcut her sürümüyle yeniden doğrulanmamıştır. Dönüştürme başarısız olursa devam etmeden önce güncel [Foundry Local derleme kılavuzuna](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ve modelin tarifine başvurun.

---

## Öğrenme Hedefleri

Bu laboratuvarın sonunda şunları yapabileceksiniz:

- Özel model derlemesinin neden yararlı olduğunu ve hangi durumlarda gerekebileceğini açıklamak
- ONNX Runtime GenAI model oluşturucusunu yüklemek
- Tek bir komutla Hugging Face modelini iyileştirilmiş ONNX biçimine derlemek
- Derlemenin temel parametrelerini anlamak (yürütme sağlayıcısı, hassasiyet)
- SDK önbellek keşfi için model meta verileri oluşturmak
- Uyumlu, derlenmiş bir modeli Foundry Local CLI'ya kaydetmek
- CLI, REST API ve OpenAI SDK kullanarak özel modelle çıkarım çalıştırmak

---

## Ön Koşullar

| Gereksinim | Ayrıntılar |
|-------------|---------|
| **Foundry Local CLI** | Yüklü olmalı ve sisteminizde bulunmalı `PATH` ([Bölüm 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Atölyenin desteklediği Python aralığı; oluşturucunun ayrıca kendi sürüm gereksinimleri vardır |
| **pip** | Python paket yöneticisi |
| **Disk alanı** | Kaynak ve derlenmiş model dosyaları için en az 5 GB boş alan |
| **Hugging Face hesabı** | Bazı modelleri indirmeden önce lisansı kabul etmeniz gerekir. Qwen3-0.6B, Apache 2.0 lisansını kullanır ve ücretsiz olarak sunulur. |

---

## Ortam Kurulumu

Model derlemesi için birkaç büyük Python paketi gerekir (PyTorch, ONNX Runtime GenAI, Transformers). Bunların sistem Python'unuza veya diğer projelerinize müdahale etmemesi için özel bir sanal ortam oluşturun.

```bash
# From the repository root
python -m venv .venv
```

Ortamı etkinleştirin:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Bağımlılık çözümleme sorunlarını önlemek için pip'i yükseltin:

```bash
python -m pip install --upgrade pip
```

> **İpucu:** Önceki laboratuvarlardan birinde oluşturduğunuz bir `.venv` ortamınız varsa onu yeniden kullanabilirsiniz. Devam etmeden önce etkinleştirdiğinizden emin olun.

---

## Kavram: Derleme İşlem Hattı

Foundry Local, modellerin ONNX biçiminde ve ONNX Runtime GenAI yapılandırmasıyla sunulmasını gerektirir. Hugging Face'teki açık kaynaklı modellerin çoğu PyTorch veya Safetensors ağırlıkları olarak dağıtıldığından bir dönüştürme adımı gerekir.

![Özel model derleme işlem hattı](../../../images/custom-model-pipeline.svg)

### Model Builder Ne Yapar?

1. **Kaynak modeli** Hugging Face'ten indirir (veya yerel bir yoldan okur).
2. **PyTorch** ya da / Safetensors ağırlıklarını ONNX biçimine dönüştürür.
3. **Nicemleme yaparak** modeli daha düşük hassasiyete (örneğin int4'e) dönüştürür; böylece bellek kullanımı azalır ve işlem hacmi artar.
4. **Oluşturur** ONNX Runtime GenAI yapılandırmasını (`genai_config.json`), sohbet şablonunu (`chat_template.jinja`)ve Foundry Local'ın modeli yükleyip sunabilmesi için tüm tokenizer dosyalarını.

### ONNX Runtime GenAI Model Builder ile Microsoft Olive Karşılaştırması

Şunlara **Microsoft Olive** model iyileştirme için alternatif bir araç olarak yapılan göndermelerle karşılaşabilirsiniz. Her iki araç da ONNX modelleri oluşturabilir; ancak farklı amaçlara hizmet eder ve farklı ödünleşimlere sahiptir:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Paket** | `onnxruntime-genai` | `olive-ai` |
| **Temel amaç** | ONNX Runtime GenAI çıkarımı için üretken yapay zekâ modellerini dönüştürmek ve nicemlemek | Birçok arka ucu ve donanım hedefini destekleyen uçtan uca model iyileştirme çerçevesi |
| **Kullanım kolaylığı** | Tek komut — tek adımda dönüştürme ve nicemleme | İş akışı tabanlı — YAML ile yapılandırılabilir, çok geçişli işlem hatları/JSON |
| **Çıktı biçimi** | ONNX Runtime GenAI biçimi | İş akışına bağlı olarak genel ONNX, ONNX Runtime GenAI veya diğer biçimler |
| **Donanım hedefleri** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN ve daha fazlası |
| **Nicemleme seçenekleri** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 ve grafik iyileştirmeleri, katman bazında ayarlama |
| **Model kapsamı** | Üretken yapay zekâ modelleri (LLM'ler, SLM'ler) | ONNX'e dönüştürülebilen her model (görüntü, NLP, ses, çok modlu) |
| **En uygun kullanım** | Yerel çıkarım için tek bir modelin hızlı derlenmesi | Ayrıntılı iyileştirme denetimi gerektiren üretim işlem hatları |
| **Bağımlılık yükü** | Orta düzey (PyTorch, Transformers, ONNX Runtime) | Daha büyük (Olive çerçevesini ve iş akışına göre isteğe bağlı ek bileşenleri içerir) |
| **Foundry Local entegrasyonu** | Uyumlu varlıklar ve kayıt gerektirir | Seçilen tarife ve çıktı biçimine bağlıdır |

> **Not:** Model Builder'ın çıktısı ve donanım desteği sürüme ve modele göre değişir. Güncel [Foundry Local derleme kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) Olive'ı kullanıyor; güncel bir dönüştürme yolu için kılavuzu ve [Olive belgelerini](https://microsoft.github.io/Olive/) kontrol edin. Derleme kılavuzunda bağlantısı verilen tarif deposuna kontrol sırasında erişilemiyordu.

> **Not:** Bu laboratuvardaki Qwen3 dönüştürme işlemi ve ardından yapılan kayıt, güncel araçlarla uçtan uca yeniden doğrulanmamıştır. Başarısız olurlarsa güncel Foundry Local derleme kılavuzunu ve desteklenen tarifini kullanın.

---

## Laboratuvar Alıştırmaları

### Alıştırma 1: ONNX Runtime GenAI Model Builder'ı yükleme

Model Builder aracını içeren ONNX Runtime GenAI paketini yükleyin:

```bash
pip install onnxruntime-genai
```

Model Builder'ın kullanılabilir olduğunu kontrol ederek yüklemeyi doğrulayın:

```bash
python -m onnxruntime_genai.models.builder --help
```

Şu tür parametreleri listeleyen yardım çıktısını görmelisiniz: `-m` (model adı), `-o` (çıktı yolu), `-p` (hassasiyet)ve `-e` (yürütme sağlayıcısı).

> **Not:** Model Builder; PyTorch, Transformers, ONNX IR ve diğer paketlere bağlıdır. Yalnızca `onnxruntime-genai` paketi bu oluşturucu bağımlılıklarını yüklemeyebilir. Yardım komutu eksik bir modül bildirirse, onaylı paket kaynağınızdan gerekli bağımlılıkları yükleyip yeniden deneyin.

Modelleri yalnızca güvendiğiniz kaynaklardan indirin ve lisanslarını kontrol edin. Model Builder'ın `hf_remote=true` seçeneği, model tarafından sağlanan kodun çalıştırılmasına izin verir; kodu inceleyip güvenmedikçe bu seçeneği devre dışı bırakın. Bkz. [oluşturucu belgeleri](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Alıştırma 2: Qwen3-0.6B modelini CPU için derleme

Qwen3-0.6B modelini Hugging Face'ten indirmek ve int4 nicemlemesiyle CPU çıkarımı için derlemek üzere aşağıdaki komutu çalıştırın:

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### Her Parametrenin İşlevi

| Parametre | Amaç | Kullanılan Değer |
|-----------|---------|------------|
| `-m` | Hugging Face model kimliği veya yerel bir dizin yolu | `Qwen/Qwen3-0.6B` |
| `-o` | Derlenmiş ONNX modelinin kaydedileceği dizin | `models/qwen3` |
| `-p` | Derleme sırasında uygulanan nicemleme hassasiyeti | `int4` |
| `-e` | ONNX Runtime yürütme sağlayıcısı (hedef donanım) | `cpu` |
| `--extra_options hf_token=false` | Hugging Face kimlik doğrulamasını atlar (genel kullanıma açık modeller için uygundur) | `hf_token=false` |

Derleme süresi ve bellek kullanımı donanıma, modele ve Builder sürümüne bağlıdır.

Komut tamamlandığında, derlenmiş model dosyalarını içeren bir `models/qwen3` dizin görmelisiniz. Çıktıyı doğrulayın:

```bash
ls models/qwen3
```

Şunları kontrol edin: `genai_config.json`, ONNX model varlıkları ve tokenizer yapılandırması. Adlar ve destekleyici dosyalar modele ve Builder sürümüne göre farklılık gösterebilir.

---

### Alıştırma 3: GPU için derleme (İsteğe bağlı)

CUDA destekli bir NVIDIA GPU'nuz varsa daha hızlı çıkarım için GPU'ya göre iyileştirilmiş bir sürüm derleyebilirsiniz:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Not:** GPU derlemesi için `onnxruntime-gpu` ve çalışan bir CUDA kurulumu gerekir. Bunlar yoksa Model Builder bir hata bildirir. Bu alıştırmayı atlayıp CPU sürümüyle devam edebilirsiniz.

#### Donanıma Özel Derleme Başvuru Tablosu

| Hedef | Yürütme Sağlayıcısı (`-e`) | Önerilen Hassasiyet (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` veya `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` veya `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Hassasiyet Seçeneklerinin Ödünleşimleri

| Hassasiyet | Boyut | Dikkat Edilecekler |
|-----------|------|----------------|
| `fp32` | Daha büyük | Temel değer; kendi donanımınızda karşılaştırın |
| `fp16` | fp32'den daha küçük | Desteklenen GPU donanımları için genellikle uygundur |
| `int8` | Daha küçük ağırlıklar | Modelinizde kaliteyi ve hızı ölçün |
| `int4` | Daha küçük ağırlıklar | Modelinizde kaliteyi ve hızı ölçün |

Nicemleme, kaliteyi ve performansı farklı modellerde ve cihazlarda farklı şekilde etkileyebilir. Modelinizin ve yürütme sağlayıcınızın desteklediği seçenekleri karşılaştırmalı olarak değerlendirin.

Desteklenen CUDA yapılandırmalarında Builder, BF16 giriş ve çıkış türleri için `--extra_options use_cuda_bf16=true` seçeneğini de sunar. Model ve sürüm kısıtlamaları için [Builder başvuru belgesine](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) bakın; BF16, yukarıdaki `-p` değerlerinin her durumda yerine kullanılamaz.

---

### Alıştırma 4: Model yapılandırmasını inceleme

Derlenmiş dizinde `genai_config.json` ve modelin tokenizer ile sohbet şablonu dosyaları bulunmalıdır. Dosyaların ve şablon biçiminin tam olarak ne olacağı modele ve dönüştürme aracına bağlıdır. Çıktı farklıysa [güncel derleme kılavuzunu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) kontrol edin.

#### 1. Adım: Derlenmiş Çıktıyı İnceleme

Derlenmiş model dizininin içeriğini listeleyin:

```bash
ls models/qwen3
```

Oluşturulan ONNX varlıklarını, `genai_config.json`ve tokenizer dosyalarını kontrol edin. Ayrı bir sohbet şablonu dosyası bulunmayabilir.

#### 2. Adım: SDK önbellek keşfi için meta veriler oluşturma

Güncel derleme kılavuzu, SDK önbellek keşfi için derlenmiş bir modele ad vermek üzere bir `inference_model.json` dosyası kullanıyor. Depo kök dizininde adlı bir Python betiği oluşturun `generate_model_metadata.py` **depo kök dizininde**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

Betiği depo kök dizininden çalıştırın:

```bash
python generate_model_metadata.py
```

Dosyadaki `Name` SDK önbellek örneği için derlenmiş modeli tanımlar. Alıştırma 6'daki CLI kaydı da katalogdaki `qwen3-0.6b` modeliyle karışmaması için bu benzersiz adı kullanır.

#### 3. Adım: Yapılandırmayı Doğrulama

dosyasını açın `models/qwen3/inference_model.json` ve `Name` alanını içerdiğini doğrulayın. Modelin tokenizer ve sohbet şablonu dosyaları bu meta verilerden ayrıdır.

---

### Alıştırma 5: Model Dizini Yapısını Doğrulama

Model Builder, derlenmiş tüm dosyaları belirttiğiniz çıktı dizininin içine doğrudan yerleştirir. Son yapının doğru göründüğünü doğrulayın:

```bash
ls models/qwen3
```

Dizinde bu dosyalara benzer dosyalar bulunabilir; adlar ve destekleyici varlıklar Builder'a ve modele bağlıdır:

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

CLI, `genai_config.json` ve model varlıklarını içeren uyumlu bir dizin gerektirir.

---

### Alıştırma 6: Modeli CLI'ya kaydetme

Derlenmiş klasörü farklı bir model kimliğiyle kaydedin. Kayıt, mevcut dosyalara başvurur; dosyaları önbelleğe kopyalamaz:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Kaydedilen modeli inceleyin:

```bash
foundry model info qwen3-workshop:1
```

Kayıt kullanıldığı sürece derlenmiş dizini yerinde bırakın. `foundry cache cd` komutu önbellek dizinini değiştirir; model kaydetmez.

---

### Alıştırma 7: Özel Modeli CLI ile Çalıştırma

Kaydettiğiniz model kimliğini kullanarak etkileşimli bir sohbet oturumu başlatın:

```bash
foundry run qwen3-workshop:1 --verbose
```

Bu `--verbose` bayrağı, ek tanılama bilgilerini gösterir. Bu bilgiler, özel bir modeli ilk kez test ederken faydalıdır. Model başarıyla yüklenirse etkileşimli bir istem görürsünüz. Birkaç mesaj deneyin:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Oturumu bitirmek için `exit` yazın veya `Ctrl+C` tuşuna basın.

> **Sorun giderme:** Model yüklenemezse şunları kontrol edin:
> - `genai_config.json` dosyası model oluşturucu tarafından oluşturulmuş olmalıdır.
> - Derlenmiş klasör hâlâ `foundry model register`.
> - ONNX model dosyaları doğru dizinde olmalıdır.
> - Model, çalışma zamanı ve seçilen yürütme sağlayıcısı için yeterli kullanılabilir RAM bulunmalıdır.
> - Model `<think>...</think>` etiketleri üretiyorsa desteklenen düşünme ayarları için modele özgü belgeleri ve sohbet şablonunu kontrol edin.

---

### Alıştırma 8: Özel Modeli REST API Üzerinden Sorgulama

Alıştırma 7'de etkileşimli oturumdan çıktıysanız model artık yüklü olmayabilir. Önce Foundry Local hizmetini başlatıp modeli yükleyin:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Hizmetin hangi bağlantı noktasında çalıştığını kontrol edin:

```bash
foundry server status
```

Ardından bir istek gönderin (farklıysa `5273` yerine gerçek bağlantı noktası numaranızı yazın):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows notu:** Yukarıdaki `curl` komutu bash sözdizimini kullanır. Windows'ta bunun yerine aşağıdaki PowerShell `Invoke-RestMethod` cmdlet'ini kullanın.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### Alıştırma 9: Özel Modeli OpenAI SDK ile Kullanma

Yerleşik modeller için kullandığınız OpenAI SDK kodunun aynısını kullanarak özel modelinize bağlanabilirsiniz (bkz. [Bölüm 3](part3-sdk-and-apis.md)). Tek fark model adıdır.

Her örnekte `5273` yerine Alıştırma 8'de bildirilen bağlantı noktası numarasını yazın. İsteği gönderirken hizmeti çalışır durumda ve kayıtlı modeli yüklü tutun. `foundry server status` Her örnekte

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **Önemli nokta:** Uyumlu kayıtlı modeller aynı yerel API'yi kullanır. Ayrı modeller farklı özellikleri ve istek parametrelerini destekleyebilir.

---

### Alıştırma 10: Özel Modeli Foundry Local SDK ile Test Etme

CLI kaydı ile SDK tarafından yönetilen model kataloğu, özel bir modeli bulmanın birbirinden ayrı yollarıdır. SDK tarafından yönetilen çıkarımı keşfetmek için Python, JavaScript veya C# örneklerini [güncel derleme kılavuzunda](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

gösterildiği gibi SDK'nın model önbelleği dizinini derlenmiş model dizininizin **üst dizini** olarak ayarlayın, önbelleğe alınmış modellerden `qwen3-workshop:1` seçin ve kullandıktan sonra modelin yüklemesini kaldırın. Kılavuzdaki örneklerde farklı bir model adı ve yolu kullanılıyor; bu nedenle her ikisini de bu alıştırmaya göre uyarlayın. SDK önbelleği keşfi ve Qwen3 dönüştürme işlemi bu atölye için baştan sona yeniden doğrulanmamıştır.

---

## Derlenecek Modeli Seçme

Bu laboratuvarda örnek olarak Qwen3-0.6B kullanılıyor; çünkü küçüktür, hızlı derlenir ve Apache 2.0 lisansı kapsamında ücretsiz olarak sunulur. Bununla birlikte, başka birçok modeli de derleyebilirsiniz. İşte bazı öneriler:

| Model | Hugging Face kimliği | Parametre sayısı | Lisans | Notlar |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Çok küçük, hızlı derlenir ve test için uygundur |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Daha iyi kalite, yine de hızlı derlenir |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Yüksek kalite, daha fazla RAM gerektirir |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Hugging Face'te lisansın kabul edilmesi gerekir |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Yüksek kalite; indirmesi daha büyük, derlenmesi daha uzun sürer |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Foundry Local kataloğunda zaten bulunur (karşılaştırma için kullanışlıdır) |

> **Lisans hatırlatması:** Kullanmadan önce modelin Hugging Face'teki lisansını mutlaka kontrol edin. Llama (gibi bazı modeller) indirmeden önce lisans sözleşmesini kabul etmenizi ve `huggingface-cli login` ile kimlik doğrulaması yapmanızı gerektirir.

---

## Kavramlar: Özel Modelleri Ne Zaman Kullanmalı?

| Senaryo | Neden Kendi Modelinizi Derlemelisiniz? |
|----------|----------------------|
| **İhtiyacınız olan model katalogda yok** | Foundry Local kataloğu seçilmiş modelleri içerir. İstediğiniz model listede yoksa kendiniz derleyin. |
| **İnce ayar yapılmış modeller** | Bir modeli alana özgü verilerle ince ayarladıysanız kendi ağırlıklarınızı derlemeniz gerekir. |
| **Belirli niceleme gereksinimleri** | Katalogdaki varsayılandan farklı bir hassasiyet veya niceleme stratejisi isteyebilirsiniz. |
| **Daha yeni model sürümleri** | Hugging Face'te yeni bir model yayımlandığında henüz Foundry Local kataloğunda bulunmayabilir. Kendiniz derleyerek modele hemen erişebilirsiniz. |
| **Araştırma ve deneme** | Üretim ortamında kullanacağınız seçeneğe karar vermeden önce farklı model mimarilerini, boyutlarını veya yapılandırmalarını yerel olarak denemek. |

---

## Özet

Bu laboratuvarda şunları öğrendiniz:

| Adım | Yaptığınız işlem |
|------|-------------|
| 1 | ONNX Runtime GenAI model oluşturucusunu yükleme |
| 2 | Hugging Face'ten `Qwen/Qwen3-0.6B` optimize edilmiş bir ONNX modeline derleme |
| 3 | SDK önbelleği keşfi için model meta verileri oluşturma |
| 4 | Derlenmiş modeli CLI'a kaydetme |
| 5 | CLI üzerinden özel modelle etkileşimli sohbet gerçekleştirme |
| 6 | Modeli OpenAI uyumlu REST API aracılığıyla sorgulama |
| 7 | OpenAI SDK kullanarak Python, JavaScript ve C üzerinden bağlanma# OpenAI SDK'sını kullanarak |
| 8 | Özel modeller için güncel SDK örneklerini keşfetme |

Uyumlu modellerin desteklenen bir mimariye, ONNX Runtime GenAI varlıklarına ve uygun yapılandırmaya sahip olması gerekir. OpenAI uyumlu API, istemcilerin yerel hizmet üzerinden kayıtlı bir modeli kullanmasını sağlar.

---

## Önemli çıkarımlar

| Kavram | Ayrıntı |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Hugging Face modellerini tek bir komutla niceleme uygulayarak ONNX biçimine dönüştürür |
| ONNX biçimi | Foundry Local, ONNX Runtime GenAI yapılandırmasına sahip ONNX modellerini gerektirir |
| Sohbet şablonları | Modelin belirteçleyicisi ve şablonu, istemlerin nasıl biçimlendirileceğini tanımlar |
| Donanım hedefleri | CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU)veya WebGPU için donanımınıza bağlı olarak derleyin |
| Niceleme | Daha düşük hassasiyet (int4) boyutu küçültür ve bazı doğruluk kayıpları karşılığında hızı artırır; fp16 GPU'larda yüksek kaliteyi korur |
| API uyumluluğu | Özel modeller, yerleşik modellerle aynı OpenAI uyumlu API'yi kullanır |
| Foundry Local SDK | Özel bir modeli keşfetmek için SDK'nın önbelleğini veya yerel kataloğunu yapılandırın |

---

## Ek kaynaklar

| Kaynak | Bağlantı |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local özel model kılavuzu | [Foundry Local için modelleri derleme](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 model ailesi | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive belgeleri | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Sonraki adımlar

Şuraya devam edin: [Bölüm 11: Yerel Modellerle Araç Çağırma](part11-tool-calling.md) yerel modellerinizin harici işlevleri nasıl çağırabileceğini öğrenmek için.

[← Bölüm 9: Whisper ile Ses Transkripsiyonu](part9-whisper-voice-transcription.md) | [Bölüm 11: Araç Çağırma →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->