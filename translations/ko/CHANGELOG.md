# 변경 로그 — Foundry Local 워크숍

이 워크숍의 모든 주요 변경 사항을 아래에 기록합니다.

---

## 미출시 — SDK 및 워크숍 업데이트

### 변경 사항
- Python, JavaScript 및 C# 샘플과 Zava 백엔드를 Python Agent Framework 커넥터 및 기본 오디오 세션을 포함한 최신 Foundry Local SDK API로 마이그레이션했습니다.
- 워크숍 사전 요구 사항을 Python 3.11–3.14, Node.js 22+ 및 .NET 10으로 업데이트하고 JavaScript 패키지의 엔진 요구 사항을 이에 맞췄습니다.
- 최신 CLI 명령, 모델 기능 검색, SDK 수명 주기 및 사용자 지정 모델 등록을 반영하도록 영어 실습 가이드와 README를 새로 정비했습니다.
- 과거의 알려진 문제 중 현재 SDK 버전 및 하드웨어에서 검증이 필요한 항목을 명확히 했습니다.
- 검증 보고서를 추가하고 안내형 SDK 및 에이전트 연습을 복원했습니다.
- NPU 검증 스크립트가 특정 체크아웃이나 하드웨어 설명에 의존하지 않도록 했습니다.
- 주요 C 프로젝트에 Agent Framework 1.28.0을# 선택하고 단일 에이전트 실습에 해당 버전을 명시했습니다.
- JavaScript SDK를 2.5.0으로 업데이트하고 채팅 및 전사에 기본 세션을 사용했습니다.

### 수정 사항
- 평가 샘플 전반에서 예상치 못한 판정 응답을 일관되게 처리하고 기본 점수를 임의로 만들어내지 않도록 했습니다.
- 접근할 수 없는 Olive 레시피 링크를 이용 가능한 Olive 문서 링크로 교체했습니다.
- JavaScript 웹 서버가 공유 Zava UI를 가리키는 경로를 수정했습니다.
- 업스트림 앵커가 변경된 후 플랫폼 정보 링크를 업데이트했습니다.
- 새로 생성된 샘플 WAV 파일과 로컬 환경 파일의 여러 변형을 무시하도록 했습니다.
- 생성된 오디오 파일이 없거나 비어 있으면 오류로 보고하고 기존 파일은 별도로 집계합니다.
- Python 샘플 및 캡스톤의 린트 문제를 해결했습니다.
- Python 캡스톤의 수정 및 최종 평가 이벤트가 NDJSON 형식을 올바르게 유지하도록 했습니다.
- 잘못된 캡스톤 편집기 결정을 수락으로 처리하지 않고 거부하도록 했습니다.
- JavaScript 및 C# 전사 샘플에서 확장되거나 추가된 RIFF 청크가 포함된 WAV 파일의 PCM 오디오를 보존합니다.
- 샘플 오디오 가이드의 파트 번호, 재생 시간 및 생성 안내를 수정했습니다.

---

## 2026-03-11 — 파트 12 및 13, 웹 UI, Whisper 재작성, WinML/QNN 수정 및 검증

### 추가됨
- **파트 12: Zava Creative Writer용 웹 UI 구축** — 새 실습 가이드 (`labs/part12-zava-ui.md`) NDJSON 스트리밍, 브라우저 `ReadableStream`의 실시간 에이전트 상태 배지 및 기사 텍스트 스트리밍 연습 포함
- **파트 13: 워크숍 완료** — 새로운 요약 실습 (`labs/part13-workshop-complete.md`) 12개 파트 전체 요약, 추가 아이디어 및 리소스 링크 포함
- **Zava UI 프런트엔드:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — 공유되는 바닐라 HTML/CSS/세 백엔드 모두에서 사용하는 JS 브라우저 인터페이스
- **JavaScript HTTP 서버:** `zava-creative-writer-local/src/javascript/server.mjs` — 브라우저 기반 액세스를 위해 오케스트레이터를 감싸는 새로운 Express 스타일 HTTP 서버
- **C# ASP.NET Core 백엔드:** `zava-creative-writer-local/src/csharp-web/Program.cs` 및 `ZavaCreativeWriterWeb.csproj` — UI 제공 및 NDJSON 스트리밍을 위한 새로운 최소 API 프로젝트
- **오디오 샘플 생성기:** `samples/audio/generate_samples.py` — 오프라인 TTS 스크립트. 이를 사용해 `pyttsx3` 파트 9용 Zava 테마 WAV 파일 생성
- **오디오 샘플:** `samples/audio/zava-full-project-walkthrough.wav` 전사 테스트를 위한 새로운 길이가 긴 오디오 샘플
- **검증 스크립트:** `validate-npu-workaround.ps1` — NPU/QNN 해결 방법을 모든 C# 샘플에서 검증하는 자동화된 PowerShell 스크립트
- **Mermaid 다이어그램 SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML 크로스 플랫폼 지원:** 세 개의 C# `.csproj` 파일 (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) 은(는) 이제 크로스 플랫폼 지원을 위해 조건부 TFM 및 상호 배타적인 패키지 참조를 사용합니다. Windows에서는 다음을 사용합니다: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (QNN EP 플러그인을 포함하는 상위 집합). Windows 이외의 플랫폼에서는 다음을 사용합니다: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (기본 SDK). Zava 프로젝트의 하드코딩된 `win-arm64` RID는 자동 감지 방식으로 교체되었습니다. 잘못된 win-arm64 참조가 포함된 `Microsoft.ML.OnnxRuntime.Gpu.Linux` 의 네이티브 자산을 제외하는 전이 종속성 해결 방법을 적용했습니다. 이전의 NPU try/catch 해결 방법을 7개 C# 파일 모두에서 제거했습니다.

