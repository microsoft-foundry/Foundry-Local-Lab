![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Część 4: Tworzenie aplikacji RAG z Foundry Local

## Omówienie

Duże modele językowe są potężne, ale znają tylko informacje zawarte w danych treningowych. **Generowanie wspomagane wyszukiwaniem (RAG)** rozwiązuje ten problem, dostarczając modelowi odpowiedni kontekst w chwili zadania pytania — pobrany z własnych dokumentów, baz danych lub baz wiedzy.

W tym ćwiczeniu laboratoryjnym utworzysz kompletny potok RAG działający **w całości na Twoim urządzeniu** z użyciem Foundry Local. Bez usług chmurowych, baz danych wektorowych i interfejsu API do osadzania — tylko lokalne wyszukiwanie i model lokalny.

## Cele nauki

Po ukończeniu tego ćwiczenia będziesz umieć:

- Wyjaśnić, czym jest RAG i dlaczego ma znaczenie w zastosowaniach AI
- Utworzyć lokalną bazę wiedzy z dokumentów tekstowych
- Zaimplementować prostą funkcję wyszukiwania odpowiedniego kontekstu
- Skomponować prompt systemowy, który ugruntowuje odpowiedź modelu w pobranych faktach
- Uruchomić na urządzeniu pełny potok Pobierz → Rozszerz → Wygeneruj
- Zrozumieć kompromisy między prostym wyszukiwaniem słów kluczowych a wyszukiwaniem wektorowym

---

## Wymagania wstępne

- Ukończ [Część 3: Korzystanie z pakietu Foundry Local SDK z OpenAI](part3-sdk-and-apis.md)
- Zainstalowano interfejs wiersza polecenia Foundry Local i `phi-3.5-mini` pobrano model

---

## Pojęcie: czym jest RAG?

Bez RAG model LLM może odpowiadać tylko na podstawie danych treningowych — które mogą być nieaktualne, niekompletne lub nie zawierać prywatnych informacji:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

W przypadku RAG najpierw **pobierasz** odpowiednie dokumenty, a następnie **rozszerzasz** prompt o ten kontekst przed **wygenerowaniem** odpowiedzi:

![Potok RAG](../../../translated_images/pl/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Najważniejsza myśl: **model nie musi „znać” odpowiedzi; wystarczy, że przeczyta odpowiednie dokumenty.**

---

## Ćwiczenia laboratoryjne

### Ćwiczenie 1: Poznaj bazę wiedzy

Otwórz przykład RAG w wybranym języku i zapoznaj się z bazą wiedzy:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Baza wiedzy to prosta lista słowników zawierających pola `title` oraz `content` :

```python
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription..."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model..."
        ),
    },
    # ... more entries
]
```

Każdy wpis reprezentuje fragment wiedzy — zwięzłą informację dotyczącą jednego tematu.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Baza wiedzy ma taką samą strukturę jak tablica obiektów:

```javascript
const KNOWLEDGE_BASE = [
  {
    title: "Foundry Local Overview",
    content:
      "Foundry Local brings the power of Azure AI Foundry to your local " +
      "device without requiring an Azure subscription...",
  },
  {
    title: "Supported Hardware",
    content:
      "Foundry Local automatically selects the best model variant for " +
      "your hardware...",
  },
  // ... more entries
];
```

</details>

<details>
<summary><b>💜 C#: <code>csharp/RagPipeline.cs</code></b></summary>

Baza wiedzy wykorzystuje listę nazwanych krotek:

```csharp
private static readonly List<(string Title, string Content)> KnowledgeBase =
[
    ("Foundry Local Overview",
     "Foundry Local brings the power of Azure AI Foundry to your local " +
     "device without requiring an Azure subscription..."),

    ("Supported Hardware",
     "Foundry Local automatically selects the best model variant for " +
     "your hardware..."),

    // ... more entries
];
```

</details>

> **W rzeczywistej aplikacji**, baza wiedzy pochodziłaby z plików na dysku, bazy danych, indeksu wyszukiwania lub interfejsu API. W tym ćwiczeniu używamy listy przechowywanej w pamięci, aby uprościć przykład.

---

### Ćwiczenie 2: Poznaj funkcję wyszukiwania

Etap wyszukiwania znajduje fragmenty najbardziej odpowiednie dla pytania użytkownika. W tym przykładzie użyto **nakładania się słów kluczowych** — zliczania, ile słów z zapytania pojawia się również w poszczególnych fragmentach:

<details>
<summary><b>🐍 Python</b></summary>

```python
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to the query."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]
```

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```javascript
function retrieve(query, topK = 2) {
  const queryWords = new Set(query.toLowerCase().split(/\s+/));
  const scored = KNOWLEDGE_BASE.map((chunk) => {
    const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
    let overlap = 0;
    for (const w of queryWords) {
      if (chunkWords.has(w)) overlap++;
    }
    return { overlap, chunk };
  });
  scored.sort((a, b) => b.overlap - a.overlap);
  return scored.slice(0, topK).map((s) => s.chunk);
}
```

</details>

<details>
<summary><b>💜 C#</b></summary>

```csharp
private static List<(string Title, string Content)> Retrieve(string query, int topK = 2)
{
    var queryWords = new HashSet<string>(
        query.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));

    return KnowledgeBase
        .Select(chunk =>
        {
            var chunkWords = new HashSet<string>(
                chunk.Content.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));
            var overlap = queryWords.Intersect(chunkWords).Count();
            return (Overlap: overlap, Chunk: chunk);
        })
        .OrderByDescending(x => x.Overlap)
        .Take(topK)
        .Select(x => x.Chunk)
        .ToList();
}
```

</details>

**Jak to działa:**
1. Podziel zapytanie na pojedyncze słowa
2. Dla każdego fragmentu wiedzy policz, ile słów z zapytania się w nim pojawia
3. Posortuj według wyniku nakładania się słów (od najwyższego)
4. Zwróć k najbardziej odpowiednich fragmentów

> **Kompromis:** Nakładanie się słów kluczowych jest proste, ale ma ograniczenia; nie rozpoznaje synonimów ani znaczenia. W produkcyjnych systemach RAG zazwyczaj używa się **wektorów osadzeń** oraz **wektorowej bazy danych** do wyszukiwania semantycznego. Nakładanie się słów kluczowych to jednak świetny punkt wyjścia, który nie wymaga dodatkowych zależności.

---

### Ćwiczenie 3: Poznaj rozszerzony prompt

Pobrany kontekst jest wstawiany do **promptu systemowego** przed wysłaniem go do modelu:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Najważniejsze decyzje projektowe:
- **"WYŁĄCZNIE informacje podane"** — zapobiega to zmyślaniu przez model faktów, których nie ma w kontekście
- **"Jeśli kontekst nie zawiera wystarczających informacji, powiedz o tym"** — zachęca to do udzielania szczerych odpowiedzi „Nie wiem”
- Kontekst jest umieszczany w wiadomości systemowej, dzięki czemu wpływa na wszystkie odpowiedzi

---

### Ćwiczenie 4: Uruchom potok RAG

Uruchom kompletny przykład:

**Python:**
```bash
cd python
python foundry-local-rag.py
```

**JavaScript:**
```bash
cd javascript
node foundry-local-rag.mjs
```

**C#:**
```bash
cd csharp
dotnet run rag
```

Powinny zostać wyświetlone trzy elementy:
1. **Zadane pytanie** — pytanie, na które udzielana jest odpowiedź
2. **Pobrany kontekst** — fragmenty wybrane z bazy wiedzy
3. **Odpowiedź** — wygenerowana przez model wyłącznie na podstawie tego kontekstu

Przykładowy wynik:
```
Question: How do I install Foundry Local and what hardware does it support?

--- Retrieved Context ---
### Installation
On Windows install Foundry Local with: winget install Microsoft.FoundryLocal...

### Supported Hardware
Foundry Local automatically selects the best model variant for your hardware...
-------------------------

Answer: To install Foundry Local, you can use the following methods depending
on your operating system: On Windows, run `winget install Microsoft.FoundryLocal`.
On macOS, use `brew install microsoft/foundrylocal/foundrylocal`...
```

Zwróć uwagę, że odpowiedź modelu jest **ugruntowana** w pobranym kontekście — zawiera wyłącznie fakty z dokumentów bazy wiedzy.

---

### Ćwiczenie 5: Eksperymentuj i rozbuduj przykład

Wypróbuj poniższe modyfikacje, aby lepiej zrozumieć działanie:

1. **Zmień pytanie** — zapytaj o coś, co znajduje się w bazie wiedzy, a potem o coś, czego w niej NIE MA:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Czy model prawidłowo odpowiada „Nie wiem”, gdy odpowiedzi nie ma w kontekście?

2. **Dodaj nowy fragment wiedzy** — dopisz nowy wpis do `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Teraz ponownie zadaj pytanie o ceny.

3. **Zmień `top_k`** — pobierz więcej lub mniej fragmentów:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Jak ilość kontekstu wpływa na jakość odpowiedzi?

4. **Usuń instrukcję ugruntowania** — zmień prompt systemowy na zwykłe „Jesteś pomocnym asystentem.” i sprawdź, czy model zacznie zmyślać fakty.

---

## Dogłębnie: optymalizacja RAG pod kątem wydajności na urządzeniu

Uruchamianie RAG na urządzeniu wiąże się z ograniczeniami, których nie ma w chmurze: ograniczona pamięć RAM, brak dedykowanego GPU (CPU/i wykonywanie na NPU), a także niewielkie okno kontekstu modelu. Poniższe decyzje projektowe odnoszą się bezpośrednio do tych ograniczeń i opierają na wzorcach z lokalnych aplikacji RAG klasy produkcyjnej tworzonych przy użyciu Foundry Local.

### Strategia dzielenia na fragmenty: przesuwane okno o stałym rozmiarze

Dzielenie na fragmenty — czyli rozbijanie dokumentów na mniejsze części — to jedna z decyzji mających największy wpływ na każdy system RAG. W przypadku scenariuszy urządzeniowych zalecanym punktem wyjścia jest **przesuwane okno o stałym rozmiarze z nakładaniem się fragmentów** :

| Parametr | Zalecana wartość | Uzasadnienie |
|-----------|------------------|-----|
| **Rozmiar fragmentu** | ~200 tokenów | Utrzymuje pobrany kontekst w kompaktowej postaci, pozostawiając w oknie kontekstu Phi-3.5 Mini miejsce na prompt systemowy, historię rozmowy i wygenerowany wynik |
| **Nakładanie się fragmentów** | ~25 tokenów (12.5%) | Zapobiega utracie informacji na granicach fragmentów — jest to ważne w przypadku procedur i instrukcji krok po kroku |
| **Tokenizacja** | Podział według białych znaków | Brak zależności, nie jest potrzebna biblioteka tokenizatora. Cały budżet obliczeniowy pozostaje do dyspozycji modelu LLM |

Nakładanie się fragmentów działa jak przesuwane okno: każdy nowy fragment zaczyna się 25 tokenów przed końcem poprzedniego, dlatego zdania rozciągające się na granicach fragmentów pojawiają się w obu fragmentach.

> **Dlaczego nie inne strategie?**
> - **Dzielenie według zdań** daje nieprzewidywalne rozmiary fragmentów; niektóre procedury bezpieczeństwa składają się z jednego długiego zdania, którego nie da się dobrze podzielić
> - **Dzielenie uwzględniające sekcje** (na podstawie `##` nagłówków) prowadzi do bardzo zróżnicowanych rozmiarów fragmentów — niektóre są za małe, a inne za duże dla okna kontekstu modelu
> - **Dzielenie semantyczne** (wykrywanie tematów na podstawie osadzeń) zapewnia najlepszą jakość wyszukiwania, ale wymaga drugiego modelu działającego w pamięci obok Phi-3.5 Mini — co jest ryzykowne na sprzęcie ze współdzieloną pamięcią 8–16 GB

### Lepsze wyszukiwanie: wektory TF-IDF

Zastosowane w tym ćwiczeniu podejście polegające na nakładaniu się słów kluczowych działa, ale jeśli chcesz poprawić wyszukiwanie bez dodawania modelu osadzeń, **TF-IDF (częstotliwość terminu i odwrotna częstotliwość dokumentu)** to doskonałe rozwiązanie pośrednie:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF przekształca każdy fragment w wektor liczbowy, zależny od tego, jak ważne jest każde słowo w tym fragmencie *względem wszystkich fragmentów*. W chwili zadania pytania jest ono wektoryzowane w ten sam sposób i porównywane przy użyciu podobieństwa cosinusowego. Można to zaimplementować w SQLite i czystym JavaScripcie/lub Pythonie — bez wektorowej bazy danych i interfejsu API do osadzania.

> **Wydajność:** Podobieństwo cosinusowe TF-IDF dla fragmentów o stałym rozmiarze zwykle zapewnia **~wyszukiwanie w 1 ms**, w porównaniu z ~100–500 ms, gdy model osadzeń koduje każde zapytanie. Ponad 20 dokumentów można podzielić na fragmenty i zaindeksować w mniej niż sekundę.

### Edge/Tryb kompaktowy dla urządzeń o ograniczonych zasobach

W przypadku działania na urządzeniach o bardzo ograniczonych zasobach (starszych laptopach, tabletach i urządzeniach terenowych)można zmniejszyć zużycie zasobów, dostosowując trzy parametry:

| Ustawienie | Tryb standardowy | Edge/Tryb kompaktowy |
|---------|--------------|-------------------|
| **Prompt systemowy** | ~300 tokenów | ~80 tokenów |
| **Maksymalna liczba tokenów wyjściowych** | 1024 | 512 |
| **Pobrane fragmenty (top-k)** | 5 | 3 |

Mniejsza liczba pobranych fragmentów oznacza mniej kontekstu do przetworzenia przez model, co zmniejsza opóźnienie i obciążenie pamięci. Krótszy prompt systemowy pozostawia większą część okna kontekstu na właściwą odpowiedź. Taki kompromis warto zaakceptować na urządzeniach, na których liczy się każdy token okna kontekstu.

### Jeden model w pamięci

Jedna z najważniejszych zasad dotyczących RAG działającego na urządzeniu: **w pamięci powinien być załadowany tylko jeden model**. Jeśli do wyszukiwania używasz modelu osadzeń *a* do generowania modelu językowego, dzielisz ograniczone zasoby NPU/i pamięci RAM między dwa modele. Lekkie wyszukiwanie (przez nakładanie się słów kluczowych lub TF-IDF) całkowicie eliminuje ten problem:

- Żaden model osadzeń nie konkuruje z modelem LLM o pamięć
- Szybsze uruchamianie — do załadowania jest tylko jeden model
- Przewidywalne zużycie pamięci — model LLM otrzymuje wszystkie dostępne zasoby
- Działa na komputerach z zaledwie 8 GB pamięci RAM

### SQLite jako lokalny magazyn wektorów

W przypadku małych i średnich zbiorów dokumentów (od setek do kilku tysięcy fragmentów), **SQLite jest wystarczająco szybkie** do wyszukiwania podobieństwa cosinusowego metodą brute force i nie wymaga żadnej infrastruktury:

- Pojedynczy `.db` plik na dysku — bez procesu serwera i konfiguracji
- Dostępne w każdym głównym środowisku uruchomieniowym języka (Python `sqlite3`, Node.js `better-sqlite3`i .NET `Microsoft.Data.Sqlite`)
- Przechowuje fragmenty dokumentów i ich wektory TF-IDF w jednej tabeli
- Przy tej skali nie trzeba korzystać z Pinecone, Qdrant, Chroma ani FAISS

### Podsumowanie wydajności

Te wybory projektowe zapewniają sprawne działanie RAG na sprzęcie konsumenckim:

| Wskaźnik | Wydajność na urządzeniu |
|--------|----------------------|
| **Opóźnienie wyszukiwania** | ~1 ms (TF-IDF) do ~5 ms (nakładanie się słów kluczowych) |
| **Szybkość indeksowania** | 20 dokumentów podzielonych na fragmenty i zaindeksowanych w < 1 sekundę |
| **Modele w pamięci** | 1 (Tylko model LLM — bez modelu osadzeń) |
| **Narzut pamięciowy** | < 1 MB na fragmenty i wektory w SQLite |
| **Zimny start** | Załadowanie jednego modelu, bez uruchamiania środowiska modelu osadzeń |
| **Minimalne wymagania sprzętowe** | 8 GB pamięci RAM, tylko CPU (bez wymaganego GPU) |

> **Kiedy warto przejść na bardziej zaawansowane rozwiązanie:** Jeśli zbiór obejmuje setki długich dokumentów i różne typy treści (tabele, kod, tekst)lub wymaga semantycznego rozumienia zapytań, rozważ dodanie modelu osadzeń i przejście na wyszukiwanie przez podobieństwo wektorowe. W większości przypadków użycia na urządzeniu, które dotyczą skoncentrowanych zbiorów dokumentów, TF-IDF + SQLite zapewnia doskonałe wyniki przy minimalnym zużyciu zasobów.

---

## Najważniejsze pojęcia

| Pojęcie | Opis |
|---------|-------------|
| **Wyszukiwanie** | Znajdowanie odpowiednich dokumentów w bazie wiedzy na podstawie zapytania użytkownika |
| **Rozszerzanie** | Wstawianie pobranych dokumentów do promptu jako kontekstu |
| **Generowanie** | Model LLM tworzy odpowiedź ugruntowaną w podanym kontekście |
| **Dzielenie na fragmenty** | Rozbijanie dużych dokumentów na mniejsze, skoncentrowane części |
| **Ugruntowanie** | Ograniczenie modelu do korzystania wyłącznie z podanego kontekstu (zmniejsza liczbę halucynacji) |
| **Top-k** | Liczba najbardziej odpowiednich fragmentów do pobrania |

---

## RAG w produkcji a to ćwiczenie

| Aspekt | To ćwiczenie | Optymalizacja pod kątem urządzenia | Produkcja w chmurze |
|--------|----------|--------------------|-----------------|
| **Baza wiedzy** | Lista przechowywana w pamięci | Pliki na dysku, SQLite | Baza danych, indeks wyszukiwania |
| **Wyszukiwanie** | Nakładanie się słów kluczowych | TF-IDF + podobieństwo cosinusowe | Osadzenia wektorowe + wyszukiwanie podobieństwa |
| **Osadzenia** | Nie są potrzebne | Brak — wektory TF-IDF | Model osadzeń (lokalny lub chmurowy) |
| **Magazyn wektorów** | Nie jest potrzebny | SQLite (pojedynczy `.db` plik) | FAISS, Chroma, Azure AI Search itp. |
| **Dzielenie na fragmenty** | Ręczne | Przesuwane okno o stałym rozmiarze (~200 tokenów, nakładanie 25 tokenów) | Dzielenie semantyczne lub rekurencyjne |
| **Modele w pamięci** | 1 (Model LLM) | 1 (Model LLM) | 2+ (model osadzeń + model LLM) |
| **Opóźnienie pobierania** | ~5 ms | ~1 ms | ~100–500 ms |
| **Skala** | 5 dokumentów | Setki dokumentów | Miliony dokumentów |

Wzorce, których się tutaj uczysz (pobieranie, wzbogacanie, generowanie) są takie same niezależnie od skali. Metoda pobierania może być lepsza, ale ogólna architektura pozostaje identyczna. Środkowa kolumna pokazuje, co można osiągnąć na urządzeniu przy użyciu lekkich technik — często jest to optymalny wybór dla aplikacji lokalnych, w których w zamian za prywatność, możliwość pracy offline i zerowe opóźnienia w połączeniach z usługami zewnętrznymi rezygnuje się ze skali chmury.

---

## Najważniejsze wnioski

| Pojęcie | Czego się nauczysz |
|---------|------------------|
| Wzorzec RAG | Pobieranie + wzbogacanie + generowanie: zapewnij modelowi odpowiedni kontekst, a będzie w stanie odpowiadać na pytania dotyczące Twoich danych |
| Na urządzeniu | Wszystko działa lokalnie, bez interfejsów API chmury i subskrypcji bazy danych wektorów |
| Instrukcje ugruntowujące | Ograniczenia w komunikacie systemowym mają kluczowe znaczenie, aby zapobiegać halucynacjom |
| Nakładanie się słów kluczowych | Prosty, ale skuteczny punkt wyjścia do pobierania |
| TF-IDF + SQLite | Lekka ścieżka ulepszeń, która pozwala utrzymać pobieranie poniżej 1 ms bez modelu osadzeń |
| Jeden model w pamięci | Unikaj jednoczesnego ładowania modelu osadzeń i LLM na sprzęcie o ograniczonych zasobach |
| Rozmiar fragmentu | Około 200 tokenów z nakładaniem się fragmentów zapewnia równowagę między precyzją pobierania a efektywnym wykorzystaniem okna kontekstu |
| Edge/tryb kompaktowy | W przypadku urządzeń o bardzo ograniczonych zasobach używaj mniejszej liczby fragmentów i krótszych promptów |
| Uniwersalny wzorzec | Ta sama architektura RAG działa z dowolnym źródłem danych: dokumentami, bazami danych, interfejsami API lub wiki |

> **Chcesz zobaczyć kompletną aplikację RAG działającą na urządzeniu?** Zobacz [Gas Field Local RAG](https://github.com/leestott/local-rag), agenta RAG działającego offline, stworzonego z myślą o środowisku produkcyjnym, wykorzystującego Foundry Local i Phi-3.5 Mini, który demonstruje te wzorce optymalizacji na rzeczywistym zbiorze dokumentów.

---

## Kolejne kroki

Przejdź do [Części 5: Tworzenie agentów AI](part5-single-agents.md) , aby dowiedzieć się, jak tworzyć inteligentnych agentów z osobowościami, instrukcjami i wieloetapowymi konwersacjami przy użyciu Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->