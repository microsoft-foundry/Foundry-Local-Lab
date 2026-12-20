![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Część 12: Tworzenie interfejsu webowego dla Zava Creative Writer

> **Cel:** Dodaj przeglądarkowy interfejs do Zava Creative Writer, aby można było obserwować działanie wieloagentowego potoku w czasie rzeczywistym, wraz z aktualizowanymi na żywo plakietkami stanu agentów i strumieniowanym tekstem artykułu, a wszystko to udostępniane przez jeden lokalny serwer WWW.

W [części 7](part7-zava-creative-writer.md) poznano Zava Creative Writer jako **aplikację CLI** (JavaScript, C#) oraz **API bez interfejsu** (Python). W tym laboratorium połączysz wspólny **czysty HTML/CSS/JavaScript** interfejs z każdym zapleczem, aby użytkownicy mogli korzystać z potoku w przeglądarce zamiast w terminalu.

---

## Czego się nauczysz

| Cel | Opis |
|-----------|-------------|
| Udostępnianie plików statycznych z zaplecza | Podłącz katalog HTML/CSS/i JS obok trasy API |
| Odbieranie strumieni NDJSON w przeglądarce | Użycie Fetch API z `ReadableStream` do odczytu JSON-a rozdzielonego znakami nowej linii |
| Komunikaty strumieniowane | Porównanie komunikatów o postępach z poszczególnych zapleczy i znanych różnic między nimi |
| Stopniowe aktualizacje interfejsu | Aktualizowanie plakietek stanu agentów i strumieniowanie tekstu artykułu token po tokenie |
| Dodanie warstwy HTTP do aplikacji CLI | Opakowanie istniejącej logiki orkiestratora w serwer w stylu Express (JS) lub minimalne API ASP.NET Core (C#) |

---

## Architektura

Interfejs składa się z jednego zestawu plików statycznych (`index.html`, `style.css`, `app.js`) współdzielonych przez wszystkie trzy zaplecza. Każde zaplecze udostępnia te same dwie trasy:

![Architektura interfejsu Zava — wspólny interfejs z trzema zapleczami](../../../images/part12-architecture.svg)

| Trasa | Metoda | Przeznaczenie |
|-------|--------|---------|
| `/` | GET | Udostępnia statyczny interfejs |
| `/api/article` | POST | Uruchamia wieloagentowy potok i strumieniuje komunikaty o postępach |

Interfejs wysyła treść w formacie JSON i odczytuje odpowiedź jako JSON rozdzielony znakami nowej linii (NDJSON). Przetwarza wiersze zawierające obiekty z polem `type` służącym do aktualizacji odpowiedniego panelu, a pozostałe wiersze JSON ignoruje:

Treść żądania zawiera `research`, `products`, a także pola typu `assignment` . Chociaż zaplecza ustawiają typ multimediów odpowiedzi na `text/event-stream`, nie stosują oprawy zdarzeń Server-Sent Events (`data:` wierszy i separatorów w postaci pustych wierszy).

Zaplecze Python emituje każdy komunikat o postępach i końcową tablicę ocen w osobnym wierszu JSON. Nie zweryfikowano, czy wszystkie trzy zaplecza działają identycznie.

| Typ komunikatu | Znaczenie |
|-------------|---------|
| `message` | Aktualizacja stanu (np. „Uruchamianie zadania agenta badawczego...”) |
| `researcher` | Wyniki badań są gotowe |
| `marketing` | Wyniki wyszukiwania produktów są gotowe |
| `writer` | Autor rozpoczął lub zakończył pracę (zawiera `{ start: true }` lub `{ complete: true }`) |
| `partial` | Pojedynczy strumieniowany token od autora (zawiera `{ text: "..." }`) |
| `editor` | Ocena redaktora jest gotowa |
| `error` | Wystąpił błąd |

![Kierowanie komunikatów według typu w przeglądarce](../../../images/part12-message-types.svg)

![Sekwencja strumieniowania — komunikacja przeglądarki z zapleczem](../../../images/part12-streaming-sequence.svg)

---

## Wymagania wstępne

- Ukończona [Część 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Obsługiwana platforma Foundry Local: Windows 11 w wersji 24H2 (kompilacja 26100) lub nowsza albo macOS/Linux na obsługiwanej architekturze. Szczegółowe informacje o platformach znajdziesz w [dokumentacji SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .
- Środowisko uruchomieniowe dla zaplecza, które chcesz uruchomić: **Python 3.11–3.14**, **Node.js 22 lub nowszy**, albo **.SDK .NET 10**.
- Dostęp do Internetu i wystarczająca ilość miejsca na dysku przy pierwszym uruchomieniu. Każde zaplecze używa SDK do pobrania `phi-3.5-mini` jeśli model nie znajduje się już w pamięci podręcznej; instalowanie interfejsu wiersza poleceń Foundry Local ani wcześniejsze pobieranie modelu nie jest wymagane.
- Nowoczesna przeglądarka internetowa (Chrome, Edge, Firefox lub Safari)

---

## Wspólny interfejs

Zanim zmodyfikujesz kod któregokolwiek zaplecza, poświęć chwilę na zapoznanie się z interfejsem używanym we wszystkich trzech ścieżkach językowych. Pliki znajdują się w `zava-creative-writer-local/ui/`:

| Plik | Przeznaczenie |
|------|---------|
| `index.html` | Układ strony: formularz wejściowy, plakietki stanu agentów, obszar wyjściowy artykułu, zwijane panele szczegółów |
| `style.css` | Podstawowe style z kolorami plakietek stanu (oczekiwanie, działanie, ukończono, błąd) |
| `app.js` | Wywołanie Fetch, `ReadableStream` odczyt wierszy i logika aktualizacji DOM |

> **Wskazówka:** Otwórz `index.html` bezpośrednio w przeglądarce, aby zobaczyć podgląd układu. Nic jeszcze nie będzie działać, ponieważ nie ma zaplecza, ale możesz obejrzeć strukturę.

### Jak działa czytnik strumienia

Poniższy fragment z `app.js` odczytuje treść odpowiedzi fragment po fragmencie i dzieli ją na granicach wierszy:

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

Każdy przeanalizowany komunikat jest przekazywany do `handleMessage()`, który aktualizuje odpowiedni element DOM na podstawie `msg.type`. Przeczytaj całą funkcję w `app.js` , aby zobaczyć, jak obsługuje pozostały bufor po zakończeniu strumienia.

---

## Ćwiczenia

### Ćwiczenie 1: Uruchom zaplecze Python z interfejsem

Wariant Python z (FastAPI) ma już punkt końcowy API obsługujący strumieniowanie. Jedyną zmianą jest podłączenie folderu `ui/` jako plików statycznych.

**1.1** Przejdź do katalogu API Python i zainstaluj zależności:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Uruchom serwer:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Otwórz w przeglądarce adres `http://localhost:8000`. Powinien wyświetlić się interfejs Zava Creative Writer z trzema polami tekstowymi i przyciskiem „Generate Article”.

**1.4** Kliknij **Generate Article** z użyciem wartości domyślnych. Obserwuj zmiany stanu agentów i tekst artykułu w panelu wyjściowym. Jeśli redaktor zażąda poprawek, autor i redaktor uruchomią się ponownie.

Jeśli redaktor zwróci nieprawidłowy JSON lub nierozpoznaną decyzję, zaplecze wyśle błąd zamiast uznać artykuł za zatwierdzony.

> **Rozwiązywanie problemów:** Jeśli zamiast interfejsu strona wyświetla odpowiedź JSON, upewnij się, że uruchamiasz zaktualizowany `main.py` udostępniający pliki statyczne. Punkt końcowy `/api/article` nadal działa pod pierwotną ścieżką; montowanie plików statycznych udostępnia interfejs pod każdą inną trasą.

**Jak to działa:** Zaktualizowany `main.py` dodaje jeden wiersz na końcu:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Udostępnia to wszystkie pliki z `zava-creative-writer-local/ui/` jako zasoby statyczne, a `index.html` jako domyślny dokument. Trasa `/api/article` POST jest rejestrowana przed montowaniem plików statycznych, więc ma pierwszeństwo.

---

### Ćwiczenie 2: Dodaj serwer WWW do wariantu JavaScript

Wariant JavaScript jest obecnie aplikacją CLI (`main.mjs`). Nowy plik `server.mjs`, udostępnia te same moduły agentów za pośrednictwem serwera HTTP i wspólny interfejs.

**2.1** Przejdź do katalogu JavaScript i zainstaluj zależności:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Uruchom serwer WWW:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Powinien pojawić się komunikat:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Otwórz `http://localhost:3000` w przeglądarce i kliknij **Generate Article**. Zaplecze JavaScript udostępnia ten sam interfejs; porównaj jego komunikaty o stanie z komunikatami zaplecza Python.

**Zapoznaj się z kodem:** Otwórz `server.mjs` i zwróć uwagę na najważniejsze rozwiązania:

- **Udostępnianie plików statycznych** wykorzystuje wbudowane moduły Node.js `http`, `fs`, a także `path` bez konieczności korzystania z zewnętrznego frameworka.
- **Ochrona przed przechodzeniem poza katalog** normalizuje żądaną ścieżkę i sprawdza, czy pozostaje ona w obrębie katalogu `ui/` .
- **Strumieniowanie NDJSON** wykorzystuje pomocniczą funkcję `sendLine()` która serializuje każdy obiekt, usuwa wewnętrzne znaki nowej linii i dodaje końcowy znak nowej linii.
- **Orkiestracja agentów** ponownie wykorzystuje istniejące moduły `researcher.mjs`, `product.mjs`, `writer.mjs`, a także `editor.mjs` bez zmian.

<details>
<summary>Najważniejszy fragment z server.mjs</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### Ćwiczenie 3: Dodaj minimalne API do wariantu C# Variant

Wariant C# jest obecnie aplikacją konsolową. Nowy projekt `csharp-web`, wykorzystuje minimalne API ASP.NET Core, aby udostępnić ten sam potok jako usługę sieciową.

**3.1** Przejdź do projektu internetowego C# i przywróć pakiety:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Uruchom serwer WWW:

```bash
dotnet run
```

```powershell
dotnet run
```

Powinien pojawić się komunikat:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Otwórz `http://localhost:5000` w przeglądarce i kliknij **Generate Article**.

**Zapoznaj się z kodem:** Otwórz `Program.cs` w katalogu `csharp-web` i zwróć uwagę na następujące elementy:

- Plik projektu używa `Microsoft.NET.Sdk.Web` zamiast `Microsoft.NET.Sdk`, co dodaje obsługę ASP.NET Core.
- Pliki statyczne są udostępniane za pośrednictwem `UseDefaultFiles` i `UseStaticFiles` skonfigurowanych na wspólny katalog `ui/` .
- Punkt końcowy `/api/article` zapisuje wiersze NDJSON bezpośrednio do `HttpContext.Response` i opróżnia bufor po każdym wierszu, aby zapewnić strumieniowanie w czasie rzeczywistym.
- Cała logika agentów (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) jest taka sama jak w wersji konsolowej.

<details>
<summary>Najważniejszy fragment z csharp-web/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### Ćwiczenie 4: Poznaj plakietki stanu agentów

Teraz, gdy znasz już interfejs, przyjrzyj się, jak aktualizuje on plakietki stanu. Faktyczny postęp zależy od zaplecza, modelu i pomyślnego zakończenia strumienia.

**4.1** Otwórz `zava-creative-writer-local/ui/app.js` w edytorze.

**4.2** Znajdź funkcję `handleMessage()` . Zwróć uwagę, jak mapuje ona typy komunikatów na aktualizacje DOM:

| Typ komunikatu | Działanie interfejsu |
|-------------|-----------|
| `message` zawierający „researcher” | Ustawia plakietkę Researcher na „Running” |
| `researcher` | Ustawia plakietkę Researcher na „Done” i wypełnia panel Research Results |
| `marketing` | Ustawia plakietkę Product Search na „Done” i wypełnia panel Product Matches |
| `writer` z `data.start` | Ustawia plakietkę Writer na „Running” i czyści wyjście artykułu |
| `partial` | Dopisuje tekst tokenu do wyjścia artykułu |
| `writer` z `data.complete` | Ustawia plakietkę Writer na „Done” |
| `editor` | Ustawia plakietkę Editor na „Done” i wypełnia panel Editor Feedback |

**4.3** Otwórz zwijane panele „Research Results”, „Product Matches” i „Editor Feedback” pod artykułem, aby obejrzeć surowy JSON wygenerowany przez każdego agenta.

---

### Ćwiczenie 5: Dostosuj interfejs (Dodatkowe)

Wypróbuj jedno lub więcej z poniższych usprawnień:

**5.1 Dodaj licznik słów.** Po zakończeniu pracy autora wyświetl pod panelem wyjściowym liczbę słów w artykule. Możesz obliczyć ją w `handleMessage` gdy `type === "writer"` i `data.complete` ma wartość true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Dodaj wskaźnik ponownej próby.** Gdy redaktor zażąda poprawki, potok uruchamia się ponownie. Wyświetl baner „Revision 1” lub „Revision 2” w panelu stanu. Nasłuchuj `message` typu zawierającego „Revision” i aktualizuj nowy element DOM.

**5.3 Tryb ciemny.** Dodaj przycisk przełączający i klasę `.dark` do elementu `<body>`. Zmień kolory tła, tekstu i paneli w `style.css` za pomocą selektora `body.dark` .

---

## Podsumowanie

| Wykonane zadanie | Jak |
|-------------|-----|
| Udostępniono interfejs z zaplecza Python | Podłączono folder `ui/` za pomocą `StaticFiles` w FastAPI |
| Dodano serwer HTTP do wariantu JavaScript | Utworzono `server.mjs` z wykorzystaniem wbudowanego modułu Node.js `http` .‏ |
| Dodano internetowy interfejs API dla C# wariantu | Utworzono nowy `csharp-web` projekt z minimalnymi interfejsami API ASP.NET Core |
| Obsłużono strumieniowy NDJSON w przeglądarce | Użyto `fetch()` z `ReadableStream` oraz parsowania JSON wiersz po wierszu |
| Zaktualizowano interfejs użytkownika w czasie rzeczywistym | Mapowano typy wiadomości na aktualizacje DOM (odznaki, tekst i zwijane panele) |

---

## Najważniejsze wnioski

1. Wspólny **statyczny frontend** może współpracować z dowolnym backendem obsługującym ten sam protokół strumieniowy, co podkreśla wartość wzorca API zgodnego z OpenAI.
2. **JSON rozdzielany znakami nowej linii (NDJSON)** to prosty format strumieniowy, który jest natywnie obsługiwany przez przeglądarkę `ReadableStream` API.
3. Wariant **Pythona** wymagał najmniejszych zmian, ponieważ miał już punkt końcowy FastAPI; warianty JavaScript i C# wymagały cienkiej warstwy HTTP.
4. Utrzymanie interfejsu użytkownika jako **czystego HTML/CSS/JS** pozwala uniknąć narzędzi do budowania, zależności od frameworków i dodatkowej złożoności dla uczestników warsztatów.
5. Te same moduły agentów (Badacz, Menedżer produktu, Autor, Redaktor) są używane ponownie bez modyfikacji; zmienia się tylko warstwa transportowa.

---

## Dalsza lektura

| Zasób | Link |
|----------|------|
| MDN: Korzystanie ze strumieni odczytywalnych | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Pliki statyczne FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Pliki statyczne ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Specyfikacja NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Przejdź do [Część 13: Warsztaty ukończone](part13-workshop-complete.md) aby zapoznać się z podsumowaniem wszystkiego, co udało Ci się zbudować podczas tych warsztatów.

---

[← Część 11: Wywoływanie narzędzi](part11-tool-calling.md) | [Część 13: Warsztaty ukończone →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->