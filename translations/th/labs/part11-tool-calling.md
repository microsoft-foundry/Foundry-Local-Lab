![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ส่วนที่ 11: การเรียกใช้เครื่องมือด้วยโมเดลในเครื่อง

> **เป้าหมาย:** เปิดให้โมเดลในเครื่องเรียกใช้ฟังก์ชันภายนอก (เครื่องมือ) เพื่อให้ดึงข้อมูลแบบเรียลไทม์ คำนวณ หรือโต้ตอบกับ API ได้ โดยทำงานทั้งหมดบนอุปกรณ์ของคุณอย่างเป็นส่วนตัว

## การเรียกใช้เครื่องมือคืออะไร

การเรียกใช้เครื่องมือ (หรือเรียกอีกอย่างว่า **การเรียกใช้ฟังก์ชัน**) ช่วยให้โมเดลภาษาส่งคำขอให้เรียกใช้ฟังก์ชันที่คุณกำหนด แทนที่จะเดาคำตอบ โมเดลจะระบุได้ว่าเมื่อใดเครื่องมือจะมีประโยชน์ แล้วส่งคำขอในรูปแบบที่มีโครงสร้างให้โค้ดของคุณนำไปดำเนินการ แอปพลิเคชันของคุณจะเรียกใช้ฟังก์ชัน ส่งผลลัพธ์กลับไป แล้วโมเดลจะนำข้อมูลนั้นไปประกอบเป็นคำตอบสุดท้าย

![ลำดับการเรียกใช้เครื่องมือ](../../../images/tool-calling-flow.svg)

รูปแบบนี้จำเป็นต่อการสร้างเอเจนต์ที่สามารถทำสิ่งต่อไปนี้ได้:

- **ค้นหาข้อมูลปัจจุบัน** (สภาพอากาศ ราคาหุ้น การค้นหาฐานข้อมูล)
- **คำนวณอย่างแม่นยำ** (คณิตศาสตร์ การแปลงหน่วย)
- **ดำเนินการต่าง ๆ** (ส่งอีเมล สร้างทิกเก็ต อัปเดตระเบียน)
- **เข้าถึงระบบส่วนตัว** (API ภายใน ระบบไฟล์)

---

## การเรียกใช้เครื่องมือทำงานอย่างไร

ลำดับการเรียกใช้เครื่องมือมีสี่ขั้นตอน:

| ขั้นตอน | สิ่งที่เกิดขึ้น |
|-------|-------------|
| **1. กำหนดเครื่องมือ** | คุณอธิบายฟังก์ชันที่ใช้ได้ด้วย JSON Schema ได้แก่ ชื่อ คำอธิบาย และพารามิเตอร์ |
| **2. โมเดลตัดสินใจ** | โมเดลได้รับข้อความของคุณพร้อมคำจำกัดความของเครื่องมือ หากเครื่องมือมีประโยชน์ โมเดลจะส่ง `tool_calls` การตอบกลับแทนคำตอบที่เป็นข้อความ |
| **3. เรียกใช้ในเครื่อง** | โค้ดของคุณแยกวิเคราะห์การเรียกใช้เครื่องมือ เรียกใช้ฟังก์ชัน และรวบรวมผลลัพธ์ |
| **4. คำตอบสุดท้าย** | คุณส่งผลลัพธ์จากเครื่องมือกลับไปยังโมเดล แล้วโมเดลจะสร้างคำตอบสุดท้าย |

> **ประเด็นสำคัญ:** โมเดลไม่เคยเรียกใช้โค้ดด้วยตัวเอง แต่เพียง *ร้องขอ* ให้เรียกใช้เครื่องมือ แอปพลิเคชันของคุณเป็นผู้ตัดสินใจว่าจะทำตามคำขอนั้นหรือไม่ ซึ่งช่วยให้คุณควบคุมได้อย่างเต็มที่

---

## โมเดลใดบ้างที่รองรับการเรียกใช้เครื่องมือ

โมเดลไม่ได้รองรับการเรียกใช้เครื่องมือทั้งหมด ในแค็ตตาล็อกมีโมเดลอย่าง `qwen2.5-0.5b`, `qwen3-0.6b` และ `phi-4-mini` ที่ระบุว่ารองรับความสามารถนี้ ความพร้อมใช้งาน ความสามารถ และขนาดการดาวน์โหลดอาจแตกต่างกันไปตามรุ่นย่อย และเปลี่ยนแปลงได้เมื่อมีการอัปเดตแค็ตตาล็อก

ตรวจสอบโมเดลที่คุณวางแผนจะใช้:

```bash
foundry model info qwen2.5-0.5b -o json
```

มองหา `supportsToolCalling` และตรวจสอบรุ่นย่อยที่เลือกก่อนเรียกใช้ตัวอย่าง แบบฝึกหัดนี้ใช้ `qwen2.5-0.5b`; แม้จะเป็นโมเดลที่รองรับ ก็ยังอาจเรียกใช้เครื่องมือโดยไม่คาดคิด หรือเลือกที่จะไม่เรียกใช้ก็ได้

---

## วัตถุประสงค์การเรียนรู้

เมื่อจบแบบฝึกหัดนี้ คุณจะสามารถ:

- อธิบายรูปแบบการเรียกใช้เครื่องมือและเหตุผลที่สำคัญต่อเอเจนต์ AI
- กำหนดสคีมาของเครื่องมือโดยใช้รูปแบบการเรียกใช้ฟังก์ชันของ OpenAI
- จัดการลำดับการสนทนาที่เรียกใช้เครื่องมือหลายรอบ
- เรียกใช้เครื่องมือในเครื่องและส่งผลลัพธ์กลับไปยังโมเดล
- เลือกโมเดลที่เหมาะสมสำหรับกรณีการใช้งานที่เรียกใช้เครื่องมือ

---

## ข้อกำหนดเบื้องต้น

| ข้อกำหนด | รายละเอียด |
|-------------|---------|
| **Foundry Local CLI** | ติดตั้งแล้วบน `PATH` ([ส่วนที่ 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript หรือ C# ติดตั้ง SDK แล้ว ([ส่วนที่ 2](part2-foundry-local-sdk.md)) |
| **โมเดลที่รองรับการเรียกใช้เครื่องมือ** | qwen2.5-0.5b (จะดาวน์โหลดโดยอัตโนมัติ) |

---

## แบบฝึกหัด

### แบบฝึกหัดที่ 1 — ทำความเข้าใจลำดับการเรียกใช้เครื่องมือ

ก่อนเขียนโค้ด ให้ศึกษาลำดับในแผนภาพนี้:

![แผนภาพลำดับการเรียกใช้เครื่องมือ](../../../images/tool-calling-sequence.svg)

**ข้อสังเกตสำคัญ:**

1. คุณกำหนดเครื่องมือล่วงหน้าในรูปแบบออบเจ็กต์ JSON Schema
2. การตอบกลับของโมเดลมี `tool_calls` แทนเนื้อหาทั่วไป
3. การเรียกใช้เครื่องมือแต่ละครั้งมี `id` ที่ไม่ซ้ำกัน ซึ่งคุณต้องอ้างอิงเมื่อตอบกลับด้วยผลลัพธ์
4. โมเดลจะเห็นข้อความก่อนหน้าทั้งหมด *รวมถึง* ผลลัพธ์จากเครื่องมือเมื่อต้องสร้างคำตอบสุดท้าย
5. การตอบกลับหนึ่งครั้งอาจมีการเรียกใช้เครื่องมือหลายครั้ง

> **อภิปราย:** เหตุใดโมเดลจึงส่งการเรียกใช้เครื่องมือแทนที่จะเรียกใช้ฟังก์ชันโดยตรง วิธีนี้มีข้อดีด้านความปลอดภัยอย่างไร

---

### แบบฝึกหัดที่ 2 — กำหนดสคีมาของเครื่องมือ

กำหนดเครื่องมือโดยใช้รูปแบบมาตรฐานสำหรับการเรียกใช้ฟังก์ชันของ OpenAI เครื่องมือแต่ละรายการต้องมี:

- **`type`**: ต้องมีเสมอ `"function"`
- **`function.name`**: ชื่อฟังก์ชันที่สื่อความหมายชัดเจน (เช่น `get_weather`)
- **`function.description`**: คำอธิบายที่ชัดเจน ซึ่งโมเดลใช้ตัดสินใจว่าจะเรียกใช้เครื่องมือเมื่อใด
- **`function.parameters`**: ออบเจ็กต์ JSON Schema ที่อธิบายอาร์กิวเมนต์ที่คาดหวัง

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

> **แนวทางปฏิบัติที่ดีสำหรับคำอธิบายเครื่องมือ:**
> - ระบุให้ชัดเจน: “รับสภาพอากาศปัจจุบันของเมืองที่ระบุ” ดีกว่า “รับสภาพอากาศ”
> - อธิบายพารามิเตอร์ให้ชัดเจน: โมเดลอ่านข้อความอธิบายเหล่านี้เพื่อกรอกค่าที่ถูกต้อง
> - ระบุพารามิเตอร์ที่จำเป็นและไม่จำเป็น ซึ่งช่วยให้โมเดลตัดสินใจได้ว่าจะถามอะไรเพิ่มเติม

---

### แบบฝึกหัดที่ 3 — เรียกใช้ตัวอย่างการเรียกใช้เครื่องมือ

ตัวอย่างแต่ละภาษากำหนดเครื่องมือสองรายการ (`get_weather` และ `get_population`)ส่งคำถามที่อาจกระตุ้นให้ใช้เครื่องมือ เรียกใช้เครื่องมือที่ร้องขอในเครื่อง แล้วส่งผลลัพธ์กลับไปเพื่อสร้างคำตอบสุดท้าย

เครื่องมือตัวอย่างส่งกลับ **ข้อมูลจำลอง**: สภาพอากาศถูกกำหนดค่าไว้ตายตัว และค่าประชากรมาจากตารางค้นหาขนาดเล็ก ตัวอย่างเหล่านี้ไม่ได้ติดต่อบริการพยากรณ์อากาศหรือดึงข้อมูลปัจจุบัน โมเดลอาจไม่ใช้เครื่องมือ ส่งการตอบกลับว่างเปล่า หรือให้คำตอบสุดท้ายที่ไม่ถูกต้องได้เช่นกัน ดังนั้นให้เปรียบเทียบคำตอบกับผลลัพธ์จากเครื่องมือที่แสดง คำขอฟังก์ชันที่พิมพ์ออกมาเป็นข้อความทั่วไปไม่ใช่การเรียกใช้เครื่องมือแบบมีโครงสร้าง และตัวอย่างจะไม่เรียกใช้คำขอนั้น

<details>
<summary><strong>🐍 Python</strong></summary>

**ข้อกำหนดเบื้องต้น:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**เรียกใช้:**
```bash
python foundry-local-tool-calling.py
```

> **การแก้ไขปัญหา:** บน Windows หากการเปลี่ยนเส้นทางเอาต์พุตทำให้เกิดข้อผิดพลาด `UnicodeEncodeError`ให้เรียกใช้ `$env:PYTHONIOENCODING = "utf-8"` ใน PowerShell ก่อนเริ่มตัวอย่าง

**เอาต์พุตที่คาดหวัง:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**อธิบายโค้ด** (`python/foundry-local-tool-calling.py`):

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

**ข้อกำหนดเบื้องต้น:**
```bash
cd javascript
npm install
```

**เรียกใช้:**
```bash
node foundry-local-tool-calling.mjs
```

**เอาต์พุตที่คาดหวัง:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**อธิบายโค้ด** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK โหลดโมเดลและเริ่มบริการในเครื่อง ตัวอย่างส่ง `model.id` เป็น `modelId` ให้ตัวช่วย ซึ่งใช้ OpenAI SDK เพื่อส่งข้อความและคำจำกัดความของเครื่องมือ:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

ส่วนที่เหลือของตัวอย่างจะตรวจสอบ `assistantMessage.tool_calls`เรียกใช้ฟังก์ชันในเครื่องแต่ละรายการที่มีการร้องขอ แล้วส่งผลลัพธ์กลับไปยังโมเดล เอาต์พุตจะแตกต่างกันไปตามโมเดลและการเรียกใช้ ให้ตรวจสอบคำตอบสุดท้ายเทียบกับผลลัพธ์จากเครื่องมือ

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**ข้อกำหนดเบื้องต้น:**
```bash
cd csharp
dotnet restore
```

**เรียกใช้:**
```bash
dotnet run toolcall
```

**เอาต์พุตที่คาดหวัง:**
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

**อธิบายโค้ด** (`csharp/ToolCalling.cs`):

C# ใช้ตัวช่วย `ChatTool.CreateFunctionTool` เพื่อกำหนดเครื่องมือ:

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

### แบบฝึกหัดที่ 4 — ลำดับการสนทนาที่เรียกใช้เครื่องมือ

การทำความเข้าใจโครงสร้างข้อความเป็นสิ่งสำคัญ ลำดับการทำงานทั้งหมดแสดงไว้ที่นี่ โดยแสดงอาร์เรย์ `messages` ในแต่ละขั้นตอน:

**ขั้นตอนที่ 1 — คำขอเริ่มต้น:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**ขั้นตอนที่ 2 — โมเดลตอบกลับด้วย tool_calls (ไม่ใช่เนื้อหา):**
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

**ขั้นตอนที่ 3 — คุณเพิ่มข้อความของ assistant และผลลัพธ์จากเครื่องมือ:**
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

**ขั้นตอนที่ 4 — โมเดลสร้างคำตอบสุดท้ายโดยใช้ผลลัพธ์จากเครื่องมือ.**

> **สำคัญ:** ค่า `tool_call_id` ในข้อความของเครื่องมือต้องตรงกับค่า `id` จากการเรียกใช้เครื่องมือ วิธีนี้ช่วยให้โมเดลเชื่อมโยงผลลัพธ์กับคำขอได้

---

### แบบฝึกหัดที่ 5 — เรียกใช้เครื่องมือหลายรายการ

โมเดลอาจร้องขอให้เรียกใช้เครื่องมือหลายรายการในการตอบกลับครั้งเดียว ลองเปลี่ยนข้อความของผู้ใช้เพื่อกระตุ้นให้เรียกใช้หลายรายการ:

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

โมเดลอาจส่ง `tool_calls` สองรายการกลับมา โดยรายการหนึ่งใช้สำหรับ `get_weather` และอีกรายการใช้สำหรับ `get_population`ตัวอย่างจัดการการเรียกใช้หลายรายการโดยวนประมวลผลทีละรายการ แต่โมเดลอาจเลือกเรียกใช้น้อยกว่านั้นหรือตอบโดยตรง

> **ลองทำดู:** แก้ไขข้อความของผู้ใช้แล้วเรียกใช้ตัวอย่างอีกครั้ง โมเดลเรียกใช้เครื่องมือทั้งสองรายการหรือไม่

---

### แบบฝึกหัดที่ 6 — เพิ่มเครื่องมือของคุณเอง

ต่อยอดตัวอย่างรายการใดรายการหนึ่งด้วยเครื่องมือใหม่ ตัวอย่างเช่น เพิ่มเครื่องมือ `get_time` :

1. กำหนดสคีมาของเครื่องมือ:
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

2. เพิ่มตรรกะสำหรับเรียกใช้:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. เพิ่มเครื่องมือในอาร์เรย์ `tools` แล้วทดสอบด้วยคำถาม: “ตอนนี้ที่โตเกียวกี่โมง”

> **โจทย์ท้าทาย:** เพิ่มเครื่องมือที่คำนวณค่า เช่น เครื่องมือ `convert_temperature` ที่แปลงระหว่างองศาเซลเซียสกับฟาเรนไฮต์ ทดสอบด้วยคำถาม: “แปลง 100°F เป็นองศาเซลเซียส”

---

### แบบฝึกหัดที่ 7 — เปรียบเทียบไคลเอนต์เรียกใช้เครื่องมือในเครื่อง

ตัวอย่าง Python และ JavaScript ใช้ OpenAI SDK กับ REST endpoint ในเครื่องของ Foundry Local นอกจากนี้ Foundry Local SDK ยังมี API เซสชันแบบเนทีฟที่ไม่ต้องใช้ไคลเอนต์ HTTP

เปรียบเทียบลูปคำขอและผลลัพธ์จากเครื่องมือในตัวอย่างกับตัวอย่าง JavaScript ใน [ใช้การเรียกใช้เครื่องมือกับ Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)ทั้งสองแนวทางให้แอปพลิเคชันของคุณจัดการฟังก์ชันที่ถูกร้องขอและส่งผลลัพธ์กลับไปยังโมเดล

---

### แบบฝึกหัดที่ 8 — ทำความเข้าใจ tool_choice

พารามิเตอร์ `tool_choice` ใช้ระบุว่าโมเดลควรใช้เครื่องมืออย่างไร:

| ค่า | พฤติกรรม |
|-------|-----------|
| `"auto"` | โมเดลตัดสินใจว่าจะเรียกใช้เครื่องมือหรือไม่ (ค่าเริ่มต้น) |
| `"none"` | โมเดลจะไม่เรียกใช้เครื่องมือใด ๆ แม้จะมีการระบุเครื่องมือไว้ |
| `"required"` | ร้องขอให้เรียกใช้เครื่องมืออย่างน้อยหนึ่งรายการ (พยายามอย่างเต็มที่) |
| `{"type": "function", "function": {"name": "get_weather"}}` | ร้องขอให้เรียกใช้เครื่องมือที่ระบุชื่อ (พยายามอย่างเต็มที่) |

ลองใช้แต่ละตัวเลือกในตัวอย่าง Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **หมายเหตุ:** การรองรับแตกต่างกันไปตามโมเดล ตัวเลือก `"required"` และตัวเลือกที่ระบุชื่อฟังก์ชันเป็นแบบพยายามอย่างเต็มที่ ดังนั้นให้ตรวจสอบการตอบกลับว่ามีการเรียกใช้เครื่องมือหรือไม่ก่อนประมวลผลเสมอ

---

## ข้อผิดพลาดที่พบบ่อย

| ปัญหา | วิธีแก้ไข |
|---------|----------|
| โมเดลไม่เรียกใช้เครื่องมือเลย | ตรวจสอบความสามารถในการเรียกใช้เครื่องมือของโมเดล แล้วลองใช้พรอมป์ต์ที่จำเป็นต้องใช้เครื่องมือที่กำหนดไว้รายการใดรายการหนึ่ง |
| `tool_call_id` ไม่ตรงกัน | ใช้ค่า `id` จากการตอบกลับของการเรียกใช้เครื่องมือเสมอ อย่าใช้ค่าที่กำหนดไว้ตายตัว |
| โมเดลส่ง JSON ที่มีรูปแบบไม่ถูกต้องใน `arguments` | โมเดลขนาดเล็กบางครั้งอาจสร้าง JSON ที่ไม่ถูกต้อง ให้ครอบ `JSON.parse()` ด้วย try/catch |
| โมเดลเรียกใช้เครื่องมือที่ไม่มีอยู่ | เพิ่มตัวจัดการเริ่มต้นในฟังก์ชัน `execute_tool` ของคุณ |
| วนเรียกใช้เครื่องมือไม่สิ้นสุด | กำหนดจำนวนรอบสูงสุด (เช่น 5) เพื่อป้องกันการวนทำงานไม่รู้จบ |

---

## ประเด็นสำคัญที่ได้เรียนรู้

1. **การเรียกใช้เครื่องมือ** ช่วยให้โมเดลร้องขอการเรียกใช้ฟังก์ชันแทนการเดาคำตอบ
2. โมเดล **ไม่เคยเรียกใช้โค้ดด้วยตัวเอง**; แอปพลิเคชันของคุณเป็นผู้ตัดสินใจว่าจะเรียกใช้อะไร
3. กำหนดเครื่องมือเป็นออบเจ็กต์ **JSON Schema** ตามรูปแบบการเรียกใช้ฟังก์ชันของ OpenAI
4. การสนทนาใช้รูปแบบ **หลายรอบ**: ผู้ใช้ ตามด้วย assistant (tool_calls)แล้วตามด้วยเครื่องมือ (ผลลัพธ์)แล้วตามด้วย assistant (คำตอบสุดท้าย)
5. ตรวจสอบเสมอว่า **โมเดลและรุ่นย่อยที่เลือกนั้นรองรับการเรียกใช้เครื่องมือ**.
6. ใช้ endpoint ในเครื่องที่เข้ากันได้กับ OpenAI หรือ API เซสชันแบบเนทีฟของ SDK เพื่อส่งคำขอเรียกใช้เครื่องมือ

---

ไปต่อที่ [ส่วนที่ 12: สร้าง UI เว็บสำหรับ Zava Creative Writer](part12-zava-ui.md) เพื่อเพิ่มส่วนหน้าเว็บสำหรับไปป์ไลน์หลายเอเจนต์ พร้อมการสตรีมแบบเรียลไทม์

---

[← ส่วนที่ 10: โมเดลแบบกำหนดเอง](part10-custom-models.md) | [ส่วนที่ 12: UI ของ Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->