# Juhised kodeerimisagentidele

See fail annab tausta (GitHub Copilotile, Copilot Workspace’ile, Codexile jne) selles hoidlas töötavatele&#46;

## Projekti ülevaade

See on **praktiline töötuba** tehisintellektirakenduste loomiseks [Foundry Local](https://foundrylocal.ai) — kerge käituskeskkond, mis laadib keelemudelid alla, haldab neid ja teenindab neid täielikult seadmes OpenAI&#45;ga ühilduva API kaudu&#46; Töötuba sisaldab samm&#45;sammult laborijuhendeid ja käivitatavaid koodinäiteid Pythonis, JavaScriptis ja C&#45;s&#46;#.

## Hoidla struktuur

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

## Keelte ja raamistike üksikasjad

### Python
- **Asukoht:** `python/`, `zava-creative-writer-local/src/api/`
- **Sõltuvused:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Olulised paketid:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Töötoas toetatud versioonivahemik:** Python 3.11–3.14 (Agent Frameworki konnektori nõue)
- **Käivitamine:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Asukoht:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Sõltuvused:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Olulised paketid:** `foundry-local-sdk`, `openai`
- **Foundry Locali SDK:** Mõlemas JavaScripti manifestis on fikseeritud versioon `foundry-local-sdk` 2.5.0.
- **Moodulisüsteem:** ES&#45;moodulid (`.mjs` failid, `"type": "module"`)
- **Minimaalne versioon:** Node.js 22+
- **Käivitamine:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Asukoht:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Projektifailid:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Olulised paketid:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Sihtversioon:** .NET 10.0 (tingimuslik TFM&#58; `net10.0-windows10.0.26100` Windowsis, `net10.0` mujal)
- **Käivitamine:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Kodeerimistavad

### Üldine
- Kõik koodinäited on **iseseisvad ühefaililised näited** — neis pole ühiseid utiliiditeeke ega abstraktsioone&#46;
- Iga näide töötab iseseisvalt pärast selle sõltuvuste paigaldamist&#46;
- API&#45;võtmed on selgelt võltsitud kohatäited, näiteks `"foundry-local"` või `"not-required"`.
- Leia käitusajal dünaamilise kohaliku teenuse URL (`manager.urls[0]` Pythonis ja JavaScriptis), seejärel lisa `/v1` OpenAI kliendi jaoks&#46;
- Foundry Locali SDK käivitab teenuse ja leiab lõpp&#45;punkti; eelista SDK mustreid kõvakodeeritud portidele&#46;

### Python
- Kasuta `openai` SDK&#45;d koos `OpenAI(base_url=..., api_key="not-required")`.
- Initsialiseeri `FoundryLocalManager` abil `Configuration` from `foundry_local_sdk`, seejärel kasuta `FoundryLocalManager.instance` SDK hallatava elutsükli jaoks&#46;
- Voogedastuse korral töötle ükshaaval `stream` objekti koos `for chunk in stream:`.
- Näitefailides pole tüübiannotatsioone (hoia näited töötoa õppijate jaoks lühikesed).

### JavaScript
- ES&#45;mooduli süntaks&#58; `import ... from "..."`.
- Loo haldur, kasutades `FoundryLocalManager.create({ appName })`, seejärel hangi ja laadi mudel läbi `manager.catalog`.
- Natiivse vestluse jaoks kasuta `ChatSession`, `Request` ja `Item`; töötle `processStreamingRequest()` koos `for await` ning vabasta seanss ja haldur&#46;
- Whisperi näide kasutab `AudioSession` ja `Item.audioFromUri()`; vaata tagastatud `speechResult` teksti&#46;
- OpenAI&#45;ga ühilduvate HTTP&#45;näidete puhul käivita veebiteenus ja kasuta `OpenAI` alates `"openai"` leitud URL&#45;iga&#46;
- Ülataseme `await` kasutatakse läbivalt&#46;

### C#
- Nullable on lubatud, implicit usings on kasutusel, &#46;NET 10&#46;
- Kasuta `FoundryLocalManager.CreateAsync()` ja `manager.StartWebServiceAsync()` SDK hallatava elutsükli jaoks&#46;
- Voogedastus&#58; `CompleteChatStreaming()` koos `foreach (var update in completionUpdates)`.
- Põhiline `csharp/Program.cs` on CLI&#45;ruuter, mis suunab päringud staatiliste `RunAsync()` meetodite juurde&#46;

### Tööriistakutsed
- Tööriistakutsete tugi oleneb mudelist ja variandist; kontrolli kehtivaid kataloogi metaandmeid&#46;
- Tööriistaskeemid järgivad OpenAI funktsioonikutsete JSON&#45;vormingut (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Vestluses kasutatakse mitmekäigulist mustrit&#58; kasutaja → assistent (tool_calls) → tööriist (tulemused) → assistent (lõplik vastus).
- Tööriistatulemuse sõnumites olev `tool_call_id` peab vastama `id` mudeli tööriistakutses olevale väärtusele&#46;
- Näidetes kasutatakse OpenAI&#45;ga ühilduvaid kliente; C# määratleb tööriistad, kasutades `ChatTool.CreateFunctionTool()`.

### Natiivsed SDK&#45;kliendid
- JavaScripti SDK 2&#46;5&#46;0 toetab natiivseid `ChatSession` ja `AudioSession`Selle pärand&#45;otse `ChatClient` ja `AudioClient` on aegunud; `completeStreamingChat()` tagastab asünkroonse itereeritava objekti&#46;
- JavaScripti tööriistakutsete näites kasutatakse endiselt OpenAI&#45;ga ühilduvat HTTP&#45;d, sest otse `ChatClient` sõnumite valideerimine lükkab null&#45;sisuga assistendi tööriistakutsed tagasi&#46;
- Natiivsed API&#45;d erinevad SDK versiooniti; kasuta [kehtiva SDK viite](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) näiteid installitud paketi jaoks&#46;

### Arutlusmudelid
- Arutlusmarkerid sõltuvad mudelist&#46; Enne nende parsimist vaata valitud mudeli dokumentatsiooni&#46;

## Laborijuhendid

Laborifailid asuvad kataloogis `labs/` Markdown&#45;failidena&#46; Nende struktuur on ühtne&#58;
- Logo päise pilt
- Pealkiri ja eesmärgi esiletõst
- Ülevaade, õpieesmärgid, eeltingimused
- Mõisteid selgitavad jaotised diagrammidega
- Nummerdatud harjutused koodiplokkide ja oodatava väljundiga
- Kokkuvõtlik tabel, põhipunktid, lisalugemine
- Navigeerimislink järgmisele osale

Laborisisu muutmisel&#58;
- Säilita olemasolev Markdowni vormindusstiil ja jaotiste hierarhia&#46;
- Koodiplokkidel peab olema määratud keel (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Esita shellikäskude puhul nii bash&#45; kui ka PowerShelli variandid, kui operatsioonisüsteem on oluline&#46;
- Kasuta `> **Note:**`, `> **Tip:**`ning `> **Troubleshooting:**` teavituskasti stiile&#46;
- Tabelites kasutatakse `| Header | Header |` püstkriipsudega vormingut&#46;

## Järgu&#45; ja testimiskäsud

| Tegevus | Käsk |
|--------|---------|
| **Pythoni näited** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS&#45;i näited** | `cd javascript && npm install && node <script>.mjs` |
| **C# näited** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (veeb)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (veeb)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Locali CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Diagrammide loomine** | `npx mmdc -i <input>.mmd -o <output>.svg` (nõuab root&#45;kasutaja õigusi `npm install`) |

## Välised sõltuvused

- **Foundry Locali CLI** kasutatakse CLI&#45;harjutustes (`winget install Microsoft.FoundryLocal` või `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK valikuline **Foundry Locali veebiteenus** pakub dünaamilises pordis OpenAI&#45;ga ühilduvat REST API&#45;t&#46;
- Ühegi näite käitamiseks pole vaja pilveteenuseid, API&#45;võtmeid ega Azure&#39;i tellimusi&#46;
- 10&#46; osa (kohandatud mudelid) vajab lisaks `onnxruntime-genai` ning laadib mudelite kaalud alla Hugging Face&#39;ist&#46;

## Failid, mida ei tohiks sisse kanda

Fail `.gitignore` peaks välistama (ja enamiku puhul teebki seda):
- `.venv/` — Pythoni virtuaalkeskkonnad
- `node_modules/` — npm&#45;i sõltuvused
- `models/` — kompileeritud ONNX&#45;mudeli väljund (suured binaarfailid, mis luuakse 10&#46; osas)
- `cache_dir/` — Hugging Face&#39;i mudelite allalaadimise vahemälu
- `.olive-cache/` — Microsoft Olive&#39;i töökataloog
- `samples/audio/*.wav` — loodud helinäidised (luuakse uuesti käsuga `python samples/audio/generate_samples.py`)
- Standardsed Pythoni järguartefaktid (`__pycache__/`, `*.egg-info/`, `dist/`, jne&#46;)

## Litsents

MIT — vaata `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->