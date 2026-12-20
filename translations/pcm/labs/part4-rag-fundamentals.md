![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 4: Build RAG Application wit Foundry Local

## Overview

Large Language Models get plenty power, but na only wetin dey inside dia training data dem sabi. **Retrieval-Augmented Generation (RAG)** dey solve dis one by giving di model relevant context wen e dey answer question - wey e collect from your own documents, databases, or knowledge bases.

For dis lab, you go build complete RAG pipeline wey go run **entirely for your device** using Foundry Local. No cloud services, no vector databases, no embeddings API - na only local retrieval and local model.

## Learning Objectives

By di time you finish dis lab, you go fit:

- Explain wetin RAG be and why e matter for AI applications
- Build local knowledge base from text documents
- Implement simple retrieval function to find relevant context
- Compose system prompt wey ground di model on retrieved facts
- Run di full Retrieve → Augment → Generate pipeline for your device
- Understand di trade-offs between simple keyword retrieval and vector search

---

## Prerequisites

- Finish [Part 3: Use Foundry Local SDK wit OpenAI](part3-sdk-and-apis.md)
- Install Foundry Local CLI and `phi-3.5-mini` download model

---

## Concept: Wetin Be RAG?

Without RAG, LLM fit only answer from wetin dey inside im training data - wey fit don old, no complete, or no include your private information:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Wit RAG, you **retrieve** relevant documents first, then **augment** di prompt wit dat context before **you generate** answer:

![RAG Pipeline](../../../translated_images/pcm/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Di main idea na: **di model no need to "sabi" di answer; e just need to read di correct documents.**

---

## Lab Exercises

### Exercise 1: Understand di Knowledge Base

Open di RAG example for your language and check di knowledge base:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Di knowledge base na simple list of dictionaries wey get `title` and `content` fields:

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

Each entry represent one "chunk" of knowledge - one focused piece of information about one topic.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Di knowledge base use di same structure as array of objects:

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

Di knowledge base use list of named tuples:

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

> **For real application**, di knowledge base go come from files wey dey disk, database, search index, or API. For dis lab, we go use list wey dey memory to make things simple.

---

### Exercise 2: Understand di Retrieval Function

Di retrieval step dey find di chunks wey most relate to person question. Dis example dey use **keyword overlap** - e dey count how many words for di question dey inside each chunk:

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

**How e dey work:**
1. Split di question into individual words
2. For each knowledge chunk, count how many words from di question dey inside dat chunk
3. Sort by overlap score (put di highest one first)
4. Return di top-k chunks wey most relate

> **Trade-off:** Keyword overlap simple but e get limit; e no understand synonyms or meaning. RAG systems wey dem use for production normally use **embedding vectors** and **vector database** for semantic search. But keyword overlap na better place to start and e no need extra dependencies.

---

### Exercise 3: Understand di Augmented Prompt

Dem dey put di retrieved context inside di **system prompt** before dem send am to di model:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Important design decisions:
- **"ONLY di information wey dem provide"** - e stop di model from hallucinating facts wey no dey inside di context
- **"If di context no get enough information, talk so"** - e encourage honest "I no know" answers
- Dem dey put di context for system message so e fit shape all answers

---

### Exercise 4: Run di RAG Pipeline

Run di complete example:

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

You suppose see three things wey dem print:
1. **Di question** wey dem dey ask
2. **Di retrieved context** - di chunks wey dem select from di knowledge base
3. **Di answer** - na di model generate am using only dat context

Example output:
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

Notice say di model answer dey **grounded** inside di retrieved context - e only mention facts from di knowledge base documents.

---

### Exercise 5: Try Things and Extend Am

Try dis changes to understand am better:

1. **Change di question** - ask about something wey dey inside di knowledge base and something wey NO dey inside:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Di model dey correctly talk say "I no know" wen di answer no dey inside di context?

2. **Add new knowledge chunk** - add new entry to `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Now ask di pricing question again.

3. **Change `top_k`** - retrieve more or fewer chunks:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   How di amount of context dey affect answer quality?

4. **Remove di grounding instruction** - change di system prompt to just "You are a helpful assistant." and check whether di model go start hallucinating facts.

---

## Deep Dive: Make RAG Perform Better for Your Device

To run RAG for your device, you go face some limits wey no dey cloud: RAM wey no plenty, no dedicated GPU (CPU/NPU execution), and small model context window. Di design decisions wey dey below directly handle dis limits, and dem dey based on patterns from local RAG applications wey dem build for production-like use wit Foundry Local.

### Chunking Strategy: Fixed-Size Sliding Window

Chunking - how you dey split documents into pieces - na one of di decisions wey get biggest effect for any RAG system. For device use, **fixed-size sliding window wit overlap** na di recommended way to start:

| Parameter | Wetin We Recommend | Why |
|-----------|------------------|-----|
| **Chunk size** | ~200 tokens | E keep retrieved context compact, and leave space inside Phi-3.5 Mini context window for system prompt, conversation history, and generated output |
| **Overlap** | ~25 tokens (12.5%) | E stop information loss for chunk boundaries - dis one matter for procedures and step-by-step instructions |
| **Tokenization** | Whitespace split | E no need any dependencies or tokenizer library. All compute budget go stay wit di LLM |

Di overlap dey work like sliding window: each new chunk start 25 tokens before di previous one end, so sentences wey cross chunk boundaries dey inside both chunks.

> **Why no use other strategies?**
> - **Sentence-based splitting** dey produce chunk sizes wey no predictable; some safety procedures na one long sentence wey no go split well
> - **Section-aware splitting** (on `##` headings) dey create chunks wey size dey differ plenty - some too small, others too big for di model context window
> - **Semantic chunking** (topic detection wey use embeddings) dey give di best retrieval quality, but e need second model for memory alongside Phi-3.5 Mini - e fit risky for hardware wey get 8-16 GB shared memory

### Improve Retrieval: TF-IDF Vectors

Di keyword overlap method for dis lab dey work, but if you want better retrieval without adding embedding model, **TF-IDF (Term Frequency-Inverse Document Frequency)** na very good middle ground:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF dey turn each chunk into number vector based on how important each word be inside dat chunk *when you compare am wit all chunks*. When person ask question, dem go turn am into vector di same way and compare am using cosine similarity. You fit implement dis wit SQLite and pure JavaScript/Python - no vector database, no embedding API.

> **Performance:** TF-IDF cosine similarity for fixed-size chunks normally get **~1ms retrieval**, when you compare am wit ~100-500ms wen embedding model dey encode each question. You fit chunk and index all 20+ documents in under one second.

### Edge/Compact Mode for Devices Wey Get Limits

Wen you dey run am for hardware wey get plenty limits (old laptops, tablets, field devices), you fit reduce resource use by making three settings smaller:

| Setting | Standard Mode | Edge/Compact Mode |
|---------|--------------|-------------------|
| **System prompt** | ~300 tokens | ~80 tokens |
| **Max output tokens** | 1024 | 512 |
| **Retrieved chunks (top-k)** | 5 | 3 |

Fewer retrieved chunks mean say di model get less context to process, and dis dey reduce latency and memory pressure. Shorter system prompt dey free more space for di actual answer inside di context window. Dis trade-off worth am for devices wey every context window token matter.

### One Model for Memory

One of di most important rules for RAG wey dey run for your device na: **keep only one model loaded**. If you use embedding model for retrieval *and* language model for generation, you dey share limited NPU/RAM resources between two models. Lightweight retrieval (keyword overlap, TF-IDF) no get dis problem at all:

- No embedding model dey compete wit LLM for memory
- Cold start dey faster - na only one model to load
- Memory use dey predictable - LLM go get all available resources
- E dey work for machines wey get as little as 8 GB RAM

### SQLite as Local Vector Store

For collections wey get small or medium number of documents (hundreds to low thousands of chunks), **SQLite dey fast enough** for brute-force cosine similarity search and e no add any infrastructure:

- One `.db` file for disk - no server process, no configuration
- Every major language runtime dey come wit am (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- E dey store document chunks and dia TF-IDF vectors together for one table
- No need for Pinecone, Qdrant, Chroma, or FAISS for dis size

### Performance Summary

Dis design choices work together to make RAG respond well for regular devices:

| Metric | Performance for Device |
|--------|----------------------|
| **Retrieval latency** | ~1ms (TF-IDF) to ~5ms (keyword overlap) |
| **Ingestion speed** | Dem fit chunk and index 20 documents in < 1 second |
| **Models for memory** | 1 (Na only LLM - no embedding model) |
| **Storage overhead** | < 1 MB for chunks + vectors inside SQLite |
| **Cold start** | Load one model only, no embedding runtime startup |
| **Minimum hardware** | 8 GB RAM, CPU only (no GPU needed) |

> **When to upgrade:** If you dey work wit hundreds of long documents, different content types (tables, code, prose), or you need query meaning, think about adding embedding model and changing to vector similarity search. For most cases wey use focused document sets on-device, TF-IDF + SQLite dey give excellent results wit small resource use.

---

## Main Concepts

| Concept | Description |
|---------|-------------|
| **Retrieval** | Finding documents wey relate from knowledge base based on wetin user ask |
| **Augmentation** | Putting retrieved documents inside prompt as context |
| **Generation** | LLM dey produce answer wey grounded on di context wey dem provide |
| **Chunking** | Breaking big documents into smaller pieces wey focus on one thing |
| **Grounding** | Limiting di model to use only di context wey dem provide (e reduce hallucination) |
| **Top-k** | Number of chunks wey relate most wey dem go retrieve |

---

## RAG for Production vs. Dis Lab

| Aspect | Dis Lab | Optimized for Device | Cloud Production |
|--------|----------|--------------------|-----------------|
| **Knowledge base** | List wey dey memory | Files for disk, SQLite | Database, search index |
| **Retrieval** | Keyword overlap | TF-IDF + cosine similarity | Vector embeddings + similarity search |
| **Embeddings** | No need | None - TF-IDF vectors | Embedding model (local or cloud) |
| **Vector store** | No need | SQLite (one `.db` file) | FAISS, Chroma, Azure AI Search, etc. |
| **Chunking** | Manual | Fixed-size sliding window (~200 tokens, 25-token overlap) | Semantic or recursive chunking |
| **Models for memory** | 1 (LLM) | 1 (LLM) | 2+ (embedding + LLM) |
| **Time wey retrieval take** | ~5ms | ~1ms | ~100-500ms |
| **Scale** | 5 documents | Hundreds of documents | Millions of documents |

Di patterns wey you learn for here (retrieve, augment, generate) na di same for any scale. Di retrieval method dey improve, but di overall architecture dey remain di same. Di middle column show wetin lightweight techniques fit achieve for device, and e often dey sweet spot for local applications wey you dey exchange cloud-scale for privacy, offline ability, and zero delay to external services.

---

## Main Things to Remember

| Concept | Wetin You Learn |
|---------|------------------|
| RAG pattern | Retrieve + Augment + Generate: give di model di correct context and e fit answer questions about your data |
| For di device | Everything dey run locally, no cloud APIs or vector database subscriptions |
| Grounding instructions | System prompt constraints dey important well-well to prevent hallucination |
| Keyword overlap | Simple but effective way to start retrieval |
| TF-IDF + SQLite | Lightweight upgrade path wey keep retrieval under 1ms without embedding model |
| One model for memory | No load embedding model alongside di LLM for hardware wey get plenty constraints |
| Chunk size | About 200 tokens with overlap dey balance retrieval precision and context window efficiency |
| Edge/compact mode | Use fewer chunks and shorter prompts for devices wey get plenty constraints |
| Universal pattern | Di same RAG architecture dey work for any data source: documents, databases, APIs, or wikis |

> **You wan see complete on-device RAG application?** Check out [Gas Field Local RAG](https://github.com/leestott/local-rag), production-style offline RAG agent wey dem build with Foundry Local and Phi-3.5 Mini, wey dey show these optimisation patterns with real-world document set.

---

## Next Steps

Continue go [Part 5: Building AI Agents](part5-single-agents.md) to learn how to build intelligent agents with personas, instructions, and multi-turn conversations using Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->