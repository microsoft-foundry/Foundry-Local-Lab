<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Workshop Foundry Local – tvorba aplikací AI přímo v zařízení

Praktický workshop zaměřený na spouštění jazykových modelů na vlastním počítači a tvorbu inteligentních aplikací pomocí [Foundry Local](https://foundrylocal.ai) a [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Co je Foundry Local?** Foundry Local je nenáročné běhové prostředí, které umožňuje stahovat, spravovat a obsluhovat jazykové modely výhradně na vašem zařízení. Zpřístupňuje **API kompatibilní s OpenAI** takže se k němu může připojit jakýkoli nástroj nebo SDK, které podporují OpenAI – bez nutnosti cloudového účtu.

### 🌐 Podpora více jazyků

#### Podporováno pomocí GitHub Action (Automatizováno a vždy aktuální)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabština](../ar/README.md) | [Bengálština](../bn/README.md) | [Bulharština](../bg/README.md) | [Barmština (Myanmar)](../my/README.md) | [Čínština (Zjednodušená)](../zh-CN/README.md) | [Čínština (Tradiční, Hongkong)](../zh-HK/README.md) | [Čínština (Tradiční, Macao)](../zh-MO/README.md) | [Čínština (Tradiční, Tchaj-wan)](../zh-TW/README.md) | [Chorvatština](../hr/README.md) | [Čeština](./README.md) | [Dánština](../da/README.md) | [Nizozemština](../nl/README.md) | [Estonština](../et/README.md) | [Finština](../fi/README.md) | [Francouzština](../fr/README.md) | [Němčina](../de/README.md) | [Řečtina](../el/README.md) | [Hebrejština](../he/README.md) | [Hindština](../hi/README.md) | [Maďarština](../hu/README.md) | [Indonéština](../id/README.md) | [Italština](../it/README.md) | [Japonština](../ja/README.md) | [Kannadština](../kn/README.md) | [Khmérština](../km/README.md) | [Korejština](../ko/README.md) | [Litevština](../lt/README.md) | [Malajština](../ms/README.md) | [Malajálamština](../ml/README.md) | [Maráthština](../mr/README.md) | [Nepálština](../ne/README.md) | [Nigerijský pidžin](../pcm/README.md) | [Norština](../no/README.md) | [Perština (Fársí)](../fa/README.md) | [Polština](../pl/README.md) | [Portugalština (Brazílie)](../pt-BR/README.md) | [Portugalština (Portugalsko)](../pt-PT/README.md) | [Paňdžábština (Gurmukhí)](../pa/README.md) | [Rumunština](../ro/README.md) | [Ruština](../ru/README.md) | [Srbština (Cyrilice)](../sr/README.md) | [Slovenština](../sk/README.md) | [Slovinština](../sl/README.md) | [Španělština](../es/README.md) | [Svahilština](../sw/README.md) | [Švédština](../sv/README.md) | [Tagalog (Filipínština)](../tl/README.md) | [Tamilština](../ta/README.md) | [Telugština](../te/README.md) | [Thajština](../th/README.md) | [Turečtina](../tr/README.md) | [Ukrajinština](../uk/README.md) | [Urdština](../ur/README.md) | [Vietnamština](../vi/README.md)

> **Chcete raději naklonovat úložiště lokálně??**
>
> Toto úložiště obsahuje překlady do více než 50 jazyků, což výrazně zvětšuje objem stahovaných dat. Chcete-li klonovat bez překladů, použijte řídké načtení:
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
> Získáte tak vše potřebné k absolvování kurzu a stahování bude mnohem rychlejší.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Cíle výuky

Na konci tohoto workshopu budete umět:

| # | Cíl |
|---|-----------|
| 1 | Nainstalovat Foundry Local a spravovat modely pomocí CLI |
| 2 | Ovládat API Foundry Local SDK pro programovou správu modelů |
| 3 | Připojit se k místnímu inferenčnímu serveru pomocí jazyků Python, JavaScript a C# SDK |
| 4 | Vytvořit pipeline generování s rozšířeným vyhledáváním (RAG) která zakládá odpovědi na vašich vlastních datech |
| 5 | Vytvářet agenty AI s trvalými pokyny a osobnostmi |
| 6 | Koordinovat pracovní postupy více agentů se zpětnovazebními smyčkami |
| 7 | Prozkoumat ukázkovou aplikaci pro produkční prostředí – Zava Creative Writer |
| 8 | Vytvářet evaluační frameworky se zlatými datovými sadami a hodnocením LLM jako rozhodčím |
| 9 | Přepisovat zvuk pomocí Whisper – převod řeči na text přímo v zařízení pomocí Foundry Local SDK |
| 10 | Kompilovat a spouštět vlastní modely nebo modely z Hugging Face pomocí ONNX Runtime GenAI a Foundry Local |
| 11 | Umožnit místním modelům volat externí funkce pomocí vzoru volání nástrojů |
| 12 | Vytvářet uživatelské rozhraní pro Zava Creative Writer v prohlížeči s přenosem dat v reálném čase |

---

## Požadavky

| Požadavek | Podrobnosti |
|-------------|---------|
| **Hardware** | Požadavky se liší podle modelu a poskytovatele spouštění; vyhraďte dostatek paměti a místa na disku pro zvolenou variantu. |
| **Operační systém** | Windows, macOS na počítačích s Apple silicon nebo podporovaná distribuce Linuxu. Viz [podporované platformy](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Nainstalujte pomocí `winget install Microsoft.FoundryLocal` (Windows) nebo `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Podrobnosti instalace najdete v části [referenční příručka CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) a v sekci [vydání](https://github.com/microsoft/Foundry-Local/releases) . |
| **Jazykové prostředí** | **Python 3.11–3.14**, **.NET 10 SDK**, nebo **Node.js 22+**, podle zvolené studijní cesty |
| **Git** | Pro klonování tohoto úložiště |

---

## Začínáme

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Jazyk | Rychlý začátek |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Části workshopu

### Část 1: Začínáme s Foundry Local

**Průvodce cvičením:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Co je Foundry Local a jak funguje
- Instalace CLI ve Windows a macOS
- Prozkoumání modelů – výpis, stahování a spouštění
- Pochopení aliasů modelů a dynamických portů

---

### Část 2: Podrobný průvodce Foundry Local SDK

**Průvodce cvičením:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Proč při vývoji aplikací používat SDK místo CLI
- Aktuální vzory použití SDK pro Python, JavaScript a C#
- Správa služby, procházení katalogu, životní cyklus modelů (stahování, načítání, uvolňování)
- Vzory rychlého začátku: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metadata modelů, aliasy a výběr varianty podle hardwaru

---

### Část 3: SDK a API

**Průvodce cvičením:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Připojení k Foundry Local z jazyků Python, JavaScript a C#
- Použití Foundry Local SDK k programové správě služby
- Streamování dokončení chatu prostřednictvím API kompatibilního s OpenAI
- Referenční přehled metod SDK pro jednotlivé jazyky

**Ukázky kódu:**

| Jazyk | Soubor | Popis |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Základní streamovaný chat |
| C# | `csharp/BasicChat.cs` | Streamovaný chat s .NET |
| JavaScript | `javascript/foundry-local.mjs` | Streamovaný chat s Node.js |

---

### Část 4: Generování s rozšířeným vyhledáváním (RAG)

**Průvodce cvičením:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Co je RAG a proč je důležité
- Vytvoření znalostní báze v paměti
- Vyhledávání podle překryvu klíčových slov se skórováním
- Sestavení systémových pokynů, které odpovědi opírají o zdroje
- Spuštění kompletní pipeline RAG přímo v zařízení

**Ukázky kódu:**

| Jazyk | Soubor |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Část 5: Tvorba agentů AI

**Průvodce cvičením:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Co je agent AI (oproti přímému volání LLM)
- Vzor `ChatAgent` a Microsoft Agent Framework
- Systémové pokyny, osobnosti a vícekolové konverzace
- Strukturovaný výstup (JSON) od agentů

**Ukázky kódu:**

| Jazyk | Soubor | Popis |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Jediný agent s Agent Framework |
| C# | `csharp/SingleAgent.cs` | Jediný agent (vzor ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Jediný agent (vzor ChatAgent) |

---

### Část 6: Pracovní postupy více agentů

**Průvodce cvičením:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Pipeline více agentů: výzkumník → autor → editor
- Sekvenční koordinace a zpětnovazební smyčky
- Sdílená konfigurace a strukturované předávání úkolů
- Návrh vlastního pracovního postupu více agentů

**Ukázky kódu:**

| Jazyk | Soubor | Popis |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline se třemi agenty |
| C# | `csharp/MultiAgent.cs` | Pipeline se třemi agenty |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline se třemi agenty |

---

### Část 7: Zava Creative Writer – závěrečná aplikace

**Průvodce cvičením:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Aplikace ve stylu produkčního prostředí se 4 specializovanými agenty
- Sekvenční pipeline se zpětnovazebními smyčkami řízenými hodnotitelem
- Streamovaný výstup, vyhledávání v katalogu produktů, strukturované předávání dat ve formátu JSON
- Kompletní implementace v jazyce Python (FastAPI), JavaScript (CLI Node.js)a C# (konzole .NET)

**Ukázky kódu:**

| Jazyk | Adresář | Popis |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Webová služba FastAPI s orchestrátorem |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Aplikace CLI Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Konzolová aplikace .NET 10 |

---

### Část 8: Vývoj řízený evaluací

**Průvodce cvičením:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Vytvořte systematický evaluační framework pro agenty AI pomocí zlatých datových sad
- Kontroly založené na pravidlech (délka, pokrytí klíčových slov, zakázané výrazy) + hodnocení LLM jako rozhodčím
- Porovnání variant pokynů vedle sebe pomocí souhrnných hodnoticích přehledů
- Rozšiřuje vzor agenta Zava Editor z části 7 na offline testovací sadu
- jazyky Python, JavaScript a C# studijní cesty

**Ukázky kódu:**

| Jazyk | Soubor | Popis |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Evaluační framework |
| C# | `csharp/AgentEvaluation.cs` | Evaluační framework |
| JavaScript | `javascript/foundry-local-eval.mjs` | Evaluační framework |

---

### Část 9: Přepis řeči pomocí Whisper

**Průvodce cvičením:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Převod řeči na text pomocí OpenAI Whisper spuštěného lokálně
- Zpracování zvuku s důrazem na soukromí – zvuk nikdy neopustí vaše zařízení
- jazyky Python, JavaScript a C# studijní cesty; ukázka v JavaScriptu používá nativní `AudioSession`
- Obsahuje ukázkové zvukové soubory s motivem Zava pro praktické procvičení

**Ukázky kódu:**

| Jazyk | Soubor | Popis |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Přepis řeči pomocí Whisper |
| C# | `csharp/WhisperTranscription.cs` | Přepis hlasu pomocí Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Přepis hlasu pomocí Whisper |

> **Poznámka:** Ukázky používají Foundry Local SDK ke stažení a načtení modelu Whisper a poté k přepisu pomocí nativních zvukových relací nebo klientů. Dostupné aliasy Whisper najdete v katalogu. Stažení modelů vyžaduje připojení k internetu; inference probíhá místně.

---

### Část 10: Používání vlastních modelů nebo modelů Hugging Face

**Průvodce labem:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Kompilace modelů Hugging Face do optimalizovaného formátu ONNX pomocí nástroje ONNX Runtime GenAI model builder
- Kompilace specifická pro hardware (CPU, NVIDIA GPU, DirectML, WebGPU) a kvantizace (int4, fp16, bf16)
- Vytváření konfiguračních souborů šablon chatu pro Foundry Local
- Přidávání zkompilovaných modelů do mezipaměti Foundry Local
- Spouštění vlastních modelů pomocí CLI, REST API a OpenAI SDK
- Referenční příklad: kompilace modelu Qwen/Qwen3-0.6B od začátku do konce

---

### Část 11: Volání nástrojů pomocí místních modelů

**Průvodce labem:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Povolení místním modelům volat externí funkce (nástrojů/volání funkcí)
- Definování schémat nástrojů pomocí formátu volání funkcí OpenAI
- Zpracování vícekolového průběhu konverzace s voláním nástrojů
- Místní spouštění volání nástrojů a vracení výsledků modelu
- Před použitím volání nástrojů ověřte možnosti modelu
- Používání klientů kompatibilních s OpenAI pro volání nástrojů

**Ukázky kódu:**

| Jazyk | Soubor | Popis |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Volání nástrojů pro počasí/a počet obyvatel |
| C# | `csharp/ToolCalling.cs` | Volání nástrojů pomocí .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Volání nástrojů pomocí klienta OpenAI |

---

### Část 12: Vytvoření webového uživatelského rozhraní pro Zava Creative Writer

**Průvodce labem:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Přidání front-endu založeného na prohlížeči do Zava Creative Writer
- Zpřístupnění sdíleného uživatelského rozhraní z Pythonu (FastAPI), JavaScript (Node.js HTTP), a C# (ASP.NET Core)
- Zpracování streamovaného NDJSON v prohlížeči pomocí Fetch API a ReadableStream
- Živé odznaky stavu agenta a streamování textu článku v reálném čase

**Kód (sdílené uživatelské rozhraní):**

| Soubor | Popis |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Rozvržení stránky |
| `zava-creative-writer-local/ui/style.css` | Styly |
| `zava-creative-writer-local/ui/app.js` | Logika čtení streamu a aktualizace DOM |

**Doplnění back-endu:**

| Jazyk | Soubor | Popis |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Aktualizováno pro zpřístupňování statického uživatelského rozhraní |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Nový HTTP server obalující orchestrátor |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Nový projekt minimálního rozhraní API ASP.NET Core |

---

### Část 13: Konec workshopu

**Průvodce labem:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Shrnutí všeho, co jste vytvořili během všech 12 částí
- Další nápady na rozšíření vašich aplikací
- Odkazy na zdroje a dokumentaci

---

## Struktura projektu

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

## Zdroje

| Zdroj | Odkaz |
|----------|------|
| Web Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Katalog modelů | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local na GitHubu | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Průvodce pro začátečníky | [Microsoft Learn – Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Referenční příručka k Foundry Local SDK | [Microsoft Learn – referenční příručka k SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn – Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licence

Tento projekt je licencován pod [licencí MIT](../../LICENSE).

---

**Příjemné tvoření! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->