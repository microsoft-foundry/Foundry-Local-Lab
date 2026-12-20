# Dziennik zmian — Foundry Local Workshop

Poniżej udokumentowano wszystkie istotne zmiany w tym warsztacie.

---

## Nadchodzące — odświeżenie SDK i warsztatu

### Zmieniono
- Przeniesiono przykłady w Pythonie, JavaScript i C# oraz backendy Zava na aktualne interfejsy API Foundry Local SDK, w tym łącznik Python Agent Framework i natywne sesje audio.
- Zaktualizowano wymagania wstępne warsztatu: Python 3.11–3.14, Node.js 22+ i .NET 10, a także dostosowano wymagania dotyczące silnika pakietu JavaScript.
- Odświeżono angielskie przewodniki po ćwiczeniach i plik README, uwzględniając aktualne polecenia CLI, wykrywanie możliwości modeli, cykl życia SDK i rejestrację modeli niestandardowych.
- Wyjaśniono, które historyczne znane problemy nadal wymagają weryfikacji przy użyciu aktualnych wersji SDK i sprzętu.
- Dodano raport weryfikacji i przywrócono ćwiczenia z SDK oraz agentami z przewodnikiem.
- Uniezależniono skrypt weryfikacji NPU od konkretnego katalogu repozytorium i opisu sprzętu.
- Wybrano Agent Framework 1.28.0 dla głównego projektu C# i odnotowano tę wersję w ćwiczeniu z pojedynczym agentem.
- Zaktualizowano JavaScript SDK do wersji 2.5.0 i użyto natywnych sesji do czatu i transkrypcji.

### Naprawiono
- Ujednolicono obsługę nieoczekiwanych odpowiedzi modułu oceniającego we wszystkich przykładach ewaluacyjnych, bez wymyślania domyślnych ocen.
- Zastąpiono niedziałający odnośnik do przepisów Olive działającą dokumentacją Olive.
- Poprawiono ścieżkę serwera WWW JavaScript do współdzielonego interfejsu użytkownika Zava.
- Zaktualizowano odnośnik do informacji o platformie po zmianie kotwicy w repozytorium nadrzędnym.
- Dodano ignorowanie nowo wygenerowanych przykładowych plików WAV i wariantów lokalnych plików środowiskowych.
- Zgłaszaj brakujące lub puste wygenerowane pliki audio jako błędy, a istniejące pliki zliczaj osobno.
- Usunięto problemy zgłaszane przez lint w przykładach Pythona i projekcie capstone.
- Zapewniono prawidłowe ramkowanie zdarzeń rewizji i końcowej ewaluacji projektu capstone w Pythonie jako NDJSON.
- Odrzucaj nieprawidłowe decyzje edytora projektu capstone zamiast uznawać je za akceptację.
- Zachowano dźwięk PCM z plików WAV zawierających rozszerzone lub dodatkowe fragmenty RIFF w przykładach JavaScript i C# dotyczących transkrypcji.
- Poprawiono numer części, czasy trwania i instrukcje generowania w przewodniku po przykładowym audio.

---

## 2026-03-11 — części 12 i 13, interfejs WWW, przepisanie Whisper, WinML/poprawka QNN i weryfikacja

### Dodano
- **Część 12: Tworzenie interfejsu WWW dla Zava Creative Writer** — nowy przewodnik po ćwiczeniach (`labs/part12-zava-ui.md`) z ćwiczeniami dotyczącymi strumieniowania NDJSON, przeglądarkowego `ReadableStream`, dynamicznych plakietek stanu agenta i strumieniowania tekstu artykułu w czasie rzeczywistym
- **Część 13: Warsztat ukończony** — nowe ćwiczenie podsumowujące (`labs/part13-workshop-complete.md`) z podsumowaniem wszystkich 12 części, dodatkowymi pomysłami i odnośnikami do zasobów
- **Interfejs użytkownika Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — współdzielony, czysty HTML/CSS/JS — interfejs przeglądarkowy używany przez wszystkie trzy backendy
- **Serwer HTTP JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — nowy serwer HTTP w stylu Express opakowujący orkiestrator, umożliwiający dostęp przez przeglądarkę
- **Backend ASP.NET Core w C# #:** `zava-creative-writer-local/src/csharp-web/Program.cs` oraz `ZavaCreativeWriterWeb.csproj` — nowy projekt minimalnego API obsługujący interfejs użytkownika i strumieniujący NDJSON
- **Generator przykładowych plików audio:** `samples/audio/generate_samples.py` — skrypt TTS działający offline, używający `pyttsx3` do generowania plików WAV w tematyce Zava na potrzeby części 9
- **Próbka audio:** `samples/audio/zava-full-project-walkthrough.wav` — nowa, dłuższa próbka audio do testowania transkrypcji
- **Skrypt weryfikacyjny:** `validate-npu-workaround.ps1` — zautomatyzowany skrypt PowerShell do weryfikacji obejścia NPU/QNN we wszystkich przykładach C# #
- **Diagramy Mermaid w formacie SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Obsługa wielu platform w WinML:** Wszystkie 3 pliki C# `.csproj` # (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) używają teraz warunkowego TFM i wzajemnie wykluczających się odwołań do pakietów, aby obsługiwać wiele platform. W systemie Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superset zawierający wtyczkę QNN EP). W systemach innych niż Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (podstawowy SDK). Zakodowany na stałe `win-arm64` RID w projektach Zava zastąpiono automatycznym wykrywaniem. Zastosowano obejście zależności przechodniej, które wyklucza zasoby natywne z `Microsoft.ML.OnnxRuntime.Gpu.Linux` , która zawiera błędne odwołanie win-arm64. Poprzednie obejście NPU z try-catch zostało usunięte ze wszystkich 7 plików C/## plików.

