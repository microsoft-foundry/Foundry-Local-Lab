![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 6부: 다중 에이전트 워크플로

> **목표:** 전문 에이전트들을 로컬에서 순차적으로 실행되는 워크플로로 연결하고, 에이전트 간에 정보가 전달되는 방식을 이해합니다.

## 다중 에이전트를 사용하는 이유

5부에서는 에이전트 하나에 역할을 부여했습니다. 다중 에이전트 워크플로에서는 더 큰 작업을 여러 개의 작은 역할로 나눕니다. 예를 들어 한 에이전트는 조사 메모를 제안하고, 다른 에이전트는 초안을 작성하며, 세 번째 에이전트는 검토합니다.

이렇게 분리하면 각 단계를 더 쉽게 살펴볼 수 있지만, 결과의 정확성이 자동으로 보장되는 것은 아닙니다. 각 에이전트가 오류를 되풀이하거나 새로 만들어 낼 수 있으므로, 중요한 주장은 신뢰할 수 있는 출처를 통해 확인하세요.

![다중 에이전트 워크플로](../../../translated_images/ko/part6-multi-agent-flow.8814fb729ce55c93.webp)

| 패턴 | 설명 |
|---------|-------------|
| 순차 실행 | 한 단계의 출력이 다음 단계의 입력이 됩니다. |
| 피드백 루프 | 평가자의 피드백에 따라 수정하며, 중단 규칙을 적용합니다. |
| 공유 모델 | 에이전트가 동일한 로컬 모델 또는 엔드포인트를 사용하지만 지침은 서로 다릅니다. 그렇다고 대화 기록이 자동으로 공유되는 것은 아닙니다. |
| 구조화된 전달 | JSON 객체와 같이 검증된 구조를 사용하면 출력을 더 쉽게 처리할 수 있습니다. |

---

## 실습

### 실습 1 - 다중 에이전트 파이프라인 실행

샘플은 조사자 → 작성자 → 편집자 순서로 실행됩니다. 언어를 하나 선택하고 저장소 루트에서 전체 샘플을 실행하세요. 처음 실행할 때는 모델과 실행 공급자를 다운로드하는 데 시간이 걸릴 수 있습니다.

<details>
<summary><strong>🐍 Python</strong></summary>

Python 3.11–3.14를 사용해 워크숍 환경을 설정하세요:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

macOS 또는 Linux에서:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

읽어 보세요 [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). 이 코드는 하나의 Agent Framework `Agent` 객체를 사용해 세 개의 `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

읽어 보세요 [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). 이 코드는 Microsoft Agent Framework가 아닌, 샘플에서 직접 작성한 `ChatAgent`의 인스턴스 세 개를 사용합니다. 인스턴스들은 로컬 서비스를 가리키는 OpenAI 클라이언트를 공유합니다. 이 다중 에이전트 래퍼는 대화 기록을 유지하지 않습니다.

워크숍에서 지정한 대로 Node.js 22 이상을 사용하세요: `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

읽어 보세요 [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). 이 코드는 `AsAIAgent()` 을 사용해 하나의 로컬 OpenAI 채팅 클라이언트로부터 Agent Framework 에이전트 세 개를 만듭니다. 프로젝트의 대상 프레임워크는 .NET 10입니다.

</details>

**예상 결과:** 프로그램은 조사 메모, 초안, 편집 판정을 출력합니다. Python 샘플은 `phi-4-mini`을 사용하고, JavaScript 및 C# 샘플은 `phi-3.5-mini`을 사용합니다. 출력과 모델 사용 가능 여부는 달라질 수 있습니다. 필요한 경우 사용할 수 있는 다른 채팅 별칭을 선택하세요.

### 실습 2 - 에이전트 간 전달 과정 추적

샘플에서 다음 세 호출을 찾아 데이터를 따라가 보세요:

1. 이 <strong>조사자</strong> 는 주제를 입력받아 메모를 작성합니다.
2. 이 <strong>작성자</strong> 는 해당 메모를 입력받아 글 초안을 작성합니다.
3. 이 <strong>편집자</strong> 는 메모와 초안을 모두 입력받아 판정을 내립니다.

Python과 JavaScript에서는 앞선 결과의 `.text`을 전달에 사용하고, C# 에서는 반환된 응답 객체를 다음 프롬프트에 보간합니다. 코드에서는 각 에이전트를 명시적으로 순서대로 호출합니다. Python과 C# 은 Agent Framework **에이전트를 사용하지만**, 이 세 예제 중 어느 것도 Agent Framework 워크플로를 구성하지 않습니다. 순차 실행은 애플리케이션 코드에서 직접 작성했습니다.

**예상 결과:** 각 에이전트가 정확히 어떤 텍스트를 입력받는지 파악할 수 있습니다. 이 샘플에서 조사자에게 웹 검색 도구는 없습니다. 따라서 이 에이전트의 “조사”는 검증된 증거가 아니라 모델의 기존 지식으로 생성됩니다. 편집자는 초안과 메모를 비교할 수는 있지만, 메모가 사실인지 독립적으로 확인할 수는 없습니다.

> **팁:** 또는 `ACCEPT` 라는 판정은 `REVISE` 여기서는 생성된 텍스트일 뿐입니다. 샘플은 이를 출력할 뿐, 파싱하거나 재시도하거나 게시 규칙을 적용하지 않습니다.

### 실습 3 - 네 번째 에이전트 추가

선택한 샘플을 복사해 편집자 호출 뒤에 헤드라인 작성자를 추가하세요. 서로 다른 헤드라인 세 가지를 제안하도록 지시하고 초안을 전달하세요. 기존 에이전트와 같은 생성 패턴을 사용하세요. Python의 `Agent(client=client, ...)`, JavaScript의 `new ChatAgent({ client, modelId: model.id, ... })`또는 C# `chatClient.AsAIAgent(...)`.

에 해당하는 예제를 편집자의 판정이 출력된 뒤, 정리 작업이 실행되기 전에 삽입하세요. 이 코드는 샘플에서 이미 생성된 변수를 사용하므로 단독으로 실행되는 프로그램이 아닙니다.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

이 코드는 기존 `try` 블록 안에 넣어 클라이언트가 계속 열린 상태로 유지되게 하세요.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**예상 결과:** 새 단계에서 초안을 바탕으로 한 헤드라인 제안을 출력합니다. 기존 순서에서는 편집자의 판정과 관계없이 이 단계가 실행됩니다. 승인된 경우에만 실행하려면 텍스트 판정을 신뢰할 수 있다고 가정하지 말고, 해당 결정을 명시적으로 구현하고 검증하세요.

대신 제공된 메모와 주장을 비교하는 “팩트 확인기”를 추가할 수도 있습니다. 독립적이고 신뢰할 수 있는 출처에 접근할 수 없다면 이를 **일관성 검사기** 라고 설명하세요.

### 실습 4 - 워크플로 설계

코드를 작성하기 전에 분야를 선택하고 각 역할의 입력과 출력을 설명하세요:

| 분야 | 예시 순서 |
|--------|------------------|
| 코드 검토 | 분석기 → 검토자 → 요약자 |
| 고객 지원 | 분류기 → 응답자 → 품질 검사기 |
| 교육 | 퀴즈 출제자 → 답변자 → 채점자 |
| 데이터 분석 | 해석기 → 분석가 → 보고서 작성자 |

1. 세 가지 역할과 각 역할의 지침을 정의합니다.
2. 각 단계에 어떤 정보가 전달되는지, 응답이 없을 때 어떻게 할지 결정합니다.
3. 사용 중인 언어의 샘플을 바탕으로 순차 실행 버전을 구현합니다.
4. 선택적으로 최대 시도 횟수와 한도에 도달했을 때의 명확한 결과를 정해 수정 루프를 추가합니다.

**예상 결과:** 호출 순서와 각 역할이 받는 컨텍스트, 워크플로가 중단되는 시점을 설명할 수 있습니다. 피드백 루프를 추가하는 것은 확장이며, 샘플에 이미 포함된 기능은 아닙니다.

---

## 오케스트레이션 패턴

### 순차 파이프라인

![순차 파이프라인](../../../translated_images/ko/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

순차 파이프라인에서는 각 단계가 앞 단계가 끝난 뒤 실행됩니다. 각 단계 사이에 전달되는 내용을 확인할 수 있어 디버깅이 간단합니다.

### 피드백 루프

![피드백 루프](../../../translated_images/ko/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

검토자가 재시도를 요청할 수 있습니다. 명시적인 결정과 시도 횟수 제한, 오류 처리를 구현하세요. 모델의 판정만으로는 신뢰할 수 있는 제어 메커니즘이 되지 않습니다.

### 공유 컨텍스트

![공유 컨텍스트](../../../translated_images/ko/part6-shared-context.63704188ab4995e4.webp)

클라이언트나 모델을 공유하면 설정을 줄일 수 있지만, 그 자체로 대화 기록이 공유되지는 않습니다. 샘플에서는 프롬프트를 통해 메모와 초안을 명시적으로 전달합니다. 더 큰 파이프라인에는 [Agent Framework 순차 오케스트레이션](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) 이 워크플로 빌더를 제공합니다. 이 기능의 대화 전달 방식은 직접 작성한 프롬프트와 다르므로, 동작이 같다고 가정하지 말고 가이드를 참조하세요.

---

## 핵심 요점

| 개념 | 배운 내용 |
|---------|-----------------|
| 전문화 | 지침을 통해 각 에이전트에 서로 다른 역할을 부여합니다. |
| 전달 | 애플리케이션 코드가 선택한 출력을 다음 단계로 전달합니다. |
| 오케스트레이션 | 샘플은 에이전트를 순차적으로 호출하며, 프레임워크의 워크플로 빌더를 사용하지 않습니다. |
| 검증 | 생성된 조사 내용과 편집자의 판정은 독립적으로 확인해야 합니다. |
| 피드백 | 재시도와 중단 조건은 명시적으로 구현해야 합니다. |

## 자료

- [Agent Framework의 Foundry Local 통합](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Agent Framework의 OpenAI 통합](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [순차 오케스트레이션](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## 다음 단계

계속해서 [7부: Zava 크리에이티브 작가](part7-zava-creative-writer.md) 로 이동해 더 큰 다중 에이전트 애플리케이션을 살펴보세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->