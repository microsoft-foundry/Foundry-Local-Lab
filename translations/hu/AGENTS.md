# Utasítások kódolóügynököknek

Ez a fájl kontextust biztosít az AI&#45;kódolóügynökök számára (GitHub Copilot, Copilot Workspace, Codex stb&#46;) amelyek ebben a tárolóban dolgoznak&#46;

## A projekt áttekintése

Ez egy **gyakorlati workshop** AI&#45;alkalmazások készítéséhez a [Foundry Local](https://foundrylocal.ai) — egy könnyű futtatókörnyezet, amely teljes egészében az eszközön tölti le, kezeli és szolgálja ki a nyelvi modelleket egy OpenAI&#45;kompatibilis API&#45;n keresztül&#46; A workshop lépésről lépésre követhető laborgyakorlatokat és futtatható kódmintákat tartalmaz Python, JavaScript és C nyelven&#46;#.

## A tároló felépítése

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Nyelvek és keretrendszerek részletei

### Python
- **Hely:** `python/`, `zava-creative-writer-local/src/api/`
- **Függőségek:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Fontos csomagok:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **A workshop által támogatott verziótartomány:** Python 3.11–3.14 (Az Agent Framework&#45;csatlakozó követelménye)
- **Futtatás:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Hely:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Függőségek:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Fontos csomagok:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Mindkét JavaScript&#45;manifeszt rögzíti a `foundry-local-sdk` 2.5.0.
- **Modulrendszer:** ES&#45;modulok (`.mjs` fájlokat, `"type": "module"`)
- **Minimális verzió:** Node.js 22+
- **Futtatás:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Hely:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Projektfájlok:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Fontos csomagok:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Cél:** .NET 10.0 (feltételes TFM&#58; `net10.0-windows10.0.26100` Windows rendszeren, `net10.0` egyéb esetben)
- **Futtatás:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Kódolási konvenciók

### Általános
- Minden kódminta **önálló, egyfájlos példa** — nincsenek közös segédkönyvtárak vagy absztrakciók&#46;
- Minden minta önállóan futtatható a saját függőségeinek telepítése után&#46;
- Az API&#45;kulcsok egyértelműen hamis helyőrzők, például `"foundry-local"` vagy `"not-required"`.
- Futásidőben derítse fel a dinamikus helyi szolgáltatás URL&#45;címét (`manager.urls[0]` Pythonban és JavaScriptben), majd fűzze hozzá a `/v1` az OpenAI&#45;klienshez&#46;
- A Foundry Local SDK gondoskodik a szolgáltatás elindításáról és a végpont felderítéséről; részesítse előnyben az SDK&#45;mintákat a rögzített portok használata helyett&#46;

### Python
- Használja a `openai` SDK&#45;t a következővel&#58; `OpenAI(base_url=..., api_key="not-required")`.
- Inicializálja a `FoundryLocalManager` segítségével `Configuration` innen&#58; `foundry_local_sdk`, majd használja a `FoundryLocalManager.instance` függvényt az SDK által kezelt életciklushoz&#46;
- Adatfolyamként érkező válasz esetén járja be a `stream` objektumot a következővel&#58; `for chunk in stream:`.
- A mintafájlokban nincsenek típusannotációk (így a workshop résztvevői számára tömörek maradnak a minták).

### JavaScript
- ES&#45;modulok szintaxisa&#58; `import ... from "..."`.
- Hozza létre a managert a következővel&#58; `FoundryLocalManager.create({ appName })`, majd kérjen le és töltsön be egy modellt a `manager.catalog`.
- Natív csevegéshez használja a `ChatSession`, `Request` és a `Item`elemet; dolgozza fel a `processStreamingRequest()` elemet a következővel&#58; `for await` majd zárja le a munkamenetet és a managert&#46;
- A Whisper&#45;minta a következőt használja&#58; `AudioSession` és a `Item.audioFromUri()`; vizsgálja meg a visszaadott `speechResult` szöveget&#46;
- Az OpenAI&#45;kompatibilis HTTP&#45;mintákhoz indítsa el a webszolgáltatást, és használja a `OpenAI` következőből&#58; `"openai"` a felderített URL&#45;címmel&#46;
- A legfelső szintű `await` mindenütt használatos&#46;

### C#
- A nullable engedélyezve van, az implicit usingok be vannak kapcsolva, &#46;NET 10&#46;
- Használja a `FoundryLocalManager.CreateAsync()` és a `manager.StartWebServiceAsync()` elemet az SDK által kezelt életciklushoz&#46;
- Adatfolyamként érkező válasz esetén&#58; `CompleteChatStreaming()` a következővel&#58; `foreach (var update in completionUpdates)`.
- A fő `csharp/Program.cs` egy CLI&#45;útválasztó, amely statikus `RunAsync()` metódusokhoz irányítja a kéréseket&#46;

### Eszközhívás
- Az eszközhívás támogatása modellenként és modellen belüli változatonként eltérő; ellenőrizze az aktuális katalógus metaadatait&#46;
- Az eszközsémák az OpenAI függvényhívási JSON&#45;formátumát követik (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- A beszélgetés többlépéses mintát követ&#58; felhasználó → asszisztens (tool_calls) → eszköz (eredményei) → asszisztens (végső válasza).
- Az eszközeredmény&#45;üzenetekben szereplő `tool_call_id` értékének egyeznie kell a modell eszközhívásában szereplő `id` értékével&#46;
- A minták OpenAI&#45;kompatibilis klienseket használnak; a C# az eszközöket a következővel határozza meg&#58; `ChatTool.CreateFunctionTool()`.

### Natív SDK&#45;kliensek
- A JavaScript SDK 2&#46;5&#46;0 támogatja a natív `ChatSession` és a `AudioSession`lehetőséget&#46; A korábbi közvetlen `ChatClient` és a `AudioClient` elavult; a `completeStreamingChat()` aszimptotikus iterálható objektumot ad vissza&#46;
- A JavaScript eszközhívási mintája továbbra is OpenAI&#45;kompatibilis HTTP&#45;t használ, mert a közvetlen `ChatClient` üzenet&#45;ellenőrzés elutasítja a null tartalmú asszisztensi eszközhívásokat&#46;
- A natív API&#45;k az SDK&#45;verziótól függően eltérnek; használja a telepített csomaghoz tartozó [aktuális SDK&#45;referenciában](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) található példákat&#46;

### Gondolkodó modellek
- A gondolkodási jelölők modellspecifikusak&#46; Feldolgozásuk előtt ellenőrizze a kiválasztott modell dokumentációját&#46;

## Laborgyakorlatok útmutatói

A laborgyakorlatok fájljai a következő helyen találhatók&#58; `labs/` Markdown&#45;formátumban&#46; Egységes felépítésűek&#58;
- Logót tartalmazó fejléc kép
- Cím és célkitűzést kiemelő blokk
- Áttekintés, tanulási célok, előfeltételek
- Magyarázó részek ábrákkal
- Számozott feladatok kódblokkokkal és elvárt kimenettel
- Összefoglaló táblázat, legfontosabb tudnivalók, további olvasnivaló
- Navigációs hivatkozás a következő részre

A labortartalom szerkesztésekor&#58;
- Tartsa meg a meglévő Markdown&#45;formázási stílust és a szakaszok hierarchiáját&#46;
- A kódblokkoknál meg kell adni a nyelvet (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Ha az operációs rendszer számít, adjon bash&#45; és PowerShell&#45;változatot is a shellparancsokhoz&#46;
- Használja a `> **Note:**`, `> **Tip:**`és a `> **Troubleshooting:**` kiemelőblokkok stílusait&#46;
- A táblázatok a `| Header | Header |` csőkarakteres formátumot használják&#46;

## Összeállítási és tesztelési parancsok

| Művelet | Parancs |
|--------|---------|
| **Python&#45;minták** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS&#45;minták** | `cd javascript && npm install && node <script>.mjs` |
| **C# minták** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Diagramok létrehozása** | `npx mmdc -i <input>.mmd -o <output>.svg` (root jogosultságot igényel `npm install`) |

## Külső függőségek

- **Foundry Local CLI** a CLI&#45;gyakorlatokhoz használatos (`winget install Microsoft.FoundryLocal` vagy `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Az SDK opcionális **Foundry Local webszolgáltatása** dinamikus porton tesz elérhetővé egy OpenAI&#45;kompatibilis REST API&#45;t&#46;
- Egyik minta futtatásához sincs szükség felhőszolgáltatásra, API&#45;kulcsra vagy Azure&#45;előfizetésre&#46;
- 10&#46; rész (egyéni modellek) ezenkívül szükség van a következőre&#58; `onnxruntime-genai` és a modell súlyai a Hugging Face&#45;ről töltődnek le&#46;

## Nem verziókezelendő fájlok

A `.gitignore` fájlnak ki kell zárnia a (és a legtöbb esetben ki is zárja ezeket&#58;):
- `.venv/` — Python virtuális környezetek
- `node_modules/` — npm&#45;függőségek
- `models/` — fordított ONNX&#45;modellkimenet (— nagy bináris fájlok, amelyeket a 10&#46; rész állít elő)
- `cache_dir/` — Hugging Face&#45;modellletöltési gyorsítótár
- `.olive-cache/` — Microsoft Olive&#45;munkakönyvtár
- `samples/audio/*.wav` — létrehozott hangminták (amelyek újragenerálhatók a következővel&#58; `python samples/audio/generate_samples.py`)
- Szokásos Python&#45;build&#45;artefaktumok (`__pycache__/`, `*.egg-info/`, `dist/`, stb&#46;)

## Licenc

MIT — lásd a következőt&#58; `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->