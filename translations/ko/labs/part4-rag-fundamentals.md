![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 4부: Foundry Local로 RAG 애플리케이션 구축하기

## 개요

대규모 언어 모델은 강력하지만, 학습 데이터에 포함된 내용만 알고 있습니다. **검색 증강 생성 (RAG)** 은 쿼리 시점에 모델에 관련 맥락을 제공하여 이 문제를 해결합니다. 맥락은 자체 문서, 데이터베이스 또는 지식 베이스에서 가져옵니다.

이 실습에서는 다음을 실행하는 완전한 RAG 파이프라인을 구축합니다. **전적으로 디바이스에서** Foundry Local을 사용합니다. 클라우드 서비스, 벡터 데이터베이스, 임베딩 API 없이 로컬 검색과 로컬 모델만 사용합니다.

## 학습 목표

이 실습을 마치면 다음을 할 수 있습니다.

- RAG가 무엇이고 AI 애플리케이션에서 왜 중요한지 설명하기
- 텍스트 문서에서 로컬 지식 베이스 구축하기
- 관련 맥락을 찾는 간단한 검색 함수 구현하기
- 검색된 사실을 바탕으로 모델을 응답하게 하는 시스템 프롬프트 작성하기
- 전체 검색 → 보강 → 생성 파이프라인을 디바이스에서 실행하기
- 간단한 키워드 검색과 벡터 검색 간의 절충점 이해하기

---

## 사전 요구 사항

- 완료 [3부: OpenAI와 함께 Foundry Local SDK 사용하기](part3-sdk-and-apis.md)
- Foundry Local CLI 설치 및 `phi-3.5-mini` 모델 다운로드 완료

---

## 개념: RAG란 무엇인가요?

RAG가 없으면 LLM은 학습 데이터만으로 답할 수 있습니다. 학습 데이터는 오래되었거나 불완전하거나 비공개 정보를 포함하지 않을 수 있습니다.

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

RAG를 사용하면 먼저 관련 문서를 <strong>검색한</strong> 다음, 응답을 <strong>생성하기</strong> 전에 해당 맥락으로 프롬프트를 <strong>보강</strong> 합니다.

![RAG 파이프라인](../../../translated_images/ko/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

핵심은 다음과 같습니다. **모델이 답을 "알고" 있을 필요는 없습니다. 올바른 문서를 읽기만 하면 됩니다..**

---

## 실습 과제

### 과제 1: 지식 베이스 이해하기

사용 중인 언어의 RAG 예제를 열고 지식 베이스를 살펴보세요.

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

지식 베이스는 다음을 포함하는 간단한 딕셔너리 목록입니다. `title` 및 `content` 필드:

```python
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription..."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model..."
        ),
    },
    # ... more entries
]
```

각 항목은 한 주제에 관한 집중적인 정보 조각인 지식 "청크" 하나를 나타냅니다.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

지식 베이스는 객체 배열로 동일한 구조를 사용합니다.

```javascript
const KNOWLEDGE_BASE = [
  {
    title: "Foundry Local Overview",
    content:
      "Foundry Local brings the power of Azure AI Foundry to your local " +
      "device without requiring an Azure subscription...",
  },
  {
    title: "Supported Hardware",
    content:
      "Foundry Local automatically selects the best model variant for " +
      "your hardware...",
  },
  // ... more entries
];
```

</details>

<details>
<summary><b>💜 C#: <code>csharp/RagPipeline.cs</code></b></summary>

지식 베이스는 이름이 지정된 튜플 목록을 사용합니다.

```csharp
private static readonly List<(string Title, string Content)> KnowledgeBase =
[
    ("Foundry Local Overview",
     "Foundry Local brings the power of Azure AI Foundry to your local " +
     "device without requiring an Azure subscription..."),

    ("Supported Hardware",
     "Foundry Local automatically selects the best model variant for " +
     "your hardware..."),

    // ... more entries
];
```

</details>

> **실제 애플리케이션에서는**, 지식 베이스를 디스크의 파일, 데이터베이스, 검색 인덱스 또는 API에서 가져옵니다. 이 실습에서는 단순하게 유지하기 위해 메모리 내 목록을 사용합니다.

---

### 과제 2: 검색 함수 이해하기

검색 단계에서는 사용자의 질문과 가장 관련 있는 청크를 찾습니다. 이 예제에서는 **키워드 중복** 을 사용합니다. 쿼리의 단어가 각 청크에도 몇 개나 나타나는지 세는 방식입니다.

<details>
<summary><b>🐍 Python</b></summary>

```python
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to the query."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]
```

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```javascript
function retrieve(query, topK = 2) {
  const queryWords = new Set(query.toLowerCase().split(/\s+/));
  const scored = KNOWLEDGE_BASE.map((chunk) => {
    const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
    let overlap = 0;
    for (const w of queryWords) {
      if (chunkWords.has(w)) overlap++;
    }
    return { overlap, chunk };
  });
  scored.sort((a, b) => b.overlap - a.overlap);
  return scored.slice(0, topK).map((s) => s.chunk);
}
```

</details>

<details>
<summary><b>💜 C#</b></summary>

```csharp
private static List<(string Title, string Content)> Retrieve(string query, int topK = 2)
{
    var queryWords = new HashSet<string>(
        query.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));

    return KnowledgeBase
        .Select(chunk =>
        {
            var chunkWords = new HashSet<string>(
                chunk.Content.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));
            var overlap = queryWords.Intersect(chunkWords).Count();
            return (Overlap: overlap, Chunk: chunk);
        })
        .OrderByDescending(x => x.Overlap)
        .Take(topK)
        .Select(x => x.Chunk)
        .ToList();
}
```

</details>

**작동 방식:**
1. 쿼리를 개별 단어로 분리합니다.
2. 각 지식 청크에서 쿼리 단어가 몇 개나 나타나는지 셉니다.
3. 중복 점수에 따라 정렬합니다. (높은 점수부터)
4. 가장 관련성이 높은 상위 k개 청크를 반환합니다.

> **절충점:** 키워드 중복은 간단하지만 한계가 있습니다. 동의어나 의미를 이해하지 못합니다. 프로덕션 RAG 시스템은 일반적으로 **임베딩 벡터** 와 **벡터 데이터베이스** 를 사용한 의미 기반 검색을 사용합니다. 하지만 키워드 중복은 훌륭한 출발점이며 추가 종속성이 필요하지 않습니다.

---

### 과제 3: 보강된 프롬프트 이해하기

검색된 맥락은 모델에 전송하기 전에 **시스템 프롬프트** 에 삽입됩니다.

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

주요 설계 결정:
- **"제공된 정보만"** 사용하도록 하여 맥락에 없는 사실을 모델이 환각하지 않게 합니다.
- **"맥락에 충분한 정보가 없으면 그렇게 답하기"** 를 통해 솔직하게 "모르겠습니다"라고 답하도록 유도합니다.
- 맥락은 시스템 메시지에 배치되어 모든 응답에 영향을 줍니다.

---

### 과제 4: RAG 파이프라인 실행하기

전체 예제를 실행하세요.

**Python:**
```bash
cd python
python foundry-local-rag.py
```

**JavaScript:**
```bash
cd javascript
node foundry-local-rag.mjs
```

**C#:**
```bash
cd csharp
dotnet run rag
```

다음 세 가지 항목이 출력됩니다.
1. <strong>질문</strong> 입력된 내용
2. **검색된 맥락** 지식 베이스에서 선택된 청크
3. <strong>답변</strong> 해당 맥락만 사용해 모델이 생성한 답변

출력 예시:
```
Question: How do I install Foundry Local and what hardware does it support?

--- Retrieved Context ---
### Installation
On Windows install Foundry Local with: winget install Microsoft.FoundryLocal...

### Supported Hardware
Foundry Local automatically selects the best model variant for your hardware...
-------------------------

Answer: To install Foundry Local, you can use the following methods depending
on your operating system: On Windows, run `winget install Microsoft.FoundryLocal`.
On macOS, use `brew install microsoft/foundrylocal/foundrylocal`...
```

모델의 답변이 검색된 맥락에 **근거를 두고** 있다는 점에 주목하세요. 지식 베이스 문서의 사실만 언급합니다.

---

### 과제 5: 실험하고 확장하기

이해를 넓히려면 다음과 같이 수정해 보세요.

1. **질문 변경** 지식 베이스에 있는 내용과 없는 내용을 각각 질문해 보세요.
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   답변이 맥락에 없을 때 모델이 올바르게 "모르겠습니다"라고 말하나요?

2. **새 지식 청크 추가** 에 새 항목을 추가하세요. `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   이제 가격 질문을 다시 해 보세요.

3. **변경 `top_k`** 할 청크 수를 늘리거나 줄여 보세요.
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   맥락의 양은 답변 품질에 어떤 영향을 주나요?

4. **근거 제공 지침 제거** 시스템 프롬프트를 "당신은 유용한 어시스턴트입니다."로만 바꾸고 모델이 사실을 환각하기 시작하는지 확인하세요.

---

## 심층 분석: 디바이스 성능을 위한 RAG 최적화

디바이스에서 RAG를 실행하면 클라우드에는 없는 제약이 생깁니다. 제한된 RAM, 전용 GPU 부재, (CPU/또는 NPU 실행 환경)그리고 작은 모델 컨텍스트 창이 이에 해당합니다. 아래 설계 결정은 이러한 제약을 직접 해결하며 Foundry Local로 구축한 실제 프로덕션 스타일의 로컬 RAG 애플리케이션 패턴을 기반으로 합니다.

### 청킹 전략: 고정 크기 슬라이딩 윈도우

청킹, 즉 문서를 여러 조각으로 나누는 방식은 모든 RAG 시스템에서 가장 큰 영향을 미치는 결정 중 하나입니다. 디바이스 환경에서 시작할 때 권장되는 방법은 **겹침이 있는 고정 크기 슬라이딩 윈도우** 입니다.

| 매개변수 | 권장 값 | 이유 |
|-----------|------------------|-----|
| **청크 크기** | ~200 토큰 | 검색된 맥락을 간결하게 유지해 Phi-3.5 Mini의 컨텍스트 창에 시스템 프롬프트, 대화 기록, 생성된 출력이 들어갈 공간을 확보합니다. |
| <strong>중첩</strong> | ~25 토큰 (12.5%) | 청크 경계에서 정보가 손실되는 것을 방지합니다. 절차와 단계별 지침에 중요합니다. |
| <strong>토큰화</strong> | 공백 기준 분할 | 종속성이 없고 토크나이저 라이브러리도 필요하지 않습니다. 모든 계산 예산을 LLM에 사용할 수 있습니다. |

중첩은 슬라이딩 윈도우처럼 작동합니다. 새 청크는 이전 청크의 끝보다 25토큰 앞에서 시작하므로 청크 경계를 가로지르는 문장은 두 청크에 모두 포함됩니다.

> **다른 전략을 사용하지 않는 이유?**
> - **문장 기반 분할** 은 청크 크기를 예측하기 어렵게 만듭니다. 일부 안전 절차는 매우 긴 단일 문장으로 되어 있어 적절히 분할되지 않을 수 있습니다.
> - **섹션 인식 분할** (은 `##` 제목) 을 기준으로 나누므로 청크 크기가 크게 달라집니다. 일부는 너무 작고, 다른 일부는 모델의 컨텍스트 창에 비해 너무 큽니다.
> - **의미 기반 청킹** (임베딩 기반 주제 감지) 는 검색 품질이 가장 뛰어나지만 Phi-3.5 Mini와 함께 메모리에 두 번째 모델이 필요하므로, 공유 메모리가 8~16GB인 하드웨어에서는 위험할 수 있습니다.

### 검색 수준 높이기: TF-IDF 벡터

이 실습의 키워드 중복 방식도 작동하지만, 임베딩 모델을 추가하지 않고 검색 성능을 높이고 싶다면 **TF-IDF (단어 빈도-역문서 빈도)** 가 훌륭한 절충안입니다.

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF는 각 단어가 해당 청크에서 얼마나 중요한지를 바탕으로 각 청크를 숫자 벡터로 변환합니다. *전체 청크와 비교하여*. 쿼리 시점에는 질문도 같은 방식으로 벡터화한 다음 코사인 유사도로 비교합니다. SQLite와 순수 JavaScript/또는 Python으로 구현할 수 있습니다. 벡터 데이터베이스나 임베딩 API는 필요하지 않습니다.

> **성능:** 고정 크기 청크에 TF-IDF 코사인 유사도를 적용하면 일반적으로 **~1ms 검색**, 이 걸립니다. 임베딩 모델이 각 쿼리를 인코딩하는 ~100~500ms와 비교하면 빠릅니다. 20개 이상의 문서를 1초 안에 청크화하고 인덱싱할 수 있습니다.

### 엣지/제약이 있는 디바이스를 위한 컴팩트 모드

매우 제약이 심한 하드웨어에서 실행할 때 (구형 노트북, 태블릿, 현장 디바이스)다음 세 가지 설정을 줄여 리소스 사용량을 낮출 수 있습니다.

| 설정 | 표준 모드 | 엣지/컴팩트 모드 |
|---------|--------------|-------------------|
| **시스템 프롬프트** | ~300 토큰 | ~80 토큰 |
| **최대 출력 토큰** | 1024 | 512 |
| **검색된 청크 수 (상위 k개)** | 5 | 3 |

검색된 청크가 적으면 모델이 처리할 맥락이 줄어 지연 시간과 메모리 부담이 감소합니다. 시스템 프롬프트를 짧게 하면 컨텍스트 창에서 실제 답변에 사용할 공간이 늘어납니다. 컨텍스트 창의 토큰 하나하나가 중요한 디바이스에서는 이 절충이 유용합니다.

### 메모리에 모델 하나만 유지

디바이스 RAG에서 가장 중요한 원칙 중 하나는 **로드된 모델을 하나만 유지하는 것입니다**. 검색에 임베딩 모델을 사용하고 <em>및</em> 생성에 언어 모델을 사용하면 제한된 NPU/RAM 리소스를 두 모델이 나누어 사용하게 됩니다. 가벼운 검색 방식인 (키워드 중복과 TF-IDF는) 이 문제를 완전히 피합니다.

- 임베딩 모델이 LLM과 메모리 사용량을 두고 경쟁하지 않습니다.
- 콜드 스타트가 더 빠릅니다. 로드할 모델이 하나뿐입니다.
- 메모리 사용량을 예측할 수 있으며 LLM이 사용 가능한 리소스를 모두 확보합니다.
- RAM이 8GB뿐인 머신에서도 작동합니다.

### 로컬 벡터 저장소로서의 SQLite

중소 규모의 문서 모음, 즉 (수백 개에서 수천 개 초반의 청크), **에는 SQLite가 충분히 빠르며** 브루트포스 코사인 유사도 검색을 수행할 수 있고 인프라가 전혀 필요하지 않습니다.

- 단일 `.db` 디스크 파일로 제공되며 서버 프로세스나 설정이 필요하지 않습니다.
- 모든 주요 언어 런타임에 포함되어 있습니다. (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- 문서 청크와 TF-IDF 벡터를 하나의 테이블에 함께 저장합니다.
- 이 규모에서는 Pinecone, Qdrant, Chroma 또는 FAISS가 필요하지 않습니다.

### 성능 요약

이러한 설계 선택을 결합하면 일반 소비자용 하드웨어에서도 응답성이 뛰어난 RAG를 구현할 수 있습니다.

| 지표 | 디바이스 성능 |
|--------|----------------------|
| **검색 지연 시간** | ~1ms (TF-IDF) 에서 ~5ms (키워드 중복) |
| **수집 속도** | 20개 문서를 청크화하고 인덱싱하는 데 < 1초 |
| **메모리에 로드된 모델** | 1 (LLM만 사용, 임베딩 모델 없음) |
| **저장 공간 오버헤드** | < SQLite의 청크 및 벡터에 1MB |
| **콜드 스타트** | 단일 모델 로드, 임베딩 런타임 시작 없음 |
| **최소 하드웨어 사양** | RAM 8GB, CPU만 사용 (GPU 불필요) |

> **업그레이드가 필요한 경우:** 긴 문서 수백 개, 혼합 콘텐츠 유형 (표, 코드, 일반 텍스트)로 확장하거나 쿼리의 의미 이해가 필요하다면 임베딩 모델을 추가하고 벡터 유사도 검색으로 전환하는 것을 고려하세요. 문서 범위가 명확한 대부분의 디바이스 사용 사례에서는 TF-IDF와 SQLite를 사용하면 리소스를 최소한으로 사용하면서 훌륭한 결과를 얻을 수 있습니다.

---

## 주요 개념

| 개념 | 설명 |
|---------|-------------|
| <strong>검색</strong> | 사용자 쿼리를 바탕으로 지식 베이스에서 관련 문서를 찾는 것 |
| <strong>보강</strong> | 검색된 문서를 맥락으로 프롬프트에 삽입하는 것 |
| <strong>생성</strong> | LLM이 제공된 맥락에 근거한 답변을 생성하는 것 |
| <strong>청킹</strong> | 큰 문서를 더 작고 집중된 조각으로 나누는 것 |
| **근거 제공** | 모델이 제공된 맥락만 사용하도록 제한하는 것 (환각을 줄입니다) |
| **상위 k개** | 검색할 가장 관련성 높은 청크의 개수 |

---

## 프로덕션의 RAG와 이 실습의 비교

| 항목 | 이 실습 | 디바이스 최적화 | 클라우드 프로덕션 |
|--------|----------|--------------------|-----------------|
| **지식 베이스** | 메모리 내 목록 | 디스크 파일, SQLite | 데이터베이스, 검색 인덱스 |
| <strong>검색</strong> | 키워드 중복 | TF-IDF + 코사인 유사도 | 벡터 임베딩 + 유사도 검색 |
| <strong>임베딩</strong> | 필요 없음 | 필요 없음, TF-IDF 벡터 사용 | 임베딩 모델 (로컬 또는 클라우드) |
| **벡터 저장소** | 필요 없음 | SQLite (단일 `.db` 파일) | FAISS, Chroma, Azure AI Search 등 |
| <strong>청킹</strong> | 수동 | 고정 크기 슬라이딩 윈도우 (~200토큰, 25토큰 중첩) | 의미 기반 또는 재귀적 청킹 |
| **메모리에 로드된 모델** | 1 (LLM) | 1 (LLM) | 2+ (임베딩 + LLM) |
| **검색 지연 시간** | ~5ms | ~1ms | ~100~500ms |
| <strong>규모</strong> | 문서 5개 | 문서 수백 개 | 문서 수백만 개 |

여기서 익히는 패턴인 (검색, 보강, 생성) 은 규모와 관계없이 동일합니다. 검색 방식은 개선되지만 전체 아키텍처는 그대로 유지됩니다. 가운데 열은 경량 기법을 사용해 온디바이스에서 구현할 수 있는 수준을 보여 줍니다. 클라우드 규모의 성능 대신 개인정보 보호, 오프라인 기능, 외부 서비스에 대한 지연 시간 제로를 선택하는 로컬 애플리케이션에 가장 적합한 방식인 경우가 많습니다.

---

## 핵심 요점

| 개념 | 배운 내용 |
|---------|------------------|
| RAG 패턴 | 검색 + 보강 + 생성: 모델에 적절한 컨텍스트를 제공하면 데이터에 관한 질문에 답할 수 있습니다 |
| 온디바이스 | 클라우드 API나 벡터 데이터베이스 구독 없이 모든 작업이 로컬에서 실행됩니다 |
| 근거 설정 지침 | 환각을 방지하려면 시스템 프롬프트의 제약 조건이 매우 중요합니다 |
| 키워드 중복 | 검색을 시작하기에 간단하면서도 효과적인 방법 |
| TF-IDF + SQLite | 임베딩 모델 없이도 검색을 1ms 미만으로 유지하는 경량 업그레이드 경로 |
| 메모리에 모델 하나 | 리소스가 제한된 하드웨어에서는 LLM과 함께 임베딩 모델을 로드하지 마세요 |
| 청크 크기 | 중복되는 부분을 두고 약 200토큰으로 나누면 검색 정확도와 컨텍스트 창 효율성의 균형을 맞출 수 있습니다 |
| 엣지/컴팩트 모드 | 제약이 매우 큰 기기에서는 청크 수를 줄이고 프롬프트를 짧게 사용하세요 |
| 범용 패턴 | 동일한 RAG 아키텍처는 문서, 데이터베이스, API, 위키 등 모든 데이터 소스에서 작동합니다 |

> **온디바이스 RAG 애플리케이션 전체를 보고 싶으신가요?** 다음 자료를 확인해 보세요: [Gas Field Local RAG](https://github.com/leestott/local-rag). 실제 문서 세트를 사용해 이러한 최적화 패턴을 보여 주는, Foundry Local과 Phi-3.5 Mini로 구축한 프로덕션 스타일의 오프라인 RAG 에이전트입니다.

---

## 다음 단계

다음 내용을 계속 읽어 [파트 5: AI 에이전트 구축](part5-single-agents.md) 페르소나, 지침, 다중 턴 대화를 활용해 Microsoft Agent Framework로 지능형 에이전트를 구축하는 방법을 알아보세요.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->