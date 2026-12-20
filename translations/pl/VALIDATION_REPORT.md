# Raport z walidacji: odświeżenie SDK i zawartości

## Zakres i podsumowanie

Ten raport obejmuje warsztaty Foundry Local w języku angielskim, przykłady i zasoby wdrożeniowe. Zawiera opis przeprowadzonych kontroli oraz obszarów, których nie udało się zweryfikować. Wygenerowane tłumaczenia nie są objęte zakresem.

- Zaktualizowano przykłady SDK w Pythonie, JavaScripcie i C# oraz anglojęzyczne instrukcje; nie edytowano wygenerowanych tłumaczeń.
- W systemie Windows x64 kilka przykładów w Pythonie uruchomiono z użyciem małego modelu z pamięci podręcznej. Ewaluacje z użyciem modelu domyślnego zakończyły się pomyślnie we wszystkich trzech ścieżkach i dla obu pięcioprzypadkowych kart wyników; końcowe odpowiedzi w Pythonie i JavaScripcie wykorzystujące narzędzia były niepoprawne mimo udanych wywołań narzędzi.
- Testy regresyjne w Pythonie i testy wywołań narzędzi w JavaScripcie oparte na atrapach przeszły pomyślnie. Wszystkie trzy projekty C# przeszły kompilację z rygorystycznymi ustawieniami po wybraniu Agent Framework 1.28.0 dla głównego projektu. Odizolowane uruchomienia JavaScriptu sprawdziły SDK, wywoływanie narzędzi i ograniczony potok Zava z użyciem modelu z pamięci podręcznej.
- macOS, Windows ARM64/NPU, konwersja modeli niestandardowych, pełne pokrycie z użyciem modelu domyślnego oraz kompletny potok interfejsu Zava pozostają niezweryfikowane.

## Środowisko testowe

Zaobserwowane uruchomienia na żywo przeprowadzono w systemie Windows x64 na komputerze z procesorem Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Pythonem 3.13.14 i Python SDK 2.5.0. Python Agent Framework miał wersję `1.0.0b261106`, a OpenAI Python SDK — 2.54.0. Zainstalowany manifest warsztatów dopuszcza zakres wersji; wymieniono tu wersje faktycznie przetestowane.

Pakiet wheel Python SDK 2.3.1, czyli minimalna wersja określona w manifeście, deklaruje importy audio używane w przykładzie Whisper. Ta kontrola statyczna nie potwierdza, że przykład działa w tej starszej wersji.

Kontrole JavaScriptu przeprowadzono z użyciem Node.js 24.24.0 i OpenAI JavaScript SDK 4.104.0. Początkowo użyto Foundry Local JavaScript SDK 1.2.4. Późniejsze kontrole korzystające wyłącznie z pamięci podręcznej używały SDK 2.5.0, a ONNX Runtime 1.32.0 i ONNX Runtime GenAI 0.20.0 przywrócono oddzielnie w tymczasowym katalogu sesji. Kontrole kompilacji C# wykonano przy użyciu .NET SDK 10.0.405.

We wcześniejszych testach czatu na żywo w Pythonie alias modelu i pamięć podręczną nadpisano w pamięci, aby użyć modelu `qwen2.5-0.5b` CPU z pamięci podręcznej. Pliki przykładów nadal domyślnie używają udokumentowanych aliasów. Udane testy Whispera korzystały z `whisper-tiny`, a nie z domyślnego modelu przykładu `whisper-medium`; późniejsze próby z modelem domyślnym opisano poniżej.

Uruchomienia C# na żywo korzystały z lokalnej kopii głównego projektu w ramach sesji, z tymi samymi zależnościami co projekt warsztatowy. Kopia ta używała modeli `qwen2.5-0.5b` lub `whisper-tiny` CPU z pamięci podręcznej, pomijała pobieranie dostawców wykonawczych i kończyła się niepowodzeniem zamiast pobierać brakujący model. Nie weryfikują one domyślnych aliasów ani niezmienionej konfiguracji uruchomieniowej.

W tej kopii `dotnet run --no-build --project <copy> -- <command>` zakończyło się powodzeniem dla `chat`, `rag`, `agent`, `multi`, `toolcall` i `whisper` (z `samples/audio/zava-customer-inquiry.wav` przekazanymi jawnie). Polecenie `eval` zakończyło działanie na nieprawidłowym JSON-ie oceniającym po sześciu wynikach. Pomyślne zakończenie procesu nie potwierdza jakości odpowiedzi.

Konsolę projektu końcowego C# również sprawdzono w lokalnej kopii sesyjnej z użyciem małego modelu z pamięci podręcznej, przy wyłączonych pobieraniu i ponawianiu prób oraz krótszych promptach i limitach tokenów. Potok zakończył działanie, ale artykuł został ucięty i zawierał nieprawdziwe twierdzenia. Kopię skompilowano bez metadanych SourceLink, ponieważ znajdowała się poza repozytorium Git; właściwy projekt przeszedł wcześniej kompilację z rygorystycznymi ustawieniami.

Uruchomienia JavaScriptu na żywo korzystały z odizolowanych kopii oraz lokalnej kopii `qwen2.5-0.5b`. W projekcie końcowym kopie zastępowały domyślny alias tym modelem CPU, wymagały modelu już obecnego w pamięci podręcznej, miały wyłączone pobieranie i ponawianie prób oraz używały krótszych promptów i limitów tokenów. Kopia aplikacji internetowej korzystała również z tymczasowego portu loopback. Ograniczony potok CLI powtórzono z SDK 2.5.0. Uruchomienia te nie potwierdzają działania z modelem domyślnym, pełnej pętli informacji zwrotnej ani ogólnej jakości odpowiedzi.

## Zestawienie

Zestawienie obejmuje śledzone pliki źródłowe w języku angielskim i wskazuje ukierunkowane testy, a nie kompleksowe pokrycie testami. Daty ostatnich commitów dotyczą tej gałęzi. Wygenerowane tłumaczenia i przetłumaczone obrazy zostały wykluczone.

