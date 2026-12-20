# 코딩 에이전트 지침

이 파일은 AI 코딩 에이전트에 필요한 맥락을 제공합니다 (GitHub Copilot, Copilot Workspace, Codex 등) 이 저장소에서 작업할 때.

## 프로젝트 개요

이 프로젝트는 **실습 워크숍** 을 위한 것으로, [Foundry Local](https://foundrylocal.ai) 을 사용해 AI 애플리케이션을 구축합니다. Foundry Local은 OpenAI 호환 API를 통해 언어 모델을 온디바이스에서 다운로드하고 관리하며 제공하는 경량 런타임입니다. 워크숍에는 단계별 실습 안내서와 Python, JavaScript, C 샘플 코드가 포함되어 있습니다.#.

## 저장소 구조

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## 언어 및 프레임워크 세부 정보

### Python
- **위치:** `python/`, `zava-creative-writer-local/src/api/`
- **종속성:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **주요 패키지:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **워크숍에서 지원하는 범위:** Python 3.11–3.14 (Agent Framework 커넥터 요구 사항)
- **실행:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **위치:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **종속성:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **주요 패키지:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** 두 JavaScript 매니페스트 모두 버전을 고정합니다 `foundry-local-sdk` 2.5.0.
- **모듈 시스템:** ES 모듈 (`.mjs` 파일, `"type": "module"`)
- **최소 버전:** Node.js 22 이상
- **실행:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **위치:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **프로젝트 파일:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **주요 패키지:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **대상:** .NET 10.0 (조건부 TFM: `net10.0-windows10.0.26100` Windows에서는, `net10.0` 그 외 환경에서는)
- **실행:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## 코딩 규칙

### 일반
- 모든 코드 샘플은 **자체적으로 완결된 단일 파일 예제이며** 공유 유틸리티 라이브러리나 추상화는 사용하지 않습니다.
- 각 샘플은 자체 종속성을 설치한 후 독립적으로 실행됩니다.
- API 키는 다음과 같이 명백히 가짜인 자리 표시자입니다. `"foundry-local"` 또는 `"not-required"`.
- 실행 중에 동적 로컬 서비스 URL을 검색합니다 (`manager.urls[0]` Python 및 JavaScript에서는)그런 다음 여기에 `/v1` 를 추가해 OpenAI 클라이언트에 사용합니다.
- Foundry Local SDK가 서비스 시작과 엔드포인트 검색을 처리하므로, 포트를 하드 코딩하기보다 SDK 패턴을 우선 사용하세요.

### Python
- 사용 `openai` SDK와 함께 `OpenAI(base_url=..., api_key="not-required")`.
- 초기화합니다 `FoundryLocalManager` 와 함께 `Configuration` 에서 `foundry_local_sdk`그런 다음 다음을 사용합니다 `FoundryLocalManager.instance` SDK가 관리하는 수명 주기에 사용합니다.
- 스트리밍: 다음을 반복합니다 `stream` 객체를 `for chunk in stream:`.
- 샘플 파일에는 타입 주석이 없습니다 (워크숍 학습자가 쉽게 이해할 수 있도록 샘플을 간결하게 유지합니다).

### JavaScript
- ES 모듈 구문: `import ... from "..."`.
- 다음을 사용해 관리자를 만들고 `FoundryLocalManager.create({ appName })`그런 다음 다음을 통해 모델을 가져와 로드합니다 `manager.catalog`.
- 네이티브 채팅에는 다음을 사용합니다 `ChatSession`, `Request` 및 `Item`다음을 소비합니다 `processStreamingRequest()` 와 함께 `for await` 세션과 관리자를 정리합니다.
- Whisper 샘플은 다음을 사용합니다 `AudioSession` 및 `Item.audioFromUri()`반환된 항목을 검사합니다 `speechResult` 텍스트.
- OpenAI 호환 HTTP 샘플에서는 웹 서비스를 시작하고 다음을 사용합니다 `OpenAI` 에서 `"openai"` 검색한 URL과 함께 사용합니다.
- 최상위 `await` 를 전체에서 사용합니다.

### C#
- nullable을 활성화하고 암시적 using 및 .NET 10을 사용합니다.
- 사용 `FoundryLocalManager.CreateAsync()` 및 `manager.StartWebServiceAsync()` SDK가 관리하는 수명 주기에 사용합니다.
- 스트리밍: `CompleteChatStreaming()` 와 함께 `foreach (var update in completionUpdates)`.
- 메인 `csharp/Program.cs` 은 정적 메서드로 분기하는 CLI 라우터입니다 `RunAsync()` 메서드.

### 도구 호출
- 도구 호출 지원은 모델 및 변형에 따라 다릅니다. 최신 카탈로그 메타데이터를 확인하세요.
- 도구 스키마는 OpenAI 함수 호출 JSON 형식을 따릅니다 (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- 대화는 여러 차례에 걸쳐 진행됩니다. 사용자 → 어시스턴트 (tool_calls) → 도구 (결과) → 어시스턴트 (최종 답변).
- 도구 결과 메시지의 `tool_call_id` 는 모델의 도구 호출에 있는 `id` 와 일치해야 합니다.
- 샘플은 OpenAI 호환 클라이언트를 사용합니다. C에서는# 를 사용해 도구를 정의합니다 `ChatTool.CreateFunctionTool()`.

### 네이티브 SDK 클라이언트
- JavaScript SDK 2.5.0은 네이티브 `ChatSession` 및 `AudioSession`를 지원합니다. 기존 직접 호출 방식의 `ChatClient` 및 `AudioClient` 는 더 이상 사용되지 않습니다. `completeStreamingChat()` 는 비동기 이터러블을 반환합니다.
- JavaScript 도구 호출 샘플은 직접 호출 방식의 `ChatClient` 메시지 유효성 검사에서 콘텐츠가 null인 어시스턴트 도구 호출을 거부하므로 OpenAI 호환 HTTP를 계속 사용합니다.
- 네이티브 API는 SDK 버전에 따라 다릅니다. 설치된 패키지에 해당하는 [최신 SDK 참조 문서](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 의 예제를 사용하세요.

### 추론 모델
- 추론 마커는 모델별로 다릅니다. 마커를 파싱하기 전에 선택한 모델의 문서를 확인하세요.

## 실습 안내서

실습 파일은 다음 위치에 있습니다 `labs/` Markdown 형식이며 일관된 구조를 따릅니다:
- 로고 머리글 이미지
- 제목 및 목표 안내 상자
- 개요, 학습 목표, 사전 요구 사항
- 다이어그램이 포함된 개념 설명 섹션
- 코드 블록과 예상 출력이 있는 번호 매기기 실습
- 요약 표, 핵심 요점, 추가 자료
- 다음 부분으로 이동하는 링크

실습 콘텐츠를 편집할 때:
- 기존 Markdown 서식 스타일과 섹션 계층 구조를 유지하세요.
- 코드 블록에는 언어를 지정해야 합니다 (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- 운영 체제에 따라 달라지는 셸 명령은 bash 및 PowerShell 버전을 모두 제공하세요.
- 다음을 사용하세요 `> **Note:**`, `> **Tip:**`및 `> **Troubleshooting:**` 안내 상자 스타일을 사용하세요.
- 표에는 다음 형식을 사용합니다 `| Header | Header |` 파이프 형식.

## 빌드 및 테스트 명령

| 작업 | 명령 |
|--------|---------|
| **Python 샘플** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS 샘플** | `cd javascript && npm install && node <script>.mjs` |
| **C# 샘플** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (웹)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (웹)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **다이어그램 생성** | `npx mmdc -i <input>.mmd -o <output>.svg` (루트 권한이 필요합니다 `npm install`) |

## 외부 종속성

- **Foundry Local CLI** CLI 실습에서 사용합니다 (`winget install Microsoft.FoundryLocal` 또는 `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK의 선택적 **Foundry Local 웹 서비스** 는 동적 포트에서 OpenAI 호환 REST API를 제공합니다.
- 어떤 샘플을 실행하는 데도 클라우드 서비스, API 키 또는 Azure 구독이 필요하지 않습니다.
- 파트 10 (사용자 지정 모델) 에는 추가로 다음이 필요합니다 `onnxruntime-genai` 그리고 Hugging Face에서 모델 가중치를 다운로드합니다.

## 커밋하면 안 되는 파일

다음 파일은 `.gitignore` 에서 제외해야 하며 (대부분의 경우 제외합니다):
- `.venv/` — Python 가상 환경
- `node_modules/` — npm 종속성
- `models/` — 컴파일된 ONNX 모델 출력 (— 파트 10에서 생성되는 대용량 바이너리 파일)
- `cache_dir/` — Hugging Face 모델 다운로드 캐시
- `.olive-cache/` — Microsoft Olive 작업 디렉터리
- `samples/audio/*.wav` — 생성된 오디오 샘플 (다음을 통해 다시 생성됩니다 `python samples/audio/generate_samples.py`)
- 일반적인 Python 빌드 산출물 (`__pycache__/`, `*.egg-info/`, `dist/`등.)

## 라이선스

MIT — 다음을 참조하세요 `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->