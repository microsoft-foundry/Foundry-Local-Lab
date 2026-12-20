<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Radionica Foundry Local – izrada AI aplikacija na uređaju

Praktična radionica o pokretanju jezičnih modela na vlastitom računalu i izradi inteligentnih aplikacija pomoću [Foundry Local](https://foundrylocal.ai) i [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Što je Foundry Local?** Foundry Local lagano je okruženje za izvršavanje koje vam omogućuje preuzimanje, upravljanje jezičnim modelima i njihovo posluživanje u potpunosti na vašem hardveru. Izlaže **API kompatibilan s OpenAI-jem** pa se svaki alat ili SDK koji podržava OpenAI može povezati s njim – bez potrebe za računom u oblaku.

### 🌐 Podrška za više jezika

#### Podržano putem GitHub Actionsa (Automatizirano i uvijek ažurno)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arapski](../ar/README.md) | [Bengalski](../bn/README.md) | [Bugarski](../bg/README.md) | [Burmanski (Mjanmar)](../my/README.md) | [Kineski (Pojednostavljeni)](../zh-CN/README.md) | [Kineski (Tradicionalni, Hong Kong)](../zh-HK/README.md) | [Kineski (Tradicionalni, Makao)](../zh-MO/README.md) | [Kineski (Tradicionalni, Tajvan)](../zh-TW/README.md) | [Hrvatski](./README.md) | [Češki](../cs/README.md) | [Danski](../da/README.md) | [Nizozemski](../nl/README.md) | [Estonski](../et/README.md) | [Finski](../fi/README.md) | [Francuski](../fr/README.md) | [Njemački](../de/README.md) | [Grčki](../el/README.md) | [Hebrejski](../he/README.md) | [Hindski](../hi/README.md) | [Mađarski](../hu/README.md) | [Indonezijski](../id/README.md) | [Talijanski](../it/README.md) | [Japanski](../ja/README.md) | [Kannada](../kn/README.md) | [Kmerski](../km/README.md) | [Korejski](../ko/README.md) | [Litavski](../lt/README.md) | [Malajski](../ms/README.md) | [Malajalamski](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalski](../ne/README.md) | [Nigerijski pidžin](../pcm/README.md) | [Norveški](../no/README.md) | [Perzijski (Farsi)](../fa/README.md) | [Poljski](../pl/README.md) | [Portugalski (Brazil)](../pt-BR/README.md) | [Portugalski (Portugal)](../pt-PT/README.md) | [Pandžapski (Gurmukhi)](../pa/README.md) | [Rumunjski](../ro/README.md) | [Ruski](../ru/README.md) | [Srpski (Ćirilica)](../sr/README.md) | [Slovački](../sk/README.md) | [Slovenski](../sl/README.md) | [Španjolski](../es/README.md) | [Svahili](../sw/README.md) | [Švedski](../sv/README.md) | [Tagalog (Filipinski)](../tl/README.md) | [Tamilski](../ta/README.md) | [Teluški](../te/README.md) | [Tajlandski](../th/README.md) | [Turski](../tr/README.md) | [Ukrajinski](../uk/README.md) | [Urdu](../ur/README.md) | [Vijetnamski](../vi/README.md)

> **Radije biste klonirali lokalno?**
>
> Ovo spremište sadrži prijevode na više od 50 jezika, što znatno povećava veličinu preuzimanja. Da biste klonirali spremište bez prijevoda, upotrijebite rijetku odjavu (sparse checkout):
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
> Tako ćete dobiti sve što vam je potrebno za završetak tečaja, uz znatno brže preuzimanje.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Ciljevi učenja

Po završetku ove radionice moći ćete:

| # | Cilj |
|---|-----------|
| 1 | Instalirati Foundry Local i upravljati modelima putem CLI-ja |
| 2 | Ovladati API-jem Foundry Local SDK-a za programsko upravljanje modelima |
| 3 | Povezati se s lokalnim poslužiteljem izvođenja zaključaka pomoću SDK-ova za Python, JavaScript i C# SDK-ovi |
| 4 | Izraditi cjevovod za generiranje potpomognuto dohvatom (RAG) koji utemeljuje odgovore na vašim vlastitim podacima |
| 5 | Izraditi AI agente s trajnim uputama i osobnostima |
| 6 | Orkestrirati tijekove rada s više agenata i povratnim petljama |
| 7 | Istražiti završnu aplikaciju namijenjenu produkciji – Zava Creative Writer |
| 8 | Izraditi okvire za evaluaciju sa zlatnim skupovima podataka i ocjenjivanjem pomoću LLM-a kao suca |
| 9 | Transkribirati zvuk pomoću Whispera – pretvorba govora u tekst na uređaju uz Foundry Local SDK |
| 10 | Kompajlirati i pokretati prilagođene modele ili modele s Hugging Facea pomoću ONNX Runtime GenAI i Foundry Local |
| 11 | Omogućiti lokalnim modelima pozivanje vanjskih funkcija pomoću obrasca pozivanja alata |
| 12 | Izraditi korisničko sučelje za Zava Creative Writer u pregledniku, s prijenosom podataka u stvarnom vremenu |

---

## Preduvjeti

| Zahtjev | Pojedinosti |
|-------------|---------|
| **Hardver** | Zahtjevi ovise o modelu i pružatelju izvođenja; osigurajte dovoljno memorije i prostora na disku za odabranu varijantu. |
| **Operacijski sustav** | Windows, macOS na Appleovim čipovima ili podržani Linux. Pogledajte [podržane platforme](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Instalirajte putem `winget install Microsoft.FoundryLocal` (Windowsa) ili `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS-a). Pojedinosti o instalaciji potražite u [referentnom priručniku za CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) i [izdanjima](https://github.com/microsoft/Foundry-Local/releases) . |
| **Jezično okruženje** | **Python 3.11–3.14**, **..NET 10 SDK**, ili **Node.js 22+**, ovisno o odabranom smjeru |
| **Git** | Za kloniranje ovog spremišta |

---

## Početak rada

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Jezik | Brzi početak |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Dijelovi radionice

### 1. dio: Početak rada s Foundry Localom

**Vodič za laboratorijsku vježbu:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Što je Foundry Local i kako funkcionira
- Instalacija CLI-ja u sustavima Windows i macOS
- Istraživanje modela – popisivanje, preuzimanje i pokretanje
- Razumijevanje aliasa modela i dinamičkih priključaka

---

### 2. dio: Detaljno upoznavanje s Foundry Local SDK-om

**Vodič za laboratorijsku vježbu:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Zašto za razvoj aplikacija upotrebljavati SDK umjesto CLI-ja
- Aktualni obrasci za SDK-ove za Python, JavaScript i C#
- Upravljanje uslugom, pregledavanje kataloga i životni ciklus modela (preuzimanje, učitavanje i uklanjanje učitanog)
- Obrasci za brzi početak: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metapodaci modela, aliasi i odabir varijante ovisno o hardveru

---

### 3. dio: SDK-ovi i API-ji

**Vodič za laboratorijsku vježbu:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Povezivanje s Foundry Localom iz Pythona, JavaScripta i C-a#
- Upravljanje uslugom programski uz Foundry Local SDK
- Prijenos dovršetaka razgovora putem API-ja kompatibilnog s OpenAI-jem
- Referenca metoda SDK-a za svaki jezik

**Primjeri koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Osnovni razgovor s prijenosom podataka |
| C# | `csharp/BasicChat.cs` | Razgovor s prijenosom podataka u .NET-u |
| JavaScript | `javascript/foundry-local.mjs` | Razgovor s prijenosom podataka uz Node.js |

---

### 4. dio: Generiranje potpomognuto dohvatom (RAG)

**Vodič za laboratorijsku vježbu:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Što je RAG i zašto je važan
- Izrada baze znanja u memoriji
- Dohvat na temelju podudaranja ključnih riječi uz bodovanje
- Sastavljanje sistemskih upita utemeljenih na podacima
- Pokretanje potpunog RAG cjevovoda na uređaju

**Primjeri koda:**

| Jezik | Datoteka |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### 5. dio: Izrada AI agenata

**Vodič za laboratorijsku vježbu:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Što je AI agent (u usporedbi sa sirovim pozivom LLM-a)
- Obrazac `ChatAgent` i Microsoft Agent Framework
- Sistemske upute, osobnosti i razgovori u više koraka
- Strukturirani izlaz (JSON) agenata

**Primjeri koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Pojedinačni agent s Agent Frameworkom |
| C# | `csharp/SingleAgent.cs` | Pojedinačni agent (obrazac ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Pojedinačni agent (obrazac ChatAgent) |

---

### 6. dio: Tijekovi rada s više agenata

**Vodič za laboratorijsku vježbu:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Cjevovodi s više agenata: istraživač → pisac → urednik
- Sekvencijska orkestracija i povratne petlje
- Zajednička konfiguracija i strukturirana predaja zadataka
- Osmislite vlastiti tijek rada s više agenata

**Primjeri koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Cjevovod s tri agenta |
| C# | `csharp/MultiAgent.cs` | Cjevovod s tri agenta |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Cjevovod s tri agenta |

---

### 7. dio: Zava Creative Writer – završna aplikacija

**Vodič za laboratorijsku vježbu:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Aplikacija u produkcijskom stilu s četiri specijalizirana agenta
- Sekvencijski cjevovod s povratnim petljama kojima upravlja evaluator
- Prijenos izlaza, pretraživanje kataloga proizvoda i strukturirana JSON predaja zadataka
- Potpuna implementacija u Pythonu (FastAPI), JavaScript (CLI za Node.js)i C# (konzolna aplikacija za .NET)

**Primjeri koda:**

| Jezik | Direktorij | Opis |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Web-usluga FastAPI s orkestratorom |
| JavaScript | `zava-creative-writer-local/src/javascript/` | CLI aplikacija za Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Konzolna aplikacija za .NET 10 |

---

### 8. dio: Razvoj vođen evaluacijom

**Vodič za laboratorijsku vježbu:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Izradite sustavan okvir za evaluaciju AI agenata pomoću zlatnih skupova podataka
- Provjere temeljene na pravilima (duljina, obuhvat ključnih riječi, zabranjeni izrazi) + ocjenjivanje pomoću LLM-a kao suca
- Usporedba varijanti upita usporedno, uz objedinjene kartice s rezultatima
- Proširuje obrazac agenta Zava Editor iz 7. dijela u izvanmrežni paket testova
- smjerovi za Python, JavaScript i C# smjerovi

**Primjeri koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Okvir za evaluaciju |
| C# | `csharp/AgentEvaluation.cs` | Okvir za evaluaciju |
| JavaScript | `javascript/foundry-local-eval.mjs` | Okvir za evaluaciju |

---

### 9. dio: Transkripcija govora pomoću Whispera

**Vodič za laboratorijsku vježbu:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Pretvorba govora u tekst pomoću OpenAI Whispera koji se izvodi lokalno
- Obrada zvuka kojoj je privatnost na prvom mjestu – zvuk nikada ne napušta vaš uređaj
- smjerovi za Python, JavaScript i C# ; primjer za JavaScript upotrebljava izvorni `AudioSession`
- Sadrži ogledne audiodatoteke s tematikom Zava za praktičnu vježbu

**Primjeri koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Transkripcija govora pomoću Whispera |
| C# | `csharp/WhisperTranscription.cs` | Transkripcija govora uz Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Transkripcija govora uz Whisper |

> **Napomena:** Primjeri koriste Foundry Local SDK za preuzimanje i učitavanje modela Whisper, a zatim transkripciju pomoću izvornih audio sesija ili klijenata. U katalogu potražite dostupne aliase za Whisper. Za preuzimanje modela potreban je pristup internetu; zaključivanje se izvodi lokalno.

---

### 10. dio: Upotreba prilagođenih modela ili modela s Hugging Facea

**Vodič za laboratorijsku vježbu:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Prevođenje modela s Hugging Facea u optimizirani format ONNX pomoću alata ONNX Runtime GenAI model builder
- Kompilacija prilagođena hardveru (CPU, NVIDIA GPU, DirectML, WebGPU) i kvantizacija (int4, fp16, bf16)
- Izrada konfiguracijskih datoteka za predloške za razgovor za Foundry Local
- Dodavanje kompiliranih modela u predmemoriju Foundry Local
- Pokretanje prilagođenih modela putem sučelja CLI-ja, REST API-ja i OpenAI SDK-a
- Referentni primjer: kompilacija modela Qwen/Qwen3-0.6B od početka do kraja

---

### 11. dio: Pozivanje alata pomoću lokalnih modela

**Vodič za laboratorijsku vježbu:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Omogućite lokalnim modelima pozivanje vanjskih funkcija (alata/pozivanja funkcija)
- Definirajte sheme alata u formatu OpenAI za pozivanje funkcija
- Obradite tijek razgovora s višestrukim izmjenama za pozivanje alata
- Izvršavajte pozive alata lokalno i vraćajte rezultate modelu
- Provjerite mogućnosti modela prije upotrebe pozivanja alata
- Za pozivanje alata upotrebljavajte klijente kompatibilne s OpenAI-jem

**Primjeri koda:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Pozivanje alata za vremensku prognozu/alati za broj stanovnika |
| C# | `csharp/ToolCalling.cs` | Pozivanje alata uz .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Pozivanje alata uz OpenAI klijent |

---

### 12. dio: Izrada web-sučelja za Zava Creative Writer

**Vodič za laboratorijsku vježbu:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Dodajte sučelje za Zava Creative Writer koje se prikazuje u pregledniku
- Poslužite zajedničko korisničko sučelje iz Pythona (FastAPI), JavaScript (Node.js HTTP), i C# (ASP.NET Core)
- U pregledniku upotrebljavajte NDJSON tokove uz Fetch API i ReadableStream
- Značke statusa agenta uživo i strujanje teksta članka u stvarnom vremenu

**Kod (zajedničko korisničko sučelje):**

| Datoteka | Opis |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Izgled stranice |
| `zava-creative-writer-local/ui/style.css` | Stiliziranje |
| `zava-creative-writer-local/ui/app.js` | Čitač toka i logika ažuriranja DOM-a |

**Dodaci pozadinskog sustava:**

| Jezik | Datoteka | Opis |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Ažurirano za posluživanje statičkog korisničkog sučelja |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Novi HTTP poslužitelj koji obavija orkestrator |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Novi projekt minimalnog API-ja ASP.NET Core |

---

### 13. dio: Kraj radionice

**Vodič za laboratorijsku vježbu:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Sažetak svega što ste izradili u svih 12 dijelova
- Dodatne ideje za proširivanje vaših aplikacija
- Poveznice na resurse i dokumentaciju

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

## Resursi

| Resurs | Poveznica |
|----------|------|
| Web-mjesto Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Katalog modela | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local na GitHubu | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Vodič za početak | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Referenca za Foundry Local SDK | [Microsoft Learn - SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licenca

Ovaj je projekt licenciran pod [licencom MIT](../../LICENSE).

---

**Sretno s izradom! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->