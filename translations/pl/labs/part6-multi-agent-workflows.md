![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Część 6: Przepływy pracy z wieloma agentami

> **Cel:** Połącz wyspecjalizowanych agentów w lokalny, sekwencyjny przepływ pracy i poznaj sposób przekazywania między nimi informacji.

## Po co wielu agentów?

W części 5 przypisano jednemu agentowi rolę. Przepływ pracy z wieloma agentami dzieli większe zadanie na mniejsze role: na przykład jeden agent przygotowuje notatki, drugi pisze wersję roboczą, a trzeci ją sprawdza.

Taki podział ułatwia analizę każdego etapu, ale nie sprawia, że wyniki są automatycznie poprawne. Każdy agent może powtórzyć lub wprowadzić błędy, dlatego ważne twierdzenia weryfikuj w wiarygodnych źródłach.

![Przepływ pracy z wieloma agentami](../../../translated_images/pl/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Wzorzec | Opis |
|---------|-------------|
| Sekwencyjny | Wynik jednego etapu staje się danymi wejściowymi dla następnego. |
| Pętla sprzężenia zwrotnego | Informacje zwrotne od ewaluatora uruchamiają poprawki, z uwzględnieniem warunku zakończenia. |
| Współdzielony model | Agenci korzystają z tego samego lokalnego modelu lub punktu końcowego, ale otrzymują różne instrukcje. Nie oznacza to automatycznego współdzielenia historii konwersacji. |
| Ustrukturyzowane przekazanie | Zweryfikowana struktura, taka jak obiekt JSON, może ułatwić przetwarzanie wyników. |

---

## Ćwiczenia

### Ćwiczenie 1 — Uruchom potok z wieloma agentami

Przykłady wykorzystują sekwencję Badacz → Autor → Redaktor. Wybierz język i uruchom cały przykład z katalogu głównego repozytorium. Pobieranie modelu i dostawcy wykonania może potrwać przy pierwszym uruchomieniu.

<details>
<summary><strong>🐍 Python</strong></summary>

W przypadku Pythona 3.11–3.14 skonfiguruj środowisko warsztatowe:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

W systemie macOS lub Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Przeczytaj [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Tworzy trzy obiekty Agent Framework `Agent` korzystające z jednego `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Przeczytaj [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Wykorzystuje trzy instancje ręcznie napisanego w przykładzie `ChatAgent`, a nie Microsoft Agent Framework. Instancje współdzielą klienta OpenAI skonfigurowanego do korzystania z lokalnej usługi; ta otoczka obsługująca wielu agentów nie zachowuje historii konwersacji.

Użyj Node.js w wersji 22 lub nowszej, zgodnie ze specyfikacją warsztatu `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Przeczytaj [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Wykorzystuje `AsAIAgent()` do utworzenia trzech agentów Agent Framework z jednego lokalnego klienta czatu OpenAI. Projekt wymaga platformy .NET 10.

</details>

**Oczekiwany rezultat:** Program wyświetla notatki z badań, wersję roboczą i werdykt redakcyjny. Przykład w Pythonie używa `phi-4-mini`; przykłady w JavaScript i C# używają `phi-3.5-mini`. Wyniki i dostępność modeli mogą się różnić. W razie potrzeby wybierz inny dostępny alias czatu.

### Ćwiczenie 2 — Prześledź przekazywanie danych

Znajdź w swoim przykładzie te trzy wywołania i prześledź przepływ danych:

1. Agent **Badacz** otrzymuje temat i przygotowuje notatki.
2. Agent **Autor** otrzymuje te notatki i tworzy wersję roboczą artykułu.
3. Agent **Redaktor** otrzymuje zarówno notatki, jak i wersję roboczą, po czym wydaje werdykt.

W Pythonie i JavaScript przekazywanie danych wykorzystuje `.text`poprzedniego wyniku; w C# wstawia zwrócone obiekty odpowiedzi do kolejnego promptu. Kod jawnie wywołuje każdego agenta po kolei. Chociaż Python i C# korzystają z Agent Framework **agentów**, żaden z tych trzech przykładów nie tworzy przepływu pracy w Agent Framework: sekwencję realizuje ręcznie napisany kod aplikacji.

**Oczekiwany rezultat:** Potrafisz dokładnie wskazać, jaki tekst otrzymuje każdy agent. W tych przykładach Badacz nie ma narzędzia do wyszukiwania w sieci: jego „badania” są generowane na podstawie istniejącej wiedzy modelu, a nie weryfikowanych dowodów. Redaktor może porównać wersję roboczą z notatkami, ale nie może niezależnie ustalić, czy notatki są prawdziwe.

> **Wskazówka:** Werdykt `ACCEPT` lub `REVISE` to w tym przypadku jedynie wygenerowany tekst. Przykłady go wyświetlają, ale nie analizują, nie ponawiają próby ani nie egzekwują zasad publikacji.

### Ćwiczenie 3 — Dodaj czwartego agenta

Rozszerz kopię wybranego przykładu, dodając po wywołaniu redaktora agenta tworzącego nagłówki. Poleć mu zaproponować trzy różne nagłówki i przekaż mu wersję roboczą. Zastosuj ten sam wzorzec tworzenia co w przypadku istniejących agentów: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, lub C# `chatClient.AsAIAgent(...)`.

Wstaw odpowiedni przykład po wyświetleniu werdyktu redaktora, ale przed sprzątaniem. Te fragmenty używają zmiennych utworzonych już w przykładach; nie są samodzielnymi programami.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Umieść fragment wewnątrz istniejącego bloku `try` , aby klient nadal pozostawał otwarty.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Oczekiwany rezultat:** Nowy etap wyświetla propozycje nagłówków na podstawie wersji roboczej. W istniejącej sekwencji jest uruchamiany niezależnie od werdyktu redaktora. Jeśli ma się uruchamiać tylko po akceptacji, zaimplementuj i zweryfikuj tę decyzję jawnie, zamiast zakładać, że werdykt tekstowy jest wiarygodny.

Zamiast tego możesz dodać „weryfikatora faktów”, który porównuje twierdzenia z dostarczonymi notatkami. Opisuj go jako **narzędzie do sprawdzania spójności** chyba że ma dostęp do niezależnych, wiarygodnych źródeł.

### Ćwiczenie 4 — Zaprojektuj przepływ pracy

Wybierz dziedzinę i opisz dane wejściowe oraz wyjściowe każdej roli, zanim napiszesz kod:

| Dziedzina | Przykładowa sekwencja |
|--------|------------------|
| Przegląd kodu | Analityk → Recenzent → Osoba podsumowująca |
| Obsługa klienta | Klasyfikator → Osoba odpowiadająca → Kontroler jakości |
| Edukacja | Autor quizu → Osoba odpowiadająca → Oceniający |
| Analiza danych | Interpretator → Analityk → Osoba sporządzająca raport |

1. Zdefiniuj trzy role i ich instrukcje.
2. Określ, jakie informacje są przekazywane do każdego etapu i co się dzieje, gdy brakuje odpowiedzi.
3. Zaimplementuj wersję sekwencyjną, korzystając z przykładu dla wybranego języka.
4. Opcjonalnie dodaj pętlę poprawek z maksymalną liczbą prób i jasno określonym wynikiem po osiągnięciu limitu.

**Oczekiwany rezultat:** Potrafisz wyjaśnić kolejność wywołań, kontekst otrzymywany przez każdą rolę oraz moment zakończenia przepływu pracy. Dodanie pętli sprzężenia zwrotnego jest rozszerzeniem, a nie funkcją obecną już w przykładzie.

---

## Wzorce orkiestracji

### Potok sekwencyjny

![Potok sekwencyjny](../../../translated_images/pl/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

W potoku sekwencyjnym każdy etap uruchamia się po poprzednim. Taki potok łatwo debugować, ponieważ można sprawdzić każde przekazanie danych.

### Pętla sprzężenia zwrotnego

![Pętla sprzężenia zwrotnego](../../../translated_images/pl/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Recenzent może zażądać kolejnej próby. Zaimplementuj jawną decyzję, limit prób i obsługę błędów; sam werdykt modelu nie jest niezawodnym mechanizmem sterującym.

### Współdzielony kontekst

![Współdzielony kontekst](../../../translated_images/pl/part6-shared-context.63704188ab4995e4.webp)

Współdzielony klient lub model ogranicza ilość konfiguracji, ale sam w sobie nie współdzieli historii konwersacji. Przykłady jawnie przekazują notatki i wersję roboczą w promptach. W przypadku większych potoków [sekwencyjna orkiestracja Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) udostępnia narzędzia do tworzenia przepływów pracy; przekazywanie konwersacji działa w niej inaczej niż w tych ręcznie napisanych promptach, dlatego zapoznaj się z przewodnikiem i nie zakładaj identycznego zachowania.

---

## Najważniejsze wnioski

| Pojęcie | Czego się nauczysz |
|---------|-----------------|
| Specjalizacja | Instrukcje przypisują każdemu agentowi odrębną rolę. |
| Przekazywanie danych | Kod aplikacji przekazuje wybrane wyniki do kolejnych etapów. |
| Orkiestracja | Przykłady wywołują agentów sekwencyjnie; nie korzystają z narzędzia do tworzenia przepływów pracy w ramach frameworka. |
| Weryfikacja | Wygenerowane wyniki badań i werdykty redakcyjne wymagają niezależnej weryfikacji. |
| Informacje zwrotne | Ponowne próby i warunki zakończenia trzeba zaimplementować jawnie. |

## Materiały

- [Integracja Foundry Local z Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integracja OpenAI z Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Orkiestracja sekwencyjna](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Następne kroki

Przejdź do [Część 7: Kreatywny autor Zava](part7-zava-creative-writer.md) , aby poznać większą aplikację z wieloma agentami.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->