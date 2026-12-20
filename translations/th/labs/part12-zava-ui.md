![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ส่วนที่ 12: สร้างเว็บ UI สำหรับ Zava Creative Writer

> **เป้าหมาย:** เพิ่มส่วนติดต่อผู้ใช้บนเบราว์เซอร์ให้กับ Zava Creative Writer เพื่อให้คุณดูการทำงานของไปป์ไลน์หลายเอเจนต์ได้แบบเรียลไทม์ พร้อมป้ายสถานะเอเจนต์ที่อัปเดตสดและข้อความบทความที่สตรีม โดยให้บริการทั้งหมดจากเว็บเซิร์ฟเวอร์ภายในเครื่องเพียงตัวเดียว

ใน [ส่วนที่ 7](part7-zava-creative-writer.md) คุณได้ทดลองใช้ Zava Creative Writer ในรูปแบบ **แอปพลิเคชัน CLI** (JavaScript, C#) และ **API แบบ headless** (Python). ในแล็บนี้ คุณจะเชื่อมต่อส่วนติดต่อผู้ใช้ส่วนหน้าแบบใช้ **HTML ล้วน/CSS/JavaScript** ที่ใช้ร่วมกันเข้ากับแบ็กเอนด์แต่ละตัว เพื่อให้ผู้ใช้โต้ตอบกับไปป์ไลน์ผ่านเบราว์เซอร์แทนเทอร์มินัลได้

---

## สิ่งที่คุณจะได้เรียนรู้

| วัตถุประสงค์ | คำอธิบาย |
|-----------|-------------|
| ให้บริการไฟล์สแตติกจากแบ็กเอนด์ | เมานต์ไดเรกทอรี HTML/CSS/และ JS ไว้ข้างเส้นทาง API |
| อ่าน NDJSON แบบสตรีมในเบราว์เซอร์ | ใช้ Fetch API ร่วมกับ `ReadableStream` เพื่ออ่าน JSON ที่คั่นด้วยบรรทัดใหม่ |
| ข้อความแบบสตรีม | เปรียบเทียบข้อความแสดงความคืบหน้าของแบ็กเอนด์แต่ละตัวและความแตกต่างที่ทราบ |
| อัปเดต UI อย่างต่อเนื่อง | อัปเดตป้ายสถานะเอเจนต์และสตรีมข้อความบทความทีละโทเค็น |
| เพิ่มเลเยอร์ HTTP ให้แอป CLI | ห่อหุ้มตรรกะ orchestrator ที่มีอยู่ด้วยเซิร์ฟเวอร์สไตล์ Express (JS) หรือ minimal API ของ ASP.NET Core (C#) |

---

## สถาปัตยกรรม

UI เป็นชุดไฟล์สแตติกชุดเดียว (`index.html`, `style.css`, `app.js`) ที่ใช้ร่วมกันโดยแบ็กเอนด์ทั้งสามตัว แบ็กเอนด์แต่ละตัวเปิดให้ใช้เส้นทางเดียวกันสองเส้นทาง:

![สถาปัตยกรรม UI ของ Zava — ส่วนหน้าที่ใช้ร่วมกันกับแบ็กเอนด์สามตัว](../../../images/part12-architecture.svg)

| เส้นทาง | เมธอด | วัตถุประสงค์ |
|-------|--------|---------|
| `/` | GET | ให้บริการ UI แบบสแตติก |
| `/api/article` | POST | เรียกใช้ไปป์ไลน์หลายเอเจนต์และสตรีมข้อความแสดงความคืบหน้า |

ส่วนหน้าส่งเนื้อความ JSON และอ่านการตอบกลับในรูปแบบ JSON ที่คั่นด้วยบรรทัดใหม่ (NDJSON). โดยประมวลผลบรรทัดออบเจ็กต์ที่มีฟิลด์ `type` เพื่ออัปเดตแผงที่ถูกต้อง และละเว้นบรรทัด JSON อื่นๆ:

เนื้อความของคำขอประกอบด้วย `research`, `products`และ `assignment` ฟิลด์สตริง แม้แบ็กเอนด์จะกำหนดชนิดสื่อของการตอบกลับเป็น `text/event-stream`แต่ก็ไม่ได้ใช้การจัดรูปแบบแบบ Server-Sent Events (`data:` บรรทัดและตัวคั่นบรรทัดว่าง).

แบ็กเอนด์ Python ส่งข้อความแสดงความคืบหน้าแต่ละรายการและอาร์เรย์ผลการประเมินสุดท้ายออกมาเป็นบรรทัด JSON แยกกัน ยังไม่มีการตรวจสอบว่าแบ็กเอนด์ทั้งสามตัวทำงานเหมือนกันทุกประการ

| ประเภทข้อความ | ความหมาย |
|-------------|---------|
| `message` | อัปเดตสถานะ (เช่น "กำลังเริ่มงานของเอเจนต์ researcher...") |
| `researcher` | ผลการค้นคว้าพร้อมแล้ว |
| `marketing` | ผลการค้นหาผลิตภัณฑ์พร้อมแล้ว |
| `writer` | Writer เริ่มทำงานหรือทำงานเสร็จแล้ว (มี `{ start: true }` หรือ `{ complete: true }`) |
| `partial` | โทเค็นหนึ่งรายการที่สตรีมมาจาก Writer (มี `{ text: "..." }`) |
| `editor` | ผลการตัดสินของ Editor พร้อมแล้ว |
| `error` | เกิดข้อผิดพลาด |

![การกำหนดเส้นทางตามประเภทข้อความในเบราว์เซอร์](../../../images/part12-message-types.svg)

![ลำดับการสตรีม — การสื่อสารระหว่างเบราว์เซอร์กับแบ็กเอนด์](../../../images/part12-streaming-sequence.svg)

---

## ข้อกำหนดเบื้องต้น

- ทำให้เสร็จ [ส่วนที่ 7: Zava Creative Writer](part7-zava-creative-writer.md)
- แพลตฟอร์ม Foundry Local ที่รองรับ: Windows 11 เวอร์ชัน 24H2 (บิลด์ 26100) หรือใหม่กว่า หรือ macOS/Linux บนสถาปัตยกรรมที่รองรับ ดูรายละเอียดแพลตฟอร์มได้ที่ [เอกสารอ้างอิง Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .
- รันไทม์สำหรับแบ็กเอนด์ที่คุณต้องการเรียกใช้: **Python 3.11–3.14**, **Node.js 22 หรือใหม่กว่า**, หรือ **.NET 10 SDK**.
- การเชื่อมต่ออินเทอร์เน็ตและพื้นที่ดิสก์เพียงพอสำหรับการเรียกใช้ครั้งแรก แบ็กเอนด์แต่ละตัวใช้ SDK เพื่อดาวน์โหลด `phi-3.5-mini` หากยังไม่มีแคชไว้ ไม่จำเป็นต้องติดตั้ง Foundry Local CLI หรือดาวน์โหลดโมเดลไว้ล่วงหน้า
- เว็บเบราว์เซอร์รุ่นใหม่ (Chrome, Edge, Firefox หรือ Safari)

---

## UI ที่ใช้ร่วมกัน

ก่อนแก้ไขโค้ดของแบ็กเอนด์ ลองสำรวจส่วนหน้าที่แทร็กภาษาทั้งสามใช้ร่วมกันสักครู่ ไฟล์ต่างๆ อยู่ใน `zava-creative-writer-local/ui/`:

| ไฟล์ | วัตถุประสงค์ |
|------|---------|
| `index.html` | โครงร่างหน้า: ฟอร์มป้อนข้อมูล ป้ายสถานะเอเจนต์ พื้นที่แสดงผลบทความ และแผงรายละเอียดที่พับเก็บได้ |
| `style.css` | การจัดรูปแบบอย่างเรียบง่าย พร้อมสีสถานะของป้าย (รอ กำลังทำงาน เสร็จแล้ว เกิดข้อผิดพลาด) |
| `app.js` | การเรียก Fetch `ReadableStream` ตัวอ่านบรรทัด และตรรกะอัปเดต DOM |

> **เคล็ดลับ:** เปิด `index.html` โดยตรงในเบราว์เซอร์เพื่อดูตัวอย่างเลย์เอาต์ ยังใช้งานอะไรไม่ได้เพราะไม่มีแบ็กเอนด์ แต่คุณจะเห็นโครงสร้างได้

### วิธีทำงานของตัวอ่านสตรีม

ข้อความบางส่วนต่อไปนี้จาก `app.js` อ่านเนื้อความของการตอบกลับทีละชังก์และแยกตามขอบเขตของบรรทัดใหม่:

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

แต่ละข้อความที่แยกวิเคราะห์แล้วจะถูกส่งต่อไปยัง `handleMessage()`ซึ่งอัปเดตองค์ประกอบ DOM ที่เกี่ยวข้องตาม `msg.type`. อ่านฟังก์ชันฉบับเต็มใน `app.js` เพื่อดูวิธีจัดการบัฟเฟอร์ที่เหลือหลังสตรีมสิ้นสุด

---

## แบบฝึกหัด

### แบบฝึกหัด 1: เรียกใช้แบ็กเอนด์ Python กับ UI

เวอร์ชัน (FastAPI) ของ Python มีปลายทาง API แบบสตรีมอยู่แล้ว การเปลี่ยนแปลงเพียงอย่างเดียวคือเมานต์โฟลเดอร์ `ui/` เป็นไฟล์สแตติก

**1.1** ไปยังไดเรกทอรี Python API แล้วติดตั้ง dependencies:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** เริ่มเซิร์ฟเวอร์:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** เปิดเบราว์เซอร์ไปที่ `http://localhost:8000`. คุณควรเห็น UI ของ Zava Creative Writer พร้อมช่องข้อความสามช่องและปุ่ม "Generate Article"

**1.4** คลิก **Generate Article** โดยใช้ค่าเริ่มต้น สังเกตการเปลี่ยนแปลงสถานะของเอเจนต์และข้อความบทความในแผงผลลัพธ์ หาก Editor ขอให้แก้ไข Writer และ Editor จะทำงานอีกครั้ง

หาก Editor ส่งคืน JSON ที่ไม่ถูกต้องหรือการตัดสินใจที่ไม่รู้จัก แบ็กเอนด์จะส่งข้อผิดพลาดแทนการคาดเดาว่าบทความได้รับการอนุมัติแล้ว

> **การแก้ไขปัญหา:** หากหน้าแสดงการตอบกลับ JSON แทน UI ให้ตรวจสอบว่าคุณกำลังเรียกใช้ `main.py` เวอร์ชันที่อัปเดตซึ่งเมานต์ไฟล์สแตติกแล้ว ปลายทาง `/api/article` ยังคงทำงานในเส้นทางเดิม ส่วนการเมานต์ไฟล์สแตติกจะให้บริการ UI ในเส้นทางอื่นทั้งหมด

**วิธีทำงาน:** ไฟล์ `main.py` ที่อัปเดตแล้วเพิ่มบรรทัดเดียวไว้ด้านล่าง:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

ซึ่งให้บริการทุกไฟล์จาก `zava-creative-writer-local/ui/` ในฐานะสินทรัพย์สแตติก โดยใช้ `index.html` เป็นเอกสารเริ่มต้น ส่วนเส้นทาง `/api/article` POST จะลงทะเบียนก่อนการเมานต์ไฟล์สแตติก จึงมีลำดับความสำคัญก่อน

---

### แบบฝึกหัด 2: เพิ่มเว็บเซิร์ฟเวอร์ให้เวอร์ชัน JavaScript

ปัจจุบันเวอร์ชัน JavaScript เป็นแอปพลิเคชัน CLI (`main.mjs`). ไฟล์ใหม่ชื่อ `server.mjs`จะห่อหุ้มโมดูลเอเจนต์ชุดเดิมไว้หลังเซิร์ฟเวอร์ HTTP และให้บริการ UI ที่ใช้ร่วมกัน

**2.1** ไปยังไดเรกทอรี JavaScript แล้วติดตั้ง dependencies:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** เริ่มเว็บเซิร์ฟเวอร์:

```bash
node server.mjs
```

```powershell
node server.mjs
```

คุณควรเห็น:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** เปิด `http://localhost:3000` ในเบราว์เซอร์แล้วคลิก **Generate Article**. แบ็กเอนด์ JavaScript ให้บริการ UI แบบเดียวกัน ลองเปรียบเทียบข้อความสถานะกับแบ็กเอนด์ Python

**ศึกษาโค้ด:** เปิด `server.mjs` แล้วสังเกตรูปแบบสำคัญ:

- **การให้บริการไฟล์สแตติก** ใช้ `http`, `fs`และ `path` ที่มีมาให้ใน Node.js โดยไม่ต้องใช้เฟรมเวิร์กภายนอก
- **การป้องกัน path traversal** ปรับรูปแบบเส้นทางที่ร้องขอให้เป็นมาตรฐานและตรวจสอบว่าเส้นทางยังอยู่ภายในไดเรกทอรี `ui/` ดังกล่าว
- **การสตรีม NDJSON** ใช้ตัวช่วย `sendLine()` ที่แปลงออบเจ็กต์แต่ละรายการเป็นข้อความ ตัดบรรทัดใหม่ภายในออก แล้วต่อท้ายด้วยบรรทัดใหม่
- **การประสานงานเอเจนต์** นำโมดูล `researcher.mjs`, `product.mjs`, `writer.mjs`และ `editor.mjs` ที่มีอยู่กลับมาใช้โดยไม่เปลี่ยนแปลง

<details>
<summary>ส่วนสำคัญจาก server.mjs</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### แบบฝึกหัด 3: เพิ่ม Minimal API ให้กับเวอร์ชัน C# Variant

เวอร์ชัน C# ปัจจุบันเป็นแอปพลิเคชันคอนโซล โปรเจกต์ใหม่ชื่อ `csharp-web`ใช้ ASP.NET Core minimal APIs เพื่อเปิดให้ใช้ไปป์ไลน์เดียวกันในรูปแบบเว็บเซอร์วิส

**3.1** ไปยังโปรเจกต์เว็บ C# แล้วกู้คืนแพ็กเกจ:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** เรียกใช้เว็บเซิร์ฟเวอร์:

```bash
dotnet run
```

```powershell
dotnet run
```

คุณควรเห็น:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** เปิด `http://localhost:5000` ในเบราว์เซอร์แล้วคลิก **Generate Article**.

**ศึกษาโค้ด:** เปิด `Program.cs` ในไดเรกทอรี `csharp-web` แล้วสังเกตสิ่งต่อไปนี้:

- ไฟล์โปรเจกต์ใช้ `Microsoft.NET.Sdk.Web` แทน `Microsoft.NET.Sdk`ซึ่งเพิ่มการรองรับ ASP.NET Core
- ไฟล์สแตติกให้บริการผ่าน `UseDefaultFiles` และ `UseStaticFiles` โดยชี้ไปยังไดเรกทอรี `ui/` ที่ใช้ร่วมกัน
- ปลายทาง `/api/article` เขียนบรรทัด NDJSON ลงใน `HttpContext.Response` โดยตรงและ flush หลังแต่ละบรรทัดเพื่อให้สตรีมแบบเรียลไทม์
- ตรรกะของเอเจนต์ทั้งหมด (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) เหมือนกับเวอร์ชันคอนโซล

<details>
<summary>ส่วนสำคัญจาก csharp-web/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### แบบฝึกหัด 4: สำรวจป้ายสถานะเอเจนต์

เมื่อได้สำรวจ UI แล้ว ให้ดูว่าส่วนหน้าอัปเดตป้ายสถานะอย่างไร ความคืบหน้าจริงขึ้นอยู่กับว่าแบ็กเอนด์ โมเดล และสตรีมทำงานเสร็จอย่างสมบูรณ์หรือไม่

**4.1** เปิด `zava-creative-writer-local/ui/app.js` ในเอดิเตอร์

**4.2** ค้นหาฟังก์ชัน `handleMessage()` . สังเกตวิธีจับคู่ประเภทข้อความกับการอัปเดต DOM:

| ประเภทข้อความ | การทำงานของ UI |
|-------------|-----------|
| `message` ที่มีคำว่า "researcher" | ตั้งค่าป้าย Researcher เป็น "กำลังทำงาน" |
| `researcher` | ตั้งค่าป้าย Researcher เป็น "เสร็จแล้ว" และเติมข้อมูลลงในแผง Research Results |
| `marketing` | ตั้งค่าป้าย Product Search เป็น "เสร็จแล้ว" และเติมข้อมูลลงในแผง Product Matches |
| `writer` ที่มี `data.start` | ตั้งค่าป้าย Writer เป็น "กำลังทำงาน" และล้างผลลัพธ์บทความ |
| `partial` | เพิ่มข้อความโทเค็นต่อท้ายผลลัพธ์บทความ |
| `writer` ที่มี `data.complete` | ตั้งค่าป้าย Writer เป็น "เสร็จแล้ว" |
| `editor` | ตั้งค่าป้าย Editor เป็น "เสร็จแล้ว" และเติมข้อมูลลงในแผง Editor Feedback |

**4.3** เปิดแผง "Research Results", "Product Matches" และ "Editor Feedback" ที่พับเก็บได้ด้านล่างบทความ เพื่อตรวจสอบ JSON ดิบที่เอเจนต์แต่ละตัวสร้างขึ้น

---

### แบบฝึกหัด 5: ปรับแต่ง UI (แบบฝึกหัดเพิ่มเติม)

ลองปรับปรุงอย่างน้อยหนึ่งข้อจากตัวเลือกต่อไปนี้:

**5.1 เพิ่มตัวนับจำนวนคำ.** หลัง Writer ทำงานเสร็จ ให้แสดงจำนวนคำของบทความใต้แผงผลลัพธ์ คุณคำนวณค่านี้ใน `handleMessage` เมื่อ `type === "writer"` และ `data.complete` เป็น true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 เพิ่มตัวบ่งชี้การลองใหม่.** เมื่อ Editor ขอให้แก้ไข ไปป์ไลน์จะทำงานซ้ำ แสดงแบนเนอร์ "Revision 1" หรือ "Revision 2" ในแผงสถานะ ตรวจจับข้อความประเภท `message` ที่มีคำว่า "Revision" แล้วอัปเดตองค์ประกอบ DOM ใหม่

**5.3 โหมดมืด.** เพิ่มปุ่มสลับและคลาส `.dark` ให้กับ `<body>`. ปรับสีพื้นหลัง สีข้อความ และสีแผงใน `style.css` โดยใช้ตัวเลือก `body.dark` .

---

## สรุป

| สิ่งที่คุณทำ | วิธีการ |
|-------------|-----|
| ให้บริการ UI จากแบ็กเอนด์ Python | เมานต์โฟลเดอร์ `ui/` ด้วย `StaticFiles` ใน FastAPI |
| เพิ่มเซิร์ฟเวอร์ HTTP ให้กับเวอร์ชัน JavaScript | สร้าง `server.mjs` โดยใช้โมดูล `http` ที่มีมาให้ใน Node.js |
| เพิ่ม Web API ให้กับ C# เวอร์ชัน | สร้างโปรเจ็กต์ใหม่ `csharp-web` ที่ใช้ ASP.NET Core minimal APIs |
| ใช้ NDJSON แบบสตรีมในเบราว์เซอร์ | ใช้ `fetch()` ร่วมกับ `ReadableStream` และการแยกวิเคราะห์ JSON ทีละบรรทัด |
| อัปเดต UI แบบเรียลไทม์ | แมปประเภทข้อความกับการอัปเดต DOM (ป้าย ข้อความ และแผงที่ยุบได้) |

---

## ประเด็นสำคัญ

1. ส่วนหน้า **สแตติกที่ใช้ร่วมกัน** สามารถทำงานร่วมกับแบ็กเอนด์ใดก็ได้ที่ใช้โปรโตคอลการสตรีมเดียวกัน ซึ่งตอกย้ำคุณค่าของรูปแบบ API ที่เข้ากันได้กับ OpenAI
2. **JSON แบบคั่นด้วยอักขระขึ้นบรรทัดใหม่ (NDJSON)** เป็นรูปแบบสตรีมมิงที่เรียบง่ายและทำงานกับ API ของเบราว์เซอร์ได้โดยตรง `ReadableStream` API
3. รูปแบบ **Python** ต้องเปลี่ยนแปลงน้อยที่สุด เพราะมี FastAPI endpoint อยู่แล้ว ส่วน JavaScript และ C# ต้องมี HTTP wrapper แบบบาง
4. การคง UI ไว้เป็น **HTML ธรรมดา/CSS/JS** ช่วยหลีกเลี่ยงเครื่องมือบิลด์ การพึ่งพาเฟรมเวิร์ก และความซับซ้อนเพิ่มเติมสำหรับผู้เรียนในเวิร์กช็อป
5. โมดูล agent ชุดเดิม (นักวิจัย, ฝ่ายผลิตภัณฑ์, นักเขียน, บรรณาธิการ) นำกลับมาใช้โดยไม่แก้ไข มีเพียงชั้นการรับส่งข้อมูลเท่านั้นที่เปลี่ยนไป

---

## อ่านเพิ่มเติม

| แหล่งข้อมูล | ลิงก์ |
|----------|------|
| MDN: การใช้ Readable Streams | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| ไฟล์สแตติกของ FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ไฟล์สแตติกของ ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| ข้อกำหนด NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

ดำเนินต่อไปยัง [ส่วนที่ 13: เวิร์กช็อปเสร็จสมบูรณ์](part13-workshop-complete.md) เพื่อดูสรุปทุกสิ่งที่คุณได้สร้างขึ้นตลอดเวิร์กช็อปนี้

---

[← ส่วนที่ 11: การเรียกใช้เครื่องมือ](part11-tool-calling.md) | [ส่วนที่ 13: เวิร์กช็อปเสร็จสมบูรณ์ →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->