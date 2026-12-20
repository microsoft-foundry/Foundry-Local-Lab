![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 2부: Foundry Local SDK 자세히 알아보기

> **목표:** Foundry Local SDK를 사용해 로컬 모델을 검색하고 관리하는 방법과 로컬 웹 서비스를 사용해야 하는 경우를 알아봅니다.

## 개요

1부에서는 Foundry Local 명령줄 인터페이스를 사용해 (CLI) 모델을 살펴보았습니다. 이제 소프트웨어 개발 키트를 사용해 애플리케이션에서 같은 작업을 수행할 수 있습니다. (SDK)를 애플리케이션에서 모델을 준비하는 부분이라고 생각해 보세요. 그러면 채팅 코드가 해당 모델을 사용해 질문에 답할 수 있습니다.

Python, JavaScript 또는 C#에서 모델 수명 주기를 살펴봅니다. 언어 하나를 선택하고 원하는 속도로 연습을 진행하세요. 전체 API에 관한 권위 있는 참고 자료는 [최신 SDK 참조 문서](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 입니다.

## 학습 목표

이 실습을 마치면 다음을 할 수 있습니다.

- CLI와 SDK의 차이를 설명합니다.
- 관리자를 초기화하고 카탈로그에서 모델을 찾습니다.
- 모델 다운로드, 로드, 언로드의 차이를 설명합니다.
- 별칭, 하드웨어 변형, 실행 공급자를 설명합니다.
- 네이티브 추론과 선택적 로컬 웹 서비스 중에서 선택합니다.

---

## 사전 요구 사항

1부를 [완료하세요](part1-getting-started.md). 워크숍 예제에는 Python 3.11–3.14, Node.js 22 이상 또는 .NET 10 SDK를 사용하세요. Python 버전 범위에는 이후 연습에서 사용하는 Agent Framework 종속성도 고려되어 있습니다.

CLI는 카탈로그를 살펴보는 데 유용하지만, 현재 SDK는 애플리케이션 최종 사용자의 장치에 CLI를 설치할 필요가 없습니다. 패키지, 모델, 그리고 경우에 따라 실행 공급자를 처음 다운로드할 때 인터넷 연결이 필요합니다.

> **참고:** 워크숍의 C# 프로젝트는 장기 지원 릴리스인 .NET 10을 대상으로 합니다. .NET 9는 2026년 11월 10일에 지원이 종료되었습니다. 자세한 내용은 [.NET 수명 주기](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## 개념: SDK와 CLI

두 도구 모두 로컬 모델을 관리하지만 용도는 다릅니다. 대화형으로 작업할 때는 CLI를 사용하고, 프로그램이 모델을 직접 관리해야 할 때는 SDK를 사용하세요.

| 작업 | CLI | SDK |
|------|-----|-----|
| 모델 검색 | `foundry model list` | 관리자 카탈로그 살펴보기 |
| 모델 다운로드 | `foundry model download <alias>` | 모델 객체를 통해 다운로드 |
| 서버 검사 | `foundry server status` | 선택적 웹 서비스를 시작하고 URL 확인 |
| 추론 실행 | CLI 명령 | 네이티브 프로세스 내 추론 또는 OpenAI 호환 로컬 엔드포인트 |

제어 <strong>플레인은</strong> 모델을 준비합니다. 즉, 모델을 검색하고 다운로드하고 로드하고 언로드합니다. 데이터 <strong>플레인은</strong> 추론을 처리합니다. 즉, 프롬프트를 보내고 생성된 응답을 받습니다. 네이티브 추론에는 HTTP 서버가 필요하지 않습니다. 외부 추론 SDK를 사용하려면 선택적 로컬 웹 서비스가 필요합니다.

---

## 실습

### 연습 1: SDK 설치

서로 다른 SDK 세대의 코드를 조합하지 말고 워크숍 프로젝트의 종속성 파일을 사용하세요. 체크아웃한 파일을 확인해 실제로 설치된 버전을 알아보세요.

<details>
<summary><h3>🐍 Python</h3></summary>

저장소 루트에서 가상 환경을 만들고 활성화합니다.

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS 또는 Linux에서는 다음을 사용합니다.

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

현재 패키지 이름은 `foundry-local-sdk`이며, 다음 이름으로 가져옵니다. `foundry_local_sdk`이전 `foundry_local` 가져오기 및 생성자 부트스트랩은 레거시 SDK에 해당합니다. 자세한 내용은 [마이그레이션 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

워크숍의 `package.json` 버전은 `foundry-local-sdk` 2.5.0으로 고정되어 있습니다. v2 JavaScript 소스는 [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)에 있습니다. 이전 `sdk/js` 디렉터리에는 레거시 구현이 설명되어 있습니다. 서로 다른 주요 패키지 버전의 예제를 혼용하지 마세요.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

새 프로젝트라면 [최신 SDK 참조 문서](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 에서 사용하는 것은 `Microsoft.AI.Foundry.Local`입니다. 플랫폼별 프로젝트 설정, 런타임 식별자, 선택적 Linux GPU 종속성이 중요합니다. 해당 참조 문서와 [공식 웹 서버 프로젝트](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)를 따르고, 오래된 WinML 패키지 버위 범위를 그대로 복사하지 마세요. NuGet [패키지 페이지](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) 에서 게시된 버전을 확인할 수 있습니다.

> **참고:** 공식 샘플의 프로젝트 구성 자체는 .NET 9를 대상으로 할 수 있습니다. 새 프로젝트에 사용하기 전에 대상 프레임워크를 확인하고 지원되는 프레임워크로 조정하세요. 조정한 결과는 플랫폼에서 검증하세요.

</details>

### 연습 2: 카탈로그 살펴보기

모델 <strong>카탈로그에는</strong> SDK에서 사용할 수 있는 모델이 나열됩니다. 모든 모델이 다운로드되었다는 의미는 아닙니다. 먼저 [최신 SDK 참조 문서](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)에서 해당 언어의 간단한 빠른 시작 가이드를 따라 해 보세요. 이 가이드는 관리자를 만들고 모델을 로드하지 않은 채 모델을 나열합니다.

| 언어 | 초기화 및 카탈로그 |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`다음으로 `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`다음으로 `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`다음으로 `FoundryLocalManager.Instance.GetCatalogAsync()` 및 `ListModelsAsync()` |

Python 싱글턴 접근은 현재 Python API의 일부입니다. JavaScript 2.5.0에서는 `create()` 에서 반환된 관리자를 사용하고 작업이 끝나면 해제하세요.

<details>
<summary><h3>🐍 Python</h3></summary>

이 예제를 `inspect_catalog.py` 의 `python`에 저장한 다음 해당 디렉터리에서 실행합니다. `python inspect_catalog.py` 다음 명령으로

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**예상 결과:** 개수와 최대 10개의 별칭이 표시됩니다. 이 목록을 만든다고 모델이 다운로드되지는 않습니다. 목록 조회에 실패하더라도 관리자는 닫힙니다.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

워크숍 종속성을 설치한 뒤 JavaScript 2.5.0의 다음 전체 예제를 사용해 보세요. 다음 이름으로 저장합니다. `inspect-catalog.mjs` 의 `javascript`에 저장한 다음 실행합니다. `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**예상 결과:** 별칭 수, 선택된 ID, 그리고 해당 별칭 변형의 ID와 사용 가능한 메타데이터가 표시됩니다. 개수와 필드는 장치와 카탈로그에 따라 다릅니다. 해당 별칭이 없다면 `foundry model list`에서 하나를 선택하세요. 카탈로그를 검사해도 모델은 다운로드되지 않습니다. 이 예제는 [버전이 지정된 JavaScript 모델 API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) 와 [메타데이터 형식](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>을 따릅니다.#</h3></summary>

C [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)에서 `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

을 삽입한 뒤 바로 다음에 아래 코드를 추가하세요. `dotnet run chat` 다음에서 실행합니다. `csharp`. **예상 결과:** 예제가 선택한 모델을 다운로드하고 로드하는 작업을 계속하기 전에 개수와 최대 10개의 별칭이 표시됩니다. 이 코드는 독립 프로그램이 아니라 기존 메서드에 추가하는 코드입니다.

</details>

트랙 전반의 메타데이터를 확인하려면 `foundry model info phi-3.5-mini` 및 `foundry model list --variants` 을 사용하고, 이전 `FoundryModelInfo` API의 필드에 의존하지 마세요.

### 연습 3: 다운로드, 로드, 언로드

이제 모델의 여정을 따라가 보겠습니다. 캐시 **는 디스크에 저장되는 공간이며, 로드하면 선택한 모델이 추론을 위해 런타임으로 이동합니다. 언로드하면 메모리에서 모델이 해제되지만 캐시된 다운로드가 삭제되지는 않습니다.** 캐시

1. 또는 SDK 카탈로그에서 별칭을 선택합니다. 별칭 `foundry model list` 은 짧은 이름입니다. 예를 들면 <strong>별칭</strong> 은 `phi-4-mini`, `phi-3.5-mini`와 같은 이름이거나 `qwen2.5-0.5b`.
2. 를 사용해 모델 객체를 가져옵니다. `manager.catalog.get_model(alias)` Python에서는 `await manager.catalog.getModel(alias)` JavaScript에서는, `await catalog.GetModelAsync(alias)` C에서는#.
3. 조회에 성공했는지 확인합니다. 필요한 경우 다운로드한 다음 로드합니다. 사용이 끝나면 언로드하고 리소스를 정리합니다.

전체 채팅 예제는 해당 언어의 워크숍 샘플을 참조하세요. [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)또는 [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)입니다. 3부에서는 실행 방법을 안내합니다. Python 및 JavaScript 샘플은 정리에 `finally` 을 사용하며, C# 샘플은 정상적인 경로에서 언로드합니다. 샘플을 수정할 때는 오류 발생 시에도 안전하게 정리하도록 코드를 추가하세요.

| 단계 | Python | JavaScript | C# |
|------|--------|------------|----|
| 다운로드 | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| 로드 | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| 언로드 | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

이 작업들은 2단계에서 가져온 모델에 개별적으로 수행하는 작업이지, 독립 프로그램이 아닙니다. 언로드한 후에도 다운로드한 사본은 캐시에 남으므로 다음 실행에서 재사용할 수 있습니다.

먼저 CLI로 전체 수명 주기를 실행해 보세요. 사용할 수 없는 별칭이라면 다른 별칭으로 바꾸세요.

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**예상 결과:** 언로드한 후에도 캐시된 모델은 목록에 남아 있습니다. 처음 다운로드할 때는 시간이 걸릴 수 있습니다. 이 명령은 CLI의 데몬을 관리합니다. SDK 애플리케이션은 자체 프로세스 내 런타임을 관리하며 구성이나 캐시 위치가 다를 수 있습니다. 데몬의 로드된 모델 목록이 SDK 애플리케이션의 로드된 모델 목록과 같다고 가정하지 마세요. 자세한 내용은 [CLI 참조 문서](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

SDK에서 동일한 수명 주기를 살펴보려면 아래 연습 5의 전체 JavaScript 예제를 사용하세요. 예제는 작업 전후에 자체 관리자를 통해 캐시된 모델과 로드된 모델을 확인합니다.

> **팁:** 첫 다운로드에는 몇 분이 걸리고 디스크 공간도 상당히 필요할 수 있습니다. 모델의 제공 여부, 크기, 호환 하드웨어는 달라질 수 있으므로 고정된 목록에 의존하지 말고 최신 카탈로그를 확인하세요. 업스트림 [프로젝트](https://github.com/microsoft/Foundry-Local) 에서는 GPT-OSS, Qwen, DeepSeek, Mistral, Phi 등의 모델 계열을 설명합니다. 모든 모델이나 변형을 모든 장치에서 사용할 수 있는 것은 아닙니다.

### 연습 4: 변형 및 하드웨어 이해하기

모델 <strong>변형은</strong> 특정 런타임이나 장치에 맞게 준비된 모델입니다. 실행 <strong>공급자는</strong> (EP) 추론을 CPU, GPU, NPU와 같은 하드웨어에 연결합니다. 별칭을 사용하면 SDK가 적절한 사용 가능 변형을 선택할 수 있지만, 모든 구성에서 특정 장치를 사용하거나 최상의 성능을 내도록 보장하지는 않습니다.

을 실행하고 `foundry model list --variants` 및 `foundry model info <alias>` 을 사용해 사용 가능한 선택지를 살펴보세요. SDK별 메타데이터와 선택 방법은 설치된 버전에 해당하는 참조 문서를 확인하세요.

메타데이터를 활용하면 다운로드 전에 모델의 작업, 크기, 라이선스, 사용 가능한 변형을 비교할 수 있습니다. 최신 카탈로그에서 이 정보를 확인하세요. 채팅에 적합한 모델이 음성 전사나 도구 호출에도 반드시 적합한 것은 아닙니다.

최신 [추론 통합 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) 의 예제에는 실행 공급자 등록이 포함되어 있습니다. 하드웨어 지원 및 설정은 플랫폼과 패키지 버전에 따라 다릅니다. 별도의 WinML 패키지가 필요하다거나 특정 NPU 공급자가 있다고 가정하지 마세요. 공식 프로젝트 구성과 장치에서 사용 가능한 공급자를 확인하세요.

### 연습 5: 네이티브 추론 또는 로컬 HTTP?

네이티브 추론은 애플리케이션 프로세스에서 실행됩니다. 해당 애플리케이션만 모델을 필요로 할 때 유용한 시작점입니다. 각 언어의 최신 전체 예제는 [네이티브 채팅 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) 에서 확인할 수 있습니다.

로컬 웹 서비스는 OpenAI 호환 REST 엔드포인트를 제공합니다. OpenAI SDK나 다른 HTTP 클라이언트로 모델을 호출해야 할 때 사용하세요. 서비스를 시작한 뒤 할당된 URL을 확인하고, 3부의 예제처럼 OpenAI 클라이언트에 `/v1` 를 추가하세요. 포트를 동적으로 할당하면 고정 포트가 사용 중이 아닐 것이라고 가정하지 않아도 됩니다.

> **참고:** JavaScript SDK 2.5.0은 아래 네이티브 예제에서 `ChatSession` 을 사용합니다. 이전의 직접 `ChatClient` 호출은 더 이상 사용되지 않으며 응답 형식도 다릅니다. 자세한 내용은 [네이티브 채팅 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

를 참조하세요. 네이티브 스트리밍과 SDK 수명 주기 검사를 함께 실행해 보세요. JavaScript 2.5.0의 다음 전체 예제를 `native-lifecycle.mjs` 의 `javascript` 에 저장한 다음 실행합니다. `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**예상 결과:** 텍스트가 청크 단위로 도착합니다. 언로드한 후에는 이 관리자가 해당 모델을 로드된 모델로 표시하지 않지만, 모델은 캐시에 남아 있습니다. 목록에는 다른 모델도 표시될 수 있습니다. 이 예제는 웹 서비스를 시작하지 않습니다. 장치에 추가 실행 공급자 설정이 필요한 경우 [공식 통합 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **문제 해결:** 네이티브 생성은 모델의 컨텍스트 캐시에 상당한 메모리가 필요할 수 있습니다. 메모리 할당에 실패하면 메모리를 많이 사용하는 다른 애플리케이션을 닫거나 다음과 같은 더 작은 모델을 사용해 보세요. `qwen2.5-0.5b`, 별칭을 변경하면 됩니다. 결과와 메모리 요구 사항은 모델과 장치에 따라 다릅니다.

Python 및 C# 학습자는 [네이티브 채팅 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)의 전체 예제를 따라 한 다음, 결과를 Part 3의 HTTP 예제와 비교할 수 있습니다.

### 연습 6: 모델 버전 및 카탈로그 업데이트 확인

사용 가능한 모델 카탈로그는 시간이 지나면서 변경됩니다. JavaScript 2.5.0 카탈로그 연습에서는 다음을 가져온 후 아래 내용을 추가하여 `model` 선택한 변형을 카탈로그의 최신 일치 버전과 비교하세요:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**예상 결과:** ID가 일치할 수도 있고 다를 수도 있습니다. 이 내용은 SDK의 카탈로그 메타데이터를 확인하는 것이며, 새로 고침, 다운로드, 로드 또는 모델 업그레이드를 강제하지 않습니다. 다른 버전을 선택하기 전에 변형, 크기, 라이선스 및 하드웨어 호환성을 확인하세요. 이 메서드는 [버전 관리되는 카탈로그 소스](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

기존 Python `refresh_catalog()`, `is_model_upgradeable()`, 그리고 `upgrade_model()` 예제는 레거시 API에 속합니다. 명시적인 새로 고침이나 업그레이드를 시도하기 전에 설치된 버전의 [최신 참조 문서](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 와 마이그레이션 가이드를 확인하세요. 이 실습에서는 검증된 API가 없는 한 이에 상응하는 공개 작업이 있다고 주장하지 않습니다.

### 연습 7: 추론 모델 비교

장치에서 사용할 수 있는 두 번째 채팅 모델 별칭을 사용해 보세요. 카탈로그에서 하드웨어에 맞는 `phi-4-mini-reasoning` 모델을 제공한다면, 같은 수학 문제를 사용해 다른 채팅 모델과 비교하세요. Microsoft의 [모델 카드](https://huggingface.co/microsoft/Phi-4-mini-reasoning) 에는 수학적 추론에 중점을 둔다고 설명되어 있습니다.

예를 들어 `foundry model list`에서 별칭을 확인한 다음, 다음을 별도로 실행하세요:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**예상 결과:** 답을 391과 비교하고 응답 시간과 출력 길이를 살펴보세요. 모델마다 답이 다를 수 있으며 틀릴 수도 있습니다. 추론 모델에는 모델별 마커가 포함될 수 있으므로 모든 모델이 추론을 표시하거나 동일한 태그를 사용한다고 가정하지 마세요. 추론 별칭을 사용할 수 없다면 사용 가능한 채팅 모델 두 개를 비교하세요.

모델을 찾을 수 없거나 로드되지 않으면 카탈로그를 다시 나열하고 호환되는 변형을 사용해 보세요. 하드웨어 설정을 변경하기 전에 [CLI 참조 문서](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) 와 설치한 버전에 해당하는 SDK 참조 문서를 확인하세요.

---

## 핵심 요점

| 개념 | 배운 내용 |
|---------|------------------|
| 카탈로그와 캐시 | 사용 가능한 모델 목록과 다운로드한 모델 목록은 서로 다릅니다. |
| 수명 주기 | 검색 → 다운로드 → 로드 → 사용 → 언로드. |
| 별칭 | 짧은 이름으로 사용 가능한 적절한 하드웨어 변형을 선택할 수 있습니다. |
| 네이티브 및 REST | 프로세스 내 추론에는 웹 서비스가 필요하지 않습니다. OpenAI 호환 클라이언트는 선택 사항인 로컬 엔드포인트를 사용합니다. |
| 버전 | SDK 세대마다 API가 다릅니다. 설치한 패키지에 맞는 예제를 사용하세요. |

## 자료

- [최신 SDK 참조 문서](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK 마이그레이션 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Inference SDK 통합](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [네이티브 채팅 완성](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## 다음 단계

계속해서 [Part 3: OpenAI와 SDK 사용하기](part3-sdk-and-apis.md) OpenAI 클라이언트를 로컬 모델에 연결합니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->