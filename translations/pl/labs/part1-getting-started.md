# Część 1: Wprowadzenie do Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Czym jest Foundry Local?

[Foundry Local](https://foundrylocal.ai) pozwala uruchamiać modele AI **bezpośrednio na komputerze**, bez subskrypcji platformy Azure. Połączenie z internetem jest potrzebne do początkowego pobrania modeli i dostawców środowiska wykonawczego; po skonfigurowaniu wnioskowanie odbywa się lokalnie. Usługa:

- **Pobiera i uruchamia modele lokalnie** z automatyczną optymalizacją pod kątem sprzętu (GPU, CPU lub NPU)
- **Udostępnia interfejs API zgodny z OpenAI** dzięki czemu możesz korzystać ze znanych zestawów SDK i narzędzi
- **Nie wymaga subskrypcji platformy Azure** ani rejestracji — wystarczy zainstalować i zacząć tworzyć

Możesz wyobrazić sobie tę usługę jako własną prywatną AI, działającą w całości na Twoim komputerze.

## Cele edukacyjne

Po ukończeniu tego laboratorium będziesz umieć:

- Zainstalować interfejs CLI Foundry Local w swoim systemie operacyjnym
- Zrozumieć, czym są aliasy modeli i jak działają
- Pobrać i uruchomić pierwszy lokalny model AI
- Wysłać wiadomość czatu do lokalnego modelu z wiersza poleceń
- Zrozumieć różnicę między lokalnymi modelami AI a modelami hostowanymi w chmurze

---

## Wymagania wstępne

### Wymagania systemowe

| Wymaganie | Minimum | Zalecane |
|-------------|---------|-------------|
| **Pamięć RAM** | Zależy od modelu | Co najmniej 8 GB na potrzeby przykładów z warsztatów |
| **Miejsce na dysku** | Zależy od modelu i dostawcy środowiska wykonawczego | 10 GB wolnego miejsca na pliki pobierane podczas warsztatów |
| **CPU / GPU / NPU** | Obsługiwane urządzenie i dostawca środowiska wykonawczego | Zapoznaj się z [wskazówkami dotyczącymi sprzętu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) dla Twojego urządzenia |
| **System operacyjny** | Windows, macOS na komputerach z układami Apple silicon lub obsługiwany system Linux | Zobacz [informacje o platformach](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Uwaga:** Alias wybiera wariant dostępny dla Twojego sprzętu. Dostępność dostawców CPU, GPU i NPU zależy od urządzenia, sterowników i modelu.

### Instalowanie interfejsu CLI Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Zobacz [wydania Foundry Local](https://github.com/microsoft/Foundry-Local/releases) aby sprawdzić dostępne pakiety dla systemu Linux i wymagania dotyczące platformy.

Sprawdź, czy instalacja się powiodła:
```bash
foundry --version
```

---

## Ćwiczenia laboratoryjne

### Ćwiczenie 1: przegląd dostępnych modeli

Foundry Local zawiera katalog wstępnie zoptymalizowanych modeli open source. Wyświetl ich listę:

```bash
foundry model list
```

Katalog zawiera modele czatu, takie jak `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` i `qwen3-0.6b`, oraz modele mowy, takie jak `whisper-base` i `whisper-large-v3-turbo`. Dostępność, rozmiar pobieranych plików i obsługiwane funkcje różnią się w zależności od wariantu modelu. Użyj `foundry model info <alias>` i `foundry model list --variants` , aby wyświetlić aktualny katalog.

> **Czym jest alias modelu?** Alias, taki jak `phi-3.5-mini` to krótka nazwa modelu. Foundry Local wybiera wariant dostępny dla Twojego sprzętu; jeśli potrzebujesz konkretnego urządzenia, podaj identyfikator wariantu.

### Ćwiczenie 2: uruchomienie pierwszego modelu

Pobierz model i rozpocznij interaktywną rozmowę:

```bash
foundry run phi-3.5-mini
```

Przy pierwszym uruchomieniu Foundry Local:
1. Wykryje Twój sprzęt
2. Pobierze optymalny wariant modelu (może to potrwać kilka minut)
3. Załaduje model do pamięci
4. Uruchomi interaktywną sesję czatu

Spróbuj zadać mu kilka pytań:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Wpisz `exit` lub naciśnij `Ctrl+C` aby zakończyć.

### Ćwiczenie 3: wstępne pobranie modelu

Jeśli chcesz pobrać model bez rozpoczynania czatu:

```bash
foundry model download phi-3.5-mini
```

Sprawdź, które modele zostały już pobrane na Twój komputer:

```bash
foundry cache list
```

### Ćwiczenie 4: poznaj architekturę

SDK może wykonywać wnioskowanie w Twojej aplikacji lub udostępniać opcjonalną **lokalną usługę HTTP** z interfejsem REST API zgodnym z OpenAI. W przykładach z tego warsztatu, które korzystają z usługi:

1. Uruchom usługę lokalną, jeśli klient wymaga dostępu przez HTTP.
2. Wykryj jej punkt końcowy zamiast zakładać konkretny port. Użyj `foundry server status` w przypadku usługi CLI albo informacji o punkcie końcowym dostępnych w SDK dla usługi zarządzanej przez SDK.
3. Użyj zgodnej biblioteki klienta, aby wysyłać żądania do tego punktu końcowego.

![Architektura Foundry Local](../../../translated_images/pl/part1-architecture.f6887b84d23f9e1d.webp)

> **Ważne:** Usługa lokalna może korzystać z dynamicznego portu lub portu skonfigurowanego. Przed wysłaniem żądań sprawdź jej aktualny punkt końcowy; nie zakładaj, że przykładowy port będzie taki sam na Twoim komputerze.

---

## Najważniejsze informacje

| Pojęcie | Czego się dowiedziałeś |
|---------|------------------|
| AI na urządzeniu | Wnioskowanie odbywa się na Twoim urządzeniu; początkowe pobranie modeli i dostawców wymaga dostępu do internetu |
| Aliasy modeli | Aliasy takie jak `phi-3.5-mini` automatycznie wybierają najlepszy wariant dla Twojego sprzętu |
| Porty usług | Sprawdź punkt końcowy usługi, zamiast zakładać konkretny port |
| CLI i SDK | Skorzystaj z interfejsu CLI (`foundry run`) lub SDK; usługa HTTP SDK jest opcjonalna |

---

## Następne kroki

Przejdź do [Część 2: szczegółowe omówienie SDK Foundry Local](part2-foundry-local-sdk.md) aby opanować interfejs API SDK do programowego zarządzania modelami, usługami i buforowaniem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->