### 변경 사항
- **파트 9 (Whisper):** 대대적으로 재작성 — JavaScript가 이제 수동 ONNX Runtime 추론 대신 SDK에 내장된 `AudioClient` (`model.createAudioClient()`) 을(를) 사용합니다. JS/C# `AudioClient` 방식과 Python ONNX Runtime 방식을 반영해 아키텍처 설명, 비교 표 및 파이프라인 다이어그램을 업데이트했습니다.
- **파트 11:** 탐색 링크를 업데이트하여 (이제 파트 12를 가리킵니다); 도구 호출 흐름 및 시퀀스의 렌더링된 SVG 다이어그램을 추가했습니다
- **파트 10:** 워크숍이 끝나는 대신 파트 12로 이동하도록 탐색을 업데이트했습니다
- **Python Whisper (`foundry-local-whisper.py`):** 오디오 샘플을 추가하고 오류 처리를 개선했습니다
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** 다음을 사용하도록 재작성했습니다 `model.createAudioClient()` 을(를) 사용하고 `audioClient.transcribe()` 수동 ONNX Runtime 세션은 사용하지 않습니다
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** API와 함께 정적 UI 파일도 제공하도록 업데이트했습니다
- **Zava C# 콘솔 (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU 해결 방법을 제거했습니다 (이제 WinML 패키지에서 처리합니다)
- **README.md:** 코드 샘플 표 및 백엔드 추가 사항을 포함한 파트 12 섹션을 추가하고, 파트 13 섹션을 추가했으며 학습 목표와 프로젝트 구조를 업데이트했습니다
- **KNOWN-ISSUES.md:** 해결된 문제 제거: Issue #7 (C# SDK NPU 모델 변형 — 이제 WinML 패키지에서 처리합니다). 나머지 문제 번호를 다음으로 다시 매겼습니다: #1–#6. .NET SDK 10.0.104를 반영해 환경 세부 정보를 업데이트했습니다
- **AGENTS.md:** 새 항목을 반영해 프로젝트 구조 트리를 업데이트했습니다: `zava-creative-writer-local` 항목 (`ui/`, `csharp-web/`, `server.mjs`); C# 핵심 패키지 및 조건부 TFM 세부 정보를 업데이트했습니다
- **실습/part2-foundry-local-sdk.md:** 업데이트하여 `.csproj` 조건부 TFM, 상호 배타적인 패키지 참조 및 설명을 포함한 전체 크로스 플랫폼 패턴을 보여주는 예제로 바꿨습니다

### 검증 완료
- 세 개의 C# 프로젝트가 (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) Windows ARM64에서 성공적으로 빌드됩니다
- 채팅 샘플 (`dotnet run chat`): 모델이 다음으로 로드됩니다 `phi-3.5-mini-instruct-qnn-npu:1` WinML을 통한/QNN — NPU 변형이 CPU 대체 경로 없이 직접 로드됩니다
- 에이전트 샘플 (`dotnet run agent`): 다중 턴 대화가 처음부터 끝까지 실행되고 종료 코드 0을 반환합니다
- .NET SDK 9.0.312에서 Foundry Local CLI v0.8.117 및 SDK v0.9.0 사용

---

## 2026-03-11 — 코드 수정, 모델 정리, Mermaid 다이어그램 및 검증

