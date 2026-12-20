![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ส่วนที่ 3: การใช้ Foundry Local SDK กับ OpenAI

> **เป้าหมาย:** เชื่อมต่อกับโมเดลภายในเครื่องและสังเกตการตอบกลับแบบสตรีม

## ภาพรวม

ในส่วนที่ 2 คุณได้เรียนรู้ว่า Foundry Local SDK เตรียมโมเดลอย่างไร ในแล็บนี้ คุณจะถามคำถามผ่านเซสชันแบบ native หรือไคลเอนต์ที่เข้ากันได้กับ OpenAI

SDK จัดการ **ส่วนควบคุม**: การค้นหา ดาวน์โหลด และโหลดโมเดล ส่วน **ส่วนข้อมูล**, ไคลเอนต์ OpenAI สามารถส่งคำขอแชตไปยังบริการเว็บภายในเครื่องซึ่งเป็นตัวเลือกเสริมได้ ขณะที่เซสชันแบบ native ทำงานภายในโปรเซส เลือก Python, JavaScript หรือ C#.

![สถาปัตยกรรม SDK](../../../translated_images/th/part3-sdk-architecture.9925e51f20a277e5.webp)

## วัตถุประสงค์การเรียนรู้

เมื่อจบแล็บนี้ คุณจะสามารถ:

- เตรียมโมเดลด้วย Foundry Local SDK
- อธิบายบริการเว็บเสริมและ URL ภายในเครื่องของบริการได้
- ส่งคำขอแชตให้เสร็จสมบูรณ์โดยใช้เซสชันแบบ native หรือไคลเอนต์ OpenAI SDK
- อธิบายความแตกต่างระหว่างการสตรีมกับการรับคำตอบฉบับสมบูรณ์ได้
- เปรียบเทียบการแชตแบบ native ภายในโปรเซสกับ HTTP ที่เข้ากันได้กับ OpenAI

---

## ข้อกำหนดเบื้องต้น

ทำให้เสร็จ [ส่วนที่ 1](part1-getting-started.md) และ [ส่วนที่ 2](part2-foundry-local-sdk.md). ติดตั้ง Python 3.11–3.14, Node.js 22 ขึ้นไป หรือ .NET 10 SDK สำหรับแทร็กที่เลือก ช่วงเวอร์ชัน Python ยังครอบคลุมข้อกำหนดของ Agent Framework ในเวิร์กช็อปด้วย

โปรเจกต์ C# กำหนดเป้าหมายเป็น .NET 10 ดู [วงจรการสนับสนุนของ .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

คุณต้องเชื่อมต่ออินเทอร์เน็ตเพื่อดาวน์โหลดแพ็กเกจและโมเดลในครั้งแรก ความพร้อมใช้งานของโมเดลและการรองรับฮาร์ดแวร์แตกต่างกันไป ใช้ `foundry model list` เพื่อดูอ alias ที่อุปกรณ์ของคุณรองรับ

---

## แบบฝึกหัดในแล็บ

### แบบฝึกหัดที่ 1: ตั้งค่าสภาพแวดล้อม

ใช้ไฟล์ manifest ของ dependencies ที่มาพร้อมกับตัวอย่างที่คุณเลือก วิธีนี้จะช่วยให้ API ที่ติดตั้งและตัวอย่างเป็นชุดเดียวกัน แทนที่จะนำ SDK คนละรุ่นมาผสมกัน

<details>
<summary><b>🐍 Python</b></summary>

จากรูทของ repository ให้สร้างและเปิดใช้งานสภาพแวดล้อมเสมือน:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

บน macOS หรือ Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

แพ็กเกจ Foundry รุ่นปัจจุบันคือ `foundry-local-sdk`โดยนำเข้าด้วยชื่อ `foundry_local_sdk`; `openai` มีไคลเอนต์ ส่วน `foundry_local` การนำเข้าและ `FoundryLocalManager(alias)` การเริ่มต้นระบบเป็น API รุ่นเก่า ดู [คู่มือการย้ายระบบ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

โปรเจกต์ติดตั้ง `foundry-local-sdk` และ `openai`เวอร์ชัน SDK ถูกกำหนดโดย `package.json` ของโปรเจกต์: ตรวจสอบก่อนใช้ตัวอย่างจากรุ่นอื่น

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

โปรเจกต์ใช้แพ็กเกจ Foundry Local และ OpenAI NuGet สำหรับโปรเจกต์ใหม่ ให้ใช้ [การกำหนดค่าโปรเจกต์ SDK ปัจจุบัน](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) และคำแนะนำเกี่ยวกับ execution provider เฉพาะแพลตฟอร์ม ไฟล์โปรเจกต์รุ่นเก่าที่อ้างอิงแพ็กเกจ `0.9.x` WinML เป็นแบบเก่า อย่านำการตั้งค่าของไฟล์เหล่านั้นมาผสมกับคำแนะนำ SDK ปัจจุบันโดยไม่ย้ายระบบก่อน

</details>

### แบบฝึกหัดที่ 2: เรียกใช้การตอบแชตแบบสตรีม

เปิดตัวอย่างฉบับสมบูรณ์สำหรับแทร็กของคุณ แล้วไล่ดูขั้นตอนเหล่านี้ก่อนเรียกใช้:

1. **เริ่มต้นตัวจัดการ** และดึงโมเดลตาม alias จากแค็ตตาล็อก
2. **ดาวน์โหลดและโหลดโมเดล** เพื่อให้พร้อมสำหรับการอนุมาน
3. **เลือกเส้นทางการส่งคำขอ:** Python และ C# ใช้บริการเว็บภายในเครื่องและไคลเอนต์ OpenAI ส่วน JavaScript สร้าง `ChatSession`แบบ native จึงไม่เริ่มบริการเว็บ
4. **ส่งคำขอแชตให้เสร็จสมบูรณ์** โดยใช้โมเดลที่โหลดไว้ พิมพ์แต่ละข้อความส่วนย่อยเมื่อได้รับ จากนั้นล้างทรัพยากร

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

อ่าน [`foundry-local.py`](../../../python/foundry-local.py)จากนั้นเรียกใช้จากไดเรกทอรี `python` :

```bash
python foundry-local.py
```

มองหา `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`และ `model.download()` / `model.load()`หลังจาก `manager.start_web_service()`ตัวอย่างจะสร้าง URL ฐานของ OpenAI จาก `manager.urls[0]`คีย์ API เป็นค่าตัวอย่างสำหรับปลายทางภายในเครื่องนี้

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

อ่าน [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)จากนั้นเรียกใช้จากไดเรกทอรี `javascript` :

```bash
node foundry-local.mjs
```

ตัวจัดการคือค่าที่ส่งกลับจาก `FoundryLocalManager.create()`ตัวอย่างดึงและโหลดโมเดลผ่าน `manager.catalog`จากนั้นสร้าง `ChatSession` และ `Request`ลูป `for await` จะพิมพ์รายการข้อความจาก `processStreamingRequest()`เซสชัน โมเดล และตัวจัดการจะถูกล้างทรัพยากรใน `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

อ่าน [`BasicChat.cs`](../../../csharp/BasicChat.cs)เราเตอร์ของ repository จะเรียกใช้ตัวอย่างนี้จากไดเรกทอรี `csharp` :

```bash
dotnet run chat
```

ทำตามขั้นตอน `CreateAsync`การค้นหาในแค็ตตาล็อก การดาวน์โหลดและโหลด จากนั้นเรียกใช้ OpenAI `ChatClient` หากต้องการตัวอย่างปัจจุบันอีกตัวอย่างหนึ่ง ให้ดู [ตัวอย่าง C# ของเว็บเซิร์ฟเวอร์](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

คุณควรเห็นคำตอบสำหรับคำถามเกี่ยวกับอัตราส่วนทองคำ ถ้อยคำที่แน่นอนอาจแตกต่างกัน ในการเรียกใช้ครั้งแรก การดาวน์โหลดโมเดลหรือ execution provider อาจใช้เวลา หากไม่มี alias ที่ต้องการ ให้เลือกโมเดลแชตอื่นจากแค็ตตาล็อก

> **การแก้ไขปัญหา:** หากไคลเอนต์ OpenAI เชื่อมต่อไม่ได้ ให้ตรวจสอบว่าบริการเว็บเริ่มทำงานก่อนอ่าน URL และไคลเอนต์ใช้ URL ดังกล่าวพร้อม `/v1`อย่าใช้พอร์ตที่คาดเดาเอง สำหรับการตั้งค่าและการลงทะเบียน provider ในปัจจุบัน ให้เปรียบเทียบกับ [ตัวอย่างการผสานรวมอย่างเป็นทางการ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

บน Windows หากเอาต์พุต Python ที่เปลี่ยนเส้นทางทำให้เกิด `UnicodeEncodeError`ให้กำหนด `$env:PYTHONIOENCODING = "utf-8"` ใน PowerShell ก่อนเรียกใช้ตัวอย่าง การตอบกลับของโมเดลอาจมีอักขระที่อยู่นอกเหนือจากการเข้ารหัสเริ่มต้นของเทอร์มินัล

### แบบฝึกหัดที่ 3: ทดลองกับพรอมป์ต์

เมื่อตัวอย่างทำงานแล้ว ให้เปลี่ยนทีละอย่างและเปรียบเทียบผลลัพธ์:

1. เปลี่ยนคำถามของผู้ใช้ โมเดลต้องมีข้อมูลอะไรจึงจะตอบได้?
2. เพิ่มข้อความระบบเพื่ออธิบายบทบาทของผู้ช่วย จากนั้นใช้คำถามของผู้ใช้เดิม
3. ลองการตอบแบบไม่สตรีม: ไคลเอนต์จะส่งคำตอบฉบับสมบูรณ์กลับมา แทนการพิมพ์ข้อความส่วนย่อยเมื่อได้รับ ทำตาม [คู่มือการผสานรวม](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) สำหรับภาษาและ SDK ที่ติดตั้งไว้
4. เปลี่ยน alias เป็นโมเดลแชตอื่นที่มีให้ใช้งาน เปรียบเทียบเวลาในการตอบและคุณภาพ ไม่ใช่แค่ขนาดการดาวน์โหลด

alias คือชื่อย่อที่ใช้ค้นหาในแค็ตตาล็อก ส่วน `model.id` ใช้ระบุ variant ที่เลือก ไคลเอนต์ HTTP ใช้ ID นั้นในคำขอ ส่วนเซสชันแบบ native ของ JavaScript จะสร้างจากออบเจ็กต์โมเดล

### แบบฝึกหัดที่ 4: ลองแชตแบบ Native

ตัวอย่าง Python และ C# ข้างต้นใช้ปลายทาง HTTP ภายในเครื่อง ตัวอย่าง JavaScript ใช้การแชตแบบ native ซึ่งทำงานภายในโปรเซสและไม่จำเป็นต้องเริ่มปลายทางดังกล่าว วิธีนี้มีประโยชน์เมื่อแอปพลิเคชันของคุณไม่ต้องใช้ไคลเอนต์ HTTP ภายนอก

API แตกต่างกันตามรุ่นของ SDK แพ็กเกจ JavaScript 2.5.0 รองรับ `ChatSession`ส่วน direct `ChatClient` รุ่นเก่าถูกเลิกใช้แล้ว [คู่มือการแชตแบบ native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) สาธิตการใช้เซสชันแบบ native ใช้ตัวอย่างฉบับสมบูรณ์และเวอร์ชัน dependencies ที่ตรงกับ API ที่คุณเลือก

---

## ประเด็นสำคัญ

| แนวคิด | สิ่งที่ได้เรียนรู้ |
|---------|------------------|
| ส่วนควบคุม | Foundry Local เตรียมและจัดการโมเดล |
| ส่วนข้อมูล | ไคลเอนต์การอนุมานส่งพรอมป์ต์และรับคำตอบ |
| ปลายทางแบบไดนามิก | อ่าน URL ของบริการหลังเริ่มทำงาน แล้วใช้ URL นั้นกับ `/v1`. |
| การสตรีม | คำตอบจะมาทีละส่วน แทนที่จะมาเป็นข้อความฉบับสมบูรณ์ในครั้งเดียว |
| ความเข้ากันได้ | Foundry Local รองรับอินเทอร์เฟซที่เข้ากันได้กับ OpenAI แต่ฟีเจอร์และโมเดลแต่ละรายการอาจแตกต่างกัน |
| การแชตแบบ Native | การอนุมานภายในโปรเซสเป็นอีกทางเลือกหนึ่งแทนไคลเอนต์ HTTP ภายในเครื่อง |

## แหล่งข้อมูล

- [ข้อมูลอ้างอิง SDK ปัจจุบัน](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [คู่มือการย้าย SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [การผสานรวมการอนุมานที่เข้ากันได้กับ OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [การตอบแชตแบบ Native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## ขั้นตอนถัดไป

ไปต่อที่ [ส่วนที่ 4: การสร้างแอปพลิเคชัน RAG](part4-rag-fundamentals.md) เพื่อเรียนรู้วิธีให้คำตอบของโมเดลภายในเครื่องอ้างอิงจากเอกสารของคุณเอง

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->