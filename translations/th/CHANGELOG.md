# บันทึกการเปลี่ยนแปลง — Foundry Local Workshop

บันทึกการเปลี่ยนแปลงที่สำคัญทั้งหมดของเวิร์กช็อปนี้แสดงไว้ด้านล่าง

---

## ยังไม่เผยแพร่ — ปรับปรุง SDK และเวิร์กช็อป

### เปลี่ยนแปลง
- ย้ายตัวอย่าง Python, JavaScript และ C# และแบ็กเอนด์ Zava ไปใช้ API ปัจจุบันของ Foundry Local SDK รวมถึงตัวเชื่อมต่อ Python Agent Framework และเซสชันเสียงแบบเนทีฟ
- ปรับข้อกำหนดเบื้องต้นของเวิร์กช็อปเป็น Python 3.11–3.14, Node.js 22+ และ .NET 10 พร้อมปรับข้อกำหนด engine ของแพ็กเกจ JavaScript ให้สอดคล้องกัน
- ปรับปรุงคู่มือแล็บภาษาอังกฤษและ README ให้เป็นปัจจุบัน ทั้งคำสั่ง CLI การค้นหาความสามารถของโมเดล วงจรการทำงานของ SDK และการลงทะเบียนโมเดลที่กำหนดเอง
- ชี้แจงว่าปัญหาที่ทราบในอดีตข้อใดยังต้องตรวจสอบกับ SDK เวอร์ชันปัจจุบันและฮาร์ดแวร์
- เพิ่มรายงานการตรวจสอบความถูกต้อง และนำแบบฝึกหัด SDK และเอเจนต์แบบมีคำแนะนำกลับมา
- ทำให้สคริปต์ตรวจสอบ NPU ไม่ขึ้นกับ checkout หรือคำอธิบายฮาร์ดแวร์ใดโดยเฉพาะ
- เลือก Agent Framework 1.28.0 สำหรับโปรเจกต์ C# หลัก และระบุเวอร์ชันไว้ในแล็บ single-agent
- อัปเดต JavaScript SDK เป็น 2.5.0 และใช้เซสชันแบบเนทีฟสำหรับแชตและการถอดเสียง

### แก้ไข
- จัดการการตอบกลับที่ไม่คาดคิดจาก judge อย่างสม่ำเสมอในตัวอย่างการประเมินทั้งหมด โดยไม่สร้างคะแนนเริ่มต้นขึ้นเอง
- แทนที่ลิงก์สูตรอาหาร Olive ที่ใช้ไม่ได้ด้วยเอกสาร Olive ที่เข้าถึงได้
- แก้ไขพาธของ JavaScript web server ไปยัง UI ของ Zava ที่ใช้ร่วมกัน
- อัปเดตลิงก์ข้อมูลแพลตฟอร์มหลังจาก anchor ต้นทางมีการเปลี่ยนแปลง
- ไม่รวมไฟล์ WAV ตัวอย่างที่สร้างขึ้นใหม่และไฟล์สภาพแวดล้อมเฉพาะเครื่องรูปแบบต่าง ๆ
- รายงานไฟล์เสียงที่สร้างขึ้นซึ่งไม่มีอยู่หรือว่างเปล่าเป็นข้อผิดพลาด และนับไฟล์ที่มีอยู่แยกต่างหาก
- แก้ไขผล lint ของตัวอย่าง Python และ capstone
- จัดรูปแบบเหตุการณ์ revision และการประเมินขั้นสุดท้ายของ Python capstone เป็น NDJSON อย่างถูกต้อง
- ปฏิเสธการตัดสินใจของ editor ใน capstone ที่ไม่ถูกต้อง แทนที่จะถือว่าเป็นการยอมรับ
- รักษาเสียง PCM จากไฟล์ WAV ที่มี RIFF chunk แบบขยายหรือเพิ่มเติมไว้ในตัวอย่าง JavaScript และ C# สำหรับการถอดเสียง
- แก้ไขหมายเลขตอน ระยะเวลา และคำแนะนำการสร้างในคู่มือเสียงตัวอย่าง

---

## 2026-03-11 — ตอนที่ 12 และ 13, Web UI, การเขียน Whisper ใหม่, WinML/แก้ไข QNN และการตรวจสอบความถูกต้อง

