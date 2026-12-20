![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 파트 5: Agent Framework로 AI 에이전트 만들기

> **목표:** 지침과 명확한 역할을 갖춘 에이전트를 만들고, Foundry Local의 로컬 모델로 실행합니다.

## AI 에이전트란?

파트 3에서는 모델에 프롬프트를 보냈습니다. 에이전트는 모델에 지침과 작업을 실행하는 방법을 더합니다. 예를 들어, 유용한 코드 리뷰어 역할을 하도록 요청할 수 있습니다. 일부 에이전트는 도구를 사용하거나 대화 기록을 유지할 수도 있지만, 이러한 기능은 별도로 구성해야 합니다. ‘에이전트’라는 말만으로 기능이 보장되지는 않습니다.

이 실습에서는 에이전트를 실행하고, 역할을 바꾸고, 턴 사이에 컨텍스트를 이어가는 방법을 살펴봅니다. 답변은 여전히 모델이 생성하므로 중요한 결과는 확인하세요.

![ChatAgent 패턴](../../../translated_images/ko/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) 는 다양한 모델 공급자를 위한 에이전트 추상화를 제공합니다. Python은 Foundry Local 통합을 사용합니다. C# 는 로컬 서비스에 연결된 일반 OpenAI 호환 채팅 클라이언트를 감쌉니다. 프레임워크의 [Foundry Local 통합 가이드](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) 에는 현재 기본 .NET 공급자가 나와 있지 않습니다. JavaScript 예제에서는 작은 **수제 래퍼** `ChatAgent` 를 OpenAI 클라이언트 위에 구현하며, Agent Framework 통합은 아닙니다.

| 개념 | 이 워크숍에서 |
|---------|------------------|
| 클라이언트 | 에이전트를 로컬 모델에 연결합니다. |
| 지침 | 역할과 원하는 동작을 설명합니다. |
| 실행 | 작업을 보내고 응답을 받습니다. |
| 세션 또는 기록 | 명시적으로 재사용할 때 이전 턴을 이어갑니다. |

---

## 실습

### 실습 1 - 에이전트 패턴 이해하기

에이전트는 모델 클라이언트와 지침, 호출을 결합합니다. 지침은 사용자 메시지와 다릅니다. 지침은 에이전트의 지속적인 역할을 설명하고, 사용자 메시지는 이번 실행에서 수행할 작업을 제공합니다.

코드 리뷰어를 생각해 보세요. 지침은 건설적인 피드백을 요청할 수 있고, 사용자의 메시지는 검토할 코드를 제공합니다. 지침이 대신 짧은 요약을 요청한다면 답변은 어떻게 달라질까요?

### 실습 2 - 단일 에이전트 예제 실행하기

언어 하나를 선택하세요. 첫 실행에서는 모델과 실행 공급자를 다운로드할 수 있으므로 시간과 디스크 공간을 충분히 확보하세요. 샘플마다 별칭이 다릅니다. Python에서는 `phi-4-mini`, JavaScript와 C# 에서는 `phi-3.5-mini`를 사용합니다. 사용할 수 있는 별칭이 없다면 `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Python 3.11–3.14를 사용하세요. 저장소 루트에서 워크숍 환경을 설정합니다:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

macOS 또는 Linux에서는:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

다음 파일을 읽어 보세요 [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). 이 파일은 `Agent` 를 `agent_framework` 에서 가져오고 `FoundryLocalClient` 도 가져옵니다. 그런 다음 `agent_framework.foundry`를 만들고 `FoundryLocalClient(model=alias)`에 전달합니다. 이 코드는 `Agent(client=client, ...)`를 출력한 다음 `result.text`를 사용해 `agent.run(..., stream=True)` 스트리밍 응답을 받습니다. 클라이언트가 모델과 로컬 HTTP 서비스를 준비하며, 샘플은 종료할 때 클라이언트와 관리자를 닫습니다. 자세한 내용은 [공식 Foundry Local 통합 문서](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Node.js 22 이상을 사용하세요. 다음을 읽어 보세요 [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` 는 웹 서비스를 시작하는 관리자를 반환합니다. 샘플은 모델을 불러오고, 검색된 URL과 `/v1`를 사용해 OpenAI 클라이언트를 만듭니다. 자체 `ChatAgent` 가 지침, 저장된 기록, 사용자 메시지를 전송하고 각 턴을 메모리 내 배열에 저장합니다.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

다음을 읽어 보세요 [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). 샘플은 실행 공급자와 모델을 준비하고, 로컬 서비스를 시작한 다음, 검색된 URL을 가리키는 OpenAI `ChatClient` 를 만듭니다. `AsAIAgent()` 는 해당 클라이언트를 Agent Framework `AIAgent`. `RunAsync()` 로 감싸 응답을 반환하고, `RunStreamingAsync()` 는 업데이트를 생성합니다. 프로젝트는 .NET 10을 대상으로 하며 다음을 참조합니다 `Microsoft.Agents.AI.OpenAI` 1.28.0. 최신 릴리스에 대해서는 [Agent Framework 릴리스 노트](https://github.com/microsoft/agent-framework/releases) 와 [공식 OpenAI 통합 문서](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**예상 결과:** Python과 C# 에서는 완성된 농담과 스트리밍 응답이 출력됩니다. JavaScript 예제에서는 완성된 응답 하나가 출력됩니다. 문구는 모델과 실행마다 달라집니다.

> **문제 해결:** 모델을 찾을 수 없거나 불러오지 못한다면 파트 1–2에서 사용 가능한 별칭과 하드웨어를 확인하세요. 오래된 SDK의 예제를 섞어 쓰지 말고 선택한 프로젝트의 매니페스트에서 종속성 버전을 확인하세요.

### 실습 3 - 페르소나 바꾸기

지침은 에이전트의 응답을 형성하는 데 도움이 됩니다. 선택한 샘플에서 다음 역할 중 하나를 지정하고 `instructions` 텍스트를 바꿔 보세요:

| 페르소나 | 지침 예시 |
|---------|----------------------|
| 코드 리뷰어 | “가독성과 정확성에 대해 건설적인 피드백을 제공하세요.” |
| 여행 가이드 | “방문객을 위한 활동을 제안하고 각 선택의 이유를 간략히 설명하세요.” |
| 소크라테스식 튜터 | “학습자에게 답을 바로 알려 주기보다 질문을 통해 이끌어 주세요.” |
| 기술 문서 작성자 | “기술 개념을 명확하게 설명하고 짧은 예시를 포함하세요.” |

1. 역할에 맞게 사용자 프롬프트를 바꾸세요.
2. 예제를 다시 실행하고 원래 답변과 비교하세요.
3. 지침을 더 구체적으로 작성하고 한 번 더 시도하세요.

**예상 결과:** 응답에는 새로운 역할이 반영되어야 하지만, 지침이 올바르거나 지침을 준수하는 출력을 보장하지는 않습니다.

### 실습 4 - 턴 사이에 컨텍스트 이어가기

에이전트에 지침을 설정했다고 해서 서로 독립적인 호출이 자동으로 하나의 대화를 공유하는 것은 아닙니다. 대화의 컨텍스트는 <strong>세션</strong> 에 유지되므로 두 호출에서 재사용해야 합니다. 워크숍의 Python 및 C# 단일 에이전트 샘플은 공유 세션을 전달하지 않으므로, 두 번의 호출을 메모리 시연으로 설명해서는 안 됩니다. 이 실습에서는 호출을 바꾸기 전에 에이전트 지침을 “당신은 유용한 어시스턴트입니다”로 변경하세요.

Python 샘플에서 `agent`을 만든 다음, `try` 안의 비스트리밍 및 스트리밍 시연 블록을 다음 코드로 바꾸세요:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

C# 샘플에서 `joker`을 만든 다음, `var prompt` 부터 스트리밍 출력까지의 코드를 다음으로 바꾸세요:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

다음 코드는 독립 파일이 아니라 기존 샘플 메서드 안에 추가하는 내용입니다. JavaScript 단일 에이전트 샘플은 이미 `this.history`를 유지합니다. 기존 `agent.run()` 호출과 출력 문을 정리 코드 앞에서 다음으로 바꾸세요:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

두 호출은 동일한 에이전트 인스턴스를 사용합니다. 기록은 메모리에만 저장되며 프로세스가 종료되면 사라집니다.

**예상 결과:** 두 번째 응답은 첫 번째 턴에서 알려 준 이름을 사용할 수 있습니다. 그렇지 않다면 메시지나 세션을 확인하고 다시 시도하세요. 생성된 답변은 결정적이지 않습니다. 자세한 내용은 [Agent Framework 대화 및 메모리](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### 실습 5 - 구조화된 출력 요청하기

에이전트에게 짧은 문장에 대한 JSON 객체를 반환하도록 요청하세요. 객체에는 `sentiment` 및 `summary` 필드가 있어야 합니다. 다음 Python 실습은 기존 단일 에이전트 샘플을 바탕으로 합니다. 가져오기 구문 근처에 `import json` 를 추가하고, 에이전트 지침을 `Return only JSON with string fields sentiment and summary.`로 변경한 다음, `try` 안의 시연 호출을 다음으로 바꾸세요:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

JavaScript 또는 C#에서는 지침에도 같은 변경을 적용하고, 샘플이 반환한 텍스트를 각각 `JSON.parse` 또는 `System.Text.Json.JsonDocument.Parse`와 함께 사용하세요. 파싱 오류를 처리하고, 사용하기 전에 두 필드가 모두 있으며 문자열을 포함하는지 확인하세요. 예제를 여러 번 실행하고 유효성 검사에 실패하면 원시 응답을 비교하세요.

**예상 결과:** 유용한 JSON 객체를 얻을 수도 있지만, 지침만으로 스키마를 강제하거나 유효한 응답을 보장할 수는 없습니다. 모델이 자체 보고한 신뢰도를 보정된 확률로 취급하지 마세요. 지원되는 구조화된 출력 옵션은 [Agent Framework 구조화된 출력 가이드](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## 핵심 요점

| 개념 | 배운 내용 |
|---------|-----------------|
| 역할 | 지침은 동작을 안내하지만 이를 보장하지는 않습니다. |
| 프레임워크와 사용자 지정 코드 | Python과 C# 에서는 Agent Framework를 사용하고, JavaScript에서는 자체 래퍼를 구현합니다. |
| 대화 | 컨텍스트를 이어가려면 세션을 재사용하거나 기록을 명시적으로 유지하세요. |
| 구조화된 출력 | JSON을 요청했더라도 모델 출력을 파싱하고 검증하세요. |
| 로컬 실행 | Foundry Local은 장치에서 모델을 실행합니다. 최초 다운로드에는 네트워크 연결이 필요합니다. |

## 다음 단계

계속해서 [파트 6: 다중 에이전트 워크플로](part6-multi-agent-workflows.md) 를 진행하여 전문화된 에이전트를 파이프라인으로 연결하세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->