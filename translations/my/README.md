<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local Workshop - စက်ပေါ်တွင် AI အက်ပ်များ တည်ဆောက်ခြင်း

ကိုယ်ပိုင်ကွန်ပျူတာပေါ်တွင် ဘာသာစကားမော်ဒယ်များကို အသုံးပြုပြီး ဉာဏ်ရည်မြင့်အက်ပ်များ တည်ဆောက်ရန် လက်တွေ့လုပ်ဆောင်ရသော workshop [Foundry Local](https://foundrylocal.ai) နှင့် [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local ဆိုတာဘာလဲ?** Foundry Local သည် သင့်စက်ပစ္စည်းပေါ်တွင်သာ ဘာသာစကားမော်ဒယ်များကို ဒေါင်းလုဒ်လုပ်ခြင်း၊ စီမံခန့်ခွဲခြင်းနှင့် ဝန်ဆောင်မှုပေးခြင်းတို့ကို လုပ်ဆောင်နိုင်သည့် ပေါ့ပါးသော runtime တစ်ခုဖြစ်သည်။ ၎င်းတွင် **OpenAI နှင့် ကိုက်ညီသော API** ပါဝင်သောကြောင့် OpenAI ကို အသုံးပြုနိုင်သည့် မည်သည့်ကိရိယာ သို့မဟုတ် SDK မဆို cloud အကောင့်မလိုဘဲ ချိတ်ဆက်နိုင်သည်။

### 🌐 ဘာသာစကားအများအပြား ပံ့ပိုးမှု

#### GitHub Action မှတစ်ဆင့် ပံ့ပိုးထားသည် (အလိုအလျောက်ဖြစ်ပြီး အမြဲနောက်ဆုံးပေါ်)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[အာရဗီ](../ar/README.md) | [ဘင်္ဂါလီ](../bn/README.md) | [ဘူဂေးရီးယား](../bg/README.md) | [မြန်မာဘာသာ (မြန်မာ)](./README.md) | [တရုတ်ဘာသာ (ရိုးရှင်းသော)](../zh-CN/README.md) | [တရုတ်ဘာသာ (ရိုးရာ၊ ဟောင်ကောင်)](../zh-HK/README.md) | [တရုတ်ဘာသာ (ရိုးရာ၊ မကာအို)](../zh-MO/README.md) | [တရုတ်ဘာသာ (ရိုးရာ၊ ထိုင်ဝမ်)](../zh-TW/README.md) | [ခရိုအေးရှား](../hr/README.md) | [ချက်](../cs/README.md) | [ဒိန်းမတ်](../da/README.md) | [ဒတ်ခ်ျ](../nl/README.md) | [အက်စ်တိုးနီးယား](../et/README.md) | [ဖင်လန်](../fi/README.md) | [ပြင်သစ်](../fr/README.md) | [ဂျာမန်](../de/README.md) | [ဂရိ](../el/README.md) | [ဟီဘရူး](../he/README.md) | [ဟိန္ဒီ](../hi/README.md) | [ဟန်ဂေရီ](../hu/README.md) | [အင်ဒိုနီးရှား](../id/README.md) | [အီတလီ](../it/README.md) | [ဂျပန်](../ja/README.md) | [ကန်နာဒါ](../kn/README.md) | [ခမာ](../km/README.md) | [ကိုရီးယား](../ko/README.md) | [လစ်သူယေးနီးယား](../lt/README.md) | [မလေး](../ms/README.md) | [မလေးလမ်](../ml/README.md) | [မာရသီ](../mr/README.md) | [နီပေါ](../ne/README.md) | [နိုင်ဂျီးရီးယား ပစ်ဂျင်](../pcm/README.md) | [နော်ဝေ](../no/README.md) | [ပါရှန် (ဖာစီ)](../fa/README.md) | [ပိုလန်](../pl/README.md) | [ပေါ်တူဂီ (ဘရာဇီး)](../pt-BR/README.md) | [ပေါ်တူဂီ (ပေါ်တူဂီ)](../pt-PT/README.md) | [ပန်ဂျာဘီ (ဂုရ်မုခီ)](../pa/README.md) | [ရိုမေးနီးယား](../ro/README.md) | [ရုရှား](../ru/README.md) | [ဆားဘီးယား (စီရယ်လစ်)](../sr/README.md) | [စလိုဗက်](../sk/README.md) | [စလိုဗေးနီးယား](../sl/README.md) | [စပိန်](../es/README.md) | [ဆွာဟီလီ](../sw/README.md) | [ဆွီဒင်](../sv/README.md) | [တဂါလော့ (ဖိလစ်ပိုင်)](../tl/README.md) | [တမီးလ်](../ta/README.md) | [တယ်လူဂူ](../te/README.md) | [ထိုင်း](../th/README.md) | [တူရကီ](../tr/README.md) | [ယူကရိန်း](../uk/README.md) | [အူရဒူ](../ur/README.md) | [ဗီယက်နမ်](../vi/README.md)

> **စက်တွင်းသို့ clone လုပ်လိုပါသလား?**
>
> ဤ repository တွင် ဘာသာစကားဘာသာပြန်ချက် ၅၀ ကျော် ပါဝင်သောကြောင့် ဒေါင်းလုဒ်အရွယ်အစား သိသိသာသာ တိုးလာသည်။ ဘာသာပြန်ချက်များမပါဘဲ clone လုပ်ရန် sparse checkout ကို အသုံးပြုပါ။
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
> ဤနည်းဖြင့် ဒေါင်းလုဒ်လုပ်ချိန် ပိုမိုမြန်ဆန်စွာဖြင့် သင်တန်းပြီးမြောက်ရန် လိုအပ်သမျှကို ရရှိမည်ဖြစ်သည်။
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## သင်ယူရမည့် ရည်မှန်းချက်များ

ဤ workshop ပြီးဆုံးချိန်တွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်။

| # | ရည်မှန်းချက် |
|---|-----------|
| 1 | Foundry Local ကို ထည့်သွင်းပြီး CLI ဖြင့် မော်ဒယ်များကို စီမံခန့်ခွဲခြင်း |
| 2 | ပရိုဂရမ်မှတစ်ဆင့် မော်ဒယ်များကို စီမံခန့်ခွဲရန် Foundry Local SDK API ကို ကျွမ်းကျင်စွာ အသုံးပြုခြင်း |
| 3 | Python၊ JavaScript နှင့် C# SDK များကို အသုံးပြု၍ ဒေသတွင်း inference server သို့ ချိတ်ဆက်ခြင်း |
| 4 | Retrieval-Augmented Generation (RAG) မိမိ၏ကိုယ်ပိုင်ဒေတာကို အခြေခံ၍ အဖြေများထုတ်ပေးသည့် pipeline တည်ဆောက်ခြင်း |
| 5 | တည်မြဲသောညွှန်ကြားချက်များနှင့် ကိုယ်ပိုင်အခန်းကဏ္ဍများပါဝင်သည့် AI agent များ ဖန်တီးခြင်း |
| 6 | တုံ့ပြန်ချက်အလှည့်အပြောင်းများပါသော agent အများအပြား၏ workflow များကို စီစဉ်လုပ်ဆောင်ခြင်း |
| 7 | လုပ်ငန်းသုံးအဆင့် capstone အက်ပ်ဖြစ်သော Zava Creative Writer ကို လေ့လာခြင်း |
| 8 | golden dataset များနှင့် LLM-as-judge အမှတ်ပေးစနစ်တို့ဖြင့် အကဲဖြတ်ရေး framework များ တည်ဆောက်ခြင်း |
| 9 | Whisper ဖြင့် အသံကို စာသားပြောင်းခြင်း - Foundry Local SDK ကို အသုံးပြု၍ စက်ပေါ်တွင် စကားသံမှ စာသားသို့ ပြောင်းခြင်း |
| 10 | ONNX Runtime GenAI နှင့် Foundry Local ကို အသုံးပြု၍ စိတ်ကြိုက် သို့မဟုတ် Hugging Face မော်ဒယ်များကို compile လုပ်ပြီး run ခြင်း |
| 11 | tool-calling ပုံစံဖြင့် ဒေသတွင်းမော်ဒယ်များကို ပြင်ပ function များ ခေါ်သုံးနိုင်စေခြင်း |
| 12 | အချိန်နှင့်တစ်ပြေးညီ streaming ပါဝင်သည့် Zava Creative Writer အတွက် browser အခြေပြု UI တည်ဆောက်ခြင်း |

---

## ကြိုတင်လိုအပ်ချက်များ

| လိုအပ်ချက် | အသေးစိတ် |
|-------------|---------|
| **ဟာ့ဒ်ဝဲ** | လိုအပ်ချက်များသည် မော်ဒယ်နှင့် လုပ်ဆောင်မှုပေးသူပေါ် မူတည်ကွဲပြားသည်။ ရွေးချယ်ထားသည့် မော်ဒယ်မျိုးကွဲအတွက် လုံလောက်သော memory နှင့် disk space ရှိစေပါ။ |
| **OS** | Windows၊ Apple silicon ပါသော macOS သို့မဟုတ် ပံ့ပိုးထားသော Linux။ ကြည့်ရန် [ပံ့ပိုးထားသော ပလက်ဖောင်းများ](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | အောက်ပါအတိုင်း ထည့်သွင်းပါ `winget install Microsoft.FoundryLocal` (Windows) သို့မဟုတ် `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS)။ ကြည့်ရန် [CLI ကိုးကားလမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) နှင့် [ထုတ်ဝေမှုများ](https://github.com/microsoft/Foundry-Local/releases) ထည့်သွင်းနည်း အသေးစိတ်အတွက်။ |
| **ပရိုဂရမ်းမင်းဘာသာစကား runtime** | **Python 3.11–3.14**, **.NET 10 SDK**, သို့မဟုတ် **Node.js 22+**, သင်ရွေးချယ်ထားသော လမ်းကြောင်းပေါ် မူတည်၍ |
| **Git** | ဤ repository ကို clone လုပ်ရန် |

---

## စတင်အသုံးပြုခြင်း

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| ဘာသာစကား | အမြန်စတင်ရန် |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Workshop အပိုင်းများ

### အပိုင်း ၁: Foundry Local ကို စတင်အသုံးပြုခြင်း

**လက်တွေ့ခန်း လမ်းညွှန်:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local ဆိုတာဘာလဲ၊ မည်သို့အလုပ်လုပ်သလဲ
- Windows နှင့် macOS တွင် CLI ထည့်သွင်းခြင်း
- မော်ဒယ်များကို လေ့လာခြင်း - စာရင်းကြည့်ခြင်း၊ ဒေါင်းလုဒ်လုပ်ခြင်း၊ run ခြင်း
- မော်ဒယ် alias များနှင့် ပြောင်းလဲနိုင်သော port များကို နားလည်ခြင်း

---

### အပိုင်း ၂: Foundry Local SDK ကို အသေးစိတ်လေ့လာခြင်း

**လက်တွေ့ခန်း လမ်းညွှန်:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- အက်ပ်ဖန်တီးရာတွင် CLI အစား SDK ကို အသုံးပြုသင့်သည့် အကြောင်းရင်း
- Python၊ JavaScript နှင့် C အတွက် လက်ရှိ SDK ပုံစံများ#
- ဝန်ဆောင်မှုစီမံခန့်ခွဲမှု၊ catalog ကြည့်ရှုခြင်း၊ မော်ဒယ် lifecycle (ဒေါင်းလုဒ်လုပ်ခြင်း၊ တင်ခြင်း၊ ဖြုတ်ခြင်း)
- အမြန်စတင်သည့် ပုံစံများ - Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- မော်ဒယ် metadata၊ alias များနှင့် ဟာ့ဒ်ဝဲပေါ်မူတည်သော မော်ဒယ်မျိုးကွဲ ရွေးချယ်မှု

---

### အပိုင်း ၃: SDK များနှင့် API များ

**လက်တွေ့ခန်း လမ်းညွှန်:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Python၊ JavaScript နှင့် C မှ Foundry Local သို့ ချိတ်ဆက်ခြင်း#
- ဝန်ဆောင်မှုကို ပရိုဂရမ်မှတစ်ဆင့် စီမံရန် Foundry Local SDK ကို အသုံးပြုခြင်း
- OpenAI နှင့် ကိုက်ညီသော API မှတစ်ဆင့် chat completion များကို streaming လုပ်ခြင်း
- ဘာသာစကားတစ်ခုစီအတွက် SDK method ကိုးကားချက်

**ကုဒ်နမူနာများ:**

| ဘာသာစကား | ဖိုင် | ဖော်ပြချက် |
|----------|------|-------------|
| Python | `python/foundry-local.py` | အခြေခံ streaming chat |
| C# | `csharp/BasicChat.cs` | .NET ဖြင့် streaming chat |
| JavaScript | `javascript/foundry-local.mjs` | Node.js ဖြင့် streaming chat |

---

### အပိုင်း ၄: Retrieval-Augmented Generation (RAG)

**လက်တွေ့ခန်း လမ်းညွှန်:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG ဆိုတာဘာလဲ၊ ဘာကြောင့် အရေးကြီးသလဲ
- memory အတွင်းရှိ knowledge base တည်ဆောက်ခြင်း
- အမှတ်ပေးစနစ်ပါသော keyword ထပ်တူညီမှုအခြေပြု ရှာဖွေထုတ်ယူခြင်း
- အထောက်အထားအခြေပြု system prompt များ ပေါင်းစပ်ဖန်တီးခြင်း
- စက်ပေါ်တွင် RAG pipeline အပြည့်အစုံကို run ခြင်း

**ကုဒ်နမူနာများ:**

| ဘာသာစကား | ဖိုင် |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### အပိုင်း ၅: AI Agent များ တည်ဆောက်ခြင်း

**လက်တွေ့ခန်း လမ်းညွှန်:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- AI agent ဆိုတာဘာလဲ (ပုံမှန် LLM ခေါ်ဆိုမှုနှင့် နှိုင်းယှဉ်ခြင်း)
- အသုံးပြုပုံ `ChatAgent` နှင့် Microsoft Agent Framework
- System ညွှန်ကြားချက်များ၊ ကိုယ်ပိုင်အခန်းကဏ္ဍများနှင့် အလှည့်များစွာပါသော စကားပြောဆိုမှုများ
- ဖွဲ့စည်းပုံသတ်မှတ်ထားသော output (JSON) agent များမှ

**ကုဒ်နမူနာများ:**

| ဘာသာစကား | ဖိုင် | ဖော်ပြချက် |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent Framework ဖြင့် agent တစ်ခုတည်း |
| C# | `csharp/SingleAgent.cs` | agent တစ်ခုတည်း (ChatAgent ပုံစံ) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | agent တစ်ခုတည်း (ChatAgent ပုံစံ) |

---

### အပိုင်း ၆: Agent အများအပြားပါသော Workflow များ

**လက်တွေ့ခန်း လမ်းညွှန်:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- agent အများအပြားပါသော pipeline များ: Researcher → Writer → Editor
- အစဉ်လိုက် orchestration နှင့် တုံ့ပြန်ချက်အလှည့်အပြောင်းများ
- မျှဝေသုံးစွဲသော configuration နှင့် ဖွဲ့စည်းပုံသတ်မှတ်ထားသည့် အဆင့်ဆင့်လွှဲပြောင်းမှုများ
- ကိုယ်ပိုင် agent အများအပြားပါသော workflow ကို ဒီဇိုင်းဆွဲခြင်း

**ကုဒ်နမူနာများ:**

| ဘာသာစကား | ဖိုင် | ဖော်ပြချက် |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | agent သုံးခုပါသော pipeline |
| C# | `csharp/MultiAgent.cs` | agent သုံးခုပါသော pipeline |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | agent သုံးခုပါသော pipeline |

---

### အပိုင်း ၇: Zava Creative Writer - Capstone အက်ပ်

**လက်တွေ့ခန်း လမ်းညွှန်:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- အထူးပြု agent ၄ ခုပါသော လုပ်ငန်းသုံးပုံစံ agent အများအပြားသုံး အက်ပ်
- အကဲဖြတ်သူက မောင်းနှင်သော တုံ့ပြန်ချက်အလှည့်အပြောင်းများပါသည့် အစဉ်လိုက် pipeline
- Streaming output၊ ထုတ်ကုန် catalog ရှာဖွေမှု၊ ဖွဲ့စည်းပုံသတ်မှတ်ထားသည့် JSON လွှဲပြောင်းမှုများ
- Python တွင် အပြည့်အစုံ အကောင်အထည်ဖော်ထားသည် (FastAPI), JavaScript (Node.js CLI)နှင့် C# (.NET console)

**ကုဒ်နမူနာများ:**

| ဘာသာစကား | လမ်းညွှန် | ဖော်ပြချက် |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | orchestrator ပါသော FastAPI ဝဘ်ဝန်ဆောင်မှု |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI အက်ပ် |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 console အက်ပ် |

---

### အပိုင်း ၈: အကဲဖြတ်မှုကို ဦးစားပေးသော ဖွံ့ဖြိုးတည်ဆောက်မှု

**လက်တွေ့ခန်း လမ်းညွှန်:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- golden dataset များကို အသုံးပြု၍ AI agent များအတွက် စနစ်တကျ အကဲဖြတ်ရေး framework တည်ဆောက်ခြင်း
- စည်းမျဉ်းအခြေပြု စစ်ဆေးမှုများ (အရှည်၊ keyword လွှမ်းခြုံမှု၊ တားမြစ်ထားသော ဝေါဟာရများ) + LLM-as-judge အမှတ်ပေးစနစ်
- prompt မျိုးကွဲများကို ဘေးချင်းယှဉ် နှိုင်းယှဉ်ပြီး စုပေါင်းအမှတ်ဇယားများ ပြုလုပ်ခြင်း
- အပိုင်း ၇ ရှိ Zava Editor agent ပုံစံကို အော့ဖ်လိုင်း စမ်းသပ်မှုအစုအဖြစ် တိုးချဲ့ထားသည်
- Python၊ JavaScript နှင့် C# လမ်းကြောင်းများ

**ကုဒ်နမူနာများ:**

| ဘာသာစကား | ဖိုင် | ဖော်ပြချက် |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | အကဲဖြတ်ရေး framework |
| C# | `csharp/AgentEvaluation.cs` | အကဲဖြတ်ရေး framework |
| JavaScript | `javascript/foundry-local-eval.mjs` | အကဲဖြတ်ရေး framework |

---

### အပိုင်း ၉: Whisper ဖြင့် အသံမှ စာသားပြောင်းခြင်း

**လက်တွေ့ခန်း လမ်းညွှန်:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- စက်တွင်းတွင် run သည့် OpenAI Whisper ကို အသုံးပြု၍ စကားသံမှ စာသားသို့ ပြောင်းခြင်း
- ကိုယ်ရေးလုံခြုံမှုကို ဦးစားပေးသော အသံလုပ်ဆောင်မှု - အသံသည် သင့်စက်ပစ္စည်းမှ မည်သည့်အခါမျှ ထွက်မသွားပါ
- Python၊ JavaScript နှင့် C# လမ်းကြောင်းများ; JavaScript နမူနာတွင် native `AudioSession`
- လက်တွေ့လေ့ကျင့်ရန် Zava အပြင်အဆင်ပါသော နမူနာအသံဖိုင်များ ပါဝင်သည်

**ကုဒ်နမူနာများ:**

| ဘာသာစကား | ဖိုင် | ဖော်ပြချက် |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper အသံမှ စာသားပြောင်းခြင်း |
| C# | `csharp/WhisperTranscription.cs` | Whisper အသံမှတ်တမ်းပြောင်းခြင်း |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper အသံမှတ်တမ်းပြောင်းခြင်း |

> **မှတ်ချက်:** နမူနာများတွင် Whisper မော်ဒယ်ကို ဒေါင်းလုဒ်လုပ်ပြီး တင်ရန် Foundry Local SDK ကို အသုံးပြုကာ၊ မူရင်းအသံစက်ရှင်များ သို့မဟုတ် client များဖြင့် အသံကို စာသားအဖြစ် ပြောင်းလဲထားသည်။ ရရှိနိုင်သော Whisper alias များကို ကတ်တလောက်တွင် စစ်ဆေးပါ။ မော်ဒယ်များကို ဒေါင်းလုဒ်လုပ်ရန် အင်တာနက်ချိတ်ဆက်မှု လိုအပ်သော်လည်း inference ကို စက်တွင်းတွင် လုပ်ဆောင်သည်။

---

### အပိုင်း ၁၀: စိတ်ကြိုက်မော်ဒယ်များ သို့မဟုတ် Hugging Face မော်ဒယ်များကို အသုံးပြုခြင်း

**လက်တွေ့ခန်းလမ်းညွှန်:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ONNX Runtime GenAI model builder ကို အသုံးပြု၍ Hugging Face မော်ဒယ်များကို အကောင်းဆုံးပြုပြင်ထားသော ONNX ဖော်မတ်သို့ ကွန်ပိုင်လုပ်ခြင်း
- ဟာ့ဒ်ဝဲအလိုက် ကွန်ပိုင်လုပ်ခြင်း (CPU၊ NVIDIA GPU၊ DirectML၊ WebGPU) နှင့် quantisation (int4၊ fp16၊ bf16)
- Foundry Local အတွက် chat-template ဖွဲ့စည်းမှုပုံစံဖိုင်များ ဖန်တီးခြင်း
- ကွန်ပိုင်လုပ်ထားသော မော်ဒယ်များကို Foundry Local cache ထဲသို့ ထည့်ခြင်း
- CLI၊ REST API နှင့် OpenAI SDK မှတစ်ဆင့် စိတ်ကြိုက်မော်ဒယ်များကို လုပ်ဆောင်ခြင်း
- ကိုးကားနမူနာ- Qwen ကို ကွန်ပိုင်လုပ်ခြင်း/Qwen3-0.6B ကို အစမှအဆုံး

---

### အပိုင်း ၁၁: စက်တွင်းမော်ဒယ်များဖြင့် ကိရိယာခေါ်ဆိုခြင်း

**လက်တွေ့ခန်းလမ်းညွှန်:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- စက်တွင်းမော်ဒယ်များကို ပြင်ပလုပ်ဆောင်ချက်များ ခေါ်ဆိုနိုင်အောင် ဖွင့်ပေးခြင်း (ကိရိယာ/လုပ်ဆောင်ချက်ခေါ်ဆိုခြင်း)
- OpenAI လုပ်ဆောင်ချက်ခေါ်ဆိုမှုပုံစံကို အသုံးပြု၍ ကိရိယာ schema များ သတ်မှတ်ခြင်း
- အလှည့်များစွာပါသော ကိရိယာခေါ်ဆိုမှု စကားပြောစီးဆင်းမှုကို ကိုင်တွယ်ခြင်း
- ကိရိယာခေါ်ဆိုမှုများကို စက်တွင်းတွင် လုပ်ဆောင်ပြီး ရလဒ်များကို မော်ဒယ်ထံ ပြန်ပို့ခြင်း
- ကိရိယာခေါ်ဆိုခြင်း မသုံးမီ မော်ဒယ်၏ စွမ်းဆောင်ရည်များကို စစ်ဆေးခြင်း
- ကိရိယာခေါ်ဆိုရန် OpenAI နှင့် ကိုက်ညီသော client များကို အသုံးပြုခြင်း

**ကုဒ်နမူနာများ:**

| ဘာသာစကား | ဖိုင် | ဖော်ပြချက် |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | ရာသီဥတု/လူဦးရေ ကိရိယာများဖြင့် ကိရိယာခေါ်ဆိုခြင်း |
| C# | `csharp/ToolCalling.cs` | .NET ဖြင့် ကိရိယာခေါ်ဆိုခြင်း |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | OpenAI client ဖြင့် ကိရိယာခေါ်ဆိုခြင်း |

---

### အပိုင်း ၁၂: Zava Creative Writer အတွက် ဝဘ် UI တည်ဆောက်ခြင်း

**လက်တွေ့ခန်းလမ်းညွှန်:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writer တွင် ဘရောက်ဆာအခြေပြု ရှေ့ပိုင်းမျက်နှာပြင် ထည့်သွင်းခြင်း
- မျှဝေသုံးစွဲသော UI ကို Python မှ ဝန်ဆောင်မှုပေးခြင်း (FastAPI), JavaScript (Node.js HTTP), နှင့် C# (ASP.NET Core)
- Fetch API နှင့် ReadableStream ကို အသုံးပြု၍ streaming NDJSON ကို ဘရောက်ဆာတွင် အသုံးပြုခြင်း
- တိုက်ရိုက် agent အခြေအနေတံဆိပ်များနှင့် အချိန်နှင့်တစ်ပြေးညီ ဆောင်းပါးစာသား streaming

**ကုဒ် (မျှဝေသုံးစွဲသော UI):**

| ဖိုင် | ဖော်ပြချက် |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | စာမျက်နှာအပြင်အဆင် |
| `zava-creative-writer-local/ui/style.css` | စတိုင်သတ်မှတ်ခြင်း |
| `zava-creative-writer-local/ui/app.js` | Stream reader နှင့် DOM အပ်ဒိတ်လုပ်သည့် လုပ်ဆောင်ချက် |

**နောက်ကွယ်ပိုင်း ထပ်ဖြည့်ချက်များ:**

| ဘာသာစကား | ဖိုင် | ဖော်ပြချက် |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | တည်ငြိမ် UI ကို ဝန်ဆောင်မှုပေးရန် အပ်ဒိတ်လုပ်ထားသည် |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | orchestrator ကို ထုပ်ပိုးထားသော HTTP server အသစ် |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | ASP.NET Core minimal API ပရောဂျက်အသစ် |

---

### အပိုင်း ၁၃: အလုပ်ရုံဆွေးနွေးပွဲ ပြီးဆုံးခြင်း

**လက်တွေ့ခန်းလမ်းညွှန်:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- အပိုင်း ၁၂ ပိုင်းတစ်လျှောက် သင်တည်ဆောက်ခဲ့သမျှ၏ အကျဉ်းချုပ်
- သင့်အက်ပ်များကို တိုးချဲ့ရန် နောက်ထပ်အကြံဉာဏ်များ
- အရင်းအမြစ်များနှင့် စာရွက်စာတမ်းများသို့ လင့်ခ်များ

---

## ပရောဂျက်ဖွဲ့စည်းပုံ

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

## အရင်းအမြစ်များ

| အရင်းအမြစ် | လင့်ခ် |
|----------|------|
| Foundry Local ဝဘ်ဆိုက် | [foundrylocal.ai](https://foundrylocal.ai) |
| မော်ဒယ်ကတ်တလောက် | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| စတင်အသုံးပြုရန် လမ်းညွှန် | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK ကိုးကားချက် | [Microsoft Learn - SDK ကိုးကားချက်](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## လိုင်စင်

ဤပရောဂျက်ကို အောက်ပါလိုင်စင်ဖြင့် ခွင့်ပြုထားသည် [MIT လိုင်စင်](../../LICENSE).

---

**ပျော်ရွှင်စွာ တည်ဆောက်လိုက်ပါ! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->