<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Atelier Foundry Local - Creați aplicații AI pe dispozitiv

Un atelier practic pentru rularea modelelor lingvistice pe propriul computer și crearea de aplicații inteligente cu [Foundry Local](https://foundrylocal.ai) și [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Ce este Foundry Local?** Foundry Local este un runtime ușor care vă permite să descărcați, să gestionați și să serviți modele lingvistice în întregime pe hardware-ul propriu. Expune un **API compatibil cu OpenAI** astfel încât orice instrument sau SDK care comunică prin OpenAI se poate conecta — nu este necesar un cont cloud.

### 🌐 Suport multilingv

#### Acceptat prin GitHub Action (Automatizat și mereu actualizat)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabă](../ar/README.md) | [Bengaleză](../bn/README.md) | [Bulgară](../bg/README.md) | [Birmană (Myanmar)](../my/README.md) | [Chineză (Simplificată)](../zh-CN/README.md) | [Chineză (Tradițională, Hong Kong)](../zh-HK/README.md) | [Chineză (Tradițională, Macao)](../zh-MO/README.md) | [Chineză (Tradițională, Taiwan)](../zh-TW/README.md) | [Croată](../hr/README.md) | [Cehă](../cs/README.md) | [Daneză](../da/README.md) | [Neerlandeză](../nl/README.md) | [Estonă](../et/README.md) | [Finlandeză](../fi/README.md) | [Franceză](../fr/README.md) | [Germană](../de/README.md) | [Greacă](../el/README.md) | [Ebraică](../he/README.md) | [Hindi](../hi/README.md) | [Maghiară](../hu/README.md) | [Indoneziană](../id/README.md) | [Italiană](../it/README.md) | [Japoneză](../ja/README.md) | [Kannada](../kn/README.md) | [Khmeră](../km/README.md) | [Coreeană](../ko/README.md) | [Lituaniană](../lt/README.md) | [Malaeză](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepaleză](../ne/README.md) | [Pidgin nigeriană](../pcm/README.md) | [Norvegiană](../no/README.md) | [Persană (Farsi)](../fa/README.md) | [Poloneză](../pl/README.md) | [Portugheză (Brazilia)](../pt-BR/README.md) | [Portugheză (Portugalia)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Română](./README.md) | [Rusă](../ru/README.md) | [Sârbă (Chirilică)](../sr/README.md) | [Slovacă](../sk/README.md) | [Slovenă](../sl/README.md) | [Spaniolă](../es/README.md) | [Swahili](../sw/README.md) | [Suedeză](../sv/README.md) | [Tagalog (Filipineză)](../tl/README.md) | [Tamilă](../ta/README.md) | [Telugu](../te/README.md) | [Thailandeză](../th/README.md) | [Turcă](../tr/README.md) | [Ucraineană](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnameză](../vi/README.md)

> **Preferi să clonezi local?**
>
> Acest depozit include traduceri în peste 50 de limbi, ceea ce mărește semnificativ dimensiunea descărcării. Pentru a clona fără traduceri, folosește checkout parțial:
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
> Astfel vei obține tot ce îți trebuie pentru a parcurge cursul, cu o descărcare mult mai rapidă.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Obiective de învățare

La finalul acestui atelier, vei putea să:

| # | Obiectiv |
|---|-----------|
| 1 | Instalezi Foundry Local și gestionezi modele cu CLI-ul |
| 2 | Stăpânești API-ul SDK-ului Foundry Local pentru gestionarea programatică a modelelor |
| 3 | Te conectezi la serverul local de inferență folosind SDK-urile Python, JavaScript și C# SDK-uri |
| 4 | Construiești o soluție de generare augmentată prin recuperare (RAG) conductă care ancorează răspunsurile în propriile date |
| 5 | Creezi agenți AI cu instrucțiuni persistente și personalități |
| 6 | Orchestrezi fluxuri de lucru cu mai mulți agenți și bucle de feedback |
| 7 | Explorezi o aplicație demonstrativă de producție — Zava Creative Writer |
| 8 | Construiești cadre de evaluare cu seturi de date de referință și evaluare LLM-as-judge |
| 9 | Transcrii audio cu Whisper — conversie vocală în text pe dispozitiv, folosind SDK-ul Foundry Local |
| 10 | Compilezi și rulezi modele personalizate sau Hugging Face cu ONNX Runtime GenAI și Foundry Local |
| 11 | Permiți modelelor locale să apeleze funcții externe prin modelul de apelare a instrumentelor |
| 12 | Construiești o interfață web pentru Zava Creative Writer cu streaming în timp real |

---

## Cerințe preliminare

| Cerință | Detalii |
|-------------|---------|
| **Hardware** | Cerințele variază în funcție de model și de furnizorul de execuție; asigură-te că ai suficientă memorie și spațiu pe disc pentru varianta selectată. |
| **Sistem de operare** | Windows, macOS pe Apple silicon sau Linux acceptat. Consultă [platformele acceptate](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **CLI-ul Foundry Local** | Instalează prin `winget install Microsoft.FoundryLocal` (Windows) sau `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Consultă [referința CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) și [versiunile](https://github.com/microsoft/Foundry-Local/releases) pentru detalii despre instalare. |
| **Runtime de limbaj** | **Python 3.11–3.14**, **.SDK-ul .NET 10**, sau **Node.js 22+**, în funcție de parcursul ales |
| **Git** | Pentru clonarea acestui depozit |

---

## Noțiuni introductive

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Limbaj | Pornire rapidă |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Părțile atelierului

### Partea 1: Noțiuni introductive despre Foundry Local

**Ghid de laborator:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Ce este Foundry Local și cum funcționează
- Instalarea CLI-ului pe Windows și macOS
- Explorarea modelelor — listare, descărcare, rulare
- Înțelegerea aliasurilor modelelor și a porturilor dinamice

---

### Partea 2: Explorarea aprofundată a SDK-ului Foundry Local

**Ghid de laborator:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- De ce să folosești SDK-ul în locul CLI-ului pentru dezvoltarea de aplicații
- Modele actuale de utilizare a SDK-urilor pentru Python, JavaScript și C#
- Gestionarea serviciului, explorarea catalogului, ciclul de viață al modelelor (descărcare, încărcare, descărcare din memorie)
- Modele de pornire rapidă: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metadatele modelelor, aliasuri și selectarea variantelor în funcție de hardware

---

### Partea 3: SDK-uri și API-uri

**Ghid de laborator:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Conectarea la Foundry Local din Python, JavaScript și C#
- Utilizarea SDK-ului Foundry Local pentru gestionarea programatică a serviciului
- Streaming pentru completările de chat prin API-ul compatibil cu OpenAI
- Referință pentru metodele SDK în fiecare limbaj

**Exemple de cod:**

| Limbaj | Fișier | Descriere |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Chat de bază cu streaming |
| C# | `csharp/BasicChat.cs` | Chat cu streaming folosind .NET |
| JavaScript | `javascript/foundry-local.mjs` | Chat cu streaming folosind Node.js |

---

### Partea 4: Generare augmentată prin recuperare (RAG)

**Ghid de laborator:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Ce este RAG și de ce este important
- Crearea unei baze de cunoștințe în memorie
- Recuperare bazată pe suprapunerea cuvintelor-cheie, cu scorare
- Compunerea prompturilor de sistem ancorate în surse
- Rularea unei conducte RAG complete pe dispozitiv

**Exemple de cod:**

| Limbaj | Fișier |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Partea 5: Crearea agenților AI

**Ghid de laborator:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Ce este un agent AI (față de un apel LLM simplu)
- Modelul `ChatAgent` și Microsoft Agent Framework
- Instrucțiuni de sistem, personalități și conversații cu mai multe runde
- Rezultat structurat (JSON) de la agenți

**Exemple de cod:**

| Limbaj | Fișier | Descriere |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent unic cu Agent Framework |
| C# | `csharp/SingleAgent.cs` | Agent unic (model ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Agent unic (model ChatAgent) |

---

### Partea 6: Fluxuri de lucru cu mai mulți agenți

**Ghid de laborator:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Conducte cu mai mulți agenți: Cercetător → Redactor → Editor
- Orchestrare secvențială și bucle de feedback
- Configurare partajată și transferuri structurate
- Proiectarea propriului flux de lucru cu mai mulți agenți

**Exemple de cod:**

| Limbaj | Fișier | Descriere |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Conductă cu trei agenți |
| C# | `csharp/MultiAgent.cs` | Conductă cu trei agenți |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Conductă cu trei agenți |

---

### Partea 7: Zava Creative Writer — aplicație de sinteză

**Ghid de laborator:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- O aplicație cu mai mulți agenți, în stil de producție, cu 4 agenți specializați
- Conductă secvențială cu bucle de feedback ghidate de evaluator
- Rezultate în streaming, căutare în catalogul de produse, transferuri JSON structurate
- Implementare completă în Python (FastAPI), JavaScript (CLI Node.js)și C# (consolă .NET)

**Exemple de cod:**

| Limbaj | Director | Descriere |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Serviciu web FastAPI cu orchestrator |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Aplicație CLI Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Aplicație de consolă .NET 10 |

---

### Partea 8: Dezvoltare ghidată de evaluare

**Ghid de laborator:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Construiește un cadru sistematic de evaluare pentru agenții AI, folosind seturi de date de referință
- Verificări bazate pe reguli (lungime, acoperirea cuvintelor-cheie, termeni interziși) + scorare LLM-as-judge
- Compararea alăturată a variantelor de prompt cu fișe de scor agregate
- Extinde modelul agentului Zava Editor din Partea 7 într-o suită de testare offline
- Parcursuri Python, JavaScript și C# de lucru

**Exemple de cod:**

| Limbaj | Fișier | Descriere |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Cadru de evaluare |
| C# | `csharp/AgentEvaluation.cs` | Cadru de evaluare |
| JavaScript | `javascript/foundry-local-eval.mjs` | Cadru de evaluare |

---

### Partea 9: Transcriere vocală cu Whisper

**Ghid de laborator:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Transcriere vocală în text folosind OpenAI Whisper rulat local
- Procesare audio axată pe confidențialitate — sunetul nu părăsește niciodată dispozitivul
- Parcursuri Python, JavaScript și C# de lucru; exemplul JavaScript folosește un `AudioSession`
- Include fișiere audio demonstrative cu tema Zava pentru exerciții practice

**Exemple de cod:**

| Limbaj | Fișier | Descriere |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Transcriere vocală Whisper |
| C# | `csharp/WhisperTranscription.cs` | Transcriere vocală Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Transcriere vocală Whisper |

> **Notă:** Exemplele folosesc Foundry Local SDK pentru a descărca și încărca un model Whisper, apoi pentru a transcrie folosind sesiuni sau clienți audio nativi. Consultați catalogul pentru aliasurile Whisper disponibile. Descărcarea modelelor necesită acces la internet; inferența se execută local.

---

### Partea 10: Utilizarea modelelor personalizate sau Hugging Face

**Ghid de laborator:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Compilarea modelelor Hugging Face în format ONNX optimizat folosind generatorul de modele ONNX Runtime GenAI
- Compilare specifică hardware-ului (CPU, GPU NVIDIA, DirectML, WebGPU) și cuantizare (int4, fp16, bf16)
- Crearea fișierelor de configurare pentru șabloanele de chat din Foundry Local
- Adăugarea modelelor compilate în memoria cache Foundry Local
- Rularea modelelor personalizate prin CLI, REST API și OpenAI SDK
- Exemplu de referință: compilarea Qwen/Qwen3-0.6B de la un capăt la altul

---

### Partea 11: Apelarea instrumentelor cu modele locale

**Ghid de laborator:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Permiteți modelelor locale să apeleze funcții externe (instrument/apelare de funcții)
- Definiți schemele instrumentelor folosind formatul de apelare a funcțiilor OpenAI
- Gestionați fluxul conversației cu apeluri de instrumente în mai multe runde
- Executați local apelurile instrumentelor și returnați rezultatele modelului
- Verificați capabilitățile modelului înainte de a folosi apelarea instrumentelor
- Folosiți clienți compatibili cu OpenAI pentru apelarea instrumentelor

**Exemple de cod:**

| Limbaj | Fișier | Descriere |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Apelarea instrumentelor pentru vreme/instrumente de populație |
| C# | `csharp/ToolCalling.cs` | Apelarea instrumentelor cu .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Apelarea instrumentelor cu clientul OpenAI |

---

### Partea 12: Crearea unei interfețe web pentru Zava Creative Writer

**Ghid de laborator:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Adăugați un front-end bazat pe browser la Zava Creative Writer
- Serviți interfața partajată folosind Python (FastAPI), JavaScript (HTTP Node.js), și C# (ASP.NET Core)
- Consumați NDJSON în flux în browser folosind Fetch API și ReadableStream
- Insigne pentru starea agentului în direct și transmiterea în timp real a textului articolului

**Cod (interfață partajată):**

| Fișier | Descriere |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Aspectul paginii |
| `zava-creative-writer-local/ui/style.css` | Stilizare |
| `zava-creative-writer-local/ui/app.js` | Logica de citire a fluxului și de actualizare a DOM-ului |

**Adăugiri la backend:**

| Limbaj | Fișier | Descriere |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Actualizat pentru a servi interfața statică |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Server HTTP nou care încadrează orchestratorul |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Proiect API minimal ASP.NET Core nou |

---

### Partea 13: Atelier încheiat

**Ghid de laborator:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Rezumatul tuturor lucrurilor create în cele 12 părți
- Idei suplimentare pentru extinderea aplicațiilor
- Linkuri către resurse și documentație

---

## Structura proiectului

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

## Resurse

| Resursă | Link |
|----------|------|
| Site-ul Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Catalogul de modele | [foundrylocal.ai/modele](https://www.foundrylocal.ai/models) |
| Foundry Local pe GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Ghid de inițiere | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Referință Foundry Local SDK | [Microsoft Learn - Referință SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licență

Acest proiect este licențiat în conformitate cu [licența MIT](../../LICENSE).

---

**Spor la construit!! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->