### เพิ่ม
- **ตอนที่ 12: การสร้าง Web UI สำหรับ Zava Creative Writer** — คู่มือแล็บใหม่ (`labs/part12-zava-ui.md`) พร้อมแบบฝึกหัดเกี่ยวกับการสตรีม NDJSON, เบราว์เซอร์ `ReadableStream`ป้ายสถานะเอเจนต์แบบสด และการสตรีมข้อความบทความแบบเรียลไทม์
- **ตอนที่ 13: เวิร์กช็อปฉบับสมบูรณ์** — แล็บสรุปใหม่ (`labs/part13-workshop-complete.md`) พร้อมสรุปทั้ง 12 ตอน แนวคิดต่อยอด และลิงก์แหล่งข้อมูล
- **ส่วนหน้า Zava UI:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — ส่วนติดต่อผู้ใช้บนเบราว์เซอร์แบบ HTML/CSS/และ JS แบบ vanilla ที่ใช้ร่วมกัน โดยแบ็กเอนด์ทั้งสามระบบเรียกใช้งาน
- **JavaScript HTTP server:** `zava-creative-writer-local/src/javascript/server.mjs` — HTTP server แบบ Express ใหม่ที่ครอบ orchestrator เพื่อให้เข้าถึงผ่านเบราว์เซอร์ได้
- **แบ็กเอนด์ C# ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` และ `ZavaCreativeWriterWeb.csproj` — โปรเจกต์ minimal API ใหม่ที่ให้บริการ UI และสตรีม NDJSON
- **ตัวสร้างตัวอย่างเสียง:** `samples/audio/generate_samples.py` — สคริปต์ TTS แบบออฟไลน์ที่ใช้ `pyttsx3` สร้างไฟล์ WAV ในธีม Zava สำหรับตอนที่ 9
- **ตัวอย่างเสียง:** `samples/audio/zava-full-project-walkthrough.wav` — ตัวอย่างเสียงที่ยาวขึ้นรายการใหม่สำหรับทดสอบการถอดเสียง
- **สคริปต์ตรวจสอบความถูกต้อง:** `validate-npu-workaround.ps1` — สคริปต์ PowerShell อัตโนมัติสำหรับตรวจสอบวิธีแก้ปัญหา NPU/QNN ในตัวอย่าง C ทั้งหมด# ไฟล์
- **ไฟล์ SVG ของไดอะแกรม Mermaid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **รองรับ WinML ข้ามแพลตฟอร์ม:** ไฟล์ C ทั้ง 3# `.csproj` ไฟล์ (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) ใช้ TFM แบบมีเงื่อนไขและการอ้างอิงแพ็กเกจที่ไม่ซ้อนทับกันเพื่อรองรับข้ามแพลตฟอร์ม ตอนใช้ Windows: `net9.0-windows10.0.26100` TFM และ `Microsoft.AI.Foundry.Local.WinML` (ชุดซูเปอร์เซ็ตที่มีปลั๊กอิน QNN EP)ส่วนระบบที่ไม่ใช่ Windows: `net9.0` TFM และ `Microsoft.AI.Foundry.Local` (SDK พื้นฐาน)RID ที่กำหนดตายตัว `win-arm64` ในโปรเจกต์ Zava ถูกแทนที่ด้วยการตรวจหาอัตโนมัติ วิธีแก้ปัญหาการพึ่งพาแบบถ่ายทอดจะยกเว้น native asset จาก `Microsoft.ML.OnnxRuntime.Gpu.Linux` ซึ่งมีการอ้างอิง win-arm64 ที่เสียอยู่ วิธีแก้ปัญหา NPU แบบ try/catch เดิมถูกนำออกจากไฟล์ C ทั้ง 7# ไฟล์

