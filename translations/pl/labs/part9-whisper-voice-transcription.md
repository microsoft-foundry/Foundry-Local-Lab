![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Część 9: Transkrypcja mowy za pomocą Whisper i Foundry Local

> **Cel:** Użyj lokalnego modelu Whisper, aby przekształcić nagranie audio w tekst, a następnie porównaj transkrypcję z tym, co zostało powiedziane.

## Omówienie

We wcześniejszych ćwiczeniach wysyłano tekst do modelu konwersacyjnego. Tutaj zamiast tego użyjesz modelu zamieniającego mowę na tekst: przyjmuje nagranie i zwraca rozpoznane słowa.

Przykłady w Pythonie, JavaScripcie i C# ładują `whisper-medium` przez Foundry Local i transkrybują pliki na Twoim urządzeniu. Przy pierwszym uruchomieniu może być potrzebne połączenie z internetem, aby pobrać zależności SDK i model.

---

## Cele nauki

Po ukończeniu tego ćwiczenia będziesz umieć:

- Wyjaśnić różnicę między generowaniem tekstu w czacie a zamianą mowy na tekst.
- Przygotować model audio i uruchomić przykładową transkrypcję w wybranym języku.
- Porównać transkrypcję z nagraniem źródłowym i wskazać błędy rozpoznawania.
- Opisać różne podejścia do obsługi długich nagrań stosowane w przykładach.

---

## Wymagania wstępne

Ukończ [Część 2: Dogłębne omówienie Foundry Local SDK](part2-foundry-local-sdk.md) oraz [Część 3: SDK i interfejsy API](part3-sdk-and-apis.md). Wybierz ścieżkę dla jednego języka i upewnij się, że na urządzeniu jest wystarczająco dużo miejsca na model.

| Ścieżka | Środowisko uruchomieniowe | Przykład |
|-------|---------|--------|
| Python | Python 3.11–3.14 zgodnie z wymaganiami warsztatów | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 lub nowszy | `javascript/foundry-local-whisper.mjs` |
| C# | SDK .NET 10 | `csharp/WhisperTranscription.cs` |

> **Uwaga:** Dostępność modelu, rozmiar pobieranych danych i zgodny sprzęt mogą się różnić. Przykłady żądają `whisper-medium` aliasu; SDK wybiera dostępny wariant. Przykład w C# wykrywa także dostawców wykonawczych i w razie potrzeby ich rejestruje.

---

## Jak działa transkrypcja

Wyobraź sobie model jako słuchacza, który robi notatki. Nagranie trafia do modelu mowy, który tworzy transkrypcję tekstową. W przeciwieństwie do przykładów czatu zadanie to nie rozpoczyna się od wiadomości użytkownika skierowanej do modelu konwersacyjnego.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Przykłady tworzą element audio na podstawie ścieżki pliku i wysyłają go do natywnego `AudioSession`. Wszystkie trzy zlecają transkrypcję w języku angielskim. Przykład w C# wewnętrznie przetwarza strumieniowe segmenty mowy, a następnie wyświetla ukończoną transkrypcję dla każdego pliku lub fragmentu.

| Krok | Przykład w Pythonie | Przykład w JavaScripcie | Przykład w C# — |
|------|---------------|-------------------|-----------|
| Wybór modelu | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Przygotowanie | `model.download()` i `model.load()` | `model.download()` i `model.load()` | `model.DownloadAsync()` i `model.LoadAsync()` |
| Transkrypcja | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Odczyt tekstu | `transcription_text(response)` wyodrębnia tekst z elementów odpowiedzi | Znajdź `speechResult` element i odczytaj `result.text` | Przykład łączy `SpeechSegmentItem.Text` wartości |

> **Uwaga:** [Wskazówki dotyczące audio w Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) pokazują natywne sesje audio i elementy audio. Przykład w Pythonie obsługuje również tekst wewnątrz `MessageItem` odpowiedzi.

---

## Ćwiczenie 1 — Przygotowanie audio

Możesz użyć własnego krótkiego nagrania WAV lub wygenerować sześć nagrań Zava na potrzeby warsztatów. Generator korzysta z `pyttsx3` oraz zainstalowanego systemowego głosu syntezatora mowy; udokumentowana konfiguracja dla systemu Windows używa SAPI5. Głos i charakterystyka dźwięku zależą od komputera.

W katalogu głównym repozytorium utwórz środowisko Pythona i wygeneruj pliki. Jeśli masz już odpowiedni plik WAV, możesz pominąć ten krok.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Rozwiązywanie problemów:** Wymagany jest działający systemowy mechanizm syntezy mowy i głos. Jeśli generowanie się nie powiedzie, użyj własnego krótkiego pliku PCM WAV. Generator pomija istniejące pliki przykładowe, które nie są puste.

Pliki są zapisywane w `samples/audio/`:

| Plik | Scenariusz |
|------|----------|
| `zava-customer-inquiry.wav` | Pytanie dotyczące wiertarki akumulatorowej |
| `zava-product-review.wav` | Recenzja farby do wnętrz |
| `zava-support-call.wav` | Prośba o pomoc dotycząca skrzyni narzędziowej |
| `zava-project-planning.wav` | Planowanie budowy tarasu |
| `zava-workshop-setup.wav` | Opis warsztatu |
| `zava-full-project-walkthrough.wav` | Dłuższy opis prac remontowych |

Oczekiwany tekst znajduje się w `samples/audio/generate_samples.py`. Miej go pod ręką, aby sprawdzić, co usłyszał model.

### Poznaj swój plik WAV

Plik WAV to kontener audio. **PCM** to jeden ze sposobów przechowywania w nim nieskompresowanego dźwięku. Częstotliwość **próbkowania** to liczba pomiarów dźwięku na sekundę: 16 kHz oznacza 16 000 pomiarów na sekundę. **Mono** oznacza jeden kanał audio.

Na początek wypróbuj krótkie, wyraźnie wypowiedziane nagranie WAV w formacie PCM, mono, 16-bitowym i 16 kHz. To praktyczne dane wejściowe do testów, ale nie gwarancja zgodności ani dokładności. Przykłady nie zmieniają jawnie częstotliwości próbkowania wejścia. Python odczytuje pliki PCM WAV za pomocą standardowego modułu `wave` . JavaScript i C# odczytują fragmenty RIFF pliku WAV, aby znaleźć jego format i dane audio, również wtedy, gdy obecne są dodatkowe fragmenty.

Właściwości pliku PCM WAV możesz sprawdzić za pomocą standardowego modułu Pythona `wave` . W katalogu głównym repozytorium zastąp przykładową ścieżkę ścieżką do swojego pliku, jeśli to konieczne:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

To samo polecenie działa w PowerShellu; ukośniki w ciągu znaków Pythona pozostaw w kierunku do przodu. Próbka 16-bitowa ma szerokość dwóch bajtów. To sprawdzenie podaje podstawowe właściwości; nie gwarantuje, że model zaakceptuje dźwięk ani że poprawnie go transkrybuje. Jeśli `wave` nie może otworzyć nagrania, wyeksportuj zgodny plik PCM WAV i spróbuj ponownie.

---

## Ćwiczenie 2 — Uruchomienie przykładu

Każdy przykład przyjmuje ścieżkę do jednego pliku. Jeśli nie podasz ścieżki, wyszukuje wszystkie pliki `zava-*.wav` w katalogu `samples/audio/`. Zacznij od krótkiego nagrania, aby sprawdzić wynik przed wypróbowaniem dłuższego.

### Python

Zainstaluj wymagania w wybranym środowisku Pythona, a następnie uruchom przykład z katalogu głównego repozytorium:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

W PowerShellu odpowiednie ścieżki zawierają ukośniki odwrotne:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Program pobiera model, jeśli nie ma go w pamięci podręcznej, ładuje go, wyświetla rozpoznany tekst i zamyka sesję audio. W przypadku plików dłuższych niż 30 sekund tworzy tymczasowe fragmenty PCM WAV i łączy ich transkrypcje. Po wyjściu z kontekstu fragmentów usuwa katalog tymczasowy, a model zwalnia i menedżera zamyka w bloku `finally` .

### JavaScript

Zainstaluj zależności z katalogu JavaScript, a następnie uruchom przykład z katalogu głównego repozytorium:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

W PowerShellu użyj tych samych poleceń, dodając `javascript\foundry-local-whisper.mjs` oraz `samples\audio\zava-customer-inquiry.wav` do ostatniego polecenia.

Przykład tworzy `AudioSession`, ustawia język żądania na `"en"`i wyświetla tekst elementu `speechResult` . Zwalnia sesję i menedżera oraz odłącza model w `finally`; nie uruchamia usługi internetowej.

### C#

Uruchom istniejący projekt z katalogu głównego repozytorium. `whisper` wybiera to ćwiczenie w routerze poleceń projektu:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Odpowiednia ścieżka w PowerShellu to:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Przykład tworzy natywny element `AudioSession`, ustawia język na `"en"` za pomocą `RequestOptions`i włącza przesyłanie strumieniowe. Zbiera tekst z `SpeechSegmentItem` przed wyświetleniem transkrypcji. Po pomyślnym przetworzeniu sesja zostaje zwolniona, a model odłączony.

> **Rozwiązywanie problemów:** Jeśli modelu brakuje w katalogu lub nie można go załadować, sprawdź urządzenie, środowisko uruchomieniowe, ilość miejsca na dysku i instalację Foundry Local. Pierwsze pobranie modelu może potrwać kilka minut.

---

## Ćwiczenie 3 — Prześledź kod

Prześledź teraz drogę od wyboru modelu do transkrypcji. Poniższe fragmenty pochodzą z istniejących przykładów i nie są samodzielnymi programami; aby uwzględnić konfigurację i sprzątanie po wykonaniu, uruchom pliki z ćwiczenia 2.

### Zacznij od modelu

W Pythonie alias to przyjazna nazwa używana do znalezienia modelu w katalogu:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Kompletny przykład sprawdza, czy model jest dostępny, pobiera go w razie potrzeby i ładuje. Dzięki temu model jest gotowy do użycia w sesji audio.

### Dodaj żądanie

Przykład w Pythonie przedstawia nagranie lub jego fragment jako element audio. Ten fragment kodu korzysta z wybranego `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` wskazuje plik do transkrypcji. Pełny przykład tworzy żądanie i zamyka je za pomocą menedżera kontekstu, jak pokazano dalej.

### Przetwórz żądanie

Sesja obsługuje operację transkrypcji. Menedżer kontekstu `audio_chunks()` udostępnia oryginalną ścieżkę w przypadku krótkiego pliku albo ścieżki do tymczasowych fragmentów w przypadku dłuższego; menedżery kontekstu żądania i odpowiedzi zwalniają używane zasoby po zakończeniu pracy:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Opcje sesji zlecają transkrypcję w języku angielskim. Funkcja pomocnicza odczytuje ramki WAV za pomocą `wave` i usuwa katalog tymczasowy po wyjściu z kontekstu, również w razie wyjątku. Funkcja pomocnicza w przykładzie łączy tekst z `transcription_text()` oraz `SpeechResultItem` odpowiedzi, a także `TextItem` części znajdujących się wewnątrz `TextItem` . Zgłasza błąd, jeśli nie zwrócono żadnych elementów tekstu transkrypcji. `MessageItem`—

### Porównaj sesję JavaScript

Przykład w JavaScripcie również korzysta z natywnej sesji. Ten fragment zakłada, że zaimportowano `AudioSession`, `Request`oraz `Item` i że model został już załadowany:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

Element `audioPath` wskazuje oryginalny krótki plik WAV lub jeden z tymczasowych fragmentów w przypadku dłuższego nagrania. Pełny przykład tworzy jedną sesję i ponownie używa jej dla każdego pliku lub fragmentu.

### Porównaj sesję w C# —

Przykład w C# również korzysta z natywnej sesji, ale żąda wyników strumieniowych. Funkcja pomocnicza zbiera każdy segment w transkrypcję, zamiast wyświetlać segmenty w miarę ich napływania. Ten fragment zakłada, że sesja została już utworzona i włączono przesyłanie strumieniowe:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

Pełna funkcja pomocnicza zwraca `transcript.ToString()`. Zwolnienie elementów odpowiedzi, odpowiedzi końcowej i sesji usuwa powiązane z nimi zasoby.

---

## Ćwiczenie 4 — Porównaj krótkie i długie nagrania

Najpierw porównaj krótką transkrypcję z tekstem w generatorze. Zwróć szczególną uwagę na nazwy produktów, liczby i terminy techniczne. Wyniki modelu mogą się różnić, więc wiarygodnie brzmiąca transkrypcja nie musi być poprawna.

W teście w systemie Windows x64 z użyciem JavaScript SDK 2.5.0 krótkie nagranie zostało przepisane, ale nazwy produktów rozpoznano błędnie; czas trwania nagrania nie został zwrócony. Wyświetlany przez przykład czas to czas przetwarzania, a nie długość nagrania.

Następnie wypróbuj dłuższe nagranie i zwróć uwagę na różnice między implementacjami:

| Ścieżka | Podejście do długich nagrań zastosowane w repozytorium |
|-------|---------------------------------------|
| Python | Używa `wave` do odczytu ramek PCM WAV, zapisuje tymczasowe fragmenty dla plików dłuższych niż 30 sekund i łączy ich transkrypcje. |
| JavaScript | Odnajduje fragmenty formatu i danych w pliku PCM WAV, zapisuje tymczasowe fragmenty dla plików dłuższych niż 30 sekund i łączy ich transkrypcje. |
| C# | Odnajduje fragmenty formatu i danych w pliku PCM WAV, a następnie używa tymczasowych fragmentów 30-sekundowych i łączy wyniki. |

> **Ważne:** Podział na fragmenty nie gwarantuje kompletnej transkrypcji. W teście w systemie Windows x64 przykłady w Pythonie i JavaScripcie `whisper-medium` dotarły do końca długiego nagrania, ale pominęły w jego środku znaczne fragmenty. Porównanie 15-sekundowe odzyskało więcej treści z tego nagrania, ale w dwóch innych pominęło więcej słów. Sprawdź całą transkrypcję, porównując ją z nagraniem źródłowym, a nie tylko jej początek i koniec. Wyniki mogą się różnić w zależności od modelu i urządzenia.

Mechanizmy dzielenia na fragmenty w JavaScripcie i C# obsługują nieskompresowane pliki PCM WAV z próbkami 8-, 16-, 24- lub 32-bitowymi; odrzucają nieprawidłowe lub nieobsługiwane formaty. Obsługa skompresowanego dźwięku, MP3 i M4A nie jest potwierdzona w tych przykładach z repozytorium. Wszystkie trzy przykłady usuwają tymczasowe pliki fragmentów po przetworzeniu, również wtedy, gdy transkrypcja się nie powiedzie. Przetwarzaj tylko nagrania, do których masz odpowiednie uprawnienia.

### Wypróbuj przykłady przetwarzania wsadowego

Gdy krótki plik działa, uruchom wybrany przykład **bez argumentu z plikiem** z katalogu głównego repozytorium. Wyszuka on wszystkie pliki `zava-*.wav` , w tym dłuższe nagranie, jeśli jest dostępne:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

W PowerShellu użyj `python python\foundry-local-whisper.py` lub `node javascript\foundry-local-whisper.mjs`; polecenie C# jest takie samo. Wykonanie tych poleceń może zająć dużo czasu: uruchom tylko ścieżkę, którą chcesz wypróbować.

### Porównaj z tym, co usłyszałeś

1. Wybierz krótkie nagranie i znajdź jego `text` w `samples/audio/generate_samples.py`. Czytaj tekst źródłowy, słuchając nagrania.
2. Porównaj transkrypcję z tym tekstem. Zwróć uwagę na jedną nazwę produktu, liczbę lub termin techniczny, które model poprawnie rozpoznał, oraz jeden, którego nie rozpoznał. Jeśli nie ma błędów, wypróbuj inne nagranie.
3. Jeśli skonfigurowano ścieżkę dla innego języka, uruchom **ten sam plik WAV** z jej użyciem i porównaj pominięcia oraz sformułowania. Różnice mogą wynikać ze ścieżki żądania lub wariantu modelu; to ćwiczenie obserwacyjne, a nie test równoważności.
4. Opcjonalnie wykonaj transkrypcję `zava-full-project-walkthrough.wav` jawnie. Obserwuj komunikaty o fragmentach na wybranej ścieżce, a następnie porównaj początek, pozorną granicę i koniec z oryginałem. Jeśli przetwarzanie się nie powiedzie, zatrzymaj się i zbadaj problem; pomyślny wynik nie dowodzi, że całość została przetworzona.

> **Wskazówka:** Fragment to krótka część nagrania. Wszystkie trzy przykłady dzielą długie nagrania na stałych granicach co 30 sekund, a nie na granicach zdań, dlatego słowa lub kontekst w pobliżu podziału mogą zostać pominięte albo zmienione.

### Pytania do rozważenia

1. Które słowa model usłyszał niepoprawnie i jak możesz to sprawdzić?
2. Jakie informacje mogą zostać utracone, gdy zdanie przekracza granicę fragmentu?
3. Dlaczego transkrypcja może wymagać weryfikacji przez człowieka, zanim zostanie udostępniona?

---

## Ćwiczenie 5 — Eksperymentowanie i rozwiązywanie problemów

Wprowadź niewielką zmianę w danych wejściowych i obserwuj wynik. Ciche pomieszczenie, wyraźna mowa i krótkie nagranie ułatwiają ocenę, czy potok działa poprawnie.

1. **Nagraj krótkie zdanie:** Zapisz plik PCM WAV za pomocą używanego narzędzia do nagrywania, sprawdź jego właściwości tak jak w Ćwiczeniu 1 i przekaż jego ścieżkę do jednego z przykładów. Porównaj transkrypcję ze swoim zdaniem.
2. **Zmień temat:** Wypróbuj inny przykład Zava lub własne nagranie, do którego masz uprawnienia. Sprawdź, czy nazwy i liczby są niezawodnie rozpoznawane.
3. **Użyj tekstu w zadaniu czatu:** Po sprawdzeniu transkrypcji pod kątem błędów wklej jej krótki fragment do przykładu czatu z Części 3 i poproś o podsumowanie. Porównaj podsumowanie z transkrypcją; mogą pojawić się w nim dodatkowe błędy.

Jeśli wynik nie jest zgodny z oczekiwaniami, wykorzystaj objaw, aby ustalić następny krok:

| Objaw | Co sprawdzić |
|---------|---------------|
| Nie znaleziono pliku lub brak próbek | Uruchom polecenie z katalogu głównego repozytorium, sprawdź ścieżkę i rozszerzenie albo wygeneruj przykładowe pliki WAV w Ćwiczeniu 1. |
| Nie można pobrać ani załadować modelu | Sprawdź połączenie internetowe potrzebne do pierwszego pobrania, dostępną ilość miejsca na dysku, wersję środowiska uruchomieniowego i obsługę urządzenia. Wyjście C# # informuje również o stanie konfiguracji dostawcy wykonania. |
| Nie można odczytać ani podzielić pliku WAV na fragmenty | Sprawdź jego format i czas trwania; wyeksportuj nieskompresowany plik PCM WAV i spróbuj ponownie. |
| Pusta lub niedokładna transkrypcja | Wypróbuj krótkie, wyraźne nagranie w języku angielskim, sprawdź ustawienie języka i porównaj wynik z oryginałem. Python zgłasza błąd, jeśli odpowiedź nie zawiera elementów tekstu transkrypcji. |
| Długi wynik wydaje się niekompletny | Porównaj całą transkrypcję ze źródłem. Wypróbuj krótsze nagrania lub przygotowane ręcznie krótsze fragmenty, a następnie również sprawdź te wyniki; krótsze fragmenty nie gwarantują kompletności. |

---

## Najważniejsze wnioski

Przejdziesz od tekstowego promptu do danych audio, zachowując lokalne wykonywanie inferencji. Katalog nadal pomaga znaleźć i załadować model, ale transkrypcja korzysta z interfejsów API przeznaczonych do audio.

Przykłady w repozytorium korzystają z różnych ścieżek obsługi żądań audio i różnych metod przetwarzania długich plików. Porównuj ich wyniki, zamiast zakładać równoważną dokładność lub kompletność.

| Pojęcie | Co warto zapamiętać |
|---------|------------------|
| Przygotowanie modelu | Wybierz, pobierz w razie potrzeby i załaduj `whisper-medium`. |
| Język | Wszystkie trzy przykłady żądają języka angielskiego. Zawsze sprawdzaj wynik. |
| Obsługa audio | Wszystkie trzy dzielą dłuższe pliki PCM WAV na fragmenty; Python używa `wave`, natomiast JavaScript i C# # lokalizują fragmenty formatu RIFF i dane. |
| Weryfikacja | Nie ustalono równoważności wyników dla długiego audio ani dokładności transkrypcji. |

---

## Materiały

- [Microsoft Learn: transkrypcja plików audio za pomocą Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: integracja z zestawami SDK inferencji](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Zestaw SDK Foundry Local dla Pythona](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Następny krok

Przejdź dalej do [Części 10: Korzystanie z modeli niestandardowych lub modeli Hugging Face](part10-custom-models.md) aby dowiedzieć się, jak dodać inny model do Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->