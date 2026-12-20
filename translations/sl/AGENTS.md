# Navodila za kodirne agente

Ta datoteka vsebuje kontekst za agente za kodiranje z umetno inteligenco (GitHub Copilot, Copilot Workspace, Codex itd&#46;) ki delujejo v tem repozitoriju&#46;

## Pregled projekta

To je **praktična delavnica** za izdelavo aplikacij z umetno inteligenco s platformo [Foundry Local](https://foundrylocal.ai) — lahkim izvajalnim okoljem, ki v celoti v napravi prenese, upravlja in streže jezikovne modele prek API&#45;ja, združljivega z OpenAI&#46; Delavnica vključuje vodnike po laboratorijskih vajah s podrobnimi navodili in izvajljive vzorce kode v jezikih Python, JavaScript in C#.

## Struktura repozitorija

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

## Podrobnosti o jezikih in ogrodjih

### Python
- **Lokacija:** `python/`, `zava-creative-writer-local/src/api/`
- **Odvisnosti:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Ključni paketi:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Podprto obdobje za delavnico:** Python 3.11–3.14 (Zahteva za povezovalnik Agent Framework)
- **Zagon:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Lokacija:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Odvisnosti:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Ključni paketi:** `foundry-local-sdk`, `openai`
- **SDK za Foundry Local:** Oba manifesta JavaScript določata `foundry-local-sdk` 2.5.0.
- **Sistem modulov:** Moduli ES (`.mjs` datoteke, `"type": "module"`)
- **Najnižja različica:** Node.js 22+
- **Zagon:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Lokacija:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Projektne datoteke:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Ključni paketi:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Cilj:** .NET 10.0 (pogojni TFM&#58; `net10.0-windows10.0.26100` v sistemu Windows, `net10.0` drugje)
- **Zagon:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Smernice za kodiranje

### Splošno
- Vsi vzorci kode so **samostojni primeri v eni datoteki** — brez skupnih knjižnic pripomočkov ali abstrakcij&#46;
- Vsak vzorec se po namestitvi lastnih odvisnosti izvede samostojno&#46;
- Ključi API&#45;ja so očitno lažni nadomestni primeri, kot sta `"foundry-local"` ali `"not-required"`.
- Dinamični URL lokalne storitve odkrijte med izvajanjem (`manager.urls[0]` v Pythonu in JavaScriptu), nato dodajte `/v1` za odjemalca OpenAI&#46;
- SDK za Foundry Local poskrbi za zagon storitve in odkrivanje končne točke; dajte prednost vzorcem SDK&#45;ja pred trdo kodiranimi vrati&#46;

### Python
- Uporabite `openai` SDK z `OpenAI(base_url=..., api_key="not-required")`.
- Inicializirajte `FoundryLocalManager` z `Configuration` iz `foundry_local_sdk`nato uporabite `FoundryLocalManager.instance` za življenjski cikel, ki ga upravlja SDK&#46;
- Pri pretakanju iterirajte po `stream` objektu z `for chunk in stream:`.
- Vzorčne datoteke ne vsebujejo opomb o tipih (da ostanejo vzorci za udeležence delavnice jedrnati).

### JavaScript
- Skladnja modula ES&#58; `import ... from "..."`.
- Ustvarite upravljalnik z `FoundryLocalManager.create({ appName })`, nato pridobite in naložite model prek `manager.catalog`.
- Za izvorni klepet uporabite `ChatSession`, `Request` in `Item`; uporabljajte `processStreamingRequest()` z `for await` ter sprostite sejo in upravljalnik&#46;
- Vzorec Whisper uporablja `AudioSession` in `Item.audioFromUri()`; preglejte vrnjeno `speechResult` besedilo&#46;
- Za vzorce HTTP, združljive z OpenAI, zaženite spletno storitev in uporabite `OpenAI` iz `"openai"` z odkritim URL&#45;jem&#46;
- Na najvišji ravni `await` se uporablja povsod&#46;

### C&#35;#
- Omogočene so nullable reference, implicitni usingi in &#46;NET 10&#46;
- Uporabite `FoundryLocalManager.CreateAsync()` in `manager.StartWebServiceAsync()` za življenjski cikel, ki ga upravlja SDK&#46;
- Pri pretakanju&#58; `CompleteChatStreaming()` z `foreach (var update in completionUpdates)`.
- Glavni `csharp/Program.cs` je usmerjevalnik CLI, ki preusmerja k statičnim `RunAsync()` metodam&#46;

### Klicanje orodij
- Podpora za klicanje orodij se razlikuje glede na model in različico; preverite aktualne metapodatke kataloga&#46;
- Sheme orodij sledijo obliki JSON za klicanje funkcij OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Pogovor sledi vzorcu z več izmenjavami&#58; uporabnik → pomočnik (tool_calls) → orodje (rezultati) → pomočnik (končni odgovor).
- Vrednost `tool_call_id` v sporočilih z rezultati orodij se mora ujemati z vrednostjo `id` iz klica orodja modela&#46;
- Vzorci uporabljajo odjemalce, združljive z OpenAI; C# določa orodja z `ChatTool.CreateFunctionTool()`.

### Odjemalci izvornega SDK&#45;ja
- SDK za JavaScript 2&#46;5&#46;0 podpira izvorna `ChatSession` in `AudioSession`različica&#46; Neposredni klici starejšega `ChatClient` in `AudioClient` so zastareli; `completeStreamingChat()` vrne asinhroni iterable&#46;
- Vzorec za klicanje orodij v JavaScriptu ohranja HTTP, združljiv z OpenAI, ker neposredno `ChatClient` preverjanje sporočil zavrne klice orodij pomočnika z ničelno vsebino&#46;
- Izvorni API&#45;ji se razlikujejo glede na različico SDK&#45;ja; uporabite primere iz [aktualne reference SDK&#45;ja](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) za nameščeni paket&#46;

### Modeli sklepanja
- Označevalniki sklepanja so odvisni od modela&#46; Pred razčlenjevanjem preverite dokumentacijo izbranega modela&#46;

## Vodniki po laboratorijskih vajah

Datoteke laboratorijskih vaj so v `labs/` v obliki Markdown&#46; Sledijo dosledni strukturi&#58;
- Slika z logotipom v glavi
- Naslov in oblaček s ciljem
- Pregled, učni cilji, predpogoji
- Razdelki z razlago konceptov in diagrami
- Oštevilčene vaje z bloki kode in pričakovanimi izhodi
- Zbirna tabela, ključne ugotovitve, dodatno branje
- Povezava za krmarjenje do naslednjega dela

Pri urejanju vsebine laboratorijskih vaj&#58;
- Ohranite obstoječi slog oblikovanja Markdown in hierarhijo razdelkov&#46;
- Bloki kode morajo določati jezik (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Za ukaze lupine navedite različici za bash in PowerShell, kadar je to odvisno od operacijskega sistema&#46;
- Uporabljajte `> **Note:**`, `> **Tip:**`in `> **Troubleshooting:**` sloge oblačkov&#46;
- Tabele uporabljajo `| Header | Header |` obliko s pokončnicami&#46;

## Ukazi za gradnjo in testiranje

| Dejanje | Ukaz |
|--------|---------|
| **Vzorci Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Vzorci JS** | `cd javascript && npm install && node <script>.mjs` |
| **C# vzorci** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **JavaScript Zava** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **JavaScript Zava** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **JavaScript Zava (splet)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **C Zava#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **C Zava# (splet)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI za Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Ustvarjanje diagramov** | `npx mmdc -i <input>.mmd -o <output>.svg` (zahteva pravice skrbnika `npm install`) |

## Zunanje odvisnosti

- **CLI za Foundry Local** se uporablja pri vajah za CLI (`winget install Microsoft.FoundryLocal` ali `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Izbirna komponenta SDK&#45;ja **spletna storitev Foundry Local** omogoča REST API, združljiv z OpenAI, na dinamičnih vratih&#46;
- Za izvajanje katerega koli vzorca niso potrebne storitve v oblaku, ključi API&#45;ja ali naročnine na Azure&#46;
- 10&#46; del (modele po meri) dodatno zahteva `onnxruntime-genai` in prenese uteži modela s Hugging Face&#46;

## Datoteke, ki jih ne smete vključiti v objavo

Datoteka `.gitignore` mora izključevati (in to velja za večino):
- `.venv/` — virtualna okolja Python
- `node_modules/` — odvisnosti npm
- `models/` — prevedeni izhodni podatki modela ONNX (velike binarne datoteke, ustvarjene v 10&#46; delu)
- `cache_dir/` — predpomnilnik prenosov modelov Hugging Face
- `.olive-cache/` — delovni imenik Microsoft Olive
- `samples/audio/*.wav` — ustvarjeni zvočni vzorci (ki jih je mogoče znova ustvariti prek `python samples/audio/generate_samples.py`)
- Standardni artefakti gradnje Python (`__pycache__/`, `*.egg-info/`, `dist/`, itd&#46;)

## Licenca

MIT — glejte `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->