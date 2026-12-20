![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ส่วนที่ 2: เจาะลึก Foundry Local SDK

> **เป้าหมาย:** ใช้ Foundry Local SDK เพื่อค้นหาและจัดการโมเดลในเครื่อง และทำความเข้าใจว่าควรใช้บริการเว็บในเครื่องเมื่อใด

## ภาพรวม

ในส่วนที่ 1 คุณได้ใช้ส่วนติดต่อบรรทัดคำสั่งของ Foundry Local (CLI) เพื่อสำรวจโมเดล ตอนนี้คุณสามารถทำงานเดียวกันจากแอปพลิเคชันโดยใช้ชุดพัฒนาซอฟต์แวร์ (SDK)ได้ ให้นึกถึง SDK ว่าเป็นส่วนของแอปพลิเคชันที่เตรียมโมเดล จากนั้นโค้ดแชตของคุณก็จะใช้โมเดลตอบคำถามได้

คุณจะสำรวจวงจรการใช้งานโมเดลด้วย Python, JavaScript หรือ C#. เลือกภาษาหนึ่งภาษาและทำแบบฝึกหัดตามจังหวะของคุณเอง [เอกสารอ้างอิง SDK ปัจจุบัน](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) เป็นเอกสารอ้างอิงหลักสำหรับ API ทั้งหมด

## วัตถุประสงค์การเรียนรู้

เมื่อจบแล็บนี้ คุณจะสามารถทำสิ่งต่อไปนี้ได้:

- อธิบายความแตกต่างระหว่าง CLI กับ SDK
- เริ่มต้นตัวจัดการและค้นหาโมเดลในแค็ตตาล็อก
- อธิบายความแตกต่างระหว่างการดาวน์โหลด การโหลด และการยกเลิกการโหลดโมเดล
- อธิบายชื่อแทน รูปแบบฮาร์ดแวร์ และตัวให้บริการการประมวลผล
- เลือกใช้การอนุมานแบบเนทีฟหรือบริการเว็บในเครื่องที่เป็นตัวเลือกได้

---

## ข้อกำหนดเบื้องต้น

ทำ [ส่วนที่ 1](part1-getting-started.md)ให้เสร็จสมบูรณ์ สำหรับตัวอย่างในเวิร์กช็อป ให้ใช้ Python 3.11–3.14, Node.js 22 ขึ้นไป หรือ .NET 10 SDK ช่วงเวอร์ชันของ Python ยังรองรับ dependency ของ Agent Framework ที่ใช้ในแบบฝึกหัดภายหลังด้วย

CLI มีประโยชน์สำหรับสำรวจแค็ตตาล็อก แต่ SDK ปัจจุบันไม่จำเป็นต้องใช้ CLI บนอุปกรณ์ของผู้ใช้ปลายทางของแอปพลิเคชัน คุณต้องเชื่อมต่ออินเทอร์เน็ตเพื่อดาวน์โหลดแพ็กเกจ โมเดล และอาจรวมถึงตัวให้บริการการประมวลผลในครั้งแรก

> **หมายเหตุ:** โปรเจกต์ C ของเวิร์กช็อป# กำหนดเป้าหมายเป็น .NET 10 ซึ่งเป็นรุ่นที่มีการสนับสนุนระยะยาว .NET 9 สิ้นสุดการสนับสนุนเมื่อวันที่ 10 พฤศจิกายน 2026 ดู [วงจรการใช้งาน .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## แนวคิด: SDK และ CLI

เครื่องมือทั้งสองใช้จัดการโมเดลในเครื่อง แต่ตอบโจทย์การใช้งานต่างกัน ใช้ CLI แบบโต้ตอบ และใช้ SDK เมื่อโปรแกรมของคุณต้องจัดการโมเดลเอง

| งาน | CLI | SDK |
|------|-----|-----|
| ค้นหาโมเดล | `foundry model list` | เรียกดูแค็ตตาล็อกของตัวจัดการ |
| ดาวน์โหลดโมเดล | `foundry model download <alias>` | ดาวน์โหลดผ่านออบเจ็กต์โมเดล |
| ตรวจสอบเซิร์ฟเวอร์ | `foundry server status` | เริ่มบริการเว็บเสริมและอ่าน URL ของบริการ |
| เรียกใช้การอนุมาน | คำสั่ง CLI | การอนุมานแบบเนทีฟภายในโปรเซส หรือปลายทางในเครื่องที่เข้ากันได้กับ OpenAI |

ระนาบ **ควบคุม** เตรียมโมเดล โดยค้นหา ดาวน์โหลด โหลด และยกเลิกการโหลดโมเดล ส่วน **ระนาบ** ข้อมูลจะจัดการการอนุมาน ได้แก่ การส่งพรอมป์และรับคำตอบที่สร้างขึ้น การอนุมานแบบเนทีฟไม่ต้องใช้เซิร์ฟเวอร์ HTTP ส่วน SDK การอนุมานภายนอกจะใช้บริการเว็บในเครื่องที่เป็นตัวเลือก

---

## แบบฝึกหัดในแล็บ

### แบบฝึกหัดที่ 1: ติดตั้ง SDK

ใช้ไฟล์ dependency ของโปรเจกต์เวิร์กช็อป แทนการนำโค้ดจาก SDK คนละรุ่นมารวมกัน ตรวจสอบไฟล์ใน checkout ของคุณเพื่อดูเวอร์ชันที่ติดตั้งจริง

<details>
<summary><h3>🐍 Python</h3></summary>

จากรูทของ repository ให้สร้าง virtual environment แล้วเปิดใช้งาน:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

บน macOS หรือ Linux ให้ใช้:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

แพ็กเกจปัจจุบันคือ `foundry-local-sdk`และนำเข้าในชื่อ `foundry_local_sdk`ส่วนการนำเข้าและการเริ่มต้นระบบด้วย constructor แบบเก่าเป็นของ SDK รุ่นเดิม ดู `foundry_local` คู่มือการย้ายระบบ [📘 JavaScript](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>💜 C</h3></summary>

```bash
cd javascript
npm install
```

ไฟล์ของเวิร์กช็อป `package.json` กำหนดเวอร์ชันไว้ที่ `foundry-local-sdk` 2.5.0 ซอร์ส JavaScript v2 อยู่ใน [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)ส่วนไดเรกทอรีเก่า `sdk/js` อธิบายการทำงานของรุ่นเดิม อย่านำตัวอย่างจากแพ็กเกจคนละรุ่นหลักมาปะปนกัน

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

สำหรับโปรเจกต์ใหม่ [เอกสารอ้างอิง SDK ปัจจุบัน](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ใช้ `Microsoft.AI.Foundry.Local`. การตั้งค่าโปรเจกต์เฉพาะแพลตฟอร์ม ตัวระบุรันไทม์ และ dependency เสริมสำหรับ GPU บน Linux ล้วนมีความสำคัญ ให้ทำตามเอกสารอ้างอิงดังกล่าวและ [โปรเจกต์ web-server อย่างเป็นทางการ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)แทนการคัดลอกช่วงเวอร์ชันแพ็กเกจ WinML เก่า [หน้าแพ็กเกจ NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) แสดงเวอร์ชันที่เผยแพร่แล้ว

> **หมายเหตุ:** การกำหนดค่าโปรเจกต์ของตัวอย่างอย่างเป็นทางการอาจตั้งเป้าหมายเป็น .NET 9 ตรวจสอบ target ของโปรเจกต์และปรับให้เป็น framework ที่ยังได้รับการสนับสนุนก่อนนำไปใช้เป็นโปรเจกต์ใหม่ แล้วตรวจสอบผลลัพธ์บนแพลตฟอร์มของคุณ

</details>

### แบบฝึกหัดที่ 2: สำรวจแค็ตตาล็อก

แค็ตตาล็อก **จะแสดงรายการโมเดลที่ SDK ใช้งานได้ แต่ไม่ได้หมายความว่ามีการดาวน์โหลดโมเดลทั้งหมดแล้ว เริ่มจากคู่มือเริ่มต้นฉบับย่อสำหรับภาษาของคุณใน** เอกสารอ้างอิง SDK ปัจจุบัน [คู่มือนี้สร้างตัวจัดการและแสดงรายการโมเดลโดยไม่โหลดโมเดล](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)ภาษา

| การเริ่มต้นและแค็ตตาล็อก | Python |
|----------|------------------------------|
| จากนั้น | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`JavaScript `FoundryLocalManager.instance.catalog.list_models()` |
| จากนั้น | `const manager = FoundryLocalManager.create({ appName: "app-name" })`C `await manager.catalog.getModels()` |
| จากนั้น# | `CreateAsync(config, logger)`และ `FoundryLocalManager.Instance.GetCatalogAsync()` การเข้าถึง singleton ของ Python เป็นส่วนหนึ่งของ Python API ปัจจุบัน ใน JavaScript 2.5.0 ให้ใช้ตัวจัดการที่ส่งกลับมาจาก `ListModelsAsync()` |

และ dispose เมื่อใช้งานเสร็จ `create()` 🐍 Python

<details>
<summary><h3>บันทึกตัวอย่างนี้เป็น</h3></summary>

ใน `inspect_catalog.py` จากนั้นเรียกใช้ `python`จากไดเรกทอรีนั้น: `python inspect_catalog.py` ผลลัพธ์ที่คาดหวัง

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**จำนวนและชื่อแทนสูงสุดสิบรายการจะปรากฏขึ้น การแสดงรายการนี้ไม่ได้ดาวน์โหลดโมเดล ตัวจัดการจะถูกปิดแม้ว่าการแสดงรายการจะล้มเหลว:** 📘 JavaScript

</details>

<details>
<summary><h3>ลองใช้ตัวอย่าง JavaScript 2.5.0 ฉบับสมบูรณ์นี้หลังติดตั้ง dependency ของเวิร์กช็อปแล้ว บันทึกเป็น</h3></summary>

ใน `inspect-catalog.mjs` จากนั้นเรียกใช้ `javascript`ผลลัพธ์ที่คาดหวัง `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**คุณจะเห็นจำนวนชื่อแทน ID ที่เลือก และ ID กับ metadata ที่มีของรูปแบบต่าง ๆ สำหรับชื่อแทนนั้น จำนวนและฟิลด์จะแตกต่างกันไปตามอุปกรณ์และแค็ตตาล็อก หากไม่มีชื่อแทนนั้น ให้เลือกจาก:** การตรวจสอบแค็ตตาล็อกไม่ได้ดาวน์โหลดโมเดล ตัวอย่างนี้เป็นไปตาม `foundry model list`API โมเดล JavaScript ตามเวอร์ชัน [และ](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) ชนิด metadata [💜 C](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>ใน#</h3></summary>

ให้แทรกโค้ดต่อไปนี้ทันทีหลัง [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)เรียกใช้ `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

จาก `dotnet run chat` ผลลัพธ์ที่คาดหวัง `csharp`. **จำนวนและชื่อแทนสูงสุดสิบรายการจะปรากฏก่อนที่ตัวอย่างจะดำเนินการดาวน์โหลดและโหลดโมเดลที่เลือกต่อไป โค้ดส่วนนี้เป็นส่วนเพิ่มเติมของเมธอดที่มีอยู่ ไม่ใช่โปรแกรมเดี่ยว:** หากต้องการตรวจสอบ metadata ในหลายแทร็ก ให้ใช้

</details>

และ `foundry model info phi-3.5-mini` โดยไม่อิงฟิลด์จาก `foundry model list --variants` API รุ่นเก่า `FoundryModelInfo` แบบฝึกหัดที่ 3: ดาวน์โหลด โหลด และยกเลิกการโหลด

### ตอนนี้มาดูเส้นทางการใช้งานโมเดล

แคช **คือพื้นที่จัดเก็บบนดิสก์ ส่วนการโหลดจะย้ายโมเดลที่เลือกเข้าสู่รันไทม์เพื่อใช้อนุมาน การยกเลิกการโหลดจะปล่อยโมเดลออกจากหน่วยความจำ แต่ไม่ได้ลบไฟล์ที่ดาวน์โหลดไว้ในแคช** เลือกชื่อแทนจาก

1. หรือแค็ตตาล็อก SDK โดย `foundry model list` ชื่อแทน **คือชื่อย่อ เช่น** หรือ `phi-4-mini`, `phi-3.5-mini`รับออบเจ็กต์โมเดลด้วย `qwen2.5-0.5b`.
2. ใน Python, `manager.catalog.get_model(alias)` ใน JavaScript หรือ `await manager.catalog.getModel(alias)` ใน C `await catalog.GetModelAsync(alias)` ตรวจสอบว่าค้นหาโมเดลสำเร็จหรือไม่ หากจำเป็นให้ดาวน์โหลด แล้วโหลดโมเดล หลังใช้งานให้ยกเลิกการโหลดและล้างทรัพยากร#.
3. หากต้องการตัวอย่างแชตฉบับสมบูรณ์ ให้อ่านตัวอย่างเวิร์กช็อปที่ตรงกับภาษา:

หรือ [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)ส่วนที่ 3 จะแนะนำขั้นตอนการเรียกใช้ ตัวอย่าง Python และ JavaScript ใช้ [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)เพื่อล้างทรัพยากร ส่วนตัวอย่าง C `finally` จะยกเลิกการโหลดตามขั้นตอนปกติ ดังนั้นเมื่อดัดแปลง ให้ออกแบบการล้างทรัพยากรให้ปลอดภัยต่อข้อผิดพลาด# ขั้นตอน

| Python | JavaScript | C | ดาวน์โหลด# |
|------|--------|------------|----|
| โหลด | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| ยกเลิกการโหลด | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| สิ่งเหล่านี้เป็นการดำเนินการแยกกันกับโมเดลที่คุณได้รับในขั้นตอนที่ 2 ไม่ใช่โปรแกรมเดี่ยว สำเนาที่ดาวน์โหลดจะยังอยู่ในแคชหลังยกเลิกการโหลด ดังนั้นการเรียกใช้ครั้งถัดไปจึงนำกลับมาใช้ได้ | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

ลองทำวงจรการใช้งานทั้งหมดด้วย CLI ก่อน หากไม่มีชื่อแทนนี้ ให้เปลี่ยนเป็นชื่ออื่น:

ผลลัพธ์ที่คาดหวัง

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**โมเดลที่แคชไว้ยังคงปรากฏในรายการหลังจากยกเลิกการโหลด การดาวน์โหลดครั้งแรกอาจใช้เวลา คำสั่งเหล่านี้จัดการ daemon ของ CLI ส่วนแอปพลิเคชัน SDK จะจัดการรันไทม์ภายในโปรเซสของตนเอง และอาจมีการกำหนดค่าหรือตำแหน่งแคชต่างกัน อย่าคิดว่ารายการโมเดลที่โหลดของ daemon จะตรงกับรายการที่โหลดโดยแอปพลิเคชัน SDK ดู:** เอกสารอ้างอิง CLI [หากต้องการดูวงจรการใช้งานเดียวกันผ่าน SDK ให้ใช้ตัวอย่าง JavaScript ฉบับสมบูรณ์ในแบบฝึกหัดที่ 5 ด้านล่าง ตัวอย่างนี้ตรวจสอบโมเดลที่แคชและโมเดลที่โหลดผ่านตัวจัดการของตัวเองก่อนและหลังการดำเนินการ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

เคล็ดลับ

> **การดาวน์โหลดครั้งแรกอาจใช้เวลาหลายนาทีและใช้พื้นที่ดิสก์มาก ความพร้อมใช้งาน ขนาดโมเดล และฮาร์ดแวร์ที่เข้ากันได้อาจเปลี่ยนแปลงได้ ดังนั้นให้ตรวจสอบแค็ตตาล็อกปัจจุบันแทนการยึดตามรายการตายตัว:** โปรเจกต์ต้นทาง [อธิบายตระกูลโมเดล เช่น GPT-OSS, Qwen, DeepSeek, Mistral และ Phi แต่ไม่ใช่ทุกรุ่นหรือทุกตัวแปรที่จะใช้งานได้บนทุกอุปกรณ์](https://github.com/microsoft/Foundry-Local) แบบฝึกหัดที่ 4: ทำความเข้าใจรูปแบบและฮาร์ดแวร์

### รูปแบบ

คือโมเดลที่เตรียมไว้สำหรับรันไทม์หรืออุปกรณ์ที่เฉพาะเจาะจง ส่วน **ตัวให้บริการการประมวลผล** EP **เชื่อมการอนุมานเข้ากับฮาร์ดแวร์ เช่น CPU, GPU หรือ NPU ชื่อแทนช่วยให้ SDK เลือกรูปแบบที่เหมาะสมและมีให้ใช้งานได้ แต่ไม่ได้รับประกันว่าจะใช้อุปกรณ์ใดอุปกรณ์หนึ่ง หรือได้ประสิทธิภาพดีที่สุดในทุกการกำหนดค่า** (เรียกใช้) และ

เพื่อตรวจสอบตัวเลือกที่มี สำหรับ metadata และเมธอดการเลือกเฉพาะ SDK ให้ดูเอกสารอ้างอิงของเวอร์ชันที่ติดตั้ง `foundry model list --variants` metadata ช่วยให้คุณเปรียบเทียบงาน ขนาด ใบอนุญาต และรูปแบบต่าง ๆ ที่มีของโมเดลก่อนดาวน์โหลด ตรวจสอบรายละเอียดเหล่านี้ในแค็ตตาล็อกปัจจุบัน โมเดลที่เหมาะกับแชตอาจไม่เหมาะกับการถอดเสียงพูดหรือการเรียกใช้เครื่องมือ `foundry model info <alias>` คู่มือการผสานการอนุมาน

ปัจจุบันมีตัวอย่างการลงทะเบียนตัวให้บริการการประมวลผล การรองรับและการตั้งค่าฮาร์ดแวร์แตกต่างกันตามแพลตฟอร์มและเวอร์ชันแพ็กเกจ อย่าคิดว่าจะต้องใช้แพ็กเกจ WinML แยกต่างหาก หรือมีตัวให้บริการ NPU เฉพาะอยู่ ให้ตรวจสอบการกำหนดค่าโปรเจกต์อย่างเป็นทางการและตัวให้บริการที่อุปกรณ์ของคุณมี

แบบฝึกหัดที่ 5: การอนุมานแบบเนทีฟหรือ HTTP ในเครื่อง? [การอนุมานแบบเนทีฟทำงานภายในโปรเซสของแอปพลิเคชัน เป็นจุดเริ่มต้นที่เหมาะเมื่อมีเพียงแอปพลิเคชันนั้นที่ต้องใช้โมเดล](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) คู่มือแชตแบบเนทีฟ

### มีตัวอย่างปัจจุบันฉบับสมบูรณ์สำหรับแต่ละภาษา

บริการเว็บในเครื่องเปิดเผยปลายทาง REST ที่เข้ากันได้กับ OpenAI ใช้บริการนี้เมื่อ OpenAI SDK หรือไคลเอนต์ HTTP อื่นต้องเรียกใช้โมเดล เริ่มบริการก่อนอ่าน URL ที่กำหนดให้ แล้วต่อท้าย [สำหรับไคลเอนต์ OpenAI ตามที่แสดงในส่วนที่ 3 พอร์ตที่กำหนดแบบไดนามิกช่วยหลีกเลี่ยงการสมมติว่าพอร์ตตายตัวว่างอยู่](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) หมายเหตุ

JavaScript SDK 2.5.0 ใช้ `/v1` สำหรับตัวอย่างแบบเนทีฟด้านล่าง ส่วน

> **โดยตรงแบบเก่า:** เลิกใช้แล้วและมีรูปแบบการตอบกลับต่างออกไป ดู `ChatSession` คู่มือแชตแบบเนทีฟ `ChatClient` ลองใช้การสตรีมแบบเนทีฟและการตรวจสอบวงจรการใช้งานของ SDK ไปพร้อมกัน บันทึกตัวอย่าง JavaScript 2.5.0 ฉบับสมบูรณ์นี้เป็น [ใน](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

แล้วเรียกใช้ `native-lifecycle.mjs` ผลลัพธ์ที่คาดหวัง `javascript` ข้อความจะทยอยมาทีละส่วน หลังยกเลิกการโหลด โมเดลจะไม่ปรากฏว่าโหลดอยู่ในตัวจัดการนี้อีกต่อไป แต่ยังคงอยู่ในแคช อาจมีโมเดลอื่นปรากฏในรายการด้วย ตัวอย่างนี้ไม่ได้เริ่มบริการเว็บ หากอุปกรณ์ของคุณต้องตั้งค่าตัวให้บริการการประมวลผลเพิ่มเติม ให้ดู `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**คู่มือการผสานระบบอย่างเป็นทางการ:** คู่มือการผสานระบบอย่างเป็นทางการ [คู่มือการผสานระบบอย่างเป็นทางการ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **การแก้ไขปัญหา:** การสร้างผลลัพธ์แบบ Native อาจใช้หน่วยความจำจำนวนมากสำหรับแคชบริบทของโมเดล หากจัดสรรหน่วยความจำไม่สำเร็จ ให้ปิดแอปพลิเคชันอื่นที่ใช้หน่วยความจำมาก หรือลองใช้โมเดลขนาดเล็กกว่า เช่น `qwen2.5-0.5b`, โดยเปลี่ยนชื่อแทน ผลลัพธ์และความต้องการหน่วยความจำจะแตกต่างกันไปตามโมเดลและอุปกรณ์

ผู้เรียน Python และ C# สามารถดูตัวอย่างทั้งหมดได้ใน [คู่มือแชตแบบ Native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), แล้วเปรียบเทียบผลลัพธ์กับตัวอย่าง HTTP ในส่วนที่ 3

### แบบฝึกหัดที่ 6: ตรวจสอบเวอร์ชันโมเดลและการอัปเดตรายการแค็ตตาล็อก

รายการแค็ตตาล็อกโมเดลที่พร้อมใช้งานเปลี่ยนแปลงไปตามเวลา ในแบบฝึกหัดแค็ตตาล็อกของ JavaScript 2.5.0 ให้เพิ่มข้อความต่อไปนี้หลังจากเรียกใช้ `model` เพื่อเปรียบเทียบตัวแปรที่เลือกกับเวอร์ชันล่าสุดที่ตรงกันในแค็ตตาล็อก:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**ผลลัพธ์ที่คาดหวัง:** ID อาจตรงกันหรือแตกต่างกัน การตรวจสอบนี้ดูข้อมูลเมตาของแค็ตตาล็อกใน SDK ไม่ได้บังคับให้รีเฟรช ดาวน์โหลด โหลด หรืออัปเกรดโมเดล โปรดตรวจสอบตัวแปร ขนาด ใบอนุญาต และความเข้ากันได้กับฮาร์ดแวร์ก่อนเลือกเวอร์ชันอื่น มีเอกสารอธิบายเมธอดนี้ไว้ใน [ซอร์สแค็ตตาล็อกที่ระบุเวอร์ชัน](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

ตัวอย่าง Python แบบเก่า `refresh_catalog()`, `is_model_upgradeable()`และตัวอย่าง `upgrade_model()` เป็นของ API รุ่นเก่า โปรดตรวจสอบ [เอกสารอ้างอิงปัจจุบัน](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) และคู่มือการย้ายระบบของเวอร์ชันที่ติดตั้ง ก่อนลองรีเฟรชหรืออัปเกรดอย่างชัดเจน แล็บนี้ไม่ได้ยืนยันว่ามีการดำเนินการสาธารณะที่เทียบเท่ากัน หากยังไม่มี API ที่ผ่านการตรวจสอบแล้ว

### แบบฝึกหัดที่ 7: เปรียบเทียบโมเดลการให้เหตุผล

ลองใช้นามแฝงของโมเดลแชตตัวที่สองที่มีให้ใช้บนอุปกรณ์ของคุณ หากแค็ตตาล็อกมี `phi-4-mini-reasoning` สำหรับฮาร์ดแวร์ของคุณ ให้เปรียบเทียบกับโมเดลแชตอื่นที่พร้อมใช้งานโดยใช้คำถามคณิตศาสตร์เดียวกัน [การ์ดโมเดล](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ของ Microsoft อธิบายว่าโมเดลนี้เน้นการให้เหตุผลทางคณิตศาสตร์

ตัวอย่างเช่น หลังจากตรวจสอบนามแฝงใน `foundry model list`แล้ว ให้เรียกใช้คำสั่งต่อไปนี้แยกกัน:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**ผลลัพธ์ที่คาดหวัง:** เปรียบเทียบคำตอบกับ 391 และสังเกตเวลาตอบสนองกับความยาวของผลลัพธ์ โมเดลอาจให้คำตอบที่แตกต่างกันหรือไม่ถูกต้อง โมเดลการให้เหตุผลอาจมีเครื่องหมายเฉพาะของโมเดล อย่าคิดว่าโมเดลทุกตัวจะแสดงการให้เหตุผลหรือใช้แท็กเดียวกัน หากไม่มีนามแฝงของโมเดลการให้เหตุผล ให้เปรียบเทียบโมเดลแชตสองตัวที่มีให้ใช้งานแทน

หากไม่พบโมเดลหรือโหลดไม่ได้ ให้แสดงรายการแค็ตตาล็อกอีกครั้งแล้วลองใช้ตัวแปรที่เข้ากันได้ ตรวจสอบ [เอกสารอ้างอิง CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) และเอกสารอ้างอิง SDK สำหรับเวอร์ชันที่ติดตั้ง ก่อนเปลี่ยนการตั้งค่าฮาร์ดแวร์

---

## ประเด็นสำคัญที่ได้เรียนรู้

| แนวคิด | สิ่งที่ได้เรียนรู้ |
|---------|------------------|
| แค็ตตาล็อกและแคช | รายการโมเดลที่พร้อมใช้งานกับโมเดลที่ดาวน์โหลดแล้วเป็นคนละรายการกัน |
| วงจรการใช้งาน | ค้นหา → ดาวน์โหลด → โหลด → ใช้งาน → ยกเลิกการโหลด |
| นามแฝง | ชื่อแบบย่อช่วยเลือกตัวแปรที่เหมาะสมกับฮาร์ดแวร์และพร้อมใช้งาน |
| Native และ REST | การอนุมานภายในโปรเซสไม่จำเป็นต้องใช้บริการเว็บ ส่วนไคลเอ็นต์ที่เข้ากันได้กับ OpenAI ใช้ปลายทางภายในเครื่องได้ตามต้องการ |
| เวอร์ชัน | SDK แต่ละรุ่นมี API แตกต่างกัน ให้ใช้ตัวอย่างที่ตรงกับแพ็กเกจที่ติดตั้ง |

## แหล่งข้อมูล

- [เอกสารอ้างอิง SDK ปัจจุบัน](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [คู่มือการย้ายระบบ SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [การผสานรวม Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [การสร้างแชตให้เสร็จสมบูรณ์แบบ Native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## ขั้นตอนถัดไป

ไปต่อที่ [ส่วนที่ 3: การใช้ SDK กับ OpenAI](part3-sdk-and-apis.md) เพื่อเชื่อมต่อไคลเอ็นต์ OpenAI กับโมเดลภายในเครื่อง

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->