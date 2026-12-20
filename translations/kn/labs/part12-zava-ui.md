![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ಭಾಗ 12: Zava Creative Writer ಗಾಗಿ ವೆಬ್ UI ನಿರ್ಮಿಸುವುದು

> **ಗುರಿ:** Zava Creative Writer‌ಗೆ ಬ್ರೌಸರ್ ಆಧಾರಿತ ಮುಂಭಾಗವನ್ನು ಸೇರಿಸಿ. ಇದರಿಂದ ಬಹು-ಏಜೆಂಟ್ ಪೈಪ್‌ಲೈನ್ ನೈಜ ಸಮಯದಲ್ಲಿ ನಡೆಯುವುದನ್ನು, ಏಜೆಂಟ್‌ಗಳ ಸ್ಥಿತಿ ಬ್ಯಾಡ್ಜ್‌ಗಳು ಮತ್ತು ಸ್ಟ್ರೀಮ್ ಆಗುವ ಲೇಖನ ಪಠ್ಯದೊಂದಿಗೆ ವೀಕ್ಷಿಸಬಹುದು. ಇವೆಲ್ಲವೂ ಒಂದೇ ಸ್ಥಳೀಯ ವೆಬ್ ಸರ್ವರ್‌ನಿಂದ ಸೇವೆಗೊಳ್ಳುತ್ತವೆ.

ಭಾಗ [ಭಾಗ 7](part7-zava-creative-writer.md) ರಲ್ಲಿ ನೀವು Zava Creative Writer ಅನ್ನು **CLI ಅಪ್ಲಿಕೇಶನ್** (JavaScript, C#) ಮತ್ತು **ಹೆಡ್‌ಲೆಸ್ API** (Python)ಹಂಚಿಕೆಯ **vanilla HTML/CSS/JavaScript** ಮುಂಭಾಗವನ್ನು ಪ್ರತಿ ಬ್ಯಾಕೆಂಡ್‌ಗೆ ಸಂಪರ್ಕಿಸುತ್ತೀರಿ. ಇದರಿಂದ ಬಳಕೆದಾರರು ಟರ್ಮಿನಲ್ ಬದಲಿಗೆ ಬ್ರೌಸರ್ ಮೂಲಕ ಪೈಪ್‌ಲೈನ್‌ನೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಬಹುದು.

---

## ನೀವು ಕಲಿಯುವ ವಿಷಯಗಳು

| ಉದ್ದೇಶ | ವಿವರಣೆ |
|-----------|-------------|
| ಬ್ಯಾಕೆಂಡ್‌ನಿಂದ ಸ್ಥಿರ ಫೈಲ್‌ಗಳನ್ನು ಸೇವೆಮಾಡುವುದು | ನಿಮ್ಮ API ಮಾರ್ಗದ ಜೊತೆಗೆ HTML/CSS/JS ಡೈರೆಕ್ಟರಿಯನ್ನು ಮೌಂಟ್ ಮಾಡಿ |
| ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಸ್ಟ್ರೀಮಿಂಗ್ NDJSON ಅನ್ನು ಬಳಸಿಕೊಳ್ಳುವುದು | Fetch API ಅನ್ನು ಬಳಸಿ `ReadableStream` ಹೊಸ ಸಾಲುಗಳಿಂದ ಪ್ರತ್ಯೇಕಿಸಲಾದ JSON ಓದಲು |
| ಸ್ಟ್ರೀಮಿಂಗ್ ಸಂದೇಶಗಳು | ಬ್ಯಾಕೆಂಡ್‌ಗಳ ಪ್ರಗತಿ ಸಂದೇಶಗಳು ಮತ್ತು ಅವುಗಳ ತಿಳಿದಿರುವ ವ್ಯತ್ಯಾಸಗಳನ್ನು ಹೋಲಿಸಿ |
| ಹಂತ ಹಂತವಾಗಿ ನವೀಕರಿಸುವ UI | ಏಜೆಂಟ್ ಸ್ಥಿತಿ ಬ್ಯಾಡ್ಜ್‌ಗಳನ್ನು ನವೀಕರಿಸಿ ಮತ್ತು ಲೇಖನದ ಪಠ್ಯವನ್ನು ಟೋಕನ್‌ನಂತೆ ಸ್ಟ್ರೀಮ್ ಮಾಡಿ |
| CLI ಅಪ್ಲಿಕೇಶನ್‌ಗೆ HTTP ಪದರವನ್ನು ಸೇರಿಸಿ | ಈಗಿರುವ ಆರ್ಕೆಸ್ಟ್ರೇಟರ್ ಲಾಜಿಕ್ ಅನ್ನು Express-ಶೈಲಿಯ ಸರ್ವರ್‌ನಲ್ಲಿ ಸುತ್ತಿ (JS) ಅಥವಾ ASP.NET Core minimal API (C#) |

---

## ಆರ್ಕಿಟೆಕ್ಚರ್

UI ಸ್ಥಿರ ಫೈಲ್‌ಗಳ ಒಂದೇ ಗುಚ್ಛವಾಗಿದೆ (`index.html`, `style.css`, `app.js`) ಇದನ್ನು ಮೂರೂ ಬ್ಯಾಕೆಂಡ್‌ಗಳು ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ. ಪ್ರತಿಯೊಂದು ಬ್ಯಾಕೆಂಡ್ ಒಂದೇ ಎರಡು ಮಾರ್ಗಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ:

![Zava UI ಆರ್ಕಿಟೆಕ್ಚರ್ — ಮೂರು ಬ್ಯಾಕೆಂಡ್‌ಗಳೊಂದಿಗೆ ಹಂಚಿಕೆಯ ಮುಂಭಾಗ](../../../images/part12-architecture.svg)

| ಮಾರ್ಗ | ವಿಧಾನ | ಉದ್ದೇಶ |
|-------|--------|---------|
| `/` | GET | ಸ್ಥಿರ UI ಅನ್ನು ಒದಗಿಸುತ್ತದೆ |
| `/api/article` | POST | ಬಹು-ಏಜೆಂಟ್ ಪೈಪ್‌ಲೈನ್ ಅನ್ನು ನಡೆಸಿ ಪ್ರಗತಿ ಸಂದೇಶಗಳನ್ನು ಸ್ಟ್ರೀಮ್ ಮಾಡುತ್ತದೆ |

ಮುಂಭಾಗವು JSON ದೇಹವನ್ನು ಕಳುಹಿಸಿ, ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಹೊಸ ಸಾಲುಗಳಿಂದ ಪ್ರತ್ಯೇಕಿಸಲಾದ JSON ಆಗಿ ಓದುತ್ತದೆ (NDJSON). ಇದು ವಸ್ತುಗಳ ಸಾಲುಗಳನ್ನು ಸಂಸ್ಕರಿಸಲು `type` ಕ್ಷೇತ್ರವನ್ನು ಬಳಸುತ್ತದೆ; ಇದರಿಂದ ಸರಿಯಾದ ಫಲಕವನ್ನು ನವೀಕರಿಸಿ, ಇತರ JSON ಸಾಲುಗಳನ್ನು ಕಡೆಗಣಿಸುತ್ತದೆ:

ವಿನಂತಿಯ ದೇಹದಲ್ಲಿ `research`, `products`ಮತ್ತು `assignment` ಸ್ಟ್ರಿಂಗ್ ಕ್ಷೇತ್ರಗಳಿವೆ. ಬ್ಯಾಕೆಂಡ್‌ಗಳು ಪ್ರತಿಕ್ರಿಯೆಯ ಮಾಧ್ಯಮ ಪ್ರಕಾರವನ್ನು `text/event-stream`ಎಂದು ಹೊಂದಿಸಿದರೂ, ಅವು ಸರ್ವರ್-ಸೇಂಟೆಡ್ ಈವೆಂಟ್‌ಗಳ ಫ್ರೇಮಿಂಗ್ ಅನ್ನು ಬಳಸುವುದಿಲ್ಲ (`data:` ಸಾಲುಗಳು ಮತ್ತು ಖಾಲಿ-ಸಾಲಿನ ವಿಭಾಜಕಗಳು).

Python ಬ್ಯಾಕೆಂಡ್ ಪ್ರತಿಯೊಂದು ಪ್ರಗತಿ ಸಂದೇಶ ಮತ್ತು ಅಂತಿಮ ಮೌಲ್ಯಮಾಪನ ಅರೇಯನ್ನು ಪ್ರತ್ಯೇಕ JSON ಸಾಲಿನಲ್ಲಿ ಕಳುಹಿಸುತ್ತದೆ. ಮೂರೂ ಬ್ಯಾಕೆಂಡ್‌ಗಳು ಒಂದೇ ರೀತಿಯಲ್ಲಿ ವರ್ತಿಸುತ್ತವೆ ಎಂದು ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ.

| ಸಂದೇಶದ ಪ್ರಕಾರ | ಅರ್ಥ |
|-------------|---------|
| `message` | ಸ್ಥಿತಿ ನವೀಕರಣ (ಉದಾ. "ಸಂಶೋಧಕ ಏಜೆಂಟ್ ಕಾರ್ಯವನ್ನು ಪ್ರಾರಂಭಿಸಲಾಗುತ್ತಿದೆ...") |
| `researcher` | ಸಂಶೋಧನಾ ಫಲಿತಾಂಶಗಳು ಸಿದ್ಧವಾಗಿವೆ |
| `marketing` | ಉತ್ಪನ್ನ ಹುಡುಕಾಟ ಫಲಿತಾಂಶಗಳು ಸಿದ್ಧವಾಗಿವೆ |
| `writer` | ಬರಹಗಾರ ಪ್ರಾರಂಭಿಸಿದ್ದಾನೆ ಅಥವಾ ಮುಗಿಸಿದ್ದಾನೆ (ಇದರಲ್ಲಿ `{ start: true }` ಅಥವಾ `{ complete: true }`) |
| `partial` | ಬರಹಗಾರರಿಂದ ಬಂದ ಒಂದೇ ಸ್ಟ್ರೀಮ್ ಆಗುವ ಟೋಕನ್ (ಇದರಲ್ಲಿ `{ text: "..." }`) |
| `editor` | ಸಂಪಾದಕರ ತೀರ್ಪು ಸಿದ್ಧವಾಗಿದೆ |
| `error` | ಏನೋ ತಪ್ಪಾಗಿದೆ |

![ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಸಂದೇಶ ಪ್ರಕಾರದ ಮಾರ್ಗೀಕರಣ](../../../images/part12-message-types.svg)

![ಸ್ಟ್ರೀಮಿಂಗ್ ಕ್ರಮ — ಬ್ರೌಸರ್‌ನಿಂದ ಬ್ಯಾಕೆಂಡ್‌ಗೆ ಸಂವಹನ](../../../images/part12-streaming-sequence.svg)

---

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- ಪೂರ್ಣಗೊಳಿಸಿ [ಭಾಗ 7: Zava Creative Writer](part7-zava-creative-writer.md)
- ಬೆಂಬಲಿತ Foundry Local ಪ್ಲಾಟ್‌ಫಾರ್ಮ್: Windows 11, ಆವೃತ್ತಿ 24H2 (ಬಿಲ್ಡ್ 26100) ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ, ಅಥವಾ macOS/ಬೆಂಬಲಿತ ಆರ್ಕಿಟೆಕ್ಚರ್‌ನಲ್ಲಿನ Linux. ವಿವರಗಳಿಗಾಗಿ ನೋಡಿ [Foundry Local SDK ಉಲ್ಲೇಖ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ ವಿವರಗಳಿಗಾಗಿ.
- ನೀವು ಚಲಾಯಿಸಲು ಉದ್ದೇಶಿಸಿರುವ ಬ್ಯಾಕೆಂಡ್‌ನ ರನ್‌ಟೈಮ್: **Python 3.11–3.14**, **Node.js 22 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿ**, ಅಥವಾ **.NET 10 SDK**.
- ಇಂಟರ್ನೆಟ್ ಸಂಪರ್ಕ ಮತ್ತು ಮೊದಲ ಬಾರಿ ಚಾಲನೆಗೆ ಸಾಕಷ್ಟು ಡಿಸ್ಕ್ ಸ್ಥಳ. ಪ್ರತಿಯೊಂದು ಬ್ಯಾಕೆಂಡ್ SDK ಬಳಸಿ ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ `phi-3.5-mini` ಅದು ಈಗಾಗಲೇ ಕ್ಯಾಶ್ ಆಗಿರದಿದ್ದರೆ; Foundry Local CLI ಸ್ಥಾಪಿಸುವ ಅಥವಾ ಮಾದರಿಯನ್ನು ಮುಂಚಿತವಾಗಿ ಡೌನ್‌ಲೋಡ್ ಮಾಡುವ ಅಗತ್ಯವಿಲ್ಲ.
- ಆಧುನಿಕ ವೆಬ್ ಬ್ರೌಸರ್ (Chrome, Edge, Firefox ಅಥವಾ Safari)

---

## ಹಂಚಿಕೆಯ UI

ಯಾವುದೇ ಬ್ಯಾಕೆಂಡ್ ಕೋಡ್ ಬದಲಾಯಿಸುವ ಮೊದಲು, ಮೂರೂ ಭಾಷಾ ಟ್ರ್ಯಾಕ್‌ಗಳು ಬಳಸುವ ಮುಂಭಾಗವನ್ನು ಸ್ವಲ್ಪ ಪರಿಶೀಲಿಸಿ. ಫೈಲ್‌ಗಳು ಇಲ್ಲಿವೆ `zava-creative-writer-local/ui/`:

| ಫೈಲ್ | ಉದ್ದೇಶ |
|------|---------|
| `index.html` | ಪುಟ ವಿನ್ಯಾಸ: ಇನ್‌ಪುಟ್ ಫಾರ್ಮ್, ಏಜೆಂಟ್ ಸ್ಥಿತಿ ಬ್ಯಾಡ್ಜ್‌ಗಳು, ಲೇಖನದ ಔಟ್‌ಪುಟ್ ಪ್ರದೇಶ, ಮಡಚಬಹುದಾದ ವಿವರ ಫಲಕಗಳು |
| `style.css` | ಸ್ಥಿತಿ ಬ್ಯಾಡ್ಜ್‌ಗಳ ಬಣ್ಣದ ಸ್ಥಿತಿಗಳೊಂದಿಗೆ ಕನಿಷ್ಠ ಶೈಲೀಕರಣ (ಕಾಯುತ್ತಿದೆ, ಚಾಲನೆಯಲ್ಲಿದೆ, ಮುಗಿದಿದೆ, ದೋಷ) |
| `app.js` | Fetch ಕರೆ, `ReadableStream` ಸಾಲು ಓದುಗ ಮತ್ತು DOM ನವೀಕರಣ ಲಾಜಿಕ್ |

> **ಸಲಹೆ:** ತೆರೆಯಿರಿ `index.html` ವಿನ್ಯಾಸವನ್ನು ಪೂರ್ವವೀಕ್ಷಿಸಲು ನೇರವಾಗಿ ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲಿ. ಬ್ಯಾಕೆಂಡ್ ಇಲ್ಲದಿರುವುದರಿಂದ ಇನ್ನೂ ಏನೂ ಕಾರ್ಯನಿರ್ವಹಿಸುವುದಿಲ್ಲ, ಆದರೆ ರಚನೆಯನ್ನು ನೋಡಬಹುದು.

### ಸ್ಟ್ರೀಮ್ ರೀಡರ್ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ

ಕೆಳಗಿನ ಉದ್ಧೃತ ಭಾಗ `app.js` ಪ್ರತಿಕ್ರಿಯೆಯ ದೇಹವನ್ನು ತುಣುಕು ತುಣುಕಾಗಿ ಓದಿ, ಹೊಸ ಸಾಲುಗಳ ಗಡಿಗಳಲ್ಲಿ ವಿಭಜಿಸುತ್ತದೆ:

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

ಪ್ರತಿ ಪಾರ್ಸ್ ಮಾಡಿದ ಸಂದೇಶವನ್ನು `handleMessage()`ಗೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ. ಇದು ಅದರ ಆಧಾರದ ಮೇಲೆ ಸಂಬಂಧಿತ DOM ಅಂಶವನ್ನು ನವೀಕರಿಸುತ್ತದೆ `msg.type`ನಲ್ಲಿ ಸಂಪೂರ್ಣ ಕಾರ್ಯವನ್ನು ಓದಿ `app.js` ಸ್ಟ್ರೀಮ್ ಮುಗಿದ ನಂತರ ಉಳಿದ ಬಫರ್ ಅನ್ನು ಅದು ಹೇಗೆ ನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ನೋಡಲು.

---

## ಅಭ್ಯಾಸಗಳು

### ಅಭ್ಯಾಸ 1: UI ಜೊತೆಗೆ Python ಬ್ಯಾಕೆಂಡ್ ಚಲಾಯಿಸಿ

Python (FastAPI) ವೇರಿಯಂಟ್‌ನಲ್ಲಿ ಈಗಾಗಲೇ ಸ್ಟ್ರೀಮಿಂಗ್ API ಎಂಡ್‌ಪಾಯಿಂಟ್ ಇದೆ. ಒಂದೇ ಬದಲಾವಣೆ ಎಂದರೆ `ui/` ಫೋಲ್ಡರ್ ಅನ್ನು ಸ್ಥಿರ ಫೈಲ್‌ಗಳಾಗಿ ಮೌಂಟ್ ಮಾಡುವುದು.

**1.1** Python API ಡೈರೆಕ್ಟರಿಗೆ ಹೋಗಿ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** ಸರ್ವರ್ ಪ್ರಾರಂಭಿಸಿ:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ತೆರೆಯಿರಿ `http://localhost:8000`. ಮೂರು ಪಠ್ಯ ಕ್ಷೇತ್ರಗಳು ಮತ್ತು "ಲೇಖನ ರಚಿಸಿ" ಬಟನ್ ಇರುವ Zava Creative Writer UI ಕಾಣಬೇಕು.

**1.4** ಕ್ಲಿಕ್ ಮಾಡಿ **ಲೇಖನ ರಚಿಸಿ** ಡೀಫಾಲ್ಟ್ ಮೌಲ್ಯಗಳನ್ನು ಬಳಸಿ. ಔಟ್‌ಪುಟ್ ಫಲಕದಲ್ಲಿ ಏಜೆಂಟ್ ಸ್ಥಿತಿ ಬದಲಾವಣೆಗಳು ಮತ್ತು ಲೇಖನದ ಪಠ್ಯವನ್ನು ಗಮನಿಸಿ. ಸಂಪಾದಕರು ಪರಿಷ್ಕರಣೆ ಕೇಳಿದರೆ, ಬರಹಗಾರ ಮತ್ತು ಸಂಪಾದಕರು ಮತ್ತೆ ಚಾಲನೆಯಾಗುತ್ತಾರೆ.

ಸಂಪಾದಕರು ಅಮಾನ್ಯ JSON ಅಥವಾ ಗುರುತಿಸಲಾಗದ ನಿರ್ಧಾರವನ್ನು ಹಿಂತಿರುಗಿಸಿದರೆ, ಲೇಖನ ಅನುಮೋದಿತವಾಗಿದೆ ಎಂದು ಊಹಿಸುವ ಬದಲು ಬ್ಯಾಕೆಂಡ್ ದೋಷವನ್ನು ಕಳುಹಿಸುತ್ತದೆ.

> **ದೋಷನಿವಾರಣೆ:** ಪುಟವು UI ಬದಲಿಗೆ JSON ಪ್ರತಿಕ್ರಿಯೆ ತೋರಿಸಿದರೆ, ಸ್ಥಿರ ಫೈಲ್‌ಗಳನ್ನು ಮೌಂಟ್ ಮಾಡುವ ನವೀಕರಿಸಿದ `main.py` ಅನ್ನು ನೀವು ಚಲಾಯಿಸುತ್ತಿರುವುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ. ಈ `/api/article` ಎಂಡ್‌ಪಾಯಿಂಟ್ ತನ್ನ ಮೂಲ ಮಾರ್ಗದಲ್ಲೇ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ; ಸ್ಥಿರ ಫೈಲ್ ಮೌಂಟ್ ಬೇರೆ ಎಲ್ಲ ಮಾರ್ಗಗಳಲ್ಲೂ UI ಅನ್ನು ಒದಗಿಸುತ್ತದೆ.

**ಇದು ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ:** ನವೀಕರಿಸಿದ `main.py` ಕೆಳಭಾಗದಲ್ಲಿ ಒಂದೇ ಸಾಲನ್ನು ಸೇರಿಸುತ್ತದೆ:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

ಇದು ಪ್ರತಿಯೊಂದು ಫೈಲ್ ಅನ್ನು `zava-creative-writer-local/ui/` ನಿಂದ ಸ್ಥಿರ ಸಂಪನ್ಮೂಲವಾಗಿ ಒದಗಿಸುತ್ತದೆ; `index.html` ಅನ್ನು ಡೀಫಾಲ್ಟ್ ಡಾಕ್ಯುಮೆಂಟ್ ಆಗಿ ಬಳಸುತ್ತದೆ. ಈ `/api/article` POST ಮಾರ್ಗವನ್ನು ಸ್ಥಿರ ಮೌಂಟ್‌ಗಿಂತ ಮೊದಲು ನೋಂದಾಯಿಸಲಾಗಿದೆ, ಆದ್ದರಿಂದ ಅದಕ್ಕೆ ಆದ್ಯತೆ ಸಿಗುತ್ತದೆ.

---

### ಅಭ್ಯಾಸ 2: JavaScript ವೇರಿಯಂಟ್‌ಗೆ ವೆಬ್ ಸರ್ವರ್ ಸೇರಿಸಿ

JavaScript ವೇರಿಯಂಟ್ ಪ್ರಸ್ತುತ CLI ಅಪ್ಲಿಕೇಶನ್ ಆಗಿದೆ (`main.mjs`). ಹೊಸ ಫೈಲ್, `server.mjs`ಅದೇ ಏಜೆಂಟ್ ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು HTTP ಸರ್ವರ್‌ನ ಹಿಂದೆ ಸುತ್ತಿ ಹಂಚಿಕೆಯ UI ಅನ್ನು ಒದಗಿಸುತ್ತದೆ.

**2.1** JavaScript ಡೈರೆಕ್ಟರಿಗೆ ಹೋಗಿ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** ವೆಬ್ ಸರ್ವರ್ ಪ್ರಾರಂಭಿಸಿ:

```bash
node server.mjs
```

```powershell
node server.mjs
```

ನಿಮಗೆ ಇದು ಕಾಣಬೇಕು:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** ತೆರೆಯಿರಿ `http://localhost:3000` ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಮತ್ತು ಕ್ಲಿಕ್ ಮಾಡಿ **ಲೇಖನ ರಚಿಸಿ**. JavaScript ಬ್ಯಾಕೆಂಡ್ ಅದೇ UI ಅನ್ನು ಒದಗಿಸುತ್ತದೆ; ಅದರ ಸ್ಥಿತಿ ಸಂದೇಶಗಳನ್ನು Python ಬ್ಯಾಕೆಂಡ್‌ನೊಂದಿಗೆ ಹೋಲಿಸಿ.

**ಕೋಡ್ ಪರಿಶೀಲಿಸಿ:** ತೆರೆಯಿರಿ `server.mjs` ಮತ್ತು ಪ್ರಮುಖ ಮಾದರಿಗಳನ್ನು ಗಮನಿಸಿ:

- **ಸ್ಥಿರ ಫೈಲ್‌ಗಳ ಸೇವೆ** Node.js‌ನ ಅಂತರ್ನಿರ್ಮಿತ `http`, `fs`ಮತ್ತು `path` ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಬಳಸುತ್ತದೆ; ಬಾಹ್ಯ ಫ್ರೇಮ್‌ವರ್ಕ್ ಅಗತ್ಯವಿಲ್ಲ.
- **ಪಾತ್-ಟ್ರಾವರ್ಸಲ್ ರಕ್ಷಣೆ** ವಿನಂತಿಸಿದ ಪಾತ್ ಅನ್ನು ಸಾಮಾನ್ಯೀಕರಿಸಿ, ಅದು `ui/` ಡೈರೆಕ್ಟರಿಯೊಳಗೇ ಉಳಿಯುವುದನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.
- **NDJSON ಸ್ಟ್ರೀಮಿಂಗ್** ಒಂದು `sendLine()` ಸಹಾಯಕವನ್ನು ಬಳಸಿ. ಅದು ಪ್ರತಿಯೊಂದು ವಸ್ತುವನ್ನು ಸರಣೀಕರಿಸಿ, ಆಂತರಿಕ ಹೊಸ ಸಾಲುಗಳನ್ನು ತೆಗೆದುಹಾಕಿ, ಕೊನೆಯಲ್ಲಿ ಹೊಸ ಸಾಲನ್ನು ಸೇರಿಸುತ್ತದೆ.
- **ಏಜೆಂಟ್ ಆರ್ಕೆಸ್ಟ್ರೇಶನ್** ಈಗಿರುವ `researcher.mjs`, `product.mjs`, `writer.mjs`ಮತ್ತು `editor.mjs` ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು ಬದಲಾಯಿಸದೆ ಮರುಬಳಕೆ ಮಾಡುತ್ತದೆ.

<details>
<summary>server.mjs ನಿಂದ ಪ್ರಮುಖ ಕೋಡ್ ತುಣುಕು</summary>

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

### ಅಭ್ಯಾಸ 3: C# ವೇರಿಯಂಟ್‌ಗೆ Minimal API ಸೇರಿಸಿ

C# ವೇರಿಯಂಟ್ ಪ್ರಸ್ತುತ ಕನ್ಸೋಲ್ ಅಪ್ಲಿಕೇಶನ್ ಆಗಿದೆ. ಹೊಸ ಪ್ರಾಜೆಕ್ಟ್, `csharp-web`ASP.NET Core minimal APIs ಬಳಸಿ ಅದೇ ಪೈಪ್‌ಲೈನ್ ಅನ್ನು ವೆಬ್ ಸೇವೆಯಾಗಿ ಒದಗಿಸುತ್ತದೆ.

**3.1** C# ವೆಬ್ ಪ್ರಾಜೆಕ್ಟ್‌ಗೆ ಹೋಗಿ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಮರುಸ್ಥಾಪಿಸಿ:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** ವೆಬ್ ಸರ್ವರ್ ಚಲಾಯಿಸಿ:

```bash
dotnet run
```

```powershell
dotnet run
```

ನಿಮಗೆ ಇದು ಕಾಣಬೇಕು:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** ತೆರೆಯಿರಿ `http://localhost:5000` ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಮತ್ತು ಕ್ಲಿಕ್ ಮಾಡಿ **ಲೇಖನ ರಚಿಸಿ**.

**ಕೋಡ್ ಪರಿಶೀಲಿಸಿ:** ತೆರೆಯಿರಿ `Program.cs` ನಲ್ಲಿರುವ `csharp-web` ಡೈರೆಕ್ಟರಿಗೆ ಹೋಗಿ ಗಮನಿಸಿ:

- ಪ್ರಾಜೆಕ್ಟ್ ಫೈಲ್ ಬಳಸುವುದು `Microsoft.NET.Sdk.Web` ಬದಲಿಗೆ `Microsoft.NET.Sdk`ಇದು ASP.NET Core ಬೆಂಬಲವನ್ನು ಸೇರಿಸುತ್ತದೆ.
- ಸ್ಥಿರ ಫೈಲ್‌ಗಳನ್ನು ಇದರ ಮೂಲಕ ಒದಗಿಸಲಾಗುತ್ತದೆ `UseDefaultFiles` ಮತ್ತು `UseStaticFiles` ಹಂಚಿಕೆಯ `ui/` ಡೈರೆಕ್ಟರಿಯನ್ನು ಸೂಚಿಸುತ್ತವೆ.
- ಈ `/api/article` ಎಂಡ್‌ಪಾಯಿಂಟ್ NDJSON ಸಾಲುಗಳನ್ನು ನೇರವಾಗಿ `HttpContext.Response` ಗೆ ಬರೆಯುತ್ತದೆ ಮತ್ತು ನೈಜ-ಸಮಯದ ಸ್ಟ್ರೀಮಿಂಗ್‌ಗಾಗಿ ಪ್ರತಿ ಸಾಲಿನ ನಂತರ ಫ್ಲಷ್ ಮಾಡುತ್ತದೆ.
- ಎಲ್ಲಾ ಏಜೆಂಟ್ ಲಾಜಿಕ್ (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) ಕನ್ಸೋಲ್ ಆವೃತ್ತಿಯಂತೆಯೇ ಇದೆ.

<details>
<summary>csharp-web ನಿಂದ ಪ್ರಮುಖ ಕೋಡ್ ತುಣುಕು/Program.cs</summary>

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

### ಅಭ್ಯಾಸ 4: ಏಜೆಂಟ್ ಸ್ಥಿತಿ ಬ್ಯಾಡ್ಜ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ

ಈಗ ನೀವು UI ಅನ್ನು ಪರಿಶೀಲಿಸಿದ್ದೀರಿ; ಮುಂಭಾಗವು ಸ್ಥಿತಿ ಬ್ಯಾಡ್ಜ್‌ಗಳನ್ನು ಹೇಗೆ ನವೀಕರಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ನೋಡಿ. ನಿಜವಾದ ಪ್ರಗತಿಯು ಬ್ಯಾಕೆಂಡ್, ಮಾದರಿ ಮತ್ತು ಸ್ಟ್ರೀಮ್ ಯಶಸ್ವಿಯಾಗಿ ಪೂರ್ಣಗೊಳ್ಳುವುದರ ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿದೆ.

**4.1** ತೆರೆಯಿರಿ `zava-creative-writer-local/ui/app.js` ನಿಮ್ಮ ಎಡಿಟರ್‌ನಲ್ಲಿ.

**4.2** ಅನ್ನು ಹುಡುಕಿ `handleMessage()` ಕಾರ್ಯ. ಅದು ಸಂದೇಶ ಪ್ರಕಾರಗಳನ್ನು DOM ನವೀಕರಣಗಳಿಗೆ ಹೇಗೆ ಹೊಂದಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ:

| ಸಂದೇಶದ ಪ್ರಕಾರ | UI ಕ್ರಿಯೆ |
|-------------|-----------|
| `message` "researcher" ಹೊಂದಿರುವ | ಸಂಶೋಧಕ ಬ್ಯಾಡ್ಜ್ ಅನ್ನು "ಚಾಲನೆಯಲ್ಲಿದೆ" ಎಂದು ಹೊಂದಿಸುತ್ತದೆ |
| `researcher` | ಸಂಶೋಧಕ ಬ್ಯಾಡ್ಜ್ ಅನ್ನು "ಮುಗಿದಿದೆ" ಎಂದು ಹೊಂದಿಸಿ, ಸಂಶೋಧನಾ ಫಲಿತಾಂಶಗಳ ಫಲಕವನ್ನು ತುಂಬುತ್ತದೆ |
| `marketing` | ಉತ್ಪನ್ನ ಹುಡುಕಾಟ ಬ್ಯಾಡ್ಜ್ ಅನ್ನು "ಮುಗಿದಿದೆ" ಎಂದು ಹೊಂದಿಸಿ, ಉತ್ಪನ್ನ ಹೊಂದಾಣಿಕೆಗಳ ಫಲಕವನ್ನು ತುಂಬುತ್ತದೆ |
| `writer` ಇದರೊಂದಿಗೆ `data.start` | ಬರಹಗಾರ ಬ್ಯಾಡ್ಜ್ ಅನ್ನು "ಚಾಲನೆಯಲ್ಲಿದೆ" ಎಂದು ಹೊಂದಿಸಿ, ಲೇಖನದ ಔಟ್‌ಪುಟ್ ಅನ್ನು ತೆರವುಗೊಳಿಸುತ್ತದೆ |
| `partial` | ಲೇಖನದ ಔಟ್‌ಪುಟ್‌ಗೆ ಟೋಕನ್ ಪಠ್ಯವನ್ನು ಸೇರಿಸುತ್ತದೆ |
| `writer` ಇದರೊಂದಿಗೆ `data.complete` | ಬರಹಗಾರ ಬ್ಯಾಡ್ಜ್ ಅನ್ನು "ಮುಗಿದಿದೆ" ಎಂದು ಹೊಂದಿಸುತ್ತದೆ |
| `editor` | ಸಂಪಾದಕ ಬ್ಯಾಡ್ಜ್ ಅನ್ನು "ಮುಗಿದಿದೆ" ಎಂದು ಹೊಂದಿಸಿ, ಸಂಪಾದಕರ ಪ್ರತಿಕ್ರಿಯೆ ಫಲಕವನ್ನು ತುಂಬುತ್ತದೆ |

**4.3** ಪ್ರತಿ ಏಜೆಂಟ್ ರಚಿಸಿದ ಕಚ್ಚಾ JSON ಪರಿಶೀಲಿಸಲು ಲೇಖನದ ಕೆಳಗಿನ "ಸಂಶೋಧನಾ ಫಲಿತಾಂಶಗಳು", "ಉತ್ಪನ್ನ ಹೊಂದಾಣಿಕೆಗಳು" ಮತ್ತು "ಸಂಪಾದಕರ ಪ್ರತಿಕ್ರಿಯೆ" ಮಡಚಬಹುದಾದ ಫಲಕಗಳನ್ನು ತೆರೆಯಿರಿ.

---

### ಅಭ್ಯಾಸ 5: UI ಅನ್ನು ಕಸ್ಟಮೈಸ್ ಮಾಡಿ (ಹೆಚ್ಚುವರಿ ಸವಾಲು)

ಈ ಸುಧಾರಣೆಗಳಲ್ಲಿ ಒಂದನ್ನು ಅಥವಾ ಹೆಚ್ಚಿನದನ್ನು ಪ್ರಯತ್ನಿಸಿ:

**5.1 ಪದಗಳ ಎಣಿಕೆ ಸೇರಿಸಿ.** ಬರಹಗಾರ ಮುಗಿದ ನಂತರ, ಔಟ್‌ಪುಟ್ ಫಲಕದ ಕೆಳಗೆ ಲೇಖನದ ಪದಗಳ ಎಣಿಕೆಯನ್ನು ತೋರಿಸಿ. ಇದನ್ನು ನೀವು `handleMessage` ನಲ್ಲಿ ಲೆಕ್ಕ ಹಾಕಬಹುದು; `type === "writer"` ಮತ್ತು `data.complete` ನಿಜವಾಗಿರುವಾಗ:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 ಮರುಪ್ರಯತ್ನ ಸೂಚಕ ಸೇರಿಸಿ.** ಸಂಪಾದಕರು ಪರಿಷ್ಕರಣೆ ಕೇಳಿದಾಗ, ಪೈಪ್‌ಲೈನ್ ಮತ್ತೆ ಚಲಿಸುತ್ತದೆ. ಸ್ಥಿತಿ ಫಲಕದಲ್ಲಿ "ಪರಿಷ್ಕರಣೆ 1" ಅಥವಾ "ಪರಿಷ್ಕರಣೆ 2" ಬ್ಯಾನರ್ ತೋರಿಸಿ. ಒಂದು `message` "Revision" ಹೊಂದಿರುವ ಪ್ರಕಾರವನ್ನು ಆಲಿಸಿ, ಹೊಸ DOM ಅಂಶವನ್ನು ನವೀಕರಿಸಿ.

**5.3 ಡಾರ್ಕ್ ಮೋಡ್.** ಟಾಗಲ್ ಬಟನ್ ಮತ್ತು ಒಂದು `.dark` ವರ್ಗವನ್ನು `<body>`ಗೆ ಸೇರಿಸಿ. ಹಿನ್ನೆಲೆ, ಪಠ್ಯ ಮತ್ತು ಫಲಕದ ಬಣ್ಣಗಳನ್ನು `style.css` ನಲ್ಲಿ `body.dark` ಸೆಲೆಕ್ಟರ್ ಬಳಸಿ ಬದಲಿಸಿ.

---

## ಸಾರಾಂಶ

| ನೀವು ಮಾಡಿದ ಕೆಲಸ | ಹೇಗೆ |
|-------------|-----|
| Python ಬ್ಯಾಕೆಂಡ್‌ನಿಂದ UI ಒದಗಿಸಲಾಗಿದೆ | ಅನ್ನು ಮೌಂಟ್ ಮಾಡಲಾಗಿದೆ `ui/` ಫೋಲ್ಡರ್ ಅನ್ನು `StaticFiles` ಜೊತೆಗೆ FastAPI ನಲ್ಲಿ |
| JavaScript ವೇರಿಯಂಟ್‌ಗೆ HTTP ಸರ್ವರ್ ಸೇರಿಸಲಾಗಿದೆ | ಅನ್ನು ರಚಿಸಲಾಗಿದೆ `server.mjs` ಅಂತರ್ನಿರ್ಮಿತ Node.js `http` ಮಾಡ್ಯೂಲ್ ಬಳಸಿ |
| Cಗೆ ವೆಬ್ API ಸೇರಿಸಲಾಗಿದೆ# ರೂಪಾಂತರ | ಹೊಸ `csharp-web` ASP.NET Core ಮಿನಿಮಲ್ APIಗಳನ್ನು ಬಳಸುವ ಪ್ರಾಜೆಕ್ಟ್ ರಚಿಸಲಾಗಿದೆ |
| ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಸ್ಟ್ರೀಮಿಂಗ್ NDJSON ಅನ್ನು ಬಳಸಲಾಗಿದೆ | ಬಳಸಲಾಗಿದೆ `fetch()` ಇದರೊಂದಿಗೆ `ReadableStream` ಮತ್ತು ಸಾಲು-ಸಾಲಿನ JSON ಪಾರ್ಸಿಂಗ್ |
| UI ಅನ್ನು ನೈಜ ಸಮಯದಲ್ಲಿ ನವೀಕರಿಸಲಾಗಿದೆ | ಸಂದೇಶದ ಪ್ರಕಾರಗಳನ್ನು DOM ನವೀಕರಣಗಳಿಗೆ ಮ್ಯಾಪ್ ಮಾಡಲಾಗಿದೆ (ಬ್ಯಾಡ್ಜ್‌ಗಳು, ಪಠ್ಯ, ಮಡಿಸಬಹುದಾದ ಪ್ಯಾನೆಲ್‌ಗಳು) |

---

## ಮುಖ್ಯ ಅಂಶಗಳು

1. ಒಂದು **ಹಂಚಿಕೊಂಡ ಸ್ಥಿರ ಫ್ರಂಟ್ ಎಂಡ್** ಅದೇ ಸ್ಟ್ರೀಮಿಂಗ್ ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಬೆಂಬಲಿಸುವ ಯಾವುದೇ ಬ್ಯಾಕೆಂಡ್‌ನೊಂದಿಗೆ ಕೆಲಸ ಮಾಡಬಲ್ಲದು; ಇದು OpenAI-ಹೊಂದಾಣಿಕೆಯ API ಮಾದರಿಯ ಮೌಲ್ಯವನ್ನು ಮತ್ತಷ್ಟು ದೃಢಪಡಿಸುತ್ತದೆ.
2. **ಹೊಸ ಸಾಲಿನಿಂದ ಬೇರ್ಪಡಿಸಿದ JSON (NDJSON)** ಬ್ರೌಸರ್‌ನೊಂದಿಗೆ ಸಹಜವಾಗಿ ಕೆಲಸ ಮಾಡುವ ಸರಳ ಸ್ಟ್ರೀಮಿಂಗ್ ಸ್ವರೂಪವಾಗಿದೆ `ReadableStream` API.
3. ಈ **Python ರೂಪಾಂತರಕ್ಕೆ** ಅತ್ಯಂತ ಕಡಿಮೆ ಬದಲಾವಣೆಗಳ ಅಗತ್ಯವಿತ್ತು, ಏಕೆಂದರೆ ಅದರಲ್ಲಿ ಈಗಾಗಲೇ FastAPI ಎಂಡ್‌ಪಾಯಿಂಟ್ ಇತ್ತು; JavaScript ಮತ್ತು C# ರೂಪಾಂತರಗಳಿಗೆ ತೆಳುವಾದ HTTP ವ್ರಾಪರ್ ಅಗತ್ಯವಿತ್ತು.
4. UI ಅನ್ನು **ವೆನಿಲ್ಲಾ HTML/CSS/JS** ಆಗಿ ಇರಿಸುವುದರಿಂದ, ಕಾರ್ಯಾಗಾರದಲ್ಲಿ ಕಲಿಯುವವರಿಗೆ ಬಿಲ್ಡ್ ಪರಿಕರಗಳು, ಫ್ರೇಮ್‌ವರ್ಕ್ ಅವಲಂಬನೆಗಳು ಮತ್ತು ಹೆಚ್ಚುವರಿ ಸಂಕೀರ್ಣತೆ ತಪ್ಪುತ್ತವೆ.
5. ಅದೇ ಏಜೆಂಟ್ ಮಾಡ್ಯೂಲ್‌ಗಳನ್ನು (Researcher, Product, Writer, Editor) ಯಾವುದೇ ಬದಲಾವಣೆಯಿಲ್ಲದೆ ಮರುಬಳಕೆ ಮಾಡಲಾಗುತ್ತದೆ; ಸಾರಿಗೆ ಪದರ ಮಾತ್ರ ಬದಲಾಗುತ್ತದೆ.

---

## ಹೆಚ್ಚಿನ ಓದು

| ಸಂಪನ್ಮೂಲ | ಲಿಂಕ್ |
|----------|------|
| MDN: Readable Streams ಬಳಸುವುದು | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI ಸ್ಟ್ಯಾಟಿಕ್ ಫೈಲ್‌ಗಳು | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core ಸ್ಟ್ಯಾಟಿಕ್ ಫೈಲ್‌ಗಳು | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON ನಿರ್ದಿಷ್ಟತೆ | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

ಮುಂದುವರಿಯಿರಿ: [ಭಾಗ 13: ಕಾರ್ಯಾಗಾರ ಪೂರ್ಣಗೊಂಡಿದೆ](part13-workshop-complete.md) ಈ ಕಾರ್ಯಾಗಾರದಲ್ಲಿ ನೀವು ನಿರ್ಮಿಸಿದ ಎಲ್ಲದರ ಸಾರಾಂಶಕ್ಕಾಗಿ.

---

[← ಭಾಗ 11: ಟೂಲ್ ಕಾಲಿಂಗ್](part11-tool-calling.md) | [ಭಾಗ 13: ಕಾರ್ಯಾಗಾರ ಪೂರ್ಣಗೊಂಡಿದೆ →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->