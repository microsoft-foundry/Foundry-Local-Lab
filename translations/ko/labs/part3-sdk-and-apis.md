![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 3부: OpenAI와 함께 Foundry Local SDK 사용하기

> **목표:** 로컬 모델에 연결하고 스트리밍 응답을 확인합니다.

## 개요

2부에서는 Foundry Local SDK가 모델을 준비하는 방법을 알아보았습니다. 이 실습에서는 네이티브 세션이나 OpenAI 호환 클라이언트를 통해 질문을 보내봅니다.

SDK는 **제어 평면**: 모델 찾기, 다운로드 및 로드를 관리합니다. **데이터 평면**, 에서는 OpenAI 클라이언트가 선택적 로컬 웹 서비스에 채팅 요청을 보낼 수 있고, 네이티브 세션은 프로세스 내에서 실행됩니다. Python, JavaScript 또는 C#.

![SDK 아키텍처](../../../translated_images/ko/part3-sdk-architecture.9925e51f20a277e5.webp)

## 학습 목표

이 실습을 마치면 다음을 할 수 있습니다:

- Foundry Local SDK로 모델을 준비합니다.
- 선택적 웹 서비스와 로컬 URL을 설명합니다.
- 네이티브 세션이나 OpenAI SDK 클라이언트를 사용해 채팅 완성 요청을 보냅니다.
- 스트리밍이 완성된 응답을 받는 것과 어떻게 다른지 설명합니다.
- 프로세스 내 네이티브 채팅과 OpenAI 호환 HTTP를 비교합니다.

---

## 사전 요구 사항

완료 [1부](part1-getting-started.md) 및 [2부](part2-foundry-local-sdk.md). 선택한 트랙에 따라 Python 3.11–3.14, Node.js 22 이상 또는 .NET 10 SDK를 설치합니다. Python 버전 범위는 워크숍 요구 사항의 Agent Framework 종속성도 포함합니다.

C# 프로젝트는 .NET 10을 대상으로 합니다. 자세한 내용은 [.NET 수명 주기](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

첫 번째 패키지와 모델을 다운로드하려면 인터넷에 연결되어 있어야 합니다. 모델 사용 가능 여부와 하드웨어 지원은 다를 수 있습니다. `foundry model list` 를 사용해 장치에서 사용할 수 있는 별칭을 확인하세요.

---

## 실습

### 실습 1: 환경 설정

선택한 샘플에 포함된 종속성 매니페스트를 사용합니다. SDK 세대가 다른 항목을 섞는 대신 설치된 API와 샘플을 일치시킬 수 있습니다.

<details>
<summary><b>🐍 Python</b></summary>

저장소 루트에서 가상 환경을 만들고 활성화합니다:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS 또는 Linux의 경우:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

현재 Foundry 패키지는 `foundry-local-sdk`이며, 다음과 같이 가져옵니다: `foundry_local_sdk`; `openai` 는 클라이언트를 제공합니다. 이전의 `foundry_local` 가져오기와 `FoundryLocalManager(alias)` bootstrap은 레거시 API입니다. [마이그레이션 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

프로젝트는 `foundry-local-sdk` 및 `openai`를 설치합니다. 해당 프로젝트의 `package.json` 에서 SDK 버전을 확인할 수 있습니다. 다른 릴리스의 예제를 사용하기 전에 버전을 확인하세요.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

프로젝트는 Foundry Local 및 OpenAI NuGet 패키지를 사용합니다. 새 프로젝트에는 [현재 SDK 프로젝트 구성](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 과 플랫폼별 실행 공급자 안내를 사용하세요. `0.9.x` WinML 패키지를 참조하는 이전 프로젝트 파일은 레거시입니다. 마이그레이션하지 않은 상태에서 해당 설정을 현재 SDK 안내와 함께 사용하지 마세요.

</details>

### 실습 2: 스트리밍 채팅 완성 실행

실행하기 전에 선택한 트랙의 전체 샘플을 열고 다음 단계를 살펴보세요:

1. **관리자 초기화** 및 카탈로그에서 별칭으로 모델 가져오기.
2. **모델 다운로드 및 로드** 하여 추론할 준비를 합니다.
3. **요청 경로 선택:** Python과 C# 는 로컬 웹 서비스를 사용하며 OpenAI 클라이언트로 요청을 보냅니다. JavaScript는 네이티브 `ChatSession`를 생성하므로 웹 서비스를 시작하지 않습니다.
4. **채팅 완성 요청 보내기** 로드한 모델을 사용합니다. 텍스트 청크가 도착하는 대로 각각 출력한 다음 정리합니다.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

내용을 확인한 [`foundry-local.py`](../../../python/foundry-local.py)다음 `python` 디렉터리에서 실행합니다:

```bash
python foundry-local.py
```

다음을 확인하세요: `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`및 `model.download()` / `model.load()`이후 `manager.start_web_service()`샘플은 다음을 사용해 OpenAI 기본 URL을 구성합니다: `manager.urls[0]`API 키는 이 로컬 엔드포인트를 위한 자리 표시자입니다.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

내용을 확인한 [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)다음 `javascript` 디렉터리에서 실행합니다:

```bash
node foundry-local.mjs
```

관리자는 다음의 반환값입니다: `FoundryLocalManager.create()`입니다. 샘플은 `manager.catalog`를 통해 모델을 가져와 로드한 다음 `ChatSession` 와 `Request`를 생성합니다. 해당 `for await` 루프는 다음에서 텍스트 항목을 출력합니다: `processStreamingRequest()`세션, 모델 및 관리자는 다음에서 정리됩니다: `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

내용을 확인한 [`BasicChat.cs`](../../../csharp/BasicChat.cs)다음 `csharp` 디렉터리에서 실행합니다:

```bash
dotnet run chat
```

다음 단계를 따르세요: `CreateAsync`카탈로그 조회, 다운로드 및 로드, 그리고 OpenAI `ChatClient` 호출. 최신 예제는 다음을 참조하세요: [공식 C# 웹 서버 샘플](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

황금비에 관한 질문에 대한 응답이 표시되어야 합니다. 정확한 문구는 다를 수 있습니다. 처음 실행할 때는 모델이나 실행 공급자를 다운로드하는 데 시간이 걸릴 수 있습니다. 별칭을 사용할 수 없다면 카탈로그에서 다른 채팅 모델을 선택하세요.

> **문제 해결:** OpenAI 클라이언트가 연결되지 않으면 URL을 읽기 전에 웹 서비스가 시작되었는지, 그리고 클라이언트가 해당 URL을 사용하면서 `/v1`를 포함하는지 확인하세요. 임의로 추측한 포트를 사용하지 마세요. 현재 설정 및 공급자 등록 방법은 다음과 비교하세요: [공식 통합 예제](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Windows에서 리디렉션된 Python 출력으로 인해 `UnicodeEncodeError`가 발생하면 샘플을 실행하기 전에 PowerShell에서 `$env:PYTHONIOENCODING = "utf-8"` 를 설정하세요. 모델 응답에는 터미널의 기본 인코딩에 포함되지 않은 문자가 들어 있을 수 있습니다.

### 실습 3: 프롬프트 실험

샘플이 실행되면 한 번에 한 가지씩 변경하고 결과를 비교합니다:

1. 사용자 질문을 바꿔보세요. 모델이 답변하려면 어떤 정보가 필요할까요?
2. 시스템 메시지를 추가해 어시스턴트의 역할을 설명한 다음, 사용자 질문은 그대로 유지하세요.
3. 비스트리밍 완성을 시도해보세요. 클라이언트는 청크를 도착하는 대로 출력하는 대신 완성된 답변 전체를 반환합니다. [통합 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) 에서 사용 중인 언어와 설치된 SDK에 해당하는 내용을 따르세요.
4. 별칭을 사용 가능한 다른 채팅 모델로 바꿔보세요. 다운로드 크기뿐 아니라 응답 시간과 품질도 비교하세요.

별칭은 카탈로그 조회에 사용하는 짧은 이름입니다. `model.id` 은 선택된 변형을 식별합니다. HTTP 클라이언트는 요청에 해당 ID를 사용하지만, JavaScript 네이티브 세션은 모델 객체로 생성됩니다.

### 실습 4: 네이티브 채팅 사용해 보기

위의 Python 및 C# 예제는 로컬 HTTP 엔드포인트를 사용합니다. JavaScript 예제는 프로세스 내에서 실행되는 네이티브 채팅을 사용하므로 해당 엔드포인트를 시작할 필요가 없습니다. 애플리케이션에서 외부 HTTP 클라이언트가 필요하지 않을 때 유용합니다.

SDK 세대에 따라 API가 다릅니다. JavaScript 패키지 2.5.0은 `ChatSession`를 지원합니다. 이전의 직접 `ChatClient` 는 더 이상 사용되지 않습니다. [네이티브 채팅 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) 에서 네이티브 세션을 보여줍니다. 선택한 API에 해당하는 전체 예제와 종속성 버전을 사용하세요.

---

## 핵심 요점

| 개념 | 배운 내용 |
|---------|------------------|
| 제어 평면 | Foundry Local이 모델을 준비하고 관리합니다. |
| 데이터 평면 | 추론 클라이언트가 프롬프트를 보내고 답변을 받습니다. |
| 동적 엔드포인트 | 서비스가 시작된 후 URL을 읽어 다음과 함께 사용합니다: `/v1`. |
| 스트리밍 | 응답이 완성된 메시지 하나로 오는 대신 청크 단위로 도착합니다. |
| 호환성 | Foundry Local은 OpenAI 호환 인터페이스를 지원하지만, 기능과 모델별로 차이가 있을 수 있습니다. |
| 네이티브 채팅 | 프로세스 내 추론은 로컬 HTTP 클라이언트의 대안입니다. |

## 리소스

- [현재 SDK 참조](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK 마이그레이션 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI 호환 추론 통합](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [네이티브 채팅 완성](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## 다음 단계

계속해서 [4부: RAG 애플리케이션 만들기](part4-rag-fundamentals.md) 로컬 모델의 답변을 자신의 문서에 기반해 생성하는 방법을 알아보세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->