![ಫೌಂಡ್ರಿ ಲೋಕಲ್](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ಭಾಗ 7: Zava ಕ್ರಿಯೇಟಿವ್ ರೈಟರ್ - ಕ್ಯಾಪ್‌ಸ್ಟೋನ್ ಅಪ್ಲಿಕೇಶನ್

> **ಗುರಿ:** ಸ್ಥಳೀಯ ಮಾದರಿಯನ್ನು ಬಳಸಿಕೊಂಡು Zava Retail DIY ಗಾಗಿ ಲೇಖನಗಳನ್ನು ರಚಿಸಲು ನಾಲ್ಕು ವಿಶೇಷ ಏಜೆಂಟ್‌ಗಳು ಸಹಕರಿಸುವ ಬಹು-ಏಜೆಂಟ್ ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಅನ್ವೇಷಿಸಿ.

ಇದು ಕಾರ್ಯಾಗಾರದ **ಕ್ಯಾಪ್‌ಸ್ಟೋನ್ ಪ್ರಯೋಗಾಲಯ** ವಾಗಿದೆ. ನೀವು ಕಲಿತ ಎಲ್ಲವನ್ನೂ ಇದು ಒಟ್ಟುಗೂಡಿಸುತ್ತದೆ - SDK ಏಕೀಕರಣ (ಭಾಗ 3), ಸ್ಥಳೀಯ ಡೇಟಾದಿಂದ ಮಾಹಿತಿ ಹಿಂಪಡೆಯುವಿಕೆ (ಭಾಗ 4), ಏಜೆಂಟ್ ವ್ಯಕ್ತಿತ್ವಗಳು (ಭಾಗ 5), ಮತ್ತು ಬಹು-ಏಜೆಂಟ್ ಸಂಯೋಜನೆ (ಭಾಗ 6) - ಇವೆಲ್ಲವನ್ನೂ ಲಭ್ಯವಿರುವ ಸಂಪೂರ್ಣ ಅಪ್ಲಿಕೇಶನ್ ಆಗಿ **Python**, **JavaScript**, ಮತ್ತು **C#**.

---

## ನೀವು ಏನನ್ನು ಅನ್ವೇಷಿಸುವಿರಿ

| ಪರಿಕಲ್ಪನೆ | Zava Writer ನಲ್ಲಿ ಎಲ್ಲಿ |
|---------|----------------------------|
| ಮಾದರಿ ಸಿದ್ಧತೆ | ಹಂಚಿಕೆಯ ಸಂರಚನೆಯು ಸ್ಥಳೀಯ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ, ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ, ಲೋಡ್ ಮಾಡುತ್ತದೆ |
| RAG-ಶೈಲಿಯ ಮಾಹಿತಿ ಹಿಂಪಡೆಯುವಿಕೆ | ಉತ್ಪನ್ನ ಏಜೆಂಟ್ ಸ್ಥಳೀಯ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಹುಡುಕುತ್ತದೆ |
| ಏಜೆಂಟ್ ವಿಶೇಷೀಕರಣ | ವಿಭಿನ್ನ ಸಿಸ್ಟಂ ಪ್ರಾಂಪ್ಟ್‌ಗಳಿರುವ 4 ಏಜೆಂಟ್‌ಗಳು |
| ಸ್ಟ್ರೀಮಿಂಗ್ ಔಟ್‌ಪುಟ್ | ರೈಟರ್ ನೈಜ ಸಮಯದಲ್ಲಿ ಟೋಕನ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ |
| ರಚನಾತ್ಮಕ ಹಸ್ತಾಂತರಗಳು | ರಿಸರ್ಚರ್ → JSON, ಎಡಿಟರ್ → JSON ನಿರ್ಧಾರ |
| ಪ್ರತಿಕ್ರಿಯೆ ಚಕ್ರಗಳು | ಎಡಿಟರ್ ಗರಿಷ್ಠ ಎರಡು ಪರಿಷ್ಕರಣೆಗಳನ್ನು ಕೋರಬಹುದು |

---

## ವಾಸ್ತುಶಿಲ್ಪ

Zava ಕ್ರಿಯೇಟಿವ್ ರೈಟರ್ **ಮೌಲ್ಯಮಾಪಕ-ಚಾಲಿತ ಪ್ರತಿಕ್ರಿಯೆಯೊಂದಿಗೆ ಅನುಕ್ರಮ ಪೈಪ್‌ಲೈನ್ ಅನ್ನು ಬಳಸುತ್ತದೆ**. ಮೂರು ಭಾಷೆಗಳಲ್ಲಿನ ಎಲ್ಲಾ ಅನುಷ್ಠಾನಗಳು ಒಂದೇ ವಾಸ್ತುಶಿಲ್ಪವನ್ನು ಅನುಸರಿಸುತ್ತವೆ:

![Zava ಕ್ರಿಯೇಟಿವ್ ರೈಟರ್ ವಾಸ್ತುಶಿಲ್ಪ](../../../translated_images/kn/part7-zava-architecture.6abd0d700b667bf6.webp)

### ನಾಲ್ಕು ಏಜೆಂಟ್‌ಗಳು

| ಏಜೆಂಟ್ | ಇನ್‌ಪುಟ್ | ಔಟ್‌ಪುಟ್ | ಉದ್ದೇಶ |
|-------|-------|--------|---------|
| **ರಿಸರ್ಚರ್** | ವಿಷಯ + ಐಚ್ಛಿಕ ಪ್ರತಿಕ್ರಿಯೆ | `{"web": [{url, name, description}, ...]}` | LLM ಮೂಲಕ ಹಿನ್ನೆಲೆ ಸಂಶೋಧನೆ ಸಂಗ್ರಹಿಸುತ್ತದೆ |
| **ಉತ್ಪನ್ನ ಹುಡುಕಾಟ** | ಉತ್ಪನ್ನ ಸಂದರ್ಭ ಸ್ಟ್ರಿಂಗ್ | ಹೊಂದಾಣಿಕೆಯಾಗುವ ಉತ್ಪನ್ನಗಳ ಪಟ್ಟಿ | LLM-ರಚಿಸಿದ ಪ್ರಶ್ನೆಗಳು + ಸ್ಥಳೀಯ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಕೀವರ್ಡ್ ಹುಡುಕಾಟ |
| **ರೈಟರ್** | ಸಂಶೋಧನೆ + ಉತ್ಪನ್ನಗಳು + ಕಾರ್ಯನಿಯೋಜನೆ + ಪ್ರತಿಕ್ರಿಯೆ | ಸ್ಟ್ರೀಮ್ ಆಗುವ ಲೇಖನ ಪಠ್ಯ (ಇಲ್ಲಿ ವಿಭಜಿಸಲಾಗಿದೆ `---`) | ನೈಜ ಸಮಯದಲ್ಲಿ ನಿಯತಕಾಲಿಕ-ಗುಣಮಟ್ಟದ ಲೇಖನವನ್ನು ರಚಿಸುತ್ತದೆ |
| **ಎಡಿಟರ್** | ಲೇಖನ + ರೈಟರ್‌ನ ಸ್ವಯಂ-ಪ್ರತಿಕ್ರಿಯೆ | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | ಗುಣಮಟ್ಟವನ್ನು ಪರಿಶೀಲಿಸಿ, ಅಗತ್ಯವಿದ್ದರೆ ಮರುಪ್ರಯತ್ನ ಆರಂಭಿಸುತ್ತದೆ |

### ಪೈಪ್‌ಲೈನ್ ಹರಿವು

1. **ರಿಸರ್ಚರ್** ವಿಷಯವನ್ನು ಸ್ವೀಕರಿಸಿ, ರಚನಾತ್ಮಕ ಸಂಶೋಧನಾ ಟಿಪ್ಪಣಿಗಳನ್ನು ತಯಾರಿಸುತ್ತದೆ (JSON)
2. **ಉತ್ಪನ್ನ ಹುಡುಕಾಟ** LLM ರಚಿಸಿದ ಹುಡುಕಾಟ ಪದಗಳನ್ನು ಬಳಸಿ ಸ್ಥಳೀಯ ಉತ್ಪನ್ನ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಪ್ರಶ್ನಿಸುತ್ತದೆ
3. **ರೈಟರ್** ಸಂಶೋಧನೆ + ಉತ್ಪನ್ನಗಳು + ಕಾರ್ಯನಿಯೋಜನೆಯನ್ನು ಒಗ್ಗೂಡಿಸಿ ಸ್ಟ್ರೀಮಿಂಗ್ ಲೇಖನವನ್ನು ರಚಿಸುತ್ತದೆ; ನಂತರ ಸ್ವಯಂ-ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸೇರಿಸುತ್ತದೆ `---` ವಿಭಜಕ
4. **ಎಡಿಟರ್** ಲೇಖನವನ್ನು ಪರಿಶೀಲಿಸಿ JSON ತೀರ್ಪನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ:
   - `"accept"` → ಪೈಪ್‌ಲೈನ್ ಪೂರ್ಣಗೊಳ್ಳುತ್ತದೆ
   - `"revise"` → ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ರಿಸರ್ಚರ್ ಮತ್ತು ರೈಟರ್‌ಗೆ ಹಿಂತಿರುಗಿಸಲಾಗುತ್ತದೆ (ಗರಿಷ್ಠ 2 ಮರುಪ್ರಯತ್ನಗಳು)

> **ಮುಖ್ಯ:** ಮಾದರಿಯನ್ನು ಬಳಸಿಕೊಂಡು ರಿಸರ್ಚರ್ ಟಿಪ್ಪಣಿಗಳನ್ನು ರಚಿಸುತ್ತದೆ; ಅದು ವೆಬ್‌ನಲ್ಲಿ ಹುಡುಕುವುದಿಲ್ಲ ಅಥವಾ ಮೂಲಗಳನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ. ಲೇಖನವನ್ನು ಬಳಸುವ ಮೊದಲು ಎಲ್ಲಾ ವಾಸ್ತವಾಂಶಗಳು ಮತ್ತು ಉಲ್ಲೇಖಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಎಡಿಟರ್‌ನ ತೀರ್ಪು ಕೂಡ ಮಾದರಿ ರಚಿಸಿದ್ದು, ಗುಣಮಟ್ಟದ ಖಾತರಿ ನೀಡುವುದಿಲ್ಲ.

ಎಡಿಟರ್ ಅಮಾನ್ಯ JSON ಅಥವಾ ಗುರುತಿಸಲಾಗದ ನಿರ್ಧಾರವನ್ನು ಹಿಂತಿರುಗಿಸಿದರೆ, ಲೇಖನವನ್ನು ಸ್ವೀಕರಿಸಲಾಗಿದೆ ಎಂದು ಪರಿಗಣಿಸುವ ಬದಲು ಪೈಪ್‌ಲೈನ್ ದೋಷವನ್ನು ವರದಿ ಮಾಡುತ್ತದೆ.

---

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- ಪೂರ್ಣಗೊಳಿಸಿ [ಭಾಗ 6: ಬಹು-ಏಜೆಂಟ್ ಕಾರ್ಯಪ್ರವಾಹಗಳು](part6-multi-agent-workflows.md)
- ಬೆಂಬಲಿತ ಸಾಧನ ಮತ್ತು ಸಾಕಷ್ಟು ಡಿಸ್ಕ್ ಸ್ಥಳ `phi-3.5-mini` ಅಗತ್ಯವಿದ್ದರೆ ಮಾದರಿಯನ್ನು ಮಾದರಿ-ಪ್ರೋಗ್ರಾಂಗಳು ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತವೆ
- Python ಸೇವೆಗೆ Python 3.11–3.14; JavaScript‌ಗೆ Node.js 22 ಅಥವಾ ನಂತರದ್ದು; ಅಥವಾ C ಗಾಗಿ .NET 10 SDK#

---

## ಅಭ್ಯಾಸಗಳು

### ಅಭ್ಯಾಸ 1 - Zava ಕ್ರಿಯೇಟಿವ್ ರೈಟರ್ ಅನ್ನು ಚಲಾಯಿಸಿ

ನಿಮ್ಮ ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಚಲಾಯಿಸಿ:

<details>
<summary><strong>🐍 Python - FastAPI ವೆಬ್ ಸೇವೆ</strong></summary>

Python ಆವೃತ್ತಿಯು ಸ್ಥಳೀಯ **ವೆಬ್ ಸೇವೆಯಾಗಿ** REST API ಸಹಿತ ಚಲಿಸುತ್ತದೆ. ಇದು ಕಾರ್ಯಾಗಾರದ ಉದಾಹರಣೆ; ಉತ್ಪಾದನಾ ಬಳಕೆಗೆ ಬಲಪಡಿಸಿದ ಬ್ಯಾಕೆಂಡ್ ಅಲ್ಲ.

**ಸೆಟಪ್ (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**ಸೆಟಪ್ (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**ಚಲಾಯಿಸಿ:**
```bash
uvicorn main:app --reload
```

**ಇನ್ನೊಂದು ಟರ್ಮಿನಲ್‌ನಿಂದ ಪರೀಕ್ಷಿಸಿ (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**ಇನ್ನೊಂದು ಟರ್ಮಿನಲ್‌ನಿಂದ ಪರೀಕ್ಷಿಸಿ (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

ಎಂಡ್‌ಪಾಯಿಂಟ್ ಇದನ್ನು ಘೋಷಿಸುತ್ತದೆ `text/event-stream` ಆದರೆ Server-Sent Events ಬದಲಿಗೆ ಹೊಸ ಸಾಲಿನಿಂದ ಬೇರ್ಪಡಿಸಿದ JSON ಅನ್ನು ನೀಡುತ್ತದೆ. PowerShell ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಬಫರ್ ಮಾಡಬಹುದು. ಎಡಿಟರ್‌ನ ಪರಿಷ್ಕರಣೆಗಳು ಮತ್ತು ಅಂತಿಮ ಮೌಲ್ಯಮಾಪನ ದಾಖಲೆಗಳು ಪ್ರತ್ಯೇಕ JSON ಸಾಲುಗಳಲ್ಲಿ ಕಾಣಿಸುತ್ತವೆ.

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript ಆವೃತ್ತಿಯು **CLI ಅಪ್ಲಿಕೇಶನ್ ಆಗಿ**, ಚಲಿಸಿ, ಏಜೆಂಟ್‌ನ ಪ್ರಗತಿ ಮತ್ತು ಲೇಖನವನ್ನು ನೇರವಾಗಿ ಕನ್ಸೋಲ್‌ನಲ್ಲಿ ಮುದ್ರಿಸುತ್ತದೆ.

**ಸೆಟಪ್:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**ಚಲಾಯಿಸಿ:**
```bash
node main.mjs
```

ನೀವು ಇದನ್ನು ನೋಡುತ್ತೀರಿ:
1. Foundry Local ಮಾದರಿ ಡೌನ್‌ಲೋಡ್ ಮತ್ತು ಲೋಡ್ ಆಗುವ ಸ್ಥಿತಿ
2. ಪ್ರತಿ ಏಜೆಂಟ್ ಸ್ಥಿತಿ ಸಂದೇಶಗಳೊಂದಿಗೆ ಕ್ರಮವಾಗಿ ಕಾರ್ಯಗತಗೊಳ್ಳುವುದು
3. ಲೇಖನವು ನೈಜ ಸಮಯದಲ್ಲಿ ಕನ್ಸೋಲ್‌ಗೆ ಸ್ಟ್ರೀಮ್ ಆಗುವುದು
4. ಎಡಿಟರ್‌ನ ಸ್ವೀಕರಿಸು/ಪರಿಷ್ಕರಿಸು ನಿರ್ಧಾರ

</details>

<details>
<summary><strong>💜 C# - .NET ಕನ್ಸೋಲ್ ಅಪ್ಲಿಕೇಶನ್</strong></summary>

C# ಆವೃತ್ತಿಯು **.NET ಕನ್ಸೋಲ್ ಅಪ್ಲಿಕೇಶನ್ ಆಗಿ** ಅದೇ ಪೈಪ್‌ಲೈನ್ ಮತ್ತು ಸ್ಟ್ರೀಮಿಂಗ್ ಔಟ್‌ಪುಟ್‌ನೊಂದಿಗೆ ಚಲಿಸುತ್ತದೆ.

**ಸೆಟಪ್:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**ಚಲಾಯಿಸಿ:**
```bash
dotnet run
```

JavaScript ಆವೃತ್ತಿಯಂತೆಯೇ ಔಟ್‌ಪುಟ್ ಮಾದರಿ - ಏಜೆಂಟ್ ಸ್ಥಿತಿ ಸಂದೇಶಗಳು, ಸ್ಟ್ರೀಮ್ ಆಗುವ ಲೇಖನ ಮತ್ತು ಎಡಿಟರ್‌ನ ತೀರ್ಪು.

</details>

---

### ಅಭ್ಯಾಸ 2 - ಕೋಡ್ ರಚನೆಯನ್ನು ಅಧ್ಯಯನ ಮಾಡಿ

ಪ್ರತಿ ಭಾಷೆಯ ಅನುಷ್ಠಾನದಲ್ಲೂ ಒಂದೇ ತಾರ್ಕಿಕ ಘಟಕಗಳಿವೆ. ರಚನೆಗಳನ್ನು ಹೋಲಿಸಿ:

**Python** (`src/api/`):
| ಫೈಲ್ | ಉದ್ದೇಶ |
|------|---------|
| `foundry_config.py` | ಹಂಚಿಕೆಯ Foundry Local ನಿರ್ವಾಹಕ, ಮಾದರಿ ಮತ್ತು ಕ್ಲೈಂಟ್ |
| `orchestrator.py` | ಪ್ರತಿಕ್ರಿಯೆ ಚಕ್ರದೊಂದಿಗೆ ಪೈಪ್‌ಲೈನ್ ಸಂಯೋಜನೆ |
| `main.py` | FastAPI ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON ಔಟ್‌ಪುಟ್‌ನೊಂದಿಗೆ LLM-ಆಧಾರಿತ ಸಂಶೋಧನೆ |
| `agents/product/product.py` | LLM-ರಚಿಸಿದ ಪ್ರಶ್ನೆಗಳು + ಕೀವರ್ಡ್ ಹುಡುಕಾಟ |
| `agents/writer/writer.py` | ಸ್ಟ್ರೀಮಿಂಗ್ ಲೇಖನ ರಚನೆ |
| `agents/editor/editor.py` | JSON ಆಧಾರಿತ ಸ್ವೀಕರಿಸು/ಪರಿಷ್ಕರಿಸು ನಿರ್ಧಾರ |

**JavaScript** (`src/javascript/`):
| ಫೈಲ್ | ಉದ್ದೇಶ |
|------|---------|
| `foundryConfig.mjs` | ಹಂಚಿಕೆಯ Foundry Local ಸಂರಚನೆ ಮತ್ತು ಡೌನ್‌ಲೋಡ್ ಸ್ಥಿತಿ |
| `main.mjs` | ಆರ್ಕೆಸ್ಟ್ರೇಟರ್ + CLI ಎಂಟ್ರಿ ಪಾಯಿಂಟ್ |
| `researcher.mjs` | LLM-ಆಧಾರಿತ ಸಂಶೋಧನಾ ಏಜೆಂಟ್ |
| `product.mjs` | LLM ಪ್ರಶ್ನೆ ರಚನೆ + ಕೀವರ್ಡ್ ಹುಡುಕಾಟ |
| `writer.mjs` | ಸ್ಟ್ರೀಮಿಂಗ್ ಲೇಖನ ರಚನೆ (async ಜನರೇಟರ್) |
| `editor.mjs` | JSON ಸ್ವೀಕರಿಸು/ಪರಿಷ್ಕರಿಸು ನಿರ್ಧಾರ |
| `products.mjs` | ಉತ್ಪನ್ನ ಕ್ಯಾಟಲಾಗ್ ಡೇಟಾ |

**C#** (`src/csharp/`):
| ಫೈಲ್ | ಉದ್ದೇಶ |
|------|---------|
| `Program.cs` | ಸಂಪೂರ್ಣ ಪೈಪ್‌ಲೈನ್: ಮಾದರಿ ಲೋಡ್, ಏಜೆಂಟ್‌ಗಳು, ಆರ್ಕೆಸ್ಟ್ರೇಟರ್, ಪ್ರತಿಕ್ರಿಯೆ ಚಕ್ರ |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI ಪ್ಯಾಕೇಜ್‌ಗಳಿರುವ .NET 10 ಪ್ರಾಜೆಕ್ಟ್ |

> **ವಿನ್ಯಾಸ ಟಿಪ್ಪಣಿ:** Python ಪ್ರತಿ ಏಜೆಂಟ್ ಅನ್ನು ಪ್ರತ್ಯೇಕ ಫೈಲ್‌ನಲ್ಲಿ ಇರಿಸುತ್ತದೆ/ಡೈರೆಕ್ಟರಿ (ದೊಡ್ಡ ತಂಡಗಳಿಗೆ ಸೂಕ್ತ). JavaScript ಪ್ರತಿ ಏಜೆಂಟ್‌ಗೆ ಒಂದು ಮಾಡ್ಯೂಲ್ ಬಳಸುತ್ತದೆ (ಮಧ್ಯಮ ಗಾತ್ರದ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳಿಗೆ ಸೂಕ್ತ). C# ಸ್ಥಳೀಯ ಫಂಕ್ಷನ್‌ಗಳೊಂದಿಗೆ ಎಲ್ಲವನ್ನೂ ಒಂದೇ ಫೈಲ್‌ನಲ್ಲಿ ಇರಿಸುತ್ತದೆ (ಸ್ವಯಂಪೂರ್ಣ ಉದಾಹರಣೆಗಳಿಗೆ ಸೂಕ್ತ). ಉತ್ಪಾದನಾ ಬಳಕೆಯಲ್ಲಿ, ನಿಮ್ಮ ತಂಡದ ಸಂಪ್ರದಾಯಗಳಿಗೆ ಹೊಂದುವ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ.

---

### ಅಭ್ಯಾಸ 3 - ಹಂಚಿಕೆಯ ಸಂರಚನೆಯನ್ನು ಪತ್ತೆಹಚ್ಚಿ

ಪೈಪ್‌ಲೈನ್‌ನಲ್ಲಿರುವ ಪ್ರತಿಯೊಂದು ಏಜೆಂಟ್ ಒಂದೇ Foundry Local ಮಾದರಿ ಕ್ಲೈಂಟ್ ಅನ್ನು ಹಂಚಿಕೊಳ್ಳುತ್ತದೆ. ಪ್ರತಿ ಭಾಷೆಯಲ್ಲಿ ಇದನ್ನು ಹೇಗೆ ಹೊಂದಿಸಲಾಗಿದೆ ಎಂಬುದನ್ನು ಅಧ್ಯಯನ ಮಾಡಿ:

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

ಈ ತುಣುಕು ಅಲಿಯಾಸ್ ಹೇಗೆ ಲೋಡ್ ಮಾಡಿದ ಮಾದರಿ ಮತ್ತು ಸ್ಥಳೀಯ HTTP ಕ್ಲೈಂಟ್ ಆಗುತ್ತದೆ ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ. ಎಲ್ಲಾ ಏಜೆಂಟ್‌ಗಳು `client` ಮತ್ತು `model_id`ಅನ್ನು ಆಮದು ಮಾಡಿಕೊಳ್ಳುತ್ತವೆ; ಸಂಪೂರ್ಣ ಫೈಲ್ ಸೆಟಪ್ ವಿಫಲವಾದಾಗಿನ ನಿರ್ವಹಣೆಯನ್ನೂ, ಸ್ಥಗಿತದ ವೇಳೆ ಕ್ಲೈಂಟ್, ಸೇವೆ, ಮಾದರಿ ಮತ್ತು ನಿರ್ವಾಹಕವನ್ನು ಮುಚ್ಚುವುದನ್ನೂ ಒಳಗೊಂಡಿದೆ.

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

ಈ ತುಣುಕು ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸಿ, ಕ್ಲೈಂಟ್ ರಚಿಸುವ ಮೊದಲು ಮಾದರಿಯನ್ನು ಸಿದ್ಧಪಡಿಸುತ್ತದೆ. ಎಲ್ಲಾ ಏಜೆಂಟ್‌ಗಳು `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs ನ ಆರಂಭ</strong></summary>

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

ಏಜೆಂಟ್ ಫಂಕ್ಷನ್‌ಗಳು ಹಂಚಿಕೆಯ `chatClient` ಅನ್ನು ಅದೇ ಫೈಲ್‌ನಲ್ಲಿ ಬಳಸುತ್ತವೆ. ಸಂಪೂರ್ಣ ಮಾದರಿಯು ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆ ಪೂರೈಕೆದಾರರನ್ನೂ ಕಂಡುಹಿಡಿಯುತ್ತದೆ; ಇವು ಹಾರ್ಡ್‌ವೇರ್ ವೇಗವರ್ಧನೆಯನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಬಲ್ಲ ರನ್‌ಟೈಮ್ ಘಟಕಗಳಾಗಿವೆ.

</details>

> **ಪ್ರಮುಖ ಮಾದರಿ:** ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ, ಅಗತ್ಯವಿದ್ದರೆ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ, ವಿನಂತಿಗಳನ್ನು ಕಳುಹಿಸುವ ಮೊದಲು ಲೋಡ್ ಮಾಡಿ. Python ಮಾದರಿಯು ಲೋಡ್ ಆದ ನಂತರ ತನ್ನ ವೆಬ್ ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ; JavaScript ಮತ್ತು C# ಮಾದರಿಗಳು ಮೊದಲು ತಮ್ಮ ಸೇವೆಗಳನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತವೆ. ಪ್ರತಿಯೊಂದೂ ಡೈನಾಮಿಕ್ ಆಗಿ ನಿಯೋಜಿಸಲಾದ ಸೇವಾ URL ಅನ್ನು ಬಳಸುತ್ತದೆ.

---

### ಅಭ್ಯಾಸ 4 - ಪ್ರತಿಕ್ರಿಯೆ ಚಕ್ರವನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ

ಪ್ರತಿಕ್ರಿಯೆ ಚಕ್ರವೇ ಈ ಪೈಪ್‌ಲೈನ್ ಅನ್ನು "ಸ್ಮಾರ್ಟ್" ಆಗಿಸುತ್ತದೆ - ಎಡಿಟರ್ ಕೆಲಸವನ್ನು ಪರಿಷ್ಕರಣೆಗಾಗಿ ಹಿಂತಿರುಗಿಸಬಹುದು. ತರ್ಕವನ್ನು ಪತ್ತೆಹಚ್ಚಿ:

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

**ಪರಿಗಣಿಸಬೇಕಾದ ಪ್ರಶ್ನೆಗಳು:**
- ಮರುಪ್ರಯತ್ನ ಮಿತಿಯನ್ನು 2ಕ್ಕೆ ಏಕೆ ನಿಗದಿಪಡಿಸಲಾಗಿದೆ? ಅದನ್ನು ಹೆಚ್ಚಿಸಿದರೆ ಏನಾಗುತ್ತದೆ?
- ರಿಸರ್ಚರ್‌ಗೆ ಏಕೆ `researchFeedback` ಸಿಗುತ್ತದೆ, ಆದರೆ ರೈಟರ್‌ಗೆ `editorFeedback`?
- ಎಡಿಟರ್ ಯಾವಾಗಲೂ "ಪರಿಷ್ಕರಿಸು" ಎಂದರೆ ಏನಾಗುತ್ತದೆ?

---

### ಅಭ್ಯಾಸ 5 - ಏಜೆಂಟ್ ಅನ್ನು ಬದಲಾಯಿಸಿ

ಒಂದು ಏಜೆಂಟ್‌ನ ನಡವಳಿಕೆಯನ್ನು ಬದಲಾಯಿಸಿ, ಅದು ಪೈಪ್‌ಲೈನ್ ಮೇಲೆ ಹೇಗೆ ಪರಿಣಾಮ ಬೀರುತ್ತದೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ:

| ಬದಲಾವಣೆ | ಏನು ಬದಲಾಯಿಸಬೇಕು |
|-------------|----------------|
| **ಹೆಚ್ಚು ಕಟ್ಟುನಿಟ್ಟಿನ ಎಡಿಟರ್** | ಕನಿಷ್ಠ ಒಂದು ಪರಿಷ್ಕರಣೆಯನ್ನಾದರೂ ಯಾವಾಗಲೂ ಕೋರಲು ಎಡಿಟರ್‌ನ ಸಿಸ್ಟಂ ಪ್ರಾಂಪ್ಟ್ ಅನ್ನು ಬದಲಾಯಿಸಿ |
| **ಉದ್ದವಾದ ಲೇಖನಗಳು** | ರೈಟರ್‌ನ ಪ್ರಾಂಪ್ಟ್‌ನಲ್ಲಿರುವ "800-1000 words" ಅನ್ನು "1500-2000 words" ಎಂದು ಬದಲಾಯಿಸಿ |
| **ಬೇರೆ ಉತ್ಪನ್ನಗಳು** | ಉತ್ಪನ್ನ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಉತ್ಪನ್ನಗಳನ್ನು ಸೇರಿಸಿ ಅಥವಾ ಬದಲಾಯಿಸಿ |
| **ಹೊಸ ಸಂಶೋಧನಾ ವಿಷಯ** | ಡೀಫಾಲ್ಟ್ ಅನ್ನು `researchContext` ಬೇರೆ ವಿಷಯಕ್ಕೆ ಬದಲಾಯಿಸಿ |
| **JSON-ಮಾತ್ರ ರಿಸರ್ಚರ್** | ರಿಸರ್ಚರ್ 3-5 ಬದಲಿಗೆ 10 ಅಂಶಗಳನ್ನು ಹಿಂತಿರುಗಿಸುವಂತೆ ಮಾಡಿ |

> **ಸಲಹೆ:** ಮೂರು ಭಾಷೆಗಳೂ ಒಂದೇ ವಾಸ್ತುಶಿಲ್ಪವನ್ನು ಅನುಷ್ಠಾನಗೊಳಿಸುವುದರಿಂದ, ನಿಮಗೆ ಹೆಚ್ಚು ಪರಿಚಿತವಾದ ಭಾಷೆಯಲ್ಲಿ ಒಂದೇ ಬದಲಾವಣೆಯನ್ನು ಮಾಡಬಹುದು.

---

### ಅಭ್ಯಾಸ 6 - ಐದನೇ ಏಜೆಂಟ್ ಸೇರಿಸಿ

ಹೊಸ ಏಜೆಂಟ್‌ನೊಂದಿಗೆ ಪೈಪ್‌ಲೈನ್ ಅನ್ನು ವಿಸ್ತರಿಸಿ. ಕೆಲವು ಆಲೋಚನೆಗಳು:

| ಏಜೆಂಟ್ | ಪೈಪ್‌ಲೈನ್‌ನಲ್ಲಿ ಎಲ್ಲಿ | ಉದ್ದೇಶ |
|-------|-------------------|---------|
| **ವಾಸ್ತವಾಂಶ ಪರಿಶೀಲಕ** | ರೈಟರ್ ನಂತರ, ಎಡಿಟರ್ ಮೊದಲು | ಸಂಶೋಧನಾ ಡೇಟಾದೊಂದಿಗೆ ಹೇಳಿಕೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ |
| **SEO ಆಪ್ಟಿಮೈಜರ್** | ಎಡಿಟರ್ ಸ್ವೀಕರಿಸಿದ ನಂತರ | ಮೆಟಾ ವಿವರಣೆ, ಕೀವರ್ಡ್‌ಗಳು, ಸ್ಲಗ್ ಸೇರಿಸಿ |
| **ಚಿತ್ರಕಾರ** | ಎಡಿಟರ್ ಸ್ವೀಕರಿಸಿದ ನಂತರ | ಲೇಖನಕ್ಕಾಗಿ ಚಿತ್ರ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ರಚಿಸಿ |
| **ಅನುವಾದಕ** | ಎಡಿಟರ್ ಸ್ವೀಕರಿಸಿದ ನಂತರ | ಲೇಖನವನ್ನು ಮತ್ತೊಂದು ಭಾಷೆಗೆ ಅನುವಾದಿಸಿ |

**ಹಂತಗಳು:**
1. ಏಜೆಂಟ್‌ನ ಸಿಸ್ಟಂ ಪ್ರಾಂಪ್ಟ್ ಬರೆಯಿರಿ
2. ಏಜೆಂಟ್ ಫಂಕ್ಷನ್ ರಚಿಸಿ (ನಿಮ್ಮ ಭಾಷೆಯಲ್ಲಿರುವ ಅಸ್ತಿತ್ವದಲ್ಲಿನ ಮಾದರಿಗೆ ಹೊಂದುವಂತೆ)
3. ಸರಿಯಾದ ಹಂತದಲ್ಲಿ ಅದನ್ನು ಆರ್ಕೆಸ್ಟ್ರೇಟರ್‌ಗೆ ಸೇರಿಸಿ
4. ಔಟ್‌ಪುಟ್ ಲಾಗಿಂಗ್ ಅನ್ನು/ಹೊಸ ಏಜೆಂಟ್‌ನ ಕೊಡುಗೆಯನ್ನು ತೋರಿಸುವಂತೆ ನವೀಕರಿಸಿ

---

## Foundry Local ಮತ್ತು ಏಜೆಂಟ್‌ಗಳು ಒಟ್ಟಿಗೆ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ

ಈ ಅಪ್ಲಿಕೇಶನ್ ವಿಶೇಷ ಏಜೆಂಟ್‌ಗಳನ್ನು ರಚಿಸಲು ಸಾಮಾನ್ಯ ಚಾಟ್ ಕರೆಗಳು ಮತ್ತು ಕೇಂದ್ರೀಕೃತ ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಬಳಸುತ್ತದೆ. ಸಂಯೋಜನೆಯನ್ನು ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಬರೆಯಲಾಗಿದೆ; ಇದನ್ನು ಏಜೆಂಟ್ ಫ್ರೇಮ್‌ವರ್ಕ್ ಒದಗಿಸುವುದಿಲ್ಲ:

| ಪದರ | ಘಟಕ | ಪಾತ್ರ |
|-------|-----------|------|
| **ರನ್‌ಟೈಮ್** | Foundry Local | ಮಾದರಿಯನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ, ನಿರ್ವಹಿಸುತ್ತದೆ ಮತ್ತು ಒದಗಿಸುತ್ತದೆ |
| **ಕ್ಲೈಂಟ್** | OpenAI SDK | ಸ್ಥಳೀಯ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಚಾಟ್ ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಗಳನ್ನು ಕಳುಹಿಸುತ್ತದೆ |
| **ಏಜೆಂಟ್** | ಸಿಸ್ಟಂ ಪ್ರಾಂಪ್ಟ್ + ಚಾಟ್ ಕರೆ | ಕೇಂದ್ರೀಕೃತ ಸೂಚನೆಗಳ ಮೂಲಕ ವಿಶೇಷ ನಡವಳಿಕೆ |
| **ಆರ್ಕೆಸ್ಟ್ರೇಟರ್** | ಪೈಪ್‌ಲೈನ್ ಸಂಯೋಜಕ | ಡೇಟಾ ಹರಿವು, ಅನುಕ್ರಮ ಮತ್ತು ಪ್ರತಿಕ್ರಿಯೆ ಚಕ್ರಗಳನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ |

ಮುಖ್ಯ ಒಳನೋಟ: ಇದೇ ವ್ಯಾಪಕ ಸಂಯೋಜನಾ ಆಲೋಚನೆಗಳನ್ನು ಸ್ಥಳೀಯ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನೊಂದಿಗೆ ಬಳಸಬಹುದು. ಮಾದರಿಯ ಸಾಮರ್ಥ್ಯಗಳು, ಔಟ್‌ಪುಟ್ ಗುಣಮಟ್ಟ ಮತ್ತು ಬೆಂಬಲಿತ APIಗಳು ಕ್ಲೌಡ್ ಸೇವೆಗಿಂತ ಭಿನ್ನವಾಗಿರಬಹುದು. ಫ್ರೇಮ್‌ವರ್ಕ್ ಆಧಾರಿತ ಪ್ರತ್ಯೇಕ ವಿಧಾನಕ್ಕಾಗಿ, ನೋಡಿ [Microsoft Agent Framework ಜೊತೆಗೆ Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## ಮುಖ್ಯ ಅಂಶಗಳು

| ಪರಿಕಲ್ಪನೆ | ನೀವು ಕಲಿತದ್ದು |
|---------|-----------------|
| ಅಪ್ಲಿಕೇಶನ್ ವಾಸ್ತುಶಿಲ್ಪ | ಹಂಚಿಕೆಯ ಸಂರಚನೆ ಮತ್ತು ಪ್ರತ್ಯೇಕ ಏಜೆಂಟ್‌ಗಳೊಂದಿಗೆ ಬಹು-ಏಜೆಂಟ್ ಉದಾಹರಣೆಯನ್ನು ಹೇಗೆ ರೂಪಿಸುವುದು |
| ಮಾದರಿ ಸಿದ್ಧತೆ | ಮಾದರಿಯನ್ನು ಹೇಗೆ ಆಯ್ಕೆಮಾಡುವುದು, ಕ್ಯಾಶ್ ಮಾಡುವುದು, ಲೋಡ್ ಮಾಡುವುದು ಮತ್ತು ಸಂಪರ್ಕಿಸುವುದು |
| ಏಜೆಂಟ್ ವಿಶೇಷೀಕರಣ | 4 ಏಜೆಂಟ್‌ಗಳ ಪ್ರತಿಯೊಂದಕ್ಕೂ ಕೇಂದ್ರೀಕೃತ ಸೂಚನೆಗಳು ಮತ್ತು ನಿರ್ದಿಷ್ಟ ಔಟ್‌ಪುಟ್ ಸ್ವರೂಪವಿದೆ |
| ಸ್ಟ್ರೀಮಿಂಗ್ ರಚನೆ | ರೈಟರ್ ನೈಜ ಸಮಯದಲ್ಲಿ ಟೋಕನ್‌ಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ; ಇದರಿಂದ ಪ್ರತಿಕ್ರಿಯಾಶೀಲ UIಗಳು ಸಾಧ್ಯವಾಗುತ್ತವೆ |
| ಪ್ರತಿಕ್ರಿಯೆ ಚಕ್ರಗಳು | ಎಡಿಟರ್ ಆಧಾರಿತ ಮರುಪ್ರಯತ್ನ ಪರಿಷ್ಕರಣೆಗಳನ್ನು ಕೋರಬಹುದು; ಆದರೆ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಇನ್ನೂ ಪರಿಶೀಲಿಸಬೇಕು |
| ಭಾಷೆಗಳಾದ್ಯಂತದ ಮಾದರಿಗಳು | ಅದೇ ವಾಸ್ತುಶಿಲ್ಪ Python, JavaScript ಮತ್ತು C ನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ# |
| ಸ್ಥಳೀಯ API | ಸ್ಥಳೀಯ ಇನ್‌ಫರೆನ್ಸ್‌ಗಾಗಿ Foundry Local OpenAI-ಹೊಂದಾಣಿಕೆಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಒದಗಿಸುತ್ತದೆ |

---

## ಮುಂದಿನ ಹಂತ

ಮುಂದುವರಿಯಿರಿ [ಭಾಗ 8: ಮೌಲ್ಯಮಾಪನ-ನೇತೃತ್ವದ ಅಭಿವೃದ್ಧಿ](part8-evaluation-led-development.md) ಗೋಲ್ಡನ್ ಡೇಟಾಸೆಟ್‌ಗಳು, ನಿಯಮ-ಆಧಾರಿತ ಪರಿಶೀಲನೆಗಳು ಮತ್ತು LLM-ನ್ಯಾಯಾಧೀಶ ಅಂಕಗಳಿಕೆಯನ್ನು ಬಳಸಿ ನಿಮ್ಮ ಏಜೆಂಟ್‌ಗಳಿಗಾಗಿ ವ್ಯವಸ್ಥಿತ ಮೌಲ್ಯಮಾಪನ ಚೌಕಟ್ಟನ್ನು ನಿರ್ಮಿಸಲು.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->