![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Część 3: Korzystanie z zestawu SDK Foundry Local z OpenAI

> **Cel:** Połącz się z modelem lokalnym i obserwuj odpowiedź przesyłaną strumieniowo.

## Omówienie

W części 2 dowiesz się, jak zestaw SDK Foundry Local przygotowuje model. W tym laboratorium zadasz mu pytanie za pośrednictwem natywnej sesji lub klienta zgodnego z OpenAI.

Zestaw SDK zarządza **płaszczyzną sterowania**: wyszukiwaniem, pobieraniem i ładowaniem modelu. W przypadku **płaszczyzny danych**, klient OpenAI może wysłać żądanie czatu do opcjonalnej lokalnej usługi internetowej, a natywna sesja działa w procesie. Wybierz Python, JavaScript lub C#.

![Architektura zestawu SDK](../../../translated_images/pl/part3-sdk-architecture.9925e51f20a277e5.webp)

## Cele edukacyjne

Po zakończeniu tego laboratorium będziesz umieć:

- Przygotować model za pomocą zestawu SDK Foundry Local.
- Opisać opcjonalną usługę internetową i jej lokalny adres URL.
- Wysłać żądanie ukończenia czatu za pomocą natywnej sesji lub klienta zestawu SDK OpenAI.
- Wyjaśnić różnicę między przesyłaniem strumieniowym a otrzymaniem pełnej odpowiedzi.
- Porównać natywny czat działający w procesie z obsługą HTTP zgodną z OpenAI.

---

## Wymagania wstępne

Ukończ [część 1](part1-getting-started.md) i [część 2](part2-foundry-local-sdk.md). Zainstaluj Python 3.11–3.14, Node.js 22 lub nowszy albo zestaw SDK .NET 10 dla wybranej ścieżki. Zakres wersji Pythona obejmuje również zależność Agent Framework wymaganą przez zależności warsztatu.

Projekt C# jest przeznaczony dla platformy .NET 10. Zobacz [cykl życia platformy .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Przy pierwszym pobieraniu pakietów i modeli potrzebny jest dostęp do internetu. Dostępność modeli i obsługa sprzętu są różne; użyj `foundry model list` aby zobaczyć aliasy dostępne na Twoim urządzeniu.

---

## Ćwiczenia laboratoryjne

### Ćwiczenie 1: Konfiguracja środowiska

Użyj manifestu zależności dostarczonego z wybranym przykładem. Dzięki temu zainstalowane API i przykład będą ze sobą zgodne, zamiast łączyć różne generacje zestawu SDK.

<details>
<summary><b>🐍 Python</b></summary>

W katalogu głównym repozytorium utwórz i aktywuj środowisko wirtualne:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

W systemie macOS lub Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Bieżący pakiet Foundry to `foundry-local-sdk`, importowany jako `foundry_local_sdk`; `openai` udostępnia klienta. Stare interfejsy API `foundry_local` import i `FoundryLocalManager(alias)` bootstrap to starsze interfejsy API. Zobacz [przewodnik migracji](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Projekt instaluje `foundry-local-sdk` i `openai`. Jego `package.json` określa wersję zestawu SDK: sprawdź ją przed użyciem przykładu z innego wydania.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Projekt korzysta z pakietów NuGet Foundry Local i OpenAI. W przypadku nowego projektu użyj [bieżącej konfiguracji projektu zestawu SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) oraz wskazówek dotyczących dostawcy wykonywania dla danej platformy. Starsze pliki projektu odwołujące się do pakietu `0.9.x` WinML są przestarzałe; nie łącz ich ustawień z bieżącymi instrukcjami zestawu SDK bez przeprowadzenia migracji.

</details>

### Ćwiczenie 2: Uruchomienie przesyłanego strumieniowo czatu

Otwórz kompletny przykład dla wybranej ścieżki i prześledź te kroki przed jego uruchomieniem:

1. **Zainicjuj menedżera** i pobierz model według aliasu z jego katalogu.
2. **Pobierz i załaduj model** tak, aby był gotowy do wnioskowania.
3. **Wybierz ścieżkę żądania:** Python i C# korzystają z lokalnej usługi internetowej i klienta OpenAI. JavaScript tworzy natywną `ChatSession`, więc nie uruchamia usługi internetowej.
4. **Wyślij żądanie ukończenia czatu** za pomocą załadowanego modelu. Wyświetlaj każdą porcję tekstu w miarę jej napływania, a następnie posprzątaj.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Przeczytaj [`foundry-local.py`](../../../python/foundry-local.py), a następnie uruchom z katalogu `python` :

```bash
python foundry-local.py
```

Szukaj `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, oraz `model.download()` / `model.load()`. Po `manager.start_web_service()`, przykład tworzy podstawowy adres URL OpenAI na podstawie `manager.urls[0]`. Klucz API jest symbolem zastępczym dla tego lokalnego punktu końcowego.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Przeczytaj [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), a następnie uruchom z katalogu `javascript` :

```bash
node foundry-local.mjs
```

Menedżer jest wartością zwracaną przez `FoundryLocalManager.create()`. Przykład pobiera i ładuje model za pomocą `manager.catalog`, a następnie tworzy `ChatSession` i `Request`. Jego `for await` pętla wyświetla elementy tekstowe z `processStreamingRequest()`. Sesja, model i menedżer są zwalniane w `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Przeczytaj [`BasicChat.cs`](../../../csharp/BasicChat.cs). Router repozytorium uruchamia ten przykład z katalogu `csharp` :

```bash
dotnet run chat
```

Wykonaj kolejno `CreateAsync`, wyszukiwanie w katalogu, pobieranie i ładowanie, a następnie wywołanie OpenAI `ChatClient` . Inny aktualny przykład znajdziesz w [oficjalnym przykładzie serwera internetowego C# #](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Powinna pojawić się odpowiedź na pytanie dotyczące złotej proporcji. Dokładne brzmienie będzie się różnić. Przy pierwszym uruchomieniu pobieranie modelu lub dostawców wykonywania może zająć trochę czasu; jeśli alias jest niedostępny, wybierz z katalogu inny model czatu.

> **Rozwiązywanie problemów:** Jeśli klient OpenAI nie może się połączyć, sprawdź, czy usługa internetowa została uruchomiona przed odczytaniem jej adresu URL oraz czy klient używa tego adresu z `/v1`. Nie zgaduj portu. Aktualne informacje o konfiguracji i rejestracji dostawców znajdziesz w [oficjalnych przykładach integracji](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

W systemie Windows, jeśli przekierowanie wyjścia Pythona powoduje błąd `UnicodeEncodeError`, ustaw `$env:PYTHONIOENCODING = "utf-8"` w PowerShellu przed uruchomieniem przykładu. Odpowiedzi modelu mogą zawierać znaki spoza domyślnego kodowania terminala.

### Ćwiczenie 3: Eksperymentowanie z promptami

Gdy przykład już działa, zmieniaj po jednej rzeczy i porównuj wyniki:

1. Zmień pytanie użytkownika. Jakich informacji potrzebuje model, aby na nie odpowiedzieć?
2. Dodaj wiadomość systemową opisującą rolę asystenta, a następnie pozostaw to samo pytanie użytkownika.
3. Wypróbuj ukończenie bez przesyłania strumieniowego: klient zwraca całą odpowiedź, zamiast wyświetlać kolejne porcje w miarę ich napływania. Skorzystaj z [przewodnika integracji](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) dla swojego języka i zainstalowanego zestawu SDK.
4. Zmień alias na inny dostępny model czatu. Porównaj czas odpowiedzi i jakość, a nie tylko rozmiar pobierania.

Alias to krótka nazwa używana do wyszukiwania w katalogu; `model.id` identyfikuje wybrany wariant. Klienci HTTP używają tego identyfikatora w żądaniach, a natywna sesja JavaScript jest tworzona na podstawie obiektu modelu.

### Ćwiczenie 4: Wypróbuj natywny czat

Powyższe przykłady w Pythonie i C# korzystają z lokalnego punktu końcowego HTTP. Przykład w JavaScript używa natywnego czatu, który działa w procesie i nie wymaga uruchamiania tego punktu końcowego. Jest to przydatne, gdy aplikacja nie potrzebuje zewnętrznego klienta HTTP.

Interfejsy API różnią się w zależności od generacji zestawu SDK. Pakiet JavaScript w wersji 2.5.0 obsługuje `ChatSession`; jego starszy bezpośredni interfejs `ChatClient` jest przestarzały. Przewodnik [po natywnym czacie](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) pokazuje natywne sesje. Użyj kompletnego przykładu i wersji zależności odpowiadających wybranemu interfejsowi API.

---

## Najważniejsze wnioski

| Pojęcie | Czego się dowiedziałeś |
|---------|------------------|
| Płaszczyzna sterowania | Foundry Local przygotowuje model i zarządza nim. |
| Płaszczyzna danych | Klient wnioskowania wysyła prompt i otrzymuje odpowiedź. |
| Dynamiczny punkt końcowy | Odczytaj adres URL usługi po jej uruchomieniu i użyj go z `/v1`. |
| Przesyłanie strumieniowe | Odpowiedź przychodzi w porcjach zamiast jako jedna kompletna wiadomość. |
| Zgodność | Foundry Local obsługuje interfejsy zgodne z OpenAI; poszczególne funkcje i modele mogą się różnić. |
| Czat natywny | Wnioskowanie w procesie jest alternatywą dla lokalnego klienta HTTP. |

## Materiały

- [Aktualna dokumentacja zestawu SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Przewodnik migracji zestawu SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integracja wnioskowania zgodna z OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Natywne ukończenia czatu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Następne kroki

Przejdź do [Części 4: Tworzenie aplikacji RAG](part4-rag-fundamentals.md) , aby dowiedzieć się, jak ugruntować odpowiedzi lokalnego modelu na podstawie własnych dokumentów.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->