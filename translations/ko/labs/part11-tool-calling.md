![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 파트 11: 로컬 모델을 사용한 도구 호출

> **목표:** 로컬 모델이 외부 함수를 호출할 수 있도록 설정하여 (도구) 를 통해 실시간 데이터를 가져오고, 계산을 수행하거나 API와 상호작용하게 합니다. 이 모든 작업은 기기에서 비공개로 실행됩니다.

## 도구 호출이란?

도구 호출은 (이라고도 하는 **함수 호출**) 을 사용하면 언어 모델이 사용자가 정의한 함수의 실행을 요청할 수 있습니다. 답을 추측하는 대신 모델은 도구가 도움이 될 때를 인식하고, 코드가 실행할 구조화된 요청을 반환합니다. 애플리케이션은 함수를 실행하고 결과를 모델에 다시 보내며, 모델은 해당 정보를 최종 응답에 반영합니다.

![도구 호출 흐름](../../../images/tool-calling-flow.svg)

이 패턴은 다음과 같은 작업을 수행하는 에이전트를 구축하는 데 필수적입니다.

- **실시간 데이터 조회** (날씨, 주가, 데이터베이스 쿼리)
- **정확한 계산 수행** (수학, 단위 변환)
- **작업 수행** (이메일 전송, 티켓 생성, 레코드 업데이트)
- **비공개 시스템에 액세스** (내부 API, 파일 시스템)

---

## 도구 호출의 작동 방식

도구 호출 흐름은 네 단계로 이루어집니다.

| 단계 | 수행 내용 |
|-------|-------------|
| **1. 도구 정의** | JSON Schema를 사용해 사용 가능한 함수의 이름, 설명, 매개변수를 지정합니다. |
| **2. 모델의 결정** | 모델은 사용자의 메시지와 도구 정의를 받습니다. 도구가 도움이 된다면 텍스트 답변 대신 `tool_calls` 응답을 반환합니다 |
| **3. 로컬에서 실행** | 코드가 도구 호출을 분석하고, 함수를 실행한 후 결과를 수집합니다. |
| **4. 최종 답변** | 도구 결과를 모델에 다시 보내면 모델이 최종 응답을 생성합니다. |

> **핵심 사항:** 모델은 코드를 실행하지 않습니다. 모델은 도구 호출을 *요청할 뿐이며* 애플리케이션이 해당 요청을 수락할지 결정합니다. 따라서 모든 권한은 사용자에게 있습니다.

---

## 도구 호출을 지원하는 모델

모든 모델이 도구 호출을 지원하는 것은 아닙니다. 카탈로그에는 이 기능을 지원한다고 명시된 `qwen2.5-0.5b`, `qwen3-0.6b` 및 `phi-4-mini` 같은 모델이 포함되어 있습니다. 사용 가능 여부, 기능 및 다운로드 크기는 변형에 따라 달라질 수 있으며 카탈로그 업데이트에 따라 바뀔 수 있습니다.

사용하려는 모델을 확인하세요.

```bash
foundry model info qwen2.5-0.5b -o json
```

항목을 살펴보고 `supportsToolCalling` 예제를 실행하기 전에 선택한 변형을 확인하세요. 이 실습에서는 `qwen2.5-0.5b`을 사용합니다. 지원되는 모델이라도 예상치 못한 도구 호출을 생성하거나 호출을 선택하지 않을 수 있습니다.

---

## 학습 목표

이 실습을 마치면 다음을 할 수 있습니다.

- 도구 호출 패턴과 AI 에이전트에 중요한 이유 설명
- OpenAI 함수 호출 형식으로 도구 스키마 정의
- 여러 차례에 걸친 도구 호출 대화 흐름 처리
- 로컬에서 도구 호출을 실행하고 결과를 모델에 반환
- 도구 호출 시나리오에 적합한 모델 선택

---

## 사전 요구 사항

| 요구 사항 | 세부 정보 |
|-------------|---------|
| **Foundry Local CLI** | 설치되어 있고 `PATH` ([파트 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript 또는 C# SDK가 설치되어 있음 ([파트 2](part2-foundry-local-sdk.md)) |
| **도구 호출 모델** | qwen2.5-0.5b (자동으로 다운로드됩니다) |

---

## 실습

### 실습 1 — 도구 호출 흐름 이해하기

코드를 작성하기 전에 다음 시퀀스 다이어그램을 살펴보세요.

![도구 호출 시퀀스 다이어그램](../../../images/tool-calling-sequence.svg)

**핵심 관찰 사항:**

1. 도구를 JSON Schema 객체로 미리 정의합니다.
2. 모델의 응답에는 일반 콘텐츠 대신 `tool_calls` 이 포함됩니다
3. 각 도구 호출에는 고유한 `id` 값이 있으며, 결과를 반환할 때 이 값을 참조해야 합니다
4. 모델은 이전의 모든 메시지와 <em>함께</em> 도구 결과를 확인한 뒤 최종 답변을 생성합니다
5. 한 번의 응답에서 여러 도구를 호출할 수 있습니다

> **토론:** 모델은 함수를 직접 실행하지 않고 도구 호출을 반환하는 이유가 무엇인가요? 이렇게 하면 어떤 보안상 이점이 있나요?

---

### 실습 2 — 도구 스키마 정의하기

도구는 표준 OpenAI 함수 호출 형식으로 정의합니다. 각 도구에는 다음이 필요합니다.

- **`type`**: 항상 `"function"`
- **`function.name`**: 설명적인 함수 이름 (예: `get_weather`)
- **`function.description`**: 명확한 설명 — 모델은 이를 바탕으로 도구 호출 시점을 결정합니다
- **`function.parameters`**: 예상 인수를 설명하는 JSON Schema 객체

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

> **도구 설명 작성 모범 사례:**
> - 구체적으로 작성합니다. "특정 도시의 현재 날씨 가져오기"가 "날씨 가져오기"보다 낫습니다.
> - 매개변수를 명확히 설명합니다. 모델은 설명을 읽고 적절한 값을 채웁니다.
> - 필수 매개변수와 선택적 매개변수를 구분합니다. 이를 통해 모델이 무엇을 물어야 하는지 결정하는 데 도움을 줍니다.

---

### 실습 3 — 도구 호출 예제 실행하기

각 언어 예제는 도구 두 개를 정의하고 (`get_weather` 및 `get_population`)질문을 보내 도구 사용을 유발할 수 있도록 합니다. 요청된 도구는 로컬에서 실행한 다음 결과를 다시 보내 최종 답변을 받습니다.

예제 도구는 **시뮬레이션된 데이터를 반환합니다**: 날씨는 코드에 고정되어 있고 인구 값은 소규모 조회 테이블에서 가져옵니다. 날씨 서비스에 연결하거나 실시간 정보를 가져오지는 않습니다. 모델이 도구 사용을 거부하거나, 빈 응답을 반환하거나, 부정확한 최종 답변을 내놓을 수도 있으므로, 모델의 답변을 표시된 도구 결과와 비교하세요. 일반 텍스트로 출력된 함수 요청은 구조화된 도구 호출이 아니므로 예제에서는 실행되지 않습니다.

<details>
<summary><strong>🐍 Python</strong></summary>

**사전 요구 사항:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**실행:**
```bash
python foundry-local-tool-calling.py
```

> **문제 해결:** Windows에서 출력 리디렉션으로 인해 `UnicodeEncodeError`오류가 발생하면 예제를 시작하기 전에 PowerShell에서 `$env:PYTHONIOENCODING = "utf-8"` 을 실행하세요.

**예상 출력:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**코드 둘러보기** (`python/foundry-local-tool-calling.py`):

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

**사전 요구 사항:**
```bash
cd javascript
npm install
```

**실행:**
```bash
node foundry-local-tool-calling.mjs
```

**예상 출력:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**코드 둘러보기** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK가 모델을 로드하고 로컬 서비스를 시작합니다. 예제에서는 `model.id` 을 `modelId` 도우미에 전달하고, 도우미는 OpenAI SDK를 사용해 메시지와 도구 정의를 보냅니다.

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

예제의 나머지 부분에서는 `assistantMessage.tool_calls`을 확인하고, 요청된 각 로컬 함수를 실행한 다음 결과를 모델에 다시 보냅니다. 출력은 모델과 실행에 따라 달라지므로 최종 답변을 도구 결과와 비교해 확인하세요.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**사전 요구 사항:**
```bash
cd csharp
dotnet restore
```

**실행:**
```bash
dotnet run toolcall
```

**예상 출력:**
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

**코드 둘러보기** (`csharp/ToolCalling.cs`):

C# 에서는 도구를 정의할 때 `ChatTool.CreateFunctionTool` 도우미를 사용합니다.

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

### 실습 4 — 도구 호출 대화 흐름

메시지 구조를 이해하는 것이 중요합니다. 다음은 각 단계의 `messages` 배열을 보여 주는 전체 흐름입니다.

**1단계 — 초기 요청:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**2단계 — 모델이 tool_calls (콘텐츠가 아닌 도구 호출로 응답):**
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

**3단계 — assistant 메시지와 도구 결과를 추가:**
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

**4단계 — 모델이 도구 결과를 사용해 최종 답변 생성.**

> **중요:** 도구 메시지의 `tool_call_id` 은 도구 호출의 `id` 과 일치해야 합니다. 이를 통해 모델은 결과와 요청을 연결합니다.

---

### 실습 5 — 여러 도구 호출

모델은 한 번의 응답에서 여러 도구 호출을 요청할 수 있습니다. 여러 호출이 발생하도록 사용자 메시지를 바꿔 보세요.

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

모델은 두 개의 `tool_calls` 를 반환할 수 있습니다. 하나는 `get_weather` 용이고 다른 하나는 `get_population`용입니다. 예제는 반복문을 사용해 여러 호출을 처리하지만 모델이 더 적은 호출을 선택하거나 바로 답변할 수도 있습니다.

> **시도해 보기:** 사용자 메시지를 수정하고 예제를 다시 실행하세요. 모델이 두 도구를 모두 호출하나요?

---

### 실습 6 — 직접 도구 추가하기

예제 중 하나를 확장해 새 도구를 추가해 보세요. 예를 들어 `get_time` 도구를 추가합니다.

1. 도구 스키마를 정의합니다.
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

2. 실행 로직을 추가합니다.
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. 도구를 `tools` 배열에 추가한 다음 "도쿄는 지금 몇 시야?"로 테스트합니다.

> **도전 과제:** 섭씨와 화씨를 변환하는 `convert_temperature` 같은 계산 도구를 추가해 보세요. "100°F를 섭씨로 변환해 줘."라고 입력해 테스트합니다.

---

### 실습 7 — 로컬 도구 호출 클라이언트 비교하기

Python 및 JavaScript 예제에서는 Foundry Local의 로컬 REST 엔드포인트와 함께 OpenAI SDK를 사용합니다. Foundry Local SDK는 HTTP 클라이언트가 필요 없는 네이티브 세션 API도 제공합니다.

예제의 요청 및 도구 결과 루프를 JavaScript 예제인 [Foundry Local에서 도구 호출 사용하기](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)와 비교해 보세요. 두 방식 모두 애플리케이션이 요청된 함수를 처리하고 결과를 모델에 반환합니다.

---

### 실습 8 — 이해하기 tool_choice

매개변수는 모델이 도구를 사용하는 방식을 지정합니다. `tool_choice` 매개변수는 모델이 도구를 사용하는 방식을 지정합니다.

| 값 | 동작 |
|-------|-----------|
| `"auto"` | 모델이 도구 호출 여부를 결정 (기본값) |
| `"none"` | 도구가 제공되어도 모델이 도구를 호출하지 않음 |
| `"required"` | 하나 이상의 도구 호출을 요청 (최선의 노력) |
| `{"type": "function", "function": {"name": "get_weather"}}` | 지정한 도구 호출 요청 (최선의 노력) |

Python 예제에서 각 옵션을 시도해 보세요.

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **참고:** 지원 여부는 모델마다 다릅니다. `"required"` 및 이름 지정 함수 옵션은 최선의 노력을 다해 처리되므로, 응답을 처리하기 전에 도구 호출 여부를 항상 확인하세요.

---

## 자주 발생하는 문제

| 문제 | 해결 방법 |
|---------|----------|
| 모델이 도구를 호출하지 않음 | 모델의 도구 호출 기능을 확인하고, 정의된 도구 중 하나가 필요한 프롬프트를 시도하세요. |
| `tool_call_id` 불일치 | 항상 도구 호출 응답의 `id` 을 사용하고, 하드코딩된 값은 사용하지 마세요 |
| 모델이 `arguments` | 에서 잘못된 JSON을 반환함 `JSON.parse()` 작은 모델은 가끔 유효하지 않은 JSON을 생성합니다. 다음을 try/catch |
| 모델이 존재하지 않는 도구를 호출함 | 의 기본 핸들러를 추가하세요 `execute_tool` 함수 |
| 도구 호출이 무한 반복됨 | 최대 반복 횟수를 설정하세요 (예: 5) 무한 반복을 방지하기 위해 |

---

## 핵심 요점

1. **도구 호출을 사용하면** 모델이 답을 추측하는 대신 함수 실행을 요청할 수 있습니다
2. 모델은 **코드를 실행하지 않습니다**; 실행할 내용은 애플리케이션이 결정합니다
3. 도구는 **JSON Schema** 객체로 정의하며 OpenAI 함수 호출 형식을 따릅니다
4. 대화는 **여러 차례에 걸친 패턴**: 을 사용합니다. 사용자, assistant (tool_calls)메시지, 도구 (결과)그리고 assistant의 (최종 답변 순입니다)
5. 선택한 **모델과 변형이 도구 호출을 지원하는지 항상 확인하세요**.
6. 도구 호출 요청을 보내려면 OpenAI 호환 로컬 엔드포인트 또는 SDK의 네이티브 세션 API를 사용하세요

---

계속해서 [파트 12: Zava Creative Writer용 웹 UI 만들기](part12-zava-ui.md) 브라우저 기반 프런트 엔드를 멀티 에이전트 파이프라인에 추가하고 실시간 스트리밍을 구현합니다.

---

[← 파트 10: 사용자 지정 모델](part10-custom-models.md) | [파트 12: Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->