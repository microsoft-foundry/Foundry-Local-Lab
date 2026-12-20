# 파트 1: Foundry Local 시작하기

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Foundry Local이란?

[Foundry Local](https://foundrylocal.ai) AI 모델을 실행할 수 있습니다 **컴퓨터에서 직접**, Azure 구독 없이 사용할 수 있습니다. 처음 모델과 실행 공급자를 다운로드할 때는 인터넷 연결이 필요하지만, 설정을 마치면 추론은 로컬에서 실행됩니다. 주요 기능은 다음과 같습니다.

- **모델을 다운로드하고 로컬에서 실행** 하드웨어에 맞게 자동 최적화 (GPU, CPU 또는 NPU)
- **OpenAI 호환 API 제공** 익숙한 SDK와 도구를 사용할 수 있습니다
- **Azure 구독 불필요** 가입 없이 설치하고 바로 개발을 시작하세요

컴퓨터에서 온전히 실행되는 나만의 비공개 AI를 갖는다고 생각해 보세요.

## 학습 목표

이 실습을 마치면 다음을 수행할 수 있습니다.

- 운영 체제에 Foundry Local CLI 설치
- 모델 별칭이 무엇이고 어떻게 작동하는지 이해
- 첫 번째 로컬 AI 모델을 다운로드하고 실행
- 명령줄에서 로컬 모델에 채팅 메시지 보내기
- 로컬 AI 모델과 클라우드 호스팅 AI 모델의 차이 이해

---

## 사전 요구 사항

### 시스템 요구 사항

| 요구 사항 | 최소 사양 | 권장 사양 |
|-------------|---------|-------------|
| **RAM** | 모델에 따라 다름 | 실습 예제에는 8GB 이상 |
| **디스크 공간** | 모델 및 실행 공급자에 따라 다름 | 실습 다운로드용 여유 공간 10GB |
| **CPU / GPU / NPU** | 지원되는 장치 및 실행 공급자 | 장치의 [하드웨어 안내](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) 를 확인하세요 |
| **OS** | Windows, Apple Silicon 기반 macOS 또는 지원되는 Linux | 자세한 내용은 [플랫폼 정보](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **참고:** 별칭은 하드웨어에서 사용할 수 있는 변형을 선택합니다. 사용할 수 있는 CPU, GPU 및 NPU 공급자는 장치, 드라이버 및 모델에 따라 다릅니다.

### Foundry Local CLI 설치

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** 사용 가능한 Linux 패키지와 플랫폼 요구 사항은 [Foundry Local 릴리스](https://github.com/microsoft/Foundry-Local/releases) 에서 확인하세요.

설치를 확인합니다.
```bash
foundry --version
```

---

## 실습

### 실습 1: 사용 가능한 모델 살펴보기

Foundry Local에는 사전 최적화된 오픈 소스 모델 카탈로그가 포함되어 있습니다. 목록을 확인합니다.

```bash
foundry model list
```

카탈로그에는 다음과 같은 채팅 모델이 포함되어 있습니다: `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` 및 `qwen3-0.6b`, 다음과 같은 음성 모델도 있습니다: `whisper-base` 및 `whisper-large-v3-turbo`. 사용 가능 여부, 다운로드 크기 및 지원 기능은 모델 변형에 따라 다릅니다. 현재 카탈로그를 살펴보려면 `foundry model info <alias>` 및 `foundry model list --variants` 을 사용하세요.

> **모델 별칭이란 무엇인가요?** 와 같은 별칭은 `phi-3.5-mini` 짧은 모델 이름입니다. Foundry Local은 하드웨어에 맞는 사용 가능한 변형을 선택합니다. 특정 장치가 필요하면 변형 ID를 지정하세요.

### 실습 2: 첫 모델 실행

모델을 다운로드하고 대화형으로 채팅을 시작합니다.

```bash
foundry run phi-3.5-mini
```

이 명령을 처음 실행하면 Foundry Local은 다음 작업을 수행합니다.
1. 하드웨어 감지
2. 최적의 모델 변형 다운로드 (몇 분 정도 걸릴 수 있습니다)
3. 모델을 메모리에 로드
4. 대화형 채팅 세션 시작

다음과 같은 질문을 해 보세요.
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

종료하려면 `exit` 을 입력하거나 `Ctrl+C` 을 누르세요.

### 실습 3: 모델 미리 다운로드

채팅을 시작하지 않고 모델만 다운로드하려면 다음을 실행합니다.

```bash
foundry model download phi-3.5-mini
```

컴퓨터에 이미 다운로드된 모델을 확인합니다.

```bash
foundry cache list
```

### 실습 4: 아키텍처 이해하기

SDK를 사용하면 애플리케이션에서 추론을 실행하거나 선택적으로 **로컬 HTTP 서비스** 를 OpenAI 호환 REST API와 함께 제공할 수 있습니다. 이 실습에서 서비스 기반 예제를 사용하려면 다음을 따르세요.

1. 클라이언트가 HTTP 액세스를 필요로 할 때 로컬 서비스를 시작합니다.
2. 포트를 임의로 가정하지 말고 서비스의 엔드포인트를 확인합니다. CLI 서비스에서는 `foundry server status` 를 사용하고, SDK 관리 서비스에서는 SDK의 엔드포인트 정보를 사용합니다.
3. 호환되는 클라이언트 라이브러리로 해당 엔드포인트에 요청을 보냅니다.

![Foundry Local 아키텍처](../../../translated_images/ko/part1-architecture.f6887b84d23f9e1d.webp)

> **중요:** 로컬 서비스는 동적 포트나 구성된 포트를 사용할 수 있습니다. 요청을 보내기 전에 현재 엔드포인트를 확인하세요. 예제의 포트가 사용자 컴퓨터와 같다고 가정하지 마세요.

---

## 핵심 내용

| 개념 | 배운 내용 |
|---------|------------------|
| 온디바이스 AI | 추론은 장치에서 실행됩니다. 최초 모델 및 공급자 다운로드에는 인터넷 액세스가 필요합니다 |
| 모델 별칭 | 와 같은 별칭은 `phi-3.5-mini` 하드웨어에 가장 적합한 변형을 자동으로 선택합니다 |
| 서비스 포트 | 포트를 임의로 가정하지 말고 서비스 엔드포인트를 확인하세요 |
| CLI 및 SDK | CLI (`foundry run`) 또는 SDK를 사용하세요. SDK의 HTTP 서비스는 선택 사항입니다 |

---

## 다음 단계

이어서 [파트 2: Foundry Local SDK 심층 분석](part2-foundry-local-sdk.md) 을 살펴보고 모델, 서비스 및 캐시를 프로그래밍 방식으로 관리하는 SDK API를 익히세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->