| Ścieżka | Typ | Język/środowisko uruchomieniowe | Plik zależności | Testy | Ostatni commit |
|---|---|---|---|---|---|
| `.gitignore` | Konfiguracja | Różne | — | N/D | 2026-03-10 |
| `AGENTS.md` | Dokumentacja | Markdown/tekst | — | N/D | 2026-12-13 |
| `CHANGELOG.md` | Dokumentacja | Markdown/tekst | — | N/D | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentacja | Markdown/tekst | — | N/D | 2026-12-13 |
| `LICENSE` | Dokumentacja | Markdown/tekst | — | N/D | 2026-03-06 |
| `README.md` | Dokumentacja | Markdown/tekst | — | N/D | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentacja | Markdown/tekst | — | N/D | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Przykład | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/BasicChat.cs` | Przykład | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/MultiAgent.cs` | Przykład | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/Program.cs` | Przykład | .NET | `csharp/csharp.csproj` | Nie | 2026-03-11 |
| `csharp/RagPipeline.cs` | Przykład | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/SingleAgent.cs` | Przykład | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/ToolCalling.cs` | Przykład | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Przykład | .NET | `csharp/csharp.csproj` | Ukierunkowane | 2026-12-13 |
| `csharp/csharp.csproj` | Konfiguracja | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Zasób | Obraz | — | N/D | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Zasób | Obraz | — | N/D | 2026-03-11 |
| `images/part1-architecture.png` | Zasób | Obraz | — | N/D | 2026-03-06 |
| `images/part12-architecture.svg` | Zasób | Obraz | — | N/D | 2026-03-11 |
| `images/part12-message-types.svg` | Zasób | Obraz | — | N/D | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Zasób | Obraz | — | N/D | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Zasób | Obraz | — | N/D | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Zasób | Obraz | — | N/D | 2026-03-08 |
| `images/part5-agent-pattern.png` | Zasób | Obraz | — | N/D | 2026-03-08 |
| `images/part6-feedback-loop.png` | Zasób | Obraz | — | N/D | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Zasób | Obraz | — | N/D | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Zasób | Obraz | — | N/D | 2026-03-08 |
| `images/part6-shared-context.png` | Zasób | Obraz | — | N/D | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Zasób | Obraz | — | N/D | 2026-03-08 |
| `images/part7-zava-architecture.png` | Zasób | Obraz | — | N/D | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Zasób | Obraz | — | N/D | 2026-03-08 |
| `images/tool-calling-flow.svg` | Zasób | Obraz | — | N/D | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Zasób | Obraz | — | N/D | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Przykład | Node.js | `javascript/package.json` | Ukierunkowane | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/D | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Przykład | Node.js | `javascript/package.json` | Nie | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Przykład | Node.js | `javascript/package.json` | Nie | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Przykład | Node.js | `javascript/package.json` | Ukierunkowane | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/D | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Przykład | Node.js | `javascript/package.json` | Ukierunkowane | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/D | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Przykład | Node.js | `javascript/package.json` | Nie | 2026-12-13 |
| `javascript/foundry-local.mjs` | Przykład | Node.js | `javascript/package.json` | Nie | 2026-12-13 |
| `javascript/package.json` | Konfiguracja | Node.js | `javascript/package.json` | Nie | 2026-12-13 |
| `labs/part1-getting-started.md` | Laboratorium | Markdown | — | N/D | 2026-12-13 |
| `labs/part10-custom-models.md` | Laboratorium | Markdown | — | N/D | 2026-12-13 |
| `labs/part11-tool-calling.md` | Laboratorium | Markdown | — | N/D | 2026-12-13 |
| `labs/part12-zava-ui.md` | Laboratorium | Markdown | — | N/D | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Laboratorium | Markdown | — | N/D | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Laboratorium | Markdown | — | N/D | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Laboratorium | Markdown | — | N/D | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Laboratorium | Markdown | — | N/D | 2026-03-11 |
| `labs/part5-single-agents.md` | Laboratorium | Markdown | — | N/D | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Laboratorium | Markdown | — | N/D | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Laboratorium | Markdown | — | N/D | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Laboratorium | Markdown | — | N/D | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Laboratorium | Markdown | — | N/D | 2026-12-13 |
| `package.json` | Konfiguracja | Node.js | `package.json` | N/D | 2026-03-06 |
| `python/foundry-local-eval.py` | Przykład | Python | `python/requirements.txt` | Ukierunkowane | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Przykład | Python | `python/requirements.txt` | Nie | 2026-12-13 |
| `python/foundry-local-rag.py` | Przykład | Python | `python/requirements.txt` | Nie | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Przykład | Python | `python/requirements.txt` | Ukierunkowane | 2026-12-13 |
| `python/foundry-local-whisper.py` | Przykład | Python | `python/requirements.txt` | Ukierunkowane | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Przykład | Python | `python/requirements.txt` | Nie | 2026-12-13 |
| `python/foundry-local.py` | Przykład | Python | `python/requirements.txt` | Nie | 2026-12-13 |
| `python/requirements.txt` | Konfiguracja | Python | `python/requirements.txt` | Nie | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/D | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/D | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/D | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Zasób | Audio/dokumentacja | Zob. plik README dotyczący audio | Nie | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skrypt | Python | Zob. plik README dotyczący audio | Skoncentrowany | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Zasób | Audio/dokumentacja | Zob. plik README dotyczący audio | Nie | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Zasób | Audio/dokumentacja | Zob. plik README dotyczący audio | Nie | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Zasób | Audio/dokumentacja | Zob. plik README dotyczący audio | Nie | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Zasób | Audio/dokumentacja | Zob. plik README dotyczący audio | Nie | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Zasób | Audio/dokumentacja | Zob. plik README dotyczący audio | Nie | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Zasób | Audio/dokumentacja | Zob. plik README dotyczący audio | Nie | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfiguracja | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skrypt | PowerShell | — | Skoncentrowany | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Aplikacja | Python | `zava-creative-writer-local/src/api/requirements.txt` | Skoncentrowany | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Aplikacja | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Aplikacja | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Aplikacja | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Aplikacja | Python | `zava-creative-writer-local/src/api/requirements.txt` | Skoncentrowany | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Aplikacja | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Aplikacja | Python | `zava-creative-writer-local/src/api/requirements.txt` | Skoncentrowany | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Aplikacja | Python | `zava-creative-writer-local/src/api/requirements.txt` | Skoncentrowany | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfiguracja | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Aplikacja | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Skoncentrowany | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfiguracja | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Aplikacja | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Skoncentrowany | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfiguracja | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Aplikacja | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Skoncentrowany | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Aplikacja | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Aplikacja | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfiguracja | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Aplikacja | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Aplikacja | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Aplikacja | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Aplikacja | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Skoncentrowany | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Aplikacja | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Interfejs użytkownika | Przeglądarka | — | Nie | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Interfejs użytkownika | Przeglądarka | — | Nie | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Interfejs użytkownika | Przeglądarka | — | Nie | 2026-03-11 |

Nie `.github/` katalogu, przepływu pracy CI repozytorium, konfiguracji Dependabot ani przepływu pracy CodeQL `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` ani `CONTRIBUTING.md` nie znaleziono w kopii roboczej. Nie zweryfikowano ustawień repozytorium ani funkcji zabezpieczeń na poziomie organizacji.

## Mapa laboratoriów na kod

| Część | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Ćwiczenia CLI | Ćwiczenia CLI | Ćwiczenia CLI |
| 2–3: SDK i czat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Pojedynczy agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Wielu agentów | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Projekt końcowy Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Ewaluacja | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Modele niestandardowe | Polecenia laboratoryjne i przykłady w tekście | Polecenia laboratoryjne i przykłady w tekście | Polecenia laboratoryjne i przykłady w tekście |
| 11: Wywoływanie narzędzi | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Interfejs WWW | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Podsumowanie | Podsumowanie | Podsumowanie | Podsumowanie |

Część 12 współdzieli pliki znajdujące się w `zava-creative-writer-local/ui/`. Część 9 używa `samples/audio/`. Części 1, 10 i 13 nie mają osobnego przykładowego pliku dla każdego języka. Wskazane pliki istnieją; ta kontrola nie potwierdza, że uruchomiono każdy fragment kodu.

## Wyniki według części i ścieżki

| Część | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Zaobserwowano działanie poleceń CLI dotyczących wersji, katalogu i informacji o modelu w systemie Windows. Nie sprawdzono ponownie domyślnego uruchomienia modelu w trybie interaktywnym. | To samo CLI. | To samo CLI. |
| 2–3: SDK i czat | Menedżer SDK, ładowanie modelu, dynamicznie wykryty punkt końcowy i czat strumieniowy działały z buforowanym małym modelem. | Kopia natywnego przykładu czatu SDK 2.5.0, działająca wyłącznie z buforowanymi danymi, przesyłała odpowiedź strumieniowo. Nie testowano domyślnego aliasu, a odpowiedź zawierała błędy faktograficzne. | Domyślny przykład czatu uruchomił się poprawnie po skonfigurowaniu dostawcy. |
| 4: RAG | Przykład uruchomiono z buforowanym małym modelem. Jakości wyników nie oceniano systematycznie. | Ograniczona kopia SDK 2.5.0 uruchomiła się z buforowanym modelem, ale zawierała szczegóły instalacji nieobecne w pobranym kontekście. | Domyślny przykład RAG uruchomił się po skonfigurowaniu dostawcy; jakości ugruntowania odpowiedzi nie oceniano systematycznie. |
| 5–6: Agenci | Przykłady pojedynczego agenta i wielu agentów uruchomiono z buforowanym małym modelem. Zaobserwowano kompletne odpowiedzi Agent Framework oraz odpowiedzi przesyłane strumieniowo; sesja obejmująca dwie tury przywołała imię podane w pierwszej turze. | Ograniczone kopie SDK 2.5.0 wykonały wywołania pojedynczego agenta i wielu agentów z buforowanym modelem; wynik działania wielu agentów został ucięty. | Domyślne przykłady pojedynczego agenta i wielu agentów zakończyły się po skonfigurowaniu dostawcy; jakości wyników nie oceniano systematycznie. |
| 7: Projekt końcowy Zava | Testy agentów z atrapami obejmują akceptację i dwie rundy poprawek. Nie uruchomiono pełnego potoku z rzeczywistym API. | Ograniczona kopia CLI z buforowanym modelem wykonała badania, wyszukiwanie produktów, pisanie i redakcję przy użyciu SDK 2.5.0. Nie sprawdzano ustawień domyślnych ani poprawek. | Ograniczona kopia konsolowa z buforowanym modelem wykonała cały potok. Artykuł został ucięty i zawierał nieścisłości; ustawienia domyślne i poprawki pozostają niezweryfikowane. |
| 8: Ewaluacja | Domyślny model ukończył obie pięcioprzypadkowe karty wyników. Wcześniejsze uruchomienie z małym modelem zakończyło się po siedmiu wynikach z powodu nieprawidłowego wyniku sędziego. | Domyślny model ukończył obie pięcioprzypadkowe karty wyników. Wcześniejsze ograniczone uruchomienie z małym modelem zakończyło się po jednym wyniku z powodu nieprawidłowego wyniku sędziego. | Po pomyślnym skonfigurowaniu dostawcy domyślny model ukończył obie pięcioprzypadkowe karty wyników. Wcześniejsze uruchomienie z buforowanym modelem zakończyło się po sześciu wynikach z powodu nieprawidłowego wyniku sędziego. |
| 9: Whisper | Domyślny `whisper-medium` przykład zwrócił tekst dla wszystkich sześciu plików WAV z podziałem na fragmenty, ale w długiej transkrypcji brakowało części treści. Nie oceniano dokładności pełnej transkrypcji. | Domyślny `whisper-medium` przykład zwrócił tekst dla wszystkich sześciu plików WAV z podziałem na fragmenty, ale w długiej transkrypcji brakowało części treści. Nie oceniano dokładności pełnej transkrypcji. | Kopia walidacyjna z wybranym procesorem CPU `whisper-medium` dokonała transkrypcji wszystkich sześciu plików w poniższym porównaniu. Domyślny wariant CUDA załadował się, ale transkrypcja pierwszego pliku nie powiodła się z powodu niedostępnych zależności środowiska uruchomieniowego. |
| 10: Modele niestandardowe | Nie uruchomiono konwersji, rejestracji ani wnioskowania Qwen3. | Nie uruchomiono wnioskowania z modelem niestandardowym. | Nie uruchomiono wnioskowania z modelem niestandardowym. |
| 11: Wywoływanie narzędzi | Buforowany model zażądał `get_weather`; w odpowiedzi końcowej błędnie stwierdził, że wystąpił błąd. | Testy oparte na atrapach obejmują rozmowę z wynikiem narzędzia oraz bezpośrednią odpowiedź. Uruchomienie SDK 2.5.0 z buforowanym modelem zażądało `get_weather`, ale w odpowiedzi końcowej błędnie stwierdziło, że wystąpił błąd. | Kopia walidacyjna zażądała `get_weather`, ale w odpowiedzi końcowej błędnie stwierdziła, że wystąpił błąd. |
| 12: Interfejs WWW | Domyślne uruchomienie FastAPI przesyłało w Edge prawidłowe dane NDJSON i tekst autora, ale w ciągu dziesięciu minut nie dotarło do edytora. | Domyślne uruchomienie aplikacji WWW przesyłało w Edge prawidłowe dane NDJSON i tekst autora, ale w ciągu dziesięciu minut nie dotarło do edytora. | Domyślne uruchomienie aplikacji WWW przesyłało w Edge prawidłowe dane NDJSON i dotarło do poprawki zażądanej przez edytor. Kolejna odpowiedź edytora była nieprawidłowa, a interfejs wyświetlił błąd; mimo to wszystkie plakietki nadal miały stan `done`. Pomyślnego ukończenia nie zweryfikowano. |

Część 13 i pozostała, niezmodyfikowana zawartość warsztatów nie były objęte tym ukierunkowanym przeglądem aktualizacyjnym. Status „nie uruchomiono” nie oznacza pozytywnego wyniku.

### Dodatkowe kontrole z użyciem domyślnego modelu

Te kontrole przeprowadzono w systemie Windows x64, z włączonym pobieraniem modeli i dostawców wykonawczych. Nie potwierdzają one wyników na innych platformach ani sprzęcie.

| Obszar | Zaobserwowany wynik |
|---|---|
| Czat i RAG w Pythonie | Udokumentowane `phi-3.5-mini` przykłady czatu i RAG wygenerowały odpowiedzi. Przekierowane wyjście czatu początkowo nie działało z powodu kodowania konsoli Windows; ustawienie `PYTHONUTF8=1` pozwoliło dokończyć czat. Jakości odpowiedzi RAG nie oceniano systematycznie. |
| Wywoływanie narzędzi w Pythonie | Domyślny `qwen2.5-0.5b` przykład zażądał użycia narzędzia pogodowego, ale podał błędną odpowiedź końcową. Kopia tworzona na czas sesji, w której zmieniono tylko prompt, zażądała użycia narzędzia populacyjnego i zwróciła 8,8 miliona. Przekierowanie wyjścia wymagało UTF-8. |
| Wywoływanie narzędzi w Pythonie / Qwen3 | Kopie działające w pamięci, używając `qwen3-0.6b` zażądały użycia narzędzi pogodowego i populacyjnego dla odpowiednich promptów. Obie początkowo zwróciły pustą odpowiedź końcową. Kolejne uruchomienie dotyczące pogody z zaktualizowanym przykładem wyświetliło wynik narzędzia i zakończyło się jawnym błędem pustej odpowiedzi. |
| Wywoływanie narzędzi w Pythonie / Phi-4-mini | Kopia w pamięci, która używając `phi-4-mini` pobrała i załadowała model, ale zamiast ustrukturyzowanego wywołania narzędzia zwróciła bezpośrednio żądanie funkcji w postaci tekstowego JSON-a. Narzędzie nie zostało uruchomione. |
| Agent w Pythonie i FastAPI | Początkowe próby uruchomienia z domyślnymi ustawieniami nie powiodły się po błędach transportu katalogu; zgłoszono, że wybrany model nie został znaleziony. Nie dowodzi to, że aliasy nie istnieją. Późniejsza ponowna próba z FastAPI załadowała model domyślny i udostępniła wspólny interfejs w bezgłowym Edge. Żądanie artykułu zwróciło HTTP 200 i 789 poprawnych rekordów NDJSON, w tym strumieniowany tekst autora; odznaki researcher i marketing osiągnęły `done`, podczas gdy writer pozostał na poziomie `running` i editor `waiting`. Żądanie nie zakończyło się w ciągu dziesięciu minut, więc nie zweryfikowano pętli informacji zwrotnej ewaluatora. |
| Whisper w Pythonie | Pierwsze uruchomienie z domyślnymi ustawieniami `whisper-medium` nie powiodło się po błędach transportu katalogu. Późniejsza ponowiona próba z zabezpieczeniami pobrała model, zwróciła tekst dla wszystkich sześciu plików WAV i zakończyła się pomyślnie; najdłuższy plik podzielono na dziewięć fragmentów, ale w wyniku pominięto znaczne partie. Nie oceniono dokładności pełnej transkrypcji. |
| Ewaluacja w Pythonie | Po przerwaniu początkowego uruchomienia z powodu presji na pamięć, zabezpieczone uruchomienie domyślnego modelu `phi-3.5-mini` CPU ukończyło obie pięcioprzypadkowe karty wyników. Łączny wynik bazowy wyniósł 0,95, a wynik specjalistyczny 0,97; sędzia-model ocenił wszystkie dziesięć odpowiedzi na 5/5. Te automatyczne wyniki nie potwierdzają jakości odpowiedzi. |
| Czat w JavaScript | Domyślny model `phi-3.5-mini` został pobrany i załadowany, ale generowanie natywne nie powiodło się podczas alokowania pamięci podręcznej klucz-wartość dla kontekstu modelu o długości 131 072 tokenów. Ponowna próba z mniejszym limitem wyjścia wygenerowała odpowiedź, ale została przerwana, zanim potwierdzono jej zakończenie, gdy równoległe kontrole niemal wyczerpały dostępną pamięć. Kolejna zabezpieczona próba została przerwana, gdy ilość wolnej pamięci spadła poniżej bezpiecznego progu. Nie zweryfikowano, czy limit rozwiązuje problem. |
| Ewaluacja w JavaScript | Domyślny model `phi-3.5-mini` ukończył obie pięcioprzypadkowe karty wyników. Łączny wynik bazowy wyniósł 0,95, a wynik specjalistyczny 0,97; sędzia-model ocenił wszystkie dziesięć odpowiedzi na 5/5. Te automatyczne wyniki nie potwierdzają jakości odpowiedzi. |
| Wywoływanie narzędzi w JavaScript | Domyślna próbka `qwen2.5-0.5b` zażądała użycia narzędzia pogodowego i wyświetliła jego symulowany wynik, ale w odpowiedzi końcowej błędnie stwierdziła, że wystąpił błąd. |
| Wywoływanie narzędzi w JavaScript / Qwen3 | Izolowana kopia, w której zmieniono wyłącznie alias na `qwen3-0.6b` zażądała użycia narzędzia pogodowego i wyświetliła wynik, po czym zakończyła działanie z nowym, jawnym błędem pustej odpowiedzi. |
| Wywoływanie narzędzi w JavaScript / Phi-4-mini | Izolowana kopia, w której zmieniono wyłącznie alias na `phi-4-mini` została przerwana, ponieważ pobieranie modelu nie zakończyło się w ciągu ośmiu minut. Nie przetestowano wywoływania narzędzi. |
| Whisper w JavaScript | Domyślna próbka użyła `openai-whisper-medium-generic-cpu:4`, zwróciła tekst dla wszystkich sześciu plików WAV i zakończyła się pomyślnie. Najdłuższe nagranie podzielono na dziewięć fragmentów; w wyniku były pominięcia, a dokładności pełnej transkrypcji nie oceniono. |
| Aplikacja webowa w JavaScript | Domyślny backend początkowo nie uruchomił się po błędach transportu katalogu; ponowna próba załadowała domyślny model CPU i udostępniła wspólny interfejs w bezgłowym Edge. Żądanie artykułu zwróciło HTTP 200 i 724 poprawne rekordy NDJSON, w tym strumieniowany tekst autora; odznaki researcher i marketing osiągnęły `done`, podczas gdy writer pozostał na poziomie `running` i editor `waiting`. Żądanie nie zakończyło się w ciągu dziesięciu minut, więc nie zweryfikowano pętli informacji zwrotnej ewaluatora. |
| C# czat, RAG i agenci | Początkowa konfiguracja czatu nie powiodła się, gdy SDK wybrał model TensorRT RTX po nieudanym pobraniu dostawcy CUDA. Po pomyślnej konfiguracji dostawcy niezmodyfikowane polecenia `chat`, `rag`, `agent` i `multi` zakończyły się z kodem `phi-3.5-mini-instruct-trtrtx-gpu:2`. Jakość wyników nie została systematycznie oceniona. |
| C# aplikacja webowa | Początkowe uruchomienie wybrało wariant TensorRT RTX po nieudanym pobraniu dostawcy CUDA; ładowanie modelu nie powiodło się, ponieważ brakowało biblioteki CUDA. Późniejsza ponowna próba zakończyła konfigurację dostawcy i udostępniła interfejs w bezgłowym Edge. Żądanie artykułu zwróciło HTTP 200 i 3016 poprawnych rekordów NDJSON. Edytor poprosił o poprawki, co spowodowało ponowne uruchomienie badań i pisania, ale kolejna odpowiedź edytora była nieprawidłowa i interfejs wyświetlił błąd, podczas gdy wszystkie cztery odznaki pozostały na poziomie `done`. |
| C# wywoływanie narzędzi | Podczas późniejszego uruchomienia konfiguracja dostawcy wykonawczego zakończyła się pomyślnie, a domyślny model `qwen2.5-0.5b` został pobrany, ale wybrany wariant OpenVINO NPU nie załadował się, ponieważ brakowało eksperymentalnej funkcji ONNX Runtime. Nie doszło do wywołania narzędzia ani wygenerowania odpowiedzi końcowej. |
| C# ewaluacja | Po pomyślnym zakończeniu konfiguracji dostawcy wykonawczego domyślny model `phi-3.5-mini-instruct-trtrtx-gpu:2` ukończył obie pięcioprzypadkowe karty wyników. Łączny wynik bazowy wyniósł 0,93, a wynik specjalistyczny 0,94; sędzia-model ocenił wszystkie dziesięć odpowiedzi na 5/5. Te automatyczne wyniki nie potwierdzają jakości odpowiedzi. |
| C# Whisper | Pobieranie domyślnego modelu `whisper-medium` i jego `openai-whisper-medium-cuda-gpu:3` ładowanie zakończyły się powodzeniem po konfiguracji dostawcy. Transkrypcja nie powiodła się dla pierwszego pliku WAV: środowisko uruchomieniowe zgłosiło `nvrtc64_120_0.dll` brakujący składnik oraz błąd grafu cuDNN Flash Attention. |
| Konstruktor Part 10 | `onnxruntime-genai` zainstalowano wersję 0.20.0, ale wyświetlenie pomocy konstruktora nie powiodło się, ponieważ brakowało `onnx_ir` . Podczas instalowania wymaganych zależności konstruktora ze skonfigurowanego źródła pakietów wystąpiły przekroczenia limitu czasu TLS i niezgodność integralności pakietu. Kolejna próba ponownie nie przeszła kontroli integralności; nie pominięto jej. Konfiguracja modelu Hugging Face była dostępna, ale nie uruchomiono konwersji, rejestracji pamięci podręcznej ani wnioskowania. |

### Część 9 — dalsze testy długiego audio

W pierwotnych uruchomieniach w Pythonie i JavaScript z domyślnymi ustawieniami pominięto znaczne fragmenty `zava-full-project-walkthrough.wav` mimo wydrukowania ostatniego zdania. W osobnym, ograniczonym teście z Python SDK 2.5.0 użyto tego samego wariantu modelu `openai-whisper-medium-generic-cpu:4` i opcji języka angielskiego dla odcinka nagrania trwającego od 30 do 60 sekund. Zwrócono tylko `the`. Podzielenie tego samego przedziału na dwa żądania po 15 sekund zwróciło znacznie więcej sformułowań obecnych w tekście referencyjnym generatora. Ten pojedynczy odcinek nie pozwolił ustalić niezawodnej długości fragmentu.

Przed kolejnym uruchomieniem A/B porównanie zdefiniowało **uporządkowaną zgodność słów** jako długość najdłuższego wspólnego podciągu tokenów słów złożonych z małych liter ASCII i znaków alfanumerycznych, podzieloną przez liczbę tokenów w tekście referencyjnym `samples/audio/generate_samples.py`. Ta miara pomija wielkość liter i interpunkcję, ale nie normalizuje zapisów słownych liczb ani nazw produktów; mierzy zgodność słów, a nie znaczenie czy poprawność faktograficzną. Zmiana na 15 sekund wymagała poprawy o co najmniej 0,05 w nieważonej średniej dla sześciu plików w każdej ukończonej ścieżce, bez spadku wyniku dla żadnego pliku o więcej niż 0,02. To praktyczne kryteria kontrolne, a nie gwarancje statystyczne.

Kopie próbek Pythona, JavaScriptu i C działające w obrębie sesji# przetworzyły sześć dołączonych plików WAV w systemie Windows x64 z SDK 2.5.0, językiem angielskim i `openai-whisper-medium-generic-cpu:4`, raz z fragmentami 30-sekundowymi, a raz z 15-sekundowymi. Kopie korzystały z lokalnej dla sesji pamięci podręcznej modelu; w C# jawnie wybrano wariant CPU i pominięto pobieranie dostawców. Partia z fragmentami 15-sekundowymi dotarła do ostatniego pliku, zanim pięciominutowy limit ją zatrzymał; ten plik przetworzono osobno w nowej sesji z tym samym modelem i rozmiarem fragmentu. Zaokrąglone wyniki zgodności były identyczne w trzech ścieżkach:

| Nagranie | 30 sekund | 15 sekund |
|---|---:|---:|
| Zapytanie klienta | 1.000 | 1.000 |
| Pełny opis projektu | 0.717 | 0.752 |
| Recenzja produktu | 0.926 | 0.543 |
| Planowanie projektu | 0.876 | 0.570 |
| Rozmowa z pomocą techniczną | 0.988 | 0.988 |
| Przygotowanie warsztatów | 0.940 | 0.933 |
| **Średnia nieważona** | **0.908** | **0.798** |

Krótsze fragmenty poprawiły wynik długiego pliku, ale znacznie go obniżyły w dwóch innych, więc zadeklarowane wcześniej kryterium nie zostało spełnione, a próbki zachowują fragmenty 30-sekundowe. Są to pojedyncze uruchomienia dla każdego ustawienia na jednym wariancie CPU, a ostatni plik w C# przetworzono osobno; wyniki nie dowodzą ogólnej równoważności, dokładności ani przyczyny pominięć. Porównaj pełne transkrypcje z nagraniami.

### Część 8 — ponowne porównanie

W każdej ścieżce sekwencyjnie przeprowadzono jeszcze jedną ewaluację z domyślnym modelem, bez modyfikacji, na tym samym komputerze z Windows x64, przy użyciu tego samego zbioru danych, wariantów promptów, wersji SDK i wariantów modeli co w ukończonych powyżej uruchomieniach. W Pythonie i JavaScript użyto `Phi-3.5-mini-instruct-generic-cpu:2`; w C# użyto `phi-3.5-mini-instruct-trtrtx-gpu:2`. Wszystkie trzy powtórzenia zakończyły się pomyślnie.

Przed powtórzeniami w tej kontroli ustalono praktyczne tolerancje dla wyświetlanych, zaokrąglonych wyników: różnica bezwzględna do 0,05 dla wyników łącznych, 0,10 dla każdego wyniku reguły oraz jeden punkt dla każdej oceny sędziego w skali 1–5. Próg dla wyniku łącznego odpowiada kontroli różnicy pięciu punktów procentowych; próg dla reguł uwzględnia niewielką zmianę dyskretnego pokrycia słów kluczowych, a próg dla sędziego dopuszcza przesunięcie o jeden stopień porządkowy. Są to przyjęte na potrzeby porównania wartości, a nie statystycznie ustalone granice ani gwarancje jakości.

| Ścieżka | Łączny wynik bazowy: pierwsze uruchomienie → powtórzenie | Łączny wynik specjalistyczny: pierwsze uruchomienie → powtórzenie | Porównanie poszczególnych przypadków |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Wszystkie dziesięć wyników reguł, ocen sędziego, udziałów słów kluczowych i kontroli długości/oraz sprawdzania niedozwolonych terminów pozostało bez zmian. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Wszystkie dziesięć wyników reguł, ocen sędziego, udziałów słów kluczowych i kontroli długości/oraz sprawdzania niedozwolonych terminów pozostało bez zmian. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Zmieniło się siedem z dziesięciu wyników reguł; trzy przekroczyły tolerancję 0,10 dla przypadku. Wszystkie dziesięć ocen sędziego pozostało na poziomie 5/5, a kontrole długości pozostały bez zmian. Jeden wynik sprawdzania niedozwolonych terminów zmienił się z niezaliczonego na zaliczony. |

W przypadku C#, zmienione wyniki reguł dotyczyły przypadków bazowych 2: 0,87 → 1,00, 3: 0,93 → 0,87 i 4: 0,87 → 1,00; oraz przypadków specjalistycznych 1: 1,00 → 0,93, 2: 1,00 → 0,93, 3: 0,87 → 0,93 i 4: 0,67 → 0,93. Zmiana wyniku sprawdzania niedozwolonych terminów wystąpiła w przypadku specjalistycznym 4. Wszystkie zmiany wyniku łącznego mieściły się w granicy kontrolnej 0,05; w C# zmienność wyników na poziomie przypadków przekroczyła ustaloną granicę dla wyników reguł, mimo spełnienia jej dla agregatu. Próbki nie definiują ogólnego progu zaliczenia dla poszczególnych przypadków.

Są to obserwacje z dwóch uruchomień na każdą ścieżkę, a nie dowód ogólnej powtarzalności ani poprawności faktograficznej. Identyczne wyświetlane wyniki nie dowodzą, że odpowiedzi modelu były identyczne.

## Kontrole i ograniczenia

| Kontrola | Wynik |
|---|---|
| `python -m unittest discover -s python/tests -v` | Zaliczyło piętnaście ukierunkowanych testów w Pythonie, w tym testy obsługi wyników narzędzi i pustych odpowiedzi, błędów generatora audio, analizowania odpowiedzi sędziego, dzielenia długich plików WAV na fragmenty, czyszczenia strumienia autora i formatowania żądań poprawek przez orkiestrator. |
| Testy regresyjne edytora w projekcie Capstone | Dwa testy w Pythonie, dwa testy w JavaScript i uprząż testowa C# obejmują zaakceptowane, poprawione i nieprawidłowe decyzje edytora. Testy w Pythonie i JavaScript sprawdzają również zdarzenia błędów na ścieżce początkowej i ścieżce poprawek. Oba projekty# Capstone w C skompilowano z ostrzeżeniami traktowanymi jako błędy. |
| Testy regresyjne dzielenia plików WAV na fragmenty | Zaliczyło dziewięć skonfigurowanych testów przekrojowych, w tym sprawdzenie nagłówków sześciu dołączonych plików WAV, fragmentów kanonicznych i dopełnionych, zgodności bajt po bajcie danych PCM oraz odrzucania nieprawidłowych danych wejściowych w JavaScript i C#. Uruchomienie obejmujące wyłącznie JavaScript zaliczyło cztery testy i pominęło pięć przypadków przekrojowych, gdy nie skonfigurowano uprzęży testowych. |
| Kompilacja Pythona | Skompilowano wszystkie 20 śledzonych plików źródłowych w języku angielskim w Pythonie, używając odizolowanych ścieżek wyjściowych o krótkich nazwach. |
| Test dymny aplikacji webowej w Pythonie | Przy użyciu agentów zastępczych klient testowy FastAPI zwrócił zgodne pliki wspólnego interfejsu oraz 30 poprawnych rekordów NDJSON dla żądania artykułu z dwiema poprawkami. Nie testowano działającego modelu ani przeglądarki. |
| `node --test` w testach wywoływania narzędzi i ewaluacji | Pięć testów zaliczono w odizolowanej instalacji SDK 2.5.0, w tym dodany test regresyjny pustej odpowiedzi; odpowiedzi API były symulowane. |
| Kontrole zależności JavaScript | Instalacje testowe obu manifestów JavaScript rozwiązały zależności do SDK 2.5.0 i spełniły zadeklarowane ograniczenia zależności. Zapytania o ostrzeżenia dla obu rozwiązanych grafów nie wykazały żadnych problemów; kompletność źródeł ostrzeżeń jest nieznana. Nie wygenerowano plików blokad repozytorium. |
| `node --check` | Wszystkie 18 plików JavaScript przeszło kontrole składni. Po przywróceniu zgodnego ładunku natywnego do środowiska testowego odizolowane sprawdzenie SDK i wybrane uruchomienia z modelami w pamięci podręcznej rozpoczęły się pomyślnie. |
| Test dymny aplikacji webowej w JavaScript | Odizolowana kopia uruchomiła się z `node --no-warnings server.mjs` i modelem z pamięci podręcznej. Ograniczone żądanie `POST /api/article` zwróciło kod 200 oraz zdarzenia potoku i częściowego strumienia autora. Po poprawieniu ścieżki `GET /` i `GET /app.js` zwróciły kod 200 i zgodne pliki wspólnego interfejsu; żądania POST nie powtórzono. |
| `dotnet build -warnaserror` | Oba projekty Capstone przywrócono i skompilowano po aktualizacji zależności kompilacji. Główny projekt przywrócono i skompilowano z Agent Framework 1.28.0 i OpenAI 2.15.0. Wybrano wersję 1.29.0 jako najnowsze wydanie stabilne, ale nie była dostępna w skonfigurowanym źródle (`NU1102`); nie zweryfikowano zachowania środowiska uruchomieniowego. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Polecenie nie wykryło podatnych pakietów w bieżących źródłach. Nie dowodzi to, że źródła zawierają kompletną bazę danych porad bezpieczeństwa. |
| Kompilacja zgodności głównego projektu | Kopia lokalna dla sesji, zbudowana z katalogiem z części 2, konwersacją z części 5 i fragmentami nagłówków z części 6 przy użyciu Agent Framework 1.28.0. Osobny zestaw testów przeszedł 12 przypadków analizatora sędziego w tej kopii. |
| Kontrola# bez RID | W systemie Windows x64 kopia projektu lokalna dla sesji, w której usunięto właściwość `RuntimeIdentifier` została zbudowana z włączonym traktowaniem ostrzeżeń jako błędów. Następnie uruchomiono czat z buforowanym modelem i SDK 2.5.0; ARM64 i macOS pozostają niezweryfikowane. |
| Ruff | Przykłady w języku Python, testy, generator audio i API projektu końcowego przeszły `ruff check` po rozwiązaniu dziewięciu usterek. |
| Dokumentacja | Kontrola lokalnych odnośników Markdown i HTML, odwołań do obrazów oraz lokalnych kotwic nie wykazała błędów wśród 136 odwołań. Po naprawieniu odnośnika do platformy 58 publicznych adresów URL i wskazane przez nie kotwice odpowiedziały pomyślnie. Wykluczono dziewięć lokalnych przykładów, trzy identyfikatory przestrzeni nazw XML i jeden adres URL usługi pakietów. Kontrola nie obejmuje wszystkich formatów odnośników Markdown ani nie uruchamia każdego fragmentu kodu. |
| Zasoby obrazów i audio | Wszystkie 18 śledzonych obrazów zostało poprawnie sparsowanych jako SVG lub przeszło kontrolę CRC PNG i strumienia obrazu. Wszystkie sześć śledzonych plików WAV miało czytelne nagłówki. Test w katalogu tymczasowym systemu Windows wygenerował sześć plików WAV przy użyciu pyttsx3 2.99; zaktualizowany skrypt osobno wygenerował i sprawdził jeden krótki plik WAV, a przy drugim uruchomieniu poprawnie go pominął. |
| Mermaid CLI | Tymczasowa instalacja manifestu głównego z wyłączonymi skryptami wyrenderowała mały diagram testowy do SVG przy użyciu istniejącej lokalnej przeglądarki Edge. Repozytorium nie zawiera śledzonych plików `.mmd` źródłowych. |
| Wygenerowane zasoby | W odświeżających commitach nie uwzględniono przetłumaczonych plików, zasobów modeli ani wygenerowanego audio. |
| Skrypt walidacji NPU | `tests/validate-npu-workaround.tests.ps1` przeszedł symulowane przypadki powodzenia i niepowodzenia w Windows PowerShell i PowerShell 7. W systemie Windows x64 rzeczywista kontrola wstępna zakończyła się na etapie `NU1102` przed uruchomieniem przykładów; nie potwierdzono działania NPU. |

Pierwsze, niepodzielone na fragmenty żądanie Python Whisper ucięło nagranie o długości 34,9 sekundy. Po włączeniu podziału na fragmenty nagranie o długości 251,8 sekundy dotarło do ostatniego zdania. Wszystkie trzy ścieżki zwróciły tekst dla wszystkich sześciu dołączonych nagrań przy użyciu wyłącznie pamięci podręcznej w kopiach `whisper-tiny` walidacyjnych. To dowód poprawy pokrycia, a nie kompletna ocena jakości transkrypcji ani test zgodności między językami. JavaScript i C# lokalizują teraz bloki formatu i danych RIFF; Python używa standardowego `wave` analizatora składni.

W kontrolach sześciu plików użyto poleceń `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` oraz `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Kopie korzystały z dołączonego katalogu WAV i modelu CPU z pamięci podręcznej oraz odmawiały pobierania modeli; nie testowały konfiguracji domyślnej. `whisper-medium` Pełne wyszukiwanie testów JavaScript zostało zablokowane przez brak zależności z kopii repozytorium w dwóch innych testach; ukierunkowane testy WAV i edytora przeszły.

