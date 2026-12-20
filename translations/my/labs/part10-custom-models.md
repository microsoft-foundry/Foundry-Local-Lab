![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# အပိုင်း ၁၀: Foundry Local ဖြင့် စိတ်ကြိုက် သို့မဟုတ် Hugging Face မော်ဒယ်များကို အသုံးပြုခြင်း

> **ရည်မှန်းချက်:** အသုံးပြုနိုင်သည့် Hugging Face မော်ဒယ်တစ်ခုကို ONNX ဖော်မတ်သို့ ကွန်ပိုင်လုပ်ခြင်း၊ Foundry Local တွင် မှတ်ပုံတင်ခြင်း၊ CLI နှင့် OpenAI နှင့် ကိုက်ညီသော API တို့ကို အသုံးပြုခြင်းတို့ကို လေ့လာပါ။

## ခြုံငုံသုံးသပ်ချက်

Foundry Local တွင် ကြိုတင်ကွန်ပိုင်လုပ်ထားသော မော်ဒယ်များ၏ ကတ်တလောက် ပါဝင်သော်လည်း ထိုစာရင်းတွင် ပါဝင်သော မော်ဒယ်များကိုသာ သုံးရမည်ဟု ကန့်သတ်ထားခြင်းမရှိပါ။ [Hugging Face](https://huggingface.co/) တွင် ရနိုင်သော သို့မဟုတ် PyTorch / Safetensors ဖော်မတ်ဖြင့် စက်တွင်းတွင် သိမ်းဆည်းထားသော ဘာသာစကားမော်ဒယ်အချို့ကို လိုက်ဖက်သော ONNX Runtime GenAI မော်ဒယ်အဖြစ် ပြောင်းလဲနိုင်သည်။ ပံ့ပိုးမှုသည် မော်ဒယ်၏ ဖွဲ့စည်းပုံ၊ ပြောင်းလဲရေးကိရိယာများနှင့် ပစ်မှတ်ဟာ့ဒ်ဝဲအပေါ် မူတည်သည်။

အောက်ပါလေ့ကျင့်ခန်းများတွင် **ONNX Runtime GenAI Model Builder**. ကို လေ့လာပါ။ Microsoft ကလည်း [မော်ဒယ်ကွန်ပိုင်လုပ်ရန် Olive ကို](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) မှတ်တမ်းတင်ထားပြီး လက်ရှိမော်ဒယ်အလိုက် ချက်နည်းများကို စစ်ဆေးရန် အကြံပြုထားသည်။ ထုတ်ဝေမှုအသစ်များအကြား ပြောင်းလဲရေးအမိန့်များနှင့် ပံ့ပိုးသည့် ဖွဲ့စည်းပုံများ ပြောင်းလဲနိုင်သည်။

ဤလက်တွေ့ခန်းတွင် **Qwen/Qwen3-0.6B** ကို Hugging Face မှ ဥပမာအဖြစ် အသုံးပြုထားသည်။ ဤဥပမာအတွက် မော်ဒယ်ကို ဒေါင်းလုဒ်လုပ်ရန် လိုအပ်ပြီး လက်ရှိ model-builder ထုတ်ဝေမှုတိုင်းနှင့် ပြန်လည်စမ်းသပ်အတည်ပြုထားခြင်း မရှိပါ။ ပြောင်းလဲမှု မအောင်မြင်ပါက ဆက်မလုပ်မီ လက်ရှိ [Foundry Local ကွန်ပိုင်လုပ်ခြင်း လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) နှင့် မော်ဒယ်၏ ချက်နည်းကို ကြည့်ရှုပါ။

---

## သင်ယူမှုရည်မှန်းချက်များ

ဤလက်တွေ့ခန်းပြီးဆုံးချိန်တွင် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်ပါမည်-

- စိတ်ကြိုက်မော်ဒယ်ကို ကွန်ပိုင်လုပ်ခြင်းသည် အဘယ်ကြောင့် အသုံးဝင်သည်၊ မည်သည့်အချိန်တွင် လိုအပ်နိုင်သည်ကို ရှင်းပြရန်
- ONNX Runtime GenAI model builder ကို ထည့်သွင်းရန်
- Hugging Face မော်ဒယ်ကို အမိန့်တစ်ခုတည်းဖြင့် အကောင်းဆုံးဖြစ်အောင် ပြုလုပ်ထားသော ONNX ဖော်မတ်သို့ ကွန်ပိုင်လုပ်ရန်
- ကွန်ပိုင်လုပ်ခြင်းဆိုင်ရာ အဓိက ပါရာမီတာများကို နားလည်ရန် (လုပ်ဆောင်မှု ပရိုဗိုက်ဒါ၊ တိကျမှု)
- SDK cache မှ ရှာဖွေတွေ့ရှိနိုင်ရန် မော်ဒယ်မက်တာဒေတာ ဖန်တီးရန်
- လိုက်ဖက်သော ကွန်ပိုင်လုပ်ပြီး မော်ဒယ်ကို Foundry Local CLI တွင် မှတ်ပုံတင်ရန်
- CLI၊ REST API နှင့် OpenAI SDK တို့ကို အသုံးပြုပြီး စိတ်ကြိုက်မော်ဒယ်ဖြင့် inference လုပ်ရန်

---

## လိုအပ်ချက်များ

| လိုအပ်ချက် | အသေးစိတ် |
|-------------|---------|
| **Foundry Local CLI** | ထည့်သွင်းပြီးဖြစ်ကာ သင့် `PATH` ([အပိုင်း ၁](part1-getting-started.md)) |
| **Python 3.11–3.14** | အလုပ်ရုံတွင် ပံ့ပိုးထားသော Python ဗားရှင်းအပိုင်းအခြားဖြစ်သည်။ builder တွင်လည်း ကိုယ်ပိုင်ဗားရှင်းလိုအပ်ချက်များ ရှိသည်။ |
| **pip** | Python ပက်ကေ့ဂျ် မန်နေဂျာ |
| **ဒစ်ခ်နေရာ** | မူရင်းနှင့် ကွန်ပိုင်လုပ်ထားသော မော်ဒယ်ဖိုင်များအတွက် အနည်းဆုံး 5 GB လွတ်နေရာ |
| **Hugging Face အကောင့်** | မော်ဒယ်အချို့ကို ဒေါင်းလုဒ်မလုပ်မီ လိုင်စင်ကို လက်ခံရန် လိုအပ်သည်။ Qwen3-0.6B သည် Apache 2.0 လိုင်စင်ကို အသုံးပြုပြီး အခမဲ့ ရယူနိုင်သည်။ |

---

## ပတ်ဝန်းကျင် ပြင်ဆင်သတ်မှတ်ခြင်း

မော်ဒယ်ကို ကွန်ပိုင်လုပ်ရန် Python ပက်ကေ့ဂျ်ကြီးများစွာ လိုအပ်သည် (PyTorch, ONNX Runtime GenAI, Transformers). ၎င်းတို့ကြောင့် သင့်စနစ်၏ Python သို့မဟုတ် အခြားပရောဂျက်များကို မထိခိုက်စေရန် သီးသန့် virtual environment တစ်ခု ဖန်တီးပါ။

```bash
# From the repository root
python -m venv .venv
```

ပတ်ဝန်းကျင်ကို အသက်သွင်းပါ-

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

မှီခိုမှု ဖြေရှင်းရာတွင် ပြဿနာမဖြစ်စေရန် pip ကို အဆင့်မြှင့်ပါ-

```bash
python -m pip install --upgrade pip
```

> **အကြံပြုချက်:** ယခင်လက်တွေ့ခန်းများမှ `.venv` ရှိပြီးသားဖြစ်ပါက ၎င်းကို ပြန်သုံးနိုင်သည်။ ဆက်မလုပ်မီ အသက်သွင်းထားကြောင်း သေချာစေပါ။

---

## အယူအဆ- ကွန်ပိုင်လုပ်ခြင်း လုပ်ငန်းစဉ်

Foundry Local သည် ONNX Runtime GenAI ဖွဲ့စည်းသတ်မှတ်မှုပါရှိသော ONNX ဖော်မတ်မော်ဒယ်များကို လိုအပ်သည်။ Hugging Face ရှိ open-source မော်ဒယ်အများစုကို PyTorch သို့မဟုတ် Safetensors weights အဖြစ် ဖြန့်ဝေထားသဖြင့် ပြောင်းလဲမှုအဆင့်တစ်ခု လိုအပ်သည်။

![စိတ်ကြိုက်မော်ဒယ် ကွန်ပိုင်လုပ်ခြင်း လုပ်ငန်းစဉ်](../../../images/custom-model-pipeline.svg)

### Model Builder က ဘာလုပ်ပေးသလဲ။

1. **ဒေါင်းလုဒ်လုပ်သည်** Hugging Face မှ မူရင်းမော်ဒယ်ကို (သို့မဟုတ် စက်တွင်းလမ်းကြောင်းမှ ဖတ်ယူသည်).
2. **ပြောင်းလဲသည်** PyTorch / Safetensors weights များကို ONNX ဖော်မတ်သို့ ပြောင်းလဲသည်။
3. **အရေအတွက်လျှော့ချသည်** မော်ဒယ်ကို ပိုနည်းသော တိကျမှုသို့ (ဥပမာ int4 သို့) ပြောင်း၍ မှတ်ဉာဏ်အသုံးပြုမှုကို လျှော့ချပြီး လုပ်ဆောင်နှုန်းကို မြှင့်တင်သည်။
4. **ထုတ်ပေးသည်** ONNX Runtime GenAI ဖွဲ့စည်းသတ်မှတ်မှု၊ (`genai_config.json`)chat template (`chat_template.jinja`)နှင့် tokenizer ဖိုင်အားလုံးကို ထုတ်ပေးသဖြင့် Foundry Local က မော်ဒယ်ကို ဖွင့်၍ ဝန်ဆောင်မှုပေးနိုင်သည်။

### ONNX Runtime GenAI Model Builder နှင့် Microsoft Olive

အစားထိုး မော်ဒယ်အကောင်းဆုံးပြုလုပ်ရေးကိရိယာအဖြစ် **Microsoft Olive** ကို ရည်ညွှန်းထားသည်ကို တွေ့နိုင်သည်။ ကိရိယာနှစ်မျိုးစလုံးသည် ONNX မော်ဒယ်များ ထုတ်ပေးနိုင်သော်လည်း ရည်ရွယ်ချက်နှင့် အားသာချက်၊ အားနည်းချက်များ ကွဲပြားသည်-

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **ပက်ကေ့ဂျ်** | `onnxruntime-genai` | `olive-ai` |
| **အဓိက ရည်ရွယ်ချက်** | ONNX Runtime GenAI inference အတွက် generative AI မော်ဒယ်များကို ပြောင်းလဲပြီး အရေအတွက်လျှော့ချရန် | နောက်ခံစနစ်နှင့် ဟာ့ဒ်ဝဲပစ်မှတ်များစွာကို ပံ့ပိုးသော အစအဆုံး မော်ဒယ်အကောင်းဆုံးပြုလုပ်ရေး ဖရိမ်ဝပ် |
| **အသုံးပြုရလွယ်ကူမှု** | အမိန့်တစ်ခုတည်း — ပြောင်းလဲခြင်းနှင့် အရေအတွက်လျှော့ချခြင်းကို တစ်ဆင့်တည်း လုပ်ဆောင်သည် | လုပ်ငန်းစဉ်အခြေပြု — YAML ဖြင့် စိတ်ကြိုက်သတ်မှတ်နိုင်သော အဆင့်များစွာပါ ပိုက်လိုင်းများ/JSON |
| **ထုတ်ပေးသည့် ဖော်မတ်** | ONNX Runtime GenAI ဖော်မတ် | လုပ်ငန်းစဉ်အပေါ်မူတည်၍ ယေဘုယျ ONNX၊ ONNX Runtime GenAI သို့မဟုတ် အခြားဖော်မတ်များ |
| **ဟာ့ဒ်ဝဲပစ်မှတ်များ** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN နှင့် အခြားအရာများ |
| **အရေအတွက်လျှော့ချမှု ရွေးချယ်စရာများ** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 နှင့် ဂရပ်အကောင်းဆုံးပြုလုပ်ခြင်း၊ အလွှာအလိုက် ချိန်ညှိခြင်း |
| **မော်ဒယ်အမျိုးအစား** | Generative AI မော်ဒယ်များ (LLM များ၊ SLM များ) | ONNX သို့ ပြောင်းလဲနိုင်သော မည်သည့်မော်ဒယ်မဆို (မြင်ကွင်း၊ NLP၊ အသံ၊ multimodal) |
| **အသင့်တော်ဆုံး အသုံးပြုမှု** | စက်တွင်း inference အတွက် မော်ဒယ်တစ်ခုကို လျင်မြန်စွာ ကွန်ပိုင်လုပ်ခြင်း | အသေးစိတ် အကောင်းဆုံးပြုလုပ်မှုကို ထိန်းချုပ်ရန် လိုအပ်သော ထုတ်လုပ်ရေး ပိုက်လိုင်းများ |
| **မှီခိုမှုများ၏ အရွယ်အစား** | အလယ်အလတ် (PyTorch, Transformers, ONNX Runtime) | ပိုကြီးသည် (Olive ဖရိမ်ဝပ်နှင့် လုပ်ငန်းစဉ်အလိုက် ရွေးချယ်နိုင်သော အပိုပစ္စည်းများ ပါဝင်သည်) |
| **Foundry Local နှင့် ပေါင်းစည်းမှု** | လိုက်ဖက်သော ပစ္စည်းများနှင့် မှတ်ပုံတင်ခြင်း လိုအပ်သည် | ရွေးချယ်ထားသော ချက်နည်းနှင့် ထုတ်ပေးသည့် ဖော်မတ်အပေါ် မူတည်သည် |

> **မှတ်ချက်:** Model Builder ၏ ထုတ်ပေးချက်နှင့် ဟာ့ဒ်ဝဲပံ့ပိုးမှုသည် ဗားရှင်းနှင့် မော်ဒယ်အပေါ် မူတည်၍ ကွဲပြားသည်။ လက်ရှိ [Foundry Local ကွန်ပိုင်လုပ်ခြင်း လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) တွင် Olive ကို အသုံးပြုထားသည်။ ၎င်းနှင့် [Olive စာရွက်စာတမ်းများ](https://microsoft.github.io/Olive/) ကို ကြည့်ရှုပြီး နောက်ဆုံးပေါ် ပြောင်းလဲရေးနည်းလမ်းကို စစ်ဆေးပါ။ ကွန်ပိုင်လုပ်ခြင်းလမ်းညွှန်မှ ချိတ်ဆက်ထားသော ချက်နည်းသိုလှောင်ရာကို စစ်ဆေးချိန်တွင် ရယူ၍မရပါ။

> **မှတ်ချက်:** ဤလက်တွေ့ခန်းရှိ Qwen3 ပြောင်းလဲခြင်းနှင့် နောက်ဆက်တွဲ မှတ်ပုံတင်ခြင်းကို လက်ရှိကိရိယာများဖြင့် အစအဆုံး ပြန်လည်စမ်းသပ်အတည်ပြုထားခြင်း မရှိပါ။ မအောင်မြင်ပါက လက်ရှိ Foundry Local ကွန်ပိုင်လုပ်ခြင်း လမ်းညွှန်နှင့် ၎င်းတွင် ပံ့ပိုးထားသော ချက်နည်းကို အသုံးပြုပါ။

---

## လက်တွေ့ခန်း လေ့ကျင့်ခန်းများ

### လေ့ကျင့်ခန်း ၁: ONNX Runtime GenAI Model Builder ကို ထည့်သွင်းခြင်း

model builder ကိရိယာပါဝင်သော ONNX Runtime GenAI ပက်ကေ့ဂျ်ကို ထည့်သွင်းပါ-

```bash
pip install onnxruntime-genai
```

model builder ရရှိနိုင်ကြောင်း စစ်ဆေးရန် ထည့်သွင်းမှုကို အတည်ပြုပါ-

```bash
python -m onnxruntime_genai.models.builder --help
```

အောက်ပါကဲ့သို့ ပါရာမီတာများကို ဖော်ပြထားသော အကူအညီစာသားကို မြင်ရပါမည် `-m` (မော်ဒယ်အမည်), `-o` (အထွက်လမ်းကြောင်း), `-p` (တိကျမှု)နှင့် `-e` (လုပ်ဆောင်မှု ပရိုဗိုက်ဒါ).

> **မှတ်ချက်:** Model Builder သည် PyTorch, Transformers, ONNX IR နှင့် အခြားပက်ကေ့ဂျ်များအပေါ် မှီခိုသည်။ `onnxruntime-genai` ပက်ကေ့ဂျ်တစ်ခုတည်းဖြင့် builder ၏ မှီခိုမှုများကို ထည့်သွင်းပေးမည် မဟုတ်နိုင်ပါ။ အကူအညီအမိန့်က မရှိသော မော်ဂျူးတစ်ခုအကြောင်း ဖော်ပြပါက သင့်ခွင့်ပြုထားသော ပက်ကေ့ဂျ်ရင်းမြစ်မှ လိုအပ်သော မှီခိုမှုများကို ထည့်သွင်းပြီး ထပ်မံကြိုးစားပါ။

ယုံကြည်စိတ်ချရသော ရင်းမြစ်များမှသာ မော်ဒယ်များကို ဒေါင်းလုဒ်လုပ်ပြီး ၎င်းတို့၏ လိုင်စင်များကို စစ်ဆေးပါ။ builder ၏ `hf_remote=true` ရွေးချယ်မှုသည် မော်ဒယ်က ပေးထားသော ကုဒ်ကို လုပ်ဆောင်ခွင့်ပြုသည်။ ထိုကုဒ်ကို စစ်ဆေးပြီး ယုံကြည်စိတ်ချကြောင်း မသေချာလျှင် ၎င်းကို ပိတ်ထားပါ။ [builder စာရွက်စာတမ်းများ](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### လေ့ကျင့်ခန်း ၂: CPU အတွက် Qwen3-0.6B ကို ကွန်ပိုင်လုပ်ခြင်း

Hugging Face မှ Qwen3-0.6B မော်ဒယ်ကို ဒေါင်းလုဒ်လုပ်ပြီး int4 အရေအတွက်လျှော့ချမှုဖြင့် CPU inference အတွက် ကွန်ပိုင်လုပ်ရန် အောက်ပါအမိန့်ကို လုပ်ဆောင်ပါ-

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

#### ပါရာမီတာတစ်ခုစီ၏ လုပ်ဆောင်ချက်

| ပါရာမီတာ | ရည်ရွယ်ချက် | အသုံးပြုထားသော တန်ဖိုး |
|-----------|---------|------------|
| `-m` | Hugging Face မော်ဒယ် ID သို့မဟုတ် စက်တွင်း ဒါရိုက်ထရီလမ်းကြောင်း | `Qwen/Qwen3-0.6B` |
| `-o` | ကွန်ပိုင်လုပ်ထားသော ONNX မော်ဒယ်ကို သိမ်းဆည်းမည့် ဒါရိုက်ထရီ | `models/qwen3` |
| `-p` | ကွန်ပိုင်လုပ်စဉ် အသုံးပြုသော အရေအတွက်လျှော့ချမှု တိကျမှု | `int4` |
| `-e` | ONNX Runtime လုပ်ဆောင်မှု ပရိုဗိုက်ဒါ (ပစ်မှတ်ဟာ့ဒ်ဝဲ) | `cpu` |
| `--extra_options hf_token=false` | Hugging Face အထောက်အထားစိစစ်မှုကို ကျော်သွားသည် (အများပြည်သူသုံး မော်ဒယ်များအတွက် အဆင်ပြေသည်) | `hf_token=false` |

ကွန်ပိုင်လုပ်ချိန်နှင့် မှတ်ဉာဏ်အသုံးပြုမှုသည် ဟာ့ဒ်ဝဲ၊ မော်ဒယ်နှင့် builder ဗားရှင်းအပေါ် မူတည်သည်။

အမိန့်ပြီးဆုံးသောအခါ `models/qwen3` ကွန်ပိုင်လုပ်ထားသော မော်ဒယ်ဖိုင်များပါရှိသည့် ဒါရိုက်ထရီတစ်ခုကို တွေ့ရပါမည်။ အထွက်ကို စစ်ဆေးပါ-

```bash
ls models/qwen3
```

အောက်ပါတို့ကို ရှာပါ `genai_config.json`၊ ONNX မော်ဒယ်ပစ္စည်းများနှင့် tokenizer ဖွဲ့စည်းသတ်မှတ်မှုတို့ကို စစ်ဆေးပါ။ အမည်များနှင့် အထောက်အကူဖိုင်များသည် မော်ဒယ်နှင့် builder ဗားရှင်းအလိုက် ကွဲပြားနိုင်သည်။

---

### လေ့ကျင့်ခန်း ၃: GPU အတွက် ကွန်ပိုင်လုပ်ခြင်း (ရွေးချယ်နိုင်သည်)

CUDA ပံ့ပိုးမှုရှိသော NVIDIA GPU ရှိပါက ပိုမိုမြန်ဆန်သော inference အတွက် GPU အကောင်းဆုံးပြုလုပ်ထားသော မူကွဲတစ်ခုကို ကွန်ပိုင်လုပ်နိုင်သည်-

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **မှတ်ချက်:** GPU ကွန်ပိုင်လုပ်ခြင်းအတွက် `onnxruntime-gpu` နှင့် အလုပ်လုပ်နေသော CUDA ထည့်သွင်းမှု လိုအပ်သည်။ ၎င်းတို့ မရှိပါက model builder က အမှားတစ်ခုကို ပြသမည်။ ဤလေ့ကျင့်ခန်းကို ကျော်ပြီး CPU မူကွဲဖြင့် ဆက်လုပ်နိုင်သည်။

#### ဟာ့ဒ်ဝဲအလိုက် ကွန်ပိုင်လုပ်ခြင်း ကိုးကားချက်

| ပစ်မှတ် | လုပ်ဆောင်မှု ပရိုဗိုက်ဒါ (`-e`) | အကြံပြုထားသော တိကျမှု (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` သို့မဟုတ် `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` သို့မဟုတ် `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### တိကျမှုအဆင့်များ၏ အပေးအယူများ

| တိကျမှု | အရွယ်အစား | ထည့်သွင်းစဉ်းစားရန် |
|-----------|------|----------------|
| `fp32` | ပိုကြီးသည် | အခြေခံတန်ဖိုး၊ သင့်ဟာ့ဒ်ဝဲတွင် နှိုင်းယှဉ်ပါ |
| `fp16` | fp32 ထက် ပိုသေးသည် | ပံ့ပိုးသော GPU ဟာ့ဒ်ဝဲအတွက် မကြာခဏ သင့်တော်သည် |
| `int8` | weights ပိုသေးသည် | သင့်မော်ဒယ်အတွက် အရည်အသွေးနှင့် အမြန်နှုန်းကို တိုင်းတာပါ |
| `int4` | weights ပိုသေးသည် | သင့်မော်ဒယ်အတွက် အရည်အသွေးနှင့် အမြန်နှုန်းကို တိုင်းတာပါ |

အရေအတွက်လျှော့ချခြင်းသည် မော်ဒယ်များနှင့် စက်ပစ္စည်းများအလိုက် အရည်အသွေးနှင့် စွမ်းဆောင်ရည်အပေါ် မတူညီစွာ သက်ရောက်နိုင်သည်။ သင့်မော်ဒယ်နှင့် လုပ်ဆောင်မှု ပရိုဗိုက်ဒါက ပံ့ပိုးသော ရွေးချယ်မှုများကို စမ်းသပ်တိုင်းတာပါ။

ပံ့ပိုးထားသော CUDA ဖွဲ့စည်းသတ်မှတ်မှုများအတွက် builder တွင် `--extra_options use_cuda_bf16=true` BF16 အဝင်နှင့် အထွက်အမျိုးအစားများကို အသုံးပြုနိုင်သည်။ [builder ကိုးကားချက်](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) တွင် မော်ဒယ်နှင့် ဗားရှင်းဆိုင်ရာ ကန့်သတ်ချက်များကို စစ်ဆေးပါ။ BF16 သည် အထက်ပါ `-p` တန်ဖိုးများကို အမြဲတမ်း အစားထိုးနိုင်သော ရွေးချယ်စရာ မဟုတ်ပါ။

---

### လေ့ကျင့်ခန်း ၄: မော်ဒယ်ဖွဲ့စည်းသတ်မှတ်မှုကို စစ်ဆေးခြင်း

ကွန်ပိုင်လုပ်ထားသော ဒါရိုက်ထရီတွင် `genai_config.json` နှင့် မော်ဒယ်၏ tokenizer၊ chat-template ဖိုင်များ ပါဝင်သင့်သည်။ ဖိုင်အတိအကျနှင့် template ဖော်မတ်သည် မော်ဒယ်နှင့် ပြောင်းလဲရေးကိရိယာအပေါ် မူတည်သည်။ အထွက်ကွဲပြားနေပါက [လက်ရှိ ကွန်ပိုင်လုပ်ခြင်း လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ကို ကြည့်ရှုပါ။

#### အဆင့် ၁: ကွန်ပိုင်လုပ်ထားသော အထွက်ကို စစ်ဆေးခြင်း

ကွန်ပိုင်လုပ်ထားသော မော်ဒယ် ဒါရိုက်ထရီ၏ အကြောင်းအရာများကို စာရင်းပြုစုပါ-

```bash
ls models/qwen3
```

ထုတ်ပေးထားသော ONNX ပစ္စည်းများ၊ `genai_config.json`နှင့် tokenizer ဖိုင်များကို စစ်ဆေးပါ။ သီးခြား chat-template ဖိုင်တစ်ခု ပါဝင်ချင်မှ ပါဝင်မည်။

#### အဆင့် ၂: SDK cache ရှာဖွေတွေ့ရှိမှုအတွက် မက်တာဒေတာ ဖန်တီးခြင်း

လက်ရှိ ကွန်ပိုင်လုပ်ခြင်း လမ်းညွှန်တွင် ကွန်ပိုင်လုပ်ထားသော မော်ဒယ်ကို SDK cache ရှာဖွေတွေ့ရှိမှုအတွက် အမည်ပေးရန် `inference_model.json` ဖိုင်တစ်ခုကို အသုံးပြုထားသည်။ repository ၏ အမြစ်တွင် အမည်ပေးထားသော Python script တစ်ခု ဖန်တီးပါ `generate_model_metadata.py` **repository ၏ အမြစ်တွင်**:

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

repository ၏ အမြစ်မှ script ကို လုပ်ဆောင်ပါ-

```bash
python generate_model_metadata.py
```

သည် `Name` SDK cache ဥပမာအတွက် ကွန်ပိုင်လုပ်ထားသော မော်ဒယ်ကို ခွဲခြားသတ်မှတ်ပေးသည်။ Exercise 6 ရှိ CLI မှတ်ပုံတင်ခြင်းတွင်လည်း ကတ်တလောက်ရှိ `qwen3-0.6b` မော်ဒယ်နှင့် မရောထွေးစေရန် ဤထူးခြားသောအမည်ကို အသုံးပြုထားသည်။

#### အဆင့် ၃: ဖွဲ့စည်းသတ်မှတ်မှုကို အတည်ပြုခြင်း

ကို ဖွင့်ပြီး `models/qwen3/inference_model.json` အကွက် ပါဝင်ကြောင်း အတည်ပြုပါ။ မော်ဒယ်၏ tokenizer နှင့် chat-template ဖိုင်များသည် ဤမက်တာဒေတာနှင့် သီးခြားစီ ဖြစ်သည်။ `Name` အကွက်

---

### လေ့ကျင့်ခန်း ၅: မော်ဒယ် ဒါရိုက်ထရီ ဖွဲ့စည်းပုံကို အတည်ပြုခြင်း

model builder သည် ကွန်ပိုင်လုပ်ထားသော ဖိုင်အားလုံးကို သင်သတ်မှတ်ထားသော အထွက်ဒါရိုက်ထရီထဲသို့ တိုက်ရိုက် ထည့်ပေးသည်။ နောက်ဆုံးဖွဲ့စည်းပုံ မှန်ကန်ကြောင်း စစ်ဆေးပါ-

```bash
ls models/qwen3
```

ဒါရိုက်ထရီတွင် အောက်ပါကဲ့သို့ ဖိုင်များ ပါဝင်နိုင်သည်။ အမည်များနှင့် အထောက်အကူပစ္စည်းများသည် builder နှင့် မော်ဒယ်အပေါ် မူတည်သည်-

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

CLI အတွက် `genai_config.json` နှင့် ၎င်း၏ မော်ဒယ်ပစ္စည်းများပါဝင်သည့် လိုက်ဖက်သော ဒါရိုက်ထရီတစ်ခု လိုအပ်သည်။

---

### လေ့ကျင့်ခန်း ၆: မော်ဒယ်ကို CLI တွင် မှတ်ပုံတင်ခြင်း

သီးခြားမော်ဒယ် ID တစ်ခုကို အသုံးပြုပြီး ကွန်ပိုင်လုပ်ထားသော ဖိုလ်ဒါကို မှတ်ပုံတင်ပါ။ မှတ်ပုံတင်ခြင်းသည် ရှိပြီးသားဖိုင်များကို ညွှန်းဆိုခြင်းသာဖြစ်ပြီး ၎င်းတို့ကို cache ထဲသို့ ကူးယူမည် မဟုတ်ပါ-

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

မှတ်ပုံတင်ထားသော မော်ဒယ်ကို စစ်ဆေးပါ-

```bash
foundry model info qwen3-workshop:1
```

မှတ်ပုံတင်မှုကို အသုံးပြုနေစဉ် ကွန်ပိုင်လုပ်ထားသော ဒါရိုက်ထရီကို နေရာတွင် ဆက်ထားပါ။ `foundry cache cd` သည် cache ဒါရိုက်ထရီကို ပြောင်းလဲပေးခြင်းသာဖြစ်ပြီး မော်ဒယ်ကို မှတ်ပုံတင်ပေးခြင်း မဟုတ်ပါ။

---

### လေ့ကျင့်ခန်း ၇: CLI ဖြင့် စိတ်ကြိုက်မော်ဒယ်ကို အသုံးပြုခြင်း

သင်မှတ်ပုံတင်ထားသော model ID ဖြင့် အပြန်အလှန် စကားပြော session တစ်ခုကို စတင်ပါ။

```bash
foundry run qwen3-workshop:1 --verbose
```

ဤ `--verbose` flag သည် နောက်ထပ် ပြဿနာရှာဖွေရေး အချက်အလက်များကို ပြသပေးပြီး custom model တစ်ခုကို ပထမဆုံး စမ်းသပ်ရာတွင် အသုံးဝင်သည်။ Model ကို အောင်မြင်စွာ load လုပ်နိုင်ပါက အပြန်အလှန် အသုံးပြုနိုင်သော prompt တစ်ခုကို တွေ့ရမည်။ စာတိုအနည်းငယ် ပို့ကြည့်ပါ။

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Session ကို အဆုံးသတ်ရန် `exit` ဟု ရိုက်ထည့်ပါ သို့မဟုတ် `Ctrl+C` ကို နှိပ်ပါ။

> **ပြဿနာဖြေရှင်းခြင်း:** Model ကို load မလုပ်နိုင်ပါက အောက်ပါတို့ကို စစ်ဆေးပါ။
> - `genai_config.json` ဖိုင်ကို model builder က ထုတ်ပေးထားကြောင်း။
> - compile လုပ်ထားသော ဖိုလ်ဒါသည် ယခုသို့ ပေးပို့ခဲ့သည့် လမ်းကြောင်းတွင် ရှိနေဆဲဖြစ်ကြောင်း - `foundry model register`.
> - ONNX model ဖိုင်များသည် မှန်ကန်သော directory တွင် ရှိကြောင်း။
> - Model၊ runtime နှင့် ရွေးချယ်ထားသော execution provider အတွက် လုံလောက်သော RAM ရှိကြောင်း။
> - Model က `<think>...</think>` tag များ ထုတ်ပေးပါက ပံ့ပိုးထားသော thinking setting များအတွက် ၎င်း၏ model သီးသန့် documentation နှင့် chat template ကို စစ်ဆေးပါ။

---

### လေ့ကျင့်ခန်း 8: REST API မှတစ်ဆင့် Custom Model ကို မေးမြန်းခြင်း

လေ့ကျင့်ခန်း 7 ရှိ အပြန်အလှန် session မှ ထွက်ခဲ့ပါက model သည် load လုပ်ထားခြင်း မရှိတော့နိုင်ပါ။ Foundry Local service ကို စတင်ပြီး model ကို ဦးစွာ load လုပ်ပါ။

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Service သည် မည်သည့် port တွင် အလုပ်လုပ်နေသည်ကို စစ်ဆေးပါ။

```bash
foundry server status
```

ထို့နောက် request တစ်ခု ပို့ပါ (ကွဲပြားနေပါက `5273` ကို သင်၏ အမှန်တကယ် port ဖြင့် အစားထိုးပါ):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows အတွက် မှတ်ချက်:** အထက်ပါ `curl` command သည် bash syntax ကို အသုံးပြုသည်။ Windows တွင် ၎င်းအစား အောက်ပါ PowerShell `Invoke-RestMethod` cmdlet ကို အသုံးပြုပါ။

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

### လေ့ကျင့်ခန်း 9: OpenAI SDK ဖြင့် Custom Model ကို အသုံးပြုခြင်း

Built-in model များအတွက် အသုံးပြုခဲ့သည့် OpenAI SDK code အတိုင်းပင် သင်၏ custom model သို့ ချိတ်ဆက်နိုင်သည် (ဤနေရာကို ကြည့်ပါ - [အပိုင်း 3](part3-sdk-and-apis.md))။ ကွာခြားချက်မှာ model အမည်သာ ဖြစ်သည်။

ဥပမာတစ်ခုစီတွင် `5273` ကို လေ့ကျင့်ခန်း 8 ၌ `foundry server status` က ပြသသည့် port ဖြင့် အစားထိုးပါ။ Request ပို့နေစဉ် service ကို ဆက်လက်ဖွင့်ထားပြီး မှတ်ပုံတင်ထားသော model ကို load လုပ်ထားပါ။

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

> **အဓိကအချက်:** လိုက်ဖက်ညီသော မှတ်ပုံတင်ထားသည့် model များသည် တူညီသော local API ကို အသုံးပြုသည်။ Model တစ်ခုချင်းစီက ပံ့ပိုးသည့် လုပ်ဆောင်ချက်များနှင့် request parameter များ ကွဲပြားနိုင်သည်။

---

### လေ့ကျင့်ခန်း 10: Foundry Local SDK ဖြင့် Custom Model ကို စမ်းသပ်ခြင်း

CLI မှတစ်ဆင့် မှတ်ပုံတင်ခြင်းနှင့် SDK က စီမံသည့် model catalogue တို့သည် custom model ကို ရှာဖွေရန် သီးခြားနည်းလမ်းများ ဖြစ်သည်။ SDK က စီမံသည့် inference ကို လေ့လာရန် Python၊ JavaScript သို့မဟုတ် C# ဥပမာများကို အောက်ပါနေရာတွင် အသုံးပြုပါ - [လက်ရှိ compilation လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

SDK ၏ model-cache directory ကို သင် compile လုပ်ထားသော model directory ၏ **မိခင် directory** အဖြစ် သတ်မှတ်ပြီး cache ထဲရှိ model များမှ `qwen3-workshop:1` ကို ရွေးကာ အသုံးပြုပြီးနောက် unload လုပ်ပါ။ လမ်းညွှန်ရှိ ဥပမာများသည် အခြား model အမည်နှင့် လမ်းကြောင်းကို အသုံးပြုထားသောကြောင့် နှစ်ခုစလုံးကို ဤလေ့ကျင့်ခန်းနှင့် ကိုက်ညီအောင် ပြင်ဆင်ပါ။ SDK cache မှ ရှာဖွေခြင်းနှင့် Qwen3 conversion ကို ဤ workshop အတွက် အစမှအဆုံး ပြန်လည်စစ်ဆေး အတည်ပြုထားခြင်း မရှိသေးပါ။

---

## Compile လုပ်ရန် Model ရွေးချယ်ခြင်း

Qwen3-0.6B သည် သေးငယ်ပြီး compile လုပ်ရန် မြန်ဆန်သည့်အပြင် Apache 2.0 လိုင်စင်ဖြင့် အခမဲ့ ရရှိနိုင်သောကြောင့် ဤလက်တွေ့လေ့ကျင့်ခန်းတွင် ကိုးကားဥပမာအဖြစ် အသုံးပြုထားသည်။ သို့သော် အခြား model များစွာကိုလည်း compile လုပ်နိုင်သည်။ အကြံပြုချက်အချို့မှာ -

| Model | Hugging Face ID | Parameter အရေအတွက် | လိုင်စင် | မှတ်ချက်များ |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | အလွန်သေးငယ်ပြီး compile လုပ်ရန် မြန်ဆန်ကာ စမ်းသပ်ရန် သင့်တော်သည် |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | အရည်အသွေး ပိုကောင်းပြီး compile လုပ်ရန်လည်း မြန်ဆန်ဆဲဖြစ်သည် |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | အရည်အသွေး ကောင်းမွန်သော်လည်း RAM ပိုလိုအပ်သည် |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Hugging Face တွင် လိုင်စင်ကို လက်ခံရန် လိုအပ်သည် |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | အရည်အသွေးမြင့်သော်လည်း ဒေါင်းလုဒ် ပိုကြီးပြီး compile လုပ်ချိန် ပိုကြာသည် |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Foundry Local catalogue တွင် ရှိပြီးသားဖြစ်သည် (နှိုင်းယှဉ်ရန် အသုံးဝင်သည်) |

> **လိုင်စင် သတိပေးချက်:** အသုံးမပြုမီ Hugging Face တွင် model ၏ လိုင်စင်ကို အမြဲစစ်ဆေးပါ။ အချို့ model များသည် (ဥပမာ Llama) ဒေါင်းလုဒ်မလုပ်မီ လိုင်စင်သဘောတူညီချက်ကို လက်ခံပြီး `huggingface-cli login` ဖြင့် အထောက်အထားစစ်ဆေးရန် လိုအပ်သည်။

---

## သဘောတရားများ: Custom Model များကို မည်သည့်အချိန်တွင် အသုံးပြုမည်နည်း

| အခြေအနေ | အဘယ်ကြောင့် ကိုယ်တိုင် Compile လုပ်သင့်သနည်း |
|----------|----------------------|
| **သင်လိုအပ်သော model သည် catalogue တွင် မရှိပါ** | Foundry Local catalogue ကို ရွေးချယ်စုစည်းထားသည်။ သင်လိုချင်သော model စာရင်းတွင် မပါပါက ကိုယ်တိုင် compile လုပ်ပါ။ |
| **Fine-tune လုပ်ထားသော model များ** | နယ်ပယ်သီးသန့် ဒေတာဖြင့် model တစ်ခုကို fine-tune လုပ်ထားပါက သင်၏ weights ကို ကိုယ်တိုင် compile လုပ်ရန် လိုအပ်သည်။ |
| **သီးခြား quantisation လိုအပ်ချက်များ** | Catalogue ၏ မူလသတ်မှတ်ချက်နှင့် ကွဲပြားသော precision သို့မဟုတ် quantisation နည်းဗျူဟာကို သင်လိုချင်နိုင်သည်။ |
| **အသစ်ထွက်ရှိလာသော model များ** | Hugging Face တွင် model အသစ်တစ်ခု ထွက်ရှိလာသောအခါ Foundry Local catalogue တွင် မပါသေးနိုင်ပါ။ ကိုယ်တိုင် compile လုပ်ခြင်းဖြင့် ချက်ချင်း အသုံးပြုနိုင်သည်။ |
| **သုတေသနနှင့် စမ်းသပ်မှု** | Production အတွက် ရွေးချယ်မှုတစ်ခု မဆုံးဖြတ်မီ မတူညီသော model architecture၊ အရွယ်အစား သို့မဟုတ် configuration များကို စက်တွင်း၌ စမ်းသပ်ခြင်း။ |

---

## အကျဉ်းချုပ်

ဤလက်တွေ့လေ့ကျင့်ခန်းတွင် အောက်ပါတို့ကို လေ့လာခဲ့သည် -

| အဆင့် | လုပ်ဆောင်ခဲ့သည့်အရာ |
|------|-------------|
| 1 | ONNX Runtime GenAI model builder ကို ထည့်သွင်းခဲ့သည် |
| 2 | Hugging Face မှ `Qwen/Qwen3-0.6B` ကို အကောင်းဆုံးပြင်ဆင်ထားသော ONNX model အဖြစ် compile လုပ်ခဲ့သည် |
| 3 | SDK cache မှ ရှာဖွေနိုင်ရန် model metadata ကို ဖန်တီးခဲ့သည် |
| 4 | Compile လုပ်ထားသော model ကို CLI ဖြင့် မှတ်ပုံတင်ခဲ့သည် |
| 5 | CLI မှတစ်ဆင့် custom model နှင့် အပြန်အလှန် စကားပြောခဲ့သည် |
| 6 | OpenAI-compatible REST API မှတစ်ဆင့် model ကို မေးမြန်းခဲ့သည် |
| 7 | Python၊ JavaScript နှင့် C# တို့မှ OpenAI SDK ကို အသုံးပြု၍ ချိတ်ဆက်ခဲ့သည် |
| 8 | Custom model များအတွက် လက်ရှိ SDK ဥပမာများကို လေ့လာခဲ့သည် |

လိုက်ဖက်ညီသော model များအတွက် ပံ့ပိုးထားသည့် architecture၊ ONNX Runtime GenAI asset များနှင့် သင့်လျော်သော configuration လိုအပ်သည်။ OpenAI-compatible API သည် client များအား local service မှတစ်ဆင့် မှတ်ပုံတင်ထားသော model ကို အသုံးပြုနိုင်စေသည်။

---

## အဓိက မှတ်သားရန်အချက်များ

| သဘောတရား | အသေးစိတ် |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Hugging Face model များကို command တစ်ခုတည်းဖြင့် quantisation ပြုလုပ်ကာ ONNX format သို့ ပြောင်းလဲပေးသည် |
| ONNX format | Foundry Local သည် ONNX Runtime GenAI configuration ပါသော ONNX model များကို လိုအပ်သည် |
| Chat template များ | Model ၏ tokenizer နှင့် template တို့က prompt များကို မည်သို့ format ချရမည်ကို ဖော်ပြသည် |
| ရည်ရွယ်ထားသော hardware များ | သင့် hardware ပေါ်မူတည်၍ CPU၊ NVIDIA GPU (CUDA)၊ DirectML (Windows GPU)သို့မဟုတ် WebGPU အတွက် compile လုပ်ပါ |
| Quantisation | ပိုနိမ့်သော precision (int4) သည် တိကျမှုအချို့ လျော့နည်းသော်လည်း အရွယ်အစားကို လျှော့ချပြီး အမြန်နှုန်းကို မြှင့်တင်ပေးသည်။ fp16 သည် GPU များတွင် အရည်အသွေးမြင့်မားမှုကို ထိန်းသိမ်းပေးသည် |
| API လိုက်ဖက်ညီမှု | Custom model များသည် built-in model များနှင့် တူညီသော OpenAI-compatible API ကို အသုံးပြုသည် |
| Foundry Local SDK | Custom model တစ်ခုကို ရှာဖွေနိုင်ရန် SDK ၏ cache သို့မဟုတ် local catalogue ကို configure လုပ်ပါ |

---

## ဆက်လက်ဖတ်ရှုရန်

| အရင်းအမြစ် | လင့်ခ် |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local custom model လမ်းညွှန် | [Foundry Local အတွက် model များကို compile လုပ်ခြင်း](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 model မိသားစု | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive documentation | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## နောက်အဆင့်များ

သင်၏ local model များက ပြင်ပ function များကို ခေါ်ယူနိုင်အောင် မည်သို့လုပ်ဆောင်ရမည်ကို လေ့လာရန် [အပိုင်း 11: Local Model များဖြင့် Tool Calling](part11-tool-calling.md) သို့ ဆက်သွားပါ။

[← အပိုင်း 9: Whisper ဖြင့် အသံမှ စာသားပြောင်းခြင်း](part9-whisper-voice-transcription.md) | [အပိုင်း 11: Tool Calling →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->