### Zmieniono
- **Część 9 (Whisper):** Znaczna przebudowa — JavaScript korzysta teraz z wbudowanego w SDK `AudioClient` (`model.createAudioClient()`) zamiast ręcznego wnioskowania ONNX Runtime; zaktualizowano opisy architektury, tabele porównawcze i diagramy potoku, aby odzwierciedlały podejście JS/i C# `AudioClient` w porównaniu z podejściem ONNX Runtime w Pythonie
- **Część 11:** Zaktualizowano odnośniki nawigacyjne (prowadzą teraz do części 12); dodano wyrenderowane diagramy SVG przedstawiające przepływ wywoływania narzędzi i sekwencję
- **Część 10:** Zaktualizowano nawigację tak, aby prowadziła przez część 12, zamiast kończyć warsztat
- **Whisper w Pythonie (`foundry-local-whisper.py`):** Rozszerzono o dodatkowe próbki audio i ulepszoną obsługę błędów
- **Whisper w JavaScript (`foundry-local-whisper.mjs`):** Przepisano, aby korzystał z `model.createAudioClient()` zamiast `audioClient.transcribe()` ręcznych sesji ONNX Runtime
- **FastAPI w Pythonie (`zava-creative-writer-local/src/api/main.py`):** Zaktualizowano, aby serwował pliki statyczne interfejsu użytkownika wraz z API
- **Konsola Zava w C# # (`zava-creative-writer-local/src/csharp/Program.cs`):** Usunięto obejście NPU (obsługiwane teraz przez pakiet WinML)
- **README.md:** Dodano sekcję części 12 z tabelami przykładów kodu i dodatkami backendu; dodano sekcję części 13; zaktualizowano cele nauki i strukturę projektu
- **KNOWN-ISSUES.md:** Usunięto rozwiązany problem #7 (C# — wariant modelu SDK NPU, obsługiwany teraz przez pakiet WinML). Pozostałe problemy ponumerowano ponownie od #1–#6. Zaktualizowano informacje o środowisku do .NET SDK 10.0.104
- **AGENTS.md:** Zaktualizowano drzewo struktury projektu o nowe `zava-creative-writer-local` wpisy (`ui/`, `csharp-web/`, `server.mjs`); zaktualizowano główne pakiety C# # oraz szczegóły warunkowego TFM
- **ćwiczenia/part2-foundry-local-sdk.md:** Zaktualizowano `.csproj` przykład, aby pokazywał pełny wzorzec obsługi wielu platform z warunkowym TFM, wzajemnie wykluczającymi się odwołaniami do pakietów i objaśnieniem

### Zweryfikowano
- Wszystkie 3 projekty C# # (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) kompilują się poprawnie w systemie Windows ARM64
- Przykład czatu (`dotnet run chat`): model ładuje się jako `phi-3.5-mini-instruct-qnn-npu:1` przez WinML/QNN — wariant NPU ładuje się bezpośrednio, bez powrotu do CPU
- Przykład agenta (`dotnet run agent`): działa od początku do końca w rozmowie wieloturowej, kod wyjścia 0
- Foundry Local CLI v0.8.117 i SDK v0.9.0 w .NET SDK 9.0.312

---

## 2026-03-11 — poprawki kodu, porządki w modelach, diagramy Mermaid i weryfikacja

