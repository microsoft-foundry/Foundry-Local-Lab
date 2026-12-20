![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ตอนที่ 13: จบเวิร์กช็อป

> **ยินดีด้วย!** คุณทำเวิร์กช็อป Foundry Local ครบทุกส่วนแล้ว

คุณได้เริ่มจากการติดตั้ง CLI ไปจนถึงการสร้างแอปแชต ไปป์ไลน์ RAG ระบบหลายเอเจนต์ การถอดเสียงพูดเป็นข้อความ การคอมไพล์โมเดลแบบกำหนดเองของคุณเอง การเปิดใช้การเรียกใช้เครื่องมือ และการเชื่อมต่อ UI เว็บแบบสดสำหรับแอปหลายเอเจนต์ ทั้งหมดนี้ทำงานบนอุปกรณ์ของคุณโดยสมบูรณ์

---

## สิ่งที่คุณสร้าง

| ส่วน | สิ่งที่คุณสร้าง |
|------|---------------|
| 1 | ติดตั้ง Foundry Local และสำรวจโมเดลผ่าน CLI |
| 2 | เชี่ยวชาญ API ของ Foundry Local SDK สำหรับบริการ แค็ตตาล็อก แคช และการจัดการโมเดล |
| 3 | เชื่อมต่อจาก Python, JavaScript และ C# โดยใช้ SDK ร่วมกับ OpenAI |
| 4 | สร้างไปป์ไลน์ RAG พร้อมการค้นคืนความรู้ภายในเครื่อง |
| 5 | สร้างเอเจนต์ AI ที่มีบุคลิกและเอาต์พุตแบบมีโครงสร้าง |
| 6 | จัดการไปป์ไลน์หลายเอเจนต์ด้วยลูปป้อนกลับ |
| 7 | สำรวจแอปตัวอย่างขั้นสุดท้ายสำหรับใช้งานจริงอย่าง Zava Creative Writer |
| 8 | สร้างเวิร์กโฟลว์การพัฒนาเอเจนต์ที่ขับเคลื่อนด้วยการประเมินผล |
| 9 | ถอดเสียงจากไฟล์เสียงด้วย Whisper ซึ่งแปลงเสียงพูดเป็นข้อความบนอุปกรณ์ |
| 10 | คอมไพล์และเรียกใช้โมเดล Hugging Face แบบกำหนดเองด้วย ONNX Runtime GenAI |
| 11 | เปิดใช้โมเดลภายในเครื่องให้เรียกใช้ฟังก์ชันภายนอกด้วยการเรียกใช้เครื่องมือ |
| 12 | สร้าง UI บนเบราว์เซอร์สำหรับ Zava Creative Writer พร้อมการสตรีมแบบเรียลไทม์ |

---

## แนวคิดเพิ่มเติม

- ผสานการเรียกใช้เครื่องมือเข้ากับเอเจนต์เพื่อสร้างเวิร์กโฟลว์อัตโนมัติ
- ค้นหาฐานข้อมูลภายในเครื่องหรือเรียกใช้ REST API ภายในจากเครื่องมือของคุณ
- ลองใช้โมเดลต่าง ๆ (`phi-4-mini`, `deepseek-r1-7b`) เพื่อเปรียบเทียบคุณภาพและความเร็ว
- เพิ่มการยืนยันตัวตนหรือการจำกัดอัตราการเรียกใช้ให้กับเว็บเซิร์ฟเวอร์ Zava Writer
- สร้างแอปหลายเอเจนต์ของคุณเองสำหรับสาขาที่คุณสนใจ
- นำไปใช้งานบนคลาวด์โดยเปลี่ยนจาก Foundry Local เป็น Azure AI Foundry โดยใช้โค้ดเดิมแต่เปลี่ยนปลายทาง

---

## แหล่งข้อมูล

| แหล่งข้อมูล | ลิงก์ |
|----------|------|
| เว็บไซต์ Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| แค็ตตาล็อกโมเดล | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| GitHub ของ Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| คู่มือเริ่มต้นใช้งาน | [Microsoft Learn: Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| ข้อมูลอ้างอิง Foundry Local SDK | [Microsoft Learn: ข้อมูลอ้างอิง SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk) |
| Microsoft Agent Framework | [Microsoft Learn: Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

กลับไปที่ [ภาพรวมเวิร์กช็อป](../README.md) เพื่อทบทวนสิ่งที่คุณได้เรียนรู้และสำรวจแหล่งข้อมูลอ่านเพิ่มเติม

---

[← ตอนที่ 12: การสร้าง UI เว็บสำหรับ Zava Creative Writer](part12-zava-ui.md) | [กลับไปยังหน้าแรกของเวิร์กช็อป](../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->