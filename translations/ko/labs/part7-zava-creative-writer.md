![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 파트 7: Zava 크리에이티브 라이터 - 캡스톤 애플리케이션

> **목표:** 네 개의 전문 에이전트가 협력해 로컬 모델을 사용하여 Zava Retail DIY의 기사를 작성하는 멀티 에이전트 애플리케이션을 살펴봅니다.

이번 실습은 워크숍의 **캡스톤 실습** 입니다. 지금까지 배운 모든 내용, 즉 SDK 통합 (파트 3), 로컬 데이터 검색 (파트 4), 에이전트 페르소나 (파트 5), 멀티 에이전트 오케스트레이션 (파트 6) 을 하나의 완성된 애플리케이션으로 결합하며, 다음 언어로 제공됩니다: **Python**, **JavaScript**, 및 **C#**.

---

## 살펴볼 내용

| 개념 | Zava Writer에서의 위치 |
|---------|----------------------------|
| 모델 준비 | 공유 구성에서 로컬 모델을 선택하고 다운로드한 다음 로드 |
| RAG 스타일 검색 | 제품 에이전트가 로컬 카탈로그를 검색 |
| 에이전트 전문화 | 시스템 프롬프트가 서로 다른 에이전트 4개 |
| 스트리밍 출력 | Writer가 토큰을 실시간으로 반환 |
| 구조화된 인계 | Researcher → JSON, Editor → JSON 판정 |
| 피드백 루프 | Editor가 최대 두 번의 수정을 요청 가능 |

---

## 아키텍처

Zava 크리에이티브 라이터는 **평가자 주도 피드백을 사용하는 순차 파이프라인**. 을 사용합니다. 세 언어 구현은 모두 같은 아키텍처를 따릅니다:

![Zava 크리에이티브 라이터 아키텍처](../../../translated_images/ko/part7-zava-architecture.6abd0d700b667bf6.webp)

### 네 가지 에이전트

| 에이전트 | 입력 | 출력 | 역할 |
|-------|-------|--------|---------|
| **Researcher** | 주제 + 선택적 피드백 | `{"web": [{url, name, description}, ...]}` | LLM을 통해 배경 조사 수행 |
| **제품 검색** | 제품 맥락 문자열 | 일치하는 제품 목록 | LLM 생성 검색어 + 로컬 카탈로그 키워드 검색 |
| **Writer** | 조사 내용 + 제품 + 작업 지시 + 피드백 | 스트리밍되는 기사 텍스트 (분할 위치: `---`) | 잡지 수준의 기사를 실시간으로 작성 |
| **Editor** | 기사 + Writer의 자체 피드백 | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | 품질을 검토하고 필요하면 재시도를 시작 |

### 파이프라인 흐름

1. **Researcher** 는 주제를 받아 구조화된 조사 노트를 생성합니다 (JSON)
2. **Product Search** 는 LLM이 생성한 검색어를 사용해 로컬 제품 카탈로그를 검색합니다
3. **Writer** 는 조사 내용 + 제품 + 작업 지시를 결합해 스트리밍 기사를 작성하고, 자체 피드백을 다음 뒤에 추가합니다: `---` 구분자
4. **Editor** 는 기사를 검토하고 JSON 판정을 반환합니다:
   - `"accept"` → 파이프라인 완료
   - `"revise"` → Researcher와 Writer에게 피드백 전달 (최대 2회 재시도)

> **중요:** Researcher는 모델을 사용해 노트를 생성할 뿐, 웹을 검색하거나 출처를 확인하지 않습니다. 기사를 사용하기 전에 모든 사실과 인용을 확인하세요. Editor의 판정 역시 모델이 생성하며 품질을 보장하지 않습니다.

Editor가 잘못된 JSON을 반환하거나 인식할 수 없는 결정을 내리면, 파이프라인은 기사를 승인된 것으로 처리하는 대신 오류를 보고합니다.

---

## 사전 요구 사항

- 완료 [파트 6: 멀티 에이전트 워크플로](part6-multi-agent-workflows.md)
- 지원되는 장치와 다음을 위한 충분한 디스크 공간 `phi-3.5-mini` 필요한 경우 샘플에서 다운로드하는 모델
- Python 서비스에는 Python 3.11–3.14, JavaScript에는 Node.js 22 이상, 또는 C에는 .NET 10 SDK#

---

## 실습

### 실습 1 - Zava 크리에이티브 라이터 실행

사용할 언어를 선택하고 애플리케이션을 실행하세요:

<details>
<summary><strong>🐍 Python - FastAPI 웹 서비스</strong></summary>

Python 버전은 로컬 **웹 서비스** 로 실행되며 REST API를 제공합니다. 이 버전은 워크숍 예제이며, 프로덕션 수준으로 강화된 백엔드는 아닙니다.

**설치 (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**설치 (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**실행:**
```bash
uvicorn main:app --reload
```

**다른 터미널에서 테스트 (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**다른 터미널에서 테스트 (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

엔드포인트는 `text/event-stream` 을 선언하지만, Server-Sent Events가 아니라 줄바꿈으로 구분된 JSON을 출력합니다. PowerShell은 응답을 버퍼링할 수 있습니다. Editor의 수정 결과와 최종 평가 기록은 각각 별도의 JSON 줄로 나타납니다.

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript 버전은 **CLI 애플리케이션**, 으로 실행되며 에이전트 진행 상황과 기사를 콘솔에 바로 출력합니다.

**설치:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**실행:**
```bash
node main.mjs
```

다음과 같은 출력이 표시됩니다:
1. Foundry Local 모델 다운로드 및 로드 상태
2. 각 에이전트가 상태 메시지와 함께 순차적으로 실행
3. 기사가 실시간으로 콘솔에 스트리밍
4. Editor의 승인/수정 결정

</details>

<details>
<summary><strong>💜 C# - .NET 콘솔 앱</strong></summary>

C# 버전은 동일한 파이프라인과 스트리밍 출력을 제공하는 **.NET 콘솔 애플리케이션** 으로 실행됩니다.

**설치:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**실행:**
```bash
dotnet run
```

JavaScript 버전과 같은 출력 패턴, 즉 에이전트 상태 메시지, 스트리밍 기사, Editor 판정이 표시됩니다.

</details>

---

### 실습 2 - 코드 구조 살펴보기

각 언어 구현은 동일한 논리적 구성 요소를 갖습니다. 구조를 비교해 보세요:

**Python** (`src/api/`):
| 파일 | 역할 |
|------|---------|
| `foundry_config.py` | 공유 Foundry Local 관리자, 모델 및 클라이언트 |
| `orchestrator.py` | 피드백 루프를 포함한 파이프라인 조정 |
| `main.py` | FastAPI 엔드포인트 (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON 출력을 사용하는 LLM 기반 조사 |
| `agents/product/product.py` | LLM 생성 검색어 + 키워드 검색 |
| `agents/writer/writer.py` | 스트리밍 기사 생성 |
| `agents/editor/editor.py` | JSON 기반 승인/수정 결정 |

**JavaScript** (`src/javascript/`):
| 파일 | 역할 |
|------|---------|
| `foundryConfig.mjs` | 공유 Foundry Local 구성 및 다운로드 상태 |
| `main.mjs` | 오케스트레이터 + CLI 진입점 |
| `researcher.mjs` | LLM 기반 조사 에이전트 |
| `product.mjs` | LLM 검색어 생성 + 키워드 검색 |
| `writer.mjs` | 스트리밍 기사 생성 (비동기 생성기) |
| `editor.mjs` | JSON 승인/수정 결정 |
| `products.mjs` | 제품 카탈로그 데이터 |

**C#** (`src/csharp/`):
| 파일 | 역할 |
|------|---------|
| `Program.cs` | 전체 파이프라인: 모델 로드, 에이전트, 오케스트레이터, 피드백 루프 |
| `ZavaCreativeWriter.csproj` | Foundry Local 및 OpenAI 패키지를 사용하는 .NET 10 프로젝트 |

> **설계 참고:** Python은 각 에이전트를 별도의 파일로 분리합니다/디렉터리 (대규모 팀에 적합). JavaScript는 에이전트마다 모듈 하나를 사용합니다 (중간 규모 프로젝트에 적합). C# 은 로컬 함수와 함께 모든 내용을 단일 파일에 담습니다 (자체 완결형 예제에 적합). 프로덕션 환경에서는 팀의 규칙에 맞는 패턴을 선택하세요.

---

### 실습 3 - 공유 구성 추적하기

파이프라인의 모든 에이전트는 단일 Foundry Local 모델 클라이언트를 공유합니다. 각 언어에서 이를 설정하는 방법을 살펴보세요:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

이 발췌 코드에서는 별칭이 로드된 모델과 로컬 HTTP 클라이언트로 변환되는 방식을 보여 줍니다. 모든 에이전트는 `client` 및 `model_id`을 가져옵니다. 전체 파일은 설정 실패도 처리하며 종료 시 클라이언트, 서비스, 모델 및 관리자를 닫습니다.

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

이 발췌 코드는 서비스를 시작하고 클라이언트를 구성하기 전에 모델을 준비합니다. 모든 에이전트는 다음을 가져옵니다: `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs 상단</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

에이전트 함수는 동일한 파일의 공유 `chatClient` 을 사용합니다. 전체 샘플은 하드웨어 가속을 활성화할 수 있는 런타임 구성 요소인 실행 공급자도 검색합니다.

</details>

> **핵심 패턴:** 모델을 선택하고, 필요한 경우 다운로드한 다음, 요청을 보내기 전에 로드합니다. Python 샘플은 로드 후 웹 서비스를 시작하지만, JavaScript 및 C# 샘플은 먼저 서비스를 시작합니다. 각 샘플은 동적으로 할당된 서비스 URL을 사용합니다.

---

### 실습 4 - 피드백 루프 이해하기

피드백 루프가 파이프라인을 "스마트"하게 만듭니다. Editor는 수정할 수 있도록 작업을 되돌려 보낼 수 있습니다. 로직을 살펴보세요:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**생각해 볼 질문:**
- 재시도 제한을 2로 설정한 이유는 무엇인가요? 값을 늘리면 어떻게 되나요?
- Researcher에는 왜 `researchFeedback` 이 전달되고 Writer에는 `editorFeedback`?
- 가 전달되나요? Editor가 항상 "수정"이라고 응답하면 어떻게 될까요?

---

### 실습 5 - 에이전트 수정하기

에이전트 하나의 동작을 변경하고 파이프라인에 어떤 영향을 미치는지 살펴보세요:

| 수정 내용 | 변경할 항목 |
|-------------|----------------|
| **더 엄격한 Editor** | Editor의 시스템 프롬프트를 변경해 최소 한 번은 반드시 수정을 요청하도록 합니다 |
| **더 긴 기사** | Writer의 프롬프트에서 "800-1000 words"를 "1500-2000 words"로 변경합니다 |
| **다른 제품** | 제품 카탈로그의 제품을 추가하거나 수정합니다 |
| **새로운 조사 주제** | 기본값을 변경합니다 `researchContext` 다른 주제로 |
| **JSON만 반환하는 Researcher** | Researcher가 3~5개 대신 10개 항목을 반환하도록 합니다 |

> **팁:** 세 언어가 모두 같은 아키텍처를 구현하므로, 가장 익숙한 언어에서 동일한 수정을 적용해도 됩니다.

---

### 실습 6 - 다섯 번째 에이전트 추가하기

새 에이전트를 추가해 파이프라인을 확장해 보세요. 다음과 같은 아이디어가 있습니다:

| 에이전트 | 파이프라인 내 위치 | 역할 |
|-------|-------------------|---------|
| <strong>팩트체커</strong> | Writer 다음, Editor 이전 | 조사 데이터와 대조해 주장을 확인 |
| **SEO 최적화 도구** | Editor가 승인한 뒤 | 메타 설명, 키워드, 슬러그 추가 |
| <strong>일러스트레이터</strong> | Editor가 승인한 뒤 | 기사용 이미지 프롬프트 생성 |
| <strong>번역기</strong> | Editor가 승인한 뒤 | 기사를 다른 언어로 번역 |

**단계:**
1. 에이전트의 시스템 프롬프트 작성
2. 에이전트 함수 생성 (사용하는 언어의 기존 패턴과 일치하도록)
3. 오케스트레이터의 적절한 위치에 에이전트 삽입
4. 출력/로깅을 업데이트해 새 에이전트의 기여 내용을 표시

---

## Foundry Local과 에이전트의 협업 방식

이 애플리케이션은 일반적인 채팅 호출과 목적에 맞춘 프롬프트를 사용해 전문 에이전트를 만듭니다. 오케스트레이션은 에이전트 프레임워크가 제공하는 것이 아니라 애플리케이션에 작성되어 있습니다:

| 계층 | 구성 요소 | 역할 |
|-------|-----------|------|
| <strong>런타임</strong> | Foundry Local | 모델을 로컬에서 다운로드하고 관리하며 제공 |
| <strong>클라이언트</strong> | OpenAI SDK | 로컬 엔드포인트로 채팅 완성 요청 전송 |
| <strong>에이전트</strong> | 시스템 프롬프트 + 채팅 호출 | 목적에 맞춘 지시를 통한 전문 동작 |
| <strong>오케스트레이터</strong> | 파이프라인 조정자 | 데이터 흐름, 순서 및 피드백 루프 관리 |

핵심은 동일한 전반적 오케스트레이션 아이디어를 로컬 엔드포인트에서도 사용할 수 있다는 점입니다. 모델 기능, 출력 품질 및 지원 API는 클라우드 서비스와 다를 수 있습니다. 별도의 프레임워크 기반 접근 방식은 다음을 참조하세요: [Microsoft Agent Framework를 사용하는 Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## 핵심 요점

| 개념 | 배운 내용 |
|---------|-----------------|
| 애플리케이션 아키텍처 | 공유 구성과 개별 에이전트를 갖춘 멀티 에이전트 예제의 구조화 방법 |
| 모델 준비 | 모델 선택, 캐시, 로드 및 연결 방법 |
| 에이전트 전문화 | 에이전트 4개 각각에 목적에 맞는 지시와 특정 출력 형식이 있음 |
| 스트리밍 생성 | Writer가 토큰을 실시간으로 반환해 반응성이 좋은 UI를 구현 |
| 피드백 루프 | Editor 주도의 재시도로 수정을 요청할 수 있지만, 출력은 여전히 검토가 필요 |
| 언어 간 패턴 | Python, JavaScript 및 C에서 동일한 아키텍처 사용 가능# |
| 로컬 API | Foundry Local은 로컬 추론을 위한 OpenAI 호환 엔드포인트를 제공 |

---

## 다음 단계

계속 진행하세요: [파트 8: 평가 주도 개발](part8-evaluation-led-development.md) 골든 데이터 세트, 규칙 기반 검사 및 LLM 심판 점수를 사용해 에이전트를 위한 체계적인 평가 프레임워크를 구축합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->