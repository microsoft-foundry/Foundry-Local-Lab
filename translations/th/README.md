<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# เวิร์กช็อป Foundry Local - สร้างแอป AI บนอุปกรณ์

เวิร์กช็อปลงมือปฏิบัติสำหรับการรันโมเดลภาษาในเครื่องของคุณและสร้างแอปอัจฉริยะด้วย [Foundry Local](https://foundrylocal.ai) และ [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local คืออะไร?** Foundry Local คือรันไทม์ขนาดเล็กที่ช่วยให้คุณดาวน์โหลด จัดการ และให้บริการโมเดลภาษาบนฮาร์ดแวร์ของคุณทั้งหมด โดยมี **API ที่เข้ากันได้กับ OpenAI** เพื่อให้เครื่องมือหรือ SDK ใด ๆ ที่รองรับ OpenAI เชื่อมต่อได้ โดยไม่ต้องมีบัญชีคลาวด์

### 🌐 รองรับหลายภาษา

#### รองรับผ่าน GitHub Action (อัปเดตอัตโนมัติอยู่เสมอ)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ภาษาอาหรับ](../ar/README.md) | [ภาษาเบงกาลี](../bn/README.md) | [ภาษาบัลแกเรีย](../bg/README.md) | [ภาษาพม่า (เมียนมา)](../my/README.md) | [ภาษาจีน (ตัวย่อ)](../zh-CN/README.md) | [ภาษาจีน (ตัวเต็ม ฮ่องกง)](../zh-HK/README.md) | [ภาษาจีน (ตัวเต็ม มาเก๊า)](../zh-MO/README.md) | [ภาษาจีน (ตัวเต็ม ไต้หวัน)](../zh-TW/README.md) | [ภาษาโครเอเชีย](../hr/README.md) | [ภาษาเช็ก](../cs/README.md) | [ภาษาเดนมาร์ก](../da/README.md) | [ภาษาดัตช์](../nl/README.md) | [ภาษาเอสโตเนีย](../et/README.md) | [ภาษาฟินแลนด์](../fi/README.md) | [ภาษาฝรั่งเศส](../fr/README.md) | [ภาษาเยอรมัน](../de/README.md) | [ภาษากรีก](../el/README.md) | [ภาษาฮีบรู](../he/README.md) | [ภาษาฮินดี](../hi/README.md) | [ภาษาฮังการี](../hu/README.md) | [ภาษาอินโดนีเซีย](../id/README.md) | [ภาษาอิตาลี](../it/README.md) | [ภาษาญี่ปุ่น](../ja/README.md) | [ภาษากันนาดา](../kn/README.md) | [ภาษาเขมร](../km/README.md) | [ภาษาเกาหลี](../ko/README.md) | [ภาษาลิทัวเนีย](../lt/README.md) | [ภาษามาเลย์](../ms/README.md) | [ภาษามลยาฬัม](../ml/README.md) | [ภาษามราฐี](../mr/README.md) | [ภาษาเนปาล](../ne/README.md) | [ภาษาไนจีเรียนพิดจิน](../pcm/README.md) | [ภาษานอร์เวย์](../no/README.md) | [ภาษาเปอร์เซีย (ฟาร์ซี)](../fa/README.md) | [ภาษาโปแลนด์](../pl/README.md) | [ภาษาโปรตุเกส (บราซิล)](../pt-BR/README.md) | [ภาษาโปรตุเกส (โปรตุเกส)](../pt-PT/README.md) | [ภาษาปัญจาบี (อักษรคุรมุขี)](../pa/README.md) | [ภาษาโรมาเนีย](../ro/README.md) | [ภาษารัสเซีย](../ru/README.md) | [ภาษาเซอร์เบีย (ซีริลลิก)](../sr/README.md) | [ภาษาสโลวัก](../sk/README.md) | [ภาษาสโลวีเนีย](../sl/README.md) | [ภาษาสเปน](../es/README.md) | [ภาษาสวาฮีลี](../sw/README.md) | [ภาษาสวีเดน](../sv/README.md) | [ภาษาตากาล็อก (ฟิลิปิโน)](../tl/README.md) | [ภาษาทมิฬ](../ta/README.md) | [ภาษาเตลูกู](../te/README.md) | [ภาษาไทย](./README.md) | [ภาษาตุรกี](../tr/README.md) | [ภาษายูเครน](../uk/README.md) | [ภาษาอูรดู](../ur/README.md) | [ภาษาเวียดนาม](../vi/README.md)

> **ต้องการโคลนในเครื่องของคุณเองใช่ไหม?**
>
> ที่เก็บข้อมูลนี้มีคำแปลมากกว่า 50 ภาษา ซึ่งทำให้ขนาดดาวน์โหลดเพิ่มขึ้นอย่างมาก หากต้องการโคลนโดยไม่รวมคำแปล ให้ใช้ sparse checkout:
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
> วิธีนี้จะดาวน์โหลดทุกอย่างที่จำเป็นสำหรับการเรียนหลักสูตรนี้ โดยใช้เวลาดาวน์โหลดน้อยลงมาก
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## วัตถุประสงค์การเรียนรู้

เมื่อจบเวิร์กช็อปนี้ คุณจะสามารถ:

| # | วัตถุประสงค์ |
|---|-----------|
| 1 | ติดตั้ง Foundry Local และจัดการโมเดลด้วย CLI |
| 2 | ใช้ Foundry Local SDK API เพื่อจัดการโมเดลผ่านโปรแกรมได้อย่างเชี่ยวชาญ |
| 3 | เชื่อมต่อกับเซิร์ฟเวอร์อนุมานภายในเครื่องโดยใช้ SDK สำหรับ Python, JavaScript และ C# SDK |
| 4 | สร้างระบบ Retrieval-Augmented Generation (RAG) ที่ใช้ข้อมูลของคุณเองเป็นพื้นฐานในการสร้างคำตอบ |
| 5 | สร้างเอเจนต์ AI ที่มีคำสั่งและบทบาทประจำ |
| 6 | ประสานเวิร์กโฟลว์แบบหลายเอเจนต์ที่มีวงจรป้อนกลับ |
| 7 | สำรวจแอปตัวอย่างระดับใช้งานจริง - Zava Creative Writer |
| 8 | สร้างเฟรมเวิร์กการประเมินด้วยชุดข้อมูลอ้างอิงและการให้คะแนนแบบ LLM-as-judge |
| 9 | ถอดเสียงด้วย Whisper - แปลงเสียงเป็นข้อความบนอุปกรณ์โดยใช้ Foundry Local SDK |
| 10 | คอมไพล์และเรียกใช้โมเดลแบบกำหนดเองหรือจาก Hugging Face ด้วย ONNX Runtime GenAI และ Foundry Local |
| 11 | ให้โมเดลในเครื่องเรียกใช้ฟังก์ชันภายนอกด้วยรูปแบบการเรียกใช้เครื่องมือ |
| 12 | สร้าง UI บนเบราว์เซอร์สำหรับ Zava Creative Writer พร้อมการสตรีมแบบเรียลไทม์ |

---

## ข้อกำหนดเบื้องต้น

| ข้อกำหนด | รายละเอียด |
|-------------|---------|
| **ฮาร์ดแวร์** | ข้อกำหนดแตกต่างกันไปตามโมเดลและตัวให้บริการการประมวลผล โปรดเตรียมหน่วยความจำและพื้นที่ดิสก์ให้เพียงพอสำหรับตัวแปรที่เลือก |
| **ระบบปฏิบัติการ** | Windows, macOS บน Apple silicon หรือ Linux ที่รองรับ ดู [แพลตฟอร์มที่รองรับ](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | ติดตั้งผ่าน `winget install Microsoft.FoundryLocal` (Windows) หรือ `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS)ดู [ข้อมูลอ้างอิง CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) และ [รุ่นที่เผยแพร่](https://github.com/microsoft/Foundry-Local/releases) สำหรับรายละเอียดการติดตั้ง |
| **รันไทม์ภาษาโปรแกรม** | **Python 3.11–3.14**, **.NET 10 SDK**, หรือ **Node.js 22+**, ขึ้นอยู่กับแนวทางที่คุณเลือก |
| **Git** | สำหรับโคลนที่เก็บข้อมูลนี้ |

---

## เริ่มต้นใช้งาน

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| ภาษา | เริ่มต้นอย่างรวดเร็ว |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## ส่วนต่าง ๆ ของเวิร์กช็อป

### ส่วนที่ 1: เริ่มต้นใช้งาน Foundry Local

**คู่มือแล็บ:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local คืออะไรและทำงานอย่างไร
- ติดตั้ง CLI บน Windows และ macOS
- สำรวจโมเดล - แสดงรายการ ดาวน์โหลด และเรียกใช้
- ทำความเข้าใจชื่อแทนโมเดลและพอร์ตแบบไดนามิก

---

### ส่วนที่ 2: เจาะลึก Foundry Local SDK

**คู่มือแล็บ:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- เหตุใดจึงควรใช้ SDK แทน CLI เพื่อพัฒนาแอปพลิเคชัน
- รูปแบบการใช้งาน SDK ปัจจุบันสำหรับ Python, JavaScript และ C#
- การจัดการบริการ การเรียกดูแค็ตตาล็อก และวงจรการทำงานของโมเดล (ดาวน์โหลด โหลด และยกเลิกการโหลด)
- รูปแบบเริ่มต้นอย่างรวดเร็ว: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- ข้อมูลเมตาของโมเดล ชื่อแทน และการเลือกตัวแปรตามฮาร์ดแวร์

---

### ส่วนที่ 3: SDK และ API

**คู่มือแล็บ:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- เชื่อมต่อกับ Foundry Local จาก Python, JavaScript และ C#
- ใช้ Foundry Local SDK เพื่อจัดการบริการผ่านโปรแกรม
- สตรีมการตอบกลับแชตผ่าน API ที่เข้ากันได้กับ OpenAI
- ข้อมูลอ้างอิงเมธอด SDK สำหรับแต่ละภาษา

**ตัวอย่างโค้ด:**

| ภาษา | ไฟล์ | คำอธิบาย |
|----------|------|-------------|
| Python | `python/foundry-local.py` | แชตแบบสตรีมพื้นฐาน |
| C# | `csharp/BasicChat.cs` | แชตแบบสตรีมด้วย .NET |
| JavaScript | `javascript/foundry-local.mjs` | แชตแบบสตรีมด้วย Node.js |

---

### ส่วนที่ 4: Retrieval-Augmented Generation (RAG)

**คู่มือแล็บ:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG คืออะไรและเหตุใดจึงสำคัญ
- สร้างฐานความรู้ในหน่วยความจำ
- ค้นคืนด้วยคะแนนจากคำสำคัญที่ตรงกัน
- ประกอบพรอมป์ต์ระบบที่มีข้อมูลรองรับ
- เรียกใช้ระบบ RAG แบบครบวงจรบนอุปกรณ์

**ตัวอย่างโค้ด:**

| ภาษา | ไฟล์ |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### ส่วนที่ 5: สร้างเอเจนต์ AI

**คู่มือแล็บ:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- เอเจนต์ AI คืออะไร (เทียบกับการเรียกใช้ LLM โดยตรง)
- รูปแบบ `ChatAgent` และ Microsoft Agent Framework
- คำสั่งระบบ บทบาท และบทสนทนาหลายรอบ
- เอาต์พุตที่มีโครงสร้าง (JSON) จากเอเจนต์

**ตัวอย่างโค้ด:**

| ภาษา | ไฟล์ | คำอธิบาย |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | เอเจนต์เดี่ยวที่ใช้ Agent Framework |
| C# | `csharp/SingleAgent.cs` | เอเจนต์เดี่ยว (รูปแบบ ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | เอเจนต์เดี่ยว (รูปแบบ ChatAgent) |

---

### ส่วนที่ 6: เวิร์กโฟลว์แบบหลายเอเจนต์

**คู่มือแล็บ:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- ไปป์ไลน์หลายเอเจนต์: นักวิจัย → นักเขียน → บรรณาธิการ
- การประสานงานแบบลำดับขั้นและวงจรป้อนกลับ
- การกำหนดค่าร่วมกันและการส่งต่องานแบบมีโครงสร้าง
- ออกแบบเวิร์กโฟลว์หลายเอเจนต์ของคุณเอง

**ตัวอย่างโค้ด:**

| ภาษา | ไฟล์ | คำอธิบาย |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | ไปป์ไลน์สามเอเจนต์ |
| C# | `csharp/MultiAgent.cs` | ไปป์ไลน์สามเอเจนต์ |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | ไปป์ไลน์สามเอเจนต์ |

---

### ส่วนที่ 7: Zava Creative Writer - แอปพลิเคชันโครงงานสรุป

**คู่มือแล็บ:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- แอปหลายเอเจนต์ระดับใช้งานจริงที่มีเอเจนต์เฉพาะทาง 4 ตัว
- ไปป์ไลน์แบบลำดับขั้นพร้อมวงจรป้อนกลับที่ขับเคลื่อนด้วยตัวประเมิน
- เอาต์พุตแบบสตรีม การค้นหาแค็ตตาล็อกผลิตภัณฑ์ และการส่งต่องาน JSON แบบมีโครงสร้าง
- การใช้งานฉบับเต็มใน Python (FastAPI), JavaScript (CLI ของ Node.js), และ C# (คอนโซล .NET)

**ตัวอย่างโค้ด:**

| ภาษา | ไดเรกทอรี | คำอธิบาย |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | บริการเว็บ FastAPI พร้อมตัวประสานงาน |
| JavaScript | `zava-creative-writer-local/src/javascript/` | แอปพลิเคชัน CLI ของ Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | แอปพลิเคชันคอนโซล .NET 10 |

---

### ส่วนที่ 8: การพัฒนาที่ขับเคลื่อนด้วยการประเมินผล

**คู่มือแล็บ:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- สร้างเฟรมเวิร์กการประเมินอย่างเป็นระบบสำหรับเอเจนต์ AI โดยใช้ชุดข้อมูลอ้างอิง
- การตรวจสอบตามกฎ (ความยาว ความครอบคลุมของคำสำคัญ และคำต้องห้าม) + การให้คะแนนแบบ LLM-as-judge
- เปรียบเทียบพรอมป์ต์หลายรูปแบบแบบเคียงข้างกัน พร้อมตารางสรุปคะแนน
- ต่อยอดรูปแบบเอเจนต์ Zava Editor จากส่วนที่ 7 ให้เป็นชุดทดสอบออฟไลน์
- Python, JavaScript และ C# แนวทาง

**ตัวอย่างโค้ด:**

| ภาษา | ไฟล์ | คำอธิบาย |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | เฟรมเวิร์กการประเมิน |
| C# | `csharp/AgentEvaluation.cs` | เฟรมเวิร์กการประเมิน |
| JavaScript | `javascript/foundry-local-eval.mjs` | เฟรมเวิร์กการประเมิน |

---

### ส่วนที่ 9: ถอดเสียงด้วย Whisper

**คู่มือแล็บ:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- ถอดเสียงเป็นข้อความโดยใช้ OpenAI Whisper ที่ทำงานในเครื่อง
- ประมวลผลเสียงโดยคำนึงถึงความเป็นส่วนตัวเป็นหลัก - เสียงจะไม่ออกจากอุปกรณ์ของคุณ
- Python, JavaScript และ C# แนวทาง; ตัวอย่าง JavaScript ใช้ `AudioSession`
- มีไฟล์เสียงตัวอย่างธีม Zava สำหรับฝึกปฏิบัติ

**ตัวอย่างโค้ด:**

| ภาษา | ไฟล์ | คำอธิบาย |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | การถอดเสียงด้วย Whisper |
| C# | `csharp/WhisperTranscription.cs` | การถอดเสียงพูดด้วย Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | การถอดเสียงพูดด้วย Whisper |

> **หมายเหตุ:** ตัวอย่างใช้ Foundry Local SDK เพื่อดาวน์โหลดและโหลดโมเดล Whisper จากนั้นถอดเสียงโดยใช้เซสชันเสียงแบบเนทีฟหรือไคลเอ็นต์ ตรวจสอบแค็ตตาล็อกเพื่อดูชื่อเรียก Whisper ที่พร้อมใช้งาน การดาวน์โหลดโมเดลต้องเชื่อมต่ออินเทอร์เน็ต ส่วนการอนุมานจะทำงานในเครื่อง

---

### ส่วนที่ 10: การใช้โมเดลแบบกำหนดเองหรือจาก Hugging Face

**คู่มือเวิร์กช็อป:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- คอมไพล์โมเดล Hugging Face เป็นรูปแบบ ONNX ที่ปรับแต่งประสิทธิภาพแล้วด้วยตัวสร้างโมเดล ONNX Runtime GenAI
- การคอมไพล์เฉพาะฮาร์ดแวร์ (CPU, NVIDIA GPU, DirectML, WebGPU) และการควอนไทซ์ (int4, fp16, bf16)
- สร้างไฟล์การกำหนดค่าเทมเพลตแชตสำหรับ Foundry Local
- เพิ่มโมเดลที่คอมไพล์แล้วลงในแคช Foundry Local
- เรียกใช้โมเดลแบบกำหนดเองผ่าน CLI, REST API และ OpenAI SDK
- ตัวอย่างอ้างอิง: การคอมไพล์ Qwen/Qwen3-0.6B ตั้งแต่ต้นจนจบ

---

### ส่วนที่ 11: การเรียกใช้เครื่องมือด้วยโมเดลในเครื่อง

**คู่มือเวิร์กช็อป:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- เปิดให้โมเดลในเครื่องเรียกใช้ฟังก์ชันภายนอก (เครื่องมือ/การเรียกใช้ฟังก์ชัน)
- กำหนดสคีมาของเครื่องมือโดยใช้รูปแบบการเรียกใช้ฟังก์ชันของ OpenAI
- จัดการลำดับการสนทนาแบบหลายรอบสำหรับการเรียกใช้เครื่องมือ
- เรียกใช้เครื่องมือในเครื่องและส่งผลลัพธ์กลับไปยังโมเดล
- ตรวจสอบความสามารถของโมเดลก่อนใช้การเรียกใช้เครื่องมือ
- ใช้ไคลเอ็นต์ที่เข้ากันได้กับ OpenAI เพื่อเรียกใช้เครื่องมือ

**ตัวอย่างโค้ด:**

| ภาษา | ไฟล์ | คำอธิบาย |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | การเรียกใช้เครื่องมือด้านสภาพอากาศ/เครื่องมือด้านประชากร |
| C# | `csharp/ToolCalling.cs` | การเรียกใช้เครื่องมือด้วย .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | การเรียกใช้เครื่องมือด้วยไคลเอ็นต์ OpenAI |

---

### ส่วนที่ 12: การสร้าง UI เว็บสำหรับ Zava Creative Writer

**คู่มือเวิร์กช็อป:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- เพิ่มส่วนหน้าสำหรับเบราว์เซอร์ให้กับ Zava Creative Writer
- ให้บริการ UI ที่ใช้ร่วมกันจาก Python (FastAPI), JavaScript (Node.js HTTP), และ C# (ASP.NET Core)
- ใช้ NDJSON แบบสตรีมในเบราว์เซอร์ด้วย Fetch API และ ReadableStream
- ป้ายสถานะเอเจนต์แบบเรียลไทม์และการสตรีมข้อความบทความแบบสด

**โค้ด (UI ที่ใช้ร่วมกัน):**

| ไฟล์ | คำอธิบาย |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | เค้าโครงหน้า |
| `zava-creative-writer-local/ui/style.css` | การจัดรูปแบบ |
| `zava-creative-writer-local/ui/app.js` | ตัวอ่านสตรีมและตรรกะการอัปเดต DOM |

**ส่วนเพิ่มเติมของแบ็กเอนด์:**

| ภาษา | ไฟล์ | คำอธิบาย |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | อัปเดตให้ให้บริการ UI แบบสแตติก |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | เซิร์ฟเวอร์ HTTP ใหม่ที่ครอบตัวประสานการทำงาน |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | โปรเจ็กต์ ASP.NET Core minimal API ใหม่ |

---

### ส่วนที่ 13: เวิร์กช็อปเสร็จสมบูรณ์

**คู่มือเวิร์กช็อป:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- สรุปทุกสิ่งที่คุณสร้างตลอดทั้ง 12 ส่วน
- แนวคิดเพิ่มเติมสำหรับการต่อยอดแอปพลิเคชันของคุณ
- ลิงก์ไปยังแหล่งข้อมูลและเอกสารประกอบ

---

## โครงสร้างโปรเจ็กต์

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

## แหล่งข้อมูล

| แหล่งข้อมูล | ลิงก์ |
|----------|------|
| เว็บไซต์ Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| แค็ตตาล็อกโมเดล | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| GitHub ของ Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| คู่มือเริ่มต้นใช้งาน | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| ข้อมูลอ้างอิง Foundry Local SDK | [Microsoft Learn - ข้อมูลอ้างอิง SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## ใบอนุญาต

โปรเจ็กต์นี้อยู่ภายใต้ใบอนุญาต [MIT](../../LICENSE).

---

**ขอให้สนุกกับการสร้าง! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->