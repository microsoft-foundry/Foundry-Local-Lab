# Instrucțiuni pentru agenții de programare

Acest fișier oferă context pentru agenții de programare AI (GitHub Copilot, Copilot Workspace, Codex etc.) care lucrează în acest depozit.

## Prezentarea proiectului

Acesta este un **atelier practic** pentru crearea de aplicații AI cu [Foundry Local](https://foundrylocal.ai) — un runtime ușor care descarcă, gestionează și servește modele lingvistice integral pe dispozitiv, printr-un API compatibil cu OpenAI. Atelierul include ghiduri de laborator pas cu pas și exemple de cod executabile în Python, JavaScript și C#.

## Structura depozitului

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

## Detalii despre limbaje și framework-uri

### Python
- **Locație:** `python/`, `zava-creative-writer-local/src/api/`
- **Dependențe:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Pachete-cheie:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Intervalul Python acceptat de atelier:** Python 3.11–3.14 (Cerința conectorului Agent Framework)
- **Rulare:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Locație:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Dependențe:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Pachete-cheie:** `foundry-local-sdk`, `openai`
- **SDK Foundry Local:** Ambele manifesturi JavaScript fixează versiunea la `foundry-local-sdk` 2.5.0.
- **Sistem de module:** Module ES (`.mjs` fișiere, `"type": "module"`)
- **Versiune minimă:** Node.js 22+
- **Rulare:** `cd javascript && npm install && node foundry-local.mjs`

### C##
- **Locație:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Fișierele proiectului:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Pachete-cheie:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Țintă:** .NET 10.0 (TFM condițional: `net10.0-windows10.0.26100` pe Windows, `net10.0` în alte părți)
- **Rulare:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Convenții de programare

### Generale
- Toate exemplele de cod sunt **exemple autonome într-un singur fișier** — fără biblioteci utilitare sau abstracții partajate.
- Fiecare exemplu rulează independent după instalarea propriilor dependențe.
- Cheile API sunt substituenți fictivi evidenți, precum `"foundry-local"` sau `"not-required"`.
- Descoperiți URL-ul dinamic al serviciului local la rulare (`manager.urls[0]` în Python și JavaScript), apoi adăugați `/v1` pentru clientul OpenAI.
- SDK-ul Foundry Local gestionează pornirea serviciului și descoperirea endpointului; preferați modelele SDK în locul porturilor definite direct.

### Python
- Folosiți `openai` SDK-ul cu `OpenAI(base_url=..., api_key="not-required")`.
- Inițializați `FoundryLocalManager` cu `Configuration` din `foundry_local_sdk`, apoi folosiți `FoundryLocalManager.instance` pentru ciclul de viață gestionat de SDK.
- Pentru streaming: iterați peste `stream` obiectul cu `for chunk in stream:`.
- Fără adnotări de tip în fișierele cu exemple (mențineți exemplele concise pentru participanții la atelier).

### JavaScript
- Sintaxa modulelor ES: `import ... from "..."`.
- Creați managerul cu `FoundryLocalManager.create({ appName })`, apoi obțineți și încărcați un model prin `manager.catalog`.
- Pentru chat nativ, folosiți `ChatSession`, `Request` și `Item`; procesați `processStreamingRequest()` cu `for await` și eliminați sesiunea și managerul.
- Exemplul Whisper folosește `AudioSession` și `Item.audioFromUri()`; inspectați `speechResult` textul returnat.
- Pentru exemplele HTTP compatibile cu OpenAI, porniți serviciul web și folosiți `OpenAI` din `"openai"` cu URL-ul descoperit.
- Nivelul superior `await` este folosit peste tot.

### C##
- Valori nullable activate, importuri implicite, .NET 10.
- Folosiți `FoundryLocalManager.CreateAsync()` și `manager.StartWebServiceAsync()` pentru ciclul de viață gestionat de SDK.
- Pentru streaming: `CompleteChatStreaming()` cu `foreach (var update in completionUpdates)`.
- Principalul `csharp/Program.cs` este un router CLI care redirecționează către metode `RunAsync()` statice.

### Apelarea instrumentelor
- Suportul pentru apelarea instrumentelor diferă în funcție de model și variantă; verificați metadatele actuale din catalog.
- Schemele instrumentelor respectă formatul JSON OpenAI pentru apelarea funcțiilor (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Conversația urmează un tipar cu mai multe ture: utilizator → asistent (tool_calls) → instrument (rezultate) → asistent (răspuns final).
- Câmpul `tool_call_id` din mesajele cu rezultate ale instrumentelor trebuie să corespundă câmpului `id` din apelul instrumentului făcut de model.
- Exemplele folosesc clienți compatibili cu OpenAI; C## definește instrumentele cu `ChatTool.CreateFunctionTool()`.

### Clienți SDK nativi
- SDK-ul JavaScript 2.5.0 acceptă nativ `ChatSession` și `AudioSession`. Apelurile directe vechi către `ChatClient` și `AudioClient` sunt învechite; `completeStreamingChat()` returnează un iterabil asincron.
- Exemplul JavaScript de apelare a instrumentelor păstrează HTTP compatibil cu OpenAI, deoarece apelurile directe `ChatClient` eșuează la validarea mesajelor dacă apelurile instrumentelor asistentului au conținut null.
- API-urile native diferă în funcție de versiunea SDK-ului; folosiți exemplele din [referința actuală a SDK-ului](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) pentru pachetul instalat.

### Modele de raționament
- Marcatorii de raționament diferă în funcție de model. Consultați documentația modelului selectat înainte de a-i analiza.

## Ghiduri de laborator

Fișierele de laborator se află în `labs/` în format Markdown. Acestea urmează o structură consecventă:
- Imagine cu sigla în antet
- Titlu și casetă cu obiectivul
- Prezentare generală, obiective de învățare, condiții preliminare
- Secțiuni explicative despre concepte, cu diagrame
- Exerciții numerotate, cu blocuri de cod și rezultate așteptate
- Tabel rezumativ, concluzii-cheie, lecturi suplimentare
- Link de navigare către partea următoare

La editarea conținutului de laborator:
- Păstrați stilul de formatare Markdown existent și ierarhia secțiunilor.
- Blocurile de cod trebuie să specifice limbajul (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Furnizați variante bash și PowerShell pentru comenzile shell atunci când sistemul de operare contează.
- Folosiți `> **Note:**`, `> **Tip:**`, precum și stilurile de `> **Troubleshooting:**` casetă informativă.
- Tabelele folosesc formatul cu `| Header | Header |` bare verticale.

## Comenzi de compilare și testare

| Acțiune | Comandă |
|--------|---------|
| **Exemple Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Exemple JS** | `cd javascript && npm install && node <script>.mjs` |
| **Exemple# C#** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C##** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C## (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Generare diagrame** | `npx mmdc -i <input>.mmd -o <output>.svg` (necesită root `npm install`) |

## Dependențe externe

- **CLI Foundry Local** este folosit pentru exercițiile CLI (`winget install Microsoft.FoundryLocal` sau `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Serviciul opțional **web Foundry Local** expune un API REST compatibil cu OpenAI pe un port dinamic.
- Nu sunt necesare servicii cloud, chei API sau abonamente Azure pentru a rula vreun exemplu.
- Partea 10 (modele personalizate) necesită suplimentar `onnxruntime-genai` și descarcă ponderile modelului de pe Hugging Face.

## Fișiere care nu trebuie incluse în commit

Fișierul `.gitignore` ar trebui să excludă (și face acest lucru pentru majoritatea):
- `.venv/` — medii virtuale Python
- `node_modules/` — dependențe npm
- `models/` — rezultate compilate ale modelelor ONNX (fișiere binare mari, generate de Partea 10)
- `cache_dir/` — memoria cache pentru descărcările de modele Hugging Face
- `.olive-cache/` — directorul de lucru Microsoft Olive
- `samples/audio/*.wav` — mostre audio generate (regenerate prin `python samples/audio/generate_samples.py`)
- Artefacte standard de compilare Python (`__pycache__/`, `*.egg-info/`, `dist/`, etc.)

## Licență

MIT — consultați `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->