![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ส่วนที่ 7: Zava Creative Writer - แอปพลิเคชันยอดเยี่ยมประจำบท

> **เป้าหมาย:** สำรวจแอปพลิเคชันแบบหลายเอเจนต์ที่เอเจนต์เฉพาะทางสี่ตัวร่วมมือกันร่างบทความสำหรับ Zava Retail DIY โดยใช้โมเดลภายในเครื่อง

นี่คือ **แล็บสรุปยอดเยี่ยม** ของเวิร์กช็อป ซึ่งรวบรวมทุกสิ่งที่คุณได้เรียนรู้ ได้แก่ การผสานรวม SDK (ส่วนที่ 3)การดึงข้อมูลจากข้อมูลภายในเครื่อง (ส่วนที่ 4)บทบาทของเอเจนต์ (ส่วนที่ 5)และการประสานงานหลายเอเจนต์ (ส่วนที่ 6) เข้าไว้ในแอปพลิเคชันที่สมบูรณ์ ซึ่งมีให้ใช้งานใน **Python**, **JavaScript**, และ **C#**.

---

## สิ่งที่คุณจะได้สำรวจ

| แนวคิด | ตำแหน่งใน Zava Writer |
|---------|----------------------------|
| การเตรียมโมเดล | การกำหนดค่าที่ใช้ร่วมกันจะเลือก ดาวน์โหลด และโหลดโมเดลภายในเครื่อง |
| การดึงข้อมูลแบบ RAG | เอเจนต์ผลิตภัณฑ์ค้นหาในแค็ตตาล็อกภายในเครื่อง |
| ความเชี่ยวชาญเฉพาะด้านของเอเจนต์ | เอเจนต์ 4 ตัวที่มีพรอมป์ต์ระบบแตกต่างกัน |
| เอาต์พุตแบบสตรีม | Writer ส่งโทเค็นแบบเรียลไทม์ |
| การส่งต่องานแบบมีโครงสร้าง | Researcher → JSON, Editor → การตัดสินใจแบบ JSON |
| วงจรป้อนกลับ | Editor สามารถขอให้แก้ไขได้สูงสุดสองครั้ง |

---

## สถาปัตยกรรม

Zava Creative Writer ใช้ **ไปป์ไลน์แบบลำดับขั้นที่มีการป้อนกลับซึ่งขับเคลื่อนด้วยตัวประเมิน**. การใช้งานทั้งสามภาษายึดสถาปัตยกรรมเดียวกัน:

![สถาปัตยกรรม Zava Creative Writer](../../../translated_images/th/part7-zava-architecture.6abd0d700b667bf6.webp)

### เอเจนต์ทั้งสี่

| เอเจนต์ | อินพุต | เอาต์พุต | วัตถุประสงค์ |
|-------|-------|--------|---------|
| **Researcher** | หัวข้อ + ข้อเสนอแนะเพิ่มเติม (ถ้ามี) | `{"web": [{url, name, description}, ...]}` | รวบรวมข้อมูลพื้นฐานด้วย LLM |
| **Product Search** | สตริงบริบทผลิตภัณฑ์ | รายการผลิตภัณฑ์ที่ตรงกัน | คิวรีที่สร้างโดย LLM + การค้นหาด้วยคำสำคัญในแค็ตตาล็อกภายในเครื่อง |
| **Writer** | การค้นคว้า + ผลิตภัณฑ์ + งานที่มอบหมาย + ข้อเสนอแนะ | ข้อความบทความแบบสตรีม (แบ่งที่ `---`) | ร่างบทความคุณภาพระดับนิตยสารแบบเรียลไทม์ |
| **Editor** | บทความ + ข้อเสนอแนะที่ Writer ให้กับตนเอง | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | ตรวจสอบคุณภาพและเริ่มการลองใหม่หากจำเป็น |

### ลำดับการทำงานของไปป์ไลน์

1. **Researcher** รับหัวข้อและจัดทำบันทึกการค้นคว้าแบบมีโครงสร้าง (JSON)
2. **Product Search** ค้นหาแค็ตตาล็อกผลิตภัณฑ์ภายในเครื่องโดยใช้คำค้นหาที่สร้างโดย LLM
3. **Writer** ผสานการค้นคว้า + ผลิตภัณฑ์ + งานที่มอบหมายเป็นบทความแบบสตรีม พร้อมต่อท้ายข้อเสนอแนะของตนเองหลัง `---` ตัวคั่น
4. **Editor** ตรวจสอบบทความและส่งคำตัดสินแบบ JSON กลับมา:
   - `"accept"` → ไปป์ไลน์เสร็จสมบูรณ์
   - `"revise"` → ส่งข้อเสนอแนะกลับไปยัง Researcher และ Writer (ลองใหม่ได้สูงสุด 2 ครั้ง)

> **สำคัญ:** Researcher สร้างบันทึกโดยใช้โมเดล แต่ไม่ได้ค้นหาเว็บหรือตรวจสอบแหล่งที่มา โปรดตรวจสอบข้อเท็จจริงและการอ้างอิงทั้งหมดก่อนนำบทความไปใช้ คำตัดสินของ Editor ก็สร้างโดยโมเดลเช่นกันและไม่ได้รับประกันคุณภาพ

หาก Editor ส่งคืน JSON ที่ไม่ถูกต้องหรือการตัดสินใจที่ไม่รู้จัก ไปป์ไลน์จะแจ้งข้อผิดพลาดแทนการถือว่าบทความได้รับการยอมรับ

---

## ข้อกำหนดเบื้องต้น

- ทำให้เสร็จ [ส่วนที่ 6: เวิร์กโฟลว์หลายเอเจนต์](part6-multi-agent-workflows.md)
- อุปกรณ์ที่รองรับและพื้นที่ดิสก์เพียงพอสำหรับ `phi-3.5-mini` โมเดล ซึ่งตัวอย่างจะดาวน์โหลดให้หากจำเป็น
- Python 3.11–3.14 สำหรับบริการ Python; Node.js 22 ขึ้นไปสำหรับ JavaScript; หรือ .NET 10 SDK สำหรับ C#

---

## แบบฝึกหัด

### แบบฝึกหัดที่ 1 - เรียกใช้ Zava Creative Writer

เลือกภาษาแล้วเรียกใช้แอปพลิเคชัน:

<details>
<summary><strong>🐍 Python - เว็บเซอร์วิส FastAPI</strong></summary>

เวอร์ชัน Python ทำงานเป็น **เว็บเซอร์วิส** ที่มี REST API เป็นตัวอย่างสำหรับเวิร์กช็อป ไม่ใช่แบ็กเอนด์ที่เสริมความแข็งแกร่งสำหรับใช้งานจริง

**การตั้งค่า (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**การตั้งค่า (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**เรียกใช้:**
```bash
uvicorn main:app --reload
```

**ทดสอบจากเทอร์มินัลอีกหน้าต่างหนึ่ง (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**ทดสอบจากเทอร์มินัลอีกหน้าต่างหนึ่ง (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

ปลายทางนี้ประกาศ `text/event-stream` แต่ส่ง JSON ที่คั่นด้วยบรรทัดใหม่แทน Server-Sent Events PowerShell อาจบัฟเฟอร์การตอบกลับ การแก้ไขของ Editor และระเบียนการประเมินขั้นสุดท้ายจะแสดงแยกกันคนละบรรทัด JSON

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

เวอร์ชัน JavaScript ทำงานเป็น **แอปพลิเคชัน CLI**, ซึ่งพิมพ์ความคืบหน้าของเอเจนต์และบทความลงในคอนโซลโดยตรง

**การตั้งค่า:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**เรียกใช้:**
```bash
node main.mjs
```

คุณจะเห็น:
1. สถานะการดาวน์โหลดและโหลดโมเดล Foundry Local
2. เอเจนต์แต่ละตัวทำงานตามลำดับพร้อมข้อความสถานะ
3. บทความสตรีมไปยังคอนโซลแบบเรียลไทม์
4. การยอมรับของ Editor/การตัดสินใจให้แก้ไข

</details>

<details>
<summary><strong>💜 C# - แอปคอนโซล .NET</strong></summary>

เวอร์ชัน C# ทำงานเป็นแอปพลิเคชันคอนโซล **.NET** โดยมีไปป์ไลน์และเอาต์พุตแบบสตรีมเหมือนกัน

**การตั้งค่า:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**เรียกใช้:**
```bash
dotnet run
```

รูปแบบเอาต์พุตเหมือนกับเวอร์ชัน JavaScript ได้แก่ ข้อความสถานะของเอเจนต์ บทความแบบสตรีม และคำตัดสินของ Editor

</details>

---

### แบบฝึกหัดที่ 2 - ศึกษาโครงสร้างโค้ด

การใช้งานแต่ละภาษามีองค์ประกอบเชิงตรรกะเหมือนกัน เปรียบเทียบโครงสร้าง:

**Python** (`src/api/`):
| ไฟล์ | วัตถุประสงค์ |
|------|---------|
| `foundry_config.py` | ตัวจัดการ Foundry Local, โมเดล และไคลเอ็นต์ที่ใช้ร่วมกัน |
| `orchestrator.py` | การประสานงานไปป์ไลน์พร้อมวงจรป้อนกลับ |
| `main.py` | ปลายทาง FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | การค้นคว้าด้วย LLM พร้อมเอาต์พุต JSON |
| `agents/product/product.py` | คิวรีที่สร้างโดย LLM + การค้นหาด้วยคำสำคัญ |
| `agents/writer/writer.py` | การสร้างบทความแบบสตรีม |
| `agents/editor/editor.py` | การตัดสินใจยอมรับ/หรือแก้ไขแบบ JSON |

**JavaScript** (`src/javascript/`):
| ไฟล์ | วัตถุประสงค์ |
|------|---------|
| `foundryConfig.mjs` | การกำหนดค่า Foundry Local และสถานะการดาวน์โหลดที่ใช้ร่วมกัน |
| `main.mjs` | ตัวประสานงาน + จุดเริ่มต้น CLI |
| `researcher.mjs` | เอเจนต์ค้นคว้าที่ใช้ LLM |
| `product.mjs` | การสร้างคิวรีด้วย LLM + การค้นหาด้วยคำสำคัญ |
| `writer.mjs` | การสร้างบทความแบบสตรีม (ตัวสร้างแบบ async) |
| `editor.mjs` | การยอมรับแบบ JSON/หรือการตัดสินใจให้แก้ไข |
| `products.mjs` | ข้อมูลแค็ตตาล็อกผลิตภัณฑ์ |

**C#** (`src/csharp/`):
| ไฟล์ | วัตถุประสงค์ |
|------|---------|
| `Program.cs` | ไปป์ไลน์ครบวงจร: โหลดโมเดล เอเจนต์ ตัวประสานงาน และวงจรป้อนกลับ |
| `ZavaCreativeWriter.csproj` | โปรเจ็กต์ .NET 10 ที่มีแพ็กเกจ Foundry Local + OpenAI |

> **หมายเหตุด้านการออกแบบ:** Python แยกเอเจนต์แต่ละตัวไว้ในไฟล์ของตนเอง/ไดเรกทอรี (เหมาะกับทีมขนาดใหญ่)JavaScript ใช้หนึ่งโมดูลต่อเอเจนต์ (เหมาะกับโปรเจ็กต์ขนาดกลาง)C# เก็บทุกอย่างไว้ในไฟล์เดียวโดยใช้ฟังก์ชันภายใน (เหมาะกับตัวอย่างที่ทำงานได้ในตัวเอง)ในการใช้งานจริง ให้เลือกรูปแบบที่เหมาะกับแนวทางของทีมคุณ

---

### แบบฝึกหัดที่ 3 - ติดตามการกำหนดค่าที่ใช้ร่วมกัน

เอเจนต์ทุกตัวในไปป์ไลน์ใช้ไคลเอ็นต์โมเดล Foundry Local ตัวเดียวกัน ศึกษาวิธีตั้งค่านี้ในแต่ละภาษา:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

ส่วนนี้แสดงวิธีที่นามแฝงกลายเป็นโมเดลที่โหลดแล้วและไคลเอ็นต์ HTTP ภายในเครื่อง เอเจนต์ทั้งหมดนำเข้า `client` และ `model_id`; ไฟล์ฉบับเต็มยังจัดการกรณีการตั้งค่าล้มเหลว และปิดไคลเอ็นต์ บริการ โมเดล และตัวจัดการเมื่อปิดระบบ

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

ส่วนนี้เริ่มบริการและเตรียมโมเดลก่อนสร้างไคลเอ็นต์ เอเจนต์ทั้งหมดนำเข้า `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - ส่วนต้นของ Program.cs</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

ฟังก์ชันเอเจนต์ใช้ `chatClient` ที่ใช้ร่วมกันภายในไฟล์เดียวกัน ตัวอย่างฉบับเต็มยังค้นหาผู้ให้บริการการทำงาน ซึ่งเป็นองค์ประกอบขณะรันไทม์ที่ช่วยเปิดใช้การเร่งความเร็วด้วยฮาร์ดแวร์ได้

</details>

> **รูปแบบหลัก:** เลือกโมเดล ดาวน์โหลดหากจำเป็น แล้วโหลดก่อนส่งคำขอ ตัวอย่าง Python เริ่มเว็บเซอร์วิสหลังโหลดเสร็จ ส่วน JavaScript และ C# เริ่มบริการก่อน ทั้งหมดใช้ URL ของบริการที่กำหนดแบบไดนามิก

---

### แบบฝึกหัดที่ 4 - ทำความเข้าใจวงจรป้อนกลับ

วงจรป้อนกลับทำให้ไปป์ไลน์นี้ "ฉลาด" โดย Editor สามารถส่งงานกลับไปแก้ไขได้ ติดตามตรรกะ:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**คำถามที่ควรพิจารณา:**
- เหตุใดจึงกำหนดขีดจำกัดการลองใหม่ไว้ที่ 2? จะเกิดอะไรขึ้นหากเพิ่มจำนวนนี้?
- เหตุใด Researcher จึงได้รับ `researchFeedback` แต่ Writer ได้รับ `editorFeedback`?
- จะเกิดอะไรขึ้นหาก Editor พูดว่า "แก้ไข" อยู่เสมอ?

---

### แบบฝึกหัดที่ 5 - ปรับเปลี่ยนเอเจนต์

ลองเปลี่ยนพฤติกรรมของเอเจนต์ตัวหนึ่ง แล้วสังเกตผลที่มีต่อไปป์ไลน์:

| การปรับเปลี่ยน | สิ่งที่ต้องเปลี่ยน |
|-------------|----------------|
| **Editor ที่เข้มงวดขึ้น** | เปลี่ยนพรอมป์ต์ระบบของ Editor ให้ขอแก้ไขอย่างน้อยหนึ่งครั้งเสมอ |
| **บทความที่ยาวขึ้น** | เปลี่ยนพรอมป์ต์ของ Writer จาก "800-1000 คำ" เป็น "1500-2000 คำ" |
| **ผลิตภัณฑ์อื่น** | เพิ่มหรือแก้ไขผลิตภัณฑ์ในแค็ตตาล็อกผลิตภัณฑ์ |
| **หัวข้อการค้นคว้าใหม่** | เปลี่ยนค่าเริ่มต้น `researchContext` เป็นหัวข้ออื่น |
| **Researcher ที่ส่งคืนเฉพาะ JSON** | กำหนดให้ Researcher ส่งคืน 10 รายการแทนที่จะเป็น 3-5 รายการ |

> **เคล็ดลับ:** เนื่องจากทั้งสามภาษาใช้สถาปัตยกรรมเดียวกัน คุณจึงปรับเปลี่ยนแบบเดียวกันในภาษาใดก็ได้ที่คุณถนัดที่สุด

---

### แบบฝึกหัดที่ 6 - เพิ่มเอเจนต์ตัวที่ห้า

ขยายไปป์ไลน์ด้วยเอเจนต์ใหม่ ตัวอย่างแนวคิด:

| เอเจนต์ | ตำแหน่งในไปป์ไลน์ | วัตถุประสงค์ |
|-------|-------------------|---------|
| **Fact-Checker** | หลัง Writer ก่อน Editor | ตรวจสอบข้อกล่าวอ้างกับข้อมูลการค้นคว้า |
| **SEO Optimiser** | หลัง Editor ยอมรับ | เพิ่มคำอธิบายเมตา คำสำคัญ และ slug |
| **Illustrator** | หลัง Editor ยอมรับ | สร้างพรอมป์ต์ภาพประกอบสำหรับบทความ |
| **Translator** | หลัง Editor ยอมรับ | แปลบทความเป็นภาษาอื่น |

**ขั้นตอน:**
1. เขียนพรอมป์ต์ระบบของเอเจนต์
2. สร้างฟังก์ชันเอเจนต์ (ให้สอดคล้องกับรูปแบบที่มีอยู่ในภาษาของคุณ)
3. แทรกเอเจนต์ลงในตัวประสานงาน ณ จุดที่เหมาะสม
4. อัปเดต/การบันทึกเอาต์พุตเพื่อแสดงส่วนร่วมของเอเจนต์ใหม่

---

## Foundry Local และเอเจนต์ทำงานร่วมกันอย่างไร

แอปพลิเคชันนี้ใช้การเรียกแชตทั่วไปและพรอมป์ต์ที่มุ่งเน้นเพื่อสร้างเอเจนต์เฉพาะทาง การประสานงานเขียนไว้ในแอปพลิเคชัน ไม่ได้จัดเตรียมโดยเฟรมเวิร์กเอเจนต์:

| เลเยอร์ | องค์ประกอบ | บทบาท |
|-------|-----------|------|
| **รันไทม์** | Foundry Local | ดาวน์โหลด จัดการ และให้บริการโมเดลภายในเครื่อง |
| **ไคลเอ็นต์** | OpenAI SDK | ส่งคำขอสร้างแชตไปยังปลายทางภายในเครื่อง |
| **เอเจนต์** | พรอมป์ต์ระบบ + การเรียกแชต | พฤติกรรมเฉพาะทางผ่านคำสั่งที่มุ่งเน้น |
| **ตัวประสานงาน** | ตัวประสานงานไปป์ไลน์ | จัดการการไหลของข้อมูล ลำดับขั้น และวงจรป้อนกลับ |

ประเด็นสำคัญคือ แนวคิดการประสานงานทั่วไปแบบเดียวกันสามารถใช้กับปลายทางภายในเครื่องได้ ความสามารถของโมเดล คุณภาพเอาต์พุต และ API ที่รองรับอาจแตกต่างจากบริการคลาวด์ หากต้องการแนวทางที่ใช้เฟรมเวิร์กแยกต่างหาก โปรดดู [Foundry Local กับ Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## ประเด็นสำคัญที่ได้เรียนรู้

| แนวคิด | สิ่งที่คุณได้เรียนรู้ |
|---------|-----------------|
| สถาปัตยกรรมแอปพลิเคชัน | วิธีจัดโครงสร้างตัวอย่างหลายเอเจนต์ด้วยการกำหนดค่าที่ใช้ร่วมกันและเอเจนต์แยกกัน |
| การเตรียมโมเดล | วิธีเลือก แคช โหลด และเชื่อมต่อกับโมเดล |
| ความเชี่ยวชาญเฉพาะด้านของเอเจนต์ | เอเจนต์ทั้ง 4 ตัวมีคำสั่งที่มุ่งเน้นและรูปแบบเอาต์พุตเฉพาะ |
| การสร้างแบบสตรีม | Writer ส่งโทเค็นแบบเรียลไทม์ ช่วยให้ส่วนติดต่อผู้ใช้ตอบสนองได้รวดเร็ว |
| วงจรป้อนกลับ | การลองใหม่ตามการตัดสินใจของ Editor สามารถขอให้แก้ไขได้ แต่ยังต้องตรวจสอบเอาต์พุต |
| รูปแบบข้ามภาษา | สถาปัตยกรรมเดียวกันใช้ได้กับ Python, JavaScript และ C# |
| API ภายในเครื่อง | Foundry Local ให้บริการปลายทางที่เข้ากันได้กับ OpenAI สำหรับการอนุมานภายในเครื่อง |

---

## ขั้นตอนถัดไป

ไปต่อที่ [ส่วนที่ 8: การพัฒนาที่ขับเคลื่อนด้วยการประเมินผล](part8-evaluation-led-development.md) เพื่อสร้างกรอบการประเมินเอเจนต์อย่างเป็นระบบ โดยใช้ชุดข้อมูลอ้างอิง การตรวจสอบตามกฎ และการให้คะแนนด้วย LLM-as-judge

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->