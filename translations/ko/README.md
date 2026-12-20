<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local 워크숍 - 온디바이스 AI 앱 빌드

자신의 컴퓨터에서 언어 모델을 실행하고 다음을 사용해 지능형 애플리케이션을 빌드하는 실습형 워크숍 [Foundry Local](https://foundrylocal.ai) 및 [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local이란??** Foundry Local은 하드웨어에서 언어 모델을 완전히 다운로드하고 관리하며 제공할 수 있는 경량 런타임입니다. 다음을 제공하므로 **OpenAI 호환 API** OpenAI와 통신하는 모든 도구나 SDK를 연결할 수 있으며, 클라우드 계정이 필요하지 않습니다.

### 🌐 다국어 지원

#### GitHub Action을 통해 지원 (자동 업데이트로 항상 최신 상태 유지)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[아랍어](../ar/README.md) | [벵골어](../bn/README.md) | [불가리아어](../bg/README.md) | [버마어 (미얀마)](../my/README.md) | [중국어 (간체)](../zh-CN/README.md) | [중국어 (번체, 홍콩)](../zh-HK/README.md) | [중국어 (번체, 마카오)](../zh-MO/README.md) | [중국어 (번체, 대만)](../zh-TW/README.md) | [크로아티아어](../hr/README.md) | [체코어](../cs/README.md) | [덴마크어](../da/README.md) | [네덜란드어](../nl/README.md) | [에스토니아어](../et/README.md) | [핀란드어](../fi/README.md) | [프랑스어](../fr/README.md) | [독일어](../de/README.md) | [그리스어](../el/README.md) | [히브리어](../he/README.md) | [힌디어](../hi/README.md) | [헝가리어](../hu/README.md) | [인도네시아어](../id/README.md) | [이탈리아어](../it/README.md) | [일본어](../ja/README.md) | [칸나다어](../kn/README.md) | [크메르어](../km/README.md) | [한국어](./README.md) | [리투아니아어](../lt/README.md) | [말레이어](../ms/README.md) | [말라얄람어](../ml/README.md) | [마라티어](../mr/README.md) | [네팔어](../ne/README.md) | [나이지리아 피진어](../pcm/README.md) | [노르웨이어](../no/README.md) | [페르시아어 (파르시어)](../fa/README.md) | [폴란드어](../pl/README.md) | [포르투갈어 (브라질)](../pt-BR/README.md) | [포르투갈어 (포르투갈)](../pt-PT/README.md) | [펀자브어 (구르무키)](../pa/README.md) | [루마니아어](../ro/README.md) | [러시아어](../ru/README.md) | [세르비아어 (키릴 문자)](../sr/README.md) | [슬로바키아어](../sk/README.md) | [슬로베니아어](../sl/README.md) | [스페인어](../es/README.md) | [스와힐리어](../sw/README.md) | [스웨덴어](../sv/README.md) | [타갈로그어 (필리핀어)](../tl/README.md) | [타밀어](../ta/README.md) | [텔루구어](../te/README.md) | [태국어](../th/README.md) | [터키어](../tr/README.md) | [우크라이나어](../uk/README.md) | [우르두어](../ur/README.md) | [베트남어](../vi/README.md)

> **로컬에서 직접 복제하려면?**
>
> 이 저장소에는 50개 이상의 언어 번역이 포함되어 있어 다운로드 크기가 크게 늘어납니다. 번역 없이 복제하려면 스파스 체크아웃을 사용하세요:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 이렇게 하면 훨씬 빠르게 다운로드하면서 과정을 완료하는 데 필요한 모든 파일을 가져올 수 있습니다.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## 학습 목표

이 워크숍을 마치면 다음을 할 수 있습니다:

| # | 목표 |
|---|-----------|
| 1 | Foundry Local을 설치하고 CLI로 모델 관리 |
| 2 | Foundry Local SDK API를 익혀 프로그래밍 방식으로 모델 관리 |
| 3 | Python, JavaScript 및 C SDK를 사용해 로컬 추론 서버에 연결# SDK |
| 4 | 검색 증강 생성 (RAG) 파이프라인을 구축해 자체 데이터에 근거한 답변 생성 |
| 5 | 지속적인 지침과 페르소나를 갖춘 AI 에이전트 생성 |
| 6 | 피드백 루프를 포함한 다중 에이전트 워크플로 오케스트레이션 |
| 7 | 프로덕션 수준의 캡스톤 앱인 Zava Creative Writer 살펴보기 |
| 8 | 골든 데이터셋과 LLM 심판 채점으로 평가 프레임워크 구축 |
| 9 | Whisper로 오디오 전사 - Foundry Local SDK를 사용해 음성을 텍스트로 온디바이스 변환 |
| 10 | ONNX Runtime GenAI와 Foundry Local로 사용자 지정 모델이나 Hugging Face 모델을 컴파일하고 실행 |
| 11 | 도구 호출 패턴을 통해 로컬 모델이 외부 함수를 호출하도록 설정 |
| 12 | 실시간 스트리밍을 지원하는 Zava Creative Writer 브라우저 기반 UI 구축 |

---

## 사전 요구 사항

| 요구 사항 | 세부 정보 |
|-------------|---------|
| <strong>하드웨어</strong> | 요구 사항은 모델 및 실행 공급자에 따라 다릅니다. 선택한 변형 모델에 맞는 메모리와 디스크 공간을 충분히 확보하세요. |
| **OS** | Windows, Apple silicon 기반 macOS 또는 지원되는 Linux. 자세한 내용은 [지원 플랫폼](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | 다음을 통해 설치 `winget install Microsoft.FoundryLocal` (Windows) 또는 `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). 설치 세부 정보는 [CLI 참조](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) 및 [릴리스](https://github.com/microsoft/Foundry-Local/releases) 를 확인하세요. |
| **언어 런타임** | **Python 3.11–3.14**, **.NET 10 SDK**, 또는 **Node.js 22+**, 선택한 트랙에 따라 |
| **Git** | 이 저장소를 복제하는 데 필요 |

---

## 시작하기

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| 언어 | 빠른 시작 |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## 워크숍 파트

### 파트 1: Foundry Local 시작하기

**실습 가이드:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local이란 무엇이며 어떻게 작동하는가
- Windows 및 macOS에 CLI 설치
- 모델 살펴보기 - 목록 보기, 다운로드, 실행
- 모델 별칭 및 동적 포트 이해

---

### 파트 2: Foundry Local SDK 심층 분석

**실습 가이드:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- 애플리케이션 개발에 CLI 대신 SDK를 사용하는 이유
- Python, JavaScript 및 C의 최신 SDK 패턴#
- 서비스 관리, 카탈로그 탐색, 모델 수명 주기 (다운로드, 로드, 언로드)
- 빠른 시작 패턴: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- 모델 메타데이터, 별칭, 하드웨어에 따른 변형 선택

---

### 파트 3: SDK 및 API

**실습 가이드:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Python, JavaScript 및 C에서 Foundry Local에 연결#
- Foundry Local SDK를 사용해 프로그래밍 방식으로 서비스 관리
- OpenAI 호환 API를 통한 스트리밍 채팅 완료
- 각 언어의 SDK 메서드 참조

**코드 샘플:**

| 언어 | 파일 | 설명 |
|----------|------|-------------|
| Python | `python/foundry-local.py` | 기본 스트리밍 채팅 |
| C# | `csharp/BasicChat.cs` | .NET을 사용한 스트리밍 채팅 |
| JavaScript | `javascript/foundry-local.mjs` | Node.js를 사용한 스트리밍 채팅 |

---

### 파트 4: 검색 증강 생성 (RAG)

**실습 가이드:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG란 무엇이며 왜 중요한가
- 메모리 내 지식 베이스 구축
- 점수를 활용한 키워드 중복 검색
- 근거를 갖춘 시스템 프롬프트 구성
- 온디바이스에서 전체 RAG 파이프라인 실행

**코드 샘플:**

| 언어 | 파일 |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### 파트 5: AI 에이전트 빌드

**실습 가이드:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- AI 에이전트란 무엇인가 (일반적인 LLM 호출과 비교)
- 패턴 및 Microsoft Agent Framework `ChatAgent` 패턴과 Microsoft Agent Framework
- 시스템 지침, 페르소나, 다중 턴 대화
- 구조화된 출력 (JSON) 에이전트에서

**코드 샘플:**

| 언어 | 파일 | 설명 |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent Framework를 사용하는 단일 에이전트 |
| C# | `csharp/SingleAgent.cs` | 단일 에이전트 (ChatAgent 패턴) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | 단일 에이전트 (ChatAgent 패턴) |

---

### 파트 6: 다중 에이전트 워크플로

**실습 가이드:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- 다중 에이전트 파이프라인: 조사자 → 작성자 → 편집자
- 순차적 오케스트레이션과 피드백 루프
- 공유 구성 및 구조화된 인계
- 나만의 다중 에이전트 워크플로 설계

**코드 샘플:**

| 언어 | 파일 | 설명 |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | 3개 에이전트 파이프라인 |
| C# | `csharp/MultiAgent.cs` | 3개 에이전트 파이프라인 |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | 3개 에이전트 파이프라인 |

---

### 파트 7: Zava Creative Writer - 캡스톤 애플리케이션

**실습 가이드:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- 특화 에이전트 4개로 구성된 프로덕션 스타일의 다중 에이전트 앱
- 평가자 주도 피드백 루프를 갖춘 순차 파이프라인
- 스트리밍 출력, 제품 카탈로그 검색, 구조화된 JSON 인계
- Python으로 전체 구현 (FastAPI), JavaScript (Node.js CLI), C# (.NET 콘솔)

**코드 샘플:**

| 언어 | 디렉터리 | 설명 |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | 오케스트레이터가 포함된 FastAPI 웹 서비스 |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI 애플리케이션 |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 콘솔 애플리케이션 |

---

### 파트 8: 평가 주도 개발

**실습 가이드:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- 골든 데이터셋을 사용해 AI 에이전트의 체계적인 평가 프레임워크 구축
- 규칙 기반 검사 (길이, 키워드 포함 범위, 금지 용어) + LLM 심판 채점
- 프롬프트 변형을 나란히 비교하고 종합 점수표 작성
- 파트 7의 Zava Editor 에이전트 패턴을 오프라인 테스트 모음으로 확장
- Python, JavaScript 및 C# 트랙

**코드 샘플:**

| 언어 | 파일 | 설명 |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | 평가 프레임워크 |
| C# | `csharp/AgentEvaluation.cs` | 평가 프레임워크 |
| JavaScript | `javascript/foundry-local-eval.mjs` | 평가 프레임워크 |

---

### 파트 9: Whisper를 사용한 음성 전사

**실습 가이드:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- 로컬에서 실행되는 OpenAI Whisper를 사용한 음성-텍스트 전사
- 개인정보 보호 우선 오디오 처리 - 오디오는 기기 외부로 전송되지 않습니다
- Python, JavaScript 및 C# 트랙; JavaScript 샘플은 기본 제공 `AudioSession`
- 실습에 사용할 Zava 테마 샘플 오디오 파일 포함

**코드 샘플:**

| 언어 | 파일 | 설명 |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper 음성 전사 |
| C# | `csharp/WhisperTranscription.cs` | Whisper 음성 전사 |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper 음성 전사 |

> **참고:** 이 샘플에서는 Foundry Local SDK를 사용해 Whisper 모델을 다운로드하고 로드한 다음, 기본 오디오 세션 또는 클라이언트로 전사합니다. 사용 가능한 Whisper 별칭은 카탈로그에서 확인하세요. 모델을 다운로드하려면 인터넷에 연결되어 있어야 하며, 추론은 로컬에서 실행됩니다.

---

### 파트 10: 사용자 지정 모델 또는 Hugging Face 모델 사용

**실습 가이드:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ONNX Runtime GenAI 모델 빌더를 사용해 Hugging Face 모델을 최적화된 ONNX 형식으로 컴파일
- 하드웨어별 컴파일 (CPU, NVIDIA GPU, DirectML, WebGPU) 및 양자화 (int4, fp16, bf16)
- Foundry Local용 채팅 템플릿 구성 파일 만들기
- 컴파일된 모델을 Foundry Local 캐시에 추가
- CLI, REST API, OpenAI SDK를 통해 사용자 지정 모델 실행
- 참조 예제: Qwen 컴파일/Qwen3-0.6B 엔드투엔드

---

### 파트 11: 로컬 모델을 사용한 도구 호출

**실습 가이드:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- 로컬 모델에서 외부 함수를 호출할 수 있도록 설정 (도구/함수 호출)
- OpenAI 함수 호출 형식을 사용해 도구 스키마 정의
- 여러 차례에 걸친 도구 호출 대화 흐름 처리
- 로컬에서 도구 호출을 실행하고 결과를 모델에 반환
- 도구 호출을 사용하기 전에 모델 기능 확인
- 도구 호출에 OpenAI 호환 클라이언트 사용

**코드 샘플:**

| 언어 | 파일 | 설명 |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | 날씨 도구를 사용한 도구 호출/인구 도구 |
| C# | `csharp/ToolCalling.cs` | .NET을 사용한 도구 호출 |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | OpenAI 클라이언트를 사용한 도구 호출 |

---

### 파트 12: Zava Creative Writer용 웹 UI 만들기

**실습 가이드:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writer에 브라우저 기반 프런트엔드 추가
- Python에서 공유 UI 제공 (FastAPI), JavaScript (Node.js HTTP), 및 C# (ASP.NET Core)
- Fetch API와 ReadableStream을 사용해 브라우저에서 스트리밍 NDJSON 처리
- 실시간 에이전트 상태 배지 및 기사 텍스트 스트리밍

**코드 (공유 UI):**

| 파일 | 설명 |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | 페이지 레이아웃 |
| `zava-creative-writer-local/ui/style.css` | 스타일 지정 |
| `zava-creative-writer-local/ui/app.js` | 스트림 리더 및 DOM 업데이트 로직 |

**백엔드 추가 항목:**

| 언어 | 파일 | 설명 |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | 정적 UI 제공 기능 추가 |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | 오케스트레이터를 감싸는 새 HTTP 서버 |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | 새 ASP.NET Core 최소 API 프로젝트 |

---

### 파트 13: 워크숍 완료

**실습 가이드:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- 전체 12개 파트에서 만든 모든 항목 요약
- 애플리케이션을 확장하는 추가 아이디어
- 리소스 및 문서 링크

---

## 프로젝트 구조

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## 리소스

| 리소스 | 링크 |
|----------|------|
| Foundry Local 웹사이트 | [foundrylocal.ai](https://foundrylocal.ai) |
| 모델 카탈로그 | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| 시작 가이드 | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK 참조 | [Microsoft Learn - SDK 참조](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## 라이선스

이 프로젝트는 다음 라이선스에 따라 제공됩니다 [MIT 라이선스](../../LICENSE).

---

**즐겁게 만들어 보세요!! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->