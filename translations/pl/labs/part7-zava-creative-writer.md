![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Część 7: Zava Creative Writer — aplikacja wieńcząca warsztaty

> **Cel:** Poznaj aplikację wieloagentową, w której czterech wyspecjalizowanych agentów współpracuje przy tworzeniu artykułów dla Zava Retail DIY z użyciem modelu lokalnego.

To **końcowe laboratorium** warsztatów. Łączy wszystko, czego się nauczono — integrację z SDK (Część 3), wyszukiwanie w lokalnych danych (Część 4), persony agentów (Część 5)oraz orkiestrację wielu agentów (Część 6) — w kompletną aplikację dostępną w **Pythonie**, **JavaScripcie**, i **C#**.

---

## Co poznasz

| Koncepcja | Miejsce w Zava Writer |
|---------|----------------------------|
| Przygotowanie modelu | Wspólna konfiguracja wybiera, pobiera i ładuje model lokalny |
| Wyszukiwanie w stylu RAG | Agent produktowy przeszukuje lokalny katalog |
| Specjalizacja agentów | 4 agentów z odrębnymi promptami systemowymi |
| Strumieniowe generowanie | Writer przekazuje tokeny w czasie rzeczywistym |
| Ustrukturyzowane przekazywanie zadań | Researcher → JSON, Editor → decyzja w formacie JSON |
| Pętle informacji zwrotnej | Editor może zażądać maksymalnie dwóch poprawek |

---

## Architektura

Zava Creative Writer korzysta z **sekwencyjnego potoku z informacją zwrotną sterowaną przez ewaluatora**. Wszystkie trzy implementacje językowe mają tę samą architekturę:

![Architektura Zava Creative Writer](../../../translated_images/pl/part7-zava-architecture.6abd0d700b667bf6.webp)

### Czterej agenci

| Agent | Dane wejściowe | Dane wyjściowe | Przeznaczenie |
|-------|-------|--------|---------|
| **Researcher** | Temat + opcjonalna informacja zwrotna | `{"web": [{url, name, description}, ...]}` | Zbiera informacje kontekstowe za pomocą LLM |
| **Product Search** | Ciąg znaków z kontekstem produktów | Lista pasujących produktów | Zapytania generowane przez LLM + wyszukiwanie słów kluczowych w lokalnym katalogu |
| **Writer** | Badania + produkty + zlecenie + informacja zwrotna | Strumieniowo generowany tekst artykułu (podzielony w miejscu `---`) | Tworzy w czasie rzeczywistym artykuł o jakości magazynowej |
| **Editor** | Artykuł + samoocena Writera | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Ocenia jakość i w razie potrzeby uruchamia ponowną próbę |

### Przebieg potoku

1. **Researcher** otrzymuje temat i tworzy ustrukturyzowane notatki badawcze w formacie (JSON)
2. **Product Search** wyszukuje produkty w lokalnym katalogu, korzystając z haseł wyszukiwania wygenerowanych przez LLM
3. **Writer** łączy wyniki badań + produkty + zlecenie w strumieniowo generowany artykuł, a po `---` separatorze
4. **Editor** ocenia artykuł i zwraca werdykt w formacie JSON:
   - `"accept"` → potok zostaje zakończony
   - `"revise"` → informacja zwrotna zostaje przekazana z powrotem do Researchera i Writera (maks. 2 ponowne próby)

> **Ważne:** Researcher generuje notatki za pomocą modelu; nie przeszukuje internetu ani nie weryfikuje źródeł. Przed użyciem artykułu sprawdź wszystkie fakty i cytowania. Werdykt Editora również jest generowany przez model i nie gwarantuje jakości.

Jeśli Editor zwróci nieprawidłowy kod JSON lub nierozpoznaną decyzję, potok zgłosi błąd zamiast uznać artykuł za zaakceptowany.

---

## Wymagania wstępne

- Ukończ [Część 6: przepływy pracy z wieloma agentami](part6-multi-agent-workflows.md)
- Obsługiwane urządzenie i wystarczająca ilość miejsca na dysku na `phi-3.5-mini` model, który przykładowe aplikacje pobiorą w razie potrzeby
- Python 3.11–3.14 dla usługi Python; Node.js 22 lub nowszy dla JavaScriptu; albo zestaw SDK .NET 10 dla C#

---

## Ćwiczenia

### Ćwiczenie 1 — uruchom Zava Creative Writer

Wybierz język i uruchom aplikację:

<details>
<summary><strong>🐍 Python — usługa internetowa FastAPI</strong></summary>

Wersja w Pythonie działa jako lokalna **usługa internetowa** z interfejsem API REST. To przykład warsztatowy, a nie backend wzmocniony pod kątem użycia produkcyjnego.

**Konfiguracja (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Konfiguracja (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Uruchom:**
```bash
uvicorn main:app --reload
```

**Przetestuj z innego terminala (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Przetestuj z innego terminala (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Punkt końcowy deklaruje `text/event-stream` ale emituje JSON rozdzielany znakami nowej linii, a nie Server-Sent Events. PowerShell może buforować odpowiedź. Poprawki Editora i końcowe zapisy ewaluacji są umieszczane w osobnych wierszach JSON.

</details>

<details>
<summary><strong>📦 JavaScript — interfejs CLI Node.js</strong></summary>

Wersja w JavaScripcie działa jako **aplikacja CLI**, wyświetlająca postęp agentów i artykuł bezpośrednio w konsoli.

**Konfiguracja:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Uruchom:**
```bash
node main.mjs
```

Zobaczysz:
1. stan pobierania i ładowania modelu Foundry Local
2. wykonywanie kolejno zadań przez agentów wraz z komunikatami o stanie
3. artykuł przesyłany strumieniowo do konsoli w czasie rzeczywistym
4. decyzję Editora: zaakceptuj/lub popraw

</details>

<details>
<summary><strong>💜 C# — aplikacja konsolowa .NET</strong></summary>

Wersja w C# działa jako aplikacja konsolowa **..NET** z takim samym potokiem i strumieniowym wyjściem.

**Konfiguracja:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Uruchom:**
```bash
dotnet run
```

Ten sam schemat wyjścia co w wersji JavaScript — komunikaty o stanie agentów, artykuł przesyłany strumieniowo i werdykt Editora.

</details>

---

### Ćwiczenie 2 — poznaj strukturę kodu

Każda implementacja językowa ma te same komponenty logiczne. Porównaj struktury:

**Python** (`src/api/`):
| Plik | Przeznaczenie |
|------|---------|
| `foundry_config.py` | Wspólny menedżer Foundry Local, model i klient |
| `orchestrator.py` | Koordynacja potoku z pętlą informacji zwrotnej |
| `main.py` | Punkty końcowe FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Badania oparte na LLM z wyjściem JSON |
| `agents/product/product.py` | Zapytania generowane przez LLM + wyszukiwanie słów kluczowych |
| `agents/writer/writer.py` | Strumieniowe generowanie artykułu |
| `agents/editor/editor.py` | Decyzja zaakceptuj/lub popraw w formacie JSON |

**JavaScript** (`src/javascript/`):
| Plik | Przeznaczenie |
|------|---------|
| `foundryConfig.mjs` | Wspólna konfiguracja Foundry Local i stan pobierania |
| `main.mjs` | Orkiestrator + punkt wejścia CLI |
| `researcher.mjs` | Agent badawczy oparty na LLM |
| `product.mjs` | Generowanie zapytań przez LLM + wyszukiwanie słów kluczowych |
| `writer.mjs` | Strumieniowe generowanie artykułu (generator asynchroniczny) |
| `editor.mjs` | Decyzja zaakceptuj/lub popraw w formacie JSON |
| `products.mjs` | Dane katalogu produktów |

**C#** (`src/csharp/`):
| Plik | Przeznaczenie |
|------|---------|
| `Program.cs` | Kompletny potok: ładowanie modelu, agenci, orkiestrator, pętla informacji zwrotnej |
| `ZavaCreativeWriter.csproj` | Projekt .NET 10 z pakietami Foundry Local + OpenAI |

> **Uwaga projektowa:** W Pythonie każdy agent znajduje się w osobnym pliku/katalogu (co sprawdza się w większych zespołach). JavaScript używa jednego modułu na agenta (co sprawdza się w średnich projektach). C# umieszcza wszystko w jednym pliku, wykorzystując funkcje lokalne (co sprawdza się w samodzielnych przykładach). W środowisku produkcyjnym wybierz wzorzec zgodny z konwencjami stosowanymi w zespole.

---

### Ćwiczenie 3 — prześledź wspólną konfigurację

Wszyscy agenci w potoku korzystają z jednego klienta modelu Foundry Local. Przyjrzyj się konfiguracji w każdym języku:

<details>
<summary><strong>🐍 Python — foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

Ten fragment pokazuje, jak alias staje się załadowanym modelem i lokalnym klientem HTTP. Wszyscy agenci importują `client` i `model_id`; pełny plik obsługuje również nieudaną konfigurację i zamyka klienta, usługę, model oraz menedżera podczas zamykania aplikacji.

</details>

<details>
<summary><strong>📦 JavaScript — foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

Ten fragment uruchamia usługę i przygotowuje model przed utworzeniem klienta. Wszyscy agenci importują `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# — początek pliku Program.cs</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

Funkcje agentów korzystają ze współdzielonego `chatClient` w tym samym pliku. Pełny przykład wykrywa również dostawców wykonawczych — komponenty środowiska uruchomieniowego, które mogą umożliwiać akcelerację sprzętową.

</details>

> **Kluczowy wzorzec:** Wybierz model, w razie potrzeby pobierz go i załaduj przed wysłaniem żądań. Przykład w Pythonie uruchamia usługę internetową po załadowaniu modelu, a przykłady w JavaScripcie i C# uruchamiają ją wcześniej. Każdy z nich korzysta z dynamicznie przypisanego adresu URL usługi.

---

### Ćwiczenie 4 — zrozum pętlę informacji zwrotnej

Pętla informacji zwrotnej sprawia, że ten potok jest „inteligentny” — Editor może odesłać zadanie do poprawy. Prześledź logikę:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**Pytania do rozważenia:**
- Dlaczego limit ponownych prób wynosi 2? Co się stanie, jeśli go zwiększysz?
- Dlaczego Researcher otrzymuje `researchFeedback` a Writer otrzymuje `editorFeedback`?
- Co by się stało, gdyby Editor zawsze mówił „popraw”?

---

### Ćwiczenie 5 — zmodyfikuj agenta

Spróbuj zmienić zachowanie jednego z agentów i zaobserwuj, jaki ma to wpływ na potok:

| Modyfikacja | Co zmienić |
|-------------|----------------|
| **Bardziej rygorystyczny Editor** | Zmień prompt systemowy Editora tak, aby zawsze wymagał co najmniej jednej poprawki |
| **Dłuższe artykuły** | Zmień prompt Writera z „800–1000 słów” na „1500–2000 słów” |
| **Inne produkty** | Dodaj produkty do katalogu produktów lub zmodyfikuj istniejące |
| **Nowy temat badań** | Zmień wartość domyślną `researchContext` na inny temat |
| **Researcher zwracający wyłącznie JSON** | Ustaw, by Researcher zwracał 10 elementów zamiast 3–5 |

> **Wskazówka:** Ponieważ wszystkie trzy języki implementują tę samą architekturę, możesz wprowadzić tę samą modyfikację w języku, który znasz najlepiej.

---

### Ćwiczenie 6 — dodaj piątego agenta

Rozbuduj potok o nowego agenta. Oto kilka pomysłów:

| Agent | Miejsce w potoku | Przeznaczenie |
|-------|-------------------|---------|
| **Weryfikator faktów** | Po Writerze, przed Editorem | Weryfikuje twierdzenia na podstawie danych badawczych |
| **Specjalista SEO** | Po zaakceptowaniu przez Editora | Dodaje opis meta, słowa kluczowe i slug |
| **Ilustrator** | Po zaakceptowaniu przez Editora | Generuje prompty do obrazów ilustrujących artykuł |
| **Tłumacz** | Po zaakceptowaniu przez Editora | Tłumaczy artykuł na inny język |

**Kroki:**
1. Napisz prompt systemowy agenta
2. Utwórz funkcję agenta (zgodną z istniejącym wzorcem w danym języku)
3. Wstaw ją w odpowiednim miejscu orkiestratora
4. Zaktualizuj/rejestrowanie danych wyjściowych, aby pokazać wkład nowego agenta

---

## Jak Foundry Local i agenci współpracują

Ta aplikacja wykorzystuje standardowe wywołania czatu i ukierunkowane prompty, aby tworzyć wyspecjalizowanych agentów. Orkiestracja jest zapisana w aplikacji, a nie zapewniana przez framework agentowy:

| Warstwa | Komponent | Rola |
|-------|-----------|------|
| **Środowisko uruchomieniowe** | Foundry Local | Pobiera model, zarządza nim i udostępnia go lokalnie |
| **Klient** | OpenAI SDK | Wysyła żądania uzupełniania czatu do lokalnego punktu końcowego |
| **Agent** | Prompt systemowy + wywołanie czatu | Wyspecjalizowane działanie dzięki ukierunkowanym instrukcjom |
| **Orkiestrator** | Koordynator potoku | Zarządza przepływem danych, kolejnością i pętlami informacji zwrotnej |

Najważniejszy wniosek: te same ogólne koncepcje orkiestracji można stosować z lokalnym punktem końcowym. Możliwości modelu, jakość wyników i obsługiwane interfejsy API mogą różnić się od usługi w chmurze. Opis odrębnego podejścia opartego na frameworku znajdziesz w [Foundry Local z Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Najważniejsze wnioski

| Koncepcja | Czego się nauczono |
|---------|-----------------|
| Architektura aplikacji | Jak zorganizować przykład z wieloma agentami, wspólną konfiguracją i oddzielnymi agentami |
| Przygotowanie modelu | Jak wybrać, buforować, ładować model i nawiązać z nim połączenie |
| Specjalizacja agentów | Każdy z 4 agentów ma ukierunkowane instrukcje i określony format wyjściowy |
| Generowanie strumieniowe | Writer przekazuje tokeny w czasie rzeczywistym, umożliwiając tworzenie responsywnych interfejsów użytkownika |
| Pętle informacji zwrotnej | Ponowna próba zainicjowana przez Editora może zażądać poprawek, ale wynik nadal wymaga sprawdzenia |
| Wzorce międzyjęzykowe | Ta sama architektura działa w Pythonie, JavaScripcie i C# |
| Lokalne API | Foundry Local udostępnia zgodny z OpenAI punkt końcowy do lokalnego wnioskowania |

---

## Następny krok

Przejdź do [Część 8: programowanie oparte na ewaluacji](part8-evaluation-led-development.md) aby zbudować systematyczny framework ewaluacyjny dla agentów, wykorzystujący złote zestawy danych, kontrole oparte na regułach i ocenianie przez LLM jako sędziego.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->