### เปลี่ยนแปลง
- **ตอนที่ 9 (Whisper):** เขียนใหม่ครั้งใหญ่ — ตอนนี้ JavaScript ใช้ `AudioClient` (`model.createAudioClient()`) ที่มีมาใน SDK แทนการอนุมานด้วย ONNX Runtime แบบทำเอง พร้อมปรับคำอธิบายสถาปัตยกรรม ตารางเปรียบเทียบ และไดอะแกรม pipeline ให้สะท้อนแนวทางของ JS/และ C# `AudioClient` เมื่อเทียบกับแนวทาง ONNX Runtime ของ Python
- **ตอนที่ 11:** อัปเดตลิงก์นำทาง (ให้ชี้ไปยังตอนที่ 12); เพิ่มไดอะแกรม SVG ที่เรนเดอร์แล้วสำหรับลำดับการเรียกใช้เครื่องมือและลำดับการทำงาน
- **ตอนที่ 10:** อัปเดตการนำทางให้ไปยังตอนที่ 12 แทนการจบเวิร์กช็อป
- **Python Whisper (`foundry-local-whisper.py`):** ขยายเนื้อหาด้วยตัวอย่างเสียงเพิ่มเติมและการจัดการข้อผิดพลาดที่ดีขึ้น
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** เขียนใหม่ให้ใช้ `model.createAudioClient()` ร่วมกับ `audioClient.transcribe()` แทนเซสชัน ONNX Runtime แบบทำเอง
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** อัปเดตให้ให้บริการไฟล์ UI แบบคงที่ควบคู่กับ API
- **คอนโซล C# ของ Zava (`zava-creative-writer-local/src/csharp/Program.cs`):** นำวิธีแก้ปัญหา NPU ออก (เนื่องจากแพ็กเกจ WinML จัดการแล้ว)
- **README.md:** เพิ่มส่วนตอนที่ 12 พร้อมตารางตัวอย่างโค้ดและส่วนเพิ่มเติมของแบ็กเอนด์ เพิ่มส่วนตอนที่ 13 ปรับวัตถุประสงค์การเรียนรู้และโครงสร้างโปรเจกต์
- **KNOWN-ISSUES.md:** นำปัญหาที่แก้ไขแล้วออก #7 (ปัญหา SDK ของ C# ตัวแปรโมเดล NPU — ตอนนี้แพ็กเกจ WinML จัดการแล้ว). จัดหมายเลขปัญหาที่เหลือใหม่เป็น #1–#6 อัปเดตรายละเอียดสภาพแวดล้อมด้วย .NET SDK 10.0.104
- **AGENTS.md:** อัปเดตแผนผังโครงสร้างโปรเจกต์ด้วยรายการ `zava-creative-writer-local` ใหม่ (`ui/`, `csharp-web/`, `server.mjs`); อัปเดตแพ็กเกจหลักของ C# และรายละเอียด TFM แบบมีเงื่อนไข
- **แล็บ/part2-foundry-local-sdk.md:** อัปเดต `.csproj` ตัวอย่างให้แสดงรูปแบบข้ามแพลตฟอร์มแบบเต็ม โดยมี TFM แบบมีเงื่อนไข การอ้างอิงแพ็กเกจที่ไม่ซ้อนทับกัน และหมายเหตุอธิบาย

### ตรวจสอบความถูกต้องแล้ว
- โปรเจกต์ C ทั้ง 3# โปรเจกต์ (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) สร้างสำเร็จบน Windows ARM64
- ตัวอย่างแชต (`dotnet run chat`): โหลดโมเดลเป็น `phi-3.5-mini-instruct-qnn-npu:1` ผ่าน WinML/QNN — ตัวแปร NPU โหลดได้โดยตรงโดยไม่ย้อนกลับไปใช้ CPU
- ตัวอย่างเอเจนต์ (`dotnet run agent`): ทำงานตั้งแต่ต้นจนจบด้วยบทสนทนาหลายรอบ และคืนรหัสออกเป็น 0
- Foundry Local CLI v0.8.117 และ SDK v0.9.0 บน .NET SDK 9.0.312

---

## 2026-03-11 — แก้ไขโค้ด ล้างโมเดล ไดอะแกรม Mermaid และตรวจสอบความถูกต้อง

