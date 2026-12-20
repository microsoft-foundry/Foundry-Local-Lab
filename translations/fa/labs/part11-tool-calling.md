![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# بخش ۱۱: فراخوانی ابزار با مدل‌های محلی

> **هدف:** فعال‌سازی مدل محلی برای فراخوانی توابع خارجی (ابزارها) تا بتواند داده‌های لحظه‌ای را بازیابی کند، محاسبات انجام دهد یا با APIها تعامل کند؛ همه این‌ها به‌صورت خصوصی روی دستگاه شما اجرا می‌شوند.

## فراخوانی ابزار چیست؟

فراخوانی ابزار (که با نام **فراخوانی تابع**) نیز شناخته می‌شود، به مدل زبانی امکان می‌دهد درخواست اجرای توابعی را مطرح کند که شما تعریف کرده‌اید. مدل به‌جای حدس‌زدن پاسخ، تشخیص می‌دهد که چه زمانی یک ابزار می‌تواند مفید باشد و درخواستی ساختاریافته برمی‌گرداند تا کد شما آن را اجرا کند. برنامه شما تابع را اجرا می‌کند، نتیجه را برمی‌گرداند و مدل آن اطلاعات را در پاسخ نهایی خود لحاظ می‌کند.

![جریان فراخوانی ابزار](../../../images/tool-calling-flow.svg)

این الگو برای ساخت عامل‌هایی که می‌توانند کارهای زیر را انجام دهند ضروری است:

- **جست‌وجوی داده‌های زنده** (آب‌وهوا، قیمت سهام، پرس‌وجوهای پایگاه داده)
- **انجام محاسبات دقیق** (ریاضی، تبدیل واحدها)
- **انجام دادن کارها** (ارسال ایمیل، ایجاد تیکت، به‌روزرسانی سوابق)
- **دسترسی به سامانه‌های خصوصی** (APIهای داخلی، سیستم‌های فایل)

---

## نحوه کار فراخوانی ابزار

جریان فراخوانی ابزار چهار مرحله دارد:

| مرحله | چه اتفاقی می‌افتد |
|-------|-------------|
| **۱. تعریف ابزارها** | توابع موجود را با استفاده از JSON Schema توصیف می‌کنید — نام، شرح و پارامترها |
| **۲. تصمیم‌گیری مدل** | مدل پیام شما را همراه با تعریف ابزارها دریافت می‌کند. اگر ابزاری مفید باشد، به‌جای پاسخ متنی، یک `tool_calls` پاسخ برمی‌گرداند |
| **۳. اجرای محلی** | کد شما فراخوانی ابزار را تجزیه می‌کند، تابع را اجرا می‌کند و نتیجه را جمع‌آوری می‌کند |
| **۴. پاسخ نهایی** | نتیجه ابزار را به مدل برمی‌گردانید تا پاسخ نهایی خود را تولید کند |

> **نکته کلیدی:** مدل هرگز کد را اجرا نمی‌کند. فقط *درخواست می‌کند* که ابزاری فراخوانی شود. برنامه شما تصمیم می‌گیرد که این درخواست را بپذیرد یا نه — بنابراین کنترل کامل در دست شماست.

---

## کدام مدل‌ها از فراخوانی ابزار پشتیبانی می‌کنند؟

همه مدل‌ها از فراخوانی ابزار پشتیبانی نمی‌کنند. کاتالوگ شامل مدل‌هایی مانند `qwen2.5-0.5b`, `qwen3-0.6b` و `phi-4-mini` است که این قابلیت را دارند. دسترس‌پذیری، قابلیت‌ها و اندازه‌های دانلود ممکن است بر اساس گونه مدل متفاوت باشند و با به‌روزرسانی کاتالوگ تغییر کنند.

مدلی را که قصد استفاده از آن را دارید بررسی کنید:

```bash
foundry model info qwen2.5-0.5b -o json
```

به‌دنبال `supportsToolCalling` بگردید و گونه انتخاب‌شده را پیش از اجرای نمونه بررسی کنید. این آزمایشگاه از `qwen2.5-0.5b`استفاده می‌کند؛ با این حال، حتی یک مدل پشتیبانی‌شده هم ممکن است فراخوانی ابزاری غیرمنتظره تولید کند یا تصمیم بگیرد ابزاری را فراخوانی نکند.

---

## اهداف یادگیری

در پایان این آزمایشگاه می‌توانید:

- الگوی فراخوانی ابزار و اهمیت آن برای عامل‌های هوش مصنوعی را توضیح دهید
- طرح‌واره‌های ابزار را با قالب فراخوانی تابع OpenAI تعریف کنید
- جریان گفت‌وگوی چندمرحله‌ای فراخوانی ابزار را مدیریت کنید
- فراخوانی‌های ابزار را به‌صورت محلی اجرا کنید و نتایج را به مدل برگردانید
- مدل مناسب را برای سناریوهای فراخوانی ابزار انتخاب کنید

---

## پیش‌نیازها

| نیازمندی | جزئیات |
|-------------|---------|
| **رابط خط فرمان Foundry Local** | نصب‌شده و روی `PATH` ([بخش ۱](part1-getting-started.md)) |
| **کیت توسعه نرم‌افزار Foundry Local** | Python، JavaScript یا C# کیت توسعه نرم‌افزار نصب‌شده ([بخش ۲](part2-foundry-local-sdk.md)) |
| **مدلی با قابلیت فراخوانی ابزار** | qwen2.5-0.5b (به‌طور خودکار دانلود می‌شود) |

---

## تمرین‌ها

### تمرین ۱ — درک جریان فراخوانی ابزار

پیش از نوشتن کد، این نمودار توالی را بررسی کنید:

![نمودار توالی فراخوانی ابزار](../../../images/tool-calling-sequence.svg)

**نکات کلیدی:**

1. ابزارها را از پیش و به‌صورت اشیای JSON Schema تعریف می‌کنید
2. پاسخ مدل شامل `tool_calls` است، نه محتوای متنی معمولی
3. هر فراخوانی ابزار یک `id` منحصربه‌فرد دارد که هنگام برگرداندن نتایج باید به آن ارجاع دهید
4. مدل همه پیام‌های پیشین را می‌بیند *به‌علاوه* نتایج ابزار را هنگام تولید پاسخ نهایی
5. ممکن است در یک پاسخ چند فراخوانی ابزار انجام شود

> **بحث:** چرا مدل به‌جای اجرای مستقیم توابع، فراخوانی ابزار را برمی‌گرداند؟ این کار چه مزایای امنیتی‌ای دارد؟

---

### تمرین ۲ — تعریف طرح‌واره‌های ابزار

ابزارها با قالب استاندارد فراخوانی تابع OpenAI تعریف می‌شوند. هر ابزار به موارد زیر نیاز دارد:

- **`type`**: همیشه `"function"`
- **`function.name`**: نامی گویا برای تابع (برای نمونه، `get_weather`)
- **`function.description`**: شرحی روشن — مدل از آن برای تصمیم‌گیری درباره زمان فراخوانی ابزار استفاده می‌کند
- **`function.parameters`**: یک شیء JSON Schema که آرگومان‌های مورد انتظار را توصیف کند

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

> **بهترین روش‌ها برای شرح ابزارها:**
> - دقیق باشید: «دریافت وضعیت آب‌وهوای فعلی یک شهر مشخص» بهتر از «دریافت آب‌وهوا» است
> - پارامترها را روشن توصیف کنید: مدل این شرح‌ها را می‌خواند تا مقادیر مناسب را تعیین کند
> - پارامترهای الزامی و اختیاری را مشخص کنید — این کار به مدل کمک می‌کند تصمیم بگیرد چه چیزی را بپرسد

---

### تمرین ۳ — اجرای نمونه‌های فراخوانی ابزار

هر نمونه زبانی دو ابزار تعریف می‌کند (`get_weather` و `get_population`)، پرسشی می‌فرستد که ممکن است استفاده از ابزار را برانگیزد، هر ابزار درخواستی را به‌صورت محلی اجرا می‌کند و نتیجه را برای پاسخ نهایی برمی‌گرداند.

ابزارهای نمونه **داده‌های شبیه‌سازی‌شده**: وضعیت آب‌وهوا به‌صورت ثابت در کد تعریف شده و مقادیر جمعیت از یک جدول جست‌وجوی کوچک می‌آیند. این ابزارها به سرویس آب‌وهوا وصل نمی‌شوند و اطلاعات زنده را بازیابی نمی‌کنند. مدل ممکن است از استفاده از ابزار صرف‌نظر کند، پاسخ خالی برگرداند یا پاسخ نهایی نادرستی بدهد؛ بنابراین پاسخ آن را با نتیجه ابزار نمایش‌داده‌شده مقایسه کنید. درخواستی که برای تابع به‌صورت متن معمولی چاپ شود، فراخوانی ساختاریافته ابزار نیست و در نمونه‌ها اجرا نمی‌شود.

<details>
<summary><strong>🐍 Python</strong></summary>

**پیش‌نیازها:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**اجرا:**
```bash
python foundry-local-tool-calling.py
```

> **عیب‌یابی:** در Windows، اگر خروجی هدایت‌شده خطای `UnicodeEncodeError`ایجاد کرد، پیش از شروع نمونه، `$env:PYTHONIOENCODING = "utf-8"` را در PowerShell اجرا کنید.

**خروجی مورد انتظار:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**مرور کد** (`python/foundry-local-tool-calling.py`):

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

**پیش‌نیازها:**
```bash
cd javascript
npm install
```

**اجرا:**
```bash
node foundry-local-tool-calling.mjs
```

**خروجی مورد انتظار:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**مرور کد** (`javascript/foundry-local-tool-calling.mjs`):

کیت توسعه نرم‌افزار Foundry Local مدل را بارگیری می‌کند و سرویس محلی را راه‌اندازی می‌کند. نمونه، `model.id` را به‌عنوان `modelId` به یک تابع کمکی می‌دهد که از OpenAI SDK برای ارسال پیام‌ها و تعریف ابزارها استفاده می‌کند:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

بخش باقی‌مانده نمونه، `assistantMessage.tool_calls`را بررسی می‌کند، هر تابع محلی درخواستی را اجرا می‌کند و نتایج را به مدل برمی‌گرداند. خروجی بر اساس مدل و اجرای برنامه متفاوت است؛ پاسخ نهایی را با نتیجه ابزار بررسی کنید.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**پیش‌نیازها:**
```bash
cd csharp
dotnet restore
```

**اجرا:**
```bash
dotnet run toolcall
```

**خروجی مورد انتظار:**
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

**مرور کد** (`csharp/ToolCalling.cs`):

C# از تابع کمکی `ChatTool.CreateFunctionTool` برای تعریف ابزارها استفاده می‌کند:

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

### تمرین ۴ — جریان گفت‌وگوی فراخوانی ابزار

درک ساختار پیام‌ها اهمیت اساسی دارد. در ادامه، جریان کامل را می‌بینید که `messages` آرایه را در هر مرحله نشان می‌دهد:

**مرحله ۱ — درخواست اولیه:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**مرحله ۲ — پاسخ مدل با tool_calls (نه محتوا):**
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

**مرحله ۳ — افزودن پیام دستیار و نتیجه ابزار:**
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

**مرحله ۴ — تولید پاسخ نهایی توسط مدل با استفاده از نتیجه ابزار.**

> **مهم:** مقدار `tool_call_id` در پیام ابزار باید با مقدار `id` فراخوانی ابزار مطابقت داشته باشد. این‌گونه مدل نتایج را به درخواست‌ها مرتبط می‌کند.

---

### تمرین ۵ — چند فراخوانی ابزار

مدل می‌تواند در یک پاسخ، چند فراخوانی ابزار درخواست کند. پیام کاربر را تغییر دهید تا چند فراخوانی را برانگیزد:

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

ممکن است مدل دو مورد `tool_calls` برگرداند — یکی برای `get_weather` و دیگری برای `get_population`. نمونه با حلقه‌زدن روی فراخوانی‌ها، چند مورد را مدیریت می‌کند؛ اما ممکن است مدل تعداد کمتری انتخاب کند یا مستقیماً پاسخ دهد.

> **امتحان کنید:** پیام کاربر را تغییر دهید و نمونه را دوباره اجرا کنید. آیا مدل هر دو ابزار را فراخوانی می‌کند؟

---

### تمرین ۶ — افزودن ابزار خودتان

یکی از نمونه‌ها را با ابزار جدیدی گسترش دهید. برای مثال، یک ابزار `get_time` اضافه کنید:

1. طرح‌واره ابزار را تعریف کنید:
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

2. منطق اجرا را اضافه کنید:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. ابزار را به آرایه `tools` اضافه کنید و با این پرسش آزمایش کنید: «در توکیو ساعت چند است؟»

> **چالش:** ابزاری اضافه کنید که محاسبه‌ای انجام دهد؛ مثلاً ابزاری `convert_temperature` که دما را بین سلسیوس و فارنهایت تبدیل کند. آن را با این پرسش آزمایش کنید: «۱۰۰°F را به سلسیوس تبدیل کن.»

---

### تمرین ۷ — مقایسه کلاینت‌های محلی فراخوانی ابزار

نمونه‌های Python و JavaScript از OpenAI SDK همراه با نقطه پایانی REST محلی Foundry Local استفاده می‌کنند. کیت توسعه نرم‌افزار Foundry Local همچنین یک API نشست بومی ارائه می‌دهد که به کلاینت HTTP نیاز ندارد.

حلقه درخواست و نتیجه ابزار در نمونه را با نمونه JavaScript در [استفاده از فراخوانی ابزار با Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)مقایسه کنید. در هر دو روش، برنامه شما تابع درخواستی را اجرا می‌کند و نتیجه‌اش را به مدل برمی‌گرداند.

---

### تمرین ۸ — درک tool_choice

پارامتر `tool_choice` درخواست می‌کند که مدل چگونه از ابزارها استفاده کند:

| مقدار | رفتار |
|-------|-----------|
| `"auto"` | مدل تصمیم می‌گیرد که ابزاری را فراخوانی کند یا نه (پیش‌فرض) |
| `"none"` | مدل هیچ ابزاری را فراخوانی نمی‌کند، حتی اگر ابزارهایی در اختیارش قرار گرفته باشند |
| `"required"` | درخواست دست‌کم یک فراخوانی ابزار (تلاش در حد امکان) |
| `{"type": "function", "function": {"name": "get_weather"}}` | درخواست ابزار نام‌برده‌شده (تلاش در حد امکان) |

هر گزینه را در نمونه Python امتحان کنید:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **توجه:** میزان پشتیبانی بسته به مدل متفاوت است. گزینه‌های `"required"` و انتخاب تابع نام‌برده‌شده در حد امکان اجرا می‌شوند؛ بنابراین همیشه پیش از پردازش پاسخ بررسی کنید که فراخوانی ابزار وجود داشته باشد.

---

## مشکلات رایج

| مشکل | راه‌حل |
|---------|----------|
| مدل هرگز ابزارها را فراخوانی نمی‌کند | قابلیت فراخوانی ابزار مدل را بررسی کنید و درخواستی را امتحان کنید که به یکی از ابزارهای تعریف‌شده نیاز داشته باشد. |
| `tool_call_id` عدم تطابق | همیشه از `id` پاسخ فراخوانی ابزار استفاده کنید، نه از مقداری که به‌صورت ثابت در کد نوشته شده باشد |
| مدل در `arguments` | گاه‌به‌گاه مدل‌های کوچک‌تر JSON نامعتبر تولید می‌کنند. دور `JSON.parse()` یک بلوک try/catch |
| مدل ابزاری را فراخوانی می‌کند که وجود ندارد | یک گرداننده پیش‌فرض در تابع `execute_tool` اضافه کنید |
| حلقه بی‌نهایت فراخوانی ابزار | حداکثر تعداد دورها را تعیین کنید (مثلاً ۵) تا از ادامه بی‌رویه حلقه‌ها جلوگیری شود |

---

## نکات کلیدی

1. **فراخوانی ابزار** به مدل‌ها امکان می‌دهد به‌جای حدس‌زدن پاسخ‌ها، درخواست اجرای تابع را مطرح کنند
2. مدل **هرگز کد را اجرا نمی‌کند**; برنامه شما تصمیم می‌گیرد چه چیزی اجرا شود
3. ابزارها به‌صورت اشیای **JSON Schema** و مطابق قالب فراخوانی تابع OpenAI تعریف می‌شوند
4. گفت‌وگو از یک الگوی **چندمرحله‌ای**: کاربر، سپس دستیار (tool_calls)، سپس ابزار (نتایج)، سپس دستیار (پاسخ نهایی)
5. همیشه مطمئن شوید مدل **و گونه انتخابی شما از فراخوانی ابزار پشتیبانی می‌کنند**.
6. برای ارسال درخواست‌های فراخوانی ابزار، از نقطه پایانی محلی سازگار با OpenAI یا API نشست بومی کیت توسعه نرم‌افزار استفاده کنید

---

به [بخش ۱۲: ساخت رابط کاربری وب برای Zava Creative Writer](part12-zava-ui.md) ادامه دهید تا یک رابط کاربری تحت مرورگر با پخش جریانی بلادرنگ به خط لوله چندعاملی اضافه کنید.

---

[← بخش ۱۰: مدل‌های سفارشی](part10-custom-models.md) | [بخش ۱۲: رابط کاربری Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->