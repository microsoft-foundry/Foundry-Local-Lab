![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ਭਾਗ 12: Zava Creative Writer ਲਈ ਵੈੱਬ UI ਬਣਾਉਣਾ

> **ਟੀਚਾ:** Zava Creative Writer ਵਿੱਚ ਬ੍ਰਾਊਜ਼ਰ-ਆਧਾਰਿਤ ਫਰੰਟ ਐਂਡ ਜੋੜੋ, ਤਾਂ ਜੋ ਤੁਸੀਂ ਲਾਈਵ ਏਜੰਟ ਸਥਿਤੀ ਬੈਜਾਂ ਅਤੇ ਸਟ੍ਰੀਮ ਹੁੰਦੇ ਲੇਖ ਦੇ ਟੈਕਸਟ ਸਮੇਤ ਬਹੁ-ਏਜੰਟ ਪਾਈਪਲਾਈਨ ਨੂੰ ਰੀਅਲ ਟਾਈਮ ਵਿੱਚ ਚੱਲਦਾ ਦੇਖ ਸਕੋ। ਇਹ ਸਭ ਇੱਕੋ ਸਥਾਨਕ ਵੈੱਬ ਸਰਵਰ ਤੋਂ ਉਪਲਬਧ ਹੋਵੇਗਾ।

ਵਿੱਚ [ਭਾਗ 7](part7-zava-creative-writer.md) ਤੁਸੀਂ Zava Creative Writer ਨੂੰ ਇੱਕ **CLI ਐਪਲੀਕੇਸ਼ਨ** (JavaScript, C#) ਅਤੇ ਇੱਕ **ਹੈੱਡਲੈੱਸ API** (Python)ਸਾਂਝਾ **ਸਾਦਾ HTML/CSS/JavaScript** ਫਰੰਟ ਐਂਡ ਹਰ ਬੈਕਐਂਡ ਨਾਲ ਜੋੜੋਗੇ, ਤਾਂ ਜੋ ਵਰਤੋਂਕਾਰ ਟਰਮੀਨਲ ਦੀ ਬਜਾਏ ਬ੍ਰਾਊਜ਼ਰ ਰਾਹੀਂ ਪਾਈਪਲਾਈਨ ਨਾਲ ਇੰਟਰੈਕਟ ਕਰ ਸਕਣ।

---

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

| ਉਦੇਸ਼ | ਵੇਰਵਾ |
|-----------|-------------|
| ਬੈਕਐਂਡ ਤੋਂ ਸਥਿਰ ਫ਼ਾਈਲਾਂ ਉਪਲਬਧ ਕਰਾਉਣਾ | ਆਪਣੇ API ਰੂਟ ਦੇ ਨਾਲ HTML/CSS/JS ਡਾਇਰੈਕਟਰੀ ਮਾਊਂਟ ਕਰੋ |
| ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਸਟ੍ਰੀਮਿੰਗ NDJSON ਵਰਤੋ | Fetch API ਨੂੰ `ReadableStream` ਨਵੀਂ ਲਾਈਨ ਨਾਲ ਵੱਖ ਕੀਤੇ JSON ਨੂੰ ਪੜ੍ਹਨ ਲਈ ਵਰਤੋ |
| ਸਟ੍ਰੀਮਿੰਗ ਸੁਨੇਹੇ | ਬੈਕਐਂਡ ਦੇ ਪ੍ਰਗਤੀ ਸੁਨੇਹਿਆਂ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਜਾਣੇ-ਪਛਾਣੇ ਅੰਤਰਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ |
| ਕ੍ਰਮਵਾਰ UI ਅੱਪਡੇਟ | ਏਜੰਟ ਸਥਿਤੀ ਬੈਜ ਅੱਪਡੇਟ ਕਰੋ ਅਤੇ ਲੇਖ ਦਾ ਟੈਕਸਟ ਟੋਕਨ-ਦਰ-ਟੋਕਨ ਸਟ੍ਰੀਮ ਕਰੋ |
| CLI ਐਪ ਵਿੱਚ HTTP ਪਰਤ ਜੋੜੋ | ਮੌਜੂਦਾ orchestrator ਲਾਜਿਕ ਨੂੰ Express-ਸ਼ੈਲੀ ਦੇ ਸਰਵਰ ਵਿੱਚ ਲਪੇਟੋ (JS) ਜਾਂ ASP.NET Core minimal API (C#) |

---

## ਆਰਕੀਟੈਕਚਰ

UI ਸਥਿਰ ਫ਼ਾਈਲਾਂ ਦਾ ਇੱਕੋ ਸੈੱਟ ਹੈ (`index.html`, `style.css`, `app.js`) ਜੋ ਤਿੰਨਾਂ ਬੈਕਐਂਡਾਂ ਵੱਲੋਂ ਸਾਂਝਾ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਹਰ ਬੈਕਐਂਡ ਇੱਕੋ ਜਿਹੇ ਦੋ ਰੂਟ ਦਿੰਦਾ ਹੈ:

![Zava UI ਆਰਕੀਟੈਕਚਰ — ਤਿੰਨ ਬੈਕਐਂਡਾਂ ਨਾਲ ਸਾਂਝਾ ਫਰੰਟ ਐਂਡ](../../../images/part12-architecture.svg)

| ਰੂਟ | ਵਿਧੀ | ਮਕਸਦ |
|-------|--------|---------|
| `/` | GET | ਸਥਿਰ UI ਦਿਖਾਉਂਦਾ ਹੈ |
| `/api/article` | POST | ਬਹੁ-ਏਜੰਟ ਪਾਈਪਲਾਈਨ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਪ੍ਰਗਤੀ ਸੁਨੇਹੇ ਸਟ੍ਰੀਮ ਕਰਦਾ ਹੈ |

ਫਰੰਟ ਐਂਡ JSON ਬਾਡੀ ਭੇਜਦਾ ਹੈ ਅਤੇ ਜਵਾਬ ਨੂੰ ਨਵੀਂ ਲਾਈਨ ਨਾਲ ਵੱਖ ਕੀਤੇ JSON ਵਜੋਂ ਪੜ੍ਹਦਾ ਹੈ (NDJSON)ਖੇਤਰ ਵਾਲੀਆਂ `type` ਸਹੀ ਪੈਨਲ ਅੱਪਡੇਟ ਕਰਨ ਲਈ ਵਰਤਦਾ ਹੈ ਅਤੇ ਹੋਰ JSON ਲਾਈਨਾਂ ਨੂੰ ਅਣਡਿੱਠਾ ਕਰਦਾ ਹੈ:

ਬੇਨਤੀ ਦੀ ਬਾਡੀ ਵਿੱਚ `research`, `products`ਅਤੇ `assignment` ਸਟ੍ਰਿੰਗ ਖੇਤਰ ਹੁੰਦੇ ਹਨ। ਭਾਵੇਂ ਬੈਕਐਂਡ ਜਵਾਬ ਦਾ ਮੀਡੀਆ ਕਿਸਮ `text/event-stream`ਰੱਖਦੇ ਹਨ, ਉਹ Server-Sent Events ਫ੍ਰੇਮਿੰਗ ਨਹੀਂ ਵਰਤਦੇ (`data:` ਲਾਈਨਾਂ ਅਤੇ ਖਾਲੀ-ਲਾਈਨ ਵੱਖਰੇ ਕਰਨ ਵਾਲੇ).

Python ਬੈਕਐਂਡ ਹਰ ਪ੍ਰਗਤੀ ਸੁਨੇਹੇ ਅਤੇ ਅੰਤਿਮ ਮੁਲਾਂਕਣ ਐਰੇ ਨੂੰ ਆਪਣੀ ਵੱਖਰੀ JSON ਲਾਈਨ ਉੱਤੇ ਭੇਜਦਾ ਹੈ। ਇਹ ਤਸਦੀਕ ਨਹੀਂ ਕੀਤੀ ਗਈ ਕਿ ਤਿੰਨੇ ਬੈਕਐਂਡ ਇੱਕੋ ਜਿਹਾ ਵਰਤਾਅ ਕਰਦੇ ਹਨ।

| ਸੁਨੇਹੇ ਦੀ ਕਿਸਮ | ਅਰਥ |
|-------------|---------|
| `message` | ਸਥਿਤੀ ਅੱਪਡੇਟ (ਜਿਵੇਂ, "ਖੋਜਕਰਤਾ ਏਜੰਟ ਦਾ ਕੰਮ ਸ਼ੁਰੂ ਹੋ ਰਿਹਾ ਹੈ...") |
| `researcher` | ਖੋਜ ਨਤੀਜੇ ਤਿਆਰ ਹਨ |
| `marketing` | ਉਤਪਾਦ ਖੋਜ ਨਤੀਜੇ ਤਿਆਰ ਹਨ |
| `writer` | ਲੇਖਕ ਨੇ ਕੰਮ ਸ਼ੁਰੂ ਕੀਤਾ ਜਾਂ ਪੂਰਾ ਕੀਤਾ (ਵਿੱਚ `{ start: true }` ਜਾਂ `{ complete: true }`) |
| `partial` | ਲੇਖਕ ਵੱਲੋਂ ਸਟ੍ਰੀਮ ਕੀਤਾ ਇੱਕ ਟੋਕਨ (ਵਿੱਚ `{ text: "..." }`) |
| `editor` | ਸੰਪਾਦਕ ਦਾ ਫ਼ੈਸਲਾ ਤਿਆਰ ਹੈ |
| `error` | ਕੁਝ ਗੜਬੜ ਹੋ ਗਈ |

![ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਸੁਨੇਹੇ ਦੀ ਕਿਸਮ ਅਨੁਸਾਰ ਰੂਟਿੰਗ](../../../images/part12-message-types.svg)

![ਸਟ੍ਰੀਮਿੰਗ ਕ੍ਰਮ — ਬ੍ਰਾਊਜ਼ਰ ਅਤੇ ਬੈਕਐਂਡ ਵਿਚਕਾਰ ਸੰਚਾਰ](../../../images/part12-streaming-sequence.svg)

---

## ਮੁੱਢਲੀਆਂ ਲੋੜਾਂ

- ਪੂਰਾ ਕਰੋ [ਭਾਗ 7: Zava Creative Writer](part7-zava-creative-writer.md)
- ਸਮਰਥਿਤ Foundry Local ਪਲੇਟਫਾਰਮ: Windows 11, ਸੰਸਕਰਣ 24H2 (ਬਿਲਡ 26100) ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ, ਜਾਂ macOS/Linux ਕਿਸੇ ਸਮਰਥਿਤ ਆਰਕੀਟੈਕਚਰ ਉੱਤੇ। ਪਲੇਟਫਾਰਮ ਦੇ ਵੇਰਵਿਆਂ ਲਈ [Foundry Local SDK ਹਵਾਲਾ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ਵੇਖੋ।
- ਉਸ ਬੈਕਐਂਡ ਲਈ ਰਨਟਾਈਮ ਜਿਸਨੂੰ ਤੁਸੀਂ ਚਲਾਉਣ ਦੀ ਯੋਜਨਾ ਬਣਾ ਰਹੇ ਹੋ: **Python 3.11–3.14**, **Node.js 22 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ**, ਜਾਂ **.NET 10 SDK**.
- ਇੰਟਰਨੈੱਟ ਪਹੁੰਚ ਅਤੇ ਪਹਿਲੀ ਵਾਰ ਚਲਾਉਣ ਲਈ ਕਾਫ਼ੀ ਡਿਸਕ ਥਾਂ। ਹਰ ਬੈਕਐਂਡ SDK ਦੀ ਵਰਤੋਂ ਕਰਕੇ `phi-3.5-mini` ਡਾਊਨਲੋਡ ਕਰਦਾ ਹੈ, ਜੇ ਇਹ ਪਹਿਲਾਂ ਹੀ ਕੈਸ਼ ਨਾ ਹੋਵੇ; Foundry Local CLI ਇੰਸਟਾਲ ਕਰਨਾ ਜਾਂ ਮਾਡਲ ਪਹਿਲਾਂ ਡਾਊਨਲੋਡ ਕਰਨਾ ਲਾਜ਼ਮੀ ਨਹੀਂ।
- ਇੱਕ ਆਧੁਨਿਕ ਵੈੱਬ ਬ੍ਰਾਊਜ਼ਰ (Chrome, Edge, Firefox, ਜਾਂ Safari)

---

## ਸਾਂਝਾ UI

ਕਿਸੇ ਵੀ ਬੈਕਐਂਡ ਕੋਡ ਨੂੰ ਛੂਹਣ ਤੋਂ ਪਹਿਲਾਂ, ਕੁਝ ਸਮਾਂ ਲੈ ਕੇ ਉਸ ਫਰੰਟ ਐਂਡ ਨੂੰ ਵੇਖੋ ਜੋ ਤਿੰਨੇ ਭਾਸ਼ਾਈ ਟ੍ਰੈਕ ਵਰਤਣਗੇ। ਫ਼ਾਈਲਾਂ ਇੱਥੇ ਮੌਜੂਦ ਹਨ `zava-creative-writer-local/ui/`:

| ਫ਼ਾਈਲ | ਮਕਸਦ |
|------|---------|
| `index.html` | ਪੇਜ ਲੇਆਉਟ: ਇਨਪੁੱਟ ਫਾਰਮ, ਏਜੰਟ ਸਥਿਤੀ ਬੈਜ, ਲੇਖ ਆਉਟਪੁੱਟ ਖੇਤਰ, ਅਤੇ ਖੁੱਲ੍ਹਣ-ਬੰਦ ਹੋਣ ਵਾਲੇ ਵੇਰਵਾ ਪੈਨਲ |
| `style.css` | ਸਥਿਤੀ-ਬੈਜ ਦੇ ਰੰਗਾਂ ਵਾਲੀਆਂ ਅਵਸਥਾਵਾਂ ਸਮੇਤ ਘੱਟੋ-ਘੱਟ ਸਟਾਈਲਿੰਗ (ਉਡੀਕ ਵਿੱਚ, ਚੱਲ ਰਿਹਾ, ਪੂਰਾ, ਗੜਬੜ) |
| `app.js` | Fetch ਕਾਲ, `ReadableStream` ਲਾਈਨ ਰੀਡਰ, ਅਤੇ DOM ਅੱਪਡੇਟ ਲਾਜਿਕ |

> **ਸੁਝਾਅ:** ਖੋਲ੍ਹੋ `index.html` ਲੇਆਉਟ ਦੀ ਝਲਕ ਦੇਖਣ ਲਈ ਸਿੱਧਾ ਆਪਣੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ। ਹਾਲੇ ਕੁਝ ਵੀ ਕੰਮ ਨਹੀਂ ਕਰੇਗਾ ਕਿਉਂਕਿ ਕੋਈ ਬੈਕਐਂਡ ਨਹੀਂ ਹੈ, ਪਰ ਤੁਸੀਂ ਇਸਦੀ ਬਣਤਰ ਦੇਖ ਸਕਦੇ ਹੋ।

### ਸਟ੍ਰੀਮ ਰੀਡਰ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ

ਹੇਠਾਂ ਦਿੱਤਾ ਅੰਸ਼ `app.js` ਜਵਾਬ ਦੀ ਬਾਡੀ ਨੂੰ ਹਿੱਸਾ-ਦਰ-ਹਿੱਸਾ ਪੜ੍ਹਦਾ ਹੈ ਅਤੇ ਨਵੀਂ ਲਾਈਨ ਦੀਆਂ ਹੱਦਾਂ ਉੱਤੇ ਵੰਡਦਾ ਹੈ:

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

ਪਾਰਸ ਕੀਤਾ ਹਰ ਸੁਨੇਹਾ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ `handleMessage()`ਵੱਲ, ਜੋ ਇਸਦੇ ਆਧਾਰ ਉੱਤੇ ਸੰਬੰਧਿਤ DOM ਐਲੀਮੈਂਟ ਅੱਪਡੇਟ ਕਰਦਾ ਹੈ `msg.type`। ਪੂਰਾ ਫੰਕਸ਼ਨ `app.js` ਵਿੱਚ ਪੜ੍ਹੋ, ਤਾਂ ਜੋ ਵੇਖ ਸਕੋ ਕਿ ਸਟ੍ਰੀਮ ਖ਼ਤਮ ਹੋਣ ਤੋਂ ਬਾਅਦ ਇਹ ਬਾਕੀ ਬਫ਼ਰ ਨੂੰ ਕਿਵੇਂ ਸੰਭਾਲਦਾ ਹੈ।

---

## ਅਭਿਆਸ

### ਅਭਿਆਸ 1: Python ਬੈਕਐਂਡ ਨੂੰ UI ਨਾਲ ਚਲਾਓ

Python (FastAPI) ਰੂਪ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਇੱਕ ਸਟ੍ਰੀਮਿੰਗ API ਐਂਡਪੌਇੰਟ ਹੈ। ਸਿਰਫ਼ `ui/` ਫੋਲਡਰ ਨੂੰ ਸਥਿਰ ਫ਼ਾਈਲਾਂ ਵਜੋਂ ਮਾਊਂਟ ਕਰਨਾ ਹੈ।

**1.1** Python API ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ ਅਤੇ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** ਸਰਵਰ ਸ਼ੁਰੂ ਕਰੋ:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** ਆਪਣਾ ਬ੍ਰਾਊਜ਼ਰ ਇੱਥੇ ਖੋਲ੍ਹੋ `http://localhost:8000`. ਤੁਹਾਨੂੰ Zava Creative Writer UI ਦਿਖਣਾ ਚਾਹੀਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਤਿੰਨ ਟੈਕਸਟ ਖੇਤਰ ਅਤੇ "ਲੇਖ ਬਣਾਓ" ਬਟਨ ਹੋਵੇਗਾ।

**1.4** ਕਲਿੱਕ ਕਰੋ **ਲੇਖ ਬਣਾਓ** ਡਿਫ਼ੌਲਟ ਮੁੱਲਾਂ ਨਾਲ। ਆਉਟਪੁੱਟ ਪੈਨਲ ਵਿੱਚ ਏਜੰਟ ਦੀਆਂ ਸਥਿਤੀਆਂ ਬਦਲਦੀਆਂ ਅਤੇ ਲੇਖ ਦਾ ਟੈਕਸਟ ਆਉਂਦਾ ਵੇਖੋ। ਜੇ ਸੰਪਾਦਕ ਸੋਧ ਮੰਗਦਾ ਹੈ, ਤਾਂ ਲੇਖਕ ਅਤੇ ਸੰਪਾਦਕ ਮੁੜ ਚੱਲਣਗੇ।

ਜੇ ਸੰਪਾਦਕ ਅਵੈਧ JSON ਜਾਂ ਅਣਪਛਾਤਾ ਫ਼ੈਸਲਾ ਦਿੰਦਾ ਹੈ, ਤਾਂ ਬੈਕਐਂਡ ਲੇਖ ਨੂੰ ਮਨਜ਼ੂਰ ਮੰਨਣ ਦੀ ਬਜਾਏ ਗੜਬੜ ਭੇਜਦਾ ਹੈ।

> **ਸਮੱਸਿਆ-ਨਿਵਾਰਣ:** ਜੇ ਪੇਜ UI ਦੀ ਬਜਾਏ JSON ਜਵਾਬ ਦਿਖਾਉਂਦਾ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਸੀਂ ਅੱਪਡੇਟ ਕੀਤਾ `main.py` ਚਲਾ ਰਹੇ ਹੋ ਜੋ ਸਥਿਰ ਫ਼ਾਈਲਾਂ ਮਾਊਂਟ ਕਰਦਾ ਹੈ। `/api/article` ਐਂਡਪੌਇੰਟ ਹਾਲੇ ਵੀ ਆਪਣੇ ਮੂਲ ਪਾਥ ਉੱਤੇ ਕੰਮ ਕਰਦਾ ਹੈ; ਸਥਿਰ ਫ਼ਾਈਲ ਮਾਊਂਟ ਹੋਰ ਸਾਰੇ ਰੂਟਾਂ ਉੱਤੇ UI ਦਿੰਦਾ ਹੈ।

**ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ:** ਅੱਪਡੇਟ ਕੀਤਾ `main.py` ਹੇਠਾਂ ਇੱਕ ਲਾਈਨ ਜੋੜਦਾ ਹੈ:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

ਇਹ ਹਰ ਫ਼ਾਈਲ ਨੂੰ `zava-creative-writer-local/ui/` ਤੋਂ ਸਥਿਰ ਐਸੈੱਟ ਵਜੋਂ ਦਿੰਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ `index.html` ਡਿਫ਼ੌਲਟ ਦਸਤਾਵੇਜ਼ ਹੁੰਦਾ ਹੈ। `/api/article` POST ਰੂਟ ਸਥਿਰ ਮਾਊਂਟ ਤੋਂ ਪਹਿਲਾਂ ਰਜਿਸਟਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਇਸ ਲਈ ਇਸਨੂੰ ਪਹਿਲ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ।

---

### ਅਭਿਆਸ 2: JavaScript ਰੂਪ ਵਿੱਚ ਵੈੱਬ ਸਰਵਰ ਜੋੜੋ

JavaScript ਰੂਪ ਇਸ ਵੇਲੇ ਇੱਕ CLI ਐਪਲੀਕੇਸ਼ਨ ਹੈ (`main.mjs`). ਇੱਕ ਨਵੀਂ ਫ਼ਾਈਲ, `server.mjs`, ਉਹੀ ਏਜੰਟ ਮੋਡੀਊਲ HTTP ਸਰਵਰ ਦੇ ਪਿੱਛੇ ਲਪੇਟਦੀ ਹੈ ਅਤੇ ਸਾਂਝਾ UI ਦਿੰਦੀ ਹੈ।

**2.1** JavaScript ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ ਅਤੇ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** ਵੈੱਬ ਸਰਵਰ ਸ਼ੁਰੂ ਕਰੋ:

```bash
node server.mjs
```

```powershell
node server.mjs
```

ਤੁਹਾਨੂੰ ਇਹ ਦਿਖਣਾ ਚਾਹੀਦਾ ਹੈ:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** ਖੋਲ੍ਹੋ `http://localhost:3000` ਆਪਣੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਅਤੇ ਕਲਿੱਕ ਕਰੋ **ਲੇਖ ਬਣਾਓ**. JavaScript ਬੈਕਐਂਡ ਉਹੀ UI ਦਿੰਦਾ ਹੈ; ਇਸਦੇ ਸਥਿਤੀ ਸੁਨੇਹਿਆਂ ਦੀ Python ਬੈਕਐਂਡ ਨਾਲ ਤੁਲਨਾ ਕਰੋ।

**ਕੋਡ ਦਾ ਅਧਿਐਨ ਕਰੋ:** ਖੋਲ੍ਹੋ `server.mjs` ਅਤੇ ਮੁੱਖ ਪੈਟਰਨਾਂ ਨੂੰ ਨੋਟ ਕਰੋ:

- **ਸਥਿਰ ਫ਼ਾਈਲਾਂ ਦੀ ਸੇਵਾ** Node.js ਦੇ ਬਿਲਟ-ਇਨ `http`, `fs`ਅਤੇ `path` ਮੋਡੀਊਲ ਵਰਤਦੀ ਹੈ; ਕਿਸੇ ਬਾਹਰੀ ਫਰੇਮਵਰਕ ਦੀ ਲੋੜ ਨਹੀਂ।
- **ਪਾਥ-ਟ੍ਰੈਵਰਸਲ ਤੋਂ ਸੁਰੱਖਿਆ** ਮੰਗੇ ਗਏ ਪਾਥ ਨੂੰ ਸਧਾਰਨ ਕਰਦੀ ਹੈ ਅਤੇ ਜਾਂਚਦੀ ਹੈ ਕਿ ਇਹ `ui/` ਡਾਇਰੈਕਟਰੀ ਦੇ ਅੰਦਰ ਹੀ ਰਹੇ।
- **NDJSON ਸਟ੍ਰੀਮਿੰਗ** ਇੱਕ `sendLine()` ਹੈਲਪਰ ਵਰਤਦੀ ਹੈ, ਜੋ ਹਰ ਆਬਜੈਕਟ ਨੂੰ ਸੀਰੀਅਲਾਈਜ਼ ਕਰਦਾ ਹੈ, ਅੰਦਰੂਨੀ ਨਵੀਆਂ ਲਾਈਨਾਂ ਹਟਾਉਂਦਾ ਹੈ ਅਤੇ ਅੰਤ ਵਿੱਚ ਨਵੀਂ ਲਾਈਨ ਜੋੜਦਾ ਹੈ।
- **ਏਜੰਟ ਆਰਕੇਸਟ੍ਰੇਸ਼ਨ** ਮੌਜੂਦਾ `researcher.mjs`, `product.mjs`, `writer.mjs`ਅਤੇ `editor.mjs` ਮੋਡੀਊਲ ਬਿਨਾਂ ਬਦਲਾਅ ਮੁੜ ਵਰਤਦੀ ਹੈ।

<details>
<summary>server.mjs ਤੋਂ ਮੁੱਖ ਅੰਸ਼</summary>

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

### ਅਭਿਆਸ 3: C# ਰੂਪ ਵਿੱਚ Minimal API ਜੋੜੋ

C# ਰੂਪ ਇਸ ਵੇਲੇ ਇੱਕ ਕੰਸੋਲ ਐਪਲੀਕੇਸ਼ਨ ਹੈ। ਇੱਕ ਨਵਾਂ ਪ੍ਰੋਜੈਕਟ, `csharp-web`, ਉਹੀ ਪਾਈਪਲਾਈਨ ਵੈੱਬ ਸੇਵਾ ਵਜੋਂ ਉਪਲਬਧ ਕਰਨ ਲਈ ASP.NET Core minimal APIs ਵਰਤਦਾ ਹੈ।

**3.1** C# ਵੈੱਬ ਪ੍ਰੋਜੈਕਟ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਜਾਓ ਅਤੇ ਪੈਕੇਜ ਰੀਸਟੋਰ ਕਰੋ:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** ਵੈੱਬ ਸਰਵਰ ਚਲਾਓ:

```bash
dotnet run
```

```powershell
dotnet run
```

ਤੁਹਾਨੂੰ ਇਹ ਦਿਖਣਾ ਚਾਹੀਦਾ ਹੈ:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** ਖੋਲ੍ਹੋ `http://localhost:5000` ਆਪਣੇ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਅਤੇ ਕਲਿੱਕ ਕਰੋ **ਲੇਖ ਬਣਾਓ**.

**ਕੋਡ ਦਾ ਅਧਿਐਨ ਕਰੋ:** ਖੋਲ੍ਹੋ `Program.cs` ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ `csharp-web` ਅਤੇ ਇਹ ਗੱਲਾਂ ਨੋਟ ਕਰੋ:

- ਪ੍ਰੋਜੈਕਟ ਫ਼ਾਈਲ ਇਸਦੀ ਬਜਾਏ `Microsoft.NET.Sdk.Web` ਵਰਤਦੀ ਹੈ `Microsoft.NET.Sdk`, ਜੋ ASP.NET Core ਸਹਾਇਤਾ ਜੋੜਦਾ ਹੈ।
- ਸਥਿਰ ਫ਼ਾਈਲਾਂ ਇਨ੍ਹਾਂ ਰਾਹੀਂ ਦਿੱਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ `UseDefaultFiles` ਅਤੇ `UseStaticFiles` ਸਾਂਝੀ `ui/` ਡਾਇਰੈਕਟਰੀ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੇ ਹਨ।
- ਐਂਡਪੌਇੰਟ `/api/article` NDJSON ਲਾਈਨਾਂ ਸਿੱਧੀਆਂ `HttpContext.Response` ਵਿੱਚ ਲਿਖਦਾ ਹੈ ਅਤੇ ਰੀਅਲ-ਟਾਈਮ ਸਟ੍ਰੀਮਿੰਗ ਲਈ ਹਰ ਲਾਈਨ ਤੋਂ ਬਾਅਦ flush ਕਰਦਾ ਹੈ।
- ਸਾਰਾ ਏਜੰਟ ਲਾਜਿਕ (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) ਕੰਸੋਲ ਰੂਪ ਵਰਗਾ ਹੀ ਹੈ।

<details>
<summary>csharp-web ਤੋਂ ਮੁੱਖ ਅੰਸ਼/Program.cs</summary>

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

### ਅਭਿਆਸ 4: ਏਜੰਟ ਸਥਿਤੀ ਬੈਜਾਂ ਦੀ ਪੜਚੋਲ ਕਰੋ

ਹੁਣ ਜਦੋਂ ਤੁਸੀਂ UI ਦੀ ਪੜਚੋਲ ਕਰ ਲਈ ਹੈ, ਵੇਖੋ ਕਿ ਫਰੰਟ ਐਂਡ ਸਥਿਤੀ ਬੈਜਾਂ ਨੂੰ ਕਿਵੇਂ ਅੱਪਡੇਟ ਕਰਦਾ ਹੈ। ਅਸਲ ਪ੍ਰਗਤੀ ਬੈਕਐਂਡ, ਮਾਡਲ ਅਤੇ ਸਟ੍ਰੀਮ ਦੇ ਸਫ਼ਲਤਾਪੂਰਵਕ ਪੂਰਾ ਹੋਣ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ।

**4.1** ਖੋਲ੍ਹੋ `zava-creative-writer-local/ui/app.js` ਆਪਣੇ ਐਡੀਟਰ ਵਿੱਚ।

**4.2** ਲੱਭੋ `handleMessage()` ਫੰਕਸ਼ਨ। ਧਿਆਨ ਦਿਓ ਕਿ ਇਹ ਸੁਨੇਹਿਆਂ ਦੀਆਂ ਕਿਸਮਾਂ ਨੂੰ DOM ਅੱਪਡੇਟਾਂ ਨਾਲ ਕਿਵੇਂ ਜੋੜਦਾ ਹੈ:

| ਸੁਨੇਹੇ ਦੀ ਕਿਸਮ | UI ਕਾਰਵਾਈ |
|-------------|-----------|
| `message` ਜਿਸ ਵਿੱਚ "researcher" ਹੋਵੇ | Researcher ਬੈਜ ਨੂੰ "ਚੱਲ ਰਿਹਾ" ਕਰਦਾ ਹੈ |
| `researcher` | Researcher ਬੈਜ ਨੂੰ "ਪੂਰਾ" ਕਰਦਾ ਹੈ ਅਤੇ Research Results ਪੈਨਲ ਵਿੱਚ ਨਤੀਜੇ ਭਰਦਾ ਹੈ |
| `marketing` | Product Search ਬੈਜ ਨੂੰ "ਪੂਰਾ" ਕਰਦਾ ਹੈ ਅਤੇ Product Matches ਪੈਨਲ ਵਿੱਚ ਨਤੀਜੇ ਭਰਦਾ ਹੈ |
| `writer` ਦੇ ਨਾਲ `data.start` | Writer ਬੈਜ ਨੂੰ "ਚੱਲ ਰਿਹਾ" ਕਰਦਾ ਹੈ ਅਤੇ ਲੇਖ ਆਉਟਪੁੱਟ ਸਾਫ਼ ਕਰਦਾ ਹੈ |
| `partial` | ਲੇਖ ਆਉਟਪੁੱਟ ਵਿੱਚ ਟੋਕਨ ਟੈਕਸਟ ਜੋੜਦਾ ਹੈ |
| `writer` ਦੇ ਨਾਲ `data.complete` | Writer ਬੈਜ ਨੂੰ "ਪੂਰਾ" ਕਰਦਾ ਹੈ |
| `editor` | Editor ਬੈਜ ਨੂੰ "ਪੂਰਾ" ਕਰਦਾ ਹੈ ਅਤੇ Editor Feedback ਪੈਨਲ ਵਿੱਚ ਨਤੀਜੇ ਭਰਦਾ ਹੈ |

**4.3** ਹਰ ਏਜੰਟ ਵੱਲੋਂ ਬਣਾਇਆ ਕੱਚਾ JSON ਵੇਖਣ ਲਈ ਲੇਖ ਹੇਠਾਂ ਦਿੱਤੇ ਖੁੱਲ੍ਹਣ-ਬੰਦ ਹੋਣ ਵਾਲੇ "Research Results", "Product Matches", ਅਤੇ "Editor Feedback" ਪੈਨਲ ਖੋਲ੍ਹੋ।

---

### ਅਭਿਆਸ 5: UI ਨੂੰ ਆਪਣੀ ਲੋੜ ਮੁਤਾਬਕ ਬਣਾਓ (ਵਾਧੂ ਚੁਣੌਤੀ)

ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਇੱਕ ਜਾਂ ਵੱਧ ਸੁਧਾਰ ਅਜ਼ਮਾਓ:

**5.1 ਸ਼ਬਦ-ਗਿਣਤੀ ਜੋੜੋ.** ਲੇਖਕ ਦਾ ਕੰਮ ਪੂਰਾ ਹੋਣ ਤੋਂ ਬਾਅਦ, ਆਉਟਪੁੱਟ ਪੈਨਲ ਹੇਠਾਂ ਲੇਖ ਦੇ ਸ਼ਬਦਾਂ ਦੀ ਗਿਣਤੀ ਦਿਖਾਓ। ਤੁਸੀਂ ਇਹ ਗਿਣਤੀ `handleMessage` ਵਿੱਚ ਕਰ ਸਕਦੇ ਹੋ, ਜਦੋਂ `type === "writer"` ਅਤੇ `data.complete` ਸਹੀ ਹੋਵੇ:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 ਮੁੜ ਕੋਸ਼ਿਸ਼ ਦਾ ਸੰਕੇਤਕ ਜੋੜੋ.** ਜਦੋਂ ਸੰਪਾਦਕ ਸੋਧ ਮੰਗਦਾ ਹੈ, ਪਾਈਪਲਾਈਨ ਮੁੜ ਚੱਲਦੀ ਹੈ। ਸਥਿਤੀ ਪੈਨਲ ਵਿੱਚ "ਸੋਧ 1" ਜਾਂ "ਸੋਧ 2" ਬੈਨਰ ਦਿਖਾਓ। ਇੱਕ `message` ਕਿਸਮ ਸੁਣੋ ਜਿਸ ਵਿੱਚ "Revision" ਹੋਵੇ ਅਤੇ ਨਵਾਂ DOM ਐਲੀਮੈਂਟ ਅੱਪਡੇਟ ਕਰੋ।

**5.3 ਡਾਰਕ ਮੋਡ.** ਇੱਕ ਟੌਗਲ ਬਟਨ ਅਤੇ ਇੱਕ `.dark` ਕਲਾਸ `<body>`ਵਿੱਚ ਜੋੜੋ। ਬੈਕਗ੍ਰਾਊਂਡ, ਟੈਕਸਟ ਅਤੇ ਪੈਨਲ ਦੇ ਰੰਗ `style.css` ਵਿੱਚ ਇੱਕ `body.dark` ਸਿਲੈਕਟਰ ਨਾਲ ਓਵਰਰਾਈਡ ਕਰੋ।

---

## ਸੰਖੇਪ

| ਤੁਸੀਂ ਕੀ ਕੀਤਾ | ਕਿਵੇਂ |
|-------------|-----|
| Python ਬੈਕਐਂਡ ਤੋਂ UI ਦਿੱਤਾ | ਨੂੰ `ui/` ਫੋਲਡਰ ਨਾਲ ਮਾਊਂਟ ਕੀਤਾ `StaticFiles` FastAPI ਵਿੱਚ |
| JavaScript ਰੂਪ ਵਿੱਚ HTTP ਸਰਵਰ ਜੋੜਿਆ | ਬਣਾਇਆ `server.mjs` ਬਿਲਟ-ਇਨ Node.js `http` ਮੋਡੀਊਲ ਵਰਤ ਕੇ |
| ਇੱਕ ਵੈੱਬ API ਜੋੜੀ# C ਵੇਰੀਐਂਟ ਲਈ | ਇੱਕ ਨਵਾਂ `csharp-web` ASP.NET Core ਮਿਨੀਮਲ APIs ਵਾਲਾ ਪ੍ਰੋਜੈਕਟ ਬਣਾਇਆ |
| ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਸਟ੍ਰੀਮਿੰਗ NDJSON ਵਰਤਿਆ | ਵਰਤਿਆ `fetch()` ਨਾਲ `ReadableStream` ਅਤੇ ਲਾਈਨ-ਦਰ-ਲਾਈਨ JSON ਪਾਰਸਿੰਗ |
| UI ਨੂੰ ਅਸਲ ਸਮੇਂ ਵਿੱਚ ਅੱਪਡੇਟ ਕੀਤਾ | ਸੁਨੇਹਾ ਕਿਸਮਾਂ ਨੂੰ DOM ਅੱਪਡੇਟਾਂ ਨਾਲ ਜੋੜਿਆ (ਬੈਜ, ਲਿਖਤ, ਸਮੇਟਣਯੋਗ ਪੈਨਲ) |

---

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

1. ਇੱਕ **ਸਾਂਝਾ ਸਥਿਰ ਫਰੰਟ ਐਂਡ** ਉਸੇ ਸਟ੍ਰੀਮਿੰਗ ਪ੍ਰੋਟੋਕੋਲ ਦੀ ਵਰਤੋਂ ਕਰਨ ਵਾਲੇ ਕਿਸੇ ਵੀ ਬੈਕਐਂਡ ਨਾਲ ਕੰਮ ਕਰ ਸਕਦਾ ਹੈ, ਜੋ OpenAI-ਅਨੁਕੂਲ API ਪੈਟਰਨ ਦੀ ਅਹਿਮੀਅਤ ਨੂੰ ਹੋਰ ਮਜ਼ਬੂਤ ਕਰਦਾ ਹੈ।
2. **ਨਵੀਂ ਲਾਈਨ ਨਾਲ ਵੱਖ ਕੀਤਾ JSON (NDJSON)** ਇੱਕ ਸਿੱਧਾ-ਸਾਦਾ ਸਟ੍ਰੀਮਿੰਗ ਫਾਰਮੈਟ ਹੈ, ਜੋ ਬ੍ਰਾਊਜ਼ਰ ਦੇ `ReadableStream` API ਨਾਲ ਮੂਲ ਰੂਪ ਵਿੱਚ ਕੰਮ ਕਰਦਾ ਹੈ।
3. ਇਸ **Python ਵੇਰੀਐਂਟ** ਵਿੱਚ ਸਭ ਤੋਂ ਘੱਟ ਤਬਦੀਲੀ ਦੀ ਲੋੜ ਪਈ, ਕਿਉਂਕਿ ਇਸ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਇੱਕ FastAPI ਐਂਡਪੌਇੰਟ ਸੀ; JavaScript ਅਤੇ C# ਵੇਰੀਐਂਟਾਂ ਲਈ ਇੱਕ ਪਤਲੇ HTTP ਰੈਪਰ ਦੀ ਲੋੜ ਸੀ।
4. UI ਨੂੰ **ਸਾਦੇ HTML/CSS/JS** ਵਜੋਂ ਰੱਖਣ ਨਾਲ ਵਰਕਸ਼ਾਪ ਦੇ ਸਿਖਿਆਰਥੀਆਂ ਲਈ ਬਿਲਡ ਟੂਲਾਂ, ਫਰੇਮਵਰਕ ਨਿਰਭਰਤਾਵਾਂ ਅਤੇ ਵਾਧੂ ਜਟਿਲਤਾ ਤੋਂ ਬਚਿਆ ਜਾ ਸਕਦਾ ਹੈ।
5. ਉਹੀ ਏਜੰਟ ਮੋਡੀਊਲ (Researcher, Product, Writer, Editor) ਬਿਨਾਂ ਕਿਸੇ ਤਬਦੀਲੀ ਦੇ ਮੁੜ ਵਰਤੇ ਜਾਂਦੇ ਹਨ; ਸਿਰਫ਼ ਟ੍ਰਾਂਸਪੋਰਟ ਪਰਤ ਬਦਲਦੀ ਹੈ।

---

## ਹੋਰ ਪੜ੍ਹੋ

| ਸਰੋਤ | ਲਿੰਕ |
|----------|------|
| MDN: ਪੜ੍ਹਨਯੋਗ ਸਟ੍ਰੀਮਾਂ ਦੀ ਵਰਤੋਂ | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI ਸਥਿਰ ਫ਼ਾਈਲਾਂ | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core ਸਥਿਰ ਫ਼ਾਈਲਾਂ | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON ਵਿਸ਼ੇਸ਼ਤਾ | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

ਅੱਗੇ ਜਾਰੀ ਰੱਖੋ [ਭਾਗ 13: ਵਰਕਸ਼ਾਪ ਪੂਰੀ](part13-workshop-complete.md) ਇਸ ਵਰਕਸ਼ਾਪ ਦੌਰਾਨ ਤੁਸੀਂ ਜੋ ਕੁਝ ਬਣਾਇਆ ਹੈ, ਉਸ ਦੇ ਸਾਰ ਲਈ।

---

[← ਭਾਗ 11: ਟੂਲ ਕਾਲਿੰਗ](part11-tool-calling.md) | [ਭਾਗ 13: ਵਰਕਸ਼ਾਪ ਪੂਰੀ →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->