# Programavimo agentų instrukcijos

Šiame faile pateikiama kontekstinė informacija dirbtinio intelekto programavimo agentams („GitHub Copilot“, „Copilot Workspace“, „Codex“ ir kt.) dirbantiems šioje saugykloje.

## Projekto apžvalga

Tai **praktinis seminaras** skirtas kurti DI programas naudojant [Foundry Local](https://foundrylocal.ai) — lengva vykdymo aplinka, kuri atsisiunčia, tvarko ir teikia kalbos modelius tiesiog įrenginyje per su „OpenAI“ suderinamą API. Seminare pateikiami nuoseklūs laboratorinių darbų vadovai ir vykdomi kodo pavyzdžiai, parašyti „Python“, „JavaScript“ ir C# kalbomis.#.

## Saugyklos struktūra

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

## Kalbos ir karkaso informacija

### Python
- **Vieta:** `python/`, `zava-creative-writer-local/src/api/`
- **Priklausomybės:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Pagrindiniai paketai:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Palaikomas seminaro versijų diapazonas:** Python 3.11–3.14 (Reikalavimas „Agent Framework“ jungčiai)
- **Vykdymas:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Vieta:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Priklausomybės:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Pagrindiniai paketai:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Abiejuose „JavaScript“ manifestuose nurodyta fiksuota `foundry-local-sdk` 2.5.0.
- **Modulių sistema:** ES moduliai (`.mjs` failai, `"type": "module"`)
- **Minimali versija:** Node.js 22+
- **Vykdymas:** `cd javascript && npm install && node foundry-local.mjs`

### C##
- **Vieta:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Projekto failai:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Pagrindiniai paketai:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Tikslinė versija:** .NET 10.0 (sąlyginis TFM: `net10.0-windows10.0.26100` „Windows“ sistemoje, `net10.0` kitur)
- **Vykdymas:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Programavimo konvencijos

### Bendrieji principai
- Visi kodo pavyzdžiai yra **savarankiški vieno failo pavyzdžiai** — nenaudojamos bendros pagalbinių funkcijų bibliotekos ar abstrakcijos.
- Kiekvieną pavyzdį galima vykdyti atskirai, įdiegus jam reikalingas priklausomybes.
- API raktai yra aiškiai netikros vietaženklės reikšmės, pavyzdžiui, `"foundry-local"` arba `"not-required"`.
- Dinaminį vietinės tarnybos URL adresą raskite vykdymo metu (`manager.urls[0]` naudodami „Python“ ir „JavaScript“), tada pridėkite `/v1` „OpenAI“ klientui.
- Foundry Local SDK pasirūpina tarnybos paleidimu ir galinio punkto aptikimu; pirmenybę teikite SDK šablonams, o ne fiksuotiems prievadams.

### Python
- Naudokite `openai` SDK su `OpenAI(base_url=..., api_key="not-required")`.
- Inicializuokite `FoundryLocalManager` naudodami `Configuration` iš `foundry_local_sdk`, tada naudokite `FoundryLocalManager.instance` SDK valdomam gyvavimo ciklui.
- Srautiniam perdavimui: iteruokite per `stream` objektą su `for chunk in stream:`.
- Pavyzdžių failuose nėra tipų anotacijų (kad seminaro dalyviams pavyzdžiai būtų glausti).

### JavaScript
- ES modulių sintaksė: `import ... from "..."`.
- Sukurkite tvarkytuvę naudodami `FoundryLocalManager.create({ appName })`, tada gaukite ir įkelkite modelį per `manager.catalog`.
- Jei naudojate savąjį pokalbių API, naudokite `ChatSession`, `Request` ir `Item`; apdorokite `processStreamingRequest()` naudodami `for await` ir pašalinkite seansą bei tvarkytuvę.
- Whisper pavyzdyje naudojami `AudioSession` ir `Item.audioFromUri()`; peržiūrėkite grąžintą `speechResult` tekstą.
- Su „OpenAI“ suderinamuose HTTP pavyzdžiuose paleiskite žiniatinklio tarnybą ir naudokite `OpenAI` iš `"openai"` su aptiktu URL adresu.
- Visur naudojama aukščiausio lygio `await` .

### C##
- Įjungtos reikšmių nullable patikros, numanomas using direktyvų įtraukimas, .NET 10.
- Naudokite `FoundryLocalManager.CreateAsync()` ir `manager.StartWebServiceAsync()` SDK valdomam gyvavimo ciklui.
- Srautinis perdavimas: `CompleteChatStreaming()` su `foreach (var update in completionUpdates)`.
- Pagrindinis `csharp/Program.cs` yra CLI maršrutizatorius, nukreipiantis į statinius `RunAsync()` metodus.

### Įrankių iškvietimas
- Įrankių iškvietimo palaikymas priklauso nuo modelio ir jo varianto; patikrinkite dabartinius katalogo metaduomenis.
- Įrankių schemos atitinka „OpenAI“ funkcijų iškvietimo JSON formatą (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Pokalbyje naudojamas kelių ėjimų šablonas: naudotojas → asistentas (tool_calls) → įrankis (rezultatai) → asistentas (galutinis atsakymas).
- Įrankio rezultato pranešimuose nurodytas `tool_call_id` turi sutapti su `id` iš modelio įrankio iškvietimo.
- Pavyzdžiuose naudojami su „OpenAI“ suderinami klientai; C## įrankius apibrėžia naudodamas `ChatTool.CreateFunctionTool()`.

### Savieji SDK klientai
- „JavaScript“ SDK 2.5.0 palaiko savuosius `ChatSession` ir `AudioSession`Pasenę tiesioginiai `ChatClient` ir `AudioClient` nebepalaikomi; `completeStreamingChat()` grąžina asinchroninį iteruojamą objektą.
- „JavaScript“ įrankių iškvietimo pavyzdyje naudojamas su „OpenAI“ suderinamas HTTP, nes tiesioginis `ChatClient` pranešimų tikrinimas atmeta asistento įrankių iškvietimus, kurių turinys yra null.
- Savieji API skiriasi priklausomai nuo SDK versijos; naudokite pavyzdžius iš [dabartinės SDK nuorodos](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) įdiegtam paketui.

### Samprotavimo modeliai
- Samprotavimo žymekliai priklauso nuo modelio. Prieš juos analizuodami, peržiūrėkite pasirinkto modelio dokumentaciją.

## Laboratorinių darbų vadovai

Laboratorinių darbų failai pateikiami `labs/` Markdown formatu. Jų struktūra nuosekli:
- Logotipo antraštės vaizdas
- Pavadinimas ir tikslo išnaša
- Apžvalga, mokymosi tikslai, būtinos sąlygos
- Sąvokų aiškinimo skyriai su diagramomis
- Numeruoti pratimai su kodo blokais ir numatomais rezultatais
- Suvestinė lentelė, pagrindinės išvados, papildoma literatūra
- Nuoroda į kitą dalį

Redaguodami laboratorinių darbų turinį:
- Išlaikykite esamą Markdown formatavimo stilių ir skyrių hierarchiją.
- Kodo blokuose būtina nurodyti programavimo kalbą (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Kai operacinė sistema turi reikšmės, pateikite komandų variantus ir „bash“, ir „PowerShell“ apvalkalams.
- Naudokite `> **Note:**`, `> **Tip:**`, taip pat `> **Troubleshooting:**` išnašų stilius.
- Lentelėse naudojamas `| Header | Header |` vertikalių brūkšnių formatas.

## Kūrimo ir testavimo komandos

| Veiksmas | Komanda |
|--------|---------|
| **Python pavyzdžiai** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS pavyzdžiai** | `cd javascript && npm install && node <script>.mjs` |
| **C## pavyzdžiai** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (žiniatinklio)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C##** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C## (žiniatinklio)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Diagramų generavimas** | `npx mmdc -i <input>.mmd -o <output>.svg` (reikalingos root teisės `npm install`) |

## Išorinės priklausomybės

- **Foundry Local CLI** naudojamas CLI pratimams (`winget install Microsoft.FoundryLocal` arba `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Pasirenkama SDK **Foundry Local žiniatinklio tarnyba** teikia su „OpenAI“ suderinamą REST API dinaminiame prievade.
- Norint vykdyti bet kurį pavyzdį, nereikia debesijos paslaugų, API raktų ar „Azure“ prenumeratų.
- 10 dalyje (tinkintiems modeliams) taip pat reikia `onnxruntime-genai` ir atsisiunčiami modelio svoriai iš „Hugging Face“.

## Failai, kurių nereikėtų įtraukti į saugyklą

Failas `.gitignore` turėtų neįtraukti (ir daugumą jų neįtraukia):
- `.venv/` — „Python“ virtualiosios aplinkos
- `node_modules/` — npm priklausomybės
- `models/` — sukompiliuota ONNX modelio išvestis (— dideli dvejetainiai failai, kuriuos sugeneruoja 10 dalis)
- `cache_dir/` — „Hugging Face“ modelių atsisiuntimo talpykla
- `.olive-cache/` — „Microsoft Olive“ darbinis katalogas
- `samples/audio/*.wav` — sugeneruoti garso pavyzdžiai (iš naujo sugeneruojami naudojant `python samples/audio/generate_samples.py`)
- Standartiniai „Python“ kūrimo artefaktai (`__pycache__/`, `*.egg-info/`, `dist/`ir kt.)

## Licencija

MIT — žr. `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->