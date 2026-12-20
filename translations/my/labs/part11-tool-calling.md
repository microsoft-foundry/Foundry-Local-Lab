![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# အပိုင်း ၁၁៖ Local မော်ဒယ်များဖြင့် Tool ခေါ်ယူခြင်း

> **ရည်မှန်းချက်:** သင့် local မော်ဒယ်ကို ပြင်ပလုပ်ဆောင်ချက်များ ခေါ်ယူနိုင်အောင် ပြုလုပ်ပါ (tools) သို့မှသာ သင့်စက်ပေါ်တွင် သီးသန့်လုပ်ဆောင်ရင်း အချိန်နှင့်တစ်ပြေးညီ ဒေတာရယူခြင်း၊ တွက်ချက်မှုများပြုလုပ်ခြင်း သို့မဟုတ် APIs များနှင့် အပြန်အလှန်လုပ်ဆောင်ခြင်းတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်။

## Tool ခေါ်ယူခြင်းဆိုသည်မှာ အဘယ်နည်း။

Tool ခေါ်ယူခြင်း (ဟုလည်း **function ခေါ်ယူခြင်း**) ဟုခေါ်သည့်နည်းလမ်းသည် သင်သတ်မှတ်ပေးသော function များကို လုပ်ဆောင်ပေးရန် language model က တောင်းဆိုနိုင်စေသည်။ အဖြေကို ခန့်မှန်းမည့်အစား tool တစ်ခုက အထောက်အကူဖြစ်မည့်အချိန်ကို မော်ဒယ်က သိရှိပြီး သင့်ကုဒ်က လုပ်ဆောင်ပေးရန် ဖွဲ့စည်းပုံတကျ တောင်းဆိုချက်တစ်ခုကို ပြန်ပေးသည်။ သင့်အက်ပ်က function ကို လုပ်ဆောင်ပြီး ရလဒ်ကို ပြန်ပို့ကာ၊ ထိုအချက်အလက်ကို မော်ဒယ်က ၎င်း၏ နောက်ဆုံးအဖြေတွင် ထည့်သွင်းအသုံးပြုသည်။

![Tool ခေါ်ယူမှု လုပ်ငန်းစဉ်](../../../images/tool-calling-flow.svg)

ဤပုံစံသည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်သော agent များ တည်ဆောက်ရာတွင် မရှိမဖြစ်လိုအပ်သည်။

- **လက်ရှိဒေတာကို ရှာဖွေကြည့်ရှုခြင်း** (မိုးလေဝသ၊ စတော့ဈေးနှုန်းများ၊ ဒေတာဘေ့စ်မေးမြန်းမှုများ)
- **တိကျသော တွက်ချက်မှုများ ပြုလုပ်ခြင်း** (သင်္ချာ၊ ယူနစ်ပြောင်းလဲမှုများ)
- **လုပ်ဆောင်ချက်များ လုပ်ဆောင်ခြင်း** (အီးမေးလ်ပို့ခြင်း၊ ticket များဖန်တီးခြင်း၊ မှတ်တမ်းများ အပ်ဒိတ်လုပ်ခြင်း)
- **သီးသန့်စနစ်များကို အသုံးပြုခြင်း** (အတွင်းပိုင်း APIs၊ ဖိုင်စနစ်များ)

---

## Tool ခေါ်ယူမှု အလုပ်လုပ်ပုံ

Tool ခေါ်ယူမှု လုပ်ငန်းစဉ်တွင် အဆင့်လေးဆင့် ပါဝင်သည်။

| အဆင့် | ဖြစ်ပျက်ပုံ |
|-------|-------------|
| **၁။ tools သတ်မှတ်ခြင်း** | JSON Schema ကို အသုံးပြုပြီး ရနိုင်သော function များဖြစ်သည့် အမည်၊ ဖော်ပြချက်နှင့် ပါရာမီတာများကို သင်ဖော်ပြသည် |
| **၂။ မော်ဒယ်က ဆုံးဖြတ်ခြင်း** | သင့်မက်ဆေ့ချ်နှင့် tool သတ်မှတ်ချက်များကို မော်ဒယ်ထံ ပေးပို့သည်။ Tool တစ်ခုက အထောက်အကူဖြစ်ပါက ၎င်းသည် `tool_calls` စာသားအဖြေအစား တုံ့ပြန်ချက်တစ်ခုကို |
| **၃။ Local တွင် လုပ်ဆောင်ခြင်း** | သင့်ကုဒ်က tool ခေါ်ယူမှုကို ခွဲခြမ်းစိတ်ဖြာပြီး function ကို လုပ်ဆောင်ကာ ရလဒ်ကို ရယူသည် |
| **၄။ နောက်ဆုံးအဖြေ** | tool ရလဒ်ကို မော်ဒယ်ထံ ပြန်ပို့ပြီး ၎င်းက နောက်ဆုံးအဖြေကို ထုတ်ပေးသည် |

> **အဓိကအချက်:** မော်ဒယ်သည် ကုဒ်ကို ဘယ်တော့မှ လုပ်ဆောင်ခြင်းမရှိပါ။ ၎င်းသည် tool ကို ခေါ်ယူရန် *တောင်းဆို* ရုံသာဖြစ်သည်။ ထိုတောင်းဆိုချက်ကို လက်ခံမလားဆိုသည်ကို သင့်အက်ပ်က ဆုံးဖြတ်သဖြင့် အရာအားလုံးကို သင်အပြည့်အဝ ထိန်းချုပ်နိုင်သည်။

---

## ဘယ်မော်ဒယ်များက Tool ခေါ်ယူမှုကို ပံ့ပိုးသနည်း။

မော်ဒယ်တိုင်းက tool ခေါ်ယူမှုကို မပံ့ပိုးပါ။ ကတ်တလောက်တွင် ဤစွမ်းရည်ရှိကြောင်း ကြေညာထားသည့် `qwen2.5-0.5b`, `qwen3-0.6b` နှင့် `phi-4-mini` ကဲ့သို့သော မော်ဒယ်များ ပါဝင်သည်။ ရရှိနိုင်မှု၊ စွမ်းရည်များနှင့် ဒေါင်းလုဒ်အရွယ်အစားများသည် မော်ဒယ်မျိုးကွဲအလိုက် ကွဲပြားနိုင်ပြီး ကတ်တလောက်ကို အပ်ဒိတ်လုပ်သည့်အခါ ပြောင်းလဲနိုင်သည်။

အသုံးပြုရန် စီစဉ်ထားသော မော်ဒယ်ကို စစ်ဆေးပါ။

```bash
foundry model info qwen2.5-0.5b -o json
```

ကို ရှာဖွေပြီး `supportsToolCalling` နမူနာတစ်ခု မလုပ်ဆောင်မီ ရွေးချယ်ထားသော မော်ဒယ်မျိုးကွဲကို စစ်ဆေးပါ။ ဤလက်တွေ့ခန်းတွင် `qwen2.5-0.5b`ကို အသုံးပြုသည်။ ပံ့ပိုးထားသော မော်ဒယ်တစ်ခုသည်ပင် မမျှော်လင့်ထားသော tool ခေါ်ယူမှုတစ်ခုကို ထုတ်ပေးနိုင်သလို tool ကို ခေါ်ယူရန် ရွေးချယ်မည်မဟုတ်သည်လည်း ဖြစ်နိုင်သည်။

---

## သင်ယူမှု ရည်မှန်းချက်များ

ဤလက်တွေ့ခန်းအပြီးတွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်။

- tool ခေါ်ယူမှုပုံစံနှင့် AI agent များအတွက် ၎င်း၏အရေးပါပုံကို ရှင်းပြနိုင်ခြင်း
- OpenAI function-calling format ကို အသုံးပြုပြီး tool schema များ သတ်မှတ်နိုင်ခြင်း
- အလှည့်များစွာပါဝင်သော tool ခေါ်ယူမှု စကားပြောစီးဆင်းမှုကို ကိုင်တွယ်နိုင်ခြင်း
- tool ခေါ်ယူမှုများကို local တွင် လုပ်ဆောင်ပြီး ရလဒ်များကို မော်ဒယ်ထံ ပြန်ပေးနိုင်ခြင်း
- tool ခေါ်ယူမှုအခြေအနေများအတွက် သင့်လျော်သော မော်ဒယ်ကို ရွေးချယ်နိုင်ခြင်း

---

## ကြိုတင်လိုအပ်ချက်များ

| လိုအပ်ချက် | အသေးစိတ် |
|-------------|---------|
| **Foundry Local CLI** | တပ်ဆင်ထားပြီး သင့် `PATH` ([အပိုင်း ၁](part1-getting-started.md)) |
| **Foundry Local SDK** | Python၊ JavaScript သို့မဟုတ် C# SDK ကို တပ်ဆင်ထားရမည် ([အပိုင်း ၂](part2-foundry-local-sdk.md)) |
| **Tool ခေါ်ယူမှုကို ပံ့ပိုးသော မော်ဒယ်** | qwen2.5-0.5b (ကို အလိုအလျောက် ဒေါင်းလုဒ်လုပ်မည်) |

---

## လေ့ကျင့်ခန်းများ

### လေ့ကျင့်ခန်း ၁ — Tool ခေါ်ယူမှု လုပ်ငန်းစဉ်ကို နားလည်ခြင်း

ကုဒ်မရေးမီ ဤအစီအစဉ်ပုံကို လေ့လာပါ။

![Tool ခေါ်ယူမှု အစီအစဉ်ပုံ](../../../images/tool-calling-sequence.svg)

**အဓိက လေ့လာတွေ့ရှိချက်များ:**

1. JSON Schema အရာဝတ္ထုများအဖြစ် tools များကို ကြိုတင်သတ်မှတ်သည်
2. မော်ဒယ်၏ တုံ့ပြန်ချက်တွင် `tool_calls` ပုံမှန်အကြောင်းအရာအစား ပါဝင်သည်
3. tool ခေါ်ယူမှုတစ်ခုစီတွင် သီးခြား `id` ရှိပြီး ရလဒ်များ ပြန်ပေးသည့်အခါ ၎င်းကို ကိုးကားရမည်
4. နောက်ဆုံးအဖြေကို ထုတ်ပေးရာတွင် မော်ဒယ်သည် ယခင်မက်ဆေ့ချ်များအားလုံး *နှင့်အတူ* tool ရလဒ်များကိုပါ မြင်တွေ့ရသည်
5. တုံ့ပြန်ချက်တစ်ခုတည်းတွင် tool ခေါ်ယူမှုများစွာ ပါဝင်နိုင်သည်

> **ဆွေးနွေးရန်:** မော်ဒယ်က function များကို တိုက်ရိုက်လုပ်ဆောင်မည့်အစား tool ခေါ်ယူမှုများကို အဘယ်ကြောင့် ပြန်ပေးသနည်း။ ၎င်းက လုံခြုံရေးအတွက် မည်သည့်အကျိုးကျေးဇူးများ ပေးသနည်း။

---

### လေ့ကျင့်ခန်း ၂ — Tool Schema များ သတ်မှတ်ခြင်း

Tools များကို ပုံမှန် OpenAI function-calling format ကို အသုံးပြုပြီး သတ်မှတ်သည်။ Tool တစ်ခုစီတွင် အောက်ပါတို့ လိုအပ်သည်။

- **`type`**: အမြဲတမ်း `"function"`
- **`function.name`**: ဖော်ပြချက်ကောင်းမွန်သော function အမည် (ဥပမာ `get_weather`)
- **`function.description`**: ရှင်းလင်းသော ဖော်ပြချက် — tool ကို မည်သည့်အချိန်တွင် ခေါ်ယူရမည်ကို မော်ဒယ်က ဆုံးဖြတ်ရန် ၎င်းကို အသုံးပြုသည်
- **`function.parameters`**: မျှော်မှန်းထားသော arguments များကို ဖော်ပြသည့် JSON Schema အရာဝတ္ထု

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

> **Tool ဖော်ပြချက်များအတွက် အကောင်းဆုံးအလေ့အကျင့်များ:**
> - တိကျပါစေ။ “မြို့တစ်မြို့အတွက် လက်ရှိမိုးလေဝသကို ရယူရန်” သည် “မိုးလေဝသရယူရန်” ထက် ပိုကောင်းသည်
> - ပါရာမီတာများကို ရှင်းလင်းစွာ ဖော်ပြပါ။ မှန်ကန်သောတန်ဖိုးများ ဖြည့်သွင်းရန် မော်ဒယ်က ဤဖော်ပြချက်များကို ဖတ်သည်
> - မဖြစ်မနေလိုအပ်သော ပါရာမီတာများနှင့် ရွေးချယ်နိုင်သော ပါရာမီတာများကို ခွဲခြားဖော်ပြပါ။ ၎င်းက မော်ဒယ်အား မည်သည့်အရာကို မေးမြန်းရမည် ဆုံးဖြတ်ရာတွင် အထောက်အကူဖြစ်စေသည်

---

### လေ့ကျင့်ခန်း ၃ — Tool ခေါ်ယူမှု နမူနာများကို လုပ်ဆောင်ခြင်း

ဘာသာစကားတစ်ခုစီ၏ နမူနာတွင် tools နှစ်ခု သတ်မှတ်ထားသည် (`get_weather` နှင့် `get_population`)၊ tool အသုံးပြုမှုကို ဖြစ်စေနိုင်သော မေးခွန်းတစ်ခု ပို့ပေးကာ တောင်းဆိုထားသော tool များကို local တွင် လုပ်ဆောင်ပြီး နောက်ဆုံးအဖြေအတွက် ရလဒ်ကို ပြန်ပို့သည်။

နမူနာရှိ tools များက **အတုယူထားသော ဒေတာ**: ကို ပြန်ပေးသည်။ မိုးလေဝသဒေတာကို ကြိုတင်ကုဒ်ထည့်ထားပြီး လူဦးရေတန်ဖိုးများကို ရှာဖွေမှုဇယားငယ်တစ်ခုမှ ရယူထားသည်။ ၎င်းတို့သည် မိုးလေဝသဝန်ဆောင်မှုတစ်ခုနှင့် ချိတ်ဆက်ခြင်း သို့မဟုတ် တိုက်ရိုက်အချက်အလက် ရယူခြင်း မပြုပါ။ မော်ဒယ်သည် tool ကို အသုံးမပြုရန် ရွေးချယ်နိုင်သလို တုံ့ပြန်ချက်အလွတ်တစ်ခု ပြန်ပေးခြင်း သို့မဟုတ် မမှန်ကန်သော နောက်ဆုံးအဖြေ ပေးခြင်းတို့လည်း ဖြစ်နိုင်သည်။ ထို့ကြောင့် ၎င်း၏အဖြေကို ပြသထားသော tool ရလဒ်နှင့် နှိုင်းယှဉ်ပါ။ ပုံမှန်စာသားအဖြစ် ပုံနှိပ်ဖော်ပြထားသော function တောင်းဆိုချက်သည် ဖွဲ့စည်းပုံတကျ tool ခေါ်ယူမှုမဟုတ်သလို နမူနာများကလည်း ၎င်းကို လုပ်ဆောင်မည်မဟုတ်ပါ။

<details>
<summary><strong>🐍 Python</strong></summary>

**ကြိုတင်လိုအပ်ချက်များ:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**လုပ်ဆောင်ရန်:**
```bash
python foundry-local-tool-calling.py
```

> **ပြဿနာဖြေရှင်းခြင်း:** Windows တွင် output ကို redirect လုပ်ရာ၌ `UnicodeEncodeError`အမှားပေါ်လာပါက နမူနာကို မစတင်မီ PowerShell တွင် `$env:PYTHONIOENCODING = "utf-8"` ကို လုပ်ဆောင်ပါ။

**မျှော်မှန်းထားသော output:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**ကုဒ်ရှင်းလင်းချက်** (`python/foundry-local-tool-calling.py`):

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

**ကြိုတင်လိုအပ်ချက်များ:**
```bash
cd javascript
npm install
```

**လုပ်ဆောင်ရန်:**
```bash
node foundry-local-tool-calling.mjs
```

**မျှော်မှန်းထားသော output:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**ကုဒ်ရှင်းလင်းချက်** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK သည် မော်ဒယ်ကို ဖွင့်ပြီး local ဝန်ဆောင်မှုကို စတင်သည်။ နမူနာသည် `model.id` ကို `modelId` အဖြစ် helper တစ်ခုထံ ပေးပို့ပြီး၊ ထို helper သည် OpenAI SDK ကို အသုံးပြုကာ မက်ဆေ့ချ်များနှင့် tool သတ်မှတ်ချက်များကို ပို့ပေးသည်။

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

နမူနာ၏ ကျန်အပိုင်းသည် `assistantMessage.tool_calls`ကို စစ်ဆေးပြီး တောင်းဆိုထားသော local function တစ်ခုစီကို လုပ်ဆောင်ကာ ရလဒ်များကို မော်ဒယ်ထံ ပြန်ပို့သည်။ Output သည် မော်ဒယ်နှင့် လုပ်ဆောင်သည့်အကြိမ်အလိုက် ကွဲပြားနိုင်သည်။ နောက်ဆုံးအဖြေကို tool ရလဒ်နှင့် တိုက်စစ်ပါ။

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**ကြိုတင်လိုအပ်ချက်များ:**
```bash
cd csharp
dotnet restore
```

**လုပ်ဆောင်ရန်:**
```bash
dotnet run toolcall
```

**မျှော်မှန်းထားသော output:**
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

**ကုဒ်ရှင်းလင်းချက်** (`csharp/ToolCalling.cs`):

C# သည် tools သတ်မှတ်ရန် `ChatTool.CreateFunctionTool` helper ကို အသုံးပြုသည်။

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

### လေ့ကျင့်ခန်း ၄ — Tool ခေါ်ယူမှု စကားပြောစီးဆင်းမှု

မက်ဆေ့ချ်ဖွဲ့စည်းပုံကို နားလည်ခြင်းသည် အရေးကြီးသည်။ အောက်တွင် အဆင့်တိုင်းရှိ `messages` array ကို ပြသထားသည့် လုပ်ငန်းစဉ်အပြည့်အစုံကို တွေ့ရမည်။

**အဆင့် ၁ — ကနဦးတောင်းဆိုချက်:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**အဆင့် ၂ — မော်ဒယ်က tool_calls (အကြောင်းအရာမဟုတ်သော):**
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

**အဆင့် ၃ — Assistant မက်ဆေ့ချ်နှင့် tool ရလဒ်ကို သင်ပေါင်းထည့်ခြင်း:**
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

**အဆင့် ၄ — Tool ရလဒ်ကို အသုံးပြုပြီး မော်ဒယ်က နောက်ဆုံးအဖြေ ထုတ်ပေးခြင်း.**

> **အရေးကြီးသည်:** tool မက်ဆေ့ချ်ရှိ `tool_call_id` သည် tool ခေါ်ယူမှုမှ ရရှိသော `id` နှင့် ကိုက်ညီရမည်။ ဤနည်းဖြင့် မော်ဒယ်သည် ရလဒ်များကို တောင်းဆိုချက်များနှင့် ဆက်စပ်သိရှိနိုင်သည်။

---

### လေ့ကျင့်ခန်း ၅ — Tool ခေါ်ယူမှုများစွာ

မော်ဒယ်သည် တုံ့ပြန်ချက်တစ်ခုတည်းတွင် tool ခေါ်ယူမှုများစွာ တောင်းဆိုနိုင်သည်။ ခေါ်ယူမှုများစွာ ဖြစ်ပေါ်စေရန် အသုံးပြုသူမက်ဆေ့ချ်ကို ပြောင်းကြည့်ပါ။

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

မော်ဒယ်သည် `tool_calls` အတွက် တစ်ခုနှင့် `get_weather` အတွက် တစ်ခုဖြစ်သည့် `get_population`နှစ်ခုကို ပြန်ပေးနိုင်သည်။ နမူနာသည် ၎င်းတို့ကို loop ပတ်ပြီး ကိုင်တွယ်သော်လည်း မော်ဒယ်က ခေါ်ယူမှုနည်းနည်းသာ ရွေးချယ်ခြင်း သို့မဟုတ် တိုက်ရိုက်အဖြေပေးခြင်း ဖြစ်နိုင်သည်။

> **စမ်းကြည့်ပါ:** အသုံးပြုသူမက်ဆေ့ချ်ကို ပြင်ဆင်ပြီး နမူနာကို ထပ်မံလုပ်ဆောင်ပါ။ မော်ဒယ်က tools နှစ်ခုလုံးကို ခေါ်ယူသလား။

---

### လေ့ကျင့်ခန်း ၆ — ကိုယ်ပိုင် Tool တစ်ခု ထည့်ခြင်း

နမူနာတစ်ခုကို tool အသစ်တစ်ခုဖြင့် တိုးချဲ့ပါ။ ဥပမာ `get_time` tool တစ်ခု ထည့်ပါ။

1. Tool schema ကို သတ်မှတ်ပါ။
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

2. လုပ်ဆောင်မှု logic ကို ထည့်ပါ။
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Tool ကို `tools` array ထဲသို့ ထည့်ပြီး “တိုကျိုမှာ ဘယ်အချိန်ရှိပြီလဲ” ဟူသောမေးခွန်းဖြင့် စမ်းသပ်ပါ။

> **စိန်ခေါ်မှု:** တွက်ချက်မှုပြုလုပ်သည့် tool တစ်ခု ထည့်ပါ၊ ဥပမာ `convert_temperature` စင်တီဂရိတ်နှင့် ဖာရင်ဟိုက်အကြား ပြောင်းပေးသည့် tool။ “100°F ကို စင်တီဂရိတ်သို့ ပြောင်းပါ” ဟု စမ်းသပ်ပါ။

---

### လေ့ကျင့်ခန်း ၇ — Local tool ခေါ်ယူမှု client များကို နှိုင်းယှဉ်ခြင်း

Python နှင့် JavaScript နမူနာများသည် Foundry Local ၏ local REST endpoint နှင့်အတူ OpenAI SDK ကို အသုံးပြုသည်။ Foundry Local SDK တွင် HTTP client မလိုအပ်သော native session API လည်း ပါဝင်သည်။

နမူနာရှိ တောင်းဆိုချက်နှင့် tool ရလဒ် loop ကို JavaScript နမူနာနှင့် နှိုင်းယှဉ်ပါ။ [Foundry Local ဖြင့် tool ခေါ်ယူမှုကို အသုံးပြုခြင်း](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)။ နည်းလမ်းနှစ်ခုစလုံးတွင် သင့်အက်ပ်က တောင်းဆိုထားသော function ကို ကိုင်တွယ်ပြီး ၎င်း၏ရလဒ်ကို မော်ဒယ်ထံ ပြန်ပေးသည်။

---

### လေ့ကျင့်ခန်း ၈ — နားလည်ခြင်း tool_choice

ဤ `tool_choice` ပါရာမီတာက မော်ဒယ်သည် tools များကို မည်သို့အသုံးပြုသင့်ကြောင်း တောင်းဆိုသည်။

| တန်ဖိုး | အပြုအမူ |
|-------|-----------|
| `"auto"` | Tool ခေါ်ယူမလားကို မော်ဒယ်က ဆုံးဖြတ်သည် (မူလတန်ဖိုး) |
| `"none"` | Tools များ ပေးထားသော်လည်း မော်ဒယ်က ၎င်းတို့ကို ခေါ်ယူမည်မဟုတ်ပါ |
| `"required"` | အနည်းဆုံး tool ခေါ်ယူမှုတစ်ခု တောင်းဆိုသည် (အတတ်နိုင်ဆုံး) |
| `{"type": "function", "function": {"name": "get_weather"}}` | အမည်ပေးထားသော tool ကို တောင်းဆိုသည် (အတတ်နိုင်ဆုံး) |

Python နမူနာတွင် ရွေးချယ်မှုတစ်ခုစီကို စမ်းသပ်ပါ။

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **မှတ်ချက်:** မော်ဒယ်အလိုက် ပံ့ပိုးမှု ကွဲပြားသည်။ `"required"` နှင့် အမည်သတ်မှတ်ထားသော function ရွေးချယ်မှုများသည် အတတ်နိုင်ဆုံးသာဖြစ်သဖြင့် ၎င်းတို့ကို မလုပ်ဆောင်မီ tool ခေါ်ယူမှုများ ပါမပါ တုံ့ပြန်ချက်ကို အမြဲစစ်ဆေးပါ။

---

## အဖြစ်များသော ပြဿနာများ

| ပြဿနာ | ဖြေရှင်းနည်း |
|---------|----------|
| မော်ဒယ်က tools များကို လုံးဝမခေါ်ယူပါ | မော်ဒယ်၏ tool ခေါ်ယူနိုင်စွမ်းကို စစ်ဆေးပြီး သတ်မှတ်ထားသော tools များထဲမှ တစ်ခု လိုအပ်မည့် prompt ကို စမ်းသပ်ပါ။ |
| `tool_call_id` မကိုက်ညီမှု | အမြဲတမ်း `id` တန်ဖိုးကို hardcode လုပ်ထားသော တန်ဖိုးအစား tool ခေါ်ယူမှု တုံ့ပြန်ချက်မှ အသုံးပြုပါ |
| မော်ဒယ်က `arguments` | တွင် ပုံစံမမှန်သော JSON ကို ပြန်ပေးသည်။ မော်ဒယ်အသေးများသည် တစ်ခါတစ်ရံ မမှန်ကန်သော JSON ကို ထုတ်ပေးတတ်သည်။ `JSON.parse()` အတွင်းကို try/catch |
| မော်ဒယ်က မရှိသော tool တစ်ခုကို ခေါ်ယူသည် | သင့် `execute_tool` function တွင် မူလကိုင်တွယ်မှုတစ်ခု ထည့်ပါ |
| အဆုံးမရှိ tool ခေါ်ယူမှု loop | အကြိမ်အရေအတွက် အများဆုံးကို သတ်မှတ်ပါ (ဥပမာ ၅) ထိန်းချုပ်မရသော loop များကို ကာကွယ်ရန် |

---

## အဓိက မှတ်သားရန်များ

1. **Tool ခေါ်ယူခြင်းသည်** အဖြေခန့်မှန်းမည့်အစား function လုပ်ဆောင်ပေးရန် မော်ဒယ်များက တောင်းဆိုနိုင်စေသည်
2. မော်ဒယ်သည် **ကုဒ်ကို ဘယ်တော့မှ မလုပ်ဆောင်ပါ**; မည်သည့်အရာကို လုပ်ဆောင်မည်ကို သင့်အက်ပ်က ဆုံးဖြတ်သည်
3. Tools များကို **JSON Schema** အရာဝတ္ထုများအဖြစ် OpenAI function-calling format အတိုင်း သတ်မှတ်သည်
4. စကားပြောဆိုမှုတွင် **အလှည့်များစွာပါဝင်သော ပုံစံ**: အသုံးပြုသူ၊ ထို့နောက် assistant (tool_calls)၊ ထို့နောက် tool (ရလဒ်များ)၊ ထို့နောက် assistant ၏ (နောက်ဆုံးအဖြေ)
5. ရွေးချယ်ထားသော **မော်ဒယ်နှင့် မော်ဒယ်မျိုးကွဲသည် tool ခေါ်ယူမှုကို ပံ့ပိုးကြောင်း အမြဲစစ်ဆေးပါ**.
6. Tool ခေါ်ယူမှု တောင်းဆိုချက်များ ပို့ရန် OpenAI-compatible local endpoint သို့မဟုတ် SDK ၏ native session API ကို အသုံးပြုပါ

---

ဆက်လက်ဖတ်ရန် [အပိုင်း ၁၂៖ Zava Creative Writer အတွက် Web UI တည်ဆောက်ခြင်း](part12-zava-ui.md) multi-agent pipeline တွင် အချိန်နှင့်တစ်ပြေးညီ streaming ပါဝင်သော browser အခြေပြု ရှေ့မျက်နှာပြင်တစ်ခု ထည့်သွင်းရန်။

---

[← အပိုင်း ၁၀៖ စိတ်ကြိုက်မော်ဒယ်များ](part10-custom-models.md) | [အပိုင်း ၁၂៖ Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->