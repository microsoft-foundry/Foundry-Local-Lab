<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local-műhely – mesterségesintelligencia-alkalmazások készítése az eszközön

Gyakorlati műhely nyelvi modellek saját gépen való futtatásához és intelligens alkalmazások készítéséhez a [Foundry Local](https://foundrylocal.ai) és a [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Mi az a Foundry Local?** A Foundry Local egy könnyű futtatókörnyezet, amellyel teljes egészében saját hardverén tölthet le, kezelhet és szolgálhat ki nyelvi modelleket. Egy **OpenAI-kompatibilis API-t** tesz elérhetővé, így bármely OpenAI-t támogató eszköz vagy SDK csatlakozhat hozzá – felhőfiók sem szükséges.

### 🌐 Többnyelvű támogatás

#### GitHub Action segítségével támogatott (Automatikus és mindig naprakész)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Bengáli](../bn/README.md) | [Bolgár](../bg/README.md) | [Burmai (Mianmari)](../my/README.md) | [Kínai (Egyszerűsített)](../zh-CN/README.md) | [Kínai (Hagyományos, Hongkong)](../zh-HK/README.md) | [Kínai (Hagyományos, Makaó)](../zh-MO/README.md) | [Kínai (Hagyományos, Tajvan)](../zh-TW/README.md) | [Horvát](../hr/README.md) | [Cseh](../cs/README.md) | [Dán](../da/README.md) | [Holland](../nl/README.md) | [Észt](../et/README.md) | [Finn](../fi/README.md) | [Francia](../fr/README.md) | [Német](../de/README.md) | [Görög](../el/README.md) | [Héber](../he/README.md) | [Hindi](../hi/README.md) | [Magyar](./README.md) | [Indonéz](../id/README.md) | [Olasz](../it/README.md) | [Japán](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreai](../ko/README.md) | [Litván](../lt/README.md) | [Maláj](../ms/README.md) | [Malajálam](../ml/README.md) | [Maráthi](../mr/README.md) | [Nepáli](../ne/README.md) | [Nigériai pidzsin](../pcm/README.md) | [Norvég](../no/README.md) | [Perzsa (Fárszi)](../fa/README.md) | [Lengyel](../pl/README.md) | [Portugál (Brazília)](../pt-BR/README.md) | [Portugál (Portugália)](../pt-PT/README.md) | [Pandzsábi (Gurmukhi)](../pa/README.md) | [Román](../ro/README.md) | [Orosz](../ru/README.md) | [Szerb (Cirill)](../sr/README.md) | [Szlovák](../sk/README.md) | [Szlovén](../sl/README.md) | [Spanyol](../es/README.md) | [Szuahéli](../sw/README.md) | [Svéd](../sv/README.md) | [Tagalog (Filippínó)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Török](../tr/README.md) | [Ukrán](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnámi](../vi/README.md)

> **Helyi klónozás?**
>
> Ez a tároló több mint 50 nyelvi fordítást tartalmaz, ami jelentősen növeli a letöltés méretét. Fordítások nélküli klónozáshoz használja a sparse checkout funkciót:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Így mindent megkap, ami a tanfolyam elvégzéséhez szükséges, és jóval gyorsabb lesz a letöltés.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Tanulási célok

A műhely végére képes lesz a következőkre:

| # | Cél |
|---|-----------|
| 1 | A Foundry Local telepítése és a modellek kezelése a CLI-vel |
| 2 | A Foundry Local SDK API-jának elsajátítása a modellek programozott kezeléséhez |
| 3 | Csatlakozás a helyi következtetési kiszolgálóhoz Python-, JavaScript- és C# SDK-kkal |
| 4 | Visszakereséssel kiegészített generálási (RAG) folyamat készítése, amely saját adataira alapozza a válaszokat |
| 5 | Tartós utasításokkal és személyiségekkel rendelkező MI-ügynökök létrehozása |
| 6 | Többügynökös munkafolyamatok összehangolása visszacsatolási hurkokkal |
| 7 | Éles használatra szánt záróalkalmazás megismerése – a Zava Creative Writer |
| 8 | Értékelési keretrendszerek készítése arany standard adatkészletekkel és LLM-as-judge pontozással |
| 9 | Hang átírása Whisperrel – beszéd-szöveg átalakítás az eszközön, a Foundry Local SDK használatával |
| 10 | Egyéni vagy Hugging Face-modellek fordítása és futtatása az ONNX Runtime GenAI és a Foundry Local segítségével |
| 11 | Helyi modellek képessé tétele külső függvények meghívására eszközhívási mintával |
| 12 | Böngészőalapú felhasználói felület készítése a Zava Creative Writerhez valós idejű adatfolyam-továbbítással |

---

## Előfeltételek

| Követelmény | Részletek |
|-------------|---------|
| **Hardver** | A követelmények modellenként és végrehajtási szolgáltatónként eltérnek; gondoskodjon elegendő memóriáról és lemezterületről a kiválasztott változathoz. |
| **Operációs rendszer** | Windows, Apple siliconnal rendelkező macOS vagy támogatott Linux. Lásd a [támogatott platformokat](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Telepítés ezzel: `winget install Microsoft.FoundryLocal` (Windows) vagy `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). A telepítési részleteket lásd a [CLI-referenciában](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) és a [kiadásoknál](https://github.com/microsoft/Foundry-Local/releases) . |
| **Nyelvi futtatókörnyezet** | **Python 3.11–3.14**, **.NET 10 SDK**, vagy **Node.js 22+**, a választott tanulási ágtól függően |
| **Git** | A tároló klónozásához |

---

## Első lépések

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Nyelv | Gyorsindítás |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## A műhely részei

### 1. rész: Bevezetés a Foundry Local használatába

**Laborútmutató:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Mi a Foundry Local, és hogyan működik
- A CLI telepítése Windows és macOS rendszeren
- Modellek felfedezése – listázás, letöltés, futtatás
- Modellaliasok és dinamikus portok megértése

---

### 2. rész: A Foundry Local SDK részletes bemutatása

**Laborútmutató:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Miért érdemes az SDK-t használni a CLI helyett alkalmazásfejlesztéshez
- Aktuális SDK-minták Pythonhoz, JavaScripthez és C-hez#
- Szolgáltatáskezelés, katalógusböngészés, modellek életciklusa (letöltés, betöltés, kirakodás)
- Gyorsindítási minták: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Modell-metaadatok, aliasok és hardvertől függő változatválasztás

---

### 3. rész: SDK-k és API-k

**Laborútmutató:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Csatlakozás a Foundry Localhoz Pythonból, JavaScriptből és C-ből#
- A Foundry Local SDK használata a szolgáltatás programozott kezelésére
- Csevegési kiegészítések adatfolyamként történő továbbítása az OpenAI-kompatibilis API-n keresztül
- SDK-metódusreferencia nyelvenként

**Kódminták:**

| Nyelv | Fájl | Leírás |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Alapvető, adatfolyamként továbbított csevegés |
| C# | `csharp/BasicChat.cs` | Adatfolyamként továbbított csevegés .NET-tel |
| JavaScript | `javascript/foundry-local.mjs` | Adatfolyamként továbbított csevegés Node.js-szel |

---

### 4. rész: Visszakereséssel kiegészített generálás (RAG)

**Laborútmutató:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Mi a RAG, és miért fontos
- Memóriabeli tudásbázis létrehozása
- Kulcsszóátfedésen alapuló, pontozással kiegészített visszakeresés
- Megalapozott rendszerutasítások összeállítása
- Teljes RAG-folyamat futtatása az eszközön

**Kódminták:**

| Nyelv | Fájl |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### 5. rész: MI-ügynökök készítése

**Laborútmutató:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Mi az MI-ügynök (a közvetlen LLM-hívással szemben)
- A `ChatAgent` minta és a Microsoft Agent Framework
- Rendszerutasítások, személyiségek és többfordulós beszélgetések
- Strukturált kimenet (JSON) az ügynököktől

**Kódminták:**

| Nyelv | Fájl | Leírás |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Egyetlen ügynök az Agent Frameworkkel |
| C# | `csharp/SingleAgent.cs` | Egyetlen ügynök (ChatAgent-minta) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Egyetlen ügynök (ChatAgent-minta) |

---

### 6. rész: Többügynökös munkafolyamatok

**Laborútmutató:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Többügynökös folyamatok: kutató → író → szerkesztő
- Szekvenciális összehangolás és visszacsatolási hurkok
- Megosztott konfiguráció és strukturált átadások
- Saját többügynökös munkafolyamat megtervezése

**Kódminták:**

| Nyelv | Fájl | Leírás |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Háromügynökös folyamat |
| C# | `csharp/MultiAgent.cs` | Háromügynökös folyamat |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Háromügynökös folyamat |

---

### 7. rész: Zava Creative Writer – záróalkalmazás

**Laborútmutató:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Éles használatra szánt, 4 specializált ügynökből álló alkalmazás
- Szekvenciális folyamat értékelő által vezérelt visszacsatolási hurkokkal
- Adatfolyamként továbbított kimenet, termékkatalógus-keresés, strukturált JSON-átadások
- Teljes megvalósítás Pythonban (FastAPI), JavaScript (Node.js CLI), és C# (.NET-konzol)

**Kódminták:**

| Nyelv | Könyvtár | Leírás |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | FastAPI-webszolgáltatás összehangolóval |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI-alkalmazás |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10-konzolalkalmazás |

---

### 8. rész: Értékelésvezérelt fejlesztés

**Laborútmutató:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Szisztematikus értékelési keretrendszer készítése MI-ügynökökhöz arany standard adatkészletek használatával
- Szabályalapú ellenőrzések (hossz, kulcsszó-lefedettség, tiltott kifejezések) + LLM-as-judge pontozás
- Promptváltozatok egymás melletti összehasonlítása összesített eredménykártyákkal
- A 7. rész Zava Editor ügynökmintájának továbbfejlesztése offline tesztcsomaggá
- Python-, JavaScript- és C-# tanulási ágak

**Kódminták:**

| Nyelv | Fájl | Leírás |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Értékelési keretrendszer |
| C# | `csharp/AgentEvaluation.cs` | Értékelési keretrendszer |
| JavaScript | `javascript/foundry-local-eval.mjs` | Értékelési keretrendszer |

---

### 9. rész: Hangátírás Whisperrel

**Laborútmutató:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Beszéd-szöveg átalakítás az OpenAI Whisper helyi futtatásával
- Adatvédelem-központú hangfeldolgozás – a hang soha nem hagyja el az eszközt
- Python-, JavaScript- és C-# tanulási ágak; a JavaScript-minta natív `AudioSession`
- Zava-témájú hangmintákat is tartalmaz a gyakorlati feladatokhoz

**Kódminták:**

| Nyelv | Fájl | Leírás |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisperes hangátírás |
| C# | `csharp/WhisperTranscription.cs` | Whisper-hangátírás |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper-hangátírás |

> **Megjegyzés:** A példák a Foundry Local SDK-val töltik le és töltik be a Whisper-modellt, majd natív hangmunkamenetek vagy kliensek segítségével írják át a beszédet. Az elérhető Whisper-aliasokért tekintse meg a katalógust. A modellek letöltéséhez internetkapcsolat szükséges; a következtetés helyben fut.

---

### 10. rész: Egyéni vagy Hugging Face-modellek használata

**Laborútmutató:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Hugging Face-modellek optimalizált ONNX-formátumra fordítása az ONNX Runtime GenAI model builder használatával
- Hardverspecifikus fordítás (CPU, NVIDIA GPU, DirectML, WebGPU) és kvantálás (int4, fp16, bf16)
- Chat-sablon konfigurációs fájljainak létrehozása a Foundry Localhoz
- Lefordított modellek hozzáadása a Foundry Local gyorsítótárához
- Egyéni modellek futtatása CLI-vel, REST API-val és OpenAI SDK-val
- Referencia-példa: a Qwen fordítása/A Qwen3-0.6B teljes folyamata

---

### 11. rész: Eszközhívás helyi modellekkel

**Laborútmutató:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Helyi modellek beállítása külső függvények hívására (eszköz-/függvényhívás)
- Eszközsémák definiálása az OpenAI függvényhívási formátumával
- Többfordulós eszközhívási beszélgetésfolyamat kezelése
- Eszközhívások végrehajtása helyben, majd az eredmények visszaküldése a modellnek
- Az eszközhívás használata előtt ellenőrizze a modell képességeit
- OpenAI-kompatibilis kliensek használata eszközhíváshoz

**Kódpéldák:**

| Nyelv | Fájl | Leírás |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Eszközhívás időjárási/és népességi eszközökkel |
| C# | `csharp/ToolCalling.cs` | Eszközhívás .NET-tel |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Eszközhívás az OpenAI-klienssel |

---

### 12. rész: Webes felhasználói felület készítése a Zava Creative Writerhez

**Laborútmutató:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Böngészőalapú előtér hozzáadása a Zava Creative Writerhez
- A megosztott felhasználói felület kiszolgálása Pythonból (FastAPI), JavaScript (Node.js HTTP), és C# (ASP.NET Core)
- Folyamatos NDJSON-adatok feldolgozása a böngészőben a Fetch API és a ReadableStream segítségével
- Élő ügynökállapot-jelvények és cikk szövegének valós idejű adatfolyamos megjelenítése

**Kód (megosztott felhasználói felület):**

| Fájl | Leírás |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Oldalelrendezés |
| `zava-creative-writer-local/ui/style.css` | Stílusok |
| `zava-creative-writer-local/ui/app.js` | Adatfolyam-olvasó és DOM-frissítési logika |

**Háttérrendszer-kiegészítések:**

| Nyelv | Fájl | Leírás |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | A statikus felhasználói felület kiszolgálására frissítve |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Új HTTP-kiszolgáló, amely az orchestrátort burkolja be |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Új ASP.NET Core minimal API-projekt |

---

### 13. rész: A műhelymunka befejezése

**Laborútmutató:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- A 12 rész során elkészített összes elem összefoglalása
- További ötletek az alkalmazások bővítéséhez
- Hivatkozások erőforrásokra és dokumentációra

---

## Projektstruktúra

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## Erőforrások

| Erőforrás | Hivatkozás |
|----------|------|
| A Foundry Local webhelye | [foundrylocal.ai](https://foundrylocal.ai) |
| Modellkatalógus | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| A Foundry Local GitHub-oldala | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Első lépések útmutató | [Microsoft Learn – Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| A Foundry Local SDK-referenciája | [Microsoft Learn – SDK-referencia](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn – Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licenc

A projekt licencét a következő adja: [MIT-licenc](../../LICENSE).

---

**Sikeres építést! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->