<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Workshop Foundry Local – vytváranie aplikácií s umelou inteligenciou priamo v zariadení

Praktický workshop o spúšťaní jazykových modelov na vlastnom počítači a vytváraní inteligentných aplikácií pomocou [Foundry Local](https://foundrylocal.ai) a [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Čo je Foundry Local?** Foundry Local je odľahčené prostredie, ktoré umožňuje sťahovať, spravovať a poskytovať jazykové modely priamo vo vašom zariadení. Ponúka **rozhranie API kompatibilné s OpenAI** vďaka čomu sa k nemu môže pripojiť každý nástroj alebo súprava SDK kompatibilná s OpenAI – bez potreby cloudového účtu.

### 🌐 Podpora viacerých jazykov

#### Podporované prostredníctvom akcie GitHub (Automatizované a vždy aktuálne)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabčina](../ar/README.md) | [Bengálčina](../bn/README.md) | [Bulharčina](../bg/README.md) | [Barmčina (Mjanmarsko)](../my/README.md) | [Čínština (Zjednodušená)](../zh-CN/README.md) | [Čínština (Tradičná, Hongkong)](../zh-HK/README.md) | [Čínština (Tradičná, Macao)](../zh-MO/README.md) | [Čínština (Tradičná, Taiwan)](../zh-TW/README.md) | [Chorvátčina](../hr/README.md) | [Čeština](../cs/README.md) | [Dánčina](../da/README.md) | [Holandčina](../nl/README.md) | [Estónčina](../et/README.md) | [Fínčina](../fi/README.md) | [Francúzština](../fr/README.md) | [Nemčina](../de/README.md) | [Gréčtina](../el/README.md) | [Hebrejčina](../he/README.md) | [Hindčina](../hi/README.md) | [Maďarčina](../hu/README.md) | [Indonézština](../id/README.md) | [Taliančina](../it/README.md) | [Japončina](../ja/README.md) | [Kannadčina](../kn/README.md) | [Khmerčina](../km/README.md) | [Kórejčina](../ko/README.md) | [Litovčina](../lt/README.md) | [Malajčina](../ms/README.md) | [Malajálamčina](../ml/README.md) | [Maráthčina](../mr/README.md) | [Nepálčina](../ne/README.md) | [Nigérijský pidžin](../pcm/README.md) | [Nórčina](../no/README.md) | [Perzština (Fársí)](../fa/README.md) | [Poľština](../pl/README.md) | [Portugalčina (Brazília)](../pt-BR/README.md) | [Portugalčina (Portugalsko)](../pt-PT/README.md) | [Pandžábčina (Gurmukhí)](../pa/README.md) | [Rumunčina](../ro/README.md) | [Ruština](../ru/README.md) | [Srbčina (Cyrilika)](../sr/README.md) | [Slovenčina](./README.md) | [Slovinčina](../sl/README.md) | [Španielčina](../es/README.md) | [Svahilčina](../sw/README.md) | [Švédčina](../sv/README.md) | [Tagalčina (Filipínčina)](../tl/README.md) | [Tamilčina](../ta/README.md) | [Telugčina](../te/README.md) | [Thajčina](../th/README.md) | [Turečtina](../tr/README.md) | [Ukrajinčina](../uk/README.md) | [Urdčina](../ur/README.md) | [Vietnamčina](../vi/README.md)

> **Uprednostňujete lokálne klonovanie?**
>
> Toto úložisko obsahuje preklady do viac ako 50 jazykov, čo výrazne zväčšuje veľkosť sťahovania. Ak chcete klonovať bez prekladov, použite čiastočné stiahnutie:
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
> Získate tak všetko potrebné na absolvovanie kurzu a stiahnutie bude oveľa rýchlejšie.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Ciele vzdelávania

Na konci tohto workshopu budete vedieť:

| # | Cieľ |
|---|-----------|
| 1 | Nainštalovať Foundry Local a spravovať modely pomocou CLI |
| 2 | Ovládať rozhranie API súpravy SDK Foundry Local na programovú správu modelov |
| 3 | Pripojiť sa k lokálnemu inferenčnému serveru pomocou súprav SDK pre Python, JavaScript a C# SDK |
| 4 | Vytvoriť proces generovania s rozšíreným vyhľadávaním (RAG) ktorý zakladá odpovede na vašich vlastných údajoch |
| 5 | Vytvárať agentov umelej inteligencie s trvalými pokynmi a osobnosťami |
| 6 | Orchestráciu pracovných postupov viacerých agentov so spätnou väzbou |
| 7 | Preskúmať produkčnú záverečnú aplikáciu – Zava Creative Writer |
| 8 | Vytvárať rámce na vyhodnocovanie pomocou zlatých dátových súborov a skórovania LLM-as-judge |
| 9 | Prepisovať zvuk pomocou Whisper – prevod reči na text priamo v zariadení prostredníctvom súpravy SDK Foundry Local |
| 10 | Kompilovať a spúšťať vlastné modely alebo modely z Hugging Face pomocou ONNX Runtime GenAI a Foundry Local |
| 11 | Umožniť lokálnym modelom volať externé funkcie pomocou vzoru volania nástrojov |
| 12 | Vytvoriť používateľské rozhranie v prehliadači pre Zava Creative Writer so streamovaním v reálnom čase |

---

## Predpoklady

| Požiadavka | Podrobnosti |
|-------------|---------|
| **Hardvér** | Požiadavky sa líšia podľa modelu a poskytovateľa vykonávania; vyhraďte dostatok pamäte a miesta na disku pre zvolený variant. |
| **Operačný systém** | Windows, macOS na počítačoch s čipmi Apple alebo podporovaný Linux. Pozrite si [podporované platformy](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **CLI Foundry Local** | Nainštalujte pomocou `winget install Microsoft.FoundryLocal` (Windows) alebo `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Podrobnosti o inštalácii nájdete v [referenčnej príručke CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) a [vydaniach](https://github.com/microsoft/Foundry-Local/releases) . |
| **Jazykové prostredie** | **Python 3.11–3.14**, **.SDK NET 10**, alebo **Node.js 22+**, v závislosti od zvolenej časti |
| **Git** | Na klonovanie tohto úložiska |

---

## Začíname

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Jazyk | Rýchly začiatok |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Časti workshopu

### Časť 1: Začíname s Foundry Local

**Príručka k laboratórnej úlohe:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Čo je Foundry Local a ako funguje
- Inštalácia CLI v systémoch Windows a macOS
- Preskúmanie modelov – výpis, sťahovanie, spúšťanie
- Porozumenie aliasom modelov a dynamickým portom

---

### Časť 2: Podrobný pohľad na súpravu SDK Foundry Local

**Príručka k laboratórnej úlohe:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Prečo pri vývoji aplikácií uprednostniť súpravu SDK pred CLI
- Aktuálne vzory používania súprav SDK pre Python, JavaScript a C#
- Správa služby, prehliadanie katalógu, životný cyklus modelu (sťahovanie, načítanie, uvoľnenie)
- Vzory rýchleho spustenia: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metadáta modelov, aliasy a výber variantu podľa hardvéru

---

### Časť 3: Súpravy SDK a rozhrania API

**Príručka k laboratórnej úlohe:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Pripojenie k Foundry Local z Pythonu, JavaScriptu a C#
- Používanie súpravy SDK Foundry Local na programovú správu služby
- Streamovanie dokončení chatu prostredníctvom rozhrania API kompatibilného s OpenAI
- Referenčná príručka metód súpravy SDK pre každý jazyk

**Ukážky kódu:**

| Jazyk | Súbor | Opis |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Základný streamovaný chat |
| C# | `csharp/BasicChat.cs` | Streamovaný chat s .NET |
| JavaScript | `javascript/foundry-local.mjs` | Streamovaný chat s Node.js |

---

### Časť 4: Generovanie s rozšíreným vyhľadávaním (RAG)

**Príručka k laboratórnej úlohe:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Čo je RAG a prečo je dôležitý
- Vytvorenie znalostnej bázy v pamäti
- Vyhľadávanie podľa prekryvu kľúčových slov so skórovaním
- Zostavenie systémových pokynov zakotvených v zdrojoch
- Spustenie kompletného procesu RAG priamo v zariadení

**Ukážky kódu:**

| Jazyk | Súbor |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Časť 5: Vytváranie agentov umelej inteligencie

**Príručka k laboratórnej úlohe:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Čo je agent umelej inteligencie (v porovnaní so samostatným volaním LLM)
- Vzor `ChatAgent` a Microsoft Agent Framework
- Systémové pokyny, osobnosti a konverzácie s viacerými ťahmi
- Štruktúrovaný výstup (JSON) od agentov

**Ukážky kódu:**

| Jazyk | Súbor | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Jeden agent so súpravou Agent Framework |
| C# | `csharp/SingleAgent.cs` | Jeden agent (vzor ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Jeden agent (vzor ChatAgent) |

---

### Časť 6: Pracovné postupy viacerých agentov

**Príručka k laboratórnej úlohe:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Postupy s viacerými agentmi: Výskumník → Autor → Editor
- Sekvenčná orchestrácia a spätná väzba
- Zdieľaná konfigurácia a štruktúrované odovzdávanie úloh
- Návrh vlastného pracovného postupu viacerých agentov

**Ukážky kódu:**

| Jazyk | Súbor | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Postup s tromi agentmi |
| C# | `csharp/MultiAgent.cs` | Postup s tromi agentmi |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Postup s tromi agentmi |

---

### Časť 7: Zava Creative Writer – záverečná aplikácia

**Príručka k laboratórnej úlohe:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Aplikácia v produkčnom štýle so 4 špecializovanými agentmi
- Sekvenčný proces so spätnou väzbou riadenou hodnotiteľom
- Streamovaný výstup, vyhľadávanie v katalógu produktov, štruktúrované odovzdávanie údajov JSON
- Kompletná implementácia v jazyku Python (FastAPI), JavaScript (CLI Node.js)a C# (konzola .NET)

**Ukážky kódu:**

| Jazyk | Adresár | Opis |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Webová služba FastAPI s orchestrátorom |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Aplikácia CLI Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Konzolová aplikácia .NET 10 |

---

### Časť 8: Vývoj riadený vyhodnocovaním

**Príručka k laboratórnej úlohe:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Vytvorenie systematického rámca na vyhodnocovanie agentov umelej inteligencie pomocou zlatých dátových súborov
- Kontroly založené na pravidlách (dĺžka, pokrytie kľúčových slov, zakázané výrazy) + skórovanie LLM-as-judge
- Porovnanie variantov pokynov vedľa seba pomocou súhrnných hodnotiacich prehľadov
- Rozšírenie vzoru agenta Zava Editor z časti 7 na offline testovaciu súpravu
- Časti pre Python, JavaScript a C# kurzu

**Ukážky kódu:**

| Jazyk | Súbor | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Rámec na vyhodnocovanie |
| C# | `csharp/AgentEvaluation.cs` | Rámec na vyhodnocovanie |
| JavaScript | `javascript/foundry-local-eval.mjs` | Rámec na vyhodnocovanie |

---

### Časť 9: Prepis reči pomocou Whisper

**Príručka k laboratórnej úlohe:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Prepis reči na text pomocou OpenAI Whisper spusteného lokálne
- Spracovanie zvuku s dôrazom na súkromie – zvuk nikdy neopustí vaše zariadenie
- Časti pre Python, JavaScript a C# ; ukážka v jazyku JavaScript používa natívny `AudioSession`
- Obsahuje ukážkové zvukové súbory s tematikou Zava na praktické cvičenia

**Ukážky kódu:**

| Jazyk | Súbor | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Prepis reči pomocou Whisper |
| C# | `csharp/WhisperTranscription.cs` | Prepis hlasu Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Prepis hlasu Whisper |

> **Poznámka:** Ukážky používajú Foundry Local SDK na stiahnutie a načítanie modelu Whisper a následný prepis pomocou natívnych zvukových relácií alebo klientov. Dostupné aliasy Whisper nájdete v katalógu. Sťahovanie modelov vyžaduje internetové pripojenie; inferencia prebieha lokálne.

---

### Časť 10: Používanie vlastných modelov alebo modelov z Hugging Face

**Návod na laboratórne cvičenie:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Kompilácia modelov Hugging Face do optimalizovaného formátu ONNX pomocou nástroja na tvorbu modelov ONNX Runtime GenAI
- Kompilácia špecifická pre hardvér (CPU, GPU NVIDIA, DirectML, WebGPU) a kvantizácia (int4, fp16, bf16)
- Vytváranie konfiguračných súborov šablón chatu pre Foundry Local
- Pridávanie skompilovaných modelov do vyrovnávacej pamäte Foundry Local
- Spúšťanie vlastných modelov cez CLI, REST API a OpenAI SDK
- Referenčný príklad: kompilácia modelu Qwen/Qwen3-0.6B od začiatku do konca

---

### Časť 11: Volanie nástrojov pomocou lokálnych modelov

**Návod na laboratórne cvičenie:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Umožnite lokálnym modelom volať externé funkcie (nástrojov/volanie funkcií)
- Definovanie schém nástrojov vo formáte volania funkcií OpenAI
- Spracovanie viacnásobnej konverzácie s volaním nástrojov
- Lokálne vykonávanie volaní nástrojov a odovzdávanie výsledkov modelu
- Pred použitím volania nástrojov skontrolujte možnosti modelu
- Používanie klientov kompatibilných s OpenAI na volanie nástrojov

**Ukážky kódu:**

| Jazyk | Súbor | Popis |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Volanie nástrojov na získanie informácií o počasí/a populačných nástrojov |
| C# | `csharp/ToolCalling.cs` | Volanie nástrojov pomocou .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Volanie nástrojov pomocou klienta OpenAI |

---

### Časť 12: Tvorba webového používateľského rozhrania pre Zava Creative Writer

**Návod na laboratórne cvičenie:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Pridanie frontendu založeného na prehliadači do Zava Creative Writer
- Obsluhovanie zdieľaného používateľského rozhrania pomocou Pythonu (FastAPI), JavaScript (HTTP servera Node.js)a C# (ASP.NET Core)
- Spracovanie streamovaného NDJSON v prehliadači pomocou Fetch API a ReadableStream
- Odznaky živého stavu agenta a streamovanie textu článku v reálnom čase

**Kód (zdieľané používateľské rozhranie):**

| Súbor | Popis |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Rozloženie stránky |
| `zava-creative-writer-local/ui/style.css` | Štýly |
| `zava-creative-writer-local/ui/app.js` | Logika čítania streamu a aktualizácie DOM |

**Doplnenia backendu:**

| Jazyk | Súbor | Popis |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Aktualizované na obsluhovanie statického používateľského rozhrania |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Nový HTTP server obalujúci orchestrátor |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Nový projekt minimálneho rozhrania API ASP.NET Core |

---

### Časť 13: Workshop je dokončený

**Návod na laboratórne cvičenie:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Zhrnutie všetkého, čo ste vytvorili vo všetkých 12 častiach
- Ďalšie nápady na rozšírenie vašich aplikácií
- Odkazy na zdroje a dokumentáciu

---

## Štruktúra projektu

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
| Webová lokalita Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Katalóg modelov | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local na GitHube | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Úvodná príručka | [Microsoft Learn – Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Referencia k Foundry Local SDK | [Microsoft Learn – referencia k SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn – Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licencia

Tento projekt sa poskytuje na základe licencie [licencie MIT](../../LICENSE).

---

**Veľa úspechov pri tvorbe! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->