# 알려진 문제 — Foundry Local 워크숍

다음은 **Snapdragon X Elite (ARM64)** Foundry Local SDK v0.9.0, CLI v0.8.117 및 .NET SDK 10.0을 사용하는 Windows 장치에서 이 워크숍을 빌드하고 테스트하는 동안 발생한 문제입니다.

> **마지막 하드웨어 검증:** 2026-03-11. 이 보고서는 아래에 나열된 버전에 대한 설명이며, 현재 SDK에 반드시 적용되는 것은 아닙니다. SDK 마이그레이션 이후 Snapdragon 하드웨어에서 아직 다시 검증하지 않았습니다. 현재 JavaScript 샘플은 SDK 2.5.0을 사용합니다.

Windows에서는 `.\validate-npu-workaround.ps1` 저장소 루트에서 다음을 실행하여 C# 샘플을 빌드하고 실행합니다. 샘플은 모델을 다운로드할 수 있습니다. 스크립트는 NPU 관련 로그 표시를 기록하지만, 해당 표시만으로 추론에 어떤 하드웨어가 사용되었는지는 입증할 수 없습니다.

---

## 1. ONNX Runtime이 Snapdragon X Elite CPU를 인식하지 못함

**상태:** 과거 업스트림 보고 [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) 이 종료되었으며, 현재 동작은 다시 검증하지 않았습니다
**심각도:** 경고 (차단되지 않음)
**구성 요소:** ONNX Runtime / cpuinfo
**과거 재현 조건:** 테스트한 Snapdragon X Elite 장치에서 Foundry Local 서비스를 시작할 때마다

이전 SDK에서는 Foundry Local 서비스를 시작할 때마다 경고가 두 개씩 출력되었습니다:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**과거 영향:** 경고가 발생해도 추론은 작동했습니다. 현재 SDK와 장치 조합은 확인하지 않았습니다.

**기대 동작:** Snapdragon X Elite가 지원되는 ARM64 CPU로 인식되고 오류 수준 메시지가 출력되지 않아야 합니다.

---

## 2. 첫 실행 시 SingleAgent에서 NullReferenceException 발생

**상태:** 과거 업스트림 보고 [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) 이 종료되었으며, 현재 동작은 다시 검증하지 않았습니다
**심각도:** 치명적 (충돌)
**구성 요소:** Foundry Local C# SDK + Microsoft Agent Framework
**과거 재현 조건:** 아래 나열된 버전에서는 `dotnet run agent` 모델 로드 직후 충돌했습니다.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**맥락:** 과거 버전의 37번째 줄에서는 `model.IsCachedAsync(default)`을 호출했습니다. 서비스 중지 후 첫 실행에서 충돌이 발생했습니다. 같은 코드를 사용한 후속 실행은 성공했습니다. 이후 샘플과 CLI 명령이 변경되었으며, 현재 버전은 아직 하드웨어 검증이 필요합니다.

**영향:** 간헐적 — SDK의 서비스 초기화 또는 카탈로그 쿼리에서 경쟁 상태가 발생할 가능성을 시사합니다. 해당 `GetModelAsync()` 호출은 서비스가 완전히 준비되기 전에 반환될 수 있습니다.

**기대 동작:** `GetModelAsync()` 은 서비스가 준비될 때까지 대기하거나 서비스 초기화가 완료되지 않은 경우 명확한 오류 메시지를 반환해야 합니다.

---

## 3. C# SDK에 명시적 RuntimeIdentifier 필요

**상태:** 과거 업스트림 보고 [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) 이 종료되었습니다. Windows x64에서는 SDK 2.5.0을 사용하는 샘플 복사본이 명시적 RID 없이 빌드되었고 캐시된 모델로 채팅을 실행했습니다. ARM64와 macOS는 아직 검증되지 않았습니다.
**심각도:** 문서 누락
**구성 요소:** `Microsoft.AI.Foundry.Local` NuGet 패키지
**과거 재현 조건:** 다음을 포함하지 않는 .NET 8 이상 프로젝트를 만듭니다: `<RuntimeIdentifier>` 에서 `.csproj`

빌드가 다음 오류와 함께 실패합니다:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**과거 맥락:** 이전 SDK에는 네이티브 바이너리가 포함되어 있었으며 플랫폼별 자산을 확인해야 했습니다. 위의 Windows x64 확인만으로는 다른 플랫폼이나 다른 SDK 버전에서도 동일한 해결 방법이 필요한지 알 수 없습니다.

이 내용은 MS Learn의 ([네이티브 채팅 완성 기능 사용 방법](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp))에 문서화되어 있으며, 여기에는 다음과 같은 실행 지침이 나와 있습니다:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

하지만 사용자는 매번 `-r` 플래그를 기억해야 하므로 쉽게 잊을 수 있습니다.

