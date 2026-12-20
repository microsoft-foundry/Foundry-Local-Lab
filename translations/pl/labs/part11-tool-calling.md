![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Część 11: Wywoływanie narzędzi za pomocą modeli lokalnych

> **Cel:** Umożliwienie lokalnemu modelowi wywoływania funkcji zewnętrznych (narzędzia) dzięki czemu może pobierać dane w czasie rzeczywistym, wykonywać obliczenia lub korzystać z interfejsów API — wszystko prywatnie, na Twoim urządzeniu.

## Czym jest wywoływanie narzędzi?

Wywoływanie narzędzi (znane również jako **wywoływanie funkcji**) pozwala modelowi językowemu zażądać wykonania zdefiniowanych przez Ciebie funkcji. Zamiast zgadywać odpowiedź, model rozpoznaje, kiedy przydałoby się narzędzie, i zwraca uporządkowane żądanie do wykonania przez Twój kod. Aplikacja uruchamia funkcję, odsyła wynik, a model uwzględnia te informacje w odpowiedzi końcowej.

![Przebieg wywoływania narzędzi](../../../images/tool-calling-flow.svg)

Ten wzorzec ma kluczowe znaczenie przy tworzeniu agentów, które potrafią:

- **Wyszukiwać bieżące dane** (pogodę, ceny akcji, zapytania do baz danych)
- **Wykonywać precyzyjne obliczenia** (matematyczne, przeliczenia jednostek)
- **Podejmować działania** (wysyłać wiadomości e-mail, tworzyć zgłoszenia, aktualizować rekordy)
- **Uzyskiwać dostęp do systemów prywatnych** (wewnętrznych interfejsów API, systemów plików)

---

## Jak działa wywoływanie narzędzi

Przebieg wywoływania narzędzi obejmuje cztery etapy:

| Etap | Co się dzieje |
|-------|-------------|
| **1. Zdefiniuj narzędzia** | Opisujesz dostępne funkcje za pomocą JSON Schema — podając nazwę, opis i parametry |
| **2. Model podejmuje decyzję** | Model otrzymuje Twoją wiadomość oraz definicje narzędzi. Jeśli któreś narzędzie może się przydać, zwraca `tool_calls` odpowiedź zamiast odpowiedzi tekstowej |
| **3. Wykonaj lokalnie** | Twój kod analizuje wywołanie narzędzia, uruchamia funkcję i zbiera wynik |
| **4. Odpowiedź końcowa** | Odsyłasz wynik działania narzędzia do modelu, który tworzy odpowiedź końcową |

> **Kluczowa kwestia:** Model nigdy nie wykonuje kodu. Jedynie *żąda* wywołania narzędzia. To Twoja aplikacja decyduje, czy spełnić to żądanie — dzięki temu zachowujesz pełną kontrolę.

---

## Które modele obsługują wywoływanie narzędzi?

Nie każdy model obsługuje wywoływanie narzędzi. Katalog zawiera modele, takie jak `qwen2.5-0.5b`, `qwen3-0.6b` i `phi-4-mini` które deklarują obsługę tej funkcji. Dostępność, możliwości i rozmiary pobieranych plików mogą się różnić w zależności od wariantu i zmieniać wraz z aktualizacją katalogu.

Sprawdź model, którego zamierzasz użyć:

```bash
foundry model info qwen2.5-0.5b -o json
```

Poszukaj `supportsToolCalling` i sprawdź wybrany wariant przed uruchomieniem przykładu. W tym laboratorium używamy `qwen2.5-0.5b`; nawet obsługiwany model może nieoczekiwanie wywołać narzędzie lub nie zdecydować się na jego wywołanie.

---

## Cele nauki

Po ukończeniu tego laboratorium będziesz umieć:

- Wyjaśnić wzorzec wywoływania narzędzi i jego znaczenie dla agentów AI
- Definiować schematy narzędzi w formacie wywoływania funkcji OpenAI
- Obsługiwać wieloetapowy przebieg rozmowy z wywoływaniem narzędzi
- Wykonywać wywołania narzędzi lokalnie i zwracać wyniki modelowi
- Wybierać odpowiedni model do zadań związanych z wywoływaniem narzędzi

---

## Wymagania wstępne

| Wymaganie | Szczegóły |
|-------------|---------|
| **Interfejs wiersza poleceń Foundry Local** | Zainstalowany i dostępny w Twoim `PATH` ([Część 1](part1-getting-started.md)) |
| **Zestaw SDK Foundry Local** | Python, JavaScript lub C# zestaw SDK zainstalowany ([Część 2](part2-foundry-local-sdk.md)) |
| **Model obsługujący wywoływanie narzędzi** | qwen2.5-0.5b (zostanie pobrany automatycznie) |

---

## Ćwiczenia

### Ćwiczenie 1 — poznaj przebieg wywoływania narzędzi

Zanim napiszesz kod, przeanalizuj ten diagram sekwencji:

![Diagram sekwencji wywoływania narzędzi](../../../images/tool-calling-sequence.svg)

**Kluczowe obserwacje:**

1. Definiujesz narzędzia z wyprzedzeniem jako obiekty JSON Schema
2. Odpowiedź modelu zawiera `tool_calls` zamiast zwykłej treści
3. Każde wywołanie narzędzia ma unikatowy `id` do którego musisz się odwołać przy zwracaniu wyników
4. Model widzi wszystkie wcześniejsze wiadomości *oraz* wyniki działania narzędzi podczas generowania odpowiedzi końcowej
5. W jednej odpowiedzi może wystąpić kilka wywołań narzędzi

> **Omówienie:** Dlaczego model zwraca wywołania narzędzi, zamiast samodzielnie wykonywać funkcje? Jakie korzyści dla bezpieczeństwa to zapewnia?

---

### Ćwiczenie 2 — definiowanie schematów narzędzi

Narzędzia definiuje się w standardowym formacie wywoływania funkcji OpenAI. Każde narzędzie wymaga:

- **`type`**: Zawsze `"function"`
- **`function.name`**: Opisowej nazwy funkcji (np. `get_weather`)
- **`function.description`**: Jasnego opisu — model wykorzystuje go, by zdecydować, kiedy wywołać narzędzie
- **`function.parameters`**: Obiektu JSON Schema opisującego oczekiwane argumenty

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **Dobre praktyki dotyczące opisów narzędzi:**
> - Pisz konkretnie: „Pobierz aktualną pogodę dla danego miasta” jest lepsze niż „Pobierz pogodę”
> - Opisuj parametry jasno: model czyta te opisy, aby podać właściwe wartości
> - Oznaczaj parametry wymagane i opcjonalne — pomaga to modelowi zdecydować, o co zapytać

---

### Ćwiczenie 3 — uruchamianie przykładów wywoływania narzędzi

Każdy przykład w danym języku definiuje dwa narzędzia (`get_weather` oraz `get_population`), wysyła pytanie, które może wywołać użycie narzędzi, lokalnie wykonuje żądane narzędzia i odsyła wynik, aby uzyskać odpowiedź końcową.

Przykładowe narzędzia zwracają **dane symulowane**: pogoda jest zakodowana na stałe, a wartości populacji pochodzą z niewielkiej tabeli. Narzędzia nie łączą się z serwisem pogodowym ani nie pobierają bieżących informacji. Model może też zrezygnować z użycia narzędzia, zwrócić pustą odpowiedź lub podać niedokładną odpowiedź końcową, dlatego porównaj ją z wyświetlonym wynikiem działania narzędzia. Żądanie funkcji wypisane jako zwykły tekst nie jest uporządkowanym wywołaniem narzędzia i nie jest wykonywane przez przykłady.

<details>
<summary><strong>🐍 Python</strong></summary>

**Wymagania wstępne:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Uruchom:**
```bash
python foundry-local-tool-calling.py
```

> **Rozwiązywanie problemów:** W systemie Windows, jeśli przekierowanie wyjścia powoduje błąd `UnicodeEncodeError`, uruchom `$env:PYTHONIOENCODING = "utf-8"` w PowerShell przed rozpoczęciem przykładu.

**Oczekiwane wyjście:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Omówienie kodu** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**Wymagania wstępne:**
```bash
cd javascript
npm install
```

**Uruchom:**
```bash
node foundry-local-tool-calling.mjs
```

**Oczekiwane wyjście:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Omówienie kodu** (`javascript/foundry-local-tool-calling.mjs`):

Zestaw SDK Foundry Local ładuje model i uruchamia usługę lokalną. Przykład przekazuje `model.id` jako `modelId` do funkcji pomocniczej, która używa zestawu SDK OpenAI do wysłania wiadomości i definicji narzędzi:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Pozostała część przykładu sprawdza `assistantMessage.tool_calls`, uruchamia każdą żądaną funkcję lokalną i odsyła wyniki do modelu. Dane wyjściowe różnią się zależnie od modelu i uruchomienia; zweryfikuj odpowiedź końcową na podstawie wyniku działania narzędzia.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Wymagania wstępne:**
```bash
cd csharp
dotnet restore
```

**Uruchom:**
```bash
dotnet run toolcall
```

**Oczekiwane wyjście:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Omówienie kodu** (`csharp/ToolCalling.cs`):

C# używa funkcji pomocniczej `ChatTool.CreateFunctionTool` do definiowania narzędzi:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### Ćwiczenie 4 — przebieg rozmowy z wywoływaniem narzędzi

Zrozumienie struktury wiadomości ma kluczowe znaczenie. Oto pełny przebieg, pokazujący tablicę `messages` na każdym etapie:

**Etap 1 — żądanie początkowe:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Etap 2 — model odpowiada za pomocą tool_calls (a nie treści):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**Etap 3 — dodajesz wiadomość asystenta ORAZ wynik działania narzędzia:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**Etap 4 — model tworzy odpowiedź końcową na podstawie wyniku działania narzędzia.**

> **Ważne:** Wartość `tool_call_id` w wiadomości narzędzia musi odpowiadać wartości `id` z wywołania narzędzia. Dzięki temu model może powiązać wyniki z żądaniami.

---

### Ćwiczenie 5 — wiele wywołań narzędzi

Model może zażądać kilku wywołań narzędzi w jednej odpowiedzi. Spróbuj zmienić wiadomość użytkownika tak, aby wywołać wiele narzędzi:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

Model może zwrócić dwa wywołania `tool_calls` — jedno dla `get_weather` i jedno dla `get_population`. Przykład obsługuje wiele wywołań, iterując po nich, ale model może wybrać mniej wywołań lub odpowiedzieć bezpośrednio.

> **Wypróbuj:** Zmień wiadomość użytkownika i ponownie uruchom przykład. Czy model wywołuje oba narzędzia?

---

### Ćwiczenie 6 — dodaj własne narzędzie

Rozbuduj jeden z przykładów o nowe narzędzie. Możesz na przykład dodać narzędzie `get_time` :

1. Zdefiniuj schemat narzędzia:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. Dodaj logikę wykonania:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Dodaj narzędzie do tablicy `tools` i przetestuj za pomocą pytania: „Która jest godzina w Tokio?”

> **Wyzwanie:** Dodaj narzędzie wykonujące obliczenia, na przykład `convert_temperature` do przeliczania stopni Celsjusza i Fahrenheita. Przetestuj je pytaniem: „Przelicz 100°F na stopnie Celsjusza”.

---

### Ćwiczenie 7 — porównaj lokalnych klientów wywołujących narzędzia

Przykłady w Pythonie i JavaScript używają zestawu SDK OpenAI wraz z lokalnym punktem końcowym REST Foundry Local. Zestaw SDK Foundry Local udostępnia również natywne API sesji, które nie wymaga klienta HTTP.

Porównaj pętlę żądań i wyników działania narzędzi z przykładu z przykładem JavaScript w [Wywoływanie narzędzi za pomocą Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). W obu podejściach aplikacja obsługuje żądaną funkcję i zwraca jej wynik modelowi.

---

### Ćwiczenie 8 — zrozumienie tool_choice

Parametr `tool_choice` określa, w jaki sposób model powinien korzystać z narzędzi:

| Wartość | Działanie |
|-------|-----------|
| `"auto"` | Model decyduje, czy wywołać narzędzie (domyślnie) |
| `"none"` | Model nie wywoła żadnych narzędzi, nawet jeśli zostały udostępnione |
| `"required"` | Zażądaj co najmniej jednego wywołania narzędzia (najlepszy możliwy wysiłek) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Zażądaj wywołania wskazanego narzędzia (najlepszy możliwy wysiłek) |

Wypróbuj każdą opcję w przykładzie w Pythonie:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Uwaga:** Obsługa zależy od modelu. Opcje `"required"` oraz nazwana funkcja są obsługiwane w miarę możliwości, dlatego przed ich przetworzeniem zawsze sprawdzaj odpowiedź pod kątem wywołań narzędzi.

---

## Częste problemy

| Problem | Rozwiązanie |
|---------|----------|
| Model nigdy nie wywołuje narzędzi | Sprawdź, czy model obsługuje wywoływanie narzędzi, i wypróbuj prompt wymagający jednego ze zdefiniowanych narzędzi. |
| `tool_call_id` niezgodność | Zawsze używaj wartości `id` z odpowiedzi zawierającej wywołanie narzędzia, a nie wartości zakodowanej na stałe |
| Model zwraca nieprawidłowy JSON w `arguments` | Mniejsze modele czasami generują nieprawidłowy JSON. Użyj bloku try `JSON.parse()` catch/do obsługi błędów |
| Model wywołuje nieistniejące narzędzie | Dodaj domyślną obsługę w funkcji `execute_tool` function |
| Nieskończona pętla wywoływania narzędzi | Ustaw maksymalną liczbę rund (np. 5) aby zapobiec niekończącym się pętlom |

---

## Najważniejsze wnioski

1. **Wywoływanie narzędzi** pozwala modelom żądać wykonania funkcji zamiast zgadywać odpowiedzi
2. Model **nigdy nie wykonuje kodu**; to Twoja aplikacja decyduje, co uruchomić
3. Narzędzia definiuje się jako obiekty **JSON Schema** zgodne z formatem wywoływania funkcji OpenAI
4. Rozmowa wykorzystuje **wieloetapowy wzorzec**: użytkownik, następnie asystent (tool_calls), następnie narzędzie (wyniki), a następnie asystent (odpowiedź końcowa)
5. Zawsze sprawdzaj, czy wybrany **model i wariant obsługują wywoływanie narzędzi**.
6. Używaj lokalnego punktu końcowego zgodnego z OpenAI albo natywnego API sesji zestawu SDK do wysyłania żądań wywołania narzędzi

---

Przejdź dalej do [Część 12: Tworzenie interfejsu internetowego dla Zava Creative Writer](part12-zava-ui.md) aby dodać do wieloagentowego potoku interfejs przeglądarkowy z przesyłaniem strumieniowym w czasie rzeczywistym.

---

[← Część 10: Modele niestandardowe](part10-custom-models.md) | [Część 12: Interfejs Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->