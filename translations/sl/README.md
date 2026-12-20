<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Delavnica Foundry Local – izdelava aplikacij umetne inteligence v napravi

Praktična delavnica o izvajanju jezikovnih modelov v vašem računalniku in izdelavi inteligentnih aplikacij z [Foundry Local](https://foundrylocal.ai) in [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Kaj je Foundry Local?** Foundry Local je lahkotno izvajalno okolje, ki omogoča prenos, upravljanje in streženje jezikovnih modelov v celoti v vaši strojni opremi. Ponuja **API, združljiv z OpenAI** zato se lahko poveže vsako orodje ali SDK, ki podpira OpenAI – brez potrebe po računu v oblaku.

### 🌐 Podpora za več jezikov

#### Podprto z dejanjem GitHub Action (Samodejno in vedno posodobljeno)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabščina](../ar/README.md) | [bengalščina](../bn/README.md) | [bolgarščina](../bg/README.md) | [burmanščina (Mjanmar)](../my/README.md) | [kitajščina (poenostavljena)](../zh-CN/README.md) | [kitajščina (tradicionalna, Hongkong)](../zh-HK/README.md) | [kitajščina (tradicionalna, Makav)](../zh-MO/README.md) | [kitajščina (tradicionalna, Tajvan)](../zh-TW/README.md) | [hrvaščina](../hr/README.md) | [češčina](../cs/README.md) | [danščina](../da/README.md) | [nizozemščina](../nl/README.md) | [estonščina](../et/README.md) | [finščina](../fi/README.md) | [francoščina](../fr/README.md) | [nemščina](../de/README.md) | [grščina](../el/README.md) | [hebrejščina](../he/README.md) | [hindijščina](../hi/README.md) | [madžarščina](../hu/README.md) | [indonezijščina](../id/README.md) | [italijanščina](../it/README.md) | [japonščina](../ja/README.md) | [kanadščina](../kn/README.md) | [kmerščina](../km/README.md) | [korejščina](../ko/README.md) | [litovščina](../lt/README.md) | [malajščina](../ms/README.md) | [malajalamščina](../ml/README.md) | [maratščina](../mr/README.md) | [nepalščina](../ne/README.md) | [nigerijska pidžinščina](../pcm/README.md) | [norveščina](../no/README.md) | [perzijščina (farsi)](../fa/README.md) | [poljščina](../pl/README.md) | [portugalščina (Brazilija)](../pt-BR/README.md) | [portugalščina (Portugalska)](../pt-PT/README.md) | [pandžabščina (gurmukhi)](../pa/README.md) | [romunščina](../ro/README.md) | [ruščina](../ru/README.md) | [srbščina (cirilica)](../sr/README.md) | [slovaščina](../sk/README.md) | [slovenščina](./README.md) | [španščina](../es/README.md) | [svahilščina](../sw/README.md) | [švedščina](../sv/README.md) | [tagalogščina (filipinščina)](../tl/README.md) | [tamilščina](../ta/README.md) | [telugujščina](../te/README.md) | [tajščina](../th/README.md) | [turščina](../tr/README.md) | [ukrajinščina](../uk/README.md) | [urdujščina](../ur/README.md) | [vietnamščina](../vi/README.md)

> **Raje klonirate lokalno?**
>
> To skladišče vključuje prevode v več kot 50 jezikov, kar znatno poveča velikost prenosa. Če želite klonirati brez prevodov, uporabite delni prenos (sparse checkout):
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
> Tako dobite vse, kar potrebujete za dokončanje tečaja, prenos pa bo precej hitrejši.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Učni cilji

Po koncu te delavnice boste znali:

| # | Cilj |
|---|-----------|
| 1 | Namestiti Foundry Local in upravljati modele z vmesnikom CLI |
| 2 | Obvladati API SDK-ja Foundry Local za programsko upravljanje modelov |
| 3 | Povezati se z lokalnim strežnikom za sklepanje z uporabo jezikov Python, JavaScript in C# SDK-ji |
| 4 | Izdelati cevovod za generiranje z dopolnjevanjem iz pridobljenih podatkov (RAG) ki odgovore utemelji na vaših podatkih |
| 5 | Ustvariti agente umetne inteligence s trajnimi navodili in osebnostmi |
| 6 | Orkestrirati poteke dela z več agenti in povratnimi zankami |
| 7 | Raziščite aplikacijo za zaključni projekt, pripravljeno za produkcijo – Zava Creative Writer |
| 8 | Izdelati ogrodja za vrednotenje z zlatimi nabori podatkov in ocenjevanjem z modelom LLM kot sodnikom |
| 9 | Prepisati zvok z Whisper – pretvorba govora v besedilo v napravi z uporabo SDK-ja Foundry Local |
| 10 | Prevesti in zagnati modele po meri ali modele Hugging Face z ONNX Runtime GenAI in Foundry Local |
| 11 | Omogočiti lokalnim modelom klicanje zunanjih funkcij z vzorcem klicanja orodij |
| 12 | Izdelati uporabniški vmesnik v brskalniku za Zava Creative Writer s pretakanjem v realnem času |

---

## Predpogoji

| Zahteva | Podrobnosti |
|-------------|---------|
| **Strojna oprema** | Zahteve se razlikujejo glede na model in ponudnika izvajanja; za izbrano različico zagotovite dovolj pomnilnika in prostora na disku. |
| **Operacijski sistem** | Windows, macOS v računalnikih Apple Silicon ali podprt Linux. Oglejte si [podprte platforme](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **CLI Foundry Local** | Namestite prek `winget install Microsoft.FoundryLocal` (Windows) ali `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Podrobnosti o namestitvi najdete v [referenčnem priročniku za CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) in [različicah](https://github.com/microsoft/Foundry-Local/releases) . |
| **Jezikovna izvajalna okolja** | **Python 3.11–3.14**, **.NET 10 SDK**, ali **Node.js 22+**, odvisno od izbrane učne poti |
| **Git** | Za kloniranje tega skladišča |

---

## Uvod

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Jezik | Hitri začetek |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Deli delavnice

### 1. del: Uvod v Foundry Local

**Vodnik po laboratorijski vaji:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Kaj je Foundry Local in kako deluje
- Namestitev CLI-ja v sistemih Windows in macOS
- Raziskovanje modelov – pregled, prenos, izvajanje
- Razumevanje vzdevkov modelov in dinamičnih vrat

---

### 2. del: Poglobljen pregled SDK-ja Foundry Local

**Vodnik po laboratorijski vaji:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Zakaj pri razvoju aplikacij uporabiti SDK namesto CLI-ja
- Trenutni vzorci uporabe SDK-jev za Python, JavaScript in C#
- Upravljanje storitev, pregled kataloga, življenjski cikel modelov (prenos, nalaganje, razlaganje)
- Vzorci hitrega začetka: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metapodatki modelov, vzdevki in izbira različice glede na strojno opremo

---

### 3. del: SDK-ji in API-ji

**Vodnik po laboratorijski vaji:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Povezovanje s Foundry Local iz jezikov Python, JavaScript in C#
- Uporaba SDK-ja Foundry Local za programsko upravljanje storitve
- Pretakanje dopolnitev klepeta prek API-ja, združljivega z OpenAI
- Referenca metod SDK-ja za vsak jezik

**Vzorčna koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Osnovno pretakanje klepeta |
| C# | `csharp/BasicChat.cs` | Pretakanje klepeta z .NET |
| JavaScript | `javascript/foundry-local.mjs` | Pretakanje klepeta z Node.js |

---

### 4. del: Generiranje z dopolnjevanjem iz pridobljenih podatkov (RAG)

**Vodnik po laboratorijski vaji:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Kaj je RAG in zakaj je pomemben
- Izdelava pomnilniške zbirke znanja
- Pridobivanje na podlagi prekrivanja ključnih besed z ocenjevanjem
- Sestavljanje sistemskih pozivov, utemeljenih na podatkih
- Izvajanje celotnega cevovoda RAG v napravi

**Vzorčna koda:**

| Jezik | Datoteka |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### 5. del: Izdelava agentov umetne inteligence

**Vodnik po laboratorijski vaji:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Kaj je agent umetne inteligence (v primerjavi s surovim klicem LLM)
- Vzorec `ChatAgent` in ogrodje Microsoft Agent Framework
- Sistemska navodila, osebnosti in večobratni pogovori
- Strukturirani izhod (JSON) agentov

**Vzorčna koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | En agent z ogrodjem Agent Framework |
| C# | `csharp/SingleAgent.cs` | En agent (vzorec ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | En agent (vzorec ChatAgent) |

---

### 6. del: Poteki dela z več agenti

**Vodnik po laboratorijski vaji:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Cevovodi z več agenti: raziskovalec → pisec → urednik
- Zaporedna orkestracija in povratne zanke
- Skupna konfiguracija in strukturirani prenosi
- Načrtovanje lastnega poteka dela z več agenti

**Vzorčna koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Cevovod s tremi agenti |
| C# | `csharp/MultiAgent.cs` | Cevovod s tremi agenti |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Cevovod s tremi agenti |

---

### 7. del: Zava Creative Writer – zaključna aplikacija

**Vodnik po laboratorijski vaji:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Aplikacija z več agenti v slogu produkcijske rešitve s 4 specializiranimi agenti
- Zaporedni cevovod s povratnimi zankami, ki jih vodi ocenjevalnik
- Pretakanje izhoda, iskanje po katalogu izdelkov, strukturirani prenosi JSON
- Celotna implementacija v Pythonu (FastAPI), JavaScript (CLI Node.js)in C# (konzola .NET)

**Vzorčna koda:**

| Jezik | Imenik | Opis |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Spletna storitev FastAPI z orkestratorjem |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Aplikacija CLI Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Konzolna aplikacija .NET 10 |

---

### 8. del: Razvoj na podlagi vrednotenja

**Vodnik po laboratorijski vaji:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Izdelajte sistematično ogrodje za vrednotenje agentov umetne inteligence z zlatimi nabori podatkov
- Preverjanja na podlagi pravil (dolžina, pokritost s ključnimi besedami, prepovedani izrazi) + ocenjevanje z modelom LLM kot sodnikom
- Primerjava različic pozivov drugo ob drugi z zbirnimi preglednicami rezultatov
- Vzorec agenta Zava Editor iz 7. dela razširi v zbirko testov brez povezave
- Python, JavaScript in C# učne poti

**Vzorčna koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Ogrodje za vrednotenje |
| C# | `csharp/AgentEvaluation.cs` | Ogrodje za vrednotenje |
| JavaScript | `javascript/foundry-local-eval.mjs` | Ogrodje za vrednotenje |

---

### 9. del: Prepis govora z Whisper

**Vodnik po laboratorijski vaji:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Pretvarjanje govora v besedilo z uporabo OpenAI Whisper, ki se izvaja lokalno
- Obdelava zvoka z mislijo na zasebnost – zvok nikoli ne zapusti vaše naprave
- Python, JavaScript in C# učne poti; vzorec za JavaScript uporablja izvorni `AudioSession`
- Vključuje vzorčne zvočne datoteke z motivi Zava za praktično vajo

**Vzorčna koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Prepis govora z Whisper |
| C# | `csharp/WhisperTranscription.cs` | Prepisovanje govora Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Prepisovanje govora Whisper |

> **Opomba:** Primeri uporabljajo Foundry Local SDK za prenos in nalaganje modela Whisper, nato pa za prepisovanje uporabljajo izvorne zvočne seje ali odjemalce. V katalogu preverite razpoložljive vzdevke za Whisper. Za prenos modelov je potreben dostop do interneta; sklepanje poteka lokalno.

---

### 10. del: Uporaba modelov po meri ali modelov Hugging Face

**Navodila za laboratorijsko vajo:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Prevajanje modelov Hugging Face v optimizirano obliko ONNX z gradnikom modelov ONNX Runtime GenAI
- Prevajanje, prilagojeno strojni opremi (CPE, grafični procesor NVIDIA, DirectML, WebGPU) in kvantizacija (int4, fp16, bf16)
- Ustvarjanje konfiguracijskih datotek za predloge klepeta za Foundry Local
- Dodajanje prevedenih modelov v predpomnilnik Foundry Local
- Zagon modelov po meri prek CLI-ja, API-ja REST in SDK-ja OpenAI
- Referenčni primer: prevajanje modela Qwen/Qwen3-0.6B od začetka do konca

---

### 11. del: Klicanje orodij z lokalnimi modeli

**Navodila za laboratorijsko vajo:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Omogočite lokalnim modelom klicanje zunanjih funkcij (orodij/klicanje funkcij)
- Določanje shem orodij z obliko za klicanje funkcij OpenAI
- Upravljanje poteka pogovora z več izmenjavami in klicanjem orodij
- Lokalno izvajanje klicev orodij in vračanje rezultatov modelu
- Pred uporabo klicanja orodij preverite zmogljivosti modela
- Za klicanje orodij uporabite odjemalce, združljive z OpenAI

**Vzorčna koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Klicanje orodij za vreme/in prebivalstvo |
| C# | `csharp/ToolCalling.cs` | Klicanje orodij z .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Klicanje orodij z odjemalcem OpenAI |

---

### 12. del: Izdelava spletnega uporabniškega vmesnika za Zava Creative Writer

**Navodila za laboratorijsko vajo:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Dodajte vmesnik za brskalnik v Zava Creative Writer
- Postrezite skupni uporabniški vmesnik iz Pythona (FastAPI), JavaScript (HTTP strežnik Node.js), in C# (ASP.NET Core)
- V brskalniku obdelujte pretočni NDJSON z API-jema Fetch in ReadableStream
- Značke stanja agenta v živo in sprotno pretakanje besedila članka

**Koda (skupni uporabniški vmesnik):**

| Datoteka | Opis |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Postavitev strani |
| `zava-creative-writer-local/ui/style.css` | Oblikovanje |
| `zava-creative-writer-local/ui/app.js` | Logika branja toka in posodabljanja DOM-a |

**Dodatki zalednega sistema:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Posodobljeno za streženje statičnega uporabniškega vmesnika |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Nov strežnik HTTP, ki ovija orkestrator |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Nov minimalni projekt API-ja ASP.NET Core |

---

### 13. del: Delavnica je zaključena

**Navodila za laboratorijsko vajo:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Povzetek vsega, kar ste ustvarili v vseh 12 delih
- Dodatne zamisli za razširitev vaših aplikacij
- Povezave do virov in dokumentacije

---

## Struktura projekta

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

## Viri

| Vir | Povezava |
|----------|------|
| Spletno mesto Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Katalog modelov | [foundrylocal.ai/modeli](https://www.foundrylocal.ai/models) |
| Foundry Local na GitHubu | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Uvodni vodnik | [Microsoft Learn – Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Referenca SDK-ja Foundry Local | [Microsoft Learn – referenca SDK-ja](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn – Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licenca

Ta projekt je licenciran pod licenco [MIT](../../LICENSE).

---

**Srečno pri ustvarjanju! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->