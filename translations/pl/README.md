<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Warsztaty Foundry Local — tworzenie aplikacji AI na urządzeniu

Praktyczne warsztaty poświęcone uruchamianiu modeli językowych na własnym komputerze i tworzeniu inteligentnych aplikacji za pomocą [Foundry Local](https://foundrylocal.ai) oraz [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Czym jest Foundry Local?** Foundry Local to lekkie środowisko uruchomieniowe, które umożliwia pobieranie modeli językowych, zarządzanie nimi i udostępnianie ich w całości na Twoim sprzęcie. Udostępnia **interfejs API zgodny z OpenAI** dzięki czemu może się z nim połączyć każde narzędzie lub zestaw SDK obsługujący OpenAI — bez konieczności posiadania konta w chmurze.

### 🌐 Obsługa wielu języków

#### Obsługiwane przez akcję GitHub (Automatycznie i zawsze aktualne)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabski](../ar/README.md) | [bengalski](../bn/README.md) | [bułgarski](../bg/README.md) | [birmański (Mjanma)](../my/README.md) | [chiński (uproszczony)](../zh-CN/README.md) | [chiński (tradycyjny, Hongkong)](../zh-HK/README.md) | [chiński (tradycyjny, Makau)](../zh-MO/README.md) | [chiński (tradycyjny, Tajwan)](../zh-TW/README.md) | [chorwacki](../hr/README.md) | [czeski](../cs/README.md) | [duński](../da/README.md) | [niderlandzki](../nl/README.md) | [estoński](../et/README.md) | [fiński](../fi/README.md) | [francuski](../fr/README.md) | [niemiecki](../de/README.md) | [grecki](../el/README.md) | [hebrajski](../he/README.md) | [hindi](../hi/README.md) | [węgierski](../hu/README.md) | [indonezyjski](../id/README.md) | [włoski](../it/README.md) | [japoński](../ja/README.md) | [kannada](../kn/README.md) | [khmerski](../km/README.md) | [koreański](../ko/README.md) | [litewski](../lt/README.md) | [malajski](../ms/README.md) | [malajalam](../ml/README.md) | [marathi](../mr/README.md) | [nepalski](../ne/README.md) | [nigeryjski pidżyn](../pcm/README.md) | [norweski](../no/README.md) | [perski (farsi)](../fa/README.md) | [polski](./README.md) | [portugalski (Brazylia)](../pt-BR/README.md) | [portugalski (Portugalia)](../pt-PT/README.md) | [pendżabski (gurmukhi)](../pa/README.md) | [rumuński](../ro/README.md) | [rosyjski](../ru/README.md) | [serbski (cyrylica)](../sr/README.md) | [słowacki](../sk/README.md) | [słoweński](../sl/README.md) | [hiszpański](../es/README.md) | [suahili](../sw/README.md) | [szwedzki](../sv/README.md) | [tagalski (filipiński)](../tl/README.md) | [tamilski](../ta/README.md) | [telugu](../te/README.md) | [tajski](../th/README.md) | [turecki](../tr/README.md) | [ukraiński](../uk/README.md) | [urdu](../ur/README.md) | [wietnamski](../vi/README.md)

> **Wolisz sklonować repozytorium lokalnie??**
>
> To repozytorium zawiera tłumaczenia na ponad 50 języków, co znacznie zwiększa rozmiar pobieranych danych. Aby sklonować je bez tłumaczeń, użyj częściowego pobierania:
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
> Dzięki temu pobierzesz wszystko, czego potrzebujesz do ukończenia kursu, znacznie szybciej.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Cele edukacyjne

Po ukończeniu tych warsztatów będziesz potrafić:

| # | Cel |
|---|-----------|
| 1 | Zainstalować Foundry Local i zarządzać modelami za pomocą interfejsu wiersza poleceń |
| 2 | Opanować API zestawu SDK Foundry Local do programowego zarządzania modelami |
| 3 | Łączyć się z lokalnym serwerem wnioskowania za pomocą zestawów SDK dla języków Python, JavaScript i C# SDK |
| 4 | Zbudować potok generowania wspomaganego wyszukiwaniem (RAG) oparty na Twoich danych, który generuje ugruntowane odpowiedzi |
| 5 | Tworzyć agentów AI z trwałymi instrukcjami i personami |
| 6 | Orkiestrujesz przepływy pracy wielu agentów z pętlami informacji zwrotnej |
| 7 | Poznać przykładową aplikację produkcyjną — Zava Creative Writer |
| 8 | Tworzyć środowiska ewaluacyjne z zestawami danych referencyjnych i ocenianiem przez LLM jako sędziego |
| 9 | Transkrybować dźwięk za pomocą Whisper — zamieniać mowę na tekst na urządzeniu z użyciem zestawu SDK Foundry Local |
| 10 | Kompilować i uruchamiać niestandardowe modele lub modele Hugging Face za pomocą ONNX Runtime GenAI i Foundry Local |
| 11 | Umożliwiać lokalnym modelom wywoływanie funkcji zewnętrznych przy użyciu wzorca wywoływania narzędzi |
| 12 | Tworzyć oparty na przeglądarce interfejs użytkownika dla Zava Creative Writer z przesyłaniem strumieniowym w czasie rzeczywistym |

---

## Wymagania wstępne

| Wymaganie | Szczegóły |
|-------------|---------|
| **Sprzęt** | Wymagania różnią się w zależności od modelu i dostawcy wykonawczego; zapewnij wystarczającą ilość pamięci i miejsca na dysku dla wybranego wariantu. |
| **System operacyjny** | Windows, macOS na urządzeniach z układami Apple silicon lub obsługiwana dystrybucja systemu Linux. Zobacz [obsługiwane platformy](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Interfejs wiersza poleceń Foundry Local** | Zainstaluj za pomocą `winget install Microsoft.FoundryLocal` (Windows) lub `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Szczegóły instalacji znajdziesz w [dokumentacji interfejsu wiersza poleceń](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) i [wydaniach](https://github.com/microsoft/Foundry-Local/releases) . |
| **Środowisko uruchomieniowe języka** | **Python 3.11–3.14**, **.zestaw SDK .NET 10**, lub **Node.js 22+**, w zależności od wybranej ścieżki |
| **Git** | Do sklonowania tego repozytorium |

---

## Pierwsze kroki

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Język | Szybki start |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Części warsztatów

### Część 1: Pierwsze kroki z Foundry Local

**Przewodnik po ćwiczeniu:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Czym jest Foundry Local i jak działa
- Instalowanie interfejsu wiersza poleceń w systemach Windows i macOS
- Poznawanie modeli — wyświetlanie, pobieranie i uruchamianie
- Zrozumienie aliasów modeli i dynamicznych portów

---

### Część 2: Szczegółowe omówienie zestawu SDK Foundry Local

**Przewodnik po ćwiczeniu:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Dlaczego podczas tworzenia aplikacji warto używać zestawu SDK zamiast interfejsu wiersza poleceń
- Aktualne wzorce korzystania z zestawów SDK dla języków Python, JavaScript i C#
- Zarządzanie usługą, przeglądanie katalogu i cykl życia modelu (pobieranie, ładowanie i wyładowywanie)
- Szybki start: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metadane modeli, aliasy i wybór wariantu zależny od sprzętu

---

### Część 3: Zestawy SDK i interfejsy API

**Przewodnik po ćwiczeniu:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Łączenie się z Foundry Local z poziomu języków Python, JavaScript i C#
- Korzystanie z zestawu SDK Foundry Local do programowego zarządzania usługą
- Przesyłanie strumieniowe uzupełnień czatu za pośrednictwem interfejsu API zgodnego z OpenAI
- Dokumentacja metod zestawu SDK dla każdego języka

**Przykłady kodu:**

| Język | Plik | Opis |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Podstawowy czat strumieniowy |
| C# | `csharp/BasicChat.cs` | Czat strumieniowy z platformą .NET |
| JavaScript | `javascript/foundry-local.mjs` | Czat strumieniowy z Node.js |

---

### Część 4: Generowanie wspomagane wyszukiwaniem (RAG)

**Przewodnik po ćwiczeniu:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Czym jest RAG i dlaczego ma znaczenie
- Tworzenie bazy wiedzy w pamięci
- Wyszukiwanie na podstawie pokrycia słów kluczowych z ocenianiem
- Tworzenie ugruntowanych promptów systemowych
- Uruchamianie kompletnego potoku RAG na urządzeniu

**Przykłady kodu:**

| Język | Plik |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Część 5: Tworzenie agentów AI

**Przewodnik po ćwiczeniu:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Czym jest agent AI (w porównaniu z bezpośrednim wywołaniem LLM)
- Wzorzec `ChatAgent` i platforma Microsoft Agent Framework
- Instrukcje systemowe, persony i rozmowy wieloetapowe
- Ustrukturyzowane dane wyjściowe (JSON) agentów

**Przykłady kodu:**

| Język | Plik | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Pojedynczy agent z platformą Agent Framework |
| C# | `csharp/SingleAgent.cs` | Pojedynczy agent (wzorzec ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Pojedynczy agent (wzorzec ChatAgent) |

---

### Część 6: Przepływy pracy wielu agentów

**Przewodnik po ćwiczeniu:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Potoki wieloagentowe: badacz → autor → redaktor
- Orkiestracja sekwencyjna i pętle informacji zwrotnej
- Współdzielona konfiguracja i ustrukturyzowane przekazywanie zadań
- Projektowanie własnego przepływu pracy wielu agentów

**Przykłady kodu:**

| Język | Plik | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Potok z trzema agentami |
| C# | `csharp/MultiAgent.cs` | Potok z trzema agentami |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Potok z trzema agentami |

---

### Część 7: Zava Creative Writer — aplikacja końcowa

**Przewodnik po ćwiczeniu:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Aplikacja wieloagentowa w stylu produkcyjnym z 4 wyspecjalizowanymi agentami
- Potok sekwencyjny z pętlami informacji zwrotnej sterowanymi przez ewaluator
- Przesyłanie strumieniowe danych wyjściowych, wyszukiwanie w katalogu produktów i ustrukturyzowane przekazywanie danych w formacie JSON
- Pełna implementacja w języku Python (FastAPI), JavaScript (interfejs wiersza poleceń Node.js)i C# (konsola .NET)

**Przykłady kodu:**

| Język | Katalog | Opis |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Usługa internetowa FastAPI z orkiestratorem |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Aplikacja interfejsu wiersza poleceń Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Aplikacja konsolowa .NET 10 |

---

### Część 8: Programowanie sterowane ewaluacją

**Przewodnik po ćwiczeniu:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Tworzenie systematycznego środowiska ewaluacyjnego dla agentów AI z użyciem zestawów danych referencyjnych
- Kontrole oparte na regułach (długość, pokrycie słów kluczowych, zabronione terminy) + ocenianie przez LLM jako sędziego
- Porównywanie wariantów promptów obok siebie z zagregowanymi zestawieniami ocen
- Rozszerzenie wzorca agenta Zava Editor z części 7 o pakiet testów działający offline
- ścieżki dla języków Python, JavaScript i C# językowych

**Przykłady kodu:**

| Język | Plik | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Środowisko ewaluacyjne |
| C# | `csharp/AgentEvaluation.cs` | Środowisko ewaluacyjne |
| JavaScript | `javascript/foundry-local-eval.mjs` | Środowisko ewaluacyjne |

---

### Część 9: Transkrypcja mowy za pomocą Whisper

**Przewodnik po ćwiczeniu:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Transkrypcja mowy na tekst za pomocą lokalnie uruchomionego OpenAI Whisper
- Przetwarzanie dźwięku z naciskiem na prywatność — dźwięk nigdy nie opuszcza Twojego urządzenia
- ścieżki dla języków Python, JavaScript i C# ; przykład w języku JavaScript używa natywnego `AudioSession`
- Zawiera przykładowe pliki audio o tematyce Zava do praktycznych ćwiczeń

**Przykłady kodu:**

| Język | Plik | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Transkrypcja mowy za pomocą Whisper |
| C# | `csharp/WhisperTranscription.cs` | Transkrypcja głosu Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Transkrypcja głosu Whisper |

> **Uwaga:** Przykłady używają pakietu Foundry Local SDK do pobrania i załadowania modelu Whisper, a następnie transkrypcji przy użyciu natywnych sesji audio lub klientów. Sprawdź katalog, aby poznać dostępne aliasy Whisper. Pobieranie modeli wymaga dostępu do internetu; wnioskowanie odbywa się lokalnie.

---

### Część 10: Korzystanie z modeli niestandardowych lub Hugging Face

**Przewodnik laboratoryjny:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Kompilowanie modeli Hugging Face do zoptymalizowanego formatu ONNX za pomocą narzędzia ONNX Runtime GenAI model builder
- Kompilacja dostosowana do sprzętu (CPU, GPU NVIDIA, DirectML, WebGPU) i kwantyzacja (int4, fp16, bf16)
- Tworzenie plików konfiguracji szablonów czatu dla Foundry Local
- Dodawanie skompilowanych modeli do pamięci podręcznej Foundry Local
- Uruchamianie modeli niestandardowych za pomocą interfejsu CLI, interfejsu REST API i pakietu OpenAI SDK
- Przykład referencyjny: kompilowanie Qwen/Qwen3-0.6B od początku do końca

---

### Część 11: Wywoływanie narzędzi za pomocą modeli lokalnych

**Przewodnik laboratoryjny:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Umożliwienie modelom lokalnym wywoływania funkcji zewnętrznych (narzędzi/wywoływania funkcji)
- Definiowanie schematów narzędzi w formacie wywoływania funkcji OpenAI
- Obsługa wieloetapowego przepływu konwersacji z wywoływaniem narzędzi
- Lokalne wykonywanie wywołań narzędzi i zwracanie wyników do modelu
- Sprawdzenie możliwości modelu przed użyciem wywoływania narzędzi
- Korzystanie z klientów zgodnych z OpenAI do wywoływania narzędzi

**Przykłady kodu:**

| Język | Plik | Opis |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Wywoływanie narzędzi pogodowych/i narzędzi dotyczących populacji |
| C# | `csharp/ToolCalling.cs` | Wywoływanie narzędzi w .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Wywoływanie narzędzi za pomocą klienta OpenAI |

---

### Część 12: Tworzenie internetowego interfejsu użytkownika dla Zava Creative Writer

**Przewodnik laboratoryjny:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Dodanie interfejsu użytkownika działającego w przeglądarce do Zava Creative Writer
- Udostępnianie wspólnego interfejsu użytkownika z poziomu Python (FastAPI), JavaScript (Node.js HTTP), oraz C# (ASP.NET Core)
- Odbieranie strumienia NDJSON w przeglądarce za pomocą Fetch API i ReadableStream
- Odznaki stanu agenta na żywo i strumieniowe przesyłanie tekstu artykułu w czasie rzeczywistym

**Kod (wspólny interfejs użytkownika):**

| Plik | Opis |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Układ strony |
| `zava-creative-writer-local/ui/style.css` | Style |
| `zava-creative-writer-local/ui/app.js` | Odczyt strumienia i aktualizowanie DOM |

**Rozszerzenia zaplecza:**

| Język | Plik | Opis |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Zaktualizowano, aby udostępniał statyczny interfejs użytkownika |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Nowy serwer HTTP opakowujący orkiestrator |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Nowy projekt minimalnego interfejsu API ASP.NET Core |

---

### Część 13: Warsztaty ukończone

**Przewodnik laboratoryjny:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Podsumowanie wszystkiego, co zostało zbudowane w ciągu wszystkich 12 części
- Dalsze pomysły na rozwijanie aplikacji
- Linki do zasobów i dokumentacji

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

## Zasoby

| Zasób | Link |
|----------|------|
| Witryna Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Katalog modeli | [foundrylocal.ai/modele](https://www.foundrylocal.ai/models) |
| Foundry Local w serwisie GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Przewodnik dla początkujących | [Microsoft Learn — Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Dokumentacja Foundry Local SDK | [Microsoft Learn — dokumentacja SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn — Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licencja

Ten projekt jest objęty [licencją MIT](../../LICENSE).

---

**Powodzenia w tworzeniu! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->