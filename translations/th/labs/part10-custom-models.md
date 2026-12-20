![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ส่วนที่ 10: การใช้โมเดลแบบกำหนดเองหรือโมเดลจาก Hugging Face กับ Foundry Local

> **เป้าหมาย:** เรียนรู้วิธีคอมไพล์โมเดล Hugging Face ที่เข้ากันได้ให้อยู่ในรูปแบบ ONNX ลงทะเบียนกับ Foundry Local และใช้งาน CLI กับ API ที่เข้ากันได้กับ OpenAI

## ภาพรวม

Foundry Local มาพร้อมแค็ตตาล็อกโมเดลที่คอมไพล์ไว้ล่วงหน้า แต่คุณไม่ได้จำกัดอยู่แค่ในรายการนั้น โมเดลภาษาบางรุ่นที่มีให้ใช้งานบน [Hugging Face](https://huggingface.co/) หรือจัดเก็บไว้ในเครื่องในรูปแบบ PyTorch / Safetensors สามารถแปลงเป็นโมเดล ONNX Runtime GenAI ที่เข้ากันได้ การรองรับขึ้นอยู่กับสถาปัตยกรรมโมเดล เครื่องมือแปลง และฮาร์ดแวร์เป้าหมาย

แบบฝึกหัดด้านล่างจะสำรวจ **ONNX Runtime GenAI Model Builder**. นอกจากนี้ Microsoft ยังมีเอกสารเกี่ยวกับ [Olive สำหรับการคอมไพล์โมเดล](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) และแนะนำให้ตรวจสอบสูตรการตั้งค่าปัจจุบันของแต่ละโมเดล คำสั่งแปลงและสถาปัตยกรรมที่รองรับอาจเปลี่ยนไปในแต่ละรุ่น

แล็บนี้ใช้ **Qwen/Qwen3-0.6B** จาก Hugging Face เป็นตัวอย่าง ตัวอย่างนี้ต้องดาวน์โหลดโมเดล และยังไม่ได้ทดสอบยืนยันกับ model builder รุ่นปัจจุบันทุกเวอร์ชัน หากการแปลงล้มเหลว โปรดดู [คู่มือการคอมไพล์ Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ฉบับปัจจุบันและสูตรการตั้งค่าของโมเดลก่อนดำเนินการต่อ

---

## วัตถุประสงค์การเรียนรู้

เมื่อจบแล็บนี้ คุณจะสามารถ:

- อธิบายประโยชน์ของการคอมไพล์โมเดลแบบกำหนดเองและกรณีที่จำเป็นต้องใช้
- ติดตั้ง ONNX Runtime GenAI model builder
- คอมไพล์โมเดล Hugging Face เป็นรูปแบบ ONNX ที่ปรับประสิทธิภาพแล้วด้วยคำสั่งเดียว
- ทำความเข้าใจพารามิเตอร์สำคัญในการคอมไพล์ (execution provider, precision)
- สร้างข้อมูลเมตาของโมเดลเพื่อให้ SDK ค้นพบแคชได้
- ลงทะเบียนโมเดลที่คอมไพล์และเข้ากันได้ด้วย Foundry Local CLI
- เรียกใช้การอนุมานกับโมเดลแบบกำหนดเองผ่าน CLI, REST API และ OpenAI SDK

---

## ข้อกำหนดเบื้องต้น

| ข้อกำหนด | รายละเอียด |
|-------------|---------|
| **Foundry Local CLI** | ติดตั้งแล้วและพร้อมใช้งานตามที่ระบุใน `PATH` ([ส่วนที่ 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | ช่วงเวอร์ชัน Python ที่เวิร์กช็อปรองรับ ทั้งนี้ builder มีข้อกำหนดเวอร์ชันของตัวเองด้วย |
| **pip** | ตัวจัดการแพ็กเกจ Python |
| **พื้นที่ดิสก์** | มีพื้นที่ว่างอย่างน้อย 5 GB สำหรับไฟล์โมเดลต้นฉบับและไฟล์โมเดลที่คอมไพล์แล้ว |
| **บัญชี Hugging Face** | โมเดลบางรุ่นกำหนดให้คุณยอมรับใบอนุญาตก่อนดาวน์โหลด Qwen3-0.6B ใช้ใบอนุญาต Apache 2.0 และดาวน์โหลดได้ฟรี |

---

## การตั้งค่าสภาพแวดล้อม

การคอมไพล์โมเดลต้องใช้แพ็กเกจ Python ขนาดใหญ่หลายรายการ (PyTorch, ONNX Runtime GenAI, Transformers)สร้างสภาพแวดล้อมเสมือนแยกต่างหาก เพื่อไม่ให้แพ็กเกจเหล่านี้รบกวน Python ของระบบหรือโปรเจกต์อื่น

```bash
# From the repository root
python -m venv .venv
```

เปิดใช้งานสภาพแวดล้อม:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

อัปเกรด pip เพื่อหลีกเลี่ยงปัญหาการแก้ไขการพึ่งพา:

```bash
python -m pip install --upgrade pip
```

> **เคล็ดลับ:** หากคุณมี `.venv` จากแล็บก่อนหน้าอยู่แล้ว ก็สามารถนำมาใช้ซ้ำได้ เพียงตรวจสอบให้แน่ใจว่าเปิดใช้งานแล้วก่อนดำเนินการต่อ

---

## แนวคิด: ขั้นตอนการคอมไพล์

Foundry Local ต้องใช้โมเดลในรูปแบบ ONNX พร้อมการกำหนดค่า ONNX Runtime GenAI โมเดลโอเพนซอร์สส่วนใหญ่บน Hugging Face เผยแพร่เป็นน้ำหนัก PyTorch หรือ Safetensors จึงต้องผ่านขั้นตอนการแปลง

![ขั้นตอนการคอมไพล์โมเดลแบบกำหนดเอง](../../../images/custom-model-pipeline.svg)

### Model Builder ทำอะไรบ้าง

1. **ดาวน์โหลด** โมเดลต้นฉบับจาก Hugging Face (หรืออ่านจากพาธในเครื่อง).
2. **แปลง** น้ำหนัก PyTorch / Safetensors ให้เป็นรูปแบบ ONNX
3. **ทำควอนไทซ์** โมเดลให้มีความละเอียดต่ำลง (เช่น int4) เพื่อลดการใช้หน่วยความจำและเพิ่มปริมาณงาน
4. **สร้าง** การกำหนดค่า ONNX Runtime GenAI (`genai_config.json`)เทมเพลตแชต (`chat_template.jinja`)และไฟล์ tokenizer ทั้งหมด เพื่อให้ Foundry Local โหลดและให้บริการโมเดลได้

### ONNX Runtime GenAI Model Builder เทียบกับ Microsoft Olive

คุณอาจพบการอ้างถึง **Microsoft Olive** ในฐานะเครื่องมือทางเลือกสำหรับการปรับประสิทธิภาพโมเดล ทั้งสองเครื่องมือสร้างโมเดล ONNX ได้ แต่มีวัตถุประสงค์และข้อแลกเปลี่ยนที่แตกต่างกัน:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **แพ็กเกจ** | `onnxruntime-genai` | `olive-ai` |
| **วัตถุประสงค์หลัก** | แปลงและทำควอนไทซ์โมเดล generative AI เพื่อใช้อนุมานด้วย ONNX Runtime GenAI | เฟรมเวิร์กปรับประสิทธิภาพโมเดลแบบครบวงจร รองรับแบ็กเอนด์และฮาร์ดแวร์เป้าหมายหลายประเภท |
| **ความง่ายในการใช้งาน** | คำสั่งเดียว — แปลงและทำควอนไทซ์ในขั้นตอนเดียว | ทำงานตามเวิร์กโฟลว์ — ปรับแต่งไปป์ไลน์หลายรอบด้วย YAML ได้/JSON |
| **รูปแบบเอาต์พุต** | รูปแบบ ONNX Runtime GenAI | รูปแบบ ONNX ทั่วไป, ONNX Runtime GenAI หรือรูปแบบอื่น ขึ้นอยู่กับเวิร์กโฟลว์ |
| **ฮาร์ดแวร์เป้าหมาย** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN และอื่น ๆ |
| **ตัวเลือกการทำควอนไทซ์** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 รวมถึงการปรับกราฟและการปรับแต่งรายเลเยอร์ |
| **ขอบเขตของโมเดล** | โมเดล Generative AI (LLMs, SLMs) | โมเดลใดก็ได้ที่แปลงเป็น ONNX ได้ (vision, NLP, audio, multimodal) |
| **เหมาะที่สุดสำหรับ** | การคอมไพล์โมเดลเดียวอย่างรวดเร็วเพื่ออนุมานในเครื่อง | ไปป์ไลน์ใช้งานจริงที่ต้องการควบคุมการปรับประสิทธิภาพอย่างละเอียด |
| **ขนาดการพึ่งพา** | ปานกลาง (PyTorch, Transformers, ONNX Runtime) | ใหญ่กว่า (เพิ่มเฟรมเวิร์ก Olive และส่วนเสริมที่เลือกได้ตามเวิร์กโฟลว์) |
| **การผสานรวมกับ Foundry Local** | ต้องใช้แอสเซ็ตที่เข้ากันได้และลงทะเบียน | ขึ้นอยู่กับสูตรการตั้งค่าและรูปแบบเอาต์พุตที่เลือก |

> **หมายเหตุ:** เอาต์พุตและการรองรับฮาร์ดแวร์ของ Model Builder แตกต่างกันตามเวอร์ชันและโมเดล คู่มือ [การคอมไพล์ Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ฉบับปัจจุบันใช้ Olive โปรดตรวจสอบคู่มือนี้และ [เอกสาร Olive](https://microsoft.github.io/Olive/) เพื่อดูแนวทางการแปลงที่เป็นปัจจุบัน คลังสูตรการตั้งค่าที่ลิงก์จากคู่มือการคอมไพล์ไม่พร้อมใช้งานเมื่อตรวจสอบ

> **หมายเหตุ:** การแปลง Qwen3 และการลงทะเบียนต่อจากนั้นในแล็บนี้ยังไม่ได้ทดสอบยืนยันตั้งแต่ต้นจนจบกับเครื่องมือปัจจุบัน หากทำงานไม่สำเร็จ ให้ใช้คู่มือการคอมไพล์ Foundry Local ฉบับปัจจุบันและสูตรการตั้งค่าที่รองรับ

---

## แบบฝึกหัดในแล็บ

### แบบฝึกหัดที่ 1: ติดตั้ง ONNX Runtime GenAI Model Builder

ติดตั้งแพ็กเกจ ONNX Runtime GenAI ซึ่งมีเครื่องมือ model builder รวมอยู่ด้วย:

```bash
pip install onnxruntime-genai
```

ตรวจสอบการติดตั้งโดยเช็กว่า model builder พร้อมใช้งาน:

```bash
python -m onnxruntime_genai.models.builder --help
```

คุณควรเห็นผลลัพธ์ความช่วยเหลือที่แสดงพารามิเตอร์ เช่น `-m` (ชื่อโมเดล), `-o` (พาธเอาต์พุต), `-p` (precision)และ `-e` (execution provider).

> **หมายเหตุ:** Model Builder ต้องใช้ PyTorch, Transformers, ONNX IR และแพ็กเกจอื่น ๆ โดย `onnxruntime-genai` แพ็กเกจเพียงอย่างเดียวอาจไม่ได้ติดตั้งการพึ่งพาของ builder เหล่านี้ หากคำสั่ง help แจ้งว่าขาดโมดูล ให้ติดตั้งการพึ่งพาที่จำเป็นจากแหล่งแพ็กเกจที่ได้รับอนุมัติ แล้วลองอีกครั้ง

ดาวน์โหลดโมเดลจากแหล่งที่คุณเชื่อถือเท่านั้น และตรวจสอบใบอนุญาต ตัวเลือก `hf_remote=true` ของ builder อนุญาตให้เรียกใช้โค้ดที่มาพร้อมโมเดล ให้ปิดตัวเลือกนี้ไว้ เว้นแต่คุณจะตรวจสอบและเชื่อถือโค้ดดังกล่าวแล้ว ดู [เอกสารของ builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### แบบฝึกหัดที่ 2: คอมไพล์ Qwen3-0.6B สำหรับ CPU

เรียกใช้คำสั่งต่อไปนี้เพื่อดาวน์โหลดโมเดล Qwen3-0.6B จาก Hugging Face และคอมไพล์สำหรับการอนุมานบน CPU ด้วยการทำควอนไทซ์ int4:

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

#### หน้าที่ของพารามิเตอร์แต่ละตัว

| พารามิเตอร์ | วัตถุประสงค์ | ค่าที่ใช้ |
|-----------|---------|------------|
| `-m` | ID โมเดล Hugging Face หรือพาธไดเรกทอรีในเครื่อง | `Qwen/Qwen3-0.6B` |
| `-o` | ไดเรกทอรีที่จะบันทึกโมเดล ONNX ที่คอมไพล์แล้ว | `models/qwen3` |
| `-p` | ความละเอียดของการทำควอนไทซ์ที่ใช้ระหว่างการคอมไพล์ | `int4` |
| `-e` | execution provider ของ ONNX Runtime (ฮาร์ดแวร์เป้าหมาย) | `cpu` |
| `--extra_options hf_token=false` | ข้ามการตรวจสอบสิทธิ์ Hugging Face (เหมาะสำหรับโมเดลสาธารณะ) | `hf_token=false` |

เวลาในการคอมไพล์และการใช้หน่วยความจำขึ้นอยู่กับฮาร์ดแวร์ โมเดล และเวอร์ชันของ builder

เมื่อคำสั่งทำงานเสร็จ คุณควรเห็นไดเรกทอรี `models/qwen3` ที่มีไฟล์โมเดลที่คอมไพล์แล้ว ตรวจสอบเอาต์พุต:

```bash
ls models/qwen3
```

ตรวจสอบว่ามี `genai_config.json`แอสเซ็ตโมเดล ONNX และการกำหนดค่า tokenizer ชื่อและไฟล์ประกอบอาจแตกต่างกันตามโมเดลและเวอร์ชันของ builder

---

### แบบฝึกหัดที่ 3: คอมไพล์สำหรับ GPU (ไม่บังคับ)

หากคุณมี NVIDIA GPU ที่รองรับ CUDA คุณสามารถคอมไพล์รุ่นที่ปรับให้เหมาะกับ GPU เพื่อเร่งการอนุมานได้:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **หมายเหตุ:** การคอมไพล์สำหรับ GPU ต้องใช้ `onnxruntime-gpu` และการติดตั้ง CUDA ที่ใช้งานได้ หากไม่มีสิ่งเหล่านี้ model builder จะแสดงข้อผิดพลาด คุณสามารถข้ามแบบฝึกหัดนี้และทำต่อด้วยรุ่น CPU ได้

#### ข้อมูลอ้างอิงการคอมไพล์เฉพาะฮาร์ดแวร์

| เป้าหมาย | Execution Provider (`-e`) | Precision ที่แนะนำ (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` หรือ `int4` |
| DirectML (GPU ของ Windows) | `dml` | `fp16` หรือ `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### ข้อแลกเปลี่ยนด้าน Precision

| Precision | ขนาด | ข้อควรพิจารณา |
|-----------|------|----------------|
| `fp32` | ใหญ่กว่า | ค่าพื้นฐาน; เปรียบเทียบบนฮาร์ดแวร์ของคุณ |
| `fp16` | เล็กกว่า fp32 | มักเหมาะกับฮาร์ดแวร์ GPU ที่รองรับ |
| `int8` | น้ำหนักมีขนาดเล็กลง | วัดคุณภาพและความเร็วสำหรับโมเดลของคุณ |
| `int4` | น้ำหนักมีขนาดเล็กลง | วัดคุณภาพและความเร็วสำหรับโมเดลของคุณ |

การทำควอนไทซ์อาจส่งผลต่อคุณภาพและประสิทธิภาพแตกต่างกันไปในแต่ละโมเดลและอุปกรณ์ ให้ทดสอบเปรียบเทียบตัวเลือกที่โมเดลและ execution provider ของคุณรองรับ

สำหรับการกำหนดค่า CUDA ที่รองรับ builder ยังมี `--extra_options use_cuda_bf16=true` สำหรับชนิดอินพุตและเอาต์พุต BF16 ด้วย โปรดดู [ข้อมูลอ้างอิงของ builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) เพื่อดูข้อจำกัดด้านโมเดลและเวอร์ชัน โดย BF16 ไม่ใช่สิ่งที่ใช้แทนค่า `-p` ข้างต้นได้ในทุกกรณี

---

### แบบฝึกหัดที่ 4: ตรวจสอบการกำหนดค่าโมเดล

ไดเรกทอรีที่คอมไพล์แล้วควรมี `genai_config.json` และไฟล์ tokenizer กับ chat template ของโมเดล ไฟล์และรูปแบบเทมเพลตที่แน่นอนขึ้นอยู่กับโมเดลและเครื่องมือแปลง โปรดดู [คู่มือการคอมไพล์ฉบับปัจจุบัน](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) หากเอาต์พุตแตกต่างออกไป

#### ขั้นตอนที่ 1: ตรวจสอบเอาต์พุตที่คอมไพล์แล้ว

แสดงรายการเนื้อหาในไดเรกทอรีโมเดลที่คอมไพล์แล้ว:

```bash
ls models/qwen3
```

ตรวจสอบแอสเซ็ต ONNX ที่สร้างขึ้น `genai_config.json`และไฟล์ tokenizer อาจไม่มีไฟล์ chat template แยกต่างหาก

#### ขั้นตอนที่ 2: สร้างข้อมูลเมตาเพื่อให้ค้นพบแคชของ SDK

คู่มือการคอมไพล์ฉบับปัจจุบันใช้ไฟล์ `inference_model.json` เพื่อกำหนดชื่อโมเดลที่คอมไพล์แล้วสำหรับการค้นพบแคชของ SDK สร้างสคริปต์ Python ชื่อ `generate_model_metadata.py` **ไว้ที่รากของ repository**:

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

เรียกใช้สคริปต์จากรากของ repository:

```bash
python generate_model_metadata.py
```

ค่า `Name` ใช้ระบุโมเดลที่คอมไพล์แล้วสำหรับตัวอย่างแคชของ SDK การลงทะเบียน CLI ในแบบฝึกหัดที่ 6 ก็ใช้ชื่อเฉพาะนี้เช่นกัน เพื่อไม่ให้สับสนกับโมเดล `qwen3-0.6b` ในแค็ตตาล็อก

#### ขั้นตอนที่ 3: ตรวจสอบการกำหนดค่า

เปิด `models/qwen3/inference_model.json` และยืนยันว่ามีฟิลด์ `Name` ไฟล์ tokenizer และ chat template ของโมเดลแยกจากข้อมูลเมตานี้

---

### แบบฝึกหัดที่ 5: ตรวจสอบโครงสร้างไดเรกทอรีโมเดล

model builder จะวางไฟล์ที่คอมไพล์แล้วทั้งหมดไว้ในไดเรกทอรีเอาต์พุตที่คุณระบุ ตรวจสอบว่าโครงสร้างสุดท้ายถูกต้อง:

```bash
ls models/qwen3
```

ไดเรกทอรีอาจมีไฟล์ลักษณะดังนี้ ชื่อและแอสเซ็ตประกอบขึ้นอยู่กับ builder และโมเดล:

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

CLI ต้องใช้ไดเรกทอรีที่เข้ากันได้ ซึ่งมี `genai_config.json` และแอสเซ็ตโมเดล

---

### แบบฝึกหัดที่ 6: ลงทะเบียนโมเดลด้วย CLI

ลงทะเบียนโฟลเดอร์ที่คอมไพล์แล้วโดยใช้ ID โมเดลที่แตกต่าง การลงทะเบียนจะอ้างอิงไฟล์ที่มีอยู่ ไม่ได้คัดลอกไฟล์ไปยังแคช:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

ตรวจสอบโมเดลที่ลงทะเบียนแล้ว:

```bash
foundry model info qwen3-workshop:1
```

คงไดเรกทอรีที่คอมไพล์แล้วไว้ในตำแหน่งเดิมขณะที่ยังใช้การลงทะเบียนอยู่ `foundry cache cd` เปลี่ยนไดเรกทอรีแคช แต่ไม่ได้ลงทะเบียนโมเดล

---

### แบบฝึกหัดที่ 7: เรียกใช้โมเดลแบบกำหนดเองด้วย CLI

เริ่มเซสชันแชทแบบโต้ตอบด้วย ID โมเดลที่คุณลงทะเบียนไว้:

```bash
foundry run qwen3-workshop:1 --verbose
```

ตัวเลือก `--verbose` จะแสดงข้อมูลการวินิจฉัยเพิ่มเติม ซึ่งมีประโยชน์เมื่อทดสอบโมเดลที่กำหนดเองเป็นครั้งแรก หากโหลดโมเดลสำเร็จ คุณจะเห็นพรอมต์แบบโต้ตอบ ลองส่งข้อความสักสองสามข้อความ:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

พิมพ์ `exit` หรือกด `Ctrl+C` เพื่อจบเซสชัน

> **การแก้ไขปัญหา:** หากโหลดโมเดลไม่สำเร็จ ให้ตรวจสอบรายการต่อไปนี้:
> - ไฟล์ `genai_config.json` สร้างโดยตัวสร้างโมเดล
> - โฟลเดอร์ที่คอมไพล์แล้วอยู่ที่พาธที่ส่งให้ `foundry model register`.
> - ไฟล์โมเดล ONNX อยู่ในไดเรกทอรีที่ถูกต้อง
> - คุณมี RAM ว่างเพียงพอสำหรับโมเดล รันไทม์ และตัวให้บริการการประมวลผลที่เลือก
> - หากโมเดลส่งแท็ก `<think>...</think>` ออกมา ให้ตรวจสอบเอกสารเฉพาะของโมเดลและเทมเพลตแชทเพื่อดูการตั้งค่าการคิดที่รองรับ

---

### แบบฝึกหัด 8: เรียกใช้โมเดลที่กำหนดเองผ่าน REST API

หากคุณออกจากเซสชันแบบโต้ตอบในแบบฝึกหัด 7 โมเดลอาจไม่ได้โหลดอยู่อีกต่อไป เริ่มบริการ Foundry Local และโหลดโมเดลก่อน:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

ตรวจสอบว่าบริการกำลังทำงานอยู่บนพอร์ตใด:

```bash
foundry server status
```

จากนั้นส่งคำขอ (แทนที่ `5273` ด้วยพอร์ตจริงของคุณ หากแตกต่างกัน):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **หมายเหตุสำหรับ Windows:** คำสั่ง `curl` ด้านบนใช้ไวยากรณ์ของ bash บน Windows ให้ใช้ PowerShell `Invoke-RestMethod` แทนตามด้านล่าง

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

### แบบฝึกหัด 9: ใช้โมเดลที่กำหนดเองกับ OpenAI SDK

คุณสามารถเชื่อมต่อกับโมเดลที่กำหนดเองได้โดยใช้โค้ด OpenAI SDK แบบเดียวกับที่ใช้กับโมเดลที่มีมาให้ (ดู [ส่วนที่ 3](part3-sdk-and-apis.md))ความแตกต่างเพียงอย่างเดียวคือชื่อโมเดล

ในแต่ละตัวอย่าง ให้แทนที่ `5273` ด้วยพอร์ตที่รายงานโดย `foundry server status` ในแบบฝึกหัด 8 ระหว่างส่งคำขอ ให้เปิดบริการไว้และโหลดโมเดลที่ลงทะเบียนแล้ว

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

> **ประเด็นสำคัญ:** โมเดลที่ลงทะเบียนและเข้ากันได้จะใช้ API ภายในเครื่องแบบเดียวกัน แต่ละโมเดลอาจรองรับฟีเจอร์และพารามิเตอร์คำขอที่แตกต่างกัน

---

### แบบฝึกหัด 10: ทดสอบโมเดลที่กำหนดเองด้วย Foundry Local SDK

การลงทะเบียนผ่าน CLI และแค็ตตาล็อกโมเดลที่จัดการโดย SDK เป็นคนละวิธีในการค้นหาโมเดลที่กำหนดเอง หากต้องการทดลองการอนุมานที่จัดการโดย SDK ให้ใช้ตัวอย่าง Python, JavaScript หรือ C# ใน [คู่มือการคอมไพล์ฉบับปัจจุบัน](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

ตั้งค่าไดเรกทอรีแคชโมเดลของ SDK ให้ชี้ไปยัง **ไดเรกทอรีแม่** ของไดเรกทอรีโมเดลที่คอมไพล์แล้ว เลือกโมเดล `qwen3-workshop:1` จากโมเดลในแคช และยกเลิกการโหลดหลังใช้งาน ตัวอย่างในคู่มือใช้ชื่อและพาธของโมเดลที่ต่างออกไป ดังนั้นให้ปรับทั้งสองอย่างสำหรับแบบฝึกหัดนี้ ยังไม่มีการตรวจสอบการค้นหาในแคชของ SDK และการแปลง Qwen3 ซ้ำตั้งแต่ต้นจนจบสำหรับเวิร์กช็อปนี้

---

## การเลือกโมเดลเพื่อคอมไพล์

ใช้ Qwen3-0.6B เป็นตัวอย่างอ้างอิงในแล็บนี้ เนื่องจากมีขนาดเล็ก คอมไพล์ได้รวดเร็ว และเปิดให้ใช้งานได้ฟรีภายใต้สัญญาอนุญาต Apache 2.0 อย่างไรก็ตาม คุณสามารถคอมไพล์โมเดลอื่น ๆ ได้อีกมากมาย ต่อไปนี้เป็นข้อเสนอแนะบางส่วน:

| โมเดล | ID บน Hugging Face | จำนวนพารามิเตอร์ | สัญญาอนุญาต | หมายเหตุ |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | ขนาดเล็กมาก คอมไพล์เร็ว เหมาะสำหรับการทดสอบ |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | คุณภาพดีกว่า แต่ยังคอมไพล์ได้เร็ว |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | คุณภาพสูง ต้องใช้ RAM มากขึ้น |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | ต้องยอมรับสัญญาอนุญาตบน Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | คุณภาพสูง ดาวน์โหลดไฟล์ใหญ่กว่าและใช้เวลาคอมไพล์นานกว่า |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | มีอยู่แล้วในแค็ตตาล็อก Foundry Local (มีประโยชน์สำหรับการเปรียบเทียบ) |

> **ข้อควรจำเกี่ยวกับสัญญาอนุญาต:** ตรวจสอบสัญญาอนุญาตของโมเดลบน Hugging Face ก่อนใช้งานเสมอ โมเดลบางตัว (เช่น Llama) กำหนดให้คุณยอมรับข้อตกลงสัญญาอนุญาตและยืนยันตัวตนกับ `huggingface-cli login` ก่อนดาวน์โหลด

---

## แนวคิด: ควรใช้โมเดลที่กำหนดเองเมื่อใด

| สถานการณ์ | เหตุใดจึงควรคอมไพล์โมเดลเอง |
|----------|----------------------|
| **โมเดลที่คุณต้องการไม่มีอยู่ในแค็ตตาล็อก** | แค็ตตาล็อก Foundry Local ผ่านการคัดสรรมาแล้ว หากไม่มีโมเดลที่คุณต้องการอยู่ในรายการ ให้คอมไพล์ด้วยตนเอง |
| **โมเดลที่ปรับแต่งเพิ่มเติม** | หากคุณปรับแต่งโมเดลด้วยข้อมูลเฉพาะโดเมน คุณต้องคอมไพล์น้ำหนักโมเดลด้วยตนเอง |
| **ข้อกำหนดด้านควอนไทซ์ที่เฉพาะเจาะจง** | คุณอาจต้องการกลยุทธ์ด้านความแม่นยำหรือควอนไทซ์ที่แตกต่างจากค่าเริ่มต้นในแค็ตตาล็อก |
| **โมเดลรุ่นใหม่** | เมื่อมีการเผยแพร่โมเดลใหม่บน Hugging Face โมเดลดังกล่าวอาจยังไม่มีอยู่ในแค็ตตาล็อก Foundry Local การคอมไพล์ด้วยตนเองทำให้คุณเข้าถึงโมเดลได้ทันที |
| **การวิจัยและการทดลอง** | ทดลองสถาปัตยกรรมโมเดล ขนาด หรือการกำหนดค่าต่าง ๆ ในเครื่อง ก่อนตัดสินใจเลือกใช้ในระบบจริง |

---

## สรุป

ในแล็บนี้ คุณได้เรียนรู้วิธี:

| ขั้นตอน | สิ่งที่คุณทำ |
|------|-------------|
| 1 | ติดตั้งตัวสร้างโมเดล ONNX Runtime GenAI |
| 2 | คอมไพล์ `Qwen/Qwen3-0.6B` จาก Hugging Face ให้เป็นโมเดล ONNX ที่ปรับให้เหมาะสม |
| 3 | สร้างข้อมูลเมตาของโมเดลเพื่อให้ค้นพบได้จากแคชของ SDK |
| 4 | ลงทะเบียนโมเดลที่คอมไพล์แล้วด้วย CLI |
| 5 | แชทแบบโต้ตอบกับโมเดลที่กำหนดเองผ่าน CLI |
| 6 | ส่งคำถามไปยังโมเดลผ่าน REST API ที่เข้ากันได้กับ OpenAI |
| 7 | เชื่อมต่อจาก Python, JavaScript และ C# โดยใช้ OpenAI SDK |
| 8 | สำรวจตัวอย่าง SDK ปัจจุบันสำหรับโมเดลที่กำหนดเอง |

โมเดลที่เข้ากันได้ต้องใช้สถาปัตยกรรมที่รองรับ แอสเซ็ต ONNX Runtime GenAI และการกำหนดค่าที่เหมาะสม API ที่เข้ากันได้กับ OpenAI ช่วยให้ไคลเอ็นต์ใช้โมเดลที่ลงทะเบียนไว้ผ่านบริการภายในเครื่องได้

---

## ประเด็นสำคัญที่ได้เรียนรู้

| แนวคิด | รายละเอียด |
|---------|--------|
| ตัวสร้างโมเดล ONNX Runtime GenAI | แปลงโมเดล Hugging Face เป็นรูปแบบ ONNX พร้อมควอนไทซ์ได้ด้วยคำสั่งเดียว |
| รูปแบบ ONNX | Foundry Local ต้องใช้โมเดล ONNX ที่มีการกำหนดค่า ONNX Runtime GenAI |
| เทมเพลตแชท | โทเค็นไนเซอร์และเทมเพลตของโมเดลจะกำหนดวิธีจัดรูปแบบพรอมต์ |
| เป้าหมายฮาร์ดแวร์ | คอมไพล์สำหรับ CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU)หรือ WebGPU ตามฮาร์ดแวร์ของคุณ |
| ควอนไทซ์ | ความแม่นยำที่ต่ำลง (int4) ช่วยลดขนาดและเพิ่มความเร็ว โดยแลกกับความแม่นยำบางส่วน ส่วน fp16 ยังคงคุณภาพสูงบน GPU |
| ความเข้ากันได้ของ API | โมเดลที่กำหนดเองใช้ API ที่เข้ากันได้กับ OpenAI แบบเดียวกับโมเดลที่มีมาให้ |
| Foundry Local SDK | กำหนดค่าแคชหรือแค็ตตาล็อกภายในเครื่องของ SDK เพื่อค้นหาโมเดลที่กำหนดเอง |

---

## อ่านเพิ่มเติม

| แหล่งข้อมูล | ลิงก์ |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| คู่มือโมเดลที่กำหนดเองของ Foundry Local | [คอมไพล์โมเดลสำหรับ Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| ตระกูลโมเดล Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| เอกสารประกอบ Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## ขั้นตอนถัดไป

เรียนต่อที่ [ส่วนที่ 11: การเรียกใช้เครื่องมือด้วยโมเดลภายในเครื่อง](part11-tool-calling.md) เพื่อเรียนรู้วิธีให้โมเดลภายในเครื่องเรียกใช้ฟังก์ชันภายนอก

[← ส่วนที่ 9: การถอดเสียงด้วย Whisper](part9-whisper-voice-transcription.md) | [ส่วนที่ 11: การเรียกใช้เครื่องมือ →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->