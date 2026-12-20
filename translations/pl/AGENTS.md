# Instrukcje dla agentów programujących

Ten plik zawiera kontekst dla agentów AI (GitHub Copilot, Copilot Workspace, Codex itp.) pracujących w tym repozytorium.

## Opis projektu

To **praktyczne warsztaty** dotyczące tworzenia aplikacji AI z użyciem [Foundry Local](https://foundrylocal.ai) — lekkiego środowiska uruchomieniowego, które pobiera modele językowe, zarządza nimi i udostępnia je w całości na urządzeniu za pośrednictwem interfejsu API zgodnego z OpenAI. Warsztaty obejmują instrukcje laboratoryjne krok po kroku oraz uruchamialne przykłady kodu w Pythonie, JavaScript i C#.

## Struktura repozytorium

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

## Informacje o językach i platformach

### Python
- **Lokalizacja:** `python/`, `zava-creative-writer-local/src/api/`
- **Zależności:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Najważniejsze pakiety:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Obsługiwany zakres warsztatów:** Python 3.11–3.14 (Wymaganie dotyczące konektora Agent Framework)
- **Uruchomienie:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Lokalizacja:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Zależności:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Najważniejsze pakiety:** `foundry-local-sdk`, `openai`
- **SDK Foundry Local:** Oba manifesty JavaScript przypinają wersję `foundry-local-sdk` 2.5.0.
- **System modułów:** Moduły ES (`.mjs` pliki, `"type": "module"`)
- **Minimalna wersja:** Node.js 22+
- **Uruchomienie:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Lokalizacja:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Pliki projektu:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Najważniejsze pakiety:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Cel:** .NET 10.0 (warunkowy TFM: `net10.0-windows10.0.26100` w systemie Windows, `net10.0` w pozostałych systemach)
- **Uruchomienie:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Konwencje programowania

### Ogólne
- Wszystkie przykłady kodu to **samodzielne przykłady w pojedynczym pliku** — bez współdzielonych bibliotek narzędziowych ani abstrakcji.
- Każdy przykład działa niezależnie po zainstalowaniu własnych zależności.
- Klucze API to wyraźnie fikcyjne symbole zastępcze, takie jak `"foundry-local"` lub `"not-required"`.
- Odkrywaj dynamiczny lokalny adres URL usługi w czasie działania (`manager.urls[0]` w Pythonie i JavaScript), a następnie dołącz `/v1` dla klienta OpenAI.
- SDK Foundry Local obsługuje uruchamianie usługi i wykrywanie punktu końcowego; preferuj wzorce SDK zamiast zakodowanych na stałe portów.

### Python
- Używaj `openai` SDK z `OpenAI(base_url=..., api_key="not-required")`.
- Inicjalizuj `FoundryLocalManager` za pomocą `Configuration` z `foundry_local_sdk`, a następnie używaj `FoundryLocalManager.instance` do zarządzania cyklem życia przez SDK.
- Przesyłanie strumieniowe: iteruj po `stream` obiekcie z `for chunk in stream:`.
- W przykładowych plikach nie ma adnotacji typów (dzięki czemu przykłady są zwięzłe dla uczestników warsztatów).

### JavaScript
- Składnia modułów ES: `import ... from "..."`.
- Utwórz menedżera za pomocą `FoundryLocalManager.create({ appName })`, a następnie pobierz i załaduj model za pomocą `manager.catalog`.
- W przypadku natywnego czatu użyj `ChatSession`, `Request` i `Item`; przetwarzaj `processStreamingRequest()` za pomocą `for await` i zwolnij sesję oraz menedżera.
- Przykład Whisper używa `AudioSession` i `Item.audioFromUri()`; sprawdź zwrócony `speechResult` tekst.
- W przypadku przykładów HTTP zgodnych z OpenAI uruchom usługę sieciową i użyj `OpenAI` z `"openai"` z odkrytym adresem URL.
- Na najwyższym poziomie `await` jest używane w całym kodzie.

### C#
- Włączone typy nullable, niejawne usingi, .NET 10.
- Używaj `FoundryLocalManager.CreateAsync()` i `manager.StartWebServiceAsync()` do zarządzania cyklem życia przez SDK.
- Przesyłanie strumieniowe: `CompleteChatStreaming()` za pomocą `foreach (var update in completionUpdates)`.
- Główny `csharp/Program.cs` to router CLI kierujący wywołania do statycznych metod `RunAsync()` .

### Wywoływanie narzędzi
- Obsługa wywoływania narzędzi różni się w zależności od modelu i wariantu; sprawdź aktualne metadane katalogu.
- Schematy narzędzi są zgodne z formatem JSON wywoływania funkcji OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- W rozmowie stosuje się wzorzec wieloetapowy: użytkownik → asystent (tool_calls) → narzędzie (wyniki) → asystent (odpowiedź końcowa).
- Wartość `tool_call_id` w wiadomościach z wynikami narzędzi musi być zgodna z wartością `id` z wywołania narzędzia modelu.
- Przykłady używają klientów zgodnych z OpenAI; C# definiuje narzędzia za pomocą `ChatTool.CreateFunctionTool()`.

### Klienci natywnego SDK
- SDK JavaScript 2.5.0 obsługuje natywne `ChatSession` i `AudioSession`Jego starsze bezpośrednie `ChatClient` i `AudioClient` są przestarzałe; `completeStreamingChat()` zwraca asynchroniczny obiekt iterowalny.
- Przykład wywoływania narzędzi w JavaScript nadal korzysta z HTTP zgodnego z OpenAI, ponieważ bezpośrednie `ChatClient` sprawdzanie poprawności wiadomości odrzuca wywołania narzędzi asystenta z pustą treścią.
- Natywne interfejsy API różnią się w zależności od wersji SDK; używaj przykładów z [aktualnej dokumentacji SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) dla zainstalowanego pakietu.

### Modele rozumujące
- Znaczniki rozumowania zależą od modelu. Przed ich analizowaniem sprawdź dokumentację wybranego modelu.

## Instrukcje laboratoryjne

Pliki ćwiczeń znajdują się w `labs/` w formacie Markdown. Mają spójną strukturę:
- Obraz nagłówka z logo
- Tytuł i wyróżnione pole z celem
- Przegląd, cele nauki, wymagania wstępne
- Sekcje z objaśnieniami pojęć i diagramami
- Ponumerowane ćwiczenia z blokami kodu i oczekiwanymi wynikami
- Tabela podsumowująca, najważniejsze wnioski, dalsza lektura
- Link nawigacyjny do następnej części

Podczas edytowania treści ćwiczeń:
- Zachowaj istniejący styl formatowania Markdown i hierarchię sekcji.
- Bloki kodu muszą określać język (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Jeśli system operacyjny ma znaczenie, podaj polecenia powłoki zarówno w wersji bash, jak i PowerShell.
- Używaj `> **Note:**`, `> **Tip:**`, a także `> **Troubleshooting:**` stylów wyróżnionych ramek.
- Tabele używają `| Header | Header |` formatu z pionowymi kreskami.

## Polecenia kompilacji i testów

| Działanie | Polecenie |
|--------|---------|
| **Przykłady w Pythonie** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Przykłady JS** | `cd javascript && npm install && node <script>.mjs` |
| **Przykłady C# przykłady** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (wersja webowa)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (wersja webowa)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Interfejs wiersza poleceń Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Generowanie diagramów** | `npx mmdc -i <input>.mmd -o <output>.svg` (wymaga uprawnień roota `npm install`) |

## Zależności zewnętrzne

- **Interfejs wiersza poleceń Foundry Local** jest używany w ćwiczeniach dotyczących CLI (`winget install Microsoft.FoundryLocal` lub `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Opcjonalna usługa SDK **usługa internetowa Foundry Local** udostępnia zgodny z OpenAI interfejs REST API na dynamicznym porcie.
- Do uruchomienia dowolnego przykładu nie są wymagane usługi w chmurze, klucze API ani subskrypcje platformy Azure.
- Część 10 (modele niestandardowe) wymaga dodatkowo `onnxruntime-genai` i pobiera wagi modelu z Hugging Face.

## Pliki, których nie należy zatwierdzać w repozytorium

Plik `.gitignore` powinien wykluczać (i w większości przypadków wyklucza):
- `.venv/` — środowiska wirtualne Pythona
- `node_modules/` — zależności npm
- `models/` — skompilowane pliki wyjściowe modelu ONNX (duże pliki binarne generowane w części 10)
- `cache_dir/` — pamięć podręczną pobranych modeli Hugging Face
- `.olive-cache/` — katalog roboczy Microsoft Olive
- `samples/audio/*.wav` — wygenerowane próbki audio (odtwarzane za pomocą `python samples/audio/generate_samples.py`)
- Standardowe artefakty kompilacji Pythona (`__pycache__/`, `*.egg-info/`, `dist/`, itp.)

## Licencja

MIT — zobacz `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->