**해결 방법:** 다음 항목에 자동 감지 대체 동작을 추가하여 `.csproj` 어떤 플래그도 없이 작동하도록 합니다: `dotnet run` 다음과 같이 합니다:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` 은 호스트 컴퓨터의 RID로 자동 확인되는 기본 제공 MSBuild 속성입니다. SDK 자체 테스트 프로젝트도 이미 이 패턴을 사용합니다. 명시적으로 지정한 `-r` 플래그가 있으면 계속 적용됩니다.

> **참고:** 워크숍에는 `.csproj` 대체 동작이 포함되어 있으므로 `dotnet run` 모든 플랫폼에서 바로 작동합니다.

**기대 동작:** MS Learn 문서의 `.csproj` 템플릿에는 이 자동 감지 패턴이 포함되어 사용자가 `-r` 플래그를 기억할 필요가 없어야 합니다.

---

## 4. JavaScript Whisper — 오디오 전사 결과가 비어 있음/바이너리 출력

**상태:** 과거의 빈/바이너리 출력은 JavaScript SDK 1.2.4와 캐시된 `whisper-tiny`을 사용한 Windows x64에서 재현되지 않았습니다. 다른 짧은 WAV 파일에서는 일부 인식 오류가 있는 텍스트가 반환되었고, 23.4초 녹음의 재생 시간이 0으로 보고되었습니다. 짧은 파일로 수행한 SDK 2.5.0 `AudioSession` 확인에서도 텍스트가 반환되었지만 제품 이름을 잘못 인식했고 재생 시간은 반환되지 않았습니다. 과거에 사용한 원본 파일은 여전히 검증되지 않았습니다.
**심각도:** 주요
**구성 요소:** JavaScript Whisper 구현 (`foundry-local-whisper.mjs`) / `AudioSession`
**과거 재현 조건:** JavaScript SDK v0.9.x에서는 `node foundry-local-whisper.mjs` 텍스트 전사 대신 비어 있거나 바이너리 출력을 반환했습니다.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

원래는 다섯 번째 오디오 파일에서만 결과가 비어 있었지만, v0.9.x에서는 파일 다섯 개 모두 전사된 텍스트 대신 단일 바이트를 반환했습니다. 이후 x64 확인에서는 (`\ufffd`) 대체 문자가 없는 비어 있지 않은 전사 결과를 생성했지만 제품 이름을 잘못 인식했습니다. 과거의 `zava-customer-inquiry.wav` 은 현재 픽스처에 포함되어 있지 않습니다. `zava-product-description.wav` 입니다.

**기대 동작:** `AudioSession` 사용 가능한 텍스트 전사 결과를 반환해야 합니다. 이름과 기타 세부 정보는 녹음과 대조하세요. 정확도는 모델과 트랙에 따라 달라질 수 있습니다.

---

## 5. 과거 C# SDK 0.9.0 대상 프레임워크

**상태:** 과거 SDK 0.9.0 관찰 결과; 관련 업스트림 보고 [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) 이 종료되었습니다
**심각도:** 문서 누락
**구성 요소:** `Microsoft.AI.Foundry.Local` NuGet 패키지 v0.9.0
**설치 명령:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet 패키지에는 대상 프레임워크가 하나만 포함되어 있습니다:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

또는 `net9.0` 도 `net10.0` TFM은 포함되어 있지 않습니다. 반면 함께 제공되는 패키지 `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) 에는 `net8.0`, `net9.0`, `net10.0`, `net472`이 포함되어 있습니다. `netstandard2.0`.

### 호환성 테스트

| 대상 프레임워크 | 빌드 | 실행 | 참고 |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | 공식 지원 |
| net9.0 | ✅ | ✅ | 전방 호환성을 통해 빌드됨 — 워크숍 샘플에서 사용 |
| net10.0 | ✅ | ✅ | .NET 10.0.3 런타임에서 전방 호환성을 통해 빌드 및 실행됨 |

net8.0 어셈블리는 .NET의 전방 호환성 메커니즘을 통해 최신 런타임에서 로드되므로 빌드가 성공합니다. 하지만 이 내용은 문서화되어 있지 않으며 SDK 팀에서 테스트하지 않았습니다.

설치된 SDK 2.5.0 패키지에는 `net8.0`, `net9.0` 및 `netstandard2.0` 어셈블리가 포함되어 있습니다. 워크숍은 .NET 10을 대상으로 하며 세 프로젝트 모두 Windows x64에서 빌드되었지만, 과거에 사용한 ARM64 장치에서 현재 런타임 동작은 다시 검증하지 않았습니다. 표에는 이전 테스트 결과만 기록되어 있습니다.

---

## 환경 세부 정보

| 구성 요소 | 버전 |
|-----------|---------|
| OS | Windows 11 ARM64 |
| 하드웨어 | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->