# Pokyny pre kódovacích agentov

Tento súbor poskytuje kontext pre AI kódovacích agentov (GitHub Copilot, Copilot Workspace, Codex atď.) pracujúcich v tomto repozitári.

## Prehľad projektu

Ide o **praktický workshop** na vytváranie aplikácií s umelou inteligenciou pomocou [Foundry Local](https://foundrylocal.ai) — odľahčeného modulu runtime, ktorý sťahuje, spravuje a poskytuje jazykové modely výhradne v zariadení prostredníctvom rozhrania API kompatibilného s OpenAI. Workshop obsahuje podrobné návody na cvičenia a spustiteľné ukážky kódu v jazykoch Python, JavaScript a C#.

## Štruktúra repozitára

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

## Podrobnosti o jazykoch a frameworkoch

### Python
- **Umiestnenie:** `python/`, `zava-creative-writer-local/src/api/`
- **Závislosti:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Kľúčové balíky:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Podporované verzie pre workshop:** Python 3.11–3.14 (Požiadavka na konektor Agent Framework)
- **Spustenie:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Umiestnenie:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Závislosti:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Kľúčové balíky:** `foundry-local-sdk`, `openai`
- **Súprava SDK Foundry Local:** V oboch manifestoch JavaScriptu je pevne nastavená verzia `foundry-local-sdk` 2.5.0.
- **Modulový systém:** Moduly ES (`.mjs` súbory, `"type": "module"`)
- **Minimálna verzia:** Node.js 22+
- **Spustenie:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Umiestnenie:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Súbory projektu:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Kľúčové balíky:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Cieľ:** .NET 10.0 (podmienený TFM: `net10.0-windows10.0.26100` v systéme Windows, `net10.0` inde)
- **Spustenie:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Konvencie kódovania

### Všeobecné
- Všetky ukážky kódu sú **samostatné príklady v jednom súbore** — nepoužívajú zdieľané pomocné knižnice ani abstrakcie.
- Každá ukážka sa po nainštalovaní vlastných závislostí spúšťa samostatne.
- Kľúče API sú zreteľne označené ako fiktívne zástupné hodnoty, napríklad `"foundry-local"` alebo `"not-required"`.
- Dynamickú URL miestnej služby zisťujte za behu (`manager.urls[0]` v jazykoch Python a JavaScript), potom pridajte `/v1` pre klienta OpenAI.
- Súprava SDK Foundry Local zabezpečuje spustenie služby a zisťovanie koncového bodu; uprednostňujte vzory používania SDK pred pevne zadanými portmi.

### Python
- Použite `openai` SDK s `OpenAI(base_url=..., api_key="not-required")`.
- Inicializujte `FoundryLocalManager` pomocou `Configuration` z `foundry_local_sdk`a potom použite `FoundryLocalManager.instance` na spravovanie životného cyklu cez SDK.
- Pri streamovaní iterujte cez `stream` objekt s `for chunk in stream:`.
- V ukážkových súboroch sa nepoužívajú typové anotácie (ukážky majú byť stručné, aby sa v nich účastníci workshopu ľahko zorientovali).

### JavaScript
- Syntax modulov ES: `import ... from "..."`.
- Vytvorte správcu pomocou `FoundryLocalManager.create({ appName })`, potom získajte a načítajte model prostredníctvom `manager.catalog`.
- Pri natívnom chate použite `ChatSession`, `Request` a `Item`; spracúvajte `processStreamingRequest()` pomocou `for await` a uvoľnite reláciu aj správcu.
- Ukážka Whisper používa `AudioSession` a `Item.audioFromUri()`; skontrolujte vrátený `speechResult` text.
- V ukážkach HTTP kompatibilných s OpenAI spustite webovú službu a použite `OpenAI` z `"openai"` s nájdenou URL.
- Najvyššia úroveň `await` sa používa v celom projekte.

### C#
- Nullable je zapnuté, implicitné using direktívy, .NET 10.
- Použite `FoundryLocalManager.CreateAsync()` a `manager.StartWebServiceAsync()` na spravovanie životného cyklu cez SDK.
- Pri streamovaní: `CompleteChatStreaming()` s `foreach (var update in completionUpdates)`.
- Hlavný `csharp/Program.cs` je smerovač CLI, ktorý volá statické `RunAsync()` metódy.

### Volanie nástrojov
- Podpora volania nástrojov sa líši podľa modelu a jeho variantu; skontrolujte aktuálne metadáta katalógu.
- Schémy nástrojov používajú formát JSON pre volanie funkcií v OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Konverzácia používa vzor s viacerými ťahmi: používateľ → asistent (tool_calls) → nástroj (výsledky) → asistent (záverečná odpoveď).
- Hodnota `tool_call_id` v správach s výsledkami nástrojov sa musí zhodovať s hodnotou `id` z volania nástroja modelom.
- Ukážky používajú klientov kompatibilných s OpenAI; v jazyku C# sa nástroje definujú pomocou `ChatTool.CreateFunctionTool()`.

### Natívni klienti SDK
- Súprava SDK JavaScript 2.5.0 podporuje natívne `ChatSession` a `AudioSession`. Jej staršie priame `ChatClient` a `AudioClient` sú zastarané; `completeStreamingChat()` vracia asynchrónny iterovateľný objekt.
- Ukážka volania nástrojov v JavaScripte naďalej používa HTTP kompatibilné s OpenAI, pretože priame `ChatClient` overovanie správ odmieta volania nástrojov asistenta s nulovým obsahom.
- Natívne rozhrania API sa líšia podľa verzie SDK; použite príklady z [aktuálnej referenčnej dokumentácie SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) pre nainštalovaný balík.

### Modely s uvažovaním
- Značky uvažovania závisia od modelu. Pred ich spracovaním si pozrite dokumentáciu vybraného modelu.

## Návody na cvičenia

Súbory cvičení sa nachádzajú v adresári `labs/` vo formáte Markdown. Majú jednotnú štruktúru:
- Obrázok loga v záhlaví
- Názov a výzva s cieľom
- Prehľad, vzdelávacie ciele, predpoklady
- Časti s vysvetlením konceptov a diagramami
- Očíslované cvičenia s blokmi kódu a očakávaným výstupom
- Súhrnná tabuľka, kľúčové poznatky, ďalšie čítanie
- Odkaz na ďalšiu časť

Pri úprave obsahu cvičení:
- Zachovajte existujúci štýl formátovania Markdownu a hierarchiu sekcií.
- V blokoch kódu musí byť uvedený jazyk (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Ak záleží na operačnom systéme, uveďte pre príkazy shellu varianty pre bash aj PowerShell.
- Používajte `> **Note:**`, `> **Tip:**`, ako aj `> **Troubleshooting:**` štýly výziev.
- Tabuľky používajú formát `| Header | Header |` s oddeľovačmi zvislou čiarou.

## Príkazy na zostavenie a testovanie

| Akcia | Príkaz |
|--------|---------|
| **Ukážky Pythonu** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Ukážky JS** | `cd javascript && npm install && node <script>.mjs` |
| **C# ukážky** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Generovanie diagramov** | `npx mmdc -i <input>.mmd -o <output>.svg` (vyžaduje práva správcu `npm install`) |

## Externé závislosti

- **CLI Foundry Local** sa používa pri cvičeniach s CLI (`winget install Microsoft.FoundryLocal` alebo `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Voliteľná súčasť SDK, **webová služba Foundry Local** poskytuje REST API kompatibilné s OpenAI na dynamickom porte.
- Na spustenie ktorejkoľvek ukážky nie sú potrebné cloudové služby, kľúče API ani predplatné Azure.
- Časť 10 (vlastné modely) vyžaduje aj `onnxruntime-genai` a sťahuje váhy modelov zo služby Hugging Face.

## Súbory, ktoré by sa nemali odovzdávať do repozitára

Súbor `.gitignore` by mal vylúčiť (a pri väčšine z nich to aj robí):
- `.venv/` — virtuálne prostredia Pythonu
- `node_modules/` — závislosti npm
- `models/` — skompilovaný výstup modelu ONNX (veľké binárne súbory vytvorené v časti 10)
- `cache_dir/` — vyrovnávacia pamäť stiahnutých modelov Hugging Face
- `.olive-cache/` — pracovný adresár Microsoft Olive
- `samples/audio/*.wav` — vygenerované zvukové ukážky (opätovne vytvorené pomocou `python samples/audio/generate_samples.py`)
- Štandardné artefakty zostavenia Pythonu (`__pycache__/`, `*.egg-info/`, `dist/`, atď.)

## Licencia

MIT — pozrite si `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->