Przykłady oceny akceptują teraz sam wynik w formacie JSON lub jednoznacznie wskazany wynik w tekście niebędącym JSON-em, a także informują, gdy brakuje uzasadnienia. Inne nieprawidłowe odpowiedzi sędziego zatrzymują uruchomienie zamiast generować domyślny wynik. Sprawdzone laboratoria wykorzystują istniejącą strukturę warsztatu i dodają ukierunkowane objaśnienia oraz zastrzeżenia, ale pełna lista kontrolna dla materiałów dla początkujących — w tym stopniowo wprowadzane przykłady kodu i wprowadzenia do sekcji — nie jest konsekwentnie spełniona. Przed deklarowaniem pełnej zgodności ze stylem potrzebny jest dodatkowy przegląd dydaktyczny.

## Stan zgłoszeń i pull requestów

Zapytanie tylko do odczytu z 2026-12-13 zwróciło trzy otwarte zgłoszenia, żadnych otwartych pull requestów i żadnych zgłoszeń zamkniętych w ciągu poprzednich 90 dni. Żadne z trzech otwartych zgłoszeń nie miało etykiet ani przypisanych osób; #zgłoszenie 7 nie miało aktywności od ponad 60 dni. Poniższe zalecenia nie są działaniami w GitHub.

| Zgłoszenie | Część / język | Kategoria | Waga | Stan | Duplikat / w repozytorium nadrzędnym | Zalecane działanie |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | SDK Python | SDK/Zmiana API | Wysoka | Potwierdzono w `origin/main`: zgłoszona zależność i importy w wersji 0.x nadal występują. Gałąź z odświeżeniem przenosi przykłady na nowszą wersję. | — | Przed podjęciem decyzji o zamknięciu przejrzyj migrację. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Instalacja / Windows ARM64 | Sprzęt / instalator | Wysoka | Pierwotnego błędu instalacji nie udało się odtworzyć na ARM64. Zgłoszony zasób wydania zwrócił HTTP 200 na żądanie HEAD. | Powiązane ze zgłoszeniem #30; zgodność przyczyny niepotwierdzona. | Przed podjęciem decyzji poproś o aktualny wynik instalacji na ARM64. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Instalacja / Windows x64 | Instalator | Wysoka | Na pierwotnym zrzucie ekranu widać błąd 404. Zgłoszony zasób wydania zwrócił HTTP 200 na żądanie HEAD; nie podjęto próby ponownej instalacji. | Powiązane ze zgłoszeniem #29; inna architektura. | Przed podjęciem decyzji poproś o aktualny wynik instalacji na x64. |

