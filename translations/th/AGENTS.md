# คำแนะนำสำหรับเอเจนต์เขียนโค้ด

ไฟล์นี้ให้บริบทสำหรับเอเจนต์เขียนโค้ด AI (เช่น GitHub Copilot, Copilot Workspace, Codex เป็นต้น) ที่ทำงานในรีโพซิทอรีนี้

## ภาพรวมโปรเจกต์

นี่คือ **เวิร์กช็อปแบบลงมือปฏิบัติ** สำหรับสร้างแอปพลิเคชัน AI ด้วย [Foundry Local](https://foundrylocal.ai) — รันไทม์น้ำหนักเบาที่ดาวน์โหลด จัดการ และให้บริการโมเดลภาษาในอุปกรณ์ทั้งหมดผ่าน API ที่เข้ากันได้กับ OpenAI เวิร์กช็อปนี้ประกอบด้วยคู่มือแล็บทีละขั้นตอนและตัวอย่างโค้ดที่รันได้ใน Python, JavaScript และ C#.

## โครงสร้างรีโพซิทอรี

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## รายละเอียดภาษาและเฟรมเวิร์ก

### Python
- **ตำแหน่ง:** `python/`, `zava-creative-writer-local/src/api/`
- **การพึ่งพา:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **แพ็กเกจหลัก:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **ช่วงเวอร์ชันที่เวิร์กช็อปรองรับ:** Python 3.11–3.14 (ข้อกำหนดของตัวเชื่อมต่อ Agent Framework)
- **เรียกใช้:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **ตำแหน่ง:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **การพึ่งพา:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **แพ็กเกจหลัก:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** ไฟล์ manifest ของ JavaScript ทั้งสองไฟล์กำหนดเวอร์ชัน `foundry-local-sdk` 2.5.0.
- **ระบบโมดูล:** ES modules (`.mjs` ไฟล์ `"type": "module"`)
- **เวอร์ชันขั้นต่ำ:** Node.js 22 ขึ้นไป
- **เรียกใช้:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **ตำแหน่ง:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **ไฟล์โปรเจกต์:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **แพ็กเกจหลัก:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **เป้าหมาย:** .NET 10.0 (TFM แบบมีเงื่อนไข: `net10.0-windows10.0.26100` บน Windows `net10.0` ที่อื่น)
- **เรียกใช้:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## แนวทางการเขียนโค้ด

### ทั่วไป
- ตัวอย่างโค้ดทั้งหมดเป็น **ตัวอย่างแบบไฟล์เดียวที่สมบูรณ์ในตัวเอง** — ไม่มีไลบรารียูทิลิตีหรือสิ่งที่เป็นนามธรรมที่ใช้ร่วมกัน
- ตัวอย่างแต่ละรายการทำงานได้อย่างอิสระหลังจากติดตั้งการพึ่งพาของตัวเอง
- คีย์ API เป็นค่าตัวแทนปลอมที่เห็นได้ชัด เช่น `"foundry-local"` หรือ `"not-required"`.
- ค้นหา URL ของบริการภายในเครื่องแบบไดนามิกขณะรันไทม์ (`manager.urls[0]` ใน Python และ JavaScript)จากนั้นต่อท้าย `/v1` สำหรับไคลเอนต์ OpenAI
- Foundry Local SDK จัดการการเริ่มบริการและการค้นหาเอนด์พอยต์ ควรใช้รูปแบบของ SDK แทนการกำหนดพอร์ตแบบตายตัว

### Python
- ใช้ `openai` SDK ร่วมกับ `OpenAI(base_url=..., api_key="not-required")`.
- เริ่มต้นใช้งาน `FoundryLocalManager` ด้วย `Configuration` จาก `foundry_local_sdk`จากนั้นใช้ `FoundryLocalManager.instance` สำหรับวงจรการทำงานที่ SDK จัดการ
- การสตรีม: วนซ้ำผ่าน `stream` ออบเจ็กต์ด้วย `for chunk in stream:`.
- ไม่มีคำอธิบายชนิดข้อมูลในไฟล์ตัวอย่าง (เพื่อให้ตัวอย่างกระชับสำหรับผู้เข้าร่วมเวิร์กช็อป).

### JavaScript
- ไวยากรณ์ ES module: `import ... from "..."`.
- สร้างตัวจัดการด้วย `FoundryLocalManager.create({ appName })`จากนั้นดึงข้อมูลและโหลดโมเดลผ่าน `manager.catalog`.
- สำหรับแชตแบบเนทีฟ ให้ใช้ `ChatSession`, `Request` และ `Item`จากนั้นใช้ `processStreamingRequest()` ร่วมกับ `for await` และกำจัดเซสชันกับตัวจัดการ
- ตัวอย่าง Whisper ใช้ `AudioSession` และ `Item.audioFromUri()`ตรวจสอบ `speechResult` ข้อความที่ส่งกลับ
- สำหรับตัวอย่าง HTTP ที่เข้ากันได้กับ OpenAI ให้เริ่มเว็บเซอร์วิสและใช้ `OpenAI` จาก `"openai"` ร่วมกับ URL ที่ค้นพบ
- ระดับบนสุด `await` ถูกใช้ตลอดทั้งโปรเจกต์

### C#
- เปิดใช้ Nullable, implicit usings และ .NET 10
- ใช้ `FoundryLocalManager.CreateAsync()` และ `manager.StartWebServiceAsync()` สำหรับวงจรการทำงานที่ SDK จัดการ
- การสตรีม: `CompleteChatStreaming()` ด้วย `foreach (var update in completionUpdates)`.
- เมธอดหลัก `csharp/Program.cs` เป็นตัวจัดเส้นทาง CLI ที่เรียกใช้เมธอด `RunAsync()` แบบ static

### การเรียกใช้เครื่องมือ
- การรองรับการเรียกใช้เครื่องมือแตกต่างกันไปตามโมเดลและรุ่นย่อย โปรดตรวจสอบข้อมูลเมตาในแค็ตตาล็อกปัจจุบัน
- สคีมาของเครื่องมือเป็นไปตามรูปแบบ JSON สำหรับการเรียกใช้ฟังก์ชันของ OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- การสนทนาใช้รูปแบบหลายเทิร์น: ผู้ใช้ → ผู้ช่วย (tool_calls) → เครื่องมือ (ผลลัพธ์) → ผู้ช่วย (คำตอบสุดท้าย).
- ค่า `tool_call_id` ในข้อความผลลัพธ์ของเครื่องมือจะต้องตรงกับค่า `id` จากการเรียกใช้เครื่องมือของโมเดล
- ตัวอย่างใช้ไคลเอนต์ที่เข้ากันได้กับ OpenAI ส่วน C# กำหนดเครื่องมือด้วย `ChatTool.CreateFunctionTool()`.

### ไคลเอนต์ SDK แบบเนทีฟ
- JavaScript SDK 2.5.0 รองรับ `ChatSession` และ `AudioSession`แบบเนทีฟ ส่วนโดยตรงแบบเก่า `ChatClient` และ `AudioClient` เลิกใช้แล้ว `completeStreamingChat()` ส่งคืน async iterable
- ตัวอย่างการเรียกใช้เครื่องมือของ JavaScript ยังคงใช้ HTTP ที่เข้ากันได้กับ OpenAI เนื่องจากการเรียกใช้โดยตรง `ChatClient` การตรวจสอบข้อความปฏิเสธการเรียกใช้เครื่องมือของผู้ช่วยที่มีเนื้อหาเป็น null
- API แบบเนทีฟแตกต่างกันไปตามเวอร์ชัน SDK โปรดใช้ตัวอย่างจาก [เอกสารอ้างอิง SDK ปัจจุบัน](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) สำหรับแพ็กเกจที่ติดตั้ง

### โมเดลการให้เหตุผล
- เครื่องหมายการให้เหตุผลขึ้นอยู่กับโมเดล โปรดตรวจสอบเอกสารของโมเดลที่เลือกก่อนแยกวิเคราะห์เครื่องหมายเหล่านั้น

## คู่มือแล็บ

ไฟล์แล็บอยู่ใน `labs/` ในรูปแบบ Markdown โดยมีโครงสร้างที่สอดคล้องกันดังนี้:
- ภาพส่วนหัวโลโก้
- ชื่อเรื่องและกรอบสรุปเป้าหมาย
- ภาพรวม วัตถุประสงค์การเรียนรู้ ข้อกำหนดเบื้องต้น
- ส่วนอธิบายแนวคิดพร้อมแผนภาพ
- แบบฝึกหัดที่มีหมายเลขกำกับ พร้อมบล็อกโค้ดและผลลัพธ์ที่คาดหวัง
- ตารางสรุป ประเด็นสำคัญ และเอกสารอ่านเพิ่มเติม
- ลิงก์นำทางไปยังส่วนถัดไป

เมื่อแก้ไขเนื้อหาแล็บ:
- คงรูปแบบการจัดรูปแบบ Markdown และลำดับชั้นของส่วนที่มีอยู่
- บล็อกโค้ดต้องระบุภาษา (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- ระบุรูปแบบทั้ง bash และ PowerShell สำหรับคำสั่งเชลล์ในกรณีที่ระบบปฏิบัติการมีผล
- ใช้ `> **Note:**`, `> **Tip:**`และ `> **Troubleshooting:**` รูปแบบกรอบข้อความ
- ตารางใช้รูปแบบ `| Header | Header |` คั่นด้วยไปป์

## คำสั่งสร้างและทดสอบ

| การดำเนินการ | คำสั่ง |
|--------|---------|
| **ตัวอย่าง Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **ตัวอย่าง JS** | `cd javascript && npm install && node <script>.mjs` |
| **ตัวอย่าง C# ตัวอย่าง** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (เว็บ)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (เว็บ)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **สร้างแผนภาพ** | `npx mmdc -i <input>.mmd -o <output>.svg` (ต้องใช้สิทธิ์ root `npm install`) |

## การพึ่งพาภายนอก

- **Foundry Local CLI** ใช้สำหรับแบบฝึกหัด CLI (`winget install Microsoft.FoundryLocal` หรือ `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- บริการเสริมของ SDK ที่เรียกว่า **Foundry Local web service** เปิด REST API ที่เข้ากันได้กับ OpenAI บนพอร์ตแบบไดนามิก
- ไม่จำเป็นต้องใช้บริการคลาวด์ คีย์ API หรือการสมัครใช้งาน Azure เพื่อเรียกใช้ตัวอย่างใด ๆ
- ส่วนที่ 10 (โมเดลที่กำหนดเอง) จำเป็นต้องใช้เพิ่มเติม `onnxruntime-genai` และดาวน์โหลดน้ำหนักโมเดลจาก Hugging Face

## ไฟล์ที่ไม่ควรคอมมิต

ไฟล์ `.gitignore` ควรยกเว้น (และในกรณีส่วนใหญ่ก็ยกเว้น):
- `.venv/` — สภาพแวดล้อมเสมือนของ Python
- `node_modules/` — การพึ่งพาของ npm
- `models/` — เอาต์พุตโมเดล ONNX ที่คอมไพล์แล้ว (ไฟล์ไบนารีขนาดใหญ่ที่สร้างโดยส่วนที่ 10)
- `cache_dir/` — แคชดาวน์โหลดโมเดลของ Hugging Face
- `.olive-cache/` — ไดเรกทอรีทำงานของ Microsoft Olive
- `samples/audio/*.wav` — ตัวอย่างเสียงที่สร้างขึ้น (สร้างใหม่ได้ผ่าน `python samples/audio/generate_samples.py`)
- อาร์ติแฟกต์มาตรฐานจากการบิลด์ Python (`__pycache__/`, `*.egg-info/`, `dist/`และอื่น ๆ)

## สัญญาอนุญาต

MIT — ดู `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->