### Naprawiono
- **Wszystkie 21 przykładów kodu (7 w Pythonie, 7 w JavaScript i 7 w C#):** Dodano `model.unload()` / `unload_model()` / `model.UnloadAsync()` sprzątanie przy zamykaniu, aby usunąć ostrzeżenia o wyciekach pamięci OGA (Znany problem #4)
- **csharp/WhisperTranscription.cs:** Zastąpiono zawodną `AppContext.BaseDirectory` ścieżkę względną rozwiązaniem `FindSamplesDirectory()` przeszukującym katalogi nadrzędne w celu niezawodnego odnalezienia `samples/audio` pliku (Znany problem #7)
- **csharp/csharp.csproj:** Zastąpiono zakodowany na stałe `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` mechanizmem automatycznego wykrywania z rozwiązaniem awaryjnym wykorzystującym `$(NETCoreSdkRuntimeIdentifier)` , dzięki czemu `dotnet run` działa na dowolnej platformie bez flagi `-r` flagi ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Zmieniono
- **Część 8:** Zastąpiono diagram pętli iteracji sterowanej ewaluacją w formie ramki ASCII wyrenderowanym obrazem SVG
- **Część 10:** Zastąpiono diagram potoku kompilacji z ASCII-owymi strzałkami wyrenderowanym obrazem SVG
- **Część 11:** Zastąpiono diagramy przepływu wywoływania narzędzi i sekwencji wyrenderowanymi obrazami SVG
- **Część 10:** Przeniesiono sekcję „Warsztat ukończony!” do części 11 (końcowego ćwiczenia); zastąpiono ją odnośnikiem „Następne kroki”
- **KNOWN-ISSUES.md:** Ponownie zweryfikowano wszystkie problemy względem CLI v0.8.117. Usunięto rozwiązane: wyciek pamięci OGA (— dodano sprzątanie), ścieżka Whisper (FindSamplesDirectory), utrzymujące się błędy HTTP 500 podczas wnioskowania (— nie udało się ich odtworzyć, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice ograniczenia (działają teraz z `"required"` i określonym wskazaniem funkcji w qwen2.5-0.5b). Zaktualizowano problem JS Whisper — wszystkie pliki zwracają teraz pusty/wynik binarny (— regresja z v0.9.x, poziom ważności podniesiony do „Poważny”). Zaktualizowano #4 identyfikatory RID C# z obejściem wykorzystującym automatyczne wykrywanie i [#497](https://github.com/microsoft/Foundry-Local/issues/497) odnośnikiem. Pozostało 7 otwartych problemów.
- **javascript/foundry-local-whisper.mjs:** Poprawiono nazwę zmiennej sprzątającej (`whisperModel` → `model`)

### Zweryfikowano
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — uruchamia się poprawnie ze sprzątaniem
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — uruchamia się poprawnie ze sprzątaniem
- C#: `dotnet build` kompiluje się bez ostrzeżeń i błędów (cel net9.0)
- Wszystkie 7 plików Pythona przechodzi kontrolę `py_compile` składni
- Wszystkie 7 plików JavaScript przechodzi weryfikację `node --check` składni

---

## 2026-03-10 — część 11: wywoływanie narzędzi, rozszerzenie API SDK i obsługa modeli

### Dodano
- **Część 11: wywoływanie narzędzi przy użyciu modeli lokalnych** — nowy przewodnik po ćwiczeniach (`labs/part11-tool-calling.md`) z 8 ćwiczeniami obejmującymi schematy narzędzi, przepływ wieloturowy, wiele wywołań narzędzi, narzędzia niestandardowe, wywoływanie narzędzi ChatClient i `tool_choice`
- **Przykład w Pythonie:** `python/foundry-local-tool-calling.py` — wywoływanie narzędzi za pomocą `get_weather`/`get_population` narzędzi przy użyciu OpenAI SDK
- **Przykład w JavaScript:** `javascript/foundry-local-tool-calling.mjs` — wywoływanie narzędzi przy użyciu natywnego `ChatClient` (`model.createChatClient()`)
- **Przykład w C# #:** `csharp/ToolCalling.cs` — wywoływanie narzędzi przy użyciu `ChatTool.CreateFunctionTool()` z OpenAI C# SDK
- **Część 2, ćwiczenie 7:** Natywne `ChatClient` — `model.createChatClient()` (JS) i `model.GetChatClientAsync()` (C#) jako alternatywy dla OpenAI SDK
- **Część 2, ćwiczenie 8:** Warianty modeli i dobór sprzętu — `selectVariant()`, `variants`, tabela wariantów NPU (7 modeli)
- **Część 2, ćwiczenie 9:** Aktualizacje modeli i katalogu — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Część 2, ćwiczenie 10:** Modele rozumujące — `phi-4-mini-reasoning` z `<think>` przykładami analizy znaczników
- **Część 3, ćwiczenie 4:** `createChatClient` jako alternatywa dla OpenAI SDK, z dokumentacją wzorca wywołania zwrotnego strumieniowania
- **AGENTS.md:** Dodano konwencje kodowania dotyczące wywoływania narzędzi, ChatClient i modeli rozumujących

### Zmieniono
- **Część 1:** Rozszerzono katalog modeli — dodano phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Część 2:** Rozszerzono tabele referencyjne API — dodano `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Część 2:** Zmieniono numerację ćwiczeń 7–9 na 10–13, aby uwzględnić nowe ćwiczenia
- **Część 3:** Zaktualizowano tabelę najważniejszych wniosków, uwzględniając natywny ChatClient
- **README.md:** Dodano sekcję części 11 z tabelą przykładów kodu; dodano cel nauki #11; zaktualizowano drzewo struktury projektu
- **csharp/Program.cs:** Dodano `toolcall` przypadek do routera CLI i zaktualizowano tekst pomocy

---

## 2026-03-09 — aktualizacja SDK v0.9.0, brytyjska odmiana angielskiego i walidacja

### Zmieniono
- **Wszystkie przykłady kodu (Python, JavaScript, C#):** Zaktualizowano do API Foundry Local SDK v0.9.0 — naprawiono `await catalog.getModel()` (brakowało `await`), zaktualizowano `FoundryLocalManager` wzorce inicjalizacji, poprawiono wykrywanie punktu końcowego
- **Wszystkie przewodniki po ćwiczeniach (części 1–10):** Przepisano na brytyjską odmianę angielskiego (np. colour, catalogue, optimised itd.)
- **Wszystkie przewodniki laboratoryjne:** Zaktualizowano przykłady kodu SDK, aby odpowiadały interfejsowi API w wersji v0.9.0
- **Wszystkie przewodniki laboratoryjne:** Zaktualizowano tabele dokumentacji API i bloki kodu ćwiczeń
- **Krytyczna poprawka JavaScript:** Dodano brakujący `await` w `catalog.getModel()` — zwracał `Promise` nie `Model` obiekt, powodując ciche błędy w dalszej części

### Zweryfikowano
- Wszystkie przykłady w Pythonie działają poprawnie z usługą Foundry Local
- Wszystkie przykłady w JavaScript działają poprawnie (Node.js 18+)
- C# projekt kompiluje się i działa na platformie .NET 9.0 (zgodność w przód z zestawem SDK net8.0)
- Zmodyfikowano i zweryfikowano 29 plików w całych warsztatach

---

## Indeks plików

| Plik | Ostatnia aktualizacja | Opis |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Rozszerzony katalog modeli |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nowe ćwiczenia 7–10, rozszerzone tabele API |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Nowe ćwiczenie 4 (ChatClient), zaktualizowane wnioski |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + brytyjska odmiana języka angielskiego |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + brytyjska odmiana języka angielskiego |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + brytyjska odmiana języka angielskiego |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + brytyjska odmiana języka angielskiego |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diagram Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + brytyjska odmiana języka angielskiego |
| `labs/part10-custom-models.md` | 2026-03-11 | Diagram Mermaid, przeniesiono sekcję „Warsztaty ukończone” do części 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Nowe laboratorium, diagramy Mermaid, sekcja „Warsztaty ukończone” |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Nowość: przykład wywoływania narzędzi |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Nowość: przykład wywoływania narzędzi |
| `csharp/ToolCalling.cs` | 2026-03-10 | Nowość: przykład wywoływania narzędzi |
| `csharp/Program.cs` | 2026-03-10 | Dodano `toolcall` polecenie CLI |
| `README.md` | 2026-03-10 | Część 11, struktura projektu |
| `AGENTS.md` | 2026-03-10 | Wywoływanie narzędzi + konwencje ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Usunięto rozwiązany problem #7, pozostało 6 otwartych problemów |
| `csharp/csharp.csproj` | 2026-03-11 | Wieloplatformowy TFM, WinML/warunkowe odwołania do bazowego SDK |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Wieloplatformowy TFM, automatyczne wykrywanie RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Wieloplatformowy TFM, automatyczne wykrywanie RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Usunięto obejście try/catch dla NPU |
| `csharp/SingleAgent.cs` | 2026-03-11 | Usunięto obejście try/catch dla NPU |
| `csharp/MultiAgent.cs` | 2026-03-11 | Usunięto obejście try/catch dla NPU |
| `csharp/RagPipeline.cs` | 2026-03-11 | Usunięto obejście try/catch dla NPU |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Usunięto obejście try/catch dla NPU |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Wieloplatformowy przykład pliku .csproj |
| `AGENTS.md` | 2026-03-11 | Zaktualizowano pakiety C# i szczegóły TFM |
| `CHANGELOG.md` | 2026-03-11 | Ten plik |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->