| PR | Tytuł | Typ | CI | Konflikty | Ryzyko | Zalecane działanie |
|---|---|---|---|---|---|---|
| — | Nie znaleziono otwartych pull requestów | — | — | — | — | Brak działania. |

Nie dodano etykiet ani komentarzy, nie zamknięto ani nie scalono żadnych elementów. Powyższe stany zgłoszeń to migawka, a nie wyczerpujące odtworzenie.

## Ustalenia dotyczące treści i walidacji

| ID | Obszar | Ustalenie | Kategoria | Waga | Decyzja / dowody | Powiązane zgłoszenie |
|---|---|---|---|---|---|---|
| C1 | Część 8 / wszystkie ścieżki | Wynik sędziego mógł powodować awarię Pythona lub po cichu generować domyślny wynik. | Uszkodzony przykład | Średnia | Naprawiono analizowanie danych i dodano ukierunkowane testy w Pythonie i JavaScript. Uruchomienia z modelem domyślnym i jedno powtórzenie zakończyły obie karty ocen we wszystkich trzech ścieżkach; wcześniejsze uruchomienia z małym modelem kończyły się z powodu nieprawidłowego wyniku sędziego. C# wykazało różnice na poziomie przypadków w powtórzeniu; szersza odtwarzalność pozostaje niezweryfikowana. | — |
| C2 | Część 10 | Powiązane repozytorium przepisów Olive zwracało HTTP 404. | Niedziałający odnośnik | Niska | Zastąpiono odnośnik działającą dokumentacją Olive; bieżący przewodnik Microsoft Learn nadal odsyła do niedostępnego repozytorium. Zgłoszenie do repozytorium nadrzędnego jest możliwe, ale nie zostało utworzone. | — |
| C3 | Skrypt walidacji NPU | Skrypt używał zakodowanej na stałe ścieżki lokalnej kopii repozytorium i potwierdzał historyczne wyniki dotyczące urządzenia, wersji i wykonania. | Skrypt | Średnia | Naprawiono ścieżki i raportowanie, dodano kontrolę wstępną kompilacji oraz oznaczono wskaźniki z dziennika jako niejednoznaczne. Rzeczywiste uruchomienie NPU nadal jest zablokowane. | — |
| C4 | C# / projekt główny | Agent Framework 1.29.0 nie był dostępny z skonfigurowanego źródła pakietów. | Dostępność zależności | Wysoka | Wybrano stabilną wersję 1.28.0; rzeczywisty projekt przywrócono i zbudowano, a kopia z modelem z pamięci podręcznej przetestowała wywołania Agent Framework w trybie pełnym i strumieniowym. Późniejsze wydania i uruchomienia z modelem domyślnym pozostają niezweryfikowane. | — |
| C5 | JavaScript / wszystkie przykłady i projekt końcowy | Instalacje SDK z wyłączonymi skryptami nie zawierały kompletnych ładunków natywnego środowiska uruchomieniowego. | Środowisko / Instalacja SDK | Wysoka | Odtworzono pasujące ładunki natywne osobno w katalogu tymczasowym; uruchomienie SDK 2.5.0 i wybrane uruchomienia z modelem z pamięci podręcznej zakończyły się powodzeniem. Instalacja domyślna i pozostałe przykłady pozostają niezweryfikowane. | — |
| C6 | Instalacja / Windows | Zgłoszono błędy 404 instalatora dla ARM64 i x64. | Instalacja środowiska / uruchomieniowego modelu | Wysoka | Oba historyczne adresy URL zasobów zwróciły HTTP 200 na żądanie HEAD; nie powtórzono instalacji pakietu ani wykonania na ARM64. | #29, #30 |
| C7 | Część 12 / JavaScript | Serwer WWW rozwiązywał ścieżkę do współdzielonego interfejsu użytkownika względem `src` zamiast katalogu głównego projektu końcowego, dlatego żądania zasobów statycznych zwracały 404. | Uszkodzona aplikacja | Średnia | Poprawiono względną ścieżkę do interfejsu użytkownika; odizolowany serwer zwrócił pasujące pliki HTML i JavaScript. | — |
| C8 | Część 9 / generator audio | Skrypt zgłaszał pomyślne zakończenie nawet wtedy, gdy brakowało pliku WAV lub był pusty. | Uszkodzony skrypt | Średnia | Dodano zgłaszanie błędu w przypadku braku pliku wyjściowego lub jego pustej zawartości, zatrzymywanie silnika przy błędzie i ukierunkowane testy. | — |
| C9 | Część 9 / JavaScript | Krótka transkrypcja zwracała czytelny tekst, ale nie podawała czasu trwania audio w SDK 1.2.4 i 2.5.0. | SDK / Zachowanie API | Niska | Przed rozważeniem zgłoszenia do repozytorium nadrzędnego porównaj metadane czasu trwania z aktualną specyfikacją SDK. | — |
| C10 | Części 7 i 12 / Python | Powiadomienia o poprawkach były krotkami, a końcowe tablice ewaluacyjne nie miały terminatorów wiersza, co psuło ramkowanie NDJSON; pomijano też zdarzenia zakończenia ostatniej poprawki. | Uszkodzona aplikacja | Średnia | Naprawiono ramkowanie i końcowe zdarzenia stanu; ukierunkowane testy obejmują akceptację, dwie poprawki i symulowaną odpowiedź HTTP. Uruchomienie na żywo strumieniowało prawidłowy NDJSON, ale w ciągu dziesięciu minut nie dotarło do edytora. | — |
| C11 | Części 7 i 12 / wszystkie ścieżki | Nieprawidłowe wyniki edytora były traktowane jako akceptacja, co pozwalało uznać nieprzejrzany artykuł za zatwierdzony. | Uszkodzona aplikacja | Wysoka | Dodano odrzucanie nieprawidłowych lub nierozpoznanych decyzji w Pythonie, JavaScript i obu aplikacjach C# ; zaplecza internetowe zgłaszają błąd. Ukierunkowane testy offline obejmują każdą ścieżkę. | — |
| C12 | Część 9 / JavaScript i C# | Kod dzielący na fragmenty zakładał 44-bajtowy nagłówek WAV, ale we wszystkich sześciu dołączonych nagraniach dane audio zaczynają się pod bajtem 46. | Uszkodzony przykład | Średnia | Dodano analizowanie fragmentów RIFF i zachowywanie ramek PCM; testy między ścieżkami porównują dane fragmentów bajt po bajcie, a kopie walidacyjne z modelem z pamięci podręcznej transkrybowały wszystkie sześć plików. | — |
| C13 | Natywny czat JavaScript | Domyślne `phi-3.5-mini` generowanie nie mogło przydzielić pamięci podręcznej kontekstu w systemie Windows x64. | SDK / zachowanie modelu | Wysoka | Dodano wskazówki dotyczące rozwiązywania problemów; zmniejszenie limitu wyjściowego nie potwierdziło bezpiecznego, zakończonego uruchomienia domyślnego. Przed zgłoszeniem problemu do repozytorium nadrzędnego należy odtworzyć i zbadać przydzielanie kontekstu. | — |
| C14 | C# / dostawcy wykonania | Wybór dostawcy i modelu prowadził do błędów wnioskowania. | SDK / wybór dostawcy | Wysoka | Domyślny czat i uruchomienie aplikacji internetowej początkowo nie działały po niepowodzeniu konfiguracji dostawcy CUDA i wybraniu modelu TensorRT RTX; późniejsze uruchomienie ewaluacyjne powiodło się po skonfigurowaniu dostawcy. Wariant OpenVINO NPU z wywołaniem narzędzia nie działał z powodu niedostępnej eksperymentalnej funkcji środowiska uruchomieniowego. Domyślny CUDA Whisper nie działał podczas wnioskowania z powodu brakującego NVRTC i błędu cuDNN. Pobieranie odizolowanego wariantu CPU nie powiodło się we wszystkich ośmiu regionach docelowych, więc nie dodano mechanizmu awaryjnego. | — |
| C15 | Część 11 / wszystkie ścieżki | Laboratorium polecało uczestnikom porównać odpowiedź z wynikami narzędzi, ale przykłady nie wyświetlały zwróconych wyników. | Wyjście przykładu | Średnia | Dodano wyświetlanie każdego symulowanego wyniku narzędzia przed odpowiedzią końcową we wszystkich trzech ścieżkach. Testy regresji wyjścia w Pythonie i JavaScript przeszły, domyślne uruchomienie Pythona wyświetliło wynik, a C# przeszedł rygorystyczną kompilację; rzeczywiste wyjście C# pozostaje niezweryfikowane. | — |
| C16 | Część 11 / wszystkie ścieżki | Model może zwrócić pusty tekst odpowiedzi po wywołaniu narzędzia, podczas gdy przykłady zgłaszały powodzenie procesu lub nie wyświetlały użytecznej odpowiedzi. | Obsługa błędów w przykładzie | Średnia | Dodano zgłaszanie błędu w przypadku pustej odpowiedzi bezpośredniej lub po użyciu narzędzia. Ukierunkowane testy w Pythonie i JavaScript obejmują obie ścieżki, a testy Qwen3 na żywo sprawdziły błąd po użyciu narzędzia w obu ścieżkach. C# przeszedł rygorystyczną kompilację, ale ścieżka rzeczywistej odpowiedzi pozostaje niezweryfikowana. | — |
| C17 | Część 12 / współdzielony interfejs użytkownika | Po błędzie edytora podczas poprawki# w aplikacji C interfejs wyświetlał błąd, ale wszystkie cztery plakietki agentów nadal pokazywały `done`. | Raportowanie stanu | Średnia | Dodano zdarzenia rozpoczęcia pracy badacza przy poprawkach we wszystkich ścieżkach oraz zdarzenia rozpoczęcia pracy edytora w przepływach poprawek C# i JavaScript. Deterministyczny strumień JavaScript z sekwencją poprawka–błąd w Edge wyświetlił błąd i pozostawił plakietkę edytora w stanie `running`, a nie `error`. Obsługa stanu błędu we współdzielonym interfejsie użytkownika i pomyślny test regresji w przeglądarce nadal pozostają do wykonania. | — |
| C18 | Część 9 / długie audio | Domyślne transkrypcje w Pythonie i JavaScript pomijały znaczne fragmenty, mimo że sięgały ostatniego zdania. | Model / Zachowanie SDK | Wysoka | Porównanie CPU sześciu plików w trzech ścieżkach wykazało, że fragmenty 15-sekundowe poprawiły wynik jednego długiego pliku, ale znacznie pogorszyły wyniki dwóch pozostałych. Zachowano fragmenty 30-sekundowe i dodano wskazówki dla uczestników; przyczyna problemu, niezawodna strategia dzielenia na fragmenty i szersza zgodność pozostają niezweryfikowane. | — |

