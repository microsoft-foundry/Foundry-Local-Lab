![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Część 5: Tworzenie agentów AI za pomocą Agent Framework

> **Cel:** Utwórz agenta z instrukcjami i określoną rolą, korzystającego z lokalnego modelu Foundry Local.

## Czym jest agent AI?

W części 3 wysłano prompt do modelu. Agent dodaje do tego modelu instrukcje i sposób wykonywania zadań: możesz na przykład poprosić go, aby działał jako pomocny recenzent kodu. Niektóre agenty potrafią też korzystać z narzędzi lub zachowywać historię rozmowy, ale te możliwości wymagają konfiguracji — samo określenie „agent” ich nie gwarantuje.

W tym laboratorium uruchomisz agenta, zmienisz jego rolę i sprawdzisz, jak przenosić kontekst między kolejnymi turami. Odpowiedź nadal generuje model, więc weryfikuj ważne wyniki.

![Wzorzec ChatAgent](../../../translated_images/pl/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) udostępnia abstrakcje agentów dla różnych dostawców modeli. W Pythonie używana jest integracja z Foundry Local. C# opiera się na ogólnym kliencie czatu zgodnym z OpenAI, wskazującym lokalną usługę; przewodnik po [integracji Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) z frameworkiem obecnie nie wymienia natywnego dostawcy .NET. Przykład w JavaScript implementuje natomiast niewielką **napisaną ręcznie** `ChatAgent` nakładkę na klienta OpenAI; nie jest to integracja z Agent Framework.

| Pojęcie | W tym warsztacie |
|---------|------------------|
| Klient | Łączy agenta z lokalnym modelem. |
| Instrukcje | Określają rolę i pożądane zachowanie. |
| Uruchomienie | Wysyła zadanie i otrzymuje odpowiedź. |
| Sesja lub historia | Przenosi wcześniejsze tury, gdy zostanie jawnie użyta ponownie. |

---

## Ćwiczenia

### Ćwiczenie 1 — Zrozumienie wzorca agenta

Agent łączy klienta modelu z instrukcjami i wywołaniem. Instrukcje różnią się od wiadomości użytkownika: opisują stałą rolę agenta, a wiadomość użytkownika przekazuje mu zadanie do wykonania w danym uruchomieniu.

Rozważ recenzenta kodu. Jego instrukcje mogą zalecać konstruktywną informację zwrotną, a wiadomość użytkownika zawiera kod do sprawdzenia. Jak mogłaby się zmienić odpowiedź, gdyby instrukcje zamiast tego prosiły o krótkie podsumowanie?

### Ćwiczenie 2 — Uruchomienie przykładu z pojedynczym agentem

Przykłady używają różnych aliasów: Python używa `phi-4-mini`; JavaScript i C# używają `phi-3.5-mini`. Jeśli alias jest niedostępny, wybierz zgodny model czatu z `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Użyj Pythona 3.11–3.14. W katalogu głównym repozytorium skonfiguruj środowisko warsztatowe:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

W systemie macOS lub Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Przeczytaj [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Importuje on `Agent` z `agent_framework` oraz `FoundryLocalClient` z `agent_framework.foundry`, tworzy `FoundryLocalClient(model=alias)`i przekazuje go do `Agent(client=client, ...)`. Wypisuje `result.text`, a następnie używa `agent.run(..., stream=True)` do strumieniowania odpowiedzi. Klient przygotowuje model i lokalną usługę HTTP; przykład zamyka klienta i menedżera podczas wyłączania. Zobacz [oficjalny przewodnik po integracji z Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Użyj Node.js w wersji 22 lub nowszej. Przeczytaj [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` zwraca menedżera, który uruchamia usługę internetową. Przykład ładuje model i tworzy klienta OpenAI, używając wykrytego adresu URL oraz `/v1`. Jego własne `ChatAgent` wysyła instrukcje, zapisaną historię i wiadomość użytkownika; zapisuje każdą turę w tablicy przechowywanej w pamięci.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Przeczytaj [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Przykład przygotowuje dostawców wykonawczych i model, uruchamia lokalną usługę oraz tworzy klienta OpenAI `ChatClient` wskazującego wykryty adres URL. `AsAIAgent()` opakowuje tego klienta jako agenta Agent Framework `AIAgent`. `RunAsync()` zwraca odpowiedź; `RunStreamingAsync()` zwraca aktualizacje. Projekt jest przeznaczony dla .NET 10 i odwołuje się do `Microsoft.Agents.AI.OpenAI` 1.28.0. W przypadku nowszych wydań sprawdź [informacje o wydaniach Agent Framework](https://github.com/microsoft/agent-framework/releases) oraz [oficjalną integrację z OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Oczekiwany rezultat:** Python i C# wypisują kompletny żart i odpowiedź przesyłaną strumieniowo. Przykład w JavaScript wypisuje jedną kompletną odpowiedź. Sformułowania różnią się zależnie od modelu i uruchomienia.

> **Rozwiązywanie problemów:** Jeśli model nie zostanie znaleziony lub nie da się go załadować, sprawdź dostępne aliasy i sprzęt opisane w częściach 1–2. Sprawdź wersje zależności w manifeście wybranego projektu zamiast łączyć przykłady ze starszych pakietów SDK.

### Ćwiczenie 3 — Zmiana persony

Instrukcje pomagają kształtować odpowiedź agenta. Wypróbuj jedną z poniższych ról, zastępując `instructions` tekst w wybranym przykładzie:

| Persona | Przykładowe instrukcje |
|---------|----------------------|
| Recenzent kodu | „Przekazuj konstruktywną opinię na temat czytelności i poprawności”. |
| Przewodnik turystyczny | „Proponuj atrakcje osobie odwiedzającej dane miejsce i krótko uzasadniaj każdą propozycję”. |
| Tutor sokratejski | „Prowadź uczącego się za pomocą pytań, zamiast od razu podawać odpowiedź”. |
| Autor tekstów technicznych | „Wyjaśniaj jasno zagadnienia techniczne i podawaj krótki przykład”. |

1. Zmień prompt użytkownika tak, aby pasował do roli.
2. Uruchom przykład ponownie i porównaj odpowiedź z pierwotną.
3. Sprecyzuj instrukcje i spróbuj jeszcze raz.

**Oczekiwany rezultat:** Odpowiedź powinna odzwierciedlać nową rolę, ale instrukcja nie gwarantuje poprawnego ani zgodnego z poleceniem wyniku.

### Ćwiczenie 4 — Przenoszenie kontekstu między turami

Instrukcje agenta same z siebie nie sprawiają, że niezależne wywołania współdzielą rozmowę. Obiekt **sesji** przechowuje kontekst rozmowy; użyj go ponownie w obu wywołaniach. Przykłady z pojedynczym agentem w Pythonie i C# nie przekazują współdzielonej sesji, dlatego nie należy przedstawiać ich dwóch wywołań jako demonstracji pamięci. W tym ćwiczeniu zmień instrukcje agenta na „Jesteś pomocnym asystentem”, zanim zastąpisz wywołania.

W przykładzie w Pythonie po utworzeniu `agent`zastąp bloki demonstracyjne, zarówno niestreamingowy, jak i strumieniowy, wewnątrz `try` następującym kodem:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

W przykładzie w C# po utworzeniu `joker`zastąp kod od `var prompt` aż do wyjścia strumieniowego następującym kodem:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

To dodatki w istniejących metodach przykładowych, a nie samodzielne pliki. Przykład pojedynczego agenta w JavaScript już zachowuje `this.history`. Zastąp istniejące wywołanie `agent.run()` i instrukcję wypisywania, przed sprzątaniem, następującym kodem:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Oba wywołania używają tej samej instancji agenta. Jego historia istnieje tylko w pamięci i znika po zakończeniu procesu.

**Oczekiwany rezultat:** Druga odpowiedź może wykorzystać imię podane w pierwszej turze. Jeśli tak się nie stanie, sprawdź wiadomości lub sesję i spróbuj ponownie; generowane odpowiedzi nie są deterministyczne. Zobacz [rozmowy i pamięć w Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Ćwiczenie 5 — Żądanie ustrukturyzowanego wyjścia

Poproś agenta o zwrócenie obiektu JSON z polami `sentiment` i `summary` dla krótkiego zdania. Poniższe ćwiczenie w Pythonie bazuje na istniejącym przykładzie z pojedynczym agentem: dodaj `import json` w pobliżu importów, zmień instrukcje agenta na `Return only JSON with string fields sentiment and summary.`i zastąp wywołania demonstracyjne wewnątrz `try` następującym kodem:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

W JavaScript lub C#wprowadź tę samą zmianę w instrukcjach i użyj zwróconego przez przykład tekstu z `JSON.parse` lub `System.Text.Json.JsonDocument.Parse`odpowiednio. Obsłuż błędy parsowania i przed użyciem sprawdź, czy oba pola istnieją i zawierają ciągi znaków. Uruchom przykład kilka razy i w razie niepowodzenia walidacji porównaj surowe odpowiedzi.

**Oczekiwany rezultat:** Możesz otrzymać przydatny obiekt JSON, ale same instrukcje nie wymuszają schematu ani nie gwarantują poprawnej odpowiedzi. Nigdy nie traktuj deklarowanej przez model pewności jako skalibrowanego prawdopodobieństwa. Informacje o obsługiwanych opcjach ustrukturyzowanego wyjścia znajdziesz w [przewodniku po ustrukturyzowanym wyjściu w Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Najważniejsze wnioski

| Pojęcie | Czego się nauczono |
|---------|-----------------|
| Rola | Instrukcje ukierunkowują zachowanie, ale go nie gwarantują. |
| Framework i własny kod | Python i C# korzystają z Agent Framework; JavaScript implementuje własną nakładkę. |
| Rozmowa | Aby przenosić kontekst, użyj ponownie sesji lub jawnie zachowuj historię. |
| Ustrukturyzowane wyjście | Parsuj i waliduj wyjście modelu, nawet gdy prosisz o JSON. |
| Wykonanie lokalne | Foundry Local uruchamia model na urządzeniu; początkowe pobranie wymaga połączenia z siecią. |

## Następne kroki

Przejdź do [Części 6: Przepływy pracy z wieloma agentami](part6-multi-agent-workflows.md) , aby połączyć wyspecjalizowane agenty w potok.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->