# Pokyny pro kódovací agenty

Tento soubor poskytuje kontext pro AI kódovací agenty (GitHub Copilot, Copilot Workspace, Codex atd.) pracující v tomto úložišti.

## Přehled projektu

Jedná se o **praktický workshop** zaměřený na tvorbu aplikací s AI pomocí [Foundry Local](https://foundrylocal.ai) — odlehčeného běhového prostředí, které stahuje, spravuje a obsluhuje jazykové modely výhradně na zařízení prostřednictvím rozhraní API kompatibilního s OpenAI. Workshop zahrnuje podrobné návody k praktickým cvičením a spustitelné ukázky kódu v jazycích Python, JavaScript a C#.

## Struktura úložiště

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

## Podrobnosti o jazycích a frameworku

### Python
- **Umístění:** `python/`, `zava-creative-writer-local/src/api/`
- **Závislosti:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Klíčové balíčky:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Rozsah verzí podporovaných workshopem:** Python 3.11–3.14 (Požadavek na konektor Agent Framework)
- **Spuštění:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Umístění:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Závislosti:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Klíčové balíčky:** `foundry-local-sdk`, `openai`
- **SDK Foundry Local:** Oba manifesty JavaScriptu pevně určují verzi `foundry-local-sdk` 2.5.0.
- **Systém modulů:** Moduly ES (`.mjs` soubory, `"type": "module"`)
- **Minimální verze:** Node.js 22+
- **Spuštění:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Umístění:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Soubory projektu:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Klíčové balíčky:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Cíl:** .NET 10.0 (podmíněný TFM: `net10.0-windows10.0.26100` v systému Windows, `net10.0` jinde)
- **Spuštění:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Konvence kódování

### Obecné
- Všechny ukázky kódu jsou **samostatné příklady v jediném souboru** — nepoužívají sdílené knihovny nástrojů ani abstrakce.
- Každou ukázku lze spustit samostatně po instalaci vlastních závislostí.
- Klíče API jsou zřetelně označené jako falešné zástupné hodnoty, například `"foundry-local"` nebo `"not-required"`.
- Za běhu zjistěte dynamickou adresu URL místní služby (`manager.urls[0]` v Pythonu a JavaScriptu), pak připojte `/v1` pro klienta OpenAI.
- SDK Foundry Local zajišťuje spuštění služby a zjištění koncového bodu; upřednostňujte postupy využívající SDK před pevně zakódovanými porty.

### Python
- Používejte `openai` SDK s `OpenAI(base_url=..., api_key="not-required")`.
- Inicializujte `FoundryLocalManager` pomocí `Configuration` z `foundry_local_sdk`, pak použijte `FoundryLocalManager.instance` pro životní cyklus spravovaný SDK.
- Streamování: iterujte přes objekt `stream` pomocí objektu `for chunk in stream:`.
- V ukázkových souborech nepoužívejte typové anotace (ukázky tak zůstanou pro účastníky workshopu stručné).

### JavaScript
- Syntaxe modulů ES: `import ... from "..."`.
- Vytvořte správce pomocí `FoundryLocalManager.create({ appName })`, pak získejte a načtěte model prostřednictvím `manager.catalog`.
- Pro nativní chat použijte `ChatSession`, `Request` a `Item`; spotřebovávejte `processStreamingRequest()` pomocí `for await` a zlikvidujte relaci i správce.
- Ukázka Whisper používá `AudioSession` a `Item.audioFromUri()`; prohlédněte si vrácený `speechResult` text.
- Pro ukázky HTTP kompatibilní s OpenAI spusťte webovou službu a použijte `OpenAI` z `"openai"` s nalezenou adresou URL.
- Nejvyšší úroveň `await` se používá v celém projektu.

### C#
- Povolena podpora typů s možnou hodnotou null, implicitní direktivy using, .NET 10.
- Používejte `FoundryLocalManager.CreateAsync()` a `manager.StartWebServiceAsync()` pro životní cyklus spravovaný SDK.
- Streamování: `CompleteChatStreaming()` pomocí `foreach (var update in completionUpdates)`.
- Hlavní `csharp/Program.cs` je směrovač CLI, který předává požadavky statickým `RunAsync()` metodám.

### Volání nástrojů
- Podpora volání nástrojů se liší podle modelu a jeho varianty; zkontrolujte aktuální metadata katalogu.
- Schémata nástrojů se řídí formátem JSON pro volání funkcí OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Konverzace využívá vícesměrný vzor: uživatel → asistent (tool_calls) → nástroj (výsledky) → asistent (závěrečná odpověď).
- Hodnota `tool_call_id` ve zprávách s výsledkem nástroje se musí shodovat s hodnotou `id` z volání nástroje modelem.
- Ukázky používají klienty kompatibilní s OpenAI; C# definuje nástroje pomocí `ChatTool.CreateFunctionTool()`.

### Klienti nativního SDK
- SDK JavaScriptu 2.5.0 podporuje nativní `ChatSession` a `AudioSession`. Jeho starší přímá rozhraní `ChatClient` a `AudioClient` jsou zastaralá; `completeStreamingChat()` vrací asynchronní iterovatelný objekt.
- Ukázka volání nástrojů v JavaScriptu nadále používá HTTP kompatibilní s OpenAI, protože přímé `ChatClient` ověření zpráv odmítá volání nástrojů asistenta s obsahem null.
- Nativní rozhraní API se liší podle verze SDK; používejte příklady z [aktuální referenční dokumentace SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) pro nainstalovaný balíček.

### Modely s uvažováním
- Značky uvažování jsou specifické pro konkrétní model. Než je začnete zpracovávat, zkontrolujte dokumentaci vybraného modelu.

## Návody k praktickým cvičením

Soubory praktických cvičení jsou ve složce `labs/` ve formátu Markdown. Mají jednotnou strukturu:
- Obrázek loga v záhlaví
- Název a rámeček s cílem
- Přehled, cíle výuky, předpoklady
- Části s vysvětlením konceptů a diagramy
- Číslovaná cvičení s bloky kódu a očekávaným výstupem
- Souhrnná tabulka, klíčové poznatky, další četba
- Odkaz na další část

Při úpravách obsahu praktických cvičení:
- Zachovejte stávající styl formátování Markdownu a hierarchii oddílů.
- U bloků kódu vždy uveďte jazyk (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- U příkazů shellu poskytněte varianty pro bash i PowerShell, pokud záleží na operačním systému.
- Používejte `> **Note:**`, `> **Tip:**`, a `> **Troubleshooting:**` styly rámečků s informacemi.
- Tabulky používejte ve `| Header | Header |` formátu s oddělovači svislými čarami.

## Příkazy pro sestavení a testování

| Akce | Příkaz |
|--------|---------|
| **Ukázky Pythonu** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Ukázky JS** | `cd javascript && npm install && node <script>.mjs` |
| **Ukázky# C** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Generování diagramů** | `npx mmdc -i <input>.mmd -o <output>.svg` (vyžaduje root `npm install`) |

## Externí závislosti

- **CLI Foundry Local** se používá pro cvičení s CLI (`winget install Microsoft.FoundryLocal` nebo `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Volitelná **webová služba Foundry Local** zpřístupňuje rozhraní REST API kompatibilní s OpenAI na dynamickém portu.
- Ke spuštění žádné ukázky nejsou potřeba cloudové služby, klíče API ani předplatná Azure.
- Část 10 (vlastní modely) navíc vyžaduje `onnxruntime-genai` a stahuje váhy modelů z Hugging Face.

## Soubory, které se nemají commitovat

Soubor `.gitignore` by měl vyloučit (a u většiny z nich to dělá):
- `.venv/` — virtuální prostředí Pythonu
- `node_modules/` — závislosti npm
- `models/` — zkompilovaný výstup modelu ONNX (velké binární soubory vytvořené v části 10)
- `cache_dir/` — mezipaměť stažených modelů Hugging Face
- `.olive-cache/` — pracovní adresář Microsoft Olive
- `samples/audio/*.wav` — vygenerované zvukové ukázky (lze znovu vytvořit pomocí `python samples/audio/generate_samples.py`)
- Standardní artefakty sestavení Pythonu (`__pycache__/`, `*.egg-info/`, `dist/`, atd.)

## Licence

MIT — viz `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->