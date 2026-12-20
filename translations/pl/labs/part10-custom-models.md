![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Część 10: Korzystanie z niestandardowych modeli lub modeli Hugging Face z Foundry Local

> **Cel:** Dowiedz się, jak skompilować zgodny model Hugging Face do formatu ONNX, zarejestrować go w Foundry Local oraz korzystać z interfejsu CLI i interfejsu API zgodnego z OpenAI.

## Przegląd

Foundry Local zawiera katalog wstępnie skompilowanych modeli, ale nie ogranicza Cię do tej listy. Niektóre modele językowe dostępne w serwisie [Hugging Face](https://huggingface.co/) lub przechowywane lokalnie w formacie PyTorch / Safetensors można przekształcić w zgodny model ONNX Runtime GenAI. Obsługa zależy od architektury modelu, narzędzi konwersji i docelowego sprzętu.

Poniższe ćwiczenia dotyczą **ONNX Runtime GenAI Model Builder**. Firma Microsoft dokumentuje również [kompilację modeli za pomocą Olive](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) i zaleca sprawdzanie aktualnych przepisów dotyczących poszczególnych modeli. Polecenia konwersji i obsługiwane architektury mogą się zmieniać między wydaniami.

W tym laboratorium używamy **Qwen/Qwen3-0.6B** z Hugging Face jako przykładu. Przykład wymaga pobrania modelu i nie został ponownie zweryfikowany pod kątem wszystkich aktualnych wydań narzędzia Model Builder. Jeśli konwersja się nie powiedzie, przed kontynuowaniem zapoznaj się z aktualnym [przewodnikiem kompilacji Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) i instrukcjami dotyczącymi danego modelu.

---

## Cele nauki

Po zakończeniu tego laboratorium będziesz umieć:

- Wyjaśnić, dlaczego kompilowanie niestandardowych modeli jest przydatne i kiedy może być potrzebne
- Zainstalować narzędzie ONNX Runtime GenAI Model Builder
- Skompilować model Hugging Face do zoptymalizowanego formatu ONNX za pomocą jednego polecenia
- Zrozumieć kluczowe parametry kompilacji (dostawcę wykonania, precyzję)
- Utworzyć metadane umożliwiające wykrywanie pamięci podręcznej pakietu SDK
- Zarejestrować zgodny skompilowany model w interfejsie CLI Foundry Local
- Uruchomić wnioskowanie na niestandardowym modelu za pomocą interfejsu CLI, interfejsu REST API i pakietu OpenAI SDK

---

## Wymagania wstępne

| Wymaganie | Szczegóły |
|-------------|---------|
| **Interfejs CLI Foundry Local** | Zainstalowany i dostępny w `PATH` ([Części 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Zakres wersji Pythona obsługiwany podczas warsztatów; narzędzie Builder ma również własne wymagania dotyczące wersji |
| **pip** | Menedżer pakietów Pythona |
| **Miejsce na dysku** | Co najmniej 5 GB wolnego miejsca na pliki modelu źródłowego i skompilowanego |
| **Konto Hugging Face** | Pobranie niektórych modeli wymaga zaakceptowania licencji. Qwen3-0.6B korzysta z licencji Apache 2.0 i jest dostępny bezpłatnie. |

---

## Konfiguracja środowiska

Kompilowanie modeli wymaga zainstalowania kilku dużych pakietów Pythona (PyTorch, ONNX Runtime GenAI, Transformers). Utwórz dedykowane środowisko wirtualne, aby nie zakłócały działania systemowego Pythona ani innych projektów.

```bash
# From the repository root
python -m venv .venv
```

Aktywuj środowisko:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Zaktualizuj pip, aby uniknąć problemów z rozwiązywaniem zależności:

```bash
python -m pip install --upgrade pip
```

> **Wskazówka:** Jeśli masz już `.venv` z wcześniejszych laboratoriów, możesz go ponownie użyć. Przed kontynuowaniem upewnij się tylko, że jest aktywne.

---

## Pojęcie: potok kompilacji

Foundry Local wymaga modeli w formacie ONNX z konfiguracją ONNX Runtime GenAI. Większość modeli open source w serwisie Hugging Face jest dystrybuowana jako wagi PyTorch lub Safetensors, dlatego konieczny jest etap konwersji.

![Potok kompilacji modelu niestandardowego](../../../images/custom-model-pipeline.svg)

### Co robi Model Builder?

1. **Pobiera** model źródłowy z Hugging Face (lub odczytuje go ze ścieżki lokalnej).
2. **Konwertuje** wagi PyTorch / lub Safetensors do formatu ONNX.
3. **Kwantyzuje** model do niższej precyzji (na przykład int4) aby zmniejszyć zużycie pamięci i zwiększyć przepustowość.
4. **Generuje** konfigurację ONNX Runtime GenAI (`genai_config.json`), szablon czatu (`chat_template.jinja`)oraz wszystkie pliki tokenizatora, aby Foundry Local mogło załadować model i udostępniać go.

### ONNX Runtime GenAI Model Builder a Microsoft Olive

Możesz natknąć się na wzmianki o **Microsoft Olive** jako alternatywnym narzędziu do optymalizacji modeli. Oba narzędzia mogą generować modele ONNX, ale służą różnym celom i wiążą się z odmiennymi kompromisami:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Pakiet** | `onnxruntime-genai` | `olive-ai` |
| **Główne przeznaczenie** | Konwertowanie i kwantyzowanie generatywnych modeli AI na potrzeby wnioskowania za pomocą ONNX Runtime GenAI | Kompleksowa platforma optymalizacji modeli obsługująca wiele zapleczy i docelowych platform sprzętowych |
| **Łatwość użycia** | Jedno polecenie — konwersja i kwantyzacja w jednym kroku | Przepływ pracy — konfigurowalne potoki wieloetapowe z użyciem YAML/JSON |
| **Format wyjściowy** | Format ONNX Runtime GenAI | Ogólny format ONNX, ONNX Runtime GenAI lub inne formaty zależnie od przepływu pracy |
| **Docelowe platformy sprzętowe** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN i inne |
| **Opcje kwantyzacji** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 oraz optymalizacje grafu i dostrajanie warstw |
| **Zakres modeli** | Generatywne modele AI (LLM, SLM) | Dowolny model możliwy do przekonwertowania do ONNX (wizja, NLP, audio, multimodalność) |
| **Najlepsze zastosowanie** | Szybka kompilacja pojedynczego modelu na potrzeby lokalnego wnioskowania | Potoki produkcyjne wymagające precyzyjnej kontroli optymalizacji |
| **Zależności** | Umiarkowane (PyTorch, Transformers, ONNX Runtime) | Większe (dodaje platformę Olive i opcjonalne dodatki zależne od przepływu pracy) |
| **Integracja z Foundry Local** | Wymaga zgodnych zasobów i rejestracji | Zależy od wybranego przepisu i formatu wyjściowego |

> **Uwaga:** Dane wyjściowe Model Builder i obsługa sprzętu różnią się w zależności od wersji i modelu. Aktualny [przewodnik kompilacji Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) korzysta z Olive; sprawdź go oraz [dokumentację Olive](https://microsoft.github.io/Olive/) aby poznać aktualną ścieżkę konwersji. Repozytorium przepisów, do którego odsyła przewodnik kompilacji, było niedostępne w chwili sprawdzania.

> **Uwaga:** Konwersja Qwen3 i późniejsza rejestracja w tym laboratorium nie zostały ponownie zweryfikowane w całości przy użyciu aktualnych narzędzi. Jeśli się nie powiodą, skorzystaj z aktualnego przewodnika kompilacji Foundry Local i obsługiwanego w nim przepisu.

---

## Ćwiczenia laboratoryjne

### Ćwiczenie 1: Instalowanie ONNX Runtime GenAI Model Builder

Zainstaluj pakiet ONNX Runtime GenAI, który zawiera narzędzie Model Builder:

```bash
pip install onnxruntime-genai
```

Sprawdź instalację, upewniając się, że narzędzie Model Builder jest dostępne:

```bash
python -m onnxruntime_genai.models.builder --help
```

Powinna zostać wyświetlona pomoc zawierająca parametry, takie jak `-m` (nazwa modelu), `-o` (ścieżka wyjściowa), `-p` (precyzja)i `-e` (dostawca wykonania).

> **Uwaga:** Model Builder zależy od PyTorch, Transformers, ONNX IR i innych pakietów. Sam pakiet `onnxruntime-genai` może nie zainstalować tych zależności narzędzia Builder. Jeśli polecenie pomocy zgłosi brakujący moduł, zainstaluj wymagane zależności z zatwierdzonego źródła pakietów i ponów próbę.

Pobieraj modele wyłącznie z zaufanych źródeł i sprawdzaj ich licencje. Opcja `hf_remote=true` narzędzia Builder umożliwia uruchamianie kodu dostarczonego przez model; pozostaw ją wyłączoną, chyba że sprawdzisz ten kod i mu zaufasz. Zobacz [dokumentację narzędzia Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Ćwiczenie 2: Kompilowanie Qwen3-0.6B dla procesora CPU

Uruchom poniższe polecenie, aby pobrać model Qwen3-0.6B z Hugging Face i skompilować go na potrzeby wnioskowania na CPU z kwantyzacją int4:

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### Działanie poszczególnych parametrów

| Parametr | Przeznaczenie | Użyta wartość |
|-----------|---------|------------|
| `-m` | Identyfikator modelu Hugging Face lub ścieżka do katalogu lokalnego | `Qwen/Qwen3-0.6B` |
| `-o` | Katalog, w którym zostanie zapisany skompilowany model ONNX | `models/qwen3` |
| `-p` | Precyzja kwantyzacji zastosowana podczas kompilacji | `int4` |
| `-e` | Dostawca wykonania ONNX Runtime (sprzęt docelowy) | `cpu` |
| `--extra_options hf_token=false` | Pomija uwierzytelnianie Hugging Face (odpowiednie w przypadku modeli publicznych) | `hf_token=false` |

Czas kompilacji i zużycie pamięci zależą od sprzętu, modelu oraz wersji narzędzia Builder.

Po zakończeniu polecenia powinien pojawić się katalog `models/qwen3` zawierający skompilowane pliki modelu. Sprawdź dane wyjściowe:

```bash
ls models/qwen3
```

Sprawdź, czy znajdują się tam `genai_config.json`zasoby modelu ONNX i konfiguracja tokenizatora. Nazwy i pliki pomocnicze mogą się różnić w zależności od modelu i wersji narzędzia Builder.

---

### Ćwiczenie 3: Kompilowanie na potrzeby procesora GPU (Opcjonalnie)

Jeśli masz kartę NVIDIA GPU obsługującą CUDA, możesz skompilować wariant zoptymalizowany pod kątem GPU, aby przyspieszyć wnioskowanie:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Uwaga:** Kompilowanie na GPU wymaga `onnxruntime-gpu` oraz działającej instalacji CUDA. Jeśli ich brakuje, narzędzie Model Builder zgłosi błąd. Możesz pominąć to ćwiczenie i kontynuować z wariantem CPU.

#### Informacje o kompilacji dla konkretnego sprzętu

| Urządzenie docelowe | Dostawca wykonania (`-e`) | Zalecana precyzja (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| Procesor GPU NVIDIA | `cuda` | `fp16` lub `int4` |
| DirectML (Procesor GPU w systemie Windows) | `dml` | `fp16` lub `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Kompromisy związane z precyzją

| Precyzja | Rozmiar | Uwagi |
|-----------|------|----------------|
| `fp32` | Większy | Wartość bazowa; porównaj wyniki na swoim sprzęcie |
| `fp16` | Mniejszy niż fp32 | Często odpowiedni dla obsługiwanego sprzętu GPU |
| `int8` | Mniejsze wagi | Zmierz jakość i szybkość dla swojego modelu |
| `int4` | Mniejsze wagi | Zmierz jakość i szybkość dla swojego modelu |

Kwantyzacja może w różny sposób wpływać na jakość i wydajność w zależności od modelu i urządzenia. Zmierz wyniki dla ustawień obsługiwanych przez dany model i dostawcę wykonania.

W obsługiwanych konfiguracjach CUDA narzędzie Builder udostępnia również `--extra_options use_cuda_bf16=true` dla typów wejściowych i wyjściowych BF16. Sprawdź [dokumentację narzędzia Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) pod kątem ograniczeń dotyczących modeli i wersji; BF16 nie jest uniwersalnym zamiennikiem wartości `-p` wymienionych powyżej.

---

### Ćwiczenie 4: Sprawdzanie konfiguracji modelu

Skompilowany katalog powinien zawierać plik `genai_config.json` oraz pliki tokenizatora i szablonu czatu modelu. Dokładny zestaw plików i format szablonu zależą od modelu i narzędzia konwersji. Jeśli wynik jest inny, sprawdź [aktualny przewodnik kompilacji](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) .

#### Krok 1: Sprawdź skompilowane dane wyjściowe

Wyświetl zawartość katalogu skompilowanego modelu:

```bash
ls models/qwen3
```

Sprawdź, czy znajdują się tam wygenerowane zasoby ONNX, `genai_config.json`oraz pliki tokenizatora. Osobny plik szablonu czatu może nie być dostępny.

#### Krok 2: Utwórz metadane na potrzeby wykrywania pamięci podręcznej pakietu SDK

Aktualny przewodnik kompilacji wykorzystuje plik `inference_model.json` do nadawania nazwy skompilowanemu modelowi na potrzeby wykrywania pamięci podręcznej pakietu SDK. Utwórz skrypt w języku Python o nazwie `generate_model_metadata.py` **w katalogu głównym repozytorium**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

Uruchom skrypt z katalogu głównego repozytorium:

```bash
python generate_model_metadata.py
```

Plik `Name` identyfikuje skompilowany model na potrzeby przykładu pamięci podręcznej pakietu SDK. Rejestracja w interfejsie CLI w ćwiczeniu 6 również używa tej unikatowej nazwy, aby nie pomylić go z modelem `qwen3-0.6b` z katalogu.

#### Krok 3: Zweryfikuj konfigurację

Otwórz plik `models/qwen3/inference_model.json` i sprawdź, czy zawiera pole `Name` . Pliki tokenizatora i szablonu czatu modelu są oddzielone od tych metadanych.

---

### Ćwiczenie 5: Sprawdź strukturę katalogu modelu

Model Builder umieszcza wszystkie skompilowane pliki bezpośrednio w określonym katalogu wyjściowym. Sprawdź, czy końcowa struktura wygląda poprawnie:

```bash
ls models/qwen3
```

Katalog może zawierać pliki takie jak poniższe; ich nazwy i zasoby pomocnicze zależą od narzędzia Builder i modelu:

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

Interfejs CLI wymaga zgodnego katalogu zawierającego `genai_config.json` oraz zasoby modelu.

---

### Ćwiczenie 6: Zarejestruj model w interfejsie CLI

Zarejestruj skompilowany folder pod odrębnym identyfikatorem modelu. Rejestracja odwołuje się do istniejących plików — nie kopiuje ich do pamięci podręcznej:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Sprawdź zarejestrowany model:

```bash
foundry model info qwen3-workshop:1
```

Nie przenoś ani nie usuwaj skompilowanego katalogu, gdy rejestracja jest używana. `foundry cache cd` zmienia katalog pamięci podręcznej; nie rejestruje modelu.

---

### Ćwiczenie 7: Uruchom niestandardowy model za pomocą interfejsu CLI

Rozpocznij interaktywną sesję czatu z zarejestrowanym identyfikatorem modelu:

```bash
foundry run qwen3-workshop:1 --verbose
```

Flaga `--verbose` wyświetla dodatkowe informacje diagnostyczne, które są przydatne przy pierwszym testowaniu modelu niestandardowego. Jeśli model załaduje się pomyślnie, zobaczysz interaktywny monit. Wypróbuj kilka wiadomości:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Wpisz `exit` lub naciśnij `Ctrl+C` aby zakończyć sesję.

> **Rozwiązywanie problemów:** Jeśli model nie załaduje się, sprawdź następujące kwestie:
> - Plik `genai_config.json` został wygenerowany przez narzędzie do budowania modeli.
> - Skompilowany folder nadal znajduje się w ścieżce przekazanej do `foundry model register`.
> - Pliki modelu ONNX znajdują się we właściwym katalogu.
> - Masz wystarczająco dużo dostępnej pamięci RAM dla modelu, środowiska uruchomieniowego i wybranego dostawcy wykonawczego.
> - Jeśli model emituje `<think>...</think>` znaczniki, sprawdź dokumentację danego modelu i szablon czatu, aby poznać obsługiwane ustawienia trybu myślenia.

---

### Ćwiczenie 8: Wysyłanie zapytań do modelu niestandardowego za pośrednictwem interfejsu REST API

Jeśli zakończono interaktywną sesję w ćwiczeniu 7, model może już nie być załadowany. Najpierw uruchom usługę Foundry Local i załaduj model:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Sprawdź, na którym porcie działa usługa:

```bash
foundry server status
```

Następnie wyślij żądanie (zamień `5273` na rzeczywisty port, jeśli jest inny):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Uwaga dla systemu Windows:** Powyższe polecenie `curl` używa składni bash. W systemie Windows użyj zamiast niego polecenia cmdlet programu PowerShell `Invoke-RestMethod` poniżej.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### Ćwiczenie 9: Używanie modelu niestandardowego z pakietem OpenAI SDK

Możesz połączyć się z modelem niestandardowym, używając dokładnie tego samego kodu OpenAI SDK, którego użyto w przypadku wbudowanych modeli (zobacz [część 3](part3-sdk-and-apis.md)). Jedyną różnicą jest nazwa modelu.

W każdym przykładzie zamień `5273` na port podany przez `foundry server status` w ćwiczeniu 8. Podczas wysyłania żądania pozostaw uruchomioną usługę i załadowany zarejestrowany model.

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **Ważna informacja:** Zarejestrowane modele zgodne z API korzystają z tego samego lokalnego interfejsu API. Poszczególne modele mogą obsługiwać różne funkcje i parametry żądań.

---

### Ćwiczenie 10: Testowanie modelu niestandardowego za pomocą Foundry Local SDK

Rejestracja za pomocą interfejsu wiersza polecenia i katalog modeli zarządzany przez SDK to dwa odrębne sposoby znajdowania modelu niestandardowego. Aby poznać wnioskowanie zarządzane przez SDK, skorzystaj z przykładów w językach Python, JavaScript lub C# z [aktualnego przewodnika kompilacji](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Ustaw katalog pamięci podręcznej modeli SDK na **katalog nadrzędny** skompilowanego katalogu modelu, wybierz `qwen3-workshop:1` spośród modeli zapisanych w pamięci podręcznej i wyładuj go po użyciu. W przykładach w przewodniku użyto innej nazwy modelu i ścieżki, więc dostosuj je do tego ćwiczenia. Wykrywanie modeli w pamięci podręcznej SDK i konwersja Qwen3 nie zostały ponownie zweryfikowane w całości na potrzeby tych warsztatów.

---

## Wybór modelu do kompilacji

W tym laboratorium jako przykład referencyjny wykorzystano Qwen3-0.6B, ponieważ jest mały, szybko się kompiluje i jest dostępny bezpłatnie na licencji Apache 2.0. Można jednak skompilować wiele innych modeli. Oto kilka propozycji:

| Model | Identyfikator Hugging Face | Liczba parametrów | Licencja | Uwagi |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0,6B | Apache 2.0 | Bardzo mały, szybka kompilacja, dobry do testów |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1,7B | Apache 2.0 | Lepsza jakość, nadal szybka kompilacja |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Wysoka jakość, wymaga więcej pamięci RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Wymaga zaakceptowania licencji w Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Wysoka jakość, większy rozmiar pobierania i dłuższa kompilacja |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3,8B | MIT | Jest już dostępny w katalogu Foundry Local (przydatny do porównania) |

> **Przypomnienie dotyczące licencji:** Przed użyciem modelu zawsze sprawdź jego licencję w Hugging Face. Niektóre modele, (takie jak Llama,) wymagają zaakceptowania umowy licencyjnej i uwierzytelnienia w `huggingface-cli login` przed pobraniem.

---

## Pojęcia: kiedy używać modeli niestandardowych

| Scenariusz | Dlaczego warto kompilować samodzielnie? |
|----------|----------------------|
| **Potrzebnego modelu nie ma w katalogu** | Katalog Foundry Local jest starannie wyselekcjonowany. Jeśli nie ma w nim modelu, którego potrzebujesz, skompiluj go samodzielnie. |
| **Modele dostrojone** | Jeśli model został dostrojony na danych specyficznych dla danej dziedziny, trzeba samodzielnie skompilować jego wagi. |
| **Konkretne wymagania dotyczące kwantyzacji** | Możesz potrzebować precyzji lub strategii kwantyzacji innej niż domyślna w katalogu. |
| **Nowsze wersje modeli** | Gdy w Hugging Face zostaje opublikowany nowy model, może go jeszcze nie być w katalogu Foundry Local. Samodzielna kompilacja zapewnia natychmiastowy dostęp. |
| **Badania i eksperymenty** | Lokalne testowanie różnych architektur, rozmiarów lub konfiguracji modeli przed wyborem rozwiązania do środowiska produkcyjnego. |

---

## Podsumowanie

W tym laboratorium nauczysz się:

| Krok | Wykonane zadanie |
|------|-------------|
| 1 | Zainstalowano narzędzie ONNX Runtime GenAI Model Builder |
| 2 | Skompilowano `Qwen/Qwen3-0.6B` z Hugging Face do zoptymalizowanego modelu ONNX |
| 3 | Utworzono metadane modelu na potrzeby wykrywania go w pamięci podręcznej SDK |
| 4 | Zarejestrowano skompilowany model za pomocą interfejsu wiersza polecenia |
| 5 | Uruchomiono interaktywny czat z modelem niestandardowym za pomocą interfejsu wiersza polecenia |
| 6 | Wysłano zapytanie do modelu za pośrednictwem interfejsu REST API zgodnego z OpenAI |
| 7 | Połączono się z poziomu języków Python, JavaScript i C# za pomocą OpenAI SDK |
| 8 | Zapoznano się z aktualnymi przykładami SDK dotyczącymi modeli niestandardowych |

Modele zgodne z API wymagają obsługiwanej architektury, zasobów ONNX Runtime GenAI i odpowiedniej konfiguracji. Interfejs API zgodny z OpenAI umożliwia klientom korzystanie z zarejestrowanego modelu za pośrednictwem usługi lokalnej.

---

## Najważniejsze wnioski

| Pojęcie | Szczegóły |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Konwertuje modele Hugging Face do formatu ONNX z kwantyzacją za pomocą jednego polecenia |
| Format ONNX | Foundry Local wymaga modeli ONNX z konfiguracją ONNX Runtime GenAI |
| Szablony czatu | Tokenizer i szablon modelu opisują sposób formatowania promptów |
| Docelowy sprzęt | Kompiluj dla procesora CPU, procesora graficznego NVIDIA (CUDA), DirectML (procesora graficznego Windows)lub WebGPU, w zależności od sprzętu |
| Kwantyzacja | Niższa precyzja (int4) zmniejsza rozmiar i zwiększa szybkość kosztem pewnej utraty dokładności; fp16 zapewnia wysoką jakość na procesorach graficznych |
| Zgodność z API | Modele niestandardowe korzystają z tego samego interfejsu API zgodnego z OpenAI co modele wbudowane |
| Foundry Local SDK | Skonfiguruj pamięć podręczną SDK lub katalog lokalny, aby wykrywać modele niestandardowe |

---

## Dalsza lektura

| Zasób | Link |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Przewodnik Foundry Local dotyczący modeli niestandardowych | [Kompilowanie modeli dla Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Rodzina modeli Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Dokumentacja Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Następne kroki

Przejdź do [Część 11: Wywoływanie narzędzi za pomocą modeli lokalnych](part11-tool-calling.md) , aby dowiedzieć się, jak umożliwić modelom lokalnym wywoływanie funkcji zewnętrznych.

[← Część 9: Transkrypcja mowy za pomocą Whisper](part9-whisper-voice-transcription.md) | [Część 11: Wywoływanie narzędzi →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->