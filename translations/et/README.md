<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Locali töötuba – tehisintellektirakenduste loomine seadmes

Praktiline töötuba keelemudelite käitamiseks oma arvutis ja intelligentsete rakenduste loomiseks, kasutades [Foundry Locali](https://foundrylocal.ai) ja [Microsoft Agent Frameworki](https://learn.microsoft.com/en-us/agent-framework/).

> **Mis on Foundry Local?** Foundry Local on kerge käituskeskkond, mis võimaldab keelemudeleid täielikult teie riistvaras alla laadida, hallata ja teenindada. See pakub **OpenAI-ga ühilduvat API-t** nii et sellega saab ühendada mis tahes OpenAI-t toetava tööriista või SDK – pilvekontot pole vaja.

### 🌐 Mitmekeelne tugi

#### GitHub Actionsi kaudu toetatud (Automatiseeritud ja alati ajakohane)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Araabia](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgaaria](../bg/README.md) | [Birma (Myanmar)](../my/README.md) | [Hiina (lihtsustatud)](../zh-CN/README.md) | [Hiina (traditsiooniline, Hongkong)](../zh-HK/README.md) | [Hiina (traditsiooniline, Macau)](../zh-MO/README.md) | [Hiina (traditsiooniline, Taiwan)](../zh-TW/README.md) | [Horvaatia](../hr/README.md) | [Tšehhi](../cs/README.md) | [Taani](../da/README.md) | [Hollandi](../nl/README.md) | [Eesti](./README.md) | [Soome](../fi/README.md) | [Prantsuse](../fr/README.md) | [Saksa](../de/README.md) | [Kreeka](../el/README.md) | [Heebrea](../he/README.md) | [Hindi](../hi/README.md) | [Ungari](../hu/README.md) | [Indoneesia](../id/README.md) | [Itaalia](../it/README.md) | [Jaapani](../ja/README.md) | [Kannada](../kn/README.md) | [Khmeeri](../km/README.md) | [Korea](../ko/README.md) | [Leedu](../lt/README.md) | [Malai](../ms/README.md) | [Malajalami](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeeria pidžin](../pcm/README.md) | [Norra](../no/README.md) | [Pärsia (Farsi)](../fa/README.md) | [Poola](../pl/README.md) | [Portugali (Brasiilia)](../pt-BR/README.md) | [Portugali (Portugal)](../pt-PT/README.md) | [Pandžabi (Gurmukhi)](../pa/README.md) | [Rumeenia](../ro/README.md) | [Vene](../ru/README.md) | [Serbia (Kirillitsa)](../sr/README.md) | [Slovaki](../sk/README.md) | [Sloveeni](../sl/README.md) | [Hispaania](../es/README.md) | [Suahiili](../sw/README.md) | [Rootsi](../sv/README.md) | [Tagalogi (Filipino)](../tl/README.md) | [Tamili](../ta/README.md) | [Telugu](../te/README.md) | [Tai](../th/README.md) | [Türgi](../tr/README.md) | [Ukraina](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnami](../vi/README.md)

> **Eelistate kloonida kohalikku arvutisse??**
>
> Selles hoidlas on üle 50 tõlke, mis suurendavad märkimisväärselt allalaaditavate andmete mahtu. Tõlgeteta kloonimiseks kasutage hõredat väljavõtet:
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
> Nii saate kõik kursuse läbimiseks vajaliku ja allalaadimine on palju kiirem.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Õpieesmärgid

Selle töötoa lõpuks oskate järgmist:

| # | Eesmärk |
|---|-----------|
| 1 | Installida Foundry Local ja hallata mudeleid CLI abil |
| 2 | Valdada Foundry Locali SDK API-t mudelite programmiliseks haldamiseks |
| 3 | Ühendada kohaliku järeldusserveriga, kasutades Pythonit, JavaScripti ja C# SDK-sid |
| 4 | Luua otsinguga täiendatud genereerimise (RAG) konveieri, mis seob vastused teie enda andmetega |
| 5 | Luua püsivate juhiste ja isiksustega tehisintellekti agente |
| 6 | Korraldada tagasisideahelatega mitme agendi töövooge |
| 7 | Tutvuda tootmiskõlbliku lõputöö rakendusega – Zava Creative Writeriga |
| 8 | Luua hindamisraamistikke kuldstandardandmestike ja LLM-i hindajapõhise punktiarvestusega |
| 9 | Transkribeerida heli Whisperiga – kõne tekstiks teisendamine seadmes Foundry Locali SDK abil |
| 10 | Kompileerida ja käitada kohandatud või Hugging Face'i mudeleid ONNX Runtime GenAI ja Foundry Localiga |
| 11 | Võimaldada kohalikel mudelitel tööriistakutsete mustri abil väliseid funktsioone kutsuda |
| 12 | Luua Zava Creative Writerile brauseripõhine kasutajaliides reaalajas voogedastusega |

---

## Eeltingimused

| Nõue | Üksikasjad |
|-------------|---------|
| **Riistvara** | Nõuded sõltuvad mudelist ja käituskeskkonna pakkujast; valitud variandi jaoks peab olema piisavalt mälu ja kettaruumi. |
| **Operatsioonisüsteem** | Windows, Apple'i kiibiga macOS või toetatud Linux. Vaadake [toetatud platvorme](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Locali CLI** | Installimine käsuga `winget install Microsoft.FoundryLocal` (Windows) või `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Vaadake [CLI juhendit](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ja [väljalaskeid](https://github.com/microsoft/Foundry-Local/releases) installimise üksikasjade kohta. |
| **Keelekeskkond** | **Python 3.11–3.14**, **.NET 10 SDK**, või **Node.js 22+**, olenevalt valitud õpperajast |
| **Git** | Selle hoidla kloonimiseks |

---

## Alustamine

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Keel | Kiirstart |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Töötoa osad

### 1. osa: Foundry Localiga alustamine

**Laborijuhend:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Mis on Foundry Local ja kuidas see töötab
- CLI installimine Windowsis ja macOS-is
- Mudelite uurimine – loetlemine, allalaadimine ja käitamine
- Mudelite pseudonüümide ja dünaamiliste portide mõistmine

---

### 2. osa: Foundry Locali SDK põhjalik käsitlus

**Laborijuhend:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Miks kasutada rakenduste arendamisel CLI asemel SDK-d
- Praegused SDK mustrid Pythonis, JavaScriptis ja C-s#
- Teenuste haldamine, kataloogi sirvimine ja mudeli elutsükkel (allalaadimine, laadimine, mahalaadimine)
- Kiirstardi mustrid: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Mudelite metaandmed, pseudonüümid ja riistvarast sõltuvate variantide valimine

---

### 3. osa: SDK-d ja API-d

**Laborijuhend:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Ühenduse loomine Foundry Localiga Pythonist, JavaScriptist ja C-st#
- Foundry Locali SDK kasutamine teenuse programmiliseks haldamiseks
- Vestluse lõpetuste voogedastus OpenAI-ga ühilduva API kaudu
- Iga keele SDK meetodite juhend

**Koodinäited:**

| Keel | Fail | Kirjeldus |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Lihtne voogedastusega vestlus |
| C# | `csharp/BasicChat.cs` | Voogedastusega vestlus .NET-is |
| JavaScript | `javascript/foundry-local.mjs` | Voogedastusega vestlus Node.js-is |

---

### 4. osa: otsinguga täiendatud genereerimine (RAG)

**Laborijuhend:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Mis on RAG ja miks see on oluline
- Mälusisese teadmistebaasi loomine
- Märksõnade kattuvusel põhinev otsing punktiarvestusega
- Põhjendatud süsteemiviipade koostamine
- Täieliku RAG-konveieri käitamine seadmes

**Koodinäited:**

| Keel | Fail |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### 5. osa: tehisintellekti agentide loomine

**Laborijuhend:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Mis on tehisintellekti agent (võrreldes tavalise LLM-i päringuga)
- Muster `ChatAgent` ja Microsoft Agent Framework
- Süsteemijuhised, isiksused ja mitme vooruga vestlused
- Struktureeritud väljund (JSON) agentidelt

**Koodinäited:**

| Keel | Fail | Kirjeldus |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Üksikagent Agent Frameworkiga |
| C# | `csharp/SingleAgent.cs` | Üksikagent (ChatAgenti muster) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Üksikagent (ChatAgenti muster) |

---

### 6. osa: mitme agendi töövood

**Laborijuhend:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Mitme agendi konveierid: uurija → kirjutaja → toimetaja
- Järjestikune orkestreerimine ja tagasisideahelad
- Jagatud konfiguratsioon ja struktureeritud üleandmised
- Oma mitme agendi töövoo kujundamine

**Koodinäited:**

| Keel | Fail | Kirjeldus |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Kolme agendi konveier |
| C# | `csharp/MultiAgent.cs` | Kolme agendi konveier |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Kolme agendi konveier |

---

### 7. osa: Zava Creative Writer – lõputöö rakendus

**Laborijuhend:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Tootmisrakenduse laadne nelja spetsialiseeritud agendiga rakendus
- Järjestikune konveier hindaja juhitavate tagasisideahelatega
- Väljundi voogedastus, tootekataloogist otsimine ja struktureeritud JSON-i üleandmised
- Täielik teostus Pythonis (FastAPI), JavaScript (Node.js CLI)ja C# (.NET-i konsoolirakendus)

**Koodinäited:**

| Keel | Kataloog | Kirjeldus |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | FastAPI veebiteenus orkestreerijaga |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js-i CLI-rakendus |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 konsoolirakendus |

---

### 8. osa: hindamispõhine arendus

**Laborijuhend:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Luua kuldstandardandmestike abil tehisintellekti agentide süsteemne hindamisraamistik
- Reeglipõhised kontrollid (pikkus, märksõnade katvus, keelatud terminid) + LLM-i hindajapõhine punktiarvestus
- Viibivariantide kõrvuti võrdlemine koondtulemustabelitega
- Laiendab 7. osas tutvustatud Zava Editori agendi mustri võrguühenduseta testikomplektiks
- Pythoni, JavaScripti ja C# õpperajad

**Koodinäited:**

| Keel | Fail | Kirjeldus |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Hindamisraamistik |
| C# | `csharp/AgentEvaluation.cs` | Hindamisraamistik |
| JavaScript | `javascript/foundry-local-eval.mjs` | Hindamisraamistik |

---

### 9. osa: kõne transkribeerimine Whisperiga

**Laborijuhend:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Kõne tekstiks transkribeerimine kohalikult käitatava OpenAI Whisperiga
- Privaatsust esikohale seadev helitöötlus – heli ei lahku kunagi teie seadmest
- Pythoni, JavaScripti ja C# õpperajad; JavaScripti näidis kasutab natiivset `AudioSession`
- Sisaldab praktiliste harjutuste jaoks Zava-teemalisi helinäidisfaile

**Koodinäited:**

| Keel | Fail | Kirjeldus |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisperiga kõne transkribeerimine |
| C# | `csharp/WhisperTranscription.cs` | Whisperi kõne transkribeerimine |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisperi kõne transkribeerimine |

> **Märkus:** Näidetes kasutatakse Foundry Local SDK-d Whisperi mudeli allalaadimiseks ja laadimiseks ning seejärel transkribeeritakse heli natiivsete heliseansside või klientide abil. Saadaolevaid Whisperi aliaseid vaadake kataloogist. Mudelite allalaadimiseks on vaja internetiühendust; järeldamine toimub kohapeal.

---

### 10. osa: kohandatud või Hugging Face'i mudelite kasutamine

**Laborijuhend:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Hugging Face'i mudelite kompileerimine optimeeritud ONNX-vormingusse ONNX Runtime GenAI mudeliehitajaga
- Riistvarapõhine kompileerimine (CPU, NVIDIA GPU, DirectML, WebGPU) ja kvantimine (int4, fp16, bf16)
- Vestlusmalli konfiguratsioonifailide loomine Foundry Locali jaoks
- Kompileeritud mudelite lisamine Foundry Locali vahemällu
- Kohandatud mudelite käitamine CLI, REST API ja OpenAI SDK kaudu
- Võrdlusnäide: Qweni kompileerimine/Qwen3-0.6B algusest lõpuni

---

### 11. osa: tööriistakutsed kohalike mudelitega

**Laborijuhend:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Võimaldage kohalikel mudelitel kutsuda väliseid funktsioone (tööriista/funktsioonikutse)
- Tööriistade skeemide määratlemine OpenAI funktsioonikutsete vormingus
- Mitme vooruga tööriistakutsete vestlusvoo haldamine
- Tööriistakutsete täitmine kohapeal ja tulemuste mudelile tagastamine
- Enne tööriistakutsete kasutamist kontrollige mudeli võimalusi
- Tööriistakutsete jaoks OpenAI-ga ühilduvate klientide kasutamine

**Koodinäited:**

| Keel | Fail | Kirjeldus |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Ilmaga seotud tööriistakutsed/rahvaarvu tööriistad |
| C# | `csharp/ToolCalling.cs` | .NET-i tööriistakutsed |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Tööriistakutsed OpenAI kliendiga |

---

### 12. osa: Zava Creative Writeri veebiliidese loomine

**Laborijuhend:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writerile brauseripõhise kasutajaliidese lisamine
- Jagatud kasutajaliidese teenindamine Pythoni abil (FastAPI), JavaScripti abil (Node.js HTTP)ja C# (ASP.NET Core)
- Voogedastatava NDJSON-i kasutamine brauseris Fetch API ja ReadableStreami abil
- Agendi reaalajas olekumärgid ja artikli teksti voogedastus

**Koodi (jagatud kasutajaliidese):**

| Fail | Kirjeldus |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Lehe paigutus |
| `zava-creative-writer-local/ui/style.css` | Kujundus |
| `zava-creative-writer-local/ui/app.js` | Voo lugeja ja DOM-i uuendamise loogika |

**Taustaprogrammi täiendused:**

| Keel | Fail | Kirjeldus |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Uuendatud staatilise kasutajaliidese teenindamiseks |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Uus HTTP-server, mis ümbritseb orkestreerijat |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Uus ASP.NET Core'i minimaalne API-projekt |

---

### 13. osa: töötuba on lõppenud

**Laborijuhend:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Kokkuvõte kõigest, mille olete kõigi 12 osa jooksul valmis ehitanud
- Edasised ideed rakenduste laiendamiseks
- Lingid ressurssidele ja dokumentatsioonile

---

## Projekti struktuur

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

## Ressursid

| Ressurss | Link |
|----------|------|
| Foundry Locali veebisait | [foundrylocal.ai](https://foundrylocal.ai) |
| Mudelite kataloog | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Locali GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Alustamisjuhend | [Microsoft Learn – Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Locali SDK viide | [Microsoft Learn – SDK viide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn – Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Litsents

Selle projekti litsents on [MIT-litsents](../../LICENSE).

---

**Head ehitamist! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->