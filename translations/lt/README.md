<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local praktinis seminaras – DI programų kūrimas įrenginyje

Praktinis seminaras, kuriame išmoksite paleisti kalbos modelius savo kompiuteryje ir kurti išmaniąsias programas naudodami [Foundry Local](https://foundrylocal.ai) ir [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Kas yra Foundry Local?** Foundry Local yra lengva vykdymo aplinka, leidžianti atsisiųsti, tvarkyti ir teikti kalbos modelius tiesiogiai jūsų aparatinėje įrangoje. Ji pateikia **su OpenAI suderinamą API** todėl prie jos gali prisijungti bet kuris su OpenAI veikiantis įrankis ar SDK – nereikia debesijos paskyros.

### 🌐 Daugiakalbystės palaikymas

#### Palaikoma naudojant GitHub Action (Automatizuota ir nuolat atnaujinama)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabų](../ar/README.md) | [Bengalų](../bn/README.md) | [Bulgarų](../bg/README.md) | [Birmiečių (Mianmaro)](../my/README.md) | [Kinų (Supaprastinta)](../zh-CN/README.md) | [Kinų (Tradicinė, Honkongas)](../zh-HK/README.md) | [Kinų (Tradicinė, Makao)](../zh-MO/README.md) | [Kinų (Tradicinė, Taivanas)](../zh-TW/README.md) | [Kroatų](../hr/README.md) | [Čekų](../cs/README.md) | [Danų](../da/README.md) | [Olandų](../nl/README.md) | [Estų](../et/README.md) | [Suomių](../fi/README.md) | [Prancūzų](../fr/README.md) | [Vokiečių](../de/README.md) | [Graikų](../el/README.md) | [Hebrajų](../he/README.md) | [Hindi](../hi/README.md) | [Vengrų](../hu/README.md) | [Indoneziečių](../id/README.md) | [Italų](../it/README.md) | [Japonų](../ja/README.md) | [Kanadų](../kn/README.md) | [Khmerų](../km/README.md) | [Korėjiečių](../ko/README.md) | [Lietuvių](./README.md) | [Malajų](../ms/README.md) | [Malajalių](../ml/README.md) | [Maratų](../mr/README.md) | [Nepaliečių](../ne/README.md) | [Nigerijos pidžinų](../pcm/README.md) | [Norvegų](../no/README.md) | [Persų (Farsi)](../fa/README.md) | [Lenkų](../pl/README.md) | [Portugalų (Brazilija)](../pt-BR/README.md) | [Portugalų (Portugalija)](../pt-PT/README.md) | [Pandžabų (Gurmukhi)](../pa/README.md) | [Rumunų](../ro/README.md) | [Rusų](../ru/README.md) | [Serbų (Kirilica)](../sr/README.md) | [Slovakų](../sk/README.md) | [Slovėnų](../sl/README.md) | [Ispanų](../es/README.md) | [Svahilių](../sw/README.md) | [Švedų](../sv/README.md) | [Tagalų (Filipiniečių)](../tl/README.md) | [Tamilų](../ta/README.md) | [Telugų](../te/README.md) | [Tajų](../th/README.md) | [Turkų](../tr/README.md) | [Ukrainiečių](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamiečių](../vi/README.md)

> **Norite klonuoti vietoje??**
>
> Šioje saugykloje yra daugiau nei 50 kalbų vertimų, todėl jos atsisiuntimo dydis gerokai didesnis. Jei norite klonuoti be vertimų, naudokite dalinį išsiregistravimą:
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
> Taip gausite viską, ko reikia kursui atlikti, ir atsisiuntimas bus gerokai greitesnis.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Mokymosi tikslai

Baigę šį praktinį seminarą galėsite:

| # | Tikslas |
|---|-----------|
| 1 | Įdiegti Foundry Local ir tvarkyti modelius naudojant CLI |
| 2 | Išmokti naudotis Foundry Local SDK API programiniam modelių valdymui |
| 3 | Prisijungti prie vietinio išvadų serverio naudojant Python, JavaScript ir C# SDK |
| 4 | Sukurti papildyta paieška generavimo (RAG) konvejerį, kuris atsakymus pagrindžia jūsų duomenimis |
| 5 | Kurti DI agentus su išliekančiomis instrukcijomis ir asmenybėmis |
| 6 | Organizuoti kelių agentų darbo sekas su grįžtamojo ryšio ciklais |
| 7 | Išnagrinėti gamybinio lygio baigiamąją programą – Zava Creative Writer |
| 8 | Kurti vertinimo sistemas su etaloniniais duomenų rinkiniais ir LLM, kaip vertintojo, įverčiais |
| 9 | Transkribuoti garsą su Whisper – atlikti kalbos vertimą į tekstą įrenginyje naudojant Foundry Local SDK |
| 10 | Kompiliuoti ir paleisti tinkintus arba Hugging Face modelius su ONNX Runtime GenAI ir Foundry Local |
| 11 | Leisti vietiniams modeliams iškviesti išorines funkcijas naudojant įrankių iškvietimo šabloną |
| 12 | Kurti naršyklės sąsają programai Zava Creative Writer su srautiniu duomenų perdavimu realiuoju laiku |

---

## Būtinosios sąlygos

| Reikalavimas | Išsami informacija |
|-------------|---------|
| **Aparatinė įranga** | Reikalavimai priklauso nuo modelio ir vykdymo teikėjo; pasirūpinkite pakankamai atminties ir vietos diske pasirinktam variantui. |
| **OS** | Windows, macOS su Apple silicon arba palaikoma Linux versija. Žr. [palaikomas platformas](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Įdiekite naudodami `winget install Microsoft.FoundryLocal` (Windows) arba `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Diegimo informacijos ieškokite [CLI žinyne](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ir [leidimuose](https://github.com/microsoft/Foundry-Local/releases) . |
| **Kalbos vykdymo aplinka** | **Python 3.11–3.14**, **.NET 10 SDK**, arba **Node.js 22+**, atsižvelgiant į pasirinktą mokymosi kryptį |
| **Git** | Šiai saugyklai klonuoti |

---

## Darbo pradžia

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Kalba | Greitoji pradžia |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Praktinio seminaro dalys

### 1 dalis. Darbo su Foundry Local pradžia

**Laboratorinio darbo vadovas:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Kas yra Foundry Local ir kaip ji veikia
- CLI diegimas Windows ir macOS sistemose
- Modelių tyrinėjimas – sąrašas, atsisiuntimas, paleidimas
- Modelių pseudonimų ir dinaminių prievadų supratimas

---

### 2 dalis. Išsamiau apie Foundry Local SDK

**Laboratorinio darbo vadovas:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Kodėl programoms kurti geriau naudoti SDK, o ne CLI
- Dabartiniai SDK šablonai, skirti Python, JavaScript ir C#
- Paslaugos valdymas, katalogo naršymas, modelio gyvavimo ciklas (atsisiuntimas, įkėlimas, iškrovimas)
- Greitosios pradžios šablonai: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Modelio metaduomenys, pseudonimai ir nuo aparatinės įrangos priklausantis varianto pasirinkimas

---

### 3 dalis. SDK ir API

**Laboratorinio darbo vadovas:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Prisijungimas prie Foundry Local naudojant Python, JavaScript ir C#
- Foundry Local SDK naudojimas paslaugai programiškai valdyti
- Pokalbio užbaigimų srautinis perdavimas naudojant su OpenAI suderinamą API
- Kiekvienos kalbos SDK metodų nuoroda

**Kodo pavyzdžiai:**

| Kalba | Failas | Aprašymas |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Paprastas srautinis pokalbis |
| C# | `csharp/BasicChat.cs` | Srautinis pokalbis su .NET |
| JavaScript | `javascript/foundry-local.mjs` | Srautinis pokalbis su Node.js |

---

### 4 dalis. Papildyta paieška generavimas (RAG)

**Laboratorinio darbo vadovas:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Kas yra RAG ir kodėl jis svarbus
- Atmintyje saugomos žinių bazės kūrimas
- Raktinių žodžių sutapimais pagrįsta paieška su įverčiais
- Pagrįstų sistemos raginimų sudarymas
- Viso RAG konvejerio paleidimas įrenginyje

**Kodo pavyzdžiai:**

| Kalba | Failas |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### 5 dalis. DI agentų kūrimas

**Laboratorinio darbo vadovas:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Kas yra DI agentas (palyginti su paprastu LLM iškvietimu)
- Šablonas `ChatAgent` ir Microsoft Agent Framework
- Sistemos instrukcijos, asmenybės ir kelių ėjimų pokalbiai
- Struktūrizuota išvestis (JSON) iš agentų

**Kodo pavyzdžiai:**

| Kalba | Failas | Aprašymas |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Vienas agentas su Agent Framework |
| C# | `csharp/SingleAgent.cs` | Vienas agentas (ChatAgent šablonas) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Vienas agentas (ChatAgent šablonas) |

---

### 6 dalis. Kelių agentų darbo sekos

**Laboratorinio darbo vadovas:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Kelių agentų konvejeriai: tyrėjas → rašytojas → redaktorius
- Nuoseklus organizavimas ir grįžtamojo ryšio ciklai
- Bendra konfigūracija ir struktūrizuotas rezultatų perdavimas
- Savo kelių agentų darbo sekos kūrimas

**Kodo pavyzdžiai:**

| Kalba | Failas | Aprašymas |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Trijų agentų konvejeris |
| C# | `csharp/MultiAgent.cs` | Trijų agentų konvejeris |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Trijų agentų konvejeris |

---

### 7 dalis. Zava Creative Writer – baigiamoji programa

**Laboratorinio darbo vadovas:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Gamybinio stiliaus kelių agentų programa su 4 specializuotais agentais
- Nuoseklus konvejeris su vertintojo valdomais grįžtamojo ryšio ciklais
- Srautinė išvestis, produktų katalogo paieška, struktūrizuotas JSON rezultatų perdavimas
- Visa realizacija naudojant Python (FastAPI), JavaScript (Node.js CLI)ir C# (.NET konsolė)

**Kodo pavyzdžiai:**

| Kalba | Aplankas | Aprašymas |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | FastAPI žiniatinklio paslauga su orkestratoriumi |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI programa |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 konsolės programa |

---

### 8 dalis. Vertinimu grįstas kūrimas

**Laboratorinio darbo vadovas:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Kurti sisteminę DI agentų vertinimo sistemą naudojant etaloninius duomenų rinkinius
- Taisyklėmis pagrįstos patikros (ilgis, raktinių žodžių aprėptis, draudžiami terminai) + LLM, kaip vertintojo, įverčiai
- Raginimų variantų palyginimas greta naudojant bendruosius įverčių rinkinius
- Išplečia 7 dalies Zava Editor agento šabloną į autonominį testų rinkinį
- Python, JavaScript ir C# mokymosi kryptys

**Kodo pavyzdžiai:**

| Kalba | Failas | Aprašymas |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Vertinimo sistema |
| C# | `csharp/AgentEvaluation.cs` | Vertinimo sistema |
| JavaScript | `javascript/foundry-local-eval.mjs` | Vertinimo sistema |

---

### 9 dalis. Balso transkribavimas naudojant Whisper

**Laboratorinio darbo vadovas:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Kalbos vertimas į tekstą naudojant vietoje paleidžiamą OpenAI Whisper
- Privatumu pagrįstas garso apdorojimas – garsas niekada nepalieka jūsų įrenginio
- Python, JavaScript ir C# mokymosi kryptys; JavaScript pavyzdyje naudojama savoji `AudioSession`
- Pateikiami Zava tematikos garso failų pavyzdžiai praktikai

**Kodo pavyzdžiai:**

| Kalba | Failas | Aprašymas |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper balso transkribavimas |
| C# | `csharp/WhisperTranscription.cs` | Whisper balso transkripcija |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper balso transkripcija |

> **Pastaba:** Pavyzdžiuose naudojamas Foundry Local SDK, kad būtų atsisiųstas ir įkeltas Whisper modelis, o tada transkribuojama naudojant vietines garso sesijas arba klientus. Galimų Whisper alternatyvių pavadinimų ieškokite kataloge. Modeliams atsisiųsti reikia interneto ryšio; išvados daromos vietoje.

---

### 10 dalis: pasirinktinių arba „Hugging Face“ modelių naudojimas

**Laboratorijos vadovas:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- „Hugging Face“ modelių kompiliavimas į optimizuotą ONNX formatą naudojant ONNX Runtime GenAI modelių kūrimo įrankį
- Kompiliavimas konkrečiai aparatinei įrangai (CPU, NVIDIA GPU, DirectML, WebGPU) ir kvantavimas (int4, fp16, bf16)
- Pokalbių šablonų konfigūracijos failų kūrimas, skirtas Foundry Local
- Kompiliuotų modelių įtraukimas į Foundry Local podėlį
- Pasirinktinių modelių vykdymas naudojant CLI, REST API ir OpenAI SDK
- Pavyzdys: Qwen kompiliavimas/Qwen3-0.6B nuo pradžios iki galo

---

### 11 dalis: įrankių iškvietimas naudojant vietinius modelius

**Laboratorijos vadovas:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Vietinių modelių įgalinimas išorinėms funkcijoms iškviesti (įrankių/funkcijų iškvietimas)
- Įrankių schemų apibrėžimas naudojant OpenAI funkcijų iškvietimo formatą
- Kelių ėjimų įrankių iškvietimo pokalbio eigos apdorojimas
- Įrankių iškvietimų vykdymas vietoje ir rezultatų grąžinimas modeliui
- Prieš naudojant įrankių iškvietimą, patikrinkite modelio galimybes
- Įrankių iškvietimui naudokite su OpenAI suderinamus klientus

**Kodo pavyzdžiai:**

| Kalba | Failas | Aprašas |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Įrankių iškvietimas naudojant orų/ir gyventojų skaičiaus įrankius |
| C# | `csharp/ToolCalling.cs` | Įrankių iškvietimas naudojant .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Įrankių iškvietimas naudojant OpenAI klientą |

---

### 12 dalis: Zava Creative Writer žiniatinklio sąsajos kūrimas

**Laboratorijos vadovas:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writer pritaikymas naršyklėje veikiančiai sąsajai
- Bendrosios sąsajos pateikimas naudojant Python (FastAPI), JavaScript (Node.js HTTP), ir C# (ASP.NET Core)
- Srautinio NDJSON apdorojimas naršyklėje naudojant Fetch API ir ReadableStream
- Tiesioginės agento būsenos žymos ir realiuoju laiku srautiniu būdu pateikiamas straipsnio tekstas

**Kodas (bendroji sąsaja):**

| Failas | Aprašas |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Puslapio išdėstymas |
| `zava-creative-writer-local/ui/style.css` | Stilių aprašai |
| `zava-creative-writer-local/ui/app.js` | Srauto skaitytuvo ir DOM atnaujinimo logika |

**Backend papildymai:**

| Kalba | Failas | Aprašas |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Atnaujinta, kad būtų pateikiama statinė sąsaja |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Naujas HTTP serveris, apgaubiantis orkestratorių |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Naujas ASP.NET Core minimalios API projektas |

---

### 13 dalis: praktinis seminaras baigtas

**Laboratorijos vadovas:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Visų 12 dalių metu sukurtų dalykų apžvalga
- Papildomos idėjos programoms plėsti
- Nuorodos į išteklius ir dokumentaciją

---

## Projekto struktūra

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

## Ištekliai

| Išteklius | Nuoroda |
|----------|------|
| Foundry Local svetainė | [foundrylocal.ai](https://foundrylocal.ai) |
| Modelių katalogas | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub saugykla | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Darbo pradžios vadovas | [„Microsoft Learn“ – Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK nuoroda | [„Microsoft Learn“ – SDK nuoroda](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [„Microsoft Learn“ – Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licencija

Šiam projektui taikoma [MIT licencija](../../LICENSE).

---

**Sėkmės kuriant! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->