### 수정 사항
- **21개 코드 샘플 모두 (Python 7개, JavaScript 7개, C 7개#):** 종료 시 OGA 메모리 누수 경고를 해결하기 위한 `model.unload()` / `unload_model()` / `model.UnloadAsync()` 정리 작업을 추가했습니다 (알려진 문제 #4)
- **csharp/WhisperTranscription.cs:** 취약한 `AppContext.BaseDirectory` 상대 경로를 `FindSamplesDirectory()` 대신 디렉터리를 거슬러 올라가 `samples/audio` 를 안정적으로 찾도록 교체했습니다 (알려진 문제 #7)
- **csharp/csharp.csproj:** 하드코딩된 `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` 을(를) 사용하고 `$(NETCoreSdkRuntimeIdentifier)` 자동 감지 대체 경로를 적용해 `dotnet run` 이(가) 플래그 없이도 모든 플랫폼에서 `-r` 작동하도록 교체했습니다 ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### 변경 사항
- **파트 8:** 평가 기반 반복 루프의 ASCII 상자 다이어그램을 렌더링된 SVG 이미지로 변환했습니다
- **파트 10:** 컴파일 파이프라인 다이어그램의 ASCII 화살표를 렌더링된 SVG 이미지로 변환했습니다
- **파트 11:** 도구 호출 흐름 및 시퀀스 다이어그램을 렌더링된 SVG 이미지로 변환했습니다
- **파트 10:** "워크숍 완료!" 섹션을 파트 11로 이동했습니다 (마지막 실습); 해당 섹션을 "다음 단계" 링크로 교체했습니다
- **KNOWN-ISSUES.md:** CLI v0.8.117을 기준으로 모든 문제를 전면 재검증했습니다. 해결된 항목 제거: OGA 메모리 누수 (정리 작업 추가), Whisper 경로 (FindSamplesDirectory), HTTP 500 지속 추론 (재현되지 않음, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice 제한 사항 (이제 다음과 함께 작동합니다 `"required"` 및 qwen2.5-0.5b의 특정 함수 타기팅). JS Whisper 문제를 업데이트했습니다. 이제 모든 파일이 빈/바이너리 출력을 반환합니다 (v0.9.x에서 발생한 회귀로 심각도를 Major로 상향했습니다). 업데이트된 #4개의 C# 자동 감지 해결 방법이 적용된 RID 및 [#497](https://github.com/microsoft/Foundry-Local/issues/497) 링크. 열린 문제는 7개 남았습니다.
- **javascript/foundry-local-whisper.mjs:** 정리 변수 이름을 수정했습니다 (`whisperModel` → `model`)

### 검증 완료
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — 정리 작업을 포함해 성공적으로 실행됨
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — 정리 작업을 포함해 성공적으로 실행됨
- C#: `dotnet build` 경고 0개, 오류 0개로 성공 (net9.0 대상)
- Python 파일 7개 모두 `py_compile` 구문 검사를 통과합니다
- JavaScript 파일 7개 모두 `node --check` 구문 검증을 통과합니다

---

## 2026-03-10 — 파트 11: 도구 호출, SDK API 확장 및 모델 지원 범위

### 추가됨
- **파트 11: 로컬 모델을 사용한 도구 호출** — 새 실습 가이드 (`labs/part11-tool-calling.md`) 도구 스키마, 다중 턴 흐름, 여러 도구 호출, 사용자 지정 도구, ChatClient 도구 호출 및 `tool_choice`
- **Python 샘플:** `python/foundry-local-tool-calling.py` — 도구 호출에 `get_weather`/`get_population` OpenAI SDK 도구 사용
- **JavaScript 샘플:** `javascript/foundry-local-tool-calling.mjs` — SDK의 기본 `ChatClient` (`model.createChatClient()`)
- **C# 샘플:** `csharp/ToolCalling.cs` — 도구 호출에 `ChatTool.CreateFunctionTool()` OpenAI C# SDK와 함께
- **파트 2, 연습 7:** 기본 `ChatClient` — `model.createChatClient()` (JS) 및 `model.GetChatClientAsync()` (C#) 를 OpenAI SDK의 대안으로 사용
- **파트 2, 연습 8:** 모델 변형 및 하드웨어 선택 — `selectVariant()`, `variants`, NPU 변형 표 (모델 7개)
- **파트 2, 연습 9:** 모델 업그레이드 및 카탈로그 업데이트 — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **파트 2, 연습 10:** 추론 모델 — `phi-4-mini-reasoning` 을(를) 사용한 `<think>` 태그 구문 분석 예제
- **파트 3, 연습 4:** `createChatClient` 를 OpenAI SDK의 대안으로 사용하고 스트리밍 콜백 패턴 문서를 포함합니다
- **AGENTS.md:** 도구 호출, ChatClient 및 추론 모델 코딩 규칙을 추가했습니다

### 변경 사항
- **파트 1:** 모델 카탈로그를 확장하여 phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo를 추가했습니다
- **파트 2:** API 참조 표를 확장하여 다음을 추가했습니다: `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **파트 2:** 새 연습을 추가하기 위해 연습 7–9의 번호를 10–13으로 다시 매겼습니다
- **파트 3:** 주요 요약 표에 기본 ChatClient를 포함하도록 업데이트했습니다
- **README.md:** 코드 샘플 표가 포함된 파트 11 섹션을 추가하고 학습 목표를 추가했습니다: 파트 #11; 프로젝트 구조 트리를 업데이트했습니다
- **csharp/Program.cs:** 을(를) 추가했습니다 `toolcall` CLI 라우터에 case를 추가하고 도움말 텍스트를 업데이트했습니다

---

## 2026-03-09 — SDK v0.9.0 업데이트, 영국식 영어 및 검증

### 변경 사항
- **모든 코드 샘플 (Python, JavaScript, C#):** 를 Foundry Local SDK v0.9.0 API로 업데이트하고 누락된 `await catalog.getModel()` (항목을 수정했으며 `await`), `FoundryLocalManager` 초기화 패턴을 업데이트하고 엔드포인트 검색 문제를 수정했습니다
- **모든 실습 가이드 (파트 1–10):** 를 영국식 영어로 변환했습니다 (예: colour, catalogue, optimised 등.)
- **모든 실습 가이드:** v0.9.0 API 범위에 맞게 SDK 코드 예제 업데이트
- **모든 실습 가이드:** API 참조 표와 연습 코드 블록 업데이트
- **JavaScript 중요 수정:** 누락된 항목 추가 `await` 에 `catalog.getModel()` — 다음을 반환했습니다: `Promise` 가 아닌 `Model` 객체로, 이후 단계에서 오류를 알리지 않고 실패를 일으켰습니다

### 검증 완료
- 모든 Python 샘플이 Foundry Local 서비스에서 성공적으로 실행됨
- 모든 JavaScript 샘플이 성공적으로 실행됨 (Node.js 18 이상)
- C# .NET 9.0에서 프로젝트 빌드 및 실행 (net8.0 SDK 어셈블리와의 순방향 호환성)
- 워크숍 전반에 걸쳐 29개 파일 수정 및 검증

---

## 파일 색인

| 파일 | 최근 업데이트 | 설명 |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | 모델 카탈로그 확장 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | 새 연습 7~10, API 표 확장 |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | 새 연습 4 (ChatClient)및 핵심 요점 업데이트 |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 및 영국식 영어 |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 및 영국식 영어 |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 및 영국식 영어 |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 및 영국식 영어 |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid 다이어그램 |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 및 영국식 영어 |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid 다이어그램, Workshop Complete를 파트 11로 이동 |
| `labs/part11-tool-calling.md` | 2026-03-11 | 새 실습, Mermaid 다이어그램, Workshop Complete 섹션 |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | 새 도구 호출 샘플 |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | 새 도구 호출 샘플 |
| `csharp/ToolCalling.cs` | 2026-03-10 | 새 도구 호출 샘플 |
| `csharp/Program.cs` | 2026-03-10 | 추가됨 `toolcall` CLI 명령 |
| `README.md` | 2026-03-10 | 파트 11, 프로젝트 구조 |
| `AGENTS.md` | 2026-03-10 | 도구 호출 및 ChatClient 규칙 |
| `KNOWN-ISSUES.md` | 2026-03-11 | 해결된 이슈 제거 #7개, 미해결 이슈 6개 남음 |
| `csharp/csharp.csproj` | 2026-03-11 | 크로스 플랫폼 TFM, WinML/기본 SDK 조건부 참조 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | 크로스 플랫폼 TFM, RID 자동 감지 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | 크로스 플랫폼 TFM, RID 자동 감지 |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU try 제거/catch 우회 처리 |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU try 제거/catch 우회 처리 |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU try 제거/catch 우회 처리 |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU try 제거/catch 우회 처리 |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU try 제거/catch 우회 처리 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | 크로스 플랫폼 .csproj 예제 |
| `AGENTS.md` | 2026-03-11 | C 업데이트# 패키지 및 TFM 세부 정보 |
| `CHANGELOG.md` | 2026-03-11 | 이 파일 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->