Historyczne znane problemy 1–3 i 5 odsyłają do zgłoszeń w repozytoriach nadrzędnych zamkniętych jako ukończone; ich zamknięcie nie dowodzi, że bieżące SDK zostało zweryfikowane na sprzęcie Snapdragon. Bieżący pakiet SDK 2.5.0 zawiera `net8.0`, `net9.0` oraz `netstandard2.0` zestawy. Problem JavaScript Whisper pozostaje niezweryfikowany i nie ma potwierdzonego, odpowiadającego mu odnośnika do zgłoszenia.

## Przegląd bezpieczeństwa

Przeprowadzono ukierunkowany, prywatny przegląd odświeżenia i odpowiednich granic repozytorium. Nie wykazał on możliwego do wykorzystania problemu dotyczącego konkretnego odświeżenia. Skan wyrażeń regularnych poprawek commitów w gałęzi nie znalazł dopasowań do sprawdzanych wzorców kluczy prywatnych, tokenów i parametrów połączeń; nie objął zawartości binarnej ani nierozpoznanych formatów sekretów. Wcześniejsza kontrola historii objęła 1654 obiekty tekstowe, ale pominęła 611 obiektów binarnych i dwa obiekty większe niż 2 MiB. Żadna z tych kontroli nie zastępuje dedykowanego skanowania sekretów w całej historii.

