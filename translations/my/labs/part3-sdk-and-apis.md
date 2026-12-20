![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# အပိုင်း ၃- Foundry Local SDK ကို OpenAI နှင့် အသုံးပြုခြင်း

> **ရည်မှန်းချက်:** ဒေသတွင်း မော်ဒယ်တစ်ခုသို့ ချိတ်ဆက်ပြီး streaming တုံ့ပြန်မှုကို ကြည့်ရှုပါ။

## ခြုံငုံသုံးသပ်ချက်

အပိုင်း ၂ တွင် Foundry Local SDK က မော်ဒယ်တစ်ခုကို မည်သို့ပြင်ဆင်ပေးသည်ကို လေ့လာခဲ့သည်။ ဤလက်တွေ့လေ့ကျင့်ခန်းတွင် native session သို့မဟုတ် OpenAI နှင့်ကိုက်ညီသော client မှတစ်ဆင့် မေးခွန်းတစ်ခု မေးပါမည်။

SDK သည် **control plane**: ဖြစ်သော မော်ဒယ်ကို ရှာဖွေခြင်း၊ ဒေါင်းလုဒ်လုပ်ခြင်းနှင့် တင်ပေးခြင်းတို့ကို စီမံခန့်ခွဲသည်။ **data plane**, အတွက် OpenAI client တစ်ခုက ရွေးချယ်နိုင်သော ဒေသတွင်း web service သို့ chat တောင်းဆိုချက် ပေးပို့နိုင်ပြီး၊ native session သည် process အတွင်းတွင် လုပ်ဆောင်သည်။ Python၊ JavaScript သို့မဟုတ် C ကို ရွေးချယ်ပါ#.

![SDK ဗိသုကာ](../../../translated_images/my/part3-sdk-architecture.9925e51f20a277e5.webp)

## သင်ယူရမည့် ရည်မှန်းချက်များ

ဤလက်တွေ့လေ့ကျင့်ခန်း အဆုံးတွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်ပါမည်-

- Foundry Local SDK ဖြင့် မော်ဒယ်တစ်ခုကို ပြင်ဆင်ပါ။
- ရွေးချယ်နိုင်သော web service နှင့် ၎င်း၏ ဒေသတွင်း URL ကို ရှင်းပြပါ။
- native session သို့မဟုတ် OpenAI SDK client ကို အသုံးပြု၍ chat completion တောင်းဆိုချက် ပေးပို့ပါ။
- streaming နှင့် ပြည့်စုံသော တုံ့ပြန်မှုကို လက်ခံရရှိခြင်းတို့ မည်သို့ကွာခြားသည်ကို ရှင်းပြပါ။
- process အတွင်း native chat နှင့် OpenAI နှင့်ကိုက်ညီသော HTTP ကို နှိုင်းယှဉ်ပါ။

---

## လိုအပ်ချက်များ

ပြီးမြောက်အောင်လုပ်ပါ [အပိုင်း ၁](part1-getting-started.md) နှင့် [အပိုင်း ၂](part2-foundry-local-sdk.md)။ ရွေးချယ်ထားသော လမ်းကြောင်းအတွက် Python 3.11–3.14၊ Node.js 22 နှင့်အထက် သို့မဟုတ် .NET 10 SDK ကို ထည့်သွင်းပါ။ Python ဗားရှင်းအပိုင်းအခြားတွင် workshop လိုအပ်ချက်များရှိ Agent Framework dependency လည်း ပါဝင်သည်။

C# ပရောဂျက်သည် .NET 10 ကို ရည်ရွယ်ထားသည်။ [.NET lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

ကို ကြည့်ပါ။ ပထမအကြိမ် package နှင့် မော်ဒယ်များ ဒေါင်းလုဒ်လုပ်ရန် အင်တာနက်အသုံးပြုခွင့် လိုအပ်သည်။ မော်ဒယ်ရရှိနိုင်မှုနှင့် ဟာ့ဒ်ဝဲပံ့ပိုးမှုသည် ကွဲပြားနိုင်သည်။ `foundry model list` သင့်စက်တွင် ရရှိနိုင်သော alias များကို ကြည့်ရန် အသုံးပြုပါ။

---

## လက်တွေ့လေ့ကျင့်ခန်းများ

### လေ့ကျင့်ခန်း ၁- ပတ်ဝန်းကျင်ကို စတင်ပြင်ဆင်ခြင်း

သင်ရွေးချယ်ထားသော နမူနာနှင့်အတူပါလာသည့် dependency manifest ကို အသုံးပြုပါ။ ယင်းကြောင့် SDK မျိုးဆက်များကို ရောနှောမသုံးဘဲ ထည့်သွင်းထားသော API နှင့် နမူနာကို တစ်တွဲတည်း အသုံးပြုနိုင်သည်။

<details>
<summary><b>🐍 Python</b></summary>

repository ၏ အမြစ်လမ်းကြောင်းမှ virtual environment တစ်ခု ဖန်တီးပြီး အသက်သွင်းပါ-

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS သို့မဟုတ် Linux တွင်-

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

လက်ရှိ Foundry package သည် `foundry-local-sdk`ဖြစ်ပြီး၊ ၎င်းကို `foundry_local_sdk`; `openai` ဖြင့် import လုပ်ထားသည်။ client ကို ပံ့ပိုးပေးသည်။ ယခင် `foundry_local` import နှင့် `FoundryLocalManager(alias)` bootstrap တို့သည် legacy API များဖြစ်သည်။ [migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

ပရောဂျက်တွင် `foundry-local-sdk` နှင့် `openai`တို့ကို ထည့်သွင်းထားသည်။ ၎င်း၏ `package.json` က SDK ဗားရှင်းကို သတ်မှတ်ပေးသည်- အခြား release တစ်ခုမှ ဥပမာကို အသုံးမပြုမီ ၎င်းကို စစ်ဆေးပါ။

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

ပရောဂျက်သည် Foundry Local နှင့် OpenAI NuGet package များကို အသုံးပြုသည်။ ပရောဂျက်အသစ်တစ်ခုအတွက် [လက်ရှိ SDK ပရောဂျက်ဖွဲ့စည်းပုံ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) နှင့် platform အလိုက် execution provider လမ်းညွှန်ချက်များကို အသုံးပြုပါ။ `0.9.x` WinML package ကို ရည်ညွှန်းထားသည့် ပရောဂျက်ဖိုင်အဟောင်းများသည် legacy ဖြစ်သည်။ ရွှေ့ပြောင်းမလုပ်ဘဲ ၎င်းတို့၏ setting များကို လက်ရှိ SDK ညွှန်ကြားချက်များနှင့် မရောနှောပါနှင့်။

</details>

### လေ့ကျင့်ခန်း ၂- Streaming Chat Completion ကို လုပ်ဆောင်ခြင်း

သင့်လမ်းကြောင်းအတွက် နမူနာအပြည့်အစုံကို ဖွင့်ပြီး မလုပ်ဆောင်မီ ဤအဆင့်များကို လိုက်ကြည့်ပါ-

1. **manager ကို စတင်ဖန်တီးပါ** ပြီး ၎င်း၏ catalog မှ alias ဖြင့် မော်ဒယ်တစ်ခု ရယူပါ။
2. **မော်ဒယ်ကို ဒေါင်းလုဒ်လုပ်ပြီး တင်ပါ** သို့မှသာ inference အတွက် အဆင်သင့်ဖြစ်ပါမည်။
3. **တောင်းဆိုမှုပုံစံကို ရွေးချယ်ပါ:** Python နှင့် C# တို့သည် ဒေသတွင်း web service နှင့် OpenAI client ကို အသုံးပြုသည်။ JavaScript သည် native `ChatSession`တစ်ခုကို ဖန်တီးသောကြောင့် web service ကို မစတင်ပါ။
4. **chat completion တစ်ခု ပေးပို့ပါ** တင်ထားသော မော်ဒယ်ကို အသုံးပြုပါ။ ရောက်လာသည့်အခါ စာသားအပိုင်းတစ်ခုစီကို ပြသပြီးနောက် အရင်းအမြစ်များကို ရှင်းလင်းပါ။

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

ဖတ်ပြီး [`foundry-local.py`](../../../python/foundry-local.py)နောက်၊ ၎င်းကို `python` လမ်းကြောင်းမှ လုပ်ဆောင်ပါ-

```bash
python foundry-local.py
```

ကို ရှာကြည့်ပါ `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`နှင့် `model.download()` / `model.load()`။ `manager.start_web_service()`ပြီးနောက် နမူနာသည် OpenAI base URL ကို `manager.urls[0]`မှ တည်ဆောက်သည်။ API key သည် ဤဒေသတွင်း endpoint အတွက် placeholder ဖြစ်သည်။

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

ဖတ်ပြီး [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)နောက်၊ ၎င်းကို `javascript` လမ်းကြောင်းမှ လုပ်ဆောင်ပါ-

```bash
node foundry-local.mjs
```

manager သည် `FoundryLocalManager.create()`၏ return value ဖြစ်သည်။ နမူနာသည် `manager.catalog`မှတစ်ဆင့် မော်ဒယ်တစ်ခု ရယူပြီး တင်ကာ၊ ထို့နောက် `ChatSession` တစ်ခုနှင့် `Request`တစ်ခုကို ဖန်တီးသည်။ ၎င်း၏ `for await` loop သည် `processStreamingRequest()`မှ စာသား item များကို ပြသသည်။ session၊ မော်ဒယ်နှင့် manager တို့ကို `finally`.

</details>

<details>
<summary><b>အတွင်း ရှင်းလင်းသည်။# - <code>💜 C/csharp</code></b></summary>

BasicChat.cs [`BasicChat.cs`](../../../csharp/BasicChat.cs)ဖတ်ပါ။ repository ၏ router သည် ဤနမူနာကို `csharp` လမ်းကြောင်းမှ လုပ်ဆောင်သည်-

```bash
dotnet run chat
```

ကို လိုက်နာပါ `CreateAsync`၊ catalog မှ ရှာဖွေခြင်း၊ ဒေါင်းလုဒ်လုပ်ခြင်းနှင့် တင်ခြင်း၊ ထို့နောက် OpenAI `ChatClient` ခေါ်ဆိုမှုတို့ ဖြစ်သည်။ လက်ရှိနမူနာတစ်ခုကို ထပ်ကြည့်ရန် [တရားဝင် C# web-server နမူနာ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

ရွှေဖြတ်အချိုးအကြောင်း မေးခွန်းတစ်ခုကို ဖြေထားသည့် တုံ့ပြန်မှုကို မြင်ရပါမည်။ စကားလုံးအတိအကျသည် ကွဲပြားနိုင်သည်။ ပထမအကြိမ်တွင် မော်ဒယ် သို့မဟုတ် execution provider များကို ဒေါင်းလုဒ်လုပ်ရန် အချိန်ယူနိုင်သည်။ alias တစ်ခု မရရှိပါက catalog မှ အခြား chat မော်ဒယ်တစ်ခုကို ရွေးချယ်ပါ။

> **ပြဿနာဖြေရှင်းခြင်း:** OpenAI client ချိတ်ဆက်၍မရပါက၊ URL ကို မဖတ်မီ web service စတင်ပြီးကြောင်းနှင့် client သည် ထို URL ကို `/v1`နှင့်အတူ အသုံးပြုနေကြောင်း စစ်ဆေးပါ။ ခန့်မှန်းထားသော port တစ်ခုကို အစားထိုးအသုံးမပြုပါနှင့်။ လက်ရှိ စတင်တပ်ဆင်ခြင်းနှင့် provider မှတ်ပုံတင်ခြင်းအတွက် [တရားဝင် integration နမူနာများ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

ကို နှိုင်းယှဉ်ကြည့်ပါ။ Windows တွင် Python output ကို redirect လုပ်ထားချိန် `UnicodeEncodeError`ဖြစ်ပေါ်ပါက၊ နမူနာကို လုပ်ဆောင်မီ PowerShell တွင် `$env:PYTHONIOENCODING = "utf-8"` ကို သတ်မှတ်ပါ။ မော်ဒယ်တုံ့ပြန်မှုများတွင် terminal ၏ မူလ encoding ပြင်ပမှ အက္ခရာများ ပါဝင်နိုင်သည်။

### လေ့ကျင့်ခန်း ၃- Prompt များကို စမ်းသပ်ခြင်း

နမူနာကို လုပ်ဆောင်နိုင်သည်နှင့် တစ်ပြိုင်နက် အရာတစ်ခုစီကို တစ်ကြိမ်ပြောင်းပြီး ရလဒ်များကို နှိုင်းယှဉ်ပါ-

1. အသုံးပြုသူ၏ မေးခွန်းကို ပြောင်းပါ။ ၎င်းကို ဖြေရန် မော်ဒယ်က မည်သည့်အချက်အလက်ကို လိုအပ်သနည်း။
2. assistant ၏ အခန်းကဏ္ဍကို ဖော်ပြသည့် system message တစ်ခု ထည့်ပြီး အသုံးပြုသူ၏ မေးခွန်းကို မပြောင်းပါနှင့်။
3. streaming မလုပ်သော completion တစ်ခုကို စမ်းပါ- client သည် အပိုင်းများ ရောက်လာသည့်အခါ ပြသမည့်အစား အဖြေအပြည့်အစုံကို ပြန်ပေးသည်။ သင့်ဘာသာစကားနှင့် [integration လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) အတွက် ထည့်သွင်းထားသော SDK ကို လိုက်နာပါ။
4. alias ကို ရရှိနိုင်သော အခြား chat မော်ဒယ်တစ်ခုသို့ ပြောင်းပါ။ ဒေါင်းလုဒ်အရွယ်အစားတင်မကဘဲ တုံ့ပြန်ချိန်နှင့် အရည်အသွေးကိုပါ နှိုင်းယှဉ်ပါ။

Alias သည် catalog မှ ရှာဖွေရန် အသုံးပြုသော အတိုကောက်အမည်ဖြစ်ပြီး၊ `model.id` က ရွေးချယ်ထားသော variant ကို သတ်မှတ်ပေးသည်။ HTTP client များသည် ၎င်း ID ကို တောင်းဆိုချက်များတွင် အသုံးပြုပြီး JavaScript native session ကို မော်ဒယ် object မှ ဖန်တီးသည်။

### လေ့ကျင့်ခန်း ၄- Native Chat ကို စမ်းသုံးခြင်း

အထက်ပါ Python နှင့် C# ဥပမာများသည် ဒေသတွင်း HTTP endpoint ကို အသုံးပြုသည်။ JavaScript ဥပမာသည် process အတွင်း လုပ်ဆောင်ပြီး ထို endpoint ကို စတင်ရန် မလိုအပ်သော native chat ကို အသုံးပြုသည်။ သင့်အက်ပ်တွင် ပြင်ပ HTTP client မလိုအပ်ပါက ဤနည်းလမ်းသည် အသုံးဝင်သည်။

API များသည် SDK မျိုးဆက်အလိုက် ကွဲပြားသည်။ JavaScript package 2.5.0 သည် `ChatSession`ကို ပံ့ပိုးသည်။ ၎င်း၏ ယခင်တိုက်ရိုက် `ChatClient` ကို အသုံးပြုခြင်းသည် မထောက်ခံတော့ပါ။ [native chat လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) တွင် native session များကို ပြသထားသည်။ သင်ရွေးချယ်သည့် API နှင့် သက်ဆိုင်သည့် ဥပမာအပြည့်အစုံနှင့် dependency ဗားရှင်းများကို အသုံးပြုပါ။

---

## အဓိက မှတ်သားရန်အချက်များ

| အယူအဆ | သင်လေ့လာခဲ့သည့်အရာ |
|---------|------------------|
| Control plane | Foundry Local သည် မော်ဒယ်ကို ပြင်ဆင်ပြီး စီမံခန့်ခွဲသည်။ |
| Data plane | Inference client သည် prompt တစ်ခု ပေးပို့ပြီး အဖြေတစ်ခုကို လက်ခံရရှိသည်။ |
| ပြောင်းလဲနိုင်သော endpoint | service စတင်ပြီးနောက် service URL ကို ဖတ်ကာ ၎င်းကို `/v1`. |
| Streaming | တုံ့ပြန်မှုသည် ပြည့်စုံသော မက်ဆေ့ချ်တစ်ခုတည်းအဖြစ်မဟုတ်ဘဲ အပိုင်းများအလိုက် ရောက်ရှိလာသည်။ |
| လိုက်ဖက်ညီမှု | Foundry Local သည် OpenAI နှင့်ကိုက်ညီသော interface များကို ပံ့ပိုးသော်လည်း သီးခြား feature များနှင့် မော်ဒယ်များ ကွဲပြားနိုင်သည်။ |
| Native chat | process အတွင်း inference သည် ဒေသတွင်း HTTP client အစား အသုံးပြုနိုင်သည့် နည်းလမ်းတစ်ခုဖြစ်သည်။ |

## အရင်းအမြစ်များ

- [လက်ရှိ SDK ကိုးကားချက်](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK ရွှေ့ပြောင်းခြင်းလမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI နှင့်ကိုက်ညီသော inference ပေါင်းစည်းမှု](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native chat completion များ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## နောက်တစ်ဆင့်များ

ဆက်လက်သွားရန် [အပိုင်း ၄- RAG အက်ပ်တစ်ခု တည်ဆောက်ခြင်း](part4-rag-fundamentals.md) သင့်ကိုယ်ပိုင်စာရွက်စာတမ်းများကို အခြေခံ၍ ဒေသတွင်း မော်ဒယ်၏ အဖြေများကို မည်သို့တည်ဆောက်ရမည်ကို လေ့လာပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->