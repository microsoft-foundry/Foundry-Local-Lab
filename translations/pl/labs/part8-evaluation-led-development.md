![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Część 8: Tworzenie oparte na ewaluacji z Foundry Local

> **Cel:** Zbuduj platformę ewaluacyjną, która systematycznie testuje i ocenia agentów AI, wykorzystując ten sam model lokalny zarówno jako testowanego agenta, jak i sędziego, aby móc pewnie iterować nad promptami przed wdrożeniem.

## Dlaczego tworzenie oparte na ewaluacji?

Podczas tworzenia agentów AI stwierdzenie „wygląda całkiem dobrze” nie wystarczy. **Tworzenie oparte na ewaluacji** traktuje wyniki agentów jak kod: najpierw piszesz testy, mierzysz jakość i wdrażasz rozwiązanie dopiero wtedy, gdy wyniki osiągną wymagany próg.

W Zava Creative Writer (Części 7), **agent Editor** pełni już funkcję lekkiego ewaluatora; decyduje o zaakceptowaniu (ACCEPT) lub poprawieniu (REVISE). To laboratorium formalizuje ten wzorzec w postaci powtarzalnej platformy ewaluacyjnej, którą można zastosować do dowolnego agenta lub potoku.

| Problem | Rozwiązanie |
|---------|----------|
| Zmiany promptów po cichu obniżają jakość | **Złoty zbiór danych** wykrywa regresje |
| Błąd polegający na tym, że „działa na jednym przykładzie” | **Wiele przypadków testowych** ujawnia przypadki brzegowe |
| Subiektywna ocena jakości | **Ocena oparta na regułach i LLM-as-judge** dostarcza wartości liczbowych |
| Brak sposobu na porównanie wariantów promptów | **Równoległe przebiegi ewaluacji** z wynikami zbiorczymi |

---

## Kluczowe pojęcia

### 1. Złote zbiory danych

Złoty **zbiór danych** to wyselekcjonowany zestaw przypadków testowych ze znanymi oczekiwanymi wynikami. Każdy przypadek testowy zawiera:

- **Dane wejściowe**: Prompt lub pytanie wysyłane do agenta
- **Oczekiwany wynik**: Treść, którą powinna zawierać poprawna lub wysokiej jakości odpowiedź (słowa kluczowe, struktura, fakty)
- **Kategoria**: Grupowanie na potrzeby raportowania (np. „dokładność faktów”, „ton”, „kompletność”)

### 2. Kontrole oparte na regułach

Szybkie, deterministyczne kontrole, które nie wymagają LLM:

| Kontrola | Co sprawdza |
|-------|--------------|
| **Ograniczenia długości** | Odpowiedź nie jest zbyt krótka (lakoniczna) ani zbyt długa (rozwlekła) |
| **Wymagane słowa kluczowe** | Odpowiedź zawiera oczekiwane terminy lub nazwy |
| **Walidacja formatu** | JSON jest poprawny składniowo, obecne są nagłówki Markdown |
| **Niedozwolona treść** | Brak zmyślonych nazw marek i wzmianek o konkurencji |

### 3. LLM-as-judge

Użyj **tego samego modelu lokalnego** do oceniania jego własnych wyników (lub wyników innego wariantu promptu). Sędzia otrzymuje:

- Oryginalne pytanie
- Odpowiedź agenta
- Kryteria oceny

I zwraca ustrukturyzowaną ocenę. Odzwierciedla to wzorzec agenta Editor z Części 7, ale stosuje go systematycznie do całego zestawu testów.

### 4. Pętla iteracji sterowanej ewaluacją

![Pętla iteracji sterowanej ewaluacją](../../../images/eval-loop-flowchart.svg)

---

## Wymagania wstępne

| Wymaganie | Szczegóły |
|-------------|---------|
| **Foundry Local SDK** | Przykłady korzystają bezpośrednio z SDK; instalacja interfejsu wiersza poleceń Foundry Local jest opcjonalna. Pobierają model `phi-3.5-mini` jeśli nie ma go jeszcze w pamięci podręcznej, dlatego przy pierwszym uruchomieniu zapewnij dostęp do internetu i wystarczającą ilość miejsca na dysku. |
| **Obsługiwana platforma** | Windows 11, wersja 24H2 (kompilacja 26100) lub nowsza; SDK obsługuje również systemy macOS i Linux na obsługiwanych architekturach. Szczegóły dotyczące platform znajdziesz w [dokumentacji Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) . |
| **Środowisko uruchomieniowe języka** | Użyj środowiska uruchomieniowego odpowiedniego dla wybranego wariantu: **Python 3.11–3.14**, **Node.js 22 lub nowszy**, lub **.SDK .NET 10**. |
| **Ukończone** | [Część 5: Pojedynczy agenci](part5-single-agents.md) i [Część 6: Przepływy pracy wielu agentów](part6-multi-agent-workflows.md) |

---

## Ćwiczenia laboratoryjne

### Ćwiczenie 1 — Uruchom platformę ewaluacyjną

Warsztaty zawierają kompletny przykład ewaluacji, który testuje agenta Foundry Local na złotym zbiorze danych z pytaniami o Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Konfiguracja:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Uruchomienie:**
```bash
python foundry-local-eval.py
```

**Co się dzieje:**
1. Łączy się z Foundry Local i ładuje model
2. Definiuje złoty zbiór danych z 5 przypadkami testowymi (pytania o produkty Zava)
3. Uruchamia dwa warianty promptu dla każdego przypadku testowego
4. Ocenia każdą odpowiedź za pomocą **kontroli opartych na regułach** (długość, słowa kluczowe, format)
5. Ocenia każdą odpowiedź za pomocą **LLM-as-judge** (ten sam model ocenia jakość w skali od 1 do 5)
6. Wyświetla kartę wyników porównującą oba warianty promptu

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Konfiguracja:**
```bash
cd javascript
npm install
```

**Uruchomienie:**
```bash
node foundry-local-eval.mjs
```

**Ten sam potok ewaluacji:** złoty zbiór danych, uruchomienia dwóch wariantów promptu, ocena oparta na regułach i LLM, karta wyników.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Konfiguracja:**
```bash
cd csharp
dotnet restore
```

**Uruchomienie:**
```bash
dotnet run eval
```

**Ten sam potok ewaluacji:** złoty zbiór danych, uruchomienia dwóch wariantów promptu, ocena oparta na regułach i LLM, karta wyników.

</details>

---

### Ćwiczenie 2 — Poznaj złoty zbiór danych

Przeanalizuj przypadki testowe zdefiniowane w przykładzie ewaluacji. Każdy przypadek testowy zawiera:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Pytania do rozważenia:**
1. Dlaczego oczekiwane wartości to **słowa kluczowe** zamiast pełnych zdań?
2. Ile przypadków testowych potrzeba, aby ewaluacja była wiarygodna?
3. Jakie kategorie dodasz na potrzeby własnej aplikacji?

---

### Ćwiczenie 3 — Poznaj ocenianie oparte na regułach i LLM-as-judge

Platforma ewaluacyjna wykorzystuje **dwie warstwy oceniania**:

#### Kontrole oparte na regułach (szybkie, deterministyczne)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM-as-judge (niuansowane, jakościowe)

Ten sam model lokalny pełni funkcję sędziego, korzystając z ustrukturyzowanej rubryki oceny:

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Pytania do rozważenia:**
1. Kiedy bardziej ufasz kontrolom opartym na regułach niż LLM-as-judge?
2. Czy model może wiarygodnie oceniać własne wyniki? Jakie są ograniczenia?
3. Jak to się ma do wzorca agenta Editor z Części 7?

---

### Ćwiczenie 4 — Porównaj warianty promptu

Przykład uruchamia **dwa warianty promptu** dla tych samych przypadków testowych:

| Wariant | Styl promptu systemowego |
|---------|-------------------|
| **Bazowy** | Ogólny: „Jesteś pomocnym asystentem” |
| **Specjalistyczny** | Szczegółowy: „Jesteś ekspertem Zava DIY, który poleca konkretne produkty i przedstawia instrukcje krok po kroku” |

Po uruchomieniu zobaczysz kartę wyników podobną do tej:

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

Te liczby mają charakter poglądowy i nie należy oczekiwać takich samych wyników. Jeśli sędzia zwróci liczbę JSON od 1 do 5 zamiast żądanego obiektu, przykłady zapiszą ocenę bez uzasadnienia. Oznaczają też odpowiedź niebędącą JSON-em, jeśli zawiera pojedynczą opisaną etykietą ocenę lub ocenę w pierwszym wierszu. Inne nieprawidłowe odpowiedzi zatrzymują ewaluację, zamiast powodować wymyślenie oceny. Zakończenie jednego przebiegu nie gwarantuje, że późniejszy przebieg zakończy się pomyślnie ani że uzyska te same wyniki. Oceny nie dowodzą poprawności faktów, dlatego sprawdź odpowiedzi i porównaj je z wiarygodnymi źródłami.

**Ćwiczenia:**
1. Uruchom ewaluację i zanotuj wyniki dla każdego wariantu
2. Zmień prompt specjalistyczny, aby był jeszcze bardziej szczegółowy. Czy wynik się poprawi?
3. Dodaj trzeci wariant promptu i porównaj wszystkie trzy.
4. Spróbuj zmienić alias modelu (np. `phi-4-mini` w porównaniu z `phi-3.5-mini`) i porównaj wyniki.

---

### Ćwiczenie 5 — Zastosuj ewaluację do własnego agenta

Wykorzystaj platformę ewaluacyjną jako szablon dla własnych agentów:

1. **Zdefiniuj złoty zbiór danych**: przygotuj od 5 do 10 przypadków testowych z oczekiwanymi słowami kluczowymi.
2. **Napisz prompt systemowy**: instrukcje agenta, które chcesz przetestować.
3. **Uruchom ewaluację**: uzyskaj wyniki bazowe.
4. **Iteruj**: dopracuj prompt, uruchom ponownie i porównaj wyniki.
5. **Ustal próg**: np. „nie wdrażaj, jeśli łączny wynik jest niższy niż 0,75”.

---

### Ćwiczenie 6 — Związek ze wzorcem Zava Editor

Wróć do agenta Editor w Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

To **ta sama koncepcja** co LLM-as-judge w Części 8, ale osadzona w potoku produkcyjnym, a nie w zestawie testów uruchamianym poza produkcją. Oba wzorce:

- Korzystają z ustrukturyzowanych danych wyjściowych JSON generowanych przez model.
- Stosują kryteria jakości określone w promptcie systemowym.
- Podejmują decyzję/o zaliczeniu lub niezaliczeniu.

**Różnica:** Agent Editor działa w środowisku produkcyjnym (przy każdym żądaniu). Platforma ewaluacyjna działa w trakcie tworzenia (przed wdrożeniem).

---

## Najważniejsze wnioski

| Pojęcie | Wniosek |
|---------|----------|
| **Złote zbiory danych** | Przygotuj przypadki testowe na wczesnym etapie; będą to testy regresji dla AI |
| **Kontrole oparte na regułach** | Szybkie, deterministyczne i wykrywające oczywiste błędy (długość, słowa kluczowe, format) |
| **LLM-as-judge** | Niuansowana ocena jakości z wykorzystaniem tego samego modelu lokalnego |
| **Porównywanie promptów** | Uruchom wiele wariantów na tym samym zestawie testów, aby wybrać najlepszy |
| **Zaleta działania na urządzeniu** | Wszystkie ewaluacje odbywają się lokalnie: bez kosztów API, limitów szybkości i wysyłania danych poza urządzenie |
| **Ewaluacja przed wdrożeniem** | Ustal progi jakości i uzależnij wydania od wyników ewaluacji |

---

## Następne kroki

- **Zwiększ skalę**: Dodaj więcej przypadków testowych i kategorii do złotego zbioru danych.
- **Zautomatyzuj**: Zintegruj ewaluację z potokiem/CI/CD.
- **Zaawansowani sędziowie**: Użyj większego modelu jako sędziego, testując jednocześnie wyniki mniejszego modelu.
- **Śledź wyniki w czasie**: Zapisuj wyniki ewaluacji, aby porównywać różne wersje promptów i modeli.

---

## Następne laboratorium

Przejdź do [Części 9: Transkrypcja głosu za pomocą Whisper](part9-whisper-voice-transcription.md) aby poznać lokalne przekształcanie mowy na tekst z użyciem Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->