### แก้ไขแล้ว
- **ตัวอย่างโค้ดทั้ง 21 รายการ (Python 7 รายการ, JavaScript 7 รายการ, C 7 รายการ#):** เพิ่ม `model.unload()` / `unload_model()` / `model.UnloadAsync()` การล้างข้อมูลเมื่อออก เพื่อแก้คำเตือนหน่วยความจำรั่วของ OGA (ปัญหาที่ทราบ #4)
- **csharp/WhisperTranscription.cs:** แทนที่พาธ `AppContext.BaseDirectory` สัมพัทธ์ที่เปราะบางด้วย `FindSamplesDirectory()` ซึ่งไล่ย้อนขึ้นไปตามไดเรกทอรีเพื่อค้นหา `samples/audio` ได้อย่างน่าเชื่อถือ (ปัญหาที่ทราบ #7)
- **csharp/csharp.csproj:** แทนที่ `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` ที่กำหนดตายตัวด้วยทางเลือกสำรองแบบตรวจหาอัตโนมัติโดยใช้ `$(NETCoreSdkRuntimeIdentifier)` เพื่อให้ `dotnet run` ทำงานได้บนทุกแพลตฟอร์มโดยไม่ต้องใช้แฟล็ก `-r` แฟล็ก ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### เปลี่ยนแปลง
- **ตอนที่ 8:** เปลี่ยนไดอะแกรมลูปการทำซ้ำที่ขับเคลื่อนด้วยการประเมินจากภาพกล่อง ASCII เป็นภาพ SVG ที่เรนเดอร์แล้ว
- **ตอนที่ 10:** เปลี่ยนไดอะแกรม pipeline การคอมไพล์จากลูกศร ASCII เป็นภาพ SVG ที่เรนเดอร์แล้ว
- **ตอนที่ 11:** เปลี่ยนไดอะแกรมลำดับการเรียกใช้เครื่องมือและลำดับการทำงานเป็นภาพ SVG ที่เรนเดอร์แล้ว
- **ตอนที่ 10:** ย้ายส่วน "เวิร์กช็อปฉบับสมบูรณ์!" ไปไว้ในตอนที่ 11 (ซึ่งเป็นแล็บสุดท้าย); แทนที่ด้วยลิงก์ "ขั้นตอนถัดไป"
- **KNOWN-ISSUES.md:** ตรวจสอบปัญหาทั้งหมดใหม่อีกครั้งเทียบกับ CLI v0.8.117 นำปัญหาที่แก้แล้วออก: หน่วยความจำรั่วของ OGA (เพิ่มการล้างข้อมูลแล้ว), พาธ Whisper (FindSamplesDirectory), การอนุมานต่อเนื่องที่คืน HTTP 500 (ไม่พบอาการซ้ำ [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice ข้อจำกัด (ตอนนี้ทำงานร่วมกับ `"required"` และการระบุฟังก์ชันเป้าหมายสำหรับ qwen2.5-0.5b ได้แล้ว). อัปเดตปัญหา JS Whisper — ตอนนี้ทุกไฟล์ส่งคืน/เอาต์พุตไบนารีว่างเปล่า (การถดถอยจาก v0.9.x ปรับระดับความรุนแรงเป็น Major). อัปเดต #RID ของ C ทั้ง 4# ด้วยวิธีแก้ปัญหาการตรวจหาอัตโนมัติและ [#497](https://github.com/microsoft/Foundry-Local/issues/497) ลิงก์ ยังคงมีปัญหาเปิดอยู่ 7 รายการ
- **javascript/foundry-local-whisper.mjs:** แก้ไขชื่อตัวแปรสำหรับการล้างข้อมูล (`whisperModel` → `model`)

### ตรวจสอบความถูกต้องแล้ว
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — เรียกใช้สำเร็จพร้อมการล้างข้อมูล
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — เรียกใช้สำเร็จพร้อมการล้างข้อมูล
- C#: `dotnet build` ทำงานสำเร็จโดยไม่มีคำเตือนและข้อผิดพลาด (เป้าหมาย net9.0)
- ไฟล์ Python ทั้ง 7 รายการผ่านการตรวจสอบ `py_compile` ไวยากรณ์
- ไฟล์ JavaScript ทั้ง 7 รายการผ่านการตรวจสอบ `node --check` ไวยากรณ์

---

## 2026-03-10 — ตอนที่ 11: การเรียกใช้เครื่องมือ การขยาย SDK API และการรองรับโมเดล

### เพิ่ม
- **ตอนที่ 11: การเรียกใช้เครื่องมือด้วยโมเดลในเครื่อง** — คู่มือแล็บใหม่ (`labs/part11-tool-calling.md`) พร้อมแบบฝึกหัด 8 รายการเกี่ยวกับ schema ของเครื่องมือ ลำดับการทำงานหลายรอบ การเรียกใช้เครื่องมือหลายรายการ เครื่องมือแบบกำหนดเอง การเรียกใช้เครื่องมือของ ChatClient และ `tool_choice`
- **ตัวอย่าง Python:** `python/foundry-local-tool-calling.py` — การเรียกใช้เครื่องมือด้วย `get_weather`/`get_population` เครื่องมือผ่าน OpenAI SDK
- **ตัวอย่าง JavaScript:** `javascript/foundry-local-tool-calling.mjs` — การเรียกใช้เครื่องมือโดยใช้ `ChatClient` (`model.createChatClient()`)
- **ตัวอย่าง C# ของ SDK:** `csharp/ToolCalling.cs` — การเรียกใช้เครื่องมือโดยใช้ `ChatTool.CreateFunctionTool()` ของ OpenAI C# SDK
- **ตอนที่ 2 แบบฝึกหัดที่ 7:** เนทีฟ `ChatClient` — `model.createChatClient()` (JS) และ `model.GetChatClientAsync()` (C#) เป็นทางเลือกแทน OpenAI SDK
- **ตอนที่ 2 แบบฝึกหัดที่ 8:** ตัวแปรโมเดลและการเลือกฮาร์ดแวร์ — `selectVariant()`, `variants`, ตารางตัวแปร NPU (โมเดล 7 รายการ)
- **ตอนที่ 2 แบบฝึกหัดที่ 9:** การอัปเกรดโมเดลและการปรับปรุงแค็ตตาล็อก — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **ตอนที่ 2 แบบฝึกหัดที่ 10:** โมเดลให้เหตุผล — `phi-4-mini-reasoning` พร้อม `<think>` ตัวอย่างการแยกวิเคราะห์แท็ก
- **ตอนที่ 3 แบบฝึกหัดที่ 4:** `createChatClient` เป็นทางเลือกแทน OpenAI SDK พร้อมเอกสารรูปแบบ callback สำหรับการสตรีม
- **AGENTS.md:** เพิ่มแนวทางการเขียนโค้ดสำหรับ Tool Calling, ChatClient และโมเดลให้เหตุผล

### เปลี่ยนแปลง
- **ตอนที่ 1:** ขยายแค็ตตาล็อกโมเดล — เพิ่ม phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b และ whisper-large-v3-turbo
- **ตอนที่ 2:** ขยายตารางอ้างอิง API — เพิ่ม `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **ตอนที่ 2:** จัดหมายเลขแบบฝึกหัด 7–9 ใหม่เป็น 10–13 เพื่อรองรับแบบฝึกหัดใหม่
- **ตอนที่ 3:** อัปเดตตารางประเด็นสำคัญให้มี ChatClient แบบเนทีฟ
- **README.md:** เพิ่มส่วนตอนที่ 11 พร้อมตารางตัวอย่างโค้ด และเพิ่มวัตถุประสงค์การเรียนรู้ #11; อัปเดตแผนผังโครงสร้างโปรเจกต์
- **csharp/Program.cs:** เพิ่มกรณี `toolcall` ให้กับ CLI router และอัปเดตข้อความช่วยเหลือ

---

## 2026-03-09 — อัปเดต SDK v0.9.0, ภาษาอังกฤษแบบบริติช และตรวจสอบความถูกต้อง

### เปลี่ยนแปลง
- **ตัวอย่างโค้ดทั้งหมด (Python, JavaScript, C#):** อัปเดตเป็น API ของ Foundry Local SDK v0.9.0 — แก้ไข `await catalog.getModel()` (ที่ขาดหายไป `await`), อัปเดต `FoundryLocalManager` รูปแบบ init และแก้ไขการค้นหา endpoint
- **คู่มือแล็บทั้งหมด (ตอนที่ 1–10):** ปรับเป็นภาษาอังกฤษแบบบริติช (เช่น colour, catalogue, optimised เป็นต้น)
- **คู่มือแล็บทั้งหมด:** อัปเดตตัวอย่างโค้ด SDK ให้ตรงกับ API ของ v0.9.0
- **คู่มือแล็บทั้งหมด:** อัปเดตตารางอ้างอิง API และบล็อกโค้ดแบบฝึกหัด
- **การแก้ไขสำคัญสำหรับ JavaScript:** เพิ่ม `await` บน `catalog.getModel()` — ส่งคืน `Promise` ไม่ใช่ `Model` ออบเจ็กต์ ซึ่งทำให้เกิดความล้มเหลวโดยไม่มีการแจ้งเตือนในขั้นตอนถัดไป

### ผ่านการตรวจสอบแล้ว
- ตัวอย่าง Python ทั้งหมดทำงานได้สำเร็จเมื่อใช้กับบริการ Foundry Local
- ตัวอย่าง JavaScript ทั้งหมดทำงานได้สำเร็จ (Node.js 18 ขึ้นไป)
- C# โปรเจ็กต์สร้างและทำงานบน .NET 9.0 (รองรับการทำงานไปข้างหน้ากับแอสเซมบลี SDK จาก net8.0)
- มีการแก้ไขและตรวจสอบไฟล์ 29 ไฟล์ทั่วทั้งเวิร์กช็อป

---

## ดัชนีไฟล์

| ไฟล์ | อัปเดตล่าสุด | คำอธิบาย |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | ขยายแค็ตตาล็อกโมเดล |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | แบบฝึกหัดใหม่ 7–10, ขยายตาราง API |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | แบบฝึกหัดใหม่ 4 (ChatClient), อัปเดตประเด็นสำคัญที่ได้เรียนรู้ |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + ภาษาอังกฤษแบบบริติช |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + ภาษาอังกฤษแบบบริติช |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + ภาษาอังกฤษแบบบริติช |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + ภาษาอังกฤษแบบบริติช |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | ไดอะแกรม Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + ภาษาอังกฤษแบบบริติช |
| `labs/part10-custom-models.md` | 2026-03-11 | ไดอะแกรม Mermaid, ย้ายส่วน Workshop Complete ไปไว้ใน Part 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | แล็บใหม่, ไดอะแกรม Mermaid, ส่วน Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | ใหม่: ตัวอย่างการเรียกใช้เครื่องมือ |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | ใหม่: ตัวอย่างการเรียกใช้เครื่องมือ |
| `csharp/ToolCalling.cs` | 2026-03-10 | ใหม่: ตัวอย่างการเรียกใช้เครื่องมือ |
| `csharp/Program.cs` | 2026-03-10 | เพิ่ม `toolcall` คำสั่ง CLI |
| `README.md` | 2026-03-10 | Part 11, โครงสร้างโปรเจ็กต์ |
| `AGENTS.md` | 2026-03-10 | รูปแบบการเรียกใช้เครื่องมือ + ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | นำ Issue ที่แก้ไขแล้วออก #ยังมี Issue ที่เปิดอยู่ 6 รายการ จากทั้งหมด 7 รายการ |
| `csharp/csharp.csproj` | 2026-03-11 | TFM แบบข้ามแพลตฟอร์ม, WinML/การอ้างอิง SDK พื้นฐานแบบมีเงื่อนไข |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM แบบข้ามแพลตฟอร์ม, ตรวจหา RID อัตโนมัติ |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM แบบข้ามแพลตฟอร์ม, ตรวจหา RID อัตโนมัติ |
| `csharp/BasicChat.cs` | 2026-03-11 | นำการลองใช้ NPU ออก/วิธีแก้ปัญหาแบบ catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | นำการลองใช้ NPU ออก/วิธีแก้ปัญหาแบบ catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | นำการลองใช้ NPU ออก/วิธีแก้ปัญหาแบบ catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | นำการลองใช้ NPU ออก/วิธีแก้ปัญหาแบบ catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | นำการลองใช้ NPU ออก/วิธีแก้ปัญหาแบบ catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | ตัวอย่าง .csproj แบบข้ามแพลตฟอร์ม |
| `AGENTS.md` | 2026-03-11 | อัปเดต# รายละเอียดแพ็กเกจและ TFM |
| `CHANGELOG.md` | 2026-03-11 | ไฟล์นี้ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->