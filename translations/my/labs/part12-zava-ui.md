![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# အပိုင်း ၁၂: Zava Creative Writer အတွက် Web UI တည်ဆောက်ခြင်း

> **ရည်မှန်းချက်:** Zava Creative Writer တွင် browser အခြေပြု frontend ကို ထည့်သွင်းပြီး agent အခြေအနေပြ ဘေ့ချ်များနှင့် ဆောင်းပါးစာသားကို တိုက်ရိုက်ထုတ်လွှင့်ပြသကာ multi-agent pipeline လည်ပတ်မှုကို အချိန်နှင့်တစ်ပြေးညီ စောင့်ကြည့်နိုင်စေပါမည်။ အားလုံးကို local web server တစ်ခုတည်းမှ ဆောင်ရွက်ပေးပါမည်။

အပိုင်း [၇](part7-zava-creative-writer.md) တွင် Zava Creative Writer ကို **CLI အက်ပလီကေးရှင်း** (JavaScript၊ C#) နှင့် **headless API** (Python)အဖြစ် လေ့လာခဲ့သည်။ ဤလက်တွေ့ခန်းတွင် မျှဝေအသုံးပြုသည့် **vanilla HTML/CSS/JavaScript** frontend ကို backend တစ်ခုစီနှင့် ချိတ်ဆက်မည်ဖြစ်ပြီး အသုံးပြုသူများသည် terminal အစား browser မှတစ်ဆင့် pipeline နှင့် အပြန်အလှန်လုပ်ဆောင်နိုင်မည်ဖြစ်သည်။

---

## သင်ယူရမည့်အရာများ

| ရည်ရွယ်ချက် | ဖော်ပြချက် |
|-----------|-------------|
| backend မှ static ဖိုင်များ ပေးပို့ခြင်း | HTML/CSS/JS လမ်းညွှန်ကို သင်၏ API route နှင့်အတူ ချိတ်ဆက်ခြင်း |
| browser တွင် streaming NDJSON ကို အသုံးပြုခြင်း | Fetch API ကို အသုံးပြုပြီး `ReadableStream` လိုင်းခွဲထားသော JSON ကို ဖတ်ရှုခြင်း |
| Streaming message များ | backend များ၏ တိုးတက်မှုဆိုင်ရာ message များနှင့် ၎င်းတို့တွင် သိရှိထားသော ကွဲပြားချက်များကို နှိုင်းယှဉ်ခြင်း |
| တဖြည်းဖြည်း ပြောင်းလဲသည့် UI အပ်ဒိတ်များ | agent အခြေအနေပြ ဘေ့ချ်များကို အပ်ဒိတ်လုပ်ပြီး ဆောင်းပါးစာသားကို token တစ်ခုချင်း ထုတ်လွှင့်ပြသခြင်း |
| CLI အက်ပလီကေးရှင်းတွင် HTTP အလွှာ ထည့်သွင်းခြင်း | ရှိပြီးသား orchestrator logic ကို Express ပုံစံ server တစ်ခုဖြင့် ထုပ်ပိုးခြင်း (JS) သို့မဟုတ် ASP.NET Core minimal API (C#) |

---

## ဖွဲ့စည်းပုံ

UI သည် static ဖိုင်များအစုတစ်ခုတည်းဖြစ်ပြီး (`index.html`, `style.css`, `app.js`) backend သုံးခုလုံးက မျှဝေအသုံးပြုသည်။ backend တစ်ခုစီတွင် အောက်ပါ route နှစ်ခု တူညီစွာ ပါရှိသည်-

![Zava UI ဖွဲ့စည်းပုံ — backend သုံးခုနှင့် မျှဝေအသုံးပြုသော frontend](../../../images/part12-architecture.svg)

| Route | နည်းလမ်း | ရည်ရွယ်ချက် |
|-------|--------|---------|
| `/` | GET | static UI ကို ပေးပို့သည် |
| `/api/article` | POST | multi-agent pipeline ကို လုပ်ဆောင်ပြီး တိုးတက်မှုဆိုင်ရာ message များကို ထုတ်လွှင့်ပေးသည် |

frontend က JSON body တစ်ခု ပေးပို့ပြီး တုံ့ပြန်ချက်ကို လိုင်းခွဲထားသော JSON အဖြစ် ဖတ်ရှုသည် (NDJSON)။ ၎င်းသည် `type` အကွက်ကို အသုံးပြု၍ object ပါသော လိုင်းများကို လုပ်ဆောင်ကာ အခြား JSON လိုင်းများကို လျစ်လျူရှုသည်-

request body တွင် `research`, `products`နှင့် `assignment` string အကွက်များ ပါဝင်သည်။ backend များက response media type ကို `text/event-stream`ဟု သတ်မှတ်ထားသော်လည်း Server-Sent Events ပုံစံဘောင်ကို အသုံးမပြုပါ (`data:` လိုင်းများနှင့် လိုင်းလွတ်ခွဲခြားမှုများ).

Python backend သည် တိုးတက်မှုဆိုင်ရာ message တစ်ခုစီနှင့် နောက်ဆုံးအကဲဖြတ်မှု array ကို သီးခြား JSON လိုင်းတစ်ခုစီအဖြစ် ပေးပို့သည်။ backend သုံးခုသည် တူညီစွာ လုပ်ဆောင်ကြောင်း အတည်ပြုစစ်ဆေးထားခြင်း မရှိပါ။

| Message အမျိုးအစား | အဓိပ္ပာယ် |
|-------------|---------|
| `message` | အခြေအနေ အပ်ဒိတ် (ဥပမာ- "သုတေသီ agent လုပ်ငန်းကို စတင်နေသည်...") |
| `researcher` | သုတေသနရလဒ်များ အသင့်ဖြစ်ပါပြီ |
| `marketing` | ထုတ်ကုန်ရှာဖွေမှုရလဒ်များ အသင့်ဖြစ်ပါပြီ |
| `writer` | စာရေးသူ စတင်ခြင်း သို့မဟုတ် ပြီးဆုံးခြင်း (တွင် `{ start: true }` သို့မဟုတ် `{ complete: true }`) |
| `partial` | Writer ထံမှ ထုတ်လွှင့်လာသော token တစ်ခုတည်း (တွင် `{ text: "..." }`) |
| `editor` | တည်းဖြတ်သူ၏ ဆုံးဖြတ်ချက် အသင့်ဖြစ်ပါပြီ |
| `error` | တစ်ခုခု မှားယွင်းသွားသည် |

![browser အတွင်း Message အမျိုးအစားများကို လမ်းကြောင်းခွဲသတ်မှတ်ခြင်း](../../../images/part12-message-types.svg)

![ထုတ်လွှင့်မှု အစဉ် — Browser နှင့် Backend အကြား ဆက်သွယ်မှု](../../../images/part12-streaming-sequence.svg)

---

## လိုအပ်ချက်များ

- ပြီးမြောက်ထားရန် [အပိုင်း ၇: Zava Creative Writer](part7-zava-creative-writer.md)
- ပံ့ပိုးပေးထားသော Foundry Local ပလက်ဖောင်းတစ်ခု- Windows 11၊ ဗားရှင်း 24H2 (build 26100) သို့မဟုတ် နောက်ပိုင်း၊ သို့မဟုတ် macOS/ပံ့ပိုးပေးထားသော ဗိသုကာစနစ်ပေါ်ရှိ Linux။ ပလက်ဖောင်းအသေးစိတ်ကို [Foundry Local SDK ကိုးကားချက်](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) တွင် ကြည့်ပါ။
- သင်လုပ်ဆောင်မည့် backend အတွက် runtime- **Python 3.11–3.14**, **Node.js 22 သို့မဟုတ် နောက်ပိုင်း**, သို့မဟုတ် **.NET 10 SDK**.
- အင်တာနက်အသုံးပြုခွင့်နှင့် ပထမဆုံးအကြိမ် လုပ်ဆောင်ရန် လုံလောက်သော disk နေရာ။ backend တစ်ခုစီသည် SDK ကို အသုံးပြု၍ `phi-3.5-mini` cache ထဲတွင် မရှိသေးပါက ဒေါင်းလုဒ်လုပ်မည်။ Foundry Local CLI ကို ထည့်သွင်းရန် သို့မဟုတ် model ကို ကြိုတင်ဒေါင်းလုဒ်လုပ်ရန် မလိုအပ်ပါ။
- ခေတ်မီ web browser တစ်ခု (Chrome၊ Edge၊ Firefox သို့မဟုတ် Safari)

---

## မျှဝေအသုံးပြုသော UI

backend code တစ်ခုခုကို မပြင်ဆင်မီ၊ ဘာသာစကားလမ်းကြောင်း သုံးခုလုံးတွင် အသုံးပြုမည့် frontend ကို အရင်လေ့လာကြည့်ပါ။ ဖိုင်များသည် `zava-creative-writer-local/ui/`:

| ဖိုင် | ရည်ရွယ်ချက် |
|------|---------|
| `index.html` | စာမျက်နှာ အပြင်အဆင်- ထည့်သွင်းမှုပုံစံ၊ agent အခြေအနေပြ ဘေ့ချ်များ၊ ဆောင်းပါးအထွက်ဧရိယာနှင့် ခေါက်သိမ်းနိုင်သော အသေးစိတ်အကန့်များ |
| `style.css` | အခြေအနေပြ ဘေ့ချ်အရောင်များကို အနည်းဆုံးပုံစံဖြင့် သတ်မှတ်ထားသည် (စောင့်ဆိုင်းနေ၊ လုပ်ဆောင်နေ၊ ပြီးပြီ၊ အမှား) |
| `app.js` | Fetch ခေါ်ဆိုမှု၊ `ReadableStream` လိုင်းဖတ်စက်နှင့် DOM အပ်ဒိတ် logic |

> **အကြံပြုချက်:** ကို `index.html` အပြင်အဆင်ကို အစမ်းကြည့်ရန် browser တွင် တိုက်ရိုက်ဖွင့်ပါ။ backend မရှိသေးသဖြင့် အလုပ်လုပ်မည်မဟုတ်သော်လည်း ဖွဲ့စည်းပုံကို မြင်နိုင်ပါသည်။

### Stream Reader အလုပ်လုပ်ပုံ

အောက်ပါ `app.js` မှ ကောက်နုတ်ချက်သည် response body ကို chunk တစ်ခုချင်း ဖတ်ရှုပြီး newline နေရာများတွင် ခွဲပေးသည်-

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

ဖတ်ရှုထားသော message တစ်ခုစီကို `handleMessage()`ထံသို့ ပို့ပေးပြီး၊ ၎င်းက `msg.type`အပေါ်မူတည်၍ သက်ဆိုင်ရာ DOM element ကို အပ်ဒိတ်လုပ်သည်။ stream ပြီးသွားသည့်အခါ ကျန်ရှိသော buffer ကို ကိုင်တွယ်ပုံကို ကြည့်ရန် `app.js` တွင် လုပ်ဆောင်ချက်အပြည့်အစုံကို ဖတ်ပါ။

---

## လက်တွေ့လုပ်ဆောင်ရန်များ

### လေ့ကျင့်ခန်း ၁: Python Backend ကို UI နှင့်အတူ လုပ်ဆောင်ခြင်း

Python (FastAPI) ဗားရှင်းတွင် streaming API endpoint ပါဝင်ပြီးဖြစ်သည်။ ပြောင်းလဲရန် တစ်ခုတည်းမှာ `ui/` လမ်းညွှန်ကို static ဖိုင်များအဖြစ် ချိတ်ဆက်ခြင်းဖြစ်သည်။

**1.1** Python API လမ်းညွှန်သို့ သွားပြီး dependency များကို ထည့်သွင်းပါ-

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** server ကို စတင်ပါ-

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** browser တွင် `http://localhost:8000`ကို ဖွင့်ပါ။ စာသားထည့်ရန် အကွက်သုံးခုနှင့် "ဆောင်းပါးဖန်တီးရန်" ခလုတ်ပါရှိသော Zava Creative Writer UI ကို မြင်ရပါမည်။

**1.4** ကို နှိပ်ပြီး **ဆောင်းပါးဖန်တီးရန်** မူရင်းတန်ဖိုးများကို အသုံးပြုပါ။ agent အခြေအနေပြောင်းလဲမှုများနှင့် အထွက်အကန့်ရှိ ဆောင်းပါးစာသားကို စောင့်ကြည့်ပါ။ တည်းဖြတ်သူက ပြင်ဆင်ရန် တောင်းဆိုပါက စာရေးသူနှင့် တည်းဖြတ်သူတို့ ပြန်လည်လုပ်ဆောင်မည်ဖြစ်သည်။

တည်းဖြတ်သူက မမှန်ကန်သော JSON သို့မဟုတ် မသိရှိထားသော ဆုံးဖြတ်ချက်တစ်ခုကို ပြန်ပေးပါက backend သည် ဆောင်းပါးကို အတည်ပြုပြီးပြီဟု မယူဆဘဲ အမှားတစ်ခု ပေးပို့သည်။

> **ပြဿနာဖြေရှင်းခြင်း:** စာမျက်နှာတွင် UI အစား JSON တုံ့ပြန်ချက်ကို ပြသနေပါက static ဖိုင်များကို ချိတ်ဆက်ပေးသည့် အပ်ဒိတ်လုပ်ထားသော `main.py` ကို သင် လုပ်ဆောင်နေကြောင်း စစ်ဆေးပါ။ `/api/article` endpoint သည် မူလလမ်းကြောင်းအတိုင်း အလုပ်လုပ်နေဆဲဖြစ်ပြီး static ဖိုင် mount က အခြား route အားလုံးတွင် UI ကို ပေးပို့သည်။

**အလုပ်လုပ်ပုံ:** အပ်ဒိတ်လုပ်ထားသော `main.py` သည် အောက်ဆုံးတွင် စာကြောင်းတစ်ကြောင်းသာ ထည့်ထားသည်-

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

၎င်းက `zava-creative-writer-local/ui/` မှ ဖိုင်အားလုံးကို static asset အဖြစ် ပေးပို့ပြီး `index.html` ကို မူရင်းစာရွက်စာတမ်းအဖြစ် အသုံးပြုသည်။ `/api/article` POST route ကို static mount မလုပ်မီ မှတ်ပုံတင်ထားသောကြောင့် ၎င်းကို ဦးစားပေးလုပ်ဆောင်သည်။

---

### လေ့ကျင့်ခန်း ၂: JavaScript ဗားရှင်းတွင် Web Server ထည့်သွင်းခြင်း

JavaScript ဗားရှင်းသည် လက်ရှိတွင် CLI အက်ပလီကေးရှင်းတစ်ခုဖြစ်သည် (`main.mjs`)။ ဖိုင်အသစ် `server.mjs`သည် တူညီသော agent module များကို HTTP server နောက်ကွယ်တွင် ထုပ်ပိုးပြီး မျှဝေထားသော UI ကို ပေးပို့သည်။

**2.1** JavaScript လမ်းညွှန်သို့ သွားပြီး dependency များကို ထည့်သွင်းပါ-

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** web server ကို စတင်ပါ-

```bash
node server.mjs
```

```powershell
node server.mjs
```

အောက်ပါအတိုင်း မြင်ရပါမည်-

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** ကို browser တွင်ဖွင့်ပြီး `http://localhost:3000` ကို နှိပ်ပါ **ဆောင်းပါးဖန်တီးရန်**. JavaScript backend သည် တူညီသော UI ကို ပေးပို့သည်။ ၎င်း၏ အခြေအနေဆိုင်ရာ message များကို Python backend နှင့် နှိုင်းယှဉ်ပါ။

**ကုဒ်ကို လေ့လာပါ:** ကို ဖွင့်ပြီး အဓိကပုံစံများကို မှတ်သားပါ- `server.mjs` အောက်ပါ အဓိကပုံစံများကို မှတ်သားပါ-

- **Static ဖိုင် ပေးပို့ခြင်း** သည် Node.js တွင် ပါဝင်ပြီးသား `http`, `fs`နှင့် `path` module များကို အသုံးပြုထားပြီး ပြင်ပ framework မလိုအပ်ပါ။
- **လမ်းကြောင်းဖြတ်ကျော်မှု ကာကွယ်ခြင်း** တောင်းဆိုထားသော လမ်းကြောင်းကို ပုံမှန်ပုံစံပြောင်းပြီး ၎င်းသည် `ui/` လမ်းညွှန်အတွင်းတွင်သာ ရှိကြောင်း စစ်ဆေးသည်။
- **NDJSON ထုတ်လွှင့်ခြင်း** သည် object တစ်ခုစီကို serialize လုပ်ကာ အတွင်းရှိ newline များကို ဖယ်ရှားပြီး အဆုံးတွင် newline တစ်ခု ထည့်ပေးသော `sendLine()` helper ကို အသုံးပြုသည်။
- **Agent များကို စီစဉ်လုပ်ဆောင်ခြင်း** ရှိပြီးသား `researcher.mjs`, `product.mjs`, `writer.mjs`နှင့် `editor.mjs` module များကို မပြောင်းလဲဘဲ ပြန်လည်အသုံးပြုသည်။

<details>
<summary>server.mjs မှ အဓိက ကောက်နုတ်ချက်</summary>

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

### လေ့ကျင့်ခန်း ၃: C# ဗားရှင်းတွင် Minimal API ထည့်သွင်းခြင်း

C# ဗားရှင်းသည် လက်ရှိတွင် console အက်ပလီကေးရှင်းတစ်ခုဖြစ်သည်။ ပရောဂျက်အသစ် `csharp-web`သည် pipeline တစ်ခုတည်းကို web service အဖြစ် ဖော်ထုတ်ရန် ASP.NET Core minimal API များကို အသုံးပြုသည်။

**3.1** C# web ပရောဂျက်လမ်းညွှန်သို့ သွားပြီး package များကို restore လုပ်ပါ-

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** web server ကို လုပ်ဆောင်ပါ-

```bash
dotnet run
```

```powershell
dotnet run
```

အောက်ပါအတိုင်း မြင်ရပါမည်-

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** ကို browser တွင်ဖွင့်ပြီး `http://localhost:5000` ကို နှိပ်ပါ **ဆောင်းပါးဖန်တီးရန်**.

**ကုဒ်ကို လေ့လာပါ:** ကို `Program.cs` လမ်းညွှန်အတွင်းတွင် ဖွင့်ပြီး `csharp-web` အောက်ပါအချက်များကို မှတ်သားပါ-

- ပရောဂျက်ဖိုင်တွင် `Microsoft.NET.Sdk.Web` အစား `Microsoft.NET.Sdk`ကို အသုံးပြုထားပြီး ASP.NET Core အထောက်အပံ့ကို ထည့်သွင်းပေးသည်။
- Static ဖိုင်များကို `UseDefaultFiles` မှတစ်ဆင့် ပေးပို့ပြီး `UseStaticFiles` ကို မျှဝေထားသော `ui/` လမ်းညွှန်သို့ ညွှန်ထားသည်။
- သည် `/api/article` endpoint သည် NDJSON လိုင်းများကို တိုက်ရိုက်ရေးသားပြီး `HttpContext.Response` သို့ ပို့ကာ အချိန်နှင့်တစ်ပြေးညီ ထုတ်လွှင့်နိုင်ရန် လိုင်းတစ်ခုစီပြီးတိုင်း flush လုပ်သည်။
- agent logic အားလုံး (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) သည် console ဗားရှင်းနှင့် တူညီသည်။

<details>
<summary>csharp-web မှ အဓိက ကောက်နုတ်ချက်/Program.cs</summary>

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

### လေ့ကျင့်ခန်း ၄: Agent အခြေအနေပြ ဘေ့ချ်များကို လေ့လာခြင်း

UI ကို လေ့လာပြီးသည့်အခါ frontend က အခြေအနေပြ ဘေ့ချ်များကို မည်သို့အပ်ဒိတ်လုပ်သည်ကို ကြည့်ပါ။ အမှန်တကယ်တိုးတက်မှုသည် backend၊ model နှင့် stream တို့ အောင်မြင်စွာ ပြီးဆုံးမှုအပေါ် မူတည်သည်။

**4.1** ကို ဖွင့်ပါ `zava-creative-writer-local/ui/app.js` သင်၏ editor တွင်။

**4.2** လုပ်ဆောင်ချက်ကို ရှာပြီး `handleMessage()` message အမျိုးအစားများကို DOM အပ်ဒိတ်များသို့ မည်သို့ ချိတ်ဆက်ထားသည်ကို သတိပြုပါ-

| Message အမျိုးအစား | UI လုပ်ဆောင်ချက် |
|-------------|-----------|
| `message` "researcher" ပါဝင်သော | Researcher ဘေ့ချ်ကို "လုပ်ဆောင်နေသည်" ဟု သတ်မှတ်သည် |
| `researcher` | Researcher ဘေ့ချ်ကို "ပြီးပြီ" ဟု သတ်မှတ်ပြီး Research Results အကန့်တွင် ရလဒ်များကို ဖြည့်သွင်းသည် |
| `marketing` | Product Search ဘေ့ချ်ကို "ပြီးပြီ" ဟု သတ်မှတ်ပြီး Product Matches အကန့်တွင် ရလဒ်များကို ဖြည့်သွင်းသည် |
| `writer` ပါဝင်သော `data.start` | Writer ဘေ့ချ်ကို "လုပ်ဆောင်နေသည်" ဟု သတ်မှတ်ပြီး ဆောင်းပါးအထွက်ကို ရှင်းလင်းသည် |
| `partial` | token စာသားကို ဆောင်းပါးအထွက်သို့ ထပ်ဖြည့်သည် |
| `writer` ပါဝင်သော `data.complete` | Writer ဘေ့ချ်ကို "ပြီးပြီ" ဟု သတ်မှတ်သည် |
| `editor` | Editor ဘေ့ချ်ကို "ပြီးပြီ" ဟု သတ်မှတ်ပြီး Editor Feedback အကန့်တွင် အကြောင်းပြန်ချက်ကို ဖြည့်သွင်းသည် |

**4.3** agent တစ်ခုစီ ထုတ်ပေးခဲ့သော raw JSON ကို စစ်ဆေးရန် ဆောင်းပါးအောက်ရှိ ခေါက်သိမ်းနိုင်သော "Research Results"၊ "Product Matches" နှင့် "Editor Feedback" အကန့်များကို ဖွင့်ပါ။

---

### လေ့ကျင့်ခန်း ၅: UI ကို စိတ်ကြိုက်ပြင်ဆင်ခြင်း (ထပ်ဆောင်းစိန်ခေါ်မှု)

အောက်ပါပြင်ဆင်မှုများထဲမှ တစ်ခု သို့မဟုတ် တစ်ခုထက်ပို၍ စမ်းကြည့်ပါ-

**၅.၁ စကားလုံးအရေအတွက် ထည့်သွင်းခြင်း.** Writer ပြီးဆုံးပြီးနောက် အထွက်အကန့်အောက်တွင် ဆောင်းပါး၏ စကားလုံးအရေအတွက်ကို ပြသပါ။ ၎င်းကို `handleMessage` တွင် `type === "writer"` နှင့် `data.complete` တို့ true ဖြစ်သည့်အခါ တွက်ချက်နိုင်ပါသည်-

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**၅.၂ ပြန်လည်ကြိုးစားမှု အညွှန်း ထည့်သွင်းခြင်း.** တည်းဖြတ်သူက ပြင်ဆင်ရန် တောင်းဆိုသည့်အခါ pipeline သည် ပြန်လည်လုပ်ဆောင်သည်။ အခြေအနေအကန့်တွင် "ပြင်ဆင်မှု ၁" သို့မဟုတ် "ပြင်ဆင်မှု ၂" ဘန်နာကို ပြသပါ။ `message` "Revision" ပါဝင်သော အမျိုးအစားကို နားထောင်ပြီး DOM element အသစ်တစ်ခုကို အပ်ဒိတ်လုပ်ပါ။

**၅.၃ အမှောင်ပုံစံ.** ခလုတ်တစ်ခုနှင့် `.dark` class ကို `<body>`တွင် ထည့်ပါ။ နောက်ခံ၊ စာသားနှင့် အကန့်အရောင်များကို `style.css` တွင် `body.dark` selector တစ်ခုဖြင့် အစားထိုးသတ်မှတ်ပါ။

---

## အနှစ်ချုပ်

| သင်လုပ်ဆောင်ခဲ့သည့်အရာ | လုပ်ဆောင်ပုံ |
|-------------|-----|
| Python backend မှ UI ကို ပေးပို့ခဲ့သည် | FastAPI တွင် `ui/` လမ်းညွှန်ကို `StaticFiles` ဖြင့် ချိတ်ဆက်ခဲ့သည် |
| JavaScript ဗားရှင်းတွင် HTTP server ထည့်သွင်းခဲ့သည် | Node.js ၏ ပါဝင်ပြီးသား `server.mjs` ကို အသုံးပြု၍ `http` module ဖြင့် ဖန်တီးခဲ့သည် |
| C အတွက် web API တစ်ခုကို ထည့်သွင်းခဲ့သည်# မူကွဲ | ASP.NET Core minimal APIs ဖြင့် `csharp-web` ပရောဂျက်အသစ်တစ်ခုကို ဖန်တီးခဲ့သည် |
| ဘရောက်ဇာတွင် NDJSON streaming ကို အသုံးပြုခဲ့သည် | အသုံးပြုရာတွင် `fetch()` ကို `ReadableStream` နှင့် JSON ကို တစ်ကြောင်းချင်းစီ ခွဲခြမ်းစိတ်ဖြာခြင်းကိုလည်း အသုံးပြုခဲ့သည် |
| UI ကို အချိန်နှင့်တစ်ပြေးညီ အပ်ဒိတ်လုပ်ခဲ့သည် | မက်ဆေ့ချ်အမျိုးအစားများကို DOM အပ်ဒိတ်များအဖြစ် (ဘက်ဂျ်များ၊ စာသား၊ ခေါက်သိမ်းနိုင်သော အကန့်များအဖြစ်) |

---

## အဓိက မှတ်သားစရာများ

1. တစ်ခုဖြစ်သော **မျှဝေသုံးစွဲနိုင်သည့် static front end** သည် တူညီသော streaming protocol ကို ပံ့ပိုးသည့် မည်သည့် backend နှင့်မဆို အလုပ်လုပ်နိုင်ပြီး OpenAI-compatible API ပုံစံ၏ တန်ဖိုးကို ပိုမိုထင်ရှားစေသည်။
2. **လိုင်းအသစ်ဖြင့် ခွဲထားသော JSON (NDJSON)** သည် ဘရောက်ဇာ၏ `ReadableStream` API နှင့် မူလအတိုင်း အဆင်ပြေစွာ အလုပ်လုပ်သည့် ရိုးရှင်းသော streaming ဖော်မတ်တစ်ခုဖြစ်သည်။
3. ဤ **Python မူကွဲ** သည် FastAPI endpoint တစ်ခု ရှိပြီးသားဖြစ်သောကြောင့် အပြောင်းအလဲ အနည်းဆုံး လိုအပ်ခဲ့သည်။ JavaScript နှင့် C# မူကွဲများအတွက်မူ ပါးလွှာသော HTTP wrapper တစ်ခု လိုအပ်ခဲ့သည်။
4. UI ကို **ရိုးရိုး HTML/CSS/JS** အဖြစ်ထားခြင်းဖြင့် build tools၊ framework မှီခိုမှုများနှင့် workshop သင်ယူသူများအတွက် ထပ်ဆင့်ရှုပ်ထွေးမှုများကို ရှောင်ရှားနိုင်သည်။
5. တူညီသော agent module များကို (Researcher၊ Product၊ Writer၊ Editor) မပြောင်းလဲဘဲ ပြန်လည်အသုံးပြုထားပြီး transport layer ကိုသာ ပြောင်းလဲထားသည်။

---

## ဆက်လက်ဖတ်ရှုရန်

| အရင်းအမြစ် | လင့်ခ် |
|----------|------|
| MDN: Readable Streams ကို အသုံးပြုခြင်း | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI Static Files | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core Static Files | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON သတ်မှတ်ချက် | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

ဆက်လက်ပြီး [အပိုင်း 13: Workshop ပြီးဆုံးပါပြီ](part13-workshop-complete.md) ဤ workshop တစ်လျှောက် သင်တည်ဆောက်ခဲ့သမျှအားလုံး၏ အကျဉ်းချုပ်ကို ဖတ်ရှုရန်။

---

[← အပိုင်း 11: Tool Calling](part11-tool-calling.md) | [အပိုင်း 13: Workshop ပြီးဆုံးပါပြီ →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->