![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ਭਾਗ 7: Zava Creative Writer - ਕੈਪਸਟੋਨ ਐਪਲੀਕੇਸ਼ਨ

> **ਉਦੇਸ਼:** ਇੱਕ ਬਹੁ-ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨ ਦੀ ਪੜਚੋਲ ਕਰੋ, ਜਿਸ ਵਿੱਚ ਚਾਰ ਵਿਸ਼ੇਸ਼ ਏਜੰਟ ਸਥਾਨਕ ਮਾਡਲ ਦੀ ਵਰਤੋਂ ਕਰਕੇ Zava Retail DIY ਲਈ ਲੇਖਾਂ ਦਾ ਮਸੌਦਾ ਤਿਆਰ ਕਰਨ ਵਿੱਚ ਸਹਿਯੋਗ ਕਰਦੇ ਹਨ।

ਇਹ ਵਰਕਸ਼ਾਪ ਦੀ **ਕੈਪਸਟੋਨ ਲੈਬ** ਹੈ। ਇਹ ਉਹ ਸਭ ਕੁਝ ਇਕੱਠਾ ਕਰਦੀ ਹੈ ਜੋ ਤੁਸੀਂ ਸਿੱਖਿਆ ਹੈ - SDK ਇੰਟੀਗ੍ਰੇਸ਼ਨ (ਭਾਗ 3), ਸਥਾਨਕ ਡਾਟੇ ਤੋਂ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤੀ (ਭਾਗ 4), ਏਜੰਟ ਪਰਸੋਨਾ (ਭਾਗ 5), ਅਤੇ ਬਹੁ-ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ (ਭਾਗ 6) - ਇੱਕ ਪੂਰੀ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ, ਜੋ ਉਪਲਬਧ ਹੈ **Python**, **JavaScript**, ਅਤੇ **C#**.

---

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

| ਸੰਕਲਪ | Zava Writer ਵਿੱਚ ਥਾਂ |
|---------|----------------------------|
| ਮਾਡਲ ਦੀ ਤਿਆਰੀ | ਸਾਂਝੀ ਸੰਰਚਨਾ ਸਥਾਨਕ ਮਾਡਲ ਚੁਣਦੀ, ਡਾਊਨਲੋਡ ਕਰਦੀ ਅਤੇ ਲੋਡ ਕਰਦੀ ਹੈ |
| RAG-ਸ਼ੈਲੀ ਦੀ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤੀ | ਉਤਪਾਦ ਏਜੰਟ ਸਥਾਨਕ ਕੈਟਾਲਾਗ ਵਿੱਚ ਖੋਜ ਕਰਦਾ ਹੈ |
| ਏਜੰਟ ਵਿਸ਼ੇਸ਼ਤਾ | ਵੱਖਰੇ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟਾਂ ਵਾਲੇ 4 ਏਜੰਟ |
| ਸਟ੍ਰੀਮਿੰਗ ਆਉਟਪੁੱਟ | Writer ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਟੋਕਨ ਦਿੰਦਾ ਹੈ |
| ਸੰਰਚਿਤ ਹੈਂਡ-ਆਫ਼ | Researcher → JSON, Editor → JSON ਫ਼ੈਸਲਾ |
| ਫੀਡਬੈਕ ਲੂਪ | Editor ਵੱਧ ਤੋਂ ਵੱਧ ਦੋ ਸੋਧਾਂ ਦੀ ਬੇਨਤੀ ਕਰ ਸਕਦਾ ਹੈ |

---

## ਆਰਕੀਟੈਕਚਰ

Zava Creative Writer ਇੱਕ **ਮੁਲਾਂਕਣ-ਅਧਾਰਿਤ ਫੀਡਬੈਕ ਵਾਲੀ ਕ੍ਰਮਵਾਰ ਪਾਈਪਲਾਈਨ**. ਵਰਤਦਾ ਹੈ। ਤਿੰਨਾਂ ਭਾਸ਼ਾਵਾਂ ਦੇ ਲਾਗੂਕਰਨ ਇੱਕੋ ਆਰਕੀਟੈਕਚਰ ਦੀ ਪਾਲਣਾ ਕਰਦੇ ਹਨ:

![Zava Creative Writer ਆਰਕੀਟੈਕਚਰ](../../../translated_images/pa/part7-zava-architecture.6abd0d700b667bf6.webp)

### ਚਾਰ ਏਜੰਟ

| ਏਜੰਟ | ਇਨਪੁੱਟ | ਆਉਟਪੁੱਟ | ਉਦੇਸ਼ |
|-------|-------|--------|---------|
| **Researcher** | ਵਿਸ਼ਾ + ਵਿਕਲਪਿਕ ਫੀਡਬੈਕ | `{"web": [{url, name, description}, ...]}` | LLM ਰਾਹੀਂ ਪਿਛੋਕੜੀ ਖੋਜ ਇਕੱਠੀ ਕਰਦਾ ਹੈ |
| **Product Search** | ਉਤਪਾਦ ਸੰਦਰਭ ਸਤਰ | ਮੇਲ ਖਾਂਦੇ ਉਤਪਾਦਾਂ ਦੀ ਸੂਚੀ | LLM-ਤਿਆਰ ਕੀਤੀਆਂ ਪੁੱਛਗਿੱਛਾਂ + ਸਥਾਨਕ ਕੈਟਾਲਾਗ ਵਿੱਚ ਕੀਵਰਡ ਖੋਜ |
| **Writer** | ਖੋਜ + ਉਤਪਾਦ + ਅਸਾਈਨਮੈਂਟ + ਫੀਡਬੈਕ | ਸਟ੍ਰੀਮ ਕੀਤਾ ਲੇਖ-ਟੈਕਸਟ (ਇੱਥੇ ਵੰਡਿਆ ਗਿਆ `---`) | ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਰਸਾਲੇ-ਗੁਣਵੱਤਾ ਵਾਲਾ ਲੇਖ ਲਿਖਦਾ ਹੈ |
| **Editor** | ਲੇਖ + ਲੇਖਕ ਦਾ ਸਵੈ-ਫੀਡਬੈਕ | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | ਗੁਣਵੱਤਾ ਦੀ ਸਮੀਖਿਆ ਕਰਦਾ ਹੈ, ਅਤੇ ਲੋੜ ਪੈਣ 'ਤੇ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ |

### ਪਾਈਪਲਾਈਨ ਦਾ ਪ੍ਰਵਾਹ

1. **Researcher** ਵਿਸ਼ਾ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ ਅਤੇ ਸੰਰਚਿਤ ਖੋਜ ਨੋਟ ਤਿਆਰ ਕਰਦਾ ਹੈ (JSON)
2. **Product Search** LLM-ਤਿਆਰ ਕੀਤੇ ਖੋਜ ਸ਼ਬਦਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸਥਾਨਕ ਉਤਪਾਦ ਕੈਟਾਲਾਗ ਵਿੱਚ ਪੁੱਛਗਿੱਛ ਕਰਦਾ ਹੈ
3. **Writer** ਖੋਜ + ਉਤਪਾਦ + ਅਸਾਈਨਮੈਂਟ ਨੂੰ ਸਟ੍ਰੀਮਿੰਗ ਲੇਖ ਵਿੱਚ ਜੋੜਦਾ ਹੈ ਅਤੇ ਸਵੈ-ਫੀਡਬੈਕ ਜੋੜਦਾ ਹੈ, ਇੱਕ `---` ਵਿਭਾਜਕ ਤੋਂ ਬਾਅਦ
4. **Editor** ਲੇਖ ਦੀ ਸਮੀਖਿਆ ਕਰਦਾ ਹੈ ਅਤੇ JSON ਫ਼ੈਸਲਾ ਵਾਪਸ ਕਰਦਾ ਹੈ:
   - `"accept"` → ਪਾਈਪਲਾਈਨ ਪੂਰੀ ਹੁੰਦੀ ਹੈ
   - `"revise"` → ਫੀਡਬੈਕ Researcher ਅਤੇ Writer ਨੂੰ ਵਾਪਸ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ (ਵੱਧ ਤੋਂ ਵੱਧ 2 ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ਾਂ)

> **ਮਹੱਤਵਪੂਰਨ:** Researcher ਮਾਡਲ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਨੋਟ ਤਿਆਰ ਕਰਦਾ ਹੈ; ਇਹ ਵੈੱਬ 'ਤੇ ਖੋਜ ਜਾਂ ਸਰੋਤਾਂ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰਦਾ। ਲੇਖ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ ਸਾਰੇ ਤੱਥਾਂ ਅਤੇ ਹਵਾਲਿਆਂ ਦੀ ਜਾਂਚ ਕਰੋ। Editor ਦਾ ਫ਼ੈਸਲਾ ਵੀ ਮਾਡਲ ਦੁਆਰਾ ਤਿਆਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਗੁਣਵੱਤਾ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਦਿੰਦਾ।

ਜੇ Editor ਅਵੈਧ JSON ਜਾਂ ਅਣਪਛਾਤਾ ਫ਼ੈਸਲਾ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਤਾਂ ਪਾਈਪਲਾਈਨ ਲੇਖ ਨੂੰ ਸਵੀਕਾਰ ਕਰਨ ਦੀ ਬਜਾਏ ਗਲਤੀ ਦੱਸਦੀ ਹੈ।

---

## ਪੂਰਵ-ਲੋੜਾਂ

- ਪੂਰਾ ਕਰੋ [ਭਾਗ 6: ਬਹੁ-ਏਜੰਟ ਵਰਕਫ਼ਲੋ](part6-multi-agent-workflows.md)
- ਇੱਕ ਸਮਰਥਿਤ ਡਿਵਾਈਸ ਅਤੇ `phi-3.5-mini` ਮਾਡਲ ਲਈ ਕਾਫ਼ੀ ਡਿਸਕ ਥਾਂ, ਜਿਸ ਨੂੰ ਨਮੂਨੇ ਲੋੜ ਪੈਣ 'ਤੇ ਡਾਊਨਲੋਡ ਕਰਦੇ ਹਨ
- Python ਸੇਵਾ ਲਈ Python 3.11–3.14; JavaScript ਲਈ Node.js 22 ਜਾਂ ਨਵਾਂ; ਜਾਂ C ਲਈ .NET 10 SDK#

---

## ਅਭਿਆਸ

### ਅਭਿਆਸ 1 - Zava Creative Writer ਚਲਾਓ

ਆਪਣੀ ਭਾਸ਼ਾ ਚੁਣੋ ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਚਲਾਓ:

<details>
<summary><strong>🐍 Python - FastAPI ਵੈੱਬ ਸੇਵਾ</strong></summary>

Python ਵਰਜਨ ਇੱਕ ਸਥਾਨਕ **ਵੈੱਬ ਸੇਵਾ** ਵਜੋਂ ਚੱਲਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ REST API ਹੈ। ਇਹ ਵਰਕਸ਼ਾਪ ਦੀ ਉਦਾਹਰਨ ਹੈ, ਉਤਪਾਦਨ ਲਈ ਪੂਰੀ ਤਰ੍ਹਾਂ ਸੁਰੱਖਿਅਤ ਬੈਕਐਂਡ ਨਹੀਂ।

**ਸੈੱਟਅੱਪ (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**ਸੈੱਟਅੱਪ (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**ਚਲਾਓ:**
```bash
uvicorn main:app --reload
```

**ਕਿਸੇ ਹੋਰ ਟਰਮੀਨਲ ਤੋਂ ਇਸਦੀ ਜਾਂਚ ਕਰੋ (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**ਕਿਸੇ ਹੋਰ ਟਰਮੀਨਲ ਤੋਂ ਇਸਦੀ ਜਾਂਚ ਕਰੋ (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

ਐਂਡਪੋਇੰਟ `text/event-stream` ਦੀ ਘੋਸ਼ਣਾ ਕਰਦਾ ਹੈ, ਪਰ Server-Sent Events ਦੀ ਬਜਾਏ ਨਵੀਂ ਲਾਈਨ ਨਾਲ ਵੱਖ ਕੀਤਾ JSON ਭੇਜਦਾ ਹੈ। PowerShell ਜਵਾਬ ਨੂੰ ਬਫ਼ਰ ਕਰ ਸਕਦਾ ਹੈ। Editor ਦੀਆਂ ਸੋਧਾਂ ਅਤੇ ਅੰਤਿਮ ਮੁਲਾਂਕਣ ਰਿਕਾਰਡ ਹਰ ਇੱਕ ਆਪਣੀ JSON ਲਾਈਨ 'ਤੇ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ।

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript ਵਰਜਨ ਇੱਕ **CLI ਐਪਲੀਕੇਸ਼ਨ**, ਵਜੋਂ ਚੱਲਦਾ ਹੈ ਅਤੇ ਏਜੰਟ ਦੀ ਪ੍ਰਗਤੀ ਤੇ ਲੇਖ ਸਿੱਧੇ ਕੰਸੋਲ 'ਤੇ ਛਾਪਦਾ ਹੈ।

**ਸੈੱਟਅੱਪ:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**ਚਲਾਓ:**
```bash
node main.mjs
```

ਤੁਸੀਂ ਇਹ ਵੇਖੋਗੇ:
1. Foundry Local ਮਾਡਲ ਡਾਊਨਲੋਡ ਅਤੇ ਲੋਡ ਕਰਨ ਦੀ ਸਥਿਤੀ
2. ਹਰੇਕ ਏਜੰਟ ਸਥਿਤੀ ਸੁਨੇਹਿਆਂ ਨਾਲ ਕ੍ਰਮਵਾਰ ਚੱਲਦਾ ਹੈ
3. ਲੇਖ ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਕੰਸੋਲ 'ਤੇ ਸਟ੍ਰੀਮ ਹੁੰਦਾ ਹੈ
4. Editor ਦਾ ਸਵੀਕਾਰ ਕਰੋ/ਸੋਧੋ ਫ਼ੈਸਲਾ

</details>

<details>
<summary><strong>💜 C# - .NET ਕੰਸੋਲ ਐਪ</strong></summary>

C# ਵਰਜਨ ਇੱਕ **..NET ਕੰਸੋਲ ਐਪਲੀਕੇਸ਼ਨ** ਵਜੋਂ ਚੱਲਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਉਹੀ ਪਾਈਪਲਾਈਨ ਅਤੇ ਸਟ੍ਰੀਮਿੰਗ ਆਉਟਪੁੱਟ ਹੈ।

**ਸੈੱਟਅੱਪ:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**ਚਲਾਓ:**
```bash
dotnet run
```

JavaScript ਵਰਜਨ ਵਰਗਾ ਹੀ ਆਉਟਪੁੱਟ ਪੈਟਰਨ - ਏਜੰਟ ਸਥਿਤੀ ਸੁਨੇਹੇ, ਸਟ੍ਰੀਮ ਕੀਤਾ ਲੇਖ ਅਤੇ Editor ਦਾ ਫ਼ੈਸਲਾ।

</details>

---

### ਅਭਿਆਸ 2 - ਕੋਡ ਦੀ ਸੰਰਚਨਾ ਦਾ ਅਧਿਐਨ ਕਰੋ

ਹਰੇਕ ਭਾਸ਼ਾ ਦੇ ਲਾਗੂਕਰਨ ਵਿੱਚ ਇੱਕੋ ਜਿਹੇ ਤਰਕਸੰਗਤ ਹਿੱਸੇ ਹਨ। ਸੰਰਚਨਾਵਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ:

**Python** (`src/api/`):
| ਫ਼ਾਈਲ | ਉਦੇਸ਼ |
|------|---------|
| `foundry_config.py` | ਸਾਂਝਾ Foundry Local ਮੈਨੇਜਰ, ਮਾਡਲ ਅਤੇ ਕਲਾਇੰਟ |
| `orchestrator.py` | ਫੀਡਬੈਕ ਲੂਪ ਸਮੇਤ ਪਾਈਪਲਾਈਨ ਤਾਲਮੇਲ |
| `main.py` | FastAPI ਐਂਡਪੋਇੰਟ (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON ਆਉਟਪੁੱਟ ਨਾਲ LLM-ਅਧਾਰਿਤ ਖੋਜ |
| `agents/product/product.py` | LLM-ਤਿਆਰ ਕੀਤੀਆਂ ਪੁੱਛਗਿੱਛਾਂ + ਕੀਵਰਡ ਖੋਜ |
| `agents/writer/writer.py` | ਸਟ੍ਰੀਮਿੰਗ ਲੇਖ ਤਿਆਰ ਕਰਨਾ |
| `agents/editor/editor.py` | JSON-ਅਧਾਰਿਤ ਸਵੀਕਾਰ ਕਰੋ/ਸੋਧੋ ਫ਼ੈਸਲਾ |

**JavaScript** (`src/javascript/`):
| ਫ਼ਾਈਲ | ਉਦੇਸ਼ |
|------|---------|
| `foundryConfig.mjs` | ਸਾਂਝੀ Foundry Local ਸੰਰਚਨਾ ਅਤੇ ਡਾਊਨਲੋਡ ਸਥਿਤੀ |
| `main.mjs` | ਆਰਕੈਸਟ੍ਰੇਟਰ + CLI ਐਂਟਰੀ ਪੁਆਇੰਟ |
| `researcher.mjs` | LLM-ਅਧਾਰਿਤ ਖੋਜ ਏਜੰਟ |
| `product.mjs` | LLM ਪੁੱਛਗਿੱਛ ਬਣਾਉਣਾ + ਕੀਵਰਡ ਖੋਜ |
| `writer.mjs` | ਸਟ੍ਰੀਮਿੰਗ ਲੇਖ ਤਿਆਰ ਕਰਨਾ (async ਜਨਰੇਟਰ) |
| `editor.mjs` | JSON ਸਵੀਕਾਰ ਕਰੋ/ਸੋਧੋ ਫ਼ੈਸਲਾ |
| `products.mjs` | ਉਤਪਾਦ ਕੈਟਾਲਾਗ ਡਾਟਾ |

**C#** (`src/csharp/`):
| ਫ਼ਾਈਲ | ਉਦੇਸ਼ |
|------|---------|
| `Program.cs` | ਪੂਰੀ ਪਾਈਪਲਾਈਨ: ਮਾਡਲ ਲੋਡ ਕਰਨਾ, ਏਜੰਟ, ਆਰਕੈਸਟ੍ਰੇਟਰ, ਫੀਡਬੈਕ ਲੂਪ |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI ਪੈਕੇਜਾਂ ਵਾਲਾ .NET 10 ਪ੍ਰੋਜੈਕਟ |

> **ਡਿਜ਼ਾਈਨ ਨੋਟ:** Python ਹਰੇਕ ਏਜੰਟ ਨੂੰ ਆਪਣੀ ਵੱਖਰੀ/ਡਾਇਰੈਕਟਰੀ (ਵਿੱਚ ਰੱਖਦਾ ਹੈ; ਵੱਡੀਆਂ ਟੀਮਾਂ ਲਈ ਵਧੀਆ). JavaScript ਹਰੇਕ ਏਜੰਟ ਲਈ ਇੱਕ ਮੋਡੀਊਲ ਵਰਤਦਾ ਹੈ (ਦਰਮਿਆਨੇ ਪ੍ਰੋਜੈਕਟਾਂ ਲਈ ਵਧੀਆ). C# ਸਭ ਕੁਝ ਸਥਾਨਕ ਫੰਕਸ਼ਨਾਂ ਨਾਲ ਇੱਕੋ ਫ਼ਾਈਲ ਵਿੱਚ ਰੱਖਦਾ ਹੈ (ਸਵੈ-ਨਿਰਭਰ ਉਦਾਹਰਨਾਂ ਲਈ ਵਧੀਆ). ਉਤਪਾਦਨ ਵਿੱਚ, ਉਹ ਪੈਟਰਨ ਚੁਣੋ ਜੋ ਤੁਹਾਡੀ ਟੀਮ ਦੇ ਰਿਵਾਜਾਂ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੋਵੇ।

---

### ਅਭਿਆਸ 3 - ਸਾਂਝੀ ਸੰਰਚਨਾ ਦੀ ਜਾਂਚ ਕਰੋ

ਪਾਈਪਲਾਈਨ ਦਾ ਹਰੇਕ ਏਜੰਟ ਇੱਕੋ Foundry Local ਮਾਡਲ ਕਲਾਇੰਟ ਸਾਂਝਾ ਕਰਦਾ ਹੈ। ਵੇਖੋ ਕਿ ਹਰੇਕ ਭਾਸ਼ਾ ਵਿੱਚ ਇਹ ਕਿਵੇਂ ਸੈੱਟ ਅੱਪ ਕੀਤਾ ਜਾਂਦਾ ਹੈ:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

ਇਹ ਅੰਸ਼ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ ਉਪਨਾਮ ਲੋਡ ਕੀਤੇ ਮਾਡਲ ਅਤੇ ਸਥਾਨਕ HTTP ਕਲਾਇੰਟ ਵਿੱਚ ਕਿਵੇਂ ਬਦਲਦਾ ਹੈ। ਸਾਰੇ ਏਜੰਟ `client` ਅਤੇ `model_id`ਨੂੰ ਇੰਪੋਰਟ ਕਰਦੇ ਹਨ; ਪੂਰੀ ਫ਼ਾਈਲ ਸੈੱਟਅੱਪ ਅਸਫਲ ਹੋਣ ਦੀ ਸਥਿਤੀ ਵੀ ਸੰਭਾਲਦੀ ਹੈ ਅਤੇ ਬੰਦ ਹੋਣ ਵੇਲੇ ਕਲਾਇੰਟ, ਸੇਵਾ, ਮਾਡਲ ਅਤੇ ਮੈਨੇਜਰ ਨੂੰ ਬੰਦ ਕਰਦੀ ਹੈ।

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

ਇਹ ਅੰਸ਼ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਅਤੇ ਕਲਾਇੰਟ ਬਣਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਮਾਡਲ ਤਿਆਰ ਕਰਦਾ ਹੈ। ਸਾਰੇ ਏਜੰਟ ਇੰਪੋਰਟ ਕਰਦੇ ਹਨ `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs ਦਾ ਸ਼ੁਰੂਆਤੀ ਹਿੱਸਾ</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

ਏਜੰਟ ਫੰਕਸ਼ਨ ਸਾਂਝੇ `chatClient` ਨੂੰ ਉਸੇ ਫ਼ਾਈਲ ਵਿੱਚ ਵਰਤਦੇ ਹਨ। ਪੂਰਾ ਨਮੂਨਾ ਐਗਜ਼ੀਕਿਊਸ਼ਨ ਪ੍ਰੋਵਾਈਡਰਾਂ ਦੀ ਵੀ ਖੋਜ ਕਰਦਾ ਹੈ, ਜੋ ਰਨਟਾਈਮ ਹਿੱਸੇ ਹਨ ਅਤੇ ਹਾਰਡਵੇਅਰ ਐਕਸਲਰੇਸ਼ਨ ਯੋਗ ਕਰ ਸਕਦੇ ਹਨ।

</details>

> **ਮੁੱਖ ਪੈਟਰਨ:** ਇੱਕ ਮਾਡਲ ਚੁਣੋ, ਲੋੜ ਹੋਣ 'ਤੇ ਇਸਨੂੰ ਡਾਊਨਲੋਡ ਕਰੋ, ਅਤੇ ਬੇਨਤੀਆਂ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਇਸਨੂੰ ਲੋਡ ਕਰੋ। Python ਨਮੂਨਾ ਲੋਡ ਕਰਨ ਤੋਂ ਬਾਅਦ ਆਪਣੀ ਵੈੱਬ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ; JavaScript ਅਤੇ C# ਨਮੂਨੇ ਆਪਣੀਆਂ ਸੇਵਾਵਾਂ ਪਹਿਲਾਂ ਸ਼ੁਰੂ ਕਰਦੇ ਹਨ। ਹਰੇਕ ਗਤੀਸ਼ੀਲ ਤੌਰ 'ਤੇ ਨਿਰਧਾਰਤ ਸੇਵਾ URL ਵਰਤਦਾ ਹੈ।

---

### ਅਭਿਆਸ 4 - ਫੀਡਬੈਕ ਲੂਪ ਸਮਝੋ

ਫੀਡਬੈਕ ਲੂਪ ਹੀ ਇਸ ਪਾਈਪਲਾਈਨ ਨੂੰ "ਸਮਾਰਟ" ਬਣਾਉਂਦਾ ਹੈ - Editor ਕੰਮ ਨੂੰ ਸੋਧ ਲਈ ਵਾਪਸ ਭੇਜ ਸਕਦਾ ਹੈ। ਤਰਕ ਦੀ ਜਾਂਚ ਕਰੋ:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**ਵਿਚਾਰਨ ਲਈ ਸਵਾਲ:**
- ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ਾਂ ਦੀ ਸੀਮਾ 2 ਕਿਉਂ ਹੈ? ਜੇ ਤੁਸੀਂ ਇਸਨੂੰ ਵਧਾ ਦਿਓ ਤਾਂ ਕੀ ਹੋਵੇਗਾ?
- Researcher ਨੂੰ ਕਿਉਂ `researchFeedback` ਮਿਲਦਾ ਹੈ, ਪਰ Writer ਨੂੰ `editorFeedback`?
- ਕੀ ਹੋਵੇਗਾ ਜੇ Editor ਹਮੇਸ਼ਾ "ਸੋਧੋ" ਕਹੇ?

---

### ਅਭਿਆਸ 5 - ਇੱਕ ਏਜੰਟ ਵਿੱਚ ਬਦਲਾਅ ਕਰੋ

ਇੱਕ ਏਜੰਟ ਦਾ ਵਿਹਾਰ ਬਦਲ ਕੇ ਵੇਖੋ ਕਿ ਇਸ ਨਾਲ ਪਾਈਪਲਾਈਨ 'ਤੇ ਕੀ ਅਸਰ ਪੈਂਦਾ ਹੈ:

| ਬਦਲਾਅ | ਕੀ ਬਦਲਣਾ ਹੈ |
|-------------|----------------|
| **ਹੋਰ ਸਖ਼ਤ Editor** | Editor ਦਾ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਬਦਲੋ ਤਾਂ ਜੋ ਇਹ ਹਮੇਸ਼ਾ ਘੱਟੋ-ਘੱਟ ਇੱਕ ਸੋਧ ਦੀ ਬੇਨਤੀ ਕਰੇ |
| **ਲੰਮੇ ਲੇਖ** | Writer ਦਾ ਪ੍ਰੌਂਪਟ "800-1000 ਸ਼ਬਦ" ਤੋਂ ਬਦਲ ਕੇ "1500-2000 ਸ਼ਬਦ" ਕਰੋ |
| **ਵੱਖਰੇ ਉਤਪਾਦ** | ਉਤਪਾਦ ਕੈਟਾਲਾਗ ਵਿੱਚ ਉਤਪਾਦ ਜੋੜੋ ਜਾਂ ਬਦਲੋ |
| **ਨਵਾਂ ਖੋਜ ਵਿਸ਼ਾ** | ਡਿਫ਼ਾਲਟ `researchContext` ਨੂੰ ਕਿਸੇ ਹੋਰ ਵਿਸ਼ੇ ਵਿੱਚ ਬਦਲੋ |
| **ਸਿਰਫ਼ JSON ਵਾਲਾ Researcher** | Researcher ਨੂੰ 3-5 ਦੀ ਬਜਾਏ 10 ਆਈਟਮਾਂ ਵਾਪਸ ਕਰਨ ਲਈ ਕਹੋ |

> **ਸੁਝਾਅ:** ਕਿਉਂਕਿ ਤਿੰਨਾਂ ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਇੱਕੋ ਆਰਕੀਟੈਕਚਰ ਲਾਗੂ ਕੀਤਾ ਗਿਆ ਹੈ, ਤੁਸੀਂ ਆਪਣੀ ਸੁਵਿਧਾ ਵਾਲੀ ਕਿਸੇ ਵੀ ਭਾਸ਼ਾ ਵਿੱਚ ਇੱਕੋ ਬਦਲਾਅ ਕਰ ਸਕਦੇ ਹੋ।

---

### ਅਭਿਆਸ 6 - ਪੰਜਵਾਂ ਏਜੰਟ ਜੋੜੋ

ਇੱਕ ਨਵੇਂ ਏਜੰਟ ਨਾਲ ਪਾਈਪਲਾਈਨ ਦਾ ਵਿਸਥਾਰ ਕਰੋ। ਕੁਝ ਵਿਚਾਰ:

| ਏਜੰਟ | ਪਾਈਪਲਾਈਨ ਵਿੱਚ ਥਾਂ | ਉਦੇਸ਼ |
|-------|-------------------|---------|
| **Fact-Checker** | Writer ਤੋਂ ਬਾਅਦ, Editor ਤੋਂ ਪਹਿਲਾਂ | ਖੋਜ ਡਾਟੇ ਨਾਲ ਦਾਅਵਿਆਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨਾ |
| **SEO Optimiser** | Editor ਦੇ ਸਵੀਕਾਰ ਕਰਨ ਤੋਂ ਬਾਅਦ | ਮੈਟਾ ਵੇਰਵਾ, ਕੀਵਰਡ ਅਤੇ ਸਲੱਗ ਜੋੜਨਾ |
| **Illustrator** | Editor ਦੇ ਸਵੀਕਾਰ ਕਰਨ ਤੋਂ ਬਾਅਦ | ਲੇਖ ਲਈ ਚਿੱਤਰ ਪ੍ਰੌਂਪਟ ਤਿਆਰ ਕਰਨਾ |
| **Translator** | Editor ਦੇ ਸਵੀਕਾਰ ਕਰਨ ਤੋਂ ਬਾਅਦ | ਲੇਖ ਦਾ ਕਿਸੇ ਹੋਰ ਭਾਸ਼ਾ ਵਿੱਚ ਅਨੁਵਾਦ ਕਰਨਾ |

**ਕਦਮ:**
1. ਏਜੰਟ ਦਾ ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ ਲਿਖੋ
2. ਏਜੰਟ ਫੰਕਸ਼ਨ ਬਣਾਓ (ਆਪਣੀ ਭਾਸ਼ਾ ਵਿੱਚ ਮੌਜੂਦਾ ਪੈਟਰਨ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੋਇਆ)
3. ਆਰਕੈਸਟ੍ਰੇਟਰ ਵਿੱਚ ਇਸਨੂੰ ਢੁੱਕਵੀਂ ਥਾਂ 'ਤੇ ਜੋੜੋ
4. ਆਉਟਪੁੱਟ/ਲੌਗਿੰਗ ਨੂੰ ਅਪਡੇਟ ਕਰੋ ਤਾਂ ਜੋ ਨਵੇਂ ਏਜੰਟ ਦਾ ਯੋਗਦਾਨ ਦਿਖਾਈ ਦੇਵੇ

---

## Foundry Local ਅਤੇ ਏਜੰਟ ਇਕੱਠੇ ਕਿਵੇਂ ਕੰਮ ਕਰਦੇ ਹਨ

ਇਹ ਐਪਲੀਕੇਸ਼ਨ ਵਿਸ਼ੇਸ਼ ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਆਮ ਚੈਟ ਕਾਲਾਂ ਅਤੇ ਕੇਂਦ੍ਰਿਤ ਪ੍ਰੌਂਪਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ। ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲਿਖਿਆ ਗਿਆ ਹੈ, ਕਿਸੇ ਏਜੰਟ ਫ੍ਰੇਮਵਰਕ ਵੱਲੋਂ ਨਹੀਂ ਦਿੱਤਾ ਜਾਂਦਾ:

| ਪਰਤ | ਹਿੱਸਾ | ਭੂਮਿਕਾ |
|-------|-----------|------|
| **ਰਨਟਾਈਮ** | Foundry Local | ਮਾਡਲ ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਡਾਊਨਲੋਡ, ਪ੍ਰਬੰਧਿਤ ਅਤੇ ਸਰਵ ਕਰਦਾ ਹੈ |
| **ਕਲਾਇੰਟ** | OpenAI SDK | ਸਥਾਨਕ ਐਂਡਪੋਇੰਟ ਨੂੰ ਚੈਟ ਕੰਪਲੀਸ਼ਨ ਭੇਜਦਾ ਹੈ |
| **ਏਜੰਟ** | ਸਿਸਟਮ ਪ੍ਰੌਂਪਟ + ਚੈਟ ਕਾਲ | ਕੇਂਦ੍ਰਿਤ ਹਦਾਇਤਾਂ ਰਾਹੀਂ ਵਿਸ਼ੇਸ਼ ਵਿਹਾਰ |
| **ਆਰਕੈਸਟ੍ਰੇਟਰ** | ਪਾਈਪਲਾਈਨ ਕੋਆਰਡੀਨੇਟਰ | ਡਾਟਾ ਪ੍ਰਵਾਹ, ਕ੍ਰਮ ਅਤੇ ਫੀਡਬੈਕ ਲੂਪਾਂ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਦਾ ਹੈ |

ਮੁੱਖ ਗੱਲ: ਇਹੋ ਜਿਹੇ ਵਿਆਪਕ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਵਿਚਾਰ ਸਥਾਨਕ ਐਂਡਪੋਇੰਟ ਨਾਲ ਵੀ ਵਰਤੇ ਜਾ ਸਕਦੇ ਹਨ। ਮਾਡਲ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ, ਆਉਟਪੁੱਟ ਗੁਣਵੱਤਾ ਅਤੇ ਸਮਰਥਿਤ API, ਕਲਾਉਡ ਸੇਵਾ ਨਾਲੋਂ ਵੱਖਰੇ ਹੋ ਸਕਦੇ ਹਨ। ਵੱਖਰੇ ਫ੍ਰੇਮਵਰਕ-ਅਧਾਰਿਤ ਤਰੀਕੇ ਲਈ ਵੇਖੋ [Microsoft Agent Framework ਨਾਲ Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

| ਸੰਕਲਪ | ਤੁਸੀਂ ਕੀ ਸਿੱਖਿਆ |
|---------|-----------------|
| ਐਪਲੀਕੇਸ਼ਨ ਆਰਕੀਟੈਕਚਰ | ਸਾਂਝੀ ਸੰਰਚਨਾ ਅਤੇ ਵੱਖਰੇ ਏਜੰਟਾਂ ਵਾਲੀ ਬਹੁ-ਏਜੰਟ ਉਦਾਹਰਨ ਕਿਵੇਂ ਬਣਾਈ ਜਾਵੇ |
| ਮਾਡਲ ਦੀ ਤਿਆਰੀ | ਮਾਡਲ ਕਿਵੇਂ ਚੁਣਨਾ, ਕੈਸ਼ ਕਰਨਾ, ਲੋਡ ਕਰਨਾ ਅਤੇ ਇਸ ਨਾਲ ਕਨੈਕਟ ਕਰਨਾ ਹੈ |
| ਏਜੰਟ ਵਿਸ਼ੇਸ਼ਤਾ | 4 ਵਿੱਚੋਂ ਹਰੇਕ ਏਜੰਟ ਕੋਲ ਕੇਂਦ੍ਰਿਤ ਹਦਾਇਤਾਂ ਅਤੇ ਖਾਸ ਆਉਟਪੁੱਟ ਫਾਰਮੈਟ ਹੈ |
| ਸਟ੍ਰੀਮਿੰਗ ਜਨਰੇਸ਼ਨ | Writer ਰੀਅਲ-ਟਾਈਮ ਵਿੱਚ ਟੋਕਨ ਦਿੰਦਾ ਹੈ, ਜਿਸ ਨਾਲ ਜਵਾਬਦੇਹ UI ਸੰਭਵ ਹੁੰਦੇ ਹਨ |
| ਫੀਡਬੈਕ ਲੂਪ | Editor-ਅਧਾਰਿਤ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਸੋਧਾਂ ਦੀ ਬੇਨਤੀ ਕਰ ਸਕਦੀ ਹੈ, ਪਰ ਆਉਟਪੁੱਟ ਦੀ ਸਮੀਖਿਆ ਫਿਰ ਵੀ ਲੋੜੀਂਦੀ ਹੈ |
| ਕਈ ਭਾਸ਼ਾਵਾਂ ਦੇ ਪੈਟਰਨ | ਇੱਕੋ ਆਰਕੀਟੈਕਚਰ Python, JavaScript ਅਤੇ C ਵਿੱਚ ਕੰਮ ਕਰਦਾ ਹੈ# |
| ਸਥਾਨਕ API | Foundry Local ਸਥਾਨਕ ਇਨਫ਼ਰੈਂਸ ਲਈ OpenAI-ਅਨੁਕੂਲ ਐਂਡਪੋਇੰਟ ਦਿੰਦਾ ਹੈ |

---

## ਅਗਲਾ ਕਦਮ

ਅੱਗੇ ਜਾਰੀ ਰੱਖੋ [ਭਾਗ 8: ਮੁਲਾਂਕਣ-ਅਗਵਾਈ ਵਾਲਾ ਵਿਕਾਸ](part8-evaluation-led-development.md) ਆਪਣੇ ਏਜੰਟਾਂ ਲਈ ਇੱਕ ਵਿਵਸਥਿਤ ਮੁਲਾਂਕਣ ਫ੍ਰੇਮਵਰਕ ਬਣਾਉਣ ਵਾਸਤੇ, ਜਿਸ ਵਿੱਚ ਗੋਲਡਨ ਡਾਟਾਸੈੱਟ, ਨਿਯਮ-ਅਧਾਰਿਤ ਜਾਂਚਾਂ ਅਤੇ LLM-ਨਿਰਣੇਕ ਸਕੋਰਿੰਗ ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->