Zapytania do GitHub Advisory Database obejmowały 359 różnych wersji z lokalnego środowiska walidacji Python oraz buforowanych grafów zależności npm i NuGet. Wyniki zachowano prywatnie do przeglądu przez opiekunów repozytorium. Są to migawki rozwiązanych wersji, a nie audyt każdej wersji dozwolonej przez manifesty ani wszystkich zależności specyficznych dla platform. Nie udało się ustalić ustawień bezpieczeństwa repozytorium.

## Materiały źródłowe

- [Dokumentacja referencyjna Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Przewodnik migracji Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Wskazówki dotyczące natywnego dźwięku w Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Przewodnik kompilacji modeli niestandardowych w Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Kreator modeli ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Zalecane kolejne kroki

1. Zweryfikuj domyślne modele głównego projektu C# i rozważ nowsze wydania Agent Framework po zapoznaniu się z ich informacjami o wydaniu.
2. Uruchom każdy przykład z modelem domyślnym i wszystkie backendy Zava w systemach Windows i macOS, w tym testy strumieniowania, rewizji, ewaluacji, transkrypcji oraz jakości wyników wywołań narzędzi. Zapisz wariant modelu i używany sprzęt.
3. Zweryfikuj kompleksowo ścieżkę konwersji i rejestracji Qwen3 albo zastąp ją sprawdzoną, aktualną procedurą.
4. Ponownie sprawdź historyczne znane problemy na odpowiednim sprzęcie. Zakończ osobne działania dotyczące problemu, pull requestu i prywatnych kwestii bezpieczeństwa, zanim zadeklarujesz walidację całego repozytorium.
5. Dodaj niezależny od modelu proces pull requestów w systemach Windows i macOS, który przywraca zależności, kompiluje i sprawdza lintem kod Pythona, uruchamia ukierunkowane testy Pythona i JavaScriptu, sprawdza składnię JavaScriptu oraz buduje wszystkie trzy projekty C# projects. Dodaj test dymny C# smoke test.

## Lista działań dla opiekuna repozytorium

- **Pull requesty:** Wcześniejszy zrzut nie wykazał żadnych otwartych pull requestów. Odświeżenie jest teraz otwarte jako #31; przed scaleniem sprawdź wymienione w nim braki walidacji.
- **Problemy:** Poproś autorów zgłoszeń #29 i #30 o ponowienie odpowiednich instalacji. Przejrzyj #7, zanim zdecydujesz, czy je zamknąć. Nie proponuje się zamknięcia ani scalenia bez potwierdzenia opiekuna repozytorium.
- **Projekt nadrzędny:** Przewodnik Microsoft Learn dotyczący modeli niestandardowych zawiera link do niedostępnego repozytorium z przepisami Olive. Zgłoś ten problem z linkiem w dokumentacji do projektu nadrzędnego po potwierdzeniu właściwego kanału; nie zgłoszono problemu w projekcie nadrzędnym.
- **Kondycja społeczności i bezpieczeństwo:** Rozważ standardowe wytyczne Microsoft dotyczące `SECURITY.md` oraz/wsparcia współtworzenia. Nie ustalono konfiguracji zabezpieczeń repozytorium. Opiekun repozytorium powinien sprawdzić i w razie potrzeby włączyć alerty Dependabot i aktualizacje zabezpieczeń, skanowanie sekretów z ochroną przed ich wysłaniem oraz CodeQL.
- **Sekrety:** Nie było dostępnego dedykowanego skanowania pełnej historii, dlatego nie można wyciągnąć wniosków dotyczących rotacji sekretów.
- **Środowiska uruchomieniowe i modele:** Ukończ testy z modelami domyślnymi, zwłaszcza przypadki natywnej alokacji w JavaScript i wyboru dostawcy C# ; testy na macOS i NPU pozostają niezweryfikowane. Nowsze wersje Agent Framework oceń osobno.

### Projekty zgłoszeń do upstreamu

Poniższe propozycje zgłoszeń do upstreamu są wyłącznie wersjami roboczymi. Przed ich wysłaniem potwierdź właściwe repozytorium i odtwórz zachowanie.

**Alokacja kontekstu w natywnym JavaScripcie**

> **Tytuł:** Natywny czat Phi-3.5 domyślnie próbuje przydzielić dużą pamięć podręczną kontekstu
>
> W systemie Windows x64 Foundry Local JavaScript SDK 2.5.0 załadował `Phi-3.5-mini-instruct-generic-cpu:2`, ale `ChatSession.processStreamingRequest()` nie udało się przydzielić pamięci podręcznej klucz-wartość dla kontekstu o długości 131 072 tokenów. Ustawienie limitu wyjściowego nie pozwoliło potwierdzić ukończenia przebiegu. Prosimy o wyjaśnienie, jak ograniczyć natywną alokację kontekstu i czy deklarowana przez model długość kontekstu jest prawidłowa.

**Wybór modelu uwzględniający dostawcę# w C#**

> **Tytuł:** Wybrano wariant TensorRT RTX po nieudanej konfiguracji dostawcy CUDA
>
> W systemie Windows x64 z Foundry Local C# SDK 2.5.0 pobieranie dostawcy CUDA nie powiodło się, podczas gdy zarejestrowano pozostałych dostawców. Domyślne `phi-3.5-mini` wyszukiwanie wybrało wariant TensorRT RTX, którego załadowanie nie powiodło się, ponieważ brakowało `onnxruntime-genai-cuda.dll` . Prosimy o wyjaśnienie, jak aplikacje powinny wybierać użyteczny wariant po częściowej konfiguracji dostawców.

**Link w dokumentacji modeli niestandardowych**

> **Tytuł:** Przewodnik kompilacji modeli niestandardowych zawiera link do niedostępnych przepisów Olive
>
> Przewodnik kompilacji modeli niestandardowych Foundry Local zawiera link do repozytorium z przepisami Olive, które podczas sprawdzania zwróciło błąd HTTP 404. Prosimy o potwierdzenie aktualnej lokalizacji przepisów i poprawienie linku. Warsztaty zawierają link do dokumentacji Olive jako tymczasowe rozwiązanie.

**Metadane czasu trwania dźwięku w JavaScripcie**

> **Tytuł:** Wyjaśnienie metadanych czasu trwania zwracanych przez natywną transkrypcję dźwięku
>
> W systemie Windows x64, w teście ograniczonym do pamięci podręcznej z Foundry Local JavaScript SDK 2.5.0 i `whisper-tiny`, krótki plik WAV zwrócił tekst transkrypcji bez zaobserwowanego czasu trwania dźwięku. Prosimy o potwierdzenie, czy oczekiwane są metadane czasu trwania, a jeśli tak, o udokumentowanie sposobu ich uzyskania. Przed wysłaniem zgłoszenia odtwórz problem w aktualnym SDK.

**Pominięcia w długich nagraniach w Whisper**

> **Tytuł:** Whisper medium może pominąć większość 30-sekundowego żądania audio
>
> W systemie Windows x64, przy użyciu Python SDK 2.5.0 i `openai-whisper-medium-generic-cpu:4`, przedział od 30 do 60 sekund z warsztatowego pliku `zava-full-project-walkthrough.wav` zwrócił jedynie `the` przy włączonej opcji języka angielskiego. Dwa osobne żądania po 15 sekund dla tego samego przedziału zwróciły znacznie więcej wypowiedzi. Niezmodyfikowane przykłady w Pythonie i JavaScripcie również pomijały fragmenty w pełnych wynikach. Prosimy o zbadanie oczekiwanej długości żądania oraz tego, czy zachowanie to zależy od wariantu modelu lub środowiska uruchomieniowego. To wersja robocza; nie zgłoszono problemu w projekcie nadrzędnym.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->