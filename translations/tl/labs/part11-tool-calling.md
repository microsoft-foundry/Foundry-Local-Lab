![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagi 11: Pagtawag ng mga Tool gamit ang mga Lokal na Modelo

> **Layunin:** Paganahin ang lokal mong modelo na tumawag sa mga panlabas na function (na tool) upang makakuha ito ng real-time na data, magsagawa ng mga kalkulasyon, o makipag-ugnayan sa mga API — lahat ay pribadong tumatakbo sa iyong device.

## Ano ang Pagtawag ng Tool?

Ang pagtawag ng tool (na kilala rin bilang **pagtawag ng function**) ay nagbibigay-daan sa isang language model na humiling ng pagpapatupad ng mga function na itinatakda mo. Sa halip na manghula ng sagot, natutukoy ng modelo kung kailan makatutulong ang isang tool at nagbabalik ito ng nakaayos na kahilingan para ipatupad ng iyong code. Pinapatakbo ng iyong application ang function, ipinadadala pabalik ang resulta, at isinasama ng modelo ang impormasyong iyon sa panghuling tugon nito.

![Daloy ng pagtawag ng tool](../../../images/tool-calling-flow.svg)

Mahalaga ang paraang ito sa pagbuo ng mga agent na kayang:

- **Maghanap ng napapanahong data** (panahon, presyo ng stock, mga query sa database)
- **Magsagawa ng tumpak na mga kalkulasyon** (matematika, pagpapalit ng yunit)
- **Magsagawa ng mga aksyon** (magpadala ng mga email, gumawa ng mga ticket, mag-update ng mga tala)
- **Mag-access ng mga pribadong system** (mga internal na API, file system)

---

## Paano Gumagana ang Pagtawag ng Tool

May apat na yugto ang daloy ng pagtawag ng tool:

| Yugto | Ano ang Nangyayari |
|-------|-------------|
| **1. Tukuyin ang mga tool** | Ilarawan ang mga available na function gamit ang JSON Schema — pangalan, paglalarawan, at mga parameter |
| **2. Nagpapasya ang modelo** | Natanggap ng modelo ang iyong mensahe kasama ang mga depinisyon ng tool. Kung makatutulong ang isang tool, nagbabalik ito ng `tool_calls` tugon sa halip na sagot na teksto |
| **3. Isagawa nang lokal** | Pinoproseso ng iyong code ang tawag sa tool, pinapatakbo ang function, at kinukuha ang resulta |
| **4. Panghuling sagot** | Ipinadadala mo pabalik sa modelo ang resulta ng tool, at bubuo ito ng panghuling tugon |

> **Mahalagang punto:** Hindi kailanman nagpapatakbo ng code ang modelo. Ang ginagawa lamang nito ay *humiling* na tawagin ang isang tool. Ang iyong application ang nagpapasya kung tutuparin ang kahilingang iyon — kaya ikaw ang may ganap na kontrol.

---

## Aling mga Modelo ang Sumusuporta sa Pagtawag ng Tool?

Hindi lahat ng modelo ay sumusuporta sa pagtawag ng tool. Kabilang sa katalogo ang mga modelong gaya ng `qwen2.5-0.5b`, `qwen3-0.6b` at `phi-4-mini` na nag-aanunsyong kayang gawin ito. Maaaring mag-iba ang availability, mga kakayahan, at laki ng download ayon sa variant at habang ina-update ang katalogo.

Tingnan ang modelong balak mong gamitin:

```bash
foundry model info qwen2.5-0.5b -o json
```

Hanapin ang `supportsToolCalling` at siyasatin ang napiling variant bago magpatakbo ng halimbawa. Ginagamit ng lab na ito ang `qwen2.5-0.5b`; maaari pa ring gumawa ng di-inaasahang tawag sa tool o hindi tumawag ang isang sinusuportahang modelo.

---

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng lab na ito, magagawa mong:

- Ipaliwanag ang paraan ng pagtawag ng tool at kung bakit ito mahalaga para sa mga AI agent
- Tumukoy ng mga schema ng tool gamit ang format ng pagtawag ng function ng OpenAI
- Pangasiwaan ang daloy ng pag-uusap na may maraming turn para sa pagtawag ng tool
- Patakbuhin nang lokal ang mga tawag sa tool at ibalik ang mga resulta sa modelo
- Piliin ang tamang modelo para sa mga sitwasyong nangangailangan ng pagtawag ng tool

---

## Mga Kinakailangan

| Kinakailangan | Mga Detalye |
|-------------|---------|
| **Foundry Local CLI** | Naka-install at nasa iyong `PATH` ([Bahagi 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript, o C# naka-install na SDK ([Bahagi 2](part2-foundry-local-sdk.md)) |
| **Isang modelong sumusuporta sa pagtawag ng tool** | qwen2.5-0.5b (awtomatikong ida-download) |

---

## Mga Ehersisyo

### Ehersisyo 1 — Unawain ang Daloy ng Pagtawag ng Tool

Bago magsulat ng code, pag-aralan ang diagram ng pagkakasunod-sunod na ito:

![Diagram ng pagkakasunod-sunod ng pagtawag ng tool](../../../images/tool-calling-sequence.svg)

**Mahahalagang obserbasyon:**

1. Itinatakda mo nang maaga ang mga tool bilang mga object na JSON Schema
2. Nilalaman ng tugon ng modelo ang `tool_calls` sa halip na karaniwang nilalaman
3. May natatanging `id` ang bawat tawag sa tool na dapat mong tukuyin kapag ibinabalik ang mga resulta
4. Nakikita ng modelo ang lahat ng naunang mensahe *kasama ang* mga resulta ng tool sa pagbuo ng panghuling sagot
5. Maaaring magkaroon ng maraming tawag sa tool sa iisang tugon

> **Talakayan:** Bakit nagbabalik ang modelo ng mga tawag sa tool sa halip na direktang magpatakbo ng mga function? Anong mga pakinabang ito sa seguridad?

---

### Ehersisyo 2 — Pagtukoy sa mga Schema ng Tool

Tinutukoy ang mga tool gamit ang karaniwang format ng pagtawag ng function ng OpenAI. Kailangan ng bawat tool ang:

- **`type`**: Laging `"function"`
- **`function.name`**: Isang mapaglarawang pangalan ng function (hal. `get_weather`)
- **`function.description`**: Malinaw na paglalarawan — ginagamit ito ng modelo para magpasya kung kailan tatawag sa tool
- **`function.parameters`**: Isang object na JSON Schema na naglalarawan sa mga inaasahang argumento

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

> **Mga pinakamahusay na kagawian sa paglalarawan ng tool:**
> - Maging tiyak: Mas mainam ang “Kunin ang kasalukuyang lagay ng panahon sa isang partikular na lungsod” kaysa “Kunin ang lagay ng panahon”
> - Ilarawan nang malinaw ang mga parameter: binabasa ng modelo ang mga paglalarawang ito para maglagay ng mga tamang value
> - Markahan ang mga kinakailangan at opsyonal na parameter — nakatutulong ito sa modelo na magpasya kung ano ang itatanong

---

### Ehersisyo 3 — Patakbuhin ang mga Halimbawa ng Pagtawag ng Tool

Tumutukoy ang bawat sample ng wika sa dalawang tool (`get_weather` at `get_population`), nagpapadala ng tanong na maaaring magpasimula ng paggamit ng tool, lokal na nagpapatakbo ng anumang hiniling na tool, at nagpapadala pabalik ng resulta para sa panghuling sagot.

Nagbabalik ang mga sample na tool ng **ginayang data**: nakatakda sa code ang lagay ng panahon, at nagmumula sa isang maliit na lookup table ang mga halaga ng populasyon. Hindi sila kumokonekta sa serbisyo ng lagay ng panahon o kumukuha ng napapanahong impormasyon. Maaari ring tumanggi ang modelo na gumamit ng tool, magbalik ng walang laman na tugon, o magbigay ng maling panghuling sagot, kaya ihambing ang sagot nito sa ipinakitang resulta ng tool. Hindi structured na tawag sa tool ang kahilingan ng function na naka-print bilang karaniwang teksto, at hindi ito ipinapatupad ng mga sample.

<details>
<summary><strong>🐍 Python</strong></summary>

**Mga Kinakailangan:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Patakbuhin:**
```bash
python foundry-local-tool-calling.py
```

> **Pag-troubleshoot:** Sa Windows, kung magdulot ng error ang na-redirect na output `UnicodeEncodeError`, patakbuhin ang `$env:PYTHONIOENCODING = "utf-8"` sa PowerShell bago simulan ang sample.

**Inaasahang output:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Pagpapaliwanag sa code** (`python/foundry-local-tool-calling.py`):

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

**Mga Kinakailangan:**
```bash
cd javascript
npm install
```

**Patakbuhin:**
```bash
node foundry-local-tool-calling.mjs
```

**Inaasahang output:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Pagpapaliwanag sa code** (`javascript/foundry-local-tool-calling.mjs`):

Nilo-load ng Foundry Local SDK ang modelo at sinisimulan ang lokal na serbisyo. Ipinapasa ng sample ang `model.id` bilang `modelId` sa isang helper, na gumagamit ng OpenAI SDK para ipadala ang mga mensahe at depinisyon ng tool:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Sinusuri naman ng natitirang bahagi ng sample ang `assistantMessage.tool_calls`, pinapatakbo ang bawat hiniling na lokal na function, at ipinadadala pabalik sa modelo ang mga resulta. Nag-iiba ang output ayon sa modelo at sa bawat pagtakbo; tiyaking tugma ang panghuling sagot sa resulta ng tool.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Mga Kinakailangan:**
```bash
cd csharp
dotnet restore
```

**Patakbuhin:**
```bash
dotnet run toolcall
```

**Inaasahang output:**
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

**Pagpapaliwanag sa code** (`csharp/ToolCalling.cs`):

Gumagamit ang C# ng helper na `ChatTool.CreateFunctionTool` para tumukoy ng mga tool:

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

### Ehersisyo 4 — Ang Daloy ng Pag-uusap sa Pagtawag ng Tool

Napakahalagang maunawaan ang istruktura ng mensahe. Narito ang buong daloy, kasama ang `messages` array sa bawat yugto:

**Yugto 1 — Paunang kahilingan:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Yugto 2 — Tumutugon ang modelo gamit ang tool_calls (hindi content):**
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

**Yugto 3 — Idinadagdag mo ang mensahe ng assistant AT ang resulta ng tool:**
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

**Yugto 4 — Binubuo ng modelo ang panghuling sagot gamit ang resulta ng tool.**

> **Mahalaga:** Dapat tumugma ang `tool_call_id` sa mensahe ng tool sa `id` mula sa tawag sa tool. Sa ganitong paraan iniuugnay ng modelo ang mga resulta sa mga kahilingan.

---

### Ehersisyo 5 — Maramihang Tawag sa Tool

Maaaring humiling ang modelo ng maraming tawag sa tool sa iisang tugon. Subukang baguhin ang mensahe ng user para magpasimula ng maraming tawag:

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

Maaaring magbalik ang modelo ng dalawang `tool_calls` — isa para sa `get_weather` at isa para sa `get_population`. Pinangangasiwaan ng sample ang maraming tawag sa pamamagitan ng pag-ikot sa mga ito, pero maaaring mas kaunting tawag ang piliin ng modelo o direkta itong sumagot.

> **Subukan ito:** Baguhin ang mensahe ng user at patakbuhin muli ang sample. Tinatawag ba ng modelo ang dalawang tool?

---

### Ehersisyo 6 — Magdagdag ng Sarili Mong Tool

Palawakin ang isa sa mga sample sa pamamagitan ng pagdaragdag ng bagong tool. Halimbawa, magdagdag ng `get_time` tool:

1. Tukuyin ang schema ng tool:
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

2. Idagdag ang lohika ng pagpapatupad:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Idagdag ang tool sa `tools` array at subukan gamit ang: “Anong oras na sa Tokyo?”

> **Hamon:** Magdagdag ng tool na nagsasagawa ng kalkulasyon, gaya ng `convert_temperature` na nagpapalit sa pagitan ng Celsius at Fahrenheit. Subukan ito gamit ang: “I-convert ang 100°F sa Celsius.”

---

### Ehersisyo 7 — Paghambingin ang mga Lokal na Client para sa Pagtawag ng Tool

Gumagamit ang mga sample na Python at JavaScript ng OpenAI SDK kasama ang lokal na REST endpoint ng Foundry Local. Nag-aalok din ang Foundry Local SDK ng native na session API na hindi nangangailangan ng HTTP client.

Paghambingin ang request at loop ng resulta ng tool sa sample sa halimbawa ng JavaScript sa [Gumamit ng Pagtawag ng Tool sa Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Sa parehong paraan, pinangangasiwaan ng iyong application ang hiniling na function at ibinabalik ang resulta nito sa modelo.

---

### Ehersisyo 8 — Pag-unawa sa tool_choice

Ang parameter na `tool_choice` ay humihiling kung paano dapat gumamit ng mga tool ang modelo:

| Halaga | Gawi |
|-------|-----------|
| `"auto"` | Nagpapasya ang modelo kung tatawag sa isang tool (default) |
| `"none"` | Hindi tatawag ng anumang tool ang modelo, kahit may ibinigay na mga tool |
| `"required"` | Humiling ng kahit isang tawag sa tool (pinakamabuting pagsisikap) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Humiling ng tinukoy na tool (pinakamabuting pagsisikap) |

Subukan ang bawat opsyon sa sample na Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Tandaan:** Nag-iiba ang suporta ayon sa modelo. Ang mga opsyong `"required"` at may pinangalanang function ay pinakamabuting pagsisikap lamang, kaya laging tingnan kung may mga tawag sa tool ang tugon bago ito iproseso.

---

## Mga Karaniwang Suliranin

| Problema | Solusyon |
|---------|----------|
| Hindi kailanman tumatawag ng mga tool ang modelo | Tingnan kung may kakayahan ang modelo na tumawag ng tool at subukan ang prompt na nangangailangan ng isa sa mga tinukoy na tool. |
| `tool_call_id` hindi magkatugma | Laging gamitin ang `id` mula sa tugon ng tawag sa tool, hindi ang nakapirming value |
| Nagbabalik ang modelo ng maling JSON sa `arguments` | Paminsan-minsan ay gumagawa ng di-wastong JSON ang mas maliliit na modelo. Balutin ang `JSON.parse()` sa isang try/catch |
| Tumatawag ang modelo sa tool na hindi umiiral | Magdagdag ng default na handler sa iyong `execute_tool` function |
| Walang katapusang loop ng pagtawag ng tool | Magtakda ng maximum na bilang ng round (hal. 5) para maiwasan ang walang katapusang loop |

---

## Mahahalagang Aral

1. **Nagbibigay-daan ang pagtawag ng tool** sa mga modelo na humiling ng pagpapatupad ng function sa halip na manghula ng mga sagot
2. Hindi kailanman **nagpapatakbo ng code ang modelo**; ang iyong application ang nagpapasya kung ano ang patatakbuhin
3. Tinutukoy ang mga tool bilang mga object na **JSON Schema** na sumusunod sa format ng pagtawag ng function ng OpenAI
4. Gumagamit ang pag-uusap ng **pattern na may maraming turn**: user, saka assistant (tool_calls), saka tool (mga resulta), saka assistant (panghuling sagot)
5. Laging tiyaking sinusuportahan ng napili mong **modelo at variant ang pagtawag ng tool**.
6. Gumamit ng lokal na endpoint na tugma sa OpenAI o ng native na session API ng SDK para magpadala ng mga kahilingan sa pagtawag ng tool

---

Magpatuloy sa [Bahagi 12: Pagbuo ng Web UI para sa Zava Creative Writer](part12-zava-ui.md) para magdagdag ng browser-based na front end sa multi-agent pipeline na may real-time na streaming.

---

[← Bahagi 10: Mga Custom na Modelo](part10-custom-models.md) | [Bahagi 12: UI ng Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->