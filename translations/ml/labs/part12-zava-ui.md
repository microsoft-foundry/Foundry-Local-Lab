![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ഭാഗം 12: Zava Creative Writer-നായി ഒരു വെബ് UI നിർമ്മിക്കൽ

> **ലക്ഷ്യം:** Zava Creative Writer-ലേക്ക് ബ്രൗസർ അധിഷ്ഠിത ഫ്രണ്ട് എൻഡ് ചേർക്കുക. അങ്ങനെ ലൈവ് ഏജന്റ് സ്റ്റാറ്റസ് ബാഡ്ജുകളും സ്ട്രീം ചെയ്യുന്ന ലേഖന വാചകവും സഹിതം മൾട്ടി-ഏജന്റ് പൈപ്പ്‌ലൈൻ തത്സമയം പ്രവർത്തിക്കുന്നത് കാണാനാകും; ഇതെല്ലാം ഒരൊറ്റ ലോക്കൽ വെബ് സെർവറിൽ നിന്നാണ് ലഭ്യമാകുന്നത്.

ഭാഗം [7-ൽ](part7-zava-creative-writer.md) നിങ്ങൾ Zava Creative Writer-നെ **CLI ആപ്ലിക്കേഷനായി** (JavaScript, C##) ആയും **ഹെഡ്‌ലെസ് API-യായും** (Python)പര്യവേക്ഷണം ചെയ്തു. ഈ ലാബിൽ, ടെർമിനലിനു പകരം ബ്രൗസറിലൂടെ ഉപയോക്താക്കൾക്ക് പൈപ്പ്‌ലൈനുമായി സംവദിക്കാനാകുന്ന വിധത്തിൽ പങ്കിട്ട **വാനില HTML/CSS/JavaScript** ഫ്രണ്ട് എൻഡ് ഓരോ ബാക്കെൻഡുമായും ബന്ധിപ്പിക്കും.

---

## നിങ്ങൾ പഠിക്കുന്നത്

| ലക്ഷ്യം | വിവരണം |
|-----------|-------------|
| ഒരു ബാക്കെൻഡിൽ നിന്ന് സ്റ്റാറ്റിക് ഫയലുകൾ ലഭ്യമാക്കുക | നിങ്ങളുടെ API റൂട്ടിനൊപ്പം ഒരു HTML/CSS/JS ഡയറക്ടറി മൗണ്ട് ചെയ്യുക |
| ബ്രൗസറിൽ സ്ട്രീമിംഗ് NDJSON ഉപയോഗിക്കുക | Fetch API ഉപയോഗിച്ച് `ReadableStream` ന്യൂലൈൻ-ഡിലിമിറ്റഡ് JSON വായിക്കുക |
| സ്ട്രീമിംഗ് സന്ദേശങ്ങൾ | ബാക്കെൻഡുകളിലെ പുരോഗതി സന്ദേശങ്ങളും അവയ്ക്കിടയിലെ അറിയാവുന്ന വ്യത്യാസങ്ങളും താരതമ്യം ചെയ്യുക |
| ക്രമേണയുള്ള UI അപ്‌ഡേറ്റുകൾ | ഏജന്റ് സ്റ്റാറ്റസ് ബാഡ്ജുകൾ അപ്‌ഡേറ്റ് ചെയ്യുകയും ലേഖന വാചകം ഓരോ ടോക്കണായി സ്ട്രീം ചെയ്യുകയും ചെയ്യുക |
| ഒരു CLI ആപ്പിലേക്ക് HTTP ലെയർ ചേർക്കുക | നിലവിലുള്ള ഓർക്കസ്‌ട്രേറ്റർ ലോജിക്കിനെ Express-ശൈലിയിലുള്ള സെർവറിൽ പൊതിയുക (JS) അല്ലെങ്കിൽ ASP.NET Core മിനിമൽ API (C##) |

---

## ആർക്കിടെക്ചർ

UI എന്നത് സ്റ്റാറ്റിക് ഫയലുകളുടെ ഒരൊറ്റ കൂട്ടമാണ് (`index.html`, `style.css`, `app.js`) മൂന്ന് ബാക്കെൻഡുകളും പങ്കിടുന്നത്. ഓരോ ബാക്കെൻഡും ഒരേ രണ്ട് റൂട്ടുകൾ നൽകുന്നു:

![Zava UI ആർക്കിടെക്ചർ — മൂന്ന് ബാക്കെൻഡുകൾക്കായി പങ്കിട്ട ഫ്രണ്ട് എൻഡ്](../../../images/part12-architecture.svg)

| റൂട്ട് | രീതി | ഉദ്ദേശ്യം |
|-------|--------|---------|
| `/` | GET | സ്റ്റാറ്റിക് UI നൽകുന്നു |
| `/api/article` | POST | മൾട്ടി-ഏജന്റ് പൈപ്പ്‌ലൈൻ പ്രവർത്തിപ്പിക്കുകയും പുരോഗതി സന്ദേശങ്ങൾ സ്ട്രീം ചെയ്യുകയും ചെയ്യുന്നു |

ഫ്രണ്ട് എൻഡ് JSON ബോഡി അയച്ച് പ്രതികരണം ന്യൂലൈൻ-ഡിലിമിറ്റഡ് JSON ആയി വായിക്കുന്നു (NDJSON). ഇത് ഒബ്‌ജക്റ്റ് ലൈനുകൾ `type` ഫീൽഡ് ഉപയോഗിച്ച് പ്രോസസ്സ് ചെയ്ത് ശരിയായ പാനൽ അപ്‌ഡേറ്റ് ചെയ്യുകയും മറ്റ് JSON ലൈനുകൾ അവഗണിക്കുകയും ചെയ്യുന്നു:

അഭ്യർത്ഥന ബോഡിയിൽ `research`, `products`യും `assignment` സ്ട്രിംഗ് ഫീൽഡുകളുമുണ്ട്. ബാക്കെൻഡുകൾ പ്രതികരണ മീഡിയ ടൈപ്പ് `text/event-stream`ആയി സജ്ജമാക്കുന്നുണ്ടെങ്കിലും, അവ Server-Sent Events ഫ്രെയിമിംഗ് ഉപയോഗിക്കുന്നില്ല (`data:` ലൈനുകളും ശൂന്യമായ ലൈൻ ഡിലിമിറ്ററുകളും).

Python ബാക്കെൻഡ് ഓരോ പുരോഗതി സന്ദേശവും അന്തിമ മൂല്യനിർണ്ണയ അറേയും ഓരോന്നും പ്രത്യേകം JSON ലൈനായി നൽകുന്നു. മൂന്ന് ബാക്കെൻഡുകളും ഒരേ രീതിയിൽ പ്രവർത്തിക്കുന്നുവെന്ന് സ്ഥിരീകരിച്ചിട്ടില്ല.

| സന്ദേശ തരം | അർത്ഥം |
|-------------|---------|
| `message` | സ്റ്റാറ്റസ് അപ്‌ഡേറ്റ് (ഉദാ. "ഗവേഷക ഏജന്റ് ടാസ്‌ക് ആരംഭിക്കുന്നു...") |
| `researcher` | ഗവേഷണ ഫലങ്ങൾ തയ്യാറായി |
| `marketing` | ഉൽപ്പന്ന തിരയൽ ഫലങ്ങൾ തയ്യാറായി |
| `writer` | Writer ആരംഭിച്ചു അല്ലെങ്കിൽ പൂർത്തിയാക്കി (ഇതിൽ `{ start: true }` അല്ലെങ്കിൽ `{ complete: true }`) |
| `partial` | Writer-ൽ നിന്ന് സ്ട്രീം ചെയ്യുന്ന ഒരൊറ്റ ടോക്കൺ (ഇതിൽ `{ text: "..." }`) |
| `editor` | Editor-ന്റെ വിധി തയ്യാറായി |
| `error` | എന്തോ തെറ്റായി |

![ബ്രൗസറിലെ സന്ദേശ തരം റൂട്ടിംഗ്](../../../images/part12-message-types.svg)

![സ്ട്രീമിംഗ് ക്രമം — ബ്രൗസറും ബാക്കെൻഡും തമ്മിലുള്ള ആശയവിനിമയം](../../../images/part12-streaming-sequence.svg)

---

## മുൻവ്യവസ്ഥകൾ

- പൂർത്തിയാക്കുക [ഭാഗം 7: Zava Creative Writer](part7-zava-creative-writer.md)
- പിന്തുണയ്ക്കുന്ന Foundry Local പ്ലാറ്റ്‌ഫോം: Windows 11, പതിപ്പ് 24H2 (ബിൽഡ് 26100) അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ്, അല്ലെങ്കിൽ macOS/പിന്തുണയ്ക്കുന്ന ആർക്കിടെക്ചറിലുള്ള Linux. കാണുക [Foundry Local SDK റഫറൻസ്](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) പ്ലാറ്റ്‌ഫോം വിശദാംശങ്ങൾക്ക്.
- നിങ്ങൾ പ്രവർത്തിപ്പിക്കാൻ ഉദ്ദേശിക്കുന്ന ബാക്കെൻഡിനുള്ള റൺടൈം: **Python 3.11–3.14**, **Node.js 22 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ്**, അല്ലെങ്കിൽ **.NET 10 SDK**.
- ഇന്റർനെറ്റ് ആക്‌സസും ആദ്യ റണ്ണിനാവശ്യമായ മതിയായ ഡിസ്ക് സ്ഥലവും. ഓരോ ബാക്കെൻഡും SDK ഉപയോഗിച്ച് ഡൗൺലോഡ് ചെയ്യുന്നു `phi-3.5-mini` അത് ഇതിനകം കാഷെയിൽ ഇല്ലെങ്കിൽ; Foundry Local CLI ഇൻസ്റ്റാൾ ചെയ്യുകയോ മോഡൽ മുൻകൂട്ടി ഡൗൺലോഡ് ചെയ്യുകയോ ആവശ്യമില്ല.
- ആധുനിക വെബ് ബ്രൗസർ (Chrome, Edge, Firefox, അല്ലെങ്കിൽ Safari)

---

## പങ്കിട്ട UI

ഏതെങ്കിലും ബാക്കെൻഡ് കോഡ് മാറ്റുന്നതിന് മുമ്പ്, മൂന്ന് ഭാഷാ ട്രാക്കുകളും ഉപയോഗിക്കുന്ന ഫ്രണ്ട് എൻഡ് പര്യവേക്ഷണം ചെയ്യുക. ഫയലുകൾ ഇവിടെ ഉണ്ട് `zava-creative-writer-local/ui/`:

| ഫയൽ | ഉദ്ദേശ്യം |
|------|---------|
| `index.html` | പേജ് ലേഔട്ട്: ഇൻപുട്ട് ഫോം, ഏജന്റ് സ്റ്റാറ്റസ് ബാഡ്ജുകൾ, ലേഖന ഔട്ട്‌പുട്ട് ഏരിയ, വികസിപ്പിച്ച് ചുരുക്കാവുന്ന വിശദാംശ പാനലുകൾ |
| `style.css` | സ്റ്റാറ്റസ്-ബാഡ്ജ് നിറങ്ങളുടെ അവസ്ഥകളോടുകൂടിയ ലളിതമായ സ്റ്റൈലിംഗ് (കാത്തിരിക്കുന്നു, പ്രവർത്തിക്കുന്നു, പൂർത്തിയായി, പിശക്) |
| `app.js` | Fetch കോൾ, `ReadableStream` ലൈൻ റീഡർ, DOM അപ്‌ഡേറ്റ് ലോജിക് |

> **സൂചന:** തുറക്കുക `index.html` ലേഔട്ട് പ്രിവ്യൂ ചെയ്യാൻ നേരിട്ട് നിങ്ങളുടെ ബ്രൗസറിൽ. ബാക്കെൻഡ് ഇല്ലാത്തതിനാൽ ഒന്നും പ്രവർത്തിക്കില്ലെങ്കിലും, ഘടന കാണാനാകും.

### സ്ട്രീം റീഡർ എങ്ങനെ പ്രവർത്തിക്കുന്നു

ഇതിൽ നിന്നുള്ള താഴെക്കൊടുത്തിരിക്കുന്ന ഭാഗം `app.js` പ്രതികരണ ബോഡി ഓരോ ചങ്കായി വായിച്ച് ന്യൂലൈൻ അതിരുകളിൽ വിഭജിക്കുന്നു:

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

പാഴ്‌സ് ചെയ്ത ഓരോ സന്ദേശവും അയക്കുന്നത് `handleMessage()`-ലേക്കാണ്; അത് `msg.type`അനുസരിച്ച് ബന്ധപ്പെട്ട DOM ഘടകം അപ്‌ഡേറ്റ് ചെയ്യുന്നു. ബാക്കി ബഫർ സ്ട്രീം അവസാനിച്ചശേഷം എങ്ങനെ കൈകാര്യം ചെയ്യുന്നുവെന്ന് കാണാൻ `app.js` -ലെ മുഴുവൻ ഫംഗ്ഷൻ വായിക്കുക.

---

## വ്യായാമങ്ങൾ

### വ്യായാമം 1: UI സഹിതം Python ബാക്കെൻഡ് പ്രവർത്തിപ്പിക്കുക

Python (FastAPI) വേരിയന്റിന് ഇതിനകം സ്ട്രീമിംഗ് API എൻഡ്‌പോയിന്റുണ്ട്. മാറ്റേണ്ടത് `ui/` ഫോൾഡറിനെ സ്റ്റാറ്റിക് ഫയലുകളായി മൗണ്ട് ചെയ്യുക മാത്രമാണ്.

**1.1** Python API ഡയറക്ടറിയിലേക്ക് പോയി ഡിപെൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്യുക:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** സെർവർ ആരംഭിക്കുക:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** നിങ്ങളുടെ ബ്രൗസറിൽ തുറക്കുക `http://localhost:8000`. മൂന്ന് ടെക്സ്റ്റ് ഫീൽഡുകളും "Generate Article" ബട്ടണുമുള്ള Zava Creative Writer UI കാണണം.

**1.4** ക്ലിക്ക് ചെയ്യുക **Generate Article** സ്ഥിരസ്ഥിതി മൂല്യങ്ങൾ ഉപയോഗിച്ച്. ഔട്ട്‌പുട്ട് പാനലിൽ ഏജന്റ് സ്റ്റാറ്റസ് മാറ്റങ്ങളും ലേഖന വാചകവും കാണുക. Editor ഒരു തിരുത്തൽ ആവശ്യപ്പെട്ടാൽ, Writer-ഉം Editor-ഉം വീണ്ടും പ്രവർത്തിക്കും.

Editor അസാധുവായ JSON നൽകുകയോ തിരിച്ചറിയാത്ത തീരുമാനം എടുക്കുകയോ ചെയ്താൽ, ലേഖനം അംഗീകരിച്ചതായി കരുതുന്നതിനു പകരം ബാക്കെൻഡ് ഒരു പിശക് അയയ്ക്കും.

> **ട്രബിൾഷൂട്ടിംഗ്:** പേജ് UI-ക്ക് പകരം JSON പ്രതികരണം കാണിക്കുന്നുവെങ്കിൽ, സ്റ്റാറ്റിക് ഫയലുകൾ മൗണ്ട് ചെയ്യുന്ന പുതുക്കിയ `main.py` ആണ് നിങ്ങൾ പ്രവർത്തിപ്പിക്കുന്നതെന്ന് ഉറപ്പാക്കുക. ഈ `/api/article` എൻഡ്‌പോയിന്റ് അതിന്റെ യഥാർത്ഥ പാതയിൽ തുടർന്നും പ്രവർത്തിക്കും; സ്റ്റാറ്റിക് ഫയൽ മൗണ്ട് മറ്റെല്ലാ റൂട്ടുകളിലും UI നൽകും.

**ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു:** പുതുക്കിയ `main.py` താഴെ ഒരൊറ്റ വരി ചേർക്കുന്നു:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

ഇത് എല്ലാ ഫയലുകളും `zava-creative-writer-local/ui/` -ൽ നിന്ന് സ്റ്റാറ്റിക് അസറ്റായി നൽകുന്നു; `index.html` ആണ് ഡിഫോൾട്ട് ഡോക്യുമെന്റ്. ഈ `/api/article` POST റൂട്ട് സ്റ്റാറ്റിക് മൗണ്ടിന് മുമ്പ് രജിസ്റ്റർ ചെയ്യുന്നതിനാൽ, അതിനാണ് മുൻഗണന.

---

### വ്യായാമം 2: JavaScript വേരിയന്റിലേക്ക് വെബ് സെർവർ ചേർക്കുക

JavaScript വേരിയന്റ് നിലവിൽ ഒരു CLI ആപ്ലിക്കേഷനാണ് (`main.mjs`). ഒരു പുതിയ ഫയൽ, `server.mjs`അതേ ഏജന്റ് മൊഡ്യൂളുകളെ HTTP സെർവറിന് പിന്നിൽ പൊതിഞ്ഞ് പങ്കിട്ട UI നൽകുന്നു.

**2.1** JavaScript ഡയറക്ടറിയിലേക്ക് പോയി ഡിപെൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്യുക:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** വെബ് സെർവർ ആരംഭിക്കുക:

```bash
node server.mjs
```

```powershell
node server.mjs
```

ഇങ്ങനെ കാണണം:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** നിങ്ങളുടെ ബ്രൗസറിൽ തുറന്ന് ക്ലിക്ക് ചെയ്യുക `http://localhost:3000` -ൽ **Generate Article**. JavaScript ബാക്കെൻഡ് അതേ UI നൽകുന്നു; അതിന്റെ സ്റ്റാറ്റസ് സന്ദേശങ്ങൾ Python ബാക്കെൻഡുമായി താരതമ്യം ചെയ്യുക.

**കോഡ് പഠിക്കുക:** തുറക്കുക `server.mjs` പ്രധാന പാറ്റേണുകൾ ശ്രദ്ധിക്കുക:

- **സ്റ്റാറ്റിക് ഫയൽ സെർവിംഗ്** Node.js-ൽ അന്തർനിർമ്മിതമായ `http`, `fs`യും `path` മൊഡ്യൂളുകളും ഉപയോഗിക്കുന്നു; ബാഹ്യ ഫ്രെയിംവർക്ക് ആവശ്യമില്ല.
- **പാത്ത്-ട്രാവേഴ്‌സൽ സംരക്ഷണം** അഭ്യർത്ഥിച്ച പാത്ത് നോർമലൈസ് ചെയ്ത് അത് `ui/` ഡയറക്ടറിക്കുള്ളിൽ തന്നെയാണെന്ന് ഉറപ്പാക്കുന്നു.
- **NDJSON സ്ട്രീമിംഗ്** ഓരോ ഒബ്‌ജക്റ്റും സീരിയലൈസ് ചെയ്യുകയും ആന്തരിക ന്യൂലൈനുകൾ നീക്കുകയും അവസാനം ഒരു ന്യൂലൈൻ ചേർക്കുകയും ചെയ്യുന്ന `sendLine()` ഹെൽപ്പർ ഉപയോഗിക്കുന്നു.
- **ഏജന്റ് ഓർക്കസ്‌ട്രേഷൻ** നിലവിലുള്ള `researcher.mjs`, `product.mjs`, `writer.mjs`, `editor.mjs` മൊഡ്യൂളുകൾ മാറ്റമില്ലാതെ വീണ്ടും ഉപയോഗിക്കുന്നു.

<details>
<summary>server.mjs-ലെ പ്രധാന കോഡ് ഭാഗം</summary>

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

### വ്യായാമം 3: C# വേരിയന്റിലേക്ക് ഒരു മിനിമൽ API ചേർക്കുക# വേരിയന്റ്

C## വേരിയന്റ് നിലവിൽ ഒരു കൺസോൾ ആപ്ലിക്കേഷനാണ്. ഒരു പുതിയ പ്രോജക്റ്റ്, `csharp-web`ASP.NET Core മിനിമൽ API-കൾ ഉപയോഗിച്ച് അതേ പൈപ്പ്‌ലൈനിനെ വെബ് സേവനമായി ലഭ്യമാക്കുന്നു.

**3.1** C## വെബ് പ്രോജക്റ്റിലേക്ക് പോയി പാക്കേജുകൾ പുനഃസ്ഥാപിക്കുക:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** വെബ് സെർവർ പ്രവർത്തിപ്പിക്കുക:

```bash
dotnet run
```

```powershell
dotnet run
```

ഇങ്ങനെ കാണണം:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** നിങ്ങളുടെ ബ്രൗസറിൽ തുറന്ന് ക്ലിക്ക് ചെയ്യുക `http://localhost:5000` -ൽ **Generate Article**.

**കോഡ് പഠിക്കുക:** തുറക്കുക `Program.cs` ഡയറക്ടറിയിലുള്ള `csharp-web` പ്രധാന കാര്യങ്ങൾ ശ്രദ്ധിക്കുക:

- പ്രോജക്റ്റ് ഫയൽ ഉപയോഗിക്കുന്നത് `Microsoft.NET.Sdk.Web` -ന് പകരമാണ് `Microsoft.NET.Sdk`, ഇത് ASP.NET Core പിന്തുണ ചേർക്കുന്നു.
- സ്റ്റാറ്റിക് ഫയലുകൾ നൽകുന്നത് `UseDefaultFiles` ഉം `UseStaticFiles` ഉം വഴിയാണ്; ഇവ പങ്കിട്ട `ui/` ഡയറക്ടറിയിലേക്ക് ചൂണ്ടുന്നു.
- ഈ `/api/article` എൻഡ്‌പോയിന്റ് NDJSON ലൈനുകൾ നേരിട്ട് `HttpContext.Response` -ലേക്ക് എഴുതുകയും തത്സമയ സ്ട്രീമിംഗിനായി ഓരോ ലൈനിനുശേഷവും flush ചെയ്യുകയും ചെയ്യുന്നു.
- ഏജന്റ് ലോജിക് മുഴുവനും (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) കൺസോൾ പതിപ്പിലേതുപോലെ തന്നെയാണ്.

<details>
<summary>csharp-web-ലെ പ്രധാന കോഡ് ഭാഗം/Program.cs</summary>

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

### വ്യായാമം 4: ഏജന്റ് സ്റ്റാറ്റസ് ബാഡ്ജുകൾ പര്യവേക്ഷണം ചെയ്യുക

ഇപ്പോൾ UI പര്യവേക്ഷണം ചെയ്തതിനാൽ, ഫ്രണ്ട് എൻഡ് സ്റ്റാറ്റസ് ബാഡ്ജുകൾ എങ്ങനെ അപ്‌ഡേറ്റ് ചെയ്യുന്നുവെന്ന് നോക്കുക. യഥാർത്ഥ പുരോഗതി ബാക്കെൻഡ്, മോഡൽ, സ്ട്രീം എന്നിവ വിജയകരമായി പൂർത്തിയാകുന്നതിനെ ആശ്രയിച്ചിരിക്കുന്നു.

**4.1** തുറക്കുക `zava-creative-writer-local/ui/app.js` നിങ്ങളുടെ എഡിറ്ററിൽ.

**4.2** കണ്ടെത്തുക `handleMessage()` ഫംഗ്ഷൻ. സന്ദേശ തരങ്ങളെ അത് എങ്ങനെ DOM അപ്‌ഡേറ്റുകളിലേക്ക് മാപ്പ് ചെയ്യുന്നു എന്ന് ശ്രദ്ധിക്കുക:

| സന്ദേശ തരം | UI നടപടി |
|-------------|-----------|
| `message` "researcher" അടങ്ങുന്നത് | Researcher ബാഡ്ജ് "Running" ആയി സജ്ജമാക്കുന്നു |
| `researcher` | Researcher ബാഡ്ജ് "Done" ആക്കി Research Results പാനലിൽ ഫലങ്ങൾ നിറയ്ക്കുന്നു |
| `marketing` | Product Search ബാഡ്ജ് "Done" ആക്കി Product Matches പാനലിൽ ഫലങ്ങൾ നിറയ്ക്കുന്നു |
| `writer` ഉള്ളത് `data.start` | Writer ബാഡ്ജ് "Running" ആക്കി ലേഖന ഔട്ട്‌പുട്ട് മായ്ക്കുന്നു |
| `partial` | ലേഖന ഔട്ട്‌പുട്ടിലേക്ക് ടോക്കൺ വാചകം ചേർക്കുന്നു |
| `writer` ഉള്ളത് `data.complete` | Writer ബാഡ്ജ് "Done" ആക്കുന്നു |
| `editor` | Editor ബാഡ്ജ് "Done" ആക്കി Editor Feedback പാനലിൽ വിവരങ്ങൾ നിറയ്ക്കുന്നു |

**4.3** ഓരോ ഏജന്റും സൃഷ്ടിച്ച അസംസ്‌കൃത JSON പരിശോധിക്കാൻ ലേഖനത്തിന് താഴെയുള്ള "Research Results", "Product Matches", "Editor Feedback" പാനലുകൾ തുറക്കുക.

---

### വ്യായാമം 5: UI ഇഷ്ടാനുസൃതമാക്കുക (കൂടുതൽ വെല്ലുവിളി)

താഴെക്കൊടുത്തിരിക്കുന്ന മെച്ചപ്പെടുത്തലുകളിൽ ഒന്നോ അതിലധികമോ പരീക്ഷിക്കുക:

**5.1 വാക്കുകളുടെ എണ്ണം ചേർക്കുക.** Writer പൂർത്തിയാക്കിയ ശേഷം, ഔട്ട്‌പുട്ട് പാനലിന് താഴെ ലേഖനത്തിലെ വാക്കുകളുടെ എണ്ണം കാണിക്കുക. ഇത് കണക്കാക്കാൻ `handleMessage` ഉപയോഗിക്കാം; `type === "writer"` യും `data.complete` true ആയിരിക്കുമ്പോൾ:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 റിട്രൈ സൂചകം ചേർക്കുക.** Editor ഒരു തിരുത്തൽ ആവശ്യപ്പെടുമ്പോൾ, പൈപ്പ്‌ലൈൻ വീണ്ടും പ്രവർത്തിക്കും. സ്റ്റാറ്റസ് പാനലിൽ "Revision 1" അല്ലെങ്കിൽ "Revision 2" ബാനർ കാണിക്കുക. ഇങ്ങനെ ഉള്ള `message` തരം സന്ദേശം കേട്ട് ഒരു പുതിയ DOM ഘടകം അപ്‌ഡേറ്റ് ചെയ്യുക: അതിൽ "Revision" ഉണ്ടായിരിക്കണം.

**5.3 ഡാർക്ക് മോഡ്.** ഒരു ടോഗിൾ ബട്ടണും `.dark` ക്ലാസും `<body>`-ൽ ചേർക്കുക. പശ്ചാത്തലം, വാചകം, പാനൽ നിറങ്ങൾ എന്നിവ `style.css` -ൽ ഒരു `body.dark` സെലക്ടർ ഉപയോഗിച്ച് മാറ്റുക.

---

## സംഗ്രഹം

| നിങ്ങൾ ചെയ്തത് | എങ്ങനെ |
|-------------|-----|
| Python ബാക്കെൻഡിൽ നിന്ന് UI ലഭ്യമാക്കി | FastAPI-യിൽ `ui/` ഫോൾഡർ `StaticFiles` ഉപയോഗിച്ച് മൗണ്ട് ചെയ്തു |
| JavaScript വേരിയന്റിലേക്ക് HTTP സെർവർ ചേർത്തു | അന്തർനിർമ്മിത Node.js `server.mjs` ഉപയോഗിച്ച് `http` മൊഡ്യൂൾ സൃഷ്ടിച്ചു |
| ഒരു വെബ് API ചേർത്തു, C# വേരിയന്റ് | ഒരു പുതിയ `csharp-web` ASP.NET Core minimal APIs ഉള്ള പ്രോജക്റ്റ് |
| ബ്രൗസറിൽ സ്ട്രീമിംഗ് NDJSON ഉപയോഗിച്ചു | ഉപയോഗിച്ചു `fetch()` ഉം `ReadableStream` ഓരോ വരിയായുള്ള JSON പാഴ്‌സിംഗും |
| UI തത്സമയം അപ്‌ഡേറ്റ് ചെയ്തു | സന്ദേശ തരങ്ങളെ DOM അപ്‌ഡേറ്റുകളിലേക്ക് മാപ്പ് ചെയ്തു (ബാഡ്ജുകൾ, ടെക്സ്റ്റ്, ചുരുക്കി തുറക്കാവുന്ന പാനലുകൾ) |

---

## പ്രധാന കാര്യങ്ങൾ

1. ഒരു **പങ്കിട്ട സ്റ്റാറ്റിക് ഫ്രണ്ട് എൻഡ്** അതേ സ്ട്രീമിംഗ് പ്രോട്ടോക്കോൾ പിന്തുണയ്ക്കുന്ന ഏത് ബാക്ക് എൻഡിനോടും പ്രവർത്തിക്കാനാകും; OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന API മാതൃകയുടെ പ്രാധാന്യം ഇത് വീണ്ടും വ്യക്തമാക്കുന്നു.
2. **ന്യൂലൈൻ-ഡിലിമിറ്റഡ് JSON (NDJSON)** ബ്രൗസറിന്റെ `ReadableStream` API-യോടൊപ്പം.
3. ഈ **Python വേരിയന്റിന്** ഇതിനകം FastAPI എൻഡ്‌പോയിന്റ് ഉണ്ടായിരുന്നതിനാൽ ഏറ്റവും കുറച്ച് മാറ്റങ്ങൾ മതിയായി; JavaScript, C# വേരിയന്റുകൾക്ക് ഒരു നേർത്ത HTTP റാപ്പർ ആവശ്യമായിരുന്നു.
4. UI-യെ **ശുദ്ധമായ HTML/CSS/JS** ആയി നിലനിർത്തുന്നത് ബിൽഡ് ടൂളുകൾ, ഫ്രെയിംവർക്ക് ആശ്രിതത്വങ്ങൾ, വർക്ക്‌ഷോപ്പ് പഠിതാക്കൾക്കുള്ള അധിക സങ്കീർണ്ണത എന്നിവ ഒഴിവാക്കുന്നു.
5. അതേ ഏജന്റ് മൊഡ്യൂളുകൾ (Researcher, Product, Writer, Editor) മാറ്റമില്ലാതെ വീണ്ടും ഉപയോഗിക്കുന്നു; ട്രാൻസ്‌പോർട്ട് ലെയർ മാത്രമാണ് മാറുന്നത്.

---

## കൂടുതൽ വായന

| വിഭവം | ലിങ്ക് |
|----------|------|
| MDN: Readable Streams ഉപയോഗിക്കൽ | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI സ്റ്റാറ്റിക് ഫയലുകൾ | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core സ്റ്റാറ്റിക് ഫയലുകൾ | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON സ്പെസിഫിക്കേഷൻ | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

തുടരുക [ഭാഗം 13: വർക്ക്‌ഷോപ്പ് പൂർത്തിയായി](part13-workshop-complete.md) ഈ വർക്ക്‌ഷോപ്പിലുടനീളം നിങ്ങൾ നിർമ്മിച്ചതിന്റെ സംഗ്രഹത്തിനായി.

---

[← ഭാഗം 11: ടൂൾ കോളിംഗ്](part11-tool-calling.md) | [ഭാഗം 13: വർക്ക്‌ഷോപ്പ് പൂർത്തിയായി →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->