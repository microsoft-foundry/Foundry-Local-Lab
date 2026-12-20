![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 12부: Zava Creative Writer용 웹 UI 구축

> **목표:** Zava Creative Writer에 브라우저 기반 프런트엔드를 추가하여 단일 로컬 웹 서버에서 모든 것을 제공하고, 실시간 에이전트 상태 배지와 스트리밍되는 기사 텍스트를 통해 다중 에이전트 파이프라인의 실행 과정을 실시간으로 확인합니다.

에서 [7부](part7-zava-creative-writer.md) 에서 Zava Creative Writer를 **CLI 애플리케이션** (JavaScript, C#) 및 **헤드리스 API** (Python). 이 실습에서는 공유 **순수 HTML/CSS/JavaScript** 프런트엔드를 각 백엔드에 연결하여 사용자가 터미널 대신 브라우저를 통해 파이프라인과 상호작용할 수 있도록 합니다.

---

## 학습 내용

| 목표 | 설명 |
|-----------|-------------|
| 백엔드에서 정적 파일 제공 | API 경로와 함께 HTML/CSS/JS 디렉터리 마운트 |
| 브라우저에서 스트리밍 NDJSON 처리 | Fetch API를 사용하여 `ReadableStream` 줄로 구분된 JSON 읽기 |
| 스트리밍 메시지 | 백엔드의 진행 메시지와 알려진 차이점 비교 |
| 점진적 UI 업데이트 | 에이전트 상태 배지를 업데이트하고 토큰 단위로 기사 텍스트 스트리밍 |
| CLI 앱에 HTTP 계층 추가 | 기존 오케스트레이터 로직을 Express 스타일 서버로 감싸기 (JS) 또는 ASP.NET Core 최소 API (C#) |

---

## 아키텍처

UI는 정적 파일 한 세트로 구성되며 (`index.html`, `style.css`, `app.js`) 세 백엔드에서 공유합니다. 각 백엔드는 동일한 두 경로를 제공합니다.

![Zava UI 아키텍처 — 세 백엔드가 공유하는 프런트엔드](../../../images/part12-architecture.svg)

| 경로 | 메서드 | 용도 |
|-------|--------|---------|
| `/` | GET | 정적 UI 제공 |
| `/api/article` | POST | 다중 에이전트 파이프라인을 실행하고 진행 메시지를 스트리밍 |

프런트엔드는 JSON 본문을 전송하고 응답을 줄바꿈으로 구분된 JSON으로 읽습니다 (NDJSON). 각 객체 줄을 처리하며 `type` 필드를 사용해 올바른 패널을 업데이트하고, 다른 JSON 줄은 무시합니다.

요청 본문에는 `research`, `products`가 포함되고, `assignment` 문자열 필드도 포함됩니다. 백엔드가 응답 미디어 유형을 `text/event-stream`로 설정하지만 Server-Sent Events 프레이밍은 사용하지 않습니다 (`data:` 줄과 빈 줄 구분자).

Python 백엔드는 각 진행 메시지와 최종 평가 배열을 각각 별도의 JSON 줄로 내보냅니다. 세 백엔드의 동작이 동일한지는 검증되지 않았습니다.

| 메시지 유형 | 의미 |
|-------------|---------|
| `message` | 상태 업데이트 (예: "연구원 에이전트 작업 시작 중...") |
| `researcher` | 조사 결과 준비 완료 |
| `marketing` | 제품 검색 결과 준비 완료 |
| `writer` | 작성자 시작 또는 완료 (포함 `{ start: true }` 또는 `{ complete: true }`) |
| `partial` | 작성자가 스트리밍하는 단일 토큰 (포함 `{ text: "..." }`) |
| `editor` | 편집자 판정 준비 완료 |
| `error` | 문제가 발생했습니다 |

![브라우저의 메시지 유형 라우팅](../../../images/part12-message-types.svg)

![스트리밍 순서 — 브라우저와 백엔드 간 통신](../../../images/part12-streaming-sequence.svg)

---

## 사전 요구 사항

- 완료 [7부: Zava Creative Writer](part7-zava-creative-writer.md)
- 지원되는 Foundry Local 플랫폼: Windows 11, 버전 24H2 (빌드 26100) 이상 또는 macOS/지원되는 아키텍처의 Linux. 플랫폼 세부 정보는 [Foundry Local SDK 참조 문서](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 를 확인하세요.
- 실행하려는 백엔드의 런타임: **Python 3.11–3.14**, **Node.js 22 이상**, 또는 **.NET 10 SDK**.
- 인터넷 연결 및 첫 실행에 필요한 충분한 디스크 공간. 각 백엔드는 SDK를 사용해 `phi-3.5-mini` 아직 캐시되지 않은 경우 다운로드합니다. Foundry Local CLI를 설치하거나 모델을 미리 다운로드할 필요는 없습니다.
- 최신 웹 브라우저 (Chrome, Edge, Firefox 또는 Safari)

---

## 공유 UI

백엔드 코드를 수정하기 전에 잠시 시간을 내어 세 언어 실습 트랙 모두에서 사용할 프런트엔드를 살펴보세요. 파일은 다음 위치에 있습니다 `zava-creative-writer-local/ui/`:

| 파일 | 용도 |
|------|---------|
| `index.html` | 페이지 레이아웃: 입력 양식, 에이전트 상태 배지, 기사 출력 영역, 접을 수 있는 세부 정보 패널 |
| `style.css` | 상태 배지 색상 상태를 적용한 최소한의 스타일 (대기 중, 실행 중, 완료, 오류) |
| `app.js` | Fetch 호출, `ReadableStream` 줄 판독기 및 DOM 업데이트 로직 |

> **팁:** 를 열어 `index.html` 브라우저에서 직접 미리 볼 수 있습니다. 백엔드가 없으므로 아직 아무 기능도 작동하지 않지만 구조를 확인할 수 있습니다.

### 스트림 판독기 작동 방식

다음은 `app.js` 의 발췌 코드로, 응답 본문을 청크 단위로 읽고 줄바꿈 경계에서 분리합니다.

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

각 파싱된 메시지는 `handleMessage()`로 전달되며, 이 함수는 `msg.type`에 따라 해당 DOM 요소를 업데이트합니다. 나머지 버퍼를 스트림 종료 후 어떻게 처리하는지 보려면 `app.js` 에서 전체 함수를 확인하세요.

---

## 실습

### 실습 1: UI와 함께 Python 백엔드 실행

Python (FastAPI) 변형에는 이미 스트리밍 API 엔드포인트가 있습니다. 유일한 변경 사항은 `ui/` 폴더를 정적 파일로 마운트하는 것입니다.

**1.1** Python API 디렉터리로 이동하여 종속성을 설치합니다.

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** 서버를 시작합니다.

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** 브라우저에서 `http://localhost:8000`를 엽니다. 세 개의 텍스트 필드와 "Generate Article" 버튼이 있는 Zava Creative Writer UI가 표시됩니다.

**1.4** 클릭합니다 **Generate Article** 기본값을 사용합니다. 출력 패널에서 에이전트 상태 변경과 기사 텍스트를 확인하세요. 편집자가 수정을 요청하면 작성자와 편집자가 다시 실행됩니다.

편집자가 유효하지 않은 JSON이나 인식할 수 없는 결정을 반환하면, 백엔드는 기사가 승인되었다고 간주하지 않고 오류를 보냅니다.

> **문제 해결:** 페이지에 UI 대신 JSON 응답이 표시되면 정적 파일을 마운트하는 업데이트된 `main.py` 를 실행 중인지 확인하세요. 해당 `/api/article` 엔드포인트는 원래 경로에서 계속 작동하며, 정적 파일 마운트는 그 외 모든 경로에서 UI를 제공합니다.

**작동 방식:** 업데이트된 `main.py` 에는 맨 아래에 한 줄이 추가됩니다.

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

이 코드는 `zava-creative-writer-local/ui/` 의 모든 파일을 정적 자산으로 제공하며, 기본 문서는 `index.html` 입니다. 정적 마운트보다 `/api/article` POST 경로가 먼저 등록되므로 우선 적용됩니다.

---

### 실습 2: JavaScript 변형에 웹 서버 추가

JavaScript 변형은 현재 CLI 애플리케이션입니다 (`main.mjs`). 새 파일인 `server.mjs`은 동일한 에이전트 모듈을 HTTP 서버로 감싸고 공유 UI를 제공합니다.

**2.1** JavaScript 디렉터리로 이동하여 종속성을 설치합니다.

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** 웹 서버를 시작합니다.

```bash
node server.mjs
```

```powershell
node server.mjs
```

다음과 같이 표시되어야 합니다.

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** 를 브라우저에서 열고 `http://localhost:3000` 을 클릭합니다 **Generate Article**. JavaScript 백엔드는 동일한 UI를 제공합니다. 상태 메시지를 Python 백엔드와 비교해 보세요.

**코드 살펴보기:** 를 열고 주요 패턴을 확인합니다. `server.mjs` 에서 주요 패턴을 확인합니다.

- **정적 파일 제공** 은 Node.js 내장 `http`, `fs`및 `path` 모듈을 사용하며 외부 프레임워크는 필요하지 않습니다.
- **경로 탐색 방지** 요청된 경로를 정규화하고 해당 경로가 `ui/` 디렉터리 내에 있는지 확인합니다.
- **NDJSON 스트리밍** 은 `sendLine()` 도우미를 사용하여 각 객체를 직렬화하고 내부 줄바꿈을 제거한 다음 마지막에 줄바꿈을 추가합니다.
- **에이전트 오케스트레이션** 기존 `researcher.mjs`, `product.mjs`, `writer.mjs`, 및 `editor.mjs` 모듈을 변경 없이 재사용합니다.

<details>
<summary>server.mjs의 주요 코드 발췌</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### 실습 3: C# 변형에 최소 API 추가

C# 변형은 현재 콘솔 애플리케이션입니다. 새 프로젝트인 `csharp-web`은 ASP.NET Core 최소 API를 사용해 동일한 파이프라인을 웹 서비스로 제공합니다.

**3.1** C# 웹 프로젝트로 이동하여 패키지를 복원합니다.

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** 웹 서버를 실행합니다.

```bash
dotnet run
```

```powershell
dotnet run
```

다음과 같이 표시되어야 합니다.

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** 를 브라우저에서 열고 `http://localhost:5000` 을 클릭합니다 **Generate Article**.

**코드 살펴보기:** 를 열고 `Program.cs` 디렉터리에서 다음을 확인합니다. `csharp-web` 디렉터리에서 다음을 확인합니다.

- 프로젝트 파일은 `Microsoft.NET.Sdk.Web` 대신 `Microsoft.NET.Sdk`을 사용하여 ASP.NET Core 지원을 추가합니다.
- 정적 파일은 `UseDefaultFiles` 및 `UseStaticFiles` 를 통해 제공되며 공유 `ui/` 디렉터리를 가리킵니다.
- 엔드포인트는 `/api/article` 에 NDJSON 줄을 직접 쓰고 `HttpContext.Response` 실시간 스트리밍을 위해 각 줄 이후에 플러시합니다.
- 모든 에이전트 로직 (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) 은 콘솔 버전과 동일합니다.

<details>
<summary>csharp-web의 주요 코드 발췌/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### 실습 4: 에이전트 상태 배지 살펴보기

UI를 살펴보았으니 이제 프런트엔드가 상태 배지를 업데이트하는 방식을 확인해 보세요. 실제 진행 상황은 백엔드, 모델 및 스트림이 성공적으로 완료되는지에 따라 달라집니다.

**4.1** 를 편집기에서 엽니다. `zava-creative-writer-local/ui/app.js` 를 편집기에서 엽니다.

**4.2** 함수를 찾습니다. 메시지 유형을 DOM 업데이트에 매핑하는 방식을 확인하세요. `handleMessage()` 메시지 유형을 DOM 업데이트에 매핑하는 방식을 확인하세요.

| 메시지 유형 | UI 동작 |
|-------------|-----------|
| `message` 에 "researcher"를 포함하는 | Researcher 배지를 "Running"으로 설정 |
| `researcher` | Researcher 배지를 "Done"으로 설정하고 Research Results 패널 채우기 |
| `marketing` | Product Search 배지를 "Done"으로 설정하고 Product Matches 패널 채우기 |
| `writer` 포함 `data.start` | Writer 배지를 "Running"으로 설정하고 기사 출력을 비움 |
| `partial` | 토큰 텍스트를 기사 출력에 추가 |
| `writer` 포함 `data.complete` | Writer 배지를 "Done"으로 설정 |
| `editor` | Editor 배지를 "Done"으로 설정하고 Editor Feedback 패널 채우기 |

**4.3** 기사 아래의 접을 수 있는 "Research Results", "Product Matches", "Editor Feedback" 패널을 열어 각 에이전트가 생성한 원시 JSON을 살펴보세요.

---

### 실습 5: UI 사용자 지정 (심화)

다음 개선 사항 중 하나 이상을 시도해 보세요.

**5.1 단어 수 추가.** 작성자가 작업을 마친 후 출력 패널 아래에 기사 단어 수를 표시합니다. 다음 조건에서 `handleMessage` 일 때 `type === "writer"` 및 `data.complete` 가 true인 경우, 이를

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**계산할 수 있습니다..** 5.2 재시도 표시기 추가 `message` 편집자가 수정을 요청하면 파이프라인이 다시 실행됩니다. 상태 패널에 "Revision 1" 또는 "Revision 2" 배너를 표시합니다. "Revision"을 포함하는

**유형을 감지하고 새 DOM 요소를 업데이트합니다..** 5.3 다크 모드 `.dark` 버튼과 `<body>`클래스를 `style.css` 에 추가합니다. 배경, 텍스트 및 패널 색상을 `body.dark` 에서

---

## 선택자로 재정의합니다.

| 요약 | 수행한 작업 |
|-------------|-----|
| 방법 | Python 백엔드에서 UI 제공 `ui/` 를 마운트했습니다 `StaticFiles` FastAPI에서 |
| 폴더를 사용했습니다 | JavaScript 변형에 HTTP 서버 추가 `server.mjs` 내장 Node.js `http` 모듈을 사용해 생성했습니다. |
| 웹 API를 추가한 C# 변형 | 새로운 `csharp-web` 프로젝트를 만들고 ASP.NET Core 최소 API를 사용했습니다 |
| 브라우저에서 스트리밍 NDJSON을 소비했습니다 | 사용했고 `fetch()` 을 통해 `ReadableStream` 줄 단위 JSON 파싱을 적용했습니다 |
| UI를 실시간으로 업데이트했습니다 | 메시지 유형을 DOM 업데이트에 매핑했습니다 (배지, 텍스트, 접을 수 있는 패널) |

---

## 핵심 요점

1. 하나의 **공유 정적 프런트엔드** 는 동일한 스트리밍 프로토콜을 사용하는 모든 백엔드와 함께 작동할 수 있어, OpenAI 호환 API 패턴의 가치를 다시 한번 보여 줍니다.
2. **줄바꿈으로 구분된 JSON (NDJSON)** 은 브라우저 API에서 기본적으로 작동하는 간단한 스트리밍 형식입니다. `ReadableStream` API.
3. 은 **Python 변형** 은 이미 FastAPI 엔드포인트가 있어 변경이 가장 적게 필요했습니다. JavaScript 및 C# 변형에는 얇은 HTTP 래퍼가 필요했습니다.
4. UI를 다음과 같이 유지하면 **바닐라 HTML/CSS/JS** 빌드 도구, 프레임워크 종속성, 워크숍 학습자를 위한 추가적인 복잡성을 피할 수 있습니다.
5. 동일한 에이전트 모듈 (Researcher, Product, Writer, Editor) 은 수정 없이 재사용되며, 전송 계층만 변경됩니다.

---

## 더 읽어 보기

| 자료 | 링크 |
|----------|------|
| MDN: Readable Streams 사용하기 | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI 정적 파일 | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core 정적 파일 | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON 사양 | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

계속해서 [13부: 워크숍 완료](part13-workshop-complete.md) 워크숍에서 지금까지 만든 모든 내용을 요약해 보세요.

---

[← 11부: 도구 호출](part11-tool-calling.md) | [13부: 워크숍 완료 →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->