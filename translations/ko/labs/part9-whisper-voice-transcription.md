![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 파트 9: Whisper와 Foundry Local을 사용한 음성 받아쓰기

> **목표:** 로컬 Whisper 모델을 사용해 녹음 파일을 텍스트로 변환한 다음, 받아쓴 내용을 실제 발화와 비교합니다.

## 개요

이전 실습에서는 채팅 모델에 텍스트를 입력했습니다. 여기서는 대신 음성-텍스트 모델을 사용합니다. 이 모델은 녹음 파일을 입력받아 인식한 단어를 반환합니다.

Python, JavaScript 및 C# 예제는 `whisper-medium` 를 통해 로드되며 장치에서 파일을 받아씁니다. 처음 실행할 때는 SDK 종속 항목과 모델을 다운로드하기 위해 인터넷 연결이 필요할 수 있습니다.

---

## 학습 목표

이 실습을 마치면 다음을 할 수 있습니다.

- 채팅 생성과 음성-텍스트 변환의 차이를 설명합니다.
- 오디오 모델을 준비하고 선택한 언어로 받아쓰기 예제를 실행합니다.
- 받아쓴 내용과 원본을 비교하고 인식 오류를 찾아냅니다.
- 예제에서 사용하는 장시간 오디오 처리 방법의 차이를 설명합니다.

---

## 사전 준비 사항

다음 과정을 완료하세요. [파트 2: Foundry Local SDK 자세히 살펴보기](part2-foundry-local-sdk.md) 및 [파트 3: SDK 및 API](part3-sdk-and-apis.md). 한 가지 언어 트랙을 선택하고 장치에 모델을 위한 충분한 디스크 공간이 있는지 확인하세요.

| 트랙 | 런타임 | 예제 |
|-------|---------|--------|
| Python | 워크숍 요구 사항에 맞는 Python 3.11–3.14 | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 이상 | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **참고:** 모델 제공 여부, 다운로드 크기 및 호환 하드웨어는 달라질 수 있습니다. 예제는 `whisper-medium` 별칭을 요청하며, SDK가 사용 가능한 변형을 선택합니다. C# 예제는 실행 공급자도 검색하고 필요한 경우 등록합니다.

---

## 받아쓰기 작동 방식

모델을 메모하는 청자라고 생각해 보세요. 녹음 파일이 음성 모델에 입력되면 모델이 텍스트로 된 받아쓰기 결과를 생성합니다. 채팅 예제와 달리 이 작업은 대화형 모델에 보내는 사용자 메시지로 시작하지 않습니다.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

예제는 파일 경로에서 오디오 항목을 생성하고 이를 네이티브 `AudioSession`에 전달합니다. 세 예제 모두 영어 받아쓰기를 요청합니다. C# 는 내부적으로 스트리밍 음성 세그먼트를 처리한 다음 각 파일 또는 청크의 완성된 받아쓰기 결과를 출력합니다.

| 단계 | Python 예제 | JavaScript 예제 | C# 예제 |
|------|---------------|-------------------|-----------|
| 모델 선택 | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| 준비 | `model.download()` 및 `model.load()` | `model.download()` 및 `model.load()` | `model.DownloadAsync()` 및 `model.LoadAsync()` |
| 받아쓰기 | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| 텍스트 읽기 | `transcription_text(response)` 응답 항목에서 텍스트를 추출합니다 | 항목을 찾고 `speechResult` 를 읽습니다 `result.text` | 예제는 `SpeechSegmentItem.Text` 값을 결합합니다 |

> **참고:** [Microsoft Learn 오디오 안내](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) 에서는 네이티브 오디오 세션과 오디오 항목을 보여 줍니다. Python 예제는 `MessageItem` 응답 내부의 텍스트도 처리합니다.

---

## 연습 1 - 오디오 준비

직접 만든 짧은 WAV 녹음 파일을 사용하거나 워크숍용 Zava 녹음 파일 6개를 생성할 수 있습니다. 생성기는 `pyttsx3` 와 설치된 시스템 텍스트 음성 변환 음성을 사용합니다. 문서에 나온 Windows 설정은 SAPI5를 사용합니다. 생성된 음성과 오디오 특성은 장치에 따라 다릅니다.

저장소 루트에서 Python 환경을 만들고 파일을 생성합니다. 적절한 WAV 파일이 이미 있다면 이 단계를 건너뛰어도 됩니다.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **문제 해결:** 작동하는 시스템 음성 엔진과 음성이 필요합니다. 생성에 실패하면 직접 만든 짧은 PCM WAV 파일을 대신 사용하세요. 생성기는 내용이 있는 기존 샘플 파일을 건너뜁니다.

파일은 다음 위치에 기록됩니다. `samples/audio/`:

| 파일 | 시나리오 |
|------|----------|
| `zava-customer-inquiry.wav` | 무선 드릴에 관한 질문 |
| `zava-product-review.wav` | 실내용 페인트 후기 |
| `zava-support-call.wav` | 공구함에 관한 지원 요청 |
| `zava-project-planning.wav` | 데크 공사 계획 |
| `zava-workshop-setup.wav` | 작업장 설명 |
| `zava-full-project-walkthrough.wav` | 더 긴 리모델링 안내 |

예상 발화 내용은 `samples/audio/generate_samples.py`에 있습니다. 모델이 무엇을 인식했는지 확인할 수 있도록 준비해 두세요.

### WAV 파일 이해하기

WAV 파일은 오디오 컨테이너입니다. **PCM** 은 컨테이너 안에 압축되지 않은 사운드를 저장하는 한 가지 방식입니다. **샘플링 레이트** 는 초당 사운드 측정 횟수입니다. 16 kHz는 초당 16,000회 측정한다는 뜻입니다. <strong>모노</strong> 는 오디오 채널이 하나라는 뜻입니다.

처음 테스트할 때는 짧고 또렷하게 말한 16 kHz, 모노, 16비트 PCM WAV를 사용해 보세요. 이는 실용적인 테스트 입력일 뿐, 호환성이나 정확성을 보장하지는 않습니다. 예제는 입력을 명시적으로 리샘플링하지 않습니다. Python은 표준 `wave` 모듈을 사용해 PCM WAV 파일을 읽습니다. JavaScript와 C# 는 WAV의 RIFF 청크를 읽어 형식과 오디오 데이터를 찾으며, 추가 청크가 있는 경우도 처리합니다.

Python 표준 `wave` 모듈을 사용해 PCM WAV의 속성을 검사할 수 있습니다. 저장소 루트에서 필요한 경우 예제 경로를 자신의 파일 경로로 바꾸어 실행하세요.

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

PowerShell에서도 같은 명령을 사용할 수 있습니다. Python 문자열 안에는 슬래시를 그대로 사용하세요. 16비트 샘플의 너비는 2바이트입니다. 이 검사로 기본 속성을 확인할 수 있지만, 모델이 오디오를 받아들이거나 정확하게 받아쓸지는 보장하지 않습니다. 만약 `wave` 에서 녹음 파일을 열 수 없다면 호환되는 PCM WAV로 내보낸 후 다시 시도하세요.

---

## 연습 2 - 예제 실행

각 예제는 파일 경로 하나를 인수로 받습니다. 경로를 지정하지 않으면 `zava-*.wav` 의 모든 파일을 찾습니다 `samples/audio/`. 결과를 확인한 다음 더 긴 파일을 시도할 수 있도록 짧은 녹음부터 시작하세요.

### Python

선택한 Python 환경에 요구 사항을 설치한 다음 저장소 루트에서 예제를 실행합니다.

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

PowerShell에서는 이에 해당하는 경로에 백슬래시를 사용합니다.

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

프로그램은 모델이 캐시되어 있지 않으면 다운로드하고, 모델을 로드한 뒤 인식된 텍스트를 출력하고 오디오 세션을 닫습니다. 30초보다 긴 파일은 임시 PCM WAV 청크를 생성하고 받아쓰기 결과를 결합합니다. 청크 컨텍스트가 종료되면 임시 디렉터리를 정리하고, `finally` 블록에서 모델을 언로드하고 관리자를 닫습니다.

### JavaScript

JavaScript 디렉터리에서 종속 항목을 설치한 다음 저장소 루트에서 예제를 실행합니다.

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

PowerShell에서는 같은 명령을 사용하되 `javascript\foundry-local-whisper.mjs` 와 `samples\audio\zava-customer-inquiry.wav` 를 마지막 명령에 사용합니다.

예제는 `AudioSession`를 생성하고 요청 언어를 `"en"`로 설정한 다음 `speechResult` 항목의 텍스트를 출력합니다. 세션과 관리자를 정리하고 `finally`에서 모델을 언로드합니다. 웹 서비스를 시작하지는 않습니다.

### C#

저장소 루트에서 기존 프로젝트를 실행합니다. `whisper` 는 프로젝트의 명령 라우터에서 이 실습을 선택합니다.

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

PowerShell에서 이에 해당하는 경로는 다음과 같습니다.

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

예제는 네이티브 `AudioSession`를 생성하고 언어를 `"en"` 로 설정하며, `RequestOptions`을 통해 스트리밍을 활성화합니다. 받아쓰기 결과를 출력하기 전에 `SpeechSegmentItem` 텍스트를 수집합니다. 처리가 성공적으로 끝나면 세션을 정리하고 모델을 언로드합니다.

> **문제 해결:** 카탈로그에서 모델을 찾을 수 없거나 모델을 로드할 수 없다면 장치, 런타임, 디스크 공간 및 Foundry Local 설치를 확인하세요. 첫 모델 다운로드는 몇 분 정도 걸릴 수 있습니다.

---

## 연습 3 - 코드 추적

이제 모델 선택부터 받아쓰기 결과까지 녹음 파일이 처리되는 과정을 따라가 보세요. 아래 코드 조각은 기존 예제에서 발췌한 것이며 독립 실행 프로그램이 아닙니다. 설정 및 정리 절차를 포함하려면 연습 2의 파일을 실행하세요.

### 모델로 시작하기

Python에서 별칭은 카탈로그에서 모델을 찾는 데 사용하는 알기 쉬운 이름입니다.

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

전체 예제는 모델을 찾을 수 없으면 확인한 후 필요한 경우 다운로드하고 로드합니다. 이렇게 준비하면 오디오 세션에서 모델을 사용할 수 있습니다.

### 요청 추가하기

Python 예제는 녹음 파일이나 청크를 오디오 항목으로 나타냅니다. 이 코드 조각은 선택한 `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` 를 사용해 받아쓸 파일을 지정합니다. 전체 예제는 다음에 나오는 것처럼 컨텍스트 관리자로 요청을 생성하고 닫습니다.

### 요청 처리하기

세션은 받아쓰기 작업을 담당합니다. `audio_chunks()` 컨텍스트 관리자는 짧은 파일의 원래 경로를, 긴 파일의 경우 임시 청크 경로를 제공합니다. 요청 및 응답 컨텍스트 관리자는 사용 후 리소스를 해제합니다.

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

세션 옵션은 영어 받아쓰기를 요청합니다. 도우미는 WAV 프레임을 읽을 때 `wave` 를 사용하고 예외가 발생하는 경우를 포함해 컨텍스트가 종료되면 임시 디렉터리를 정리합니다. 예제의 `transcription_text()` 도우미는 `SpeechResultItem` 및 `TextItem` 응답과 `TextItem` 안의 `MessageItem`텍스트를 결합합니다. 받아쓰기 텍스트 항목이 반환되지 않으면 오류를 발생시킵니다.

### JavaScript 세션 비교하기

JavaScript 예제도 네이티브 세션을 사용합니다. 이 코드 조각은 `AudioSession`, `Request`및 `Item` 를 가져왔고 모델이 이미 로드되어 있다고 가정합니다.

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

는 `audioPath` 짧은 원본 WAV 파일 또는 긴 녹음의 임시 청크 중 하나를 가리킵니다. 전체 예제는 세션 하나를 생성하고 각 파일 또는 청크에 재사용합니다.

### C# 세션 비교하기

C# 예제도 네이티브 세션을 사용하지만 스트리밍 결과를 요청합니다. 도우미는 세그먼트가 도착하는 즉시 출력하는 대신 각 세그먼트를 받아쓰기 결과에 모읍니다. 이 코드 조각은 세션이 이미 생성되고 스트리밍이 활성화되어 있다고 가정합니다.

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

전체 도우미는 `transcript.ToString()`를 반환합니다. 응답 항목, 최종 응답 및 세션을 정리하면 해당 리소스가 해제됩니다.

---

## 연습 4 - 짧은 녹음과 긴 녹음 비교

먼저 짧은 녹음의 받아쓰기 결과를 생성기에 있는 텍스트와 비교하세요. 제품명, 숫자 및 기술 용어에 특히 주의를 기울이세요. 모델 출력은 달라질 수 있으므로 그럴듯한 결과가 반드시 정확한 것은 아닙니다.

JavaScript SDK 2.5.0을 사용한 Windows x64 테스트에서 짧은 녹음은 텍스트로 변환되었지만 제품명이 잘못 인식되었고 오디오 길이는 반환되지 않았습니다. 예제에서 출력한 경과 시간은 녹음 길이가 아니라 처리 시간입니다.

그런 다음 더 긴 녹음을 시도하고 구현 방식의 차이를 살펴보세요.

| 트랙 | 저장소에서 사용하는 장시간 오디오 처리 방식 |
|-------|---------------------------------------|
| Python | 를 사용해 PCM WAV 프레임을 읽고, 30초보다 긴 파일에는 임시 청크를 기록한 뒤 받아쓰기 결과를 결합합니다. `wave` JavaScript |
| 는 | PCM WAV에서 형식 및 데이터 청크를 찾고, 30초보다 긴 파일에는 임시 청크를 기록한 뒤 받아쓰기 결과를 결합합니다. |
| C# | 는 PCM WAV에서 형식 및 데이터 청크를 찾고 임시 30초 청크를 사용한 뒤 결과를 결합합니다. |

> **중요:** 청크 분할이 완전한 받아쓰기 결과를 보장하지는 않습니다. Windows x64 테스트에서 Python 및 JavaScript `whisper-medium` 예제는 긴 녹음의 끝까지 처리했지만 중간의 상당 부분을 누락했습니다. 15초 단위로 비교했을 때 해당 녹음에서는 더 많은 내용을 복구했지만, 다른 녹음 두 개에서는 더 많은 단어를 놓쳤습니다. 시작과 끝뿐 아니라 전체 받아쓰기 결과를 원본과 비교하세요. 결과는 모델과 장치에 따라 다를 수 있습니다.

JavaScript 및 C# 청크 분할기는 8비트, 16비트, 24비트 또는 32비트 샘플의 비압축 PCM WAV 파일을 지원하며, 형식이 잘못되었거나 지원되지 않으면 거부합니다. 이 저장소의 예제에서는 압축 오디오, MP3 및 M4A를 지원하는 것으로 확인되지 않았습니다. 세 예제 모두 받아쓰기가 실패한 경우를 포함해 처리 후 임시 청크 파일을 정리합니다. 처리 권한이 있는 녹음만 사용하세요.

### 일괄 처리 예제 시도하기

짧은 파일이 정상 작동하면 선택한 예제를 **파일 인수 없이** 저장소 루트에서 실행하세요. 그러면 `zava-*.wav` 파일을 모두 찾으며, 있는 경우 더 긴 안내 녹음도 포함됩니다.

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

PowerShell에서는 `python python\foundry-local-whisper.py` 또는 `node javascript\foundry-local-whisper.mjs`를 사용하세요. C# 명령은 동일합니다. 이 명령을 실행하는 데 상당한 시간이 걸릴 수 있으므로 살펴보려는 트랙만 실행하세요.

### 들은 내용과 비교하기

1. 짧은 샘플을 골라 해당 샘플의 `text` 을 `samples/audio/generate_samples.py`에서 찾으세요. 녹음을 들으면서 원문을 읽어 보세요.
2. 대본을 해당 텍스트와 비교하세요. 모델이 올바르게 인식한 제품명, 숫자 또는 기술 용어 하나와 놓친 항목 하나를 확인하세요. 실수가 없다면 다른 녹음으로 시도해 보세요.
3. 다른 언어 트랙이 구성되어 있다면 **동일한 WAV** 파일도 해당 트랙으로 실행하고 누락된 부분과 표현을 비교하세요. 차이는 요청 경로나 모델 변형에서 비롯될 수 있습니다. 이는 관찰을 위한 연습이지 동등성 테스트가 아닙니다.
4. 선택적으로 `zava-full-project-walkthrough.wav` 명시적으로 전사해 보세요. 선택한 트랙에서 청크 메시지가 나타나는지 살펴본 다음, 원본과 대조해 시작 부분, 경계로 보이는 부분, 끝부분을 확인하세요. 처리가 실패하면 중단하고 원인을 조사하세요. 출력이 성공적으로 나왔다고 해서 전체가 처리되었다는 뜻은 아닙니다.

> **팁:** 청크는 녹음의 짧은 구간입니다. 세 가지 샘플은 모두 문장 경계가 아니라 고정된 30초 경계에서 긴 오디오를 분할하므로, 분할 지점 근처의 단어나 맥락이 누락되거나 달라질 수 있습니다.

### 생각해 볼 질문

1. 모델이 잘못 들은 단어는 무엇이며, 어떻게 확인할 수 있을까요?
2. 문장이 청크 경계를 넘을 때 어떤 정보가 손실될 수 있을까요?
3. 대본을 공유하기 전에 사람의 검토가 필요할 수 있는 이유는 무엇일까요?

---

## 연습 5 - 실험 및 문제 해결

입력을 조금 변경하고 결과를 관찰해 보세요. 조용한 공간, 또렷한 발화, 짧은 녹음은 파이프라인이 제대로 작동하는지 확인하기 쉽게 해 줍니다.

1. **짧은 문장 녹음하기:** 평소 사용하는 녹음 도구로 PCM WAV 파일을 저장하고, 연습 1에서처럼 속성을 확인한 다음, 해당 경로를 샘플 하나에 전달하세요. 생성된 대본을 실제 말한 문장과 비교하세요.
2. **주제 바꾸기:** 다른 Zava 샘플이나 권한이 있는 본인의 녹음으로 시도해 보세요. 이름과 숫자가 안정적으로 인식되는지 확인하세요.
3. **채팅 작업에 텍스트 사용하기:** 대본의 오류를 검토한 다음, 일부 내용을 3부의 채팅 샘플에 붙여 넣고 요약을 요청하세요. 요약을 대본과 비교하세요. 요약 과정에서 추가 오류가 생길 수 있습니다.

예상한 결과가 나오지 않으면 증상을 바탕으로 다음 단계를 좁혀 보세요:

| 증상 | 확인할 사항 |
|---------|---------------|
| 파일을 찾을 수 없거나 샘플이 없음 | 저장소 루트에서 실행하고, 경로와 확장자를 확인하거나, 연습 1에서 샘플 WAV 파일을 생성하세요. |
| 모델 다운로드 또는 로드 실패 | 최초 다운로드를 위한 연결 상태, 사용 가능한 디스크 공간, 런타임 버전 및 장치 지원을 확인하세요. C# # 출력에는 실행 공급자 설정 상태도 표시됩니다. |
| WAV를 읽거나 청크로 나눌 수 없음 | 파일 형식과 길이를 확인하세요. 압축되지 않은 PCM WAV로 내보낸 뒤 다시 시도하세요. |
| 대본이 비어 있거나 정확하지 않음 | 짧고 또렷한 영어 녹음으로 시도하고, 언어 설정을 확인한 다음 원본과 비교하세요. 응답에 전사 텍스트 항목이 없으면 Python에서 오류를 보고합니다. |
| 긴 출력이 불완전해 보임 | 전체 대본을 원본과 비교하세요. 더 짧은 녹음이나 직접 준비한 짧은 구간으로 시도한 다음, 해당 결과도 검토하세요. 짧은 구간이라고 해서 반드시 완전한 것은 아닙니다. |

---

## 핵심 요점

추론을 로컬에서 수행하면서 텍스트 프롬프트에서 오디오 입력으로 전환했습니다. 카탈로그는 여전히 모델을 찾고 로드하는 데 유용하지만, 전사에는 오디오 전용 API를 사용합니다.

저장소 예제들은 서로 다른 오디오 요청 경로와 긴 파일 처리 방식을 사용합니다. 정확도나 처리 범위가 동등하다고 가정하지 말고 결과를 비교하세요.

| 개념 | 기억할 점 |
|---------|------------------|
| 모델 준비 | 선택하고, 필요한 경우 다운로드한 다음 로드하기 `whisper-medium`. |
| 언어 | 세 가지 샘플 모두 영어를 요청합니다. 항상 출력을 검토하세요. |
| 오디오 처리 | 세 가지 모두 긴 PCM WAV를 청크로 나눕니다. Python은 `wave`을 사용하고, JavaScript와 C# #는 RIFF 형식 청크와 데이터 청크를 찾습니다. |
| 검증 | 긴 오디오의 동등성과 전사 정확도는 확인되지 않았습니다. |

---

## 자료

- [Microsoft Learn: Foundry Local로 오디오 파일 전사하기](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: 추론 SDK와 통합하기](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## 다음 단계

계속해서 [10부: 사용자 지정 모델 또는 Hugging Face 모델 사용하기](part10-custom-models.md) 다른 모델을 Foundry Local에 가져오는 방법을 알아보세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->