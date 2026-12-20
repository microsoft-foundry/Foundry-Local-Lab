![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 파트 10: Foundry Local에서 사용자 지정 모델 또는 Hugging Face 모델 사용하기

> **목표:** 호환되는 Hugging Face 모델을 ONNX 형식으로 컴파일하고 Foundry Local에 등록한 다음, CLI와 OpenAI 호환 API를 사용해 봅니다.

## 개요

Foundry Local에는 미리 컴파일된 모델 카탈로그가 포함되어 있지만, 목록에 있는 모델만 사용할 수 있는 것은 아닙니다. 다음에서 제공되는 일부 언어 모델은 [Hugging Face](https://huggingface.co/) 에 있거나 로컬에 PyTorch / Safetensors 형식으로 저장되어 있으며, 호환되는 ONNX Runtime GenAI 모델로 변환할 수 있습니다. 지원 여부는 모델 아키텍처, 변환 도구 및 대상 하드웨어에 따라 달라집니다.

아래 실습에서는 **ONNX Runtime GenAI Model Builder**. 를 살펴봅니다. Microsoft는 또한 [모델 컴파일에 Olive를 사용하는 방법을 문서화하고 있으며](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 최신 모델별 레시피를 확인할 것을 권장합니다. 변환 명령과 지원되는 아키텍처는 릴리스마다 달라질 수 있습니다.

이 실습에서는 Hugging Face의 **Qwen/Qwen3-0.6B** 를 예로 사용합니다. 이 예에서는 모델을 다운로드해야 하며, 현재 모든 모델 빌더 릴리스에서 검증된 것은 아닙니다. 변환에 실패하면 계속하기 전에 최신 [Foundry Local 컴파일 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 와 모델 레시피를 확인하세요.

---

## 학습 목표

이 실습을 마치면 다음을 할 수 있습니다.

- 사용자 지정 모델 컴파일이 유용한 이유와 필요한 경우 설명하기
- ONNX Runtime GenAI 모델 빌더 설치하기
- 단일 명령으로 Hugging Face 모델을 최적화된 ONNX 형식으로 컴파일하기
- 주요 컴파일 매개 변수 이해하기 (실행 공급자, 정밀도)
- SDK 캐시 검색을 위한 모델 메타데이터 만들기
- 호환되는 컴파일 모델을 Foundry Local CLI에 등록하기
- CLI, REST API 및 OpenAI SDK를 사용해 사용자 지정 모델에서 추론 실행하기

---

## 필수 조건

| 요구 사항 | 세부 정보 |
|-------------|---------|
| **Foundry Local CLI** | 설치되어 있고 `PATH` ([파트 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | 워크숍에서 지원하는 Python 버전 범위입니다. 빌더에도 별도의 버전 요구 사항이 있습니다. |
| **pip** | Python 패키지 관리자 |
| **디스크 공간** | 원본 및 컴파일된 모델 파일을 위해 최소 5GB의 여유 공간 |
| **Hugging Face 계정** | 일부 모델은 다운로드 전에 라이선스 동의가 필요합니다. Qwen3-0.6B는 Apache 2.0 라이선스를 사용하며 무료로 제공됩니다. |

---

## 환경 설정

모델을 컴파일하려면 크기가 큰 Python 패키지가 여러 개 필요합니다. (PyTorch, ONNX Runtime GenAI, Transformers)전용 가상 환경을 만들어 시스템 Python이나 다른 프로젝트에 영향을 주지 않도록 하세요.

```bash
# From the repository root
python -m venv .venv
```

환경을 활성화합니다.

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

종속성 해결 문제를 방지하려면 pip를 업그레이드합니다.

```bash
python -m pip install --upgrade pip
```

> **팁:** 이전 실습에서 사용한 `.venv` 환경이 이미 있다면 재사용할 수 있습니다. 계속하기 전에 해당 환경이 활성화되어 있는지 확인하세요.

---

## 개념: 컴파일 파이프라인

Foundry Local에서 모델을 사용하려면 ONNX 형식과 ONNX Runtime GenAI 구성이 필요합니다. Hugging Face의 대부분의 오픈 소스 모델은 PyTorch 또는 Safetensors 가중치로 배포되므로 변환 과정이 필요합니다.

![사용자 지정 모델 컴파일 파이프라인](../../../images/custom-model-pipeline.svg)

### 모델 빌더의 기능

1. **Hugging Face에서 원본 모델을 다운로드하거나** Hugging Face에서 원본 모델을 다운로드합니다. (로컬 경로에서 모델을 읽습니다.).
2. <strong>변환</strong> PyTorch / 또는 Safetensors 가중치를 ONNX 형식으로 변환합니다.
3. <strong>양자화</strong> 모델을 더 낮은 정밀도로 변환합니다. (예: int4) 메모리 사용량을 줄이고 처리량을 높입니다.
4. <strong>생성</strong> ONNX Runtime GenAI 구성 (`genai_config.json`)채팅 템플릿 (`chat_template.jinja`)및 모든 토크나이저 파일을 생성하여 Foundry Local이 모델을 로드하고 제공할 수 있도록 합니다.

### ONNX Runtime GenAI Model Builder와 Microsoft Olive 비교

모델 최적화를 위한 대체 도구로 **Microsoft Olive** 에 대한 설명을 볼 수 있습니다. 두 도구 모두 ONNX 모델을 생성할 수 있지만, 목적이 다르고 장단점도 서로 다릅니다.

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| <strong>패키지</strong> | `onnxruntime-genai` | `olive-ai` |
| **주요 목적** | ONNX Runtime GenAI 추론을 위해 생성형 AI 모델을 변환하고 양자화 | 다양한 백엔드와 하드웨어 대상을 지원하는 엔드투엔드 모델 최적화 프레임워크 |
| **사용 편의성** | 단일 명령 — 변환과 양자화를 한 번에 수행 | 워크플로 기반 — YAML을 사용해 여러 단계로 구성 가능한 파이프라인/JSON |
| **출력 형식** | ONNX Runtime GenAI 형식 | 워크플로에 따라 일반 ONNX, ONNX Runtime GenAI 또는 기타 형식 |
| **하드웨어 대상** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN 등 |
| **양자화 옵션** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN)int8, fp16, 그래프 최적화, 레이어별 튜닝 |
| **모델 범위** | 생성형 AI 모델 (LLM, SLM) | ONNX로 변환 가능한 모든 모델 (비전, NLP, 오디오, 멀티모달) |
| **적합한 용도** | 로컬 추론을 위한 빠른 단일 모델 컴파일 | 세밀한 최적화 제어가 필요한 프로덕션 파이프라인 |
| **종속성 규모** | 보통 (PyTorch, Transformers, ONNX Runtime) | 더 큼 (Olive 프레임워크와 워크플로별 선택적 추가 패키지 포함) |
| **Foundry Local 통합** | 호환되는 에셋과 등록 필요 | 선택한 레시피와 출력 형식에 따라 달라짐 |

> **참고:** Model Builder의 출력 및 하드웨어 지원은 버전과 모델에 따라 다릅니다. 현재 [Foundry Local 컴파일 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 에서는 Olive를 사용합니다. 최신 변환 방법은 해당 가이드와 [Olive 문서](https://microsoft.github.io/Olive/) 를 확인하세요. 컴파일 가이드에서 연결한 레시피 저장소는 확인 당시 이용할 수 없었습니다.

> **참고:** 이 실습의 Qwen3 변환과 이후 등록 과정은 현재 도구를 사용해 엔드투엔드로 재검증되지 않았습니다. 실패하면 최신 Foundry Local 컴파일 가이드와 지원되는 레시피를 사용하세요.

---

## 실습

### 실습 1: ONNX Runtime GenAI Model Builder 설치

모델 빌더 도구가 포함된 ONNX Runtime GenAI 패키지를 설치합니다.

```bash
pip install onnxruntime-genai
```

모델 빌더를 사용할 수 있는지 확인하여 설치를 검증합니다.

```bash
python -m onnxruntime_genai.models.builder --help
```

다음과 같이 매개 변수 목록이 표시되는 도움말을 볼 수 있습니다. `-m` (모델 이름), `-o` (출력 경로), `-p` (정밀도)및 `-e` (실행 공급자).

> **참고:** 모델 빌더는 PyTorch, Transformers, ONNX IR 및 기타 패키지에 의존합니다. `onnxruntime-genai` 패키지만으로는 이러한 빌더 종속성이 설치되지 않을 수 있습니다. 도움말 명령에서 모듈이 없다고 표시되면 승인된 패키지 소스에서 필요한 종속성을 설치한 후 다시 시도하세요.

신뢰하는 출처에서만 모델을 다운로드하고 라이선스를 확인하세요. 빌더의 `hf_remote=true` 옵션을 사용하면 모델이 제공하는 코드가 실행될 수 있습니다. 해당 코드를 검토하고 신뢰하는 경우가 아니면 비활성화 상태로 두세요. 자세한 내용은 [빌더 문서](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### 실습 2: CPU용 Qwen3-0.6B 컴파일

다음 명령을 실행하여 Hugging Face에서 Qwen3-0.6B 모델을 다운로드하고 int4 양자화를 적용해 CPU 추론용으로 컴파일합니다.

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### 각 매개 변수의 기능

| 매개 변수 | 목적 | 사용 값 |
|-----------|---------|------------|
| `-m` | Hugging Face 모델 ID 또는 로컬 디렉터리 경로 | `Qwen/Qwen3-0.6B` |
| `-o` | 컴파일된 ONNX 모델을 저장할 디렉터리 | `models/qwen3` |
| `-p` | 컴파일 중 적용되는 양자화 정밀도 | `int4` |
| `-e` | ONNX Runtime 실행 공급자 (대상 하드웨어) | `cpu` |
| `--extra_options hf_token=false` | Hugging Face 인증을 건너뜁니다. (공개 모델에는 문제없습니다.) | `hf_token=false` |

컴파일 시간과 메모리 사용량은 하드웨어, 모델 및 빌더 버전에 따라 달라집니다.

명령이 완료되면 다음이 표시됩니다. `models/qwen3` 컴파일된 모델 파일이 들어 있는 디렉터리입니다. 출력을 확인합니다.

```bash
ls models/qwen3
```

다음 항목이 있는지 확인합니다. `genai_config.json`ONNX 모델 에셋 및 토크나이저 구성도 확인합니다. 이름과 지원 파일은 모델 및 빌더 버전에 따라 다를 수 있습니다.

---

### 실습 3: GPU용으로 컴파일 (선택 사항)

CUDA를 지원하는 NVIDIA GPU가 있다면 추론 속도를 높이기 위해 GPU 최적화 버전을 컴파일할 수 있습니다.

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **참고:** GPU 컴파일에는 `onnxruntime-gpu` 과 제대로 작동하는 CUDA 설치가 필요합니다. 이들이 없으면 모델 빌더에서 오류가 발생합니다. 이 실습은 건너뛰고 CPU 버전으로 계속 진행해도 됩니다.

#### 하드웨어별 컴파일 참고

| 대상 | 실행 공급자 (`-e`) | 권장 정밀도 (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` 또는 `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` 또는 `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### 정밀도별 절충 사항

| 정밀도 | 크기 | 고려 사항 |
|-----------|------|----------------|
| `fp32` | 더 큼 | 기준값입니다. 사용 중인 하드웨어에서 비교하세요. |
| `fp16` | fp32보다 작음 | 지원되는 GPU 하드웨어에 적합한 경우가 많음 |
| `int8` | 가중치 크기가 더 작음 | 사용 중인 모델의 품질과 속도를 측정하세요. |
| `int4` | 가중치 크기가 더 작음 | 사용 중인 모델의 품질과 속도를 측정하세요. |

양자화가 품질과 성능에 미치는 영향은 모델과 장치마다 다를 수 있습니다. 모델과 실행 공급자가 지원하는 방식을 벤치마크하세요.

지원되는 CUDA 구성의 경우 빌더에서 BF16 입력 및 출력 형식을 위한 `--extra_options use_cuda_bf16=true` 도 제공합니다. 모델 및 버전별 제한 사항은 [빌더 참조 문서](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) 를 확인하세요. BF16은 위의 `-p` 값을 항상 대체할 수 있는 것은 아닙니다.

---

### 실습 4: 모델 구성 검사

컴파일된 디렉터리에는 다음이 포함되어야 합니다. `genai_config.json` 그리고 모델의 토크나이저 및 채팅 템플릿 파일이 있어야 합니다. 정확한 파일과 템플릿 형식은 모델과 변환 도구에 따라 다릅니다. 출력이 다른 경우 [최신 컴파일 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) 를 확인하세요.

#### 1단계: 컴파일된 출력 검사

컴파일된 모델 디렉터리의 내용을 나열합니다.

```bash
ls models/qwen3
```

생성된 ONNX 에셋, `genai_config.json`및 토크나이저 파일이 있는지 확인합니다. 별도의 채팅 템플릿 파일이 없을 수도 있습니다.

#### 2단계: SDK 캐시 검색을 위한 메타데이터 만들기

현재 컴파일 가이드에서는 컴파일된 모델을 SDK 캐시 검색에 사용할 이름으로 지정하기 위해 `inference_model.json` 파일을 사용합니다. 리포지토리 루트에 `generate_model_metadata.py` **라는 Python 스크립트를 만듭니다.**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

리포지토리 루트에서 스크립트를 실행합니다.

```bash
python generate_model_metadata.py
```

은 `Name` SDK 캐시 예제에서 컴파일된 모델을 식별합니다. 실습 6의 CLI 등록에도 카탈로그의 `qwen3-0.6b` 모델과 혼동되지 않도록 이 고유 이름을 사용합니다.

#### 3단계: 구성 확인

을 열어 `models/qwen3/inference_model.json` 필드가 포함되어 있는지 확인합니다. 모델의 토크나이저 및 채팅 템플릿 파일은 이 메타데이터와 별개입니다. `Name` 필드가 포함되어 있는지 확인합니다. 모델의 토크나이저 및 채팅 템플릿 파일은 이 메타데이터와 별개입니다.

---

### 실습 5: 모델 디렉터리 구조 확인

모델 빌더는 지정한 출력 디렉터리에 컴파일된 파일을 모두 직접 배치합니다. 최종 구조가 올바른지 확인합니다.

```bash
ls models/qwen3
```

디렉터리에는 다음과 같은 파일이 포함될 수 있습니다. 이름과 지원 에셋은 빌더 및 모델에 따라 다릅니다.

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

CLI를 사용하려면 호환되는 디렉터리와 다음 항목이 필요합니다. `genai_config.json` 및 해당 모델 에셋.

---

### 실습 6: CLI에 모델 등록

고유한 모델 ID를 사용해 컴파일된 폴더를 등록합니다. 등록은 기존 파일을 참조할 뿐 캐시에 복사하지 않습니다.

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

등록된 모델을 검사합니다.

```bash
foundry model info qwen3-workshop:1
```

등록을 사용하는 동안 컴파일된 디렉터리를 그대로 유지하세요. `foundry cache cd` 는 캐시 디렉터리를 변경하지만 모델을 등록하지는 않습니다.

---

### 실습 7: CLI로 사용자 지정 모델 실행하기

등록한 모델 ID로 대화형 채팅 세션을 시작합니다:

```bash
foundry run qwen3-workshop:1 --verbose
```

이 `--verbose` 플래그는 추가 진단 정보를 표시하며, 처음으로 사용자 지정 모델을 테스트할 때 유용합니다. 모델이 성공적으로 로드되면 대화형 프롬프트가 표시됩니다. 몇 가지 메시지를 입력해 보세요:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

입력하거나 `exit` 를 눌러 `Ctrl+C` 세션을 종료합니다.

> **문제 해결:** 모델을 로드하지 못하면 다음을 확인하세요:
> - `genai_config.json` 파일이 모델 빌더에 의해 생성되었습니다.
> - 컴파일된 폴더가 `foundry model register`.
> - ONNX 모델 파일이 올바른 디렉터리에 있습니다.
> - 모델, 런타임 및 선택한 실행 공급자를 위한 충분한 RAM이 남아 있습니다.
> - 모델이 `<think>...</think>` 태그를 출력하는 경우, 지원되는 사고 설정은 해당 모델의 설명서와 채팅 템플릿을 확인하세요.

---

### 연습 8: REST API를 통해 사용자 지정 모델 쿼리하기

연습 7의 대화형 세션을 종료했다면 모델이 더 이상 로드되어 있지 않을 수 있습니다. 먼저 Foundry Local 서비스를 시작하고 모델을 로드하세요:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

서비스가 실행 중인 포트를 확인합니다:

```bash
foundry server status
```

그런 다음 요청을 전송합니다 (다른 포트라면 실제 포트로 바꾸세요 `5273` :):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows 참고 사항:** 위 `curl` 명령은 bash 구문을 사용합니다. Windows에서는 대신 아래 PowerShell `Invoke-RestMethod` cmdlet을 사용하세요.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### 연습 9: OpenAI SDK로 사용자 지정 모델 사용하기

기본 제공 모델에 사용한 것과 정확히 동일한 OpenAI SDK 코드를 사용해 사용자 지정 모델에 연결할 수 있습니다 (내용은 [3부](part3-sdk-and-apis.md))를 참조하세요. 차이점은 모델 이름뿐입니다.

각 예제에서 `5273` 을 연습 8에서 확인한 포트로 바꾸세요. 요청을 보내는 동안 서비스를 실행 상태로 유지하고 등록된 모델을 로드해 두세요. `foundry server status` 합니다.

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **핵심 사항:** 호환되는 등록 모델은 동일한 로컬 API를 사용합니다. 모델에 따라 지원되는 기능과 요청 매개변수가 다를 수 있습니다.

---

### 연습 10: Foundry Local SDK로 사용자 지정 모델 테스트하기

CLI 등록과 SDK에서 관리하는 모델 카탈로그는 사용자 지정 모델을 찾는 별개의 방법입니다. SDK에서 관리하는 추론 기능을 살펴보려면 Python, JavaScript 또는 C# 예제를 [현재 컴파일 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

에 있는 SDK의 모델 캐시 디렉터리를 컴파일된 모델 디렉터리의 **상위 디렉터리** 로 설정하고, 캐시된 모델 중에서 `qwen3-workshop:1` 을 선택한 다음 사용 후 언로드하세요. 가이드의 예제는 다른 모델 이름과 경로를 사용하므로 이 연습에 맞게 둘 다 수정해야 합니다. SDK 캐시 검색과 Qwen3 변환은 이 워크숍에서 처음부터 끝까지 다시 검증되지 않았습니다.

---

## 컴파일할 모델 선택

이 실습에서는 크기가 작고 컴파일 속도가 빠르며 Apache 2.0 라이선스에 따라 무료로 제공되는 Qwen3-0.6B를 기준 예제로 사용합니다. 하지만 다른 많은 모델도 컴파일할 수 있습니다. 다음은 몇 가지 추천 모델입니다:

| 모델 | Hugging Face ID | 매개변수 | 라이선스 | 참고 |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | 매우 작고 컴파일이 빠르며 테스트에 적합 |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | 품질이 더 좋으면서 컴파일 속도도 빠름 |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | 품질이 우수하지만 더 많은 RAM 필요 |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Hugging Face에서 라이선스 동의 필요 |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | 품질이 높지만 다운로드 용량이 크고 컴파일 시간이 더 오래 걸림 |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | 이미 Foundry Local 카탈로그에 포함됨 (비교에 유용) |

> **라이선스 알림:** 사용하기 전에 항상 Hugging Face에서 모델 라이선스를 확인하세요. 일부 모델은 (예를 들어 Llama와 같이) 다운로드하기 전에 라이선스 계약에 동의하고 `huggingface-cli login` 인증해야 합니다.

---

## 개념: 사용자 지정 모델을 사용해야 하는 경우

| 시나리오 | 직접 컴파일하는 이유 |
|----------|----------------------|
| **필요한 모델이 카탈로그에 없음** | Foundry Local 카탈로그는 엄선된 모델로 구성됩니다. 원하는 모델이 목록에 없다면 직접 컴파일하세요. |
| **미세 조정된 모델** | 도메인별 데이터로 모델을 미세 조정했다면 자체 가중치를 컴파일해야 합니다. |
| **특정 양자화 요구 사항** | 카탈로그 기본값과 다른 정밀도 또는 양자화 전략이 필요할 수 있습니다. |
| **최신 모델 릴리스** | Hugging Face에 새 모델이 공개되어도 아직 Foundry Local 카탈로그에 없을 수 있습니다. 직접 컴파일하면 바로 사용할 수 있습니다. |
| **연구 및 실험** | 프로덕션에 사용할 모델을 결정하기 전에 다양한 모델 아키텍처, 크기 또는 구성을 로컬에서 시험해 볼 수 있습니다. |

---

## 요약

이 실습에서 배운 내용:

| 단계 | 수행한 작업 |
|------|-------------|
| 1 | ONNX Runtime GenAI 모델 빌더 설치 |
| 2 | Hugging Face의 `Qwen/Qwen3-0.6B` 를 최적화된 ONNX 모델로 컴파일 |
| 3 | SDK 캐시 검색을 위한 모델 메타데이터 생성 |
| 4 | CLI에 컴파일된 모델 등록 |
| 5 | CLI를 통해 사용자 지정 모델과 대화형 채팅 수행 |
| 6 | OpenAI 호환 REST API를 통해 모델에 쿼리 |
| 7 | OpenAI SDK를 사용해 Python, JavaScript 및 C에서 연결# 사용 |
| 8 | 사용자 지정 모델에 대한 현재 SDK 예제 살펴보기 |

호환 모델에는 지원되는 아키텍처, ONNX Runtime GenAI 에셋 및 적절한 구성이 필요합니다. OpenAI 호환 API를 사용하면 클라이언트가 로컬 서비스를 통해 등록된 모델을 사용할 수 있습니다.

---

## 핵심 요점

| 개념 | 세부 정보 |
|---------|--------|
| ONNX Runtime GenAI 모델 빌더 | 단일 명령으로 Hugging Face 모델을 양자화하여 ONNX 형식으로 변환 |
| ONNX 형식 | Foundry Local에는 ONNX Runtime GenAI 구성을 사용하는 ONNX 모델이 필요합니다 |
| 채팅 템플릿 | 모델의 토크나이저와 템플릿은 프롬프트 형식을 지정하는 방법을 설명합니다 |
| 하드웨어 대상 | CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU)또는 WebGPU용으로 하드웨어에 맞게 컴파일 |
| 양자화 | 낮은 정밀도인 (int4) 는 일부 정확도를 희생하는 대신 크기를 줄이고 속도를 높입니다. fp16은 GPU에서 높은 품질을 유지합니다 |
| API 호환성 | 사용자 지정 모델은 기본 제공 모델과 동일한 OpenAI 호환 API를 사용합니다 |
| Foundry Local SDK | SDK의 캐시 또는 로컬 카탈로그를 구성해 사용자 지정 모델 검색 |

---

## 추가 자료

| 리소스 | 링크 |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local 사용자 지정 모델 가이드 | [Foundry Local용 모델 컴파일](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 모델 제품군 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive 설명서 | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## 다음 단계

계속해서 [11부: 로컬 모델로 도구 호출](part11-tool-calling.md) 로컬 모델이 외부 함수를 호출하도록 설정하는 방법을 알아보세요.

[← 9부: Whisper 음성 받아쓰기](part9-whisper-voice-transcription.md) | [11부: 도구 호출 →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->