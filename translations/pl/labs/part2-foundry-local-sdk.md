![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Część 2: Szczegółowe omówienie SDK Foundry Local

> **Cel:** Użyj SDK Foundry Local do wykrywania lokalnych modeli i zarządzania nimi oraz poznaj, kiedy warto korzystać z lokalnej usługi sieciowej.

## Omówienie

W części 1 użyto interfejsu wiersza poleceń Foundry Local (CLI) do eksplorowania modeli. Teraz możesz wykonać te same czynności z poziomu aplikacji, korzystając z zestawu SDK (SDK). Potraktuj SDK jako część aplikacji, która przygotowuje model; kod czatu może następnie używać go do odpowiadania na pytania.

Poznasz cykl życia modelu w Pythonie, JavaScript lub C#. Wybierz jeden język i wykonuj ćwiczenia we własnym tempie. Dokumentacja [bieżąca dokumentacja SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) jest miarodajnym źródłem informacji o całym API.

## Cele nauki

Po ukończeniu tego laboratorium będziesz umieć:

- Wyjaśnić różnicę między CLI a SDK.
- Zainicjować menedżera i znaleźć modele w jego katalogu.
- Opisać różnicę między pobieraniem, wczytywaniem i zwalnianiem modelu.
- Wyjaśnić aliasy, warianty sprzętowe i dostawców wykonawczych.
- Wybrać między wnioskowaniem natywnym a opcjonalną lokalną usługą sieciową.

---

## Wymagania wstępne

Ukończ [część 1](part1-getting-started.md). W przykładach warsztatowych użyj Python 3.11–3.14, Node.js 22 lub nowszego albo zestawu SDK .NET 10. Zakres wersji Pythona uwzględnia również zależność Agent Framework używaną w późniejszych ćwiczeniach.

CLI przydaje się do eksplorowania katalogu, ale bieżące SDK nie wymaga obecności CLI na urządzeniu użytkownika końcowego aplikacji. Do pobrania początkowych pakietów, modeli i, potencjalnie, dostawców wykonawczych potrzebny jest dostęp do Internetu.

> **Uwaga:** Warsztatowy C# projekt jest przeznaczony dla platformy .NET 10, czyli wydania z długoterminowym wsparciem. Wsparcie dla platformy .NET 9 zakończyło się 10 listopada 2026 r.; zobacz [cykl życia platformy .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Koncepcja: SDK i CLI

Oba narzędzia służą do zarządzania lokalnymi modelami, ale odpowiadają na różne potrzeby. Używaj CLI do interaktywnej pracy, a SDK, gdy program ma samodzielnie zarządzać modelami.

| Zadanie | CLI | SDK |
|------|-----|-----|
| Wyszukiwanie modeli | `foundry model list` | Przeglądanie katalogu menedżera |
| Pobieranie modelu | `foundry model download <alias>` | Pobieranie za pośrednictwem obiektu modelu |
| Inspekcja serwera | `foundry server status` | Uruchamianie opcjonalnej usługi sieciowej i odczytywanie jej adresów URL |
| Wnioskowanie | Polecenia CLI | Natywne wnioskowanie w procesie lub lokalny punkt końcowy zgodny z OpenAI |

Płaszczyzna **sterowania** przygotowuje model: wyszukuje go, pobiera, wczytuje i zwalnia. Płaszczyzna **danych** obsługuje wnioskowanie: wysyła prompt i odbiera wygenerowaną odpowiedź. Natywne wnioskowanie nie wymaga serwera HTTP; zewnętrzny zestaw SDK do wnioskowania korzysta z opcjonalnej lokalnej usługi sieciowej.

---

## Ćwiczenia laboratoryjne

### Ćwiczenie 1: Instalacja SDK

Użyj pliku zależności projektu warsztatowego zamiast łączyć kod z różnych generacji SDK. Sprawdź pliki w swojej kopii repozytorium, aby ustalić faktycznie zainstalowane wersje.

<details>
<summary><h3>🐍 Python</h3></summary>

W katalogu głównym repozytorium utwórz środowisko wirtualne i je aktywuj:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

W systemie macOS lub Linux użyj:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Bieżący pakiet to `foundry-local-sdk`, importowany jako `foundry_local_sdk`. Starszy `foundry_local` import i inicjalizacja konstruktora należą do przestarzałego SDK; zobacz [przewodnik migracji](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

W warsztacie plik `package.json` przypina wersję `foundry-local-sdk` 2.5.0. Kod źródłowy JavaScript w wersji 2 znajduje się w [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); starszy katalog `sdk/js` opisuje przestarzałą implementację. Nie łącz przykładów z różnych głównych wersji pakietu.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

W nowym projekcie [bieżąca dokumentacja SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) korzysta z `Microsoft.AI.Foundry.Local`. Istotne są ustawienia projektu właściwe dla platformy, identyfikator środowiska uruchomieniowego i opcjonalne zależności GPU dla systemu Linux: postępuj zgodnie z tą dokumentacją oraz [oficjalnym projektem serwera sieciowego](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), zamiast kopiować stary zakres wersji pakietu WinML. Na [stronie pakietu NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) znajduje się lista opublikowanych wersji.

> **Uwaga:** Konfiguracja projektu w oficjalnym przykładzie może być przeznaczona dla platformy .NET 9. Przed użyciem go w nowym projekcie sprawdź platformę docelową i dostosuj ją do obsługiwanej wersji platformy; zweryfikuj wynik na swojej platformie.

</details>

### Ćwiczenie 2: Eksplorowanie katalogu

Katalog **modeli** zawiera listę modeli dostępnych w SDK; nie oznacza to, że każdy model został pobrany. Zacznij od krótkiego przewodnika Szybki start dla swojego języka w [bieżącej dokumentacji SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Tworzy on menedżera i wyświetla listę modeli bez wczytywania któregokolwiek z nich.

| Język | Inicjalizacja i katalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, następnie `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, następnie `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, następnie `FoundryLocalManager.Instance.GetCatalogAsync()` oraz `ListModelsAsync()` |

Pobieranie dostępu do singletonu w Pythonie jest częścią bieżącego API Pythona. W JavaScript 2.5.0 użyj menedżera zwróconego przez `create()` i zwolnij go po zakończeniu pracy.

<details>
<summary><h3>🐍 Python</h3></summary>

Zapisz ten przykład jako `inspect_catalog.py` w katalogu `python`, a następnie uruchom `python inspect_catalog.py` z tego katalogu:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**Oczekiwany wynik:** Pojawi się liczba aliasów i maksymalnie dziesięć z nich. To wyświetlenie listy nie powoduje pobrania żadnego modelu. Menedżer zostanie zamknięty nawet w razie niepowodzenia wyświetlania listy.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Po zainstalowaniu zależności warsztatowych wypróbuj ten kompletny przykład w JavaScript 2.5.0. Zapisz go jako `inspect-catalog.mjs` w katalogu `javascript`, a następnie uruchom `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**Oczekiwany wynik:** Zobaczysz liczbę aliasów, wybrany identyfikator oraz identyfikatory i dostępne metadane wariantów danego aliasu. Liczba i pola zależą od urządzenia i katalogu. Jeśli tego aliasu nie ma na liście, wybierz jeden z `foundry model list`. Inspekcja katalogu nie powoduje pobrania modelu. Ten przykład korzysta z [wersjonowanego API modeli JavaScript](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) oraz [typów metadanych](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

W pliku [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), wstaw poniższy kod bezpośrednio po `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Uruchom `dotnet run chat` z `csharp`. **Oczekiwany wynik:** Liczba aliasów i maksymalnie dziesięć z nich pojawią się przed dalszą częścią przykładu, która pobiera i wczytuje wybrany model. Ten fragment rozszerza istniejącą metodę i nie jest samodzielnym programem.

</details>

Aby sprawdzić metadane w różnych ścieżkach, użyj `foundry model info phi-3.5-mini` i `foundry model list --variants` nie polegaj na polach ze starego `FoundryModelInfo` API.

### Ćwiczenie 3: Pobieranie, wczytywanie i zwalnianie

Prześledź teraz drogę modelu. Pamięć **podręczna** to miejsce na dysku; wczytanie przenosi wybrany model do środowiska uruchomieniowego, aby można było użyć go do wnioskowania. Zwolnienie modelu usuwa go z pamięci, ale nie kasuje pobranej kopii z pamięci podręcznej.

1. Wybierz alias z `foundry model list` lub katalogu SDK. Alias **to** krótka nazwa, na przykład `phi-4-mini`, `phi-3.5-mini`, lub `qwen2.5-0.5b`.
2. Pobierz obiekt modelu za pomocą `manager.catalog.get_model(alias)` w Pythonie, `await manager.catalog.getModel(alias)` w JavaScript lub `await catalog.GetModelAsync(alias)` w C#.
3. Sprawdź, czy wyszukiwanie się powiodło. W razie potrzeby pobierz model, a następnie go wczytaj. Po użyciu zwolnij go i wyczyść zasoby.

Pełny przykład czatu znajdziesz w odpowiednim przykładzie warsztatowym: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)lub [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Część 3 przeprowadzi cię przez jego uruchomienie. Przykłady w Pythonie i JavaScript używają `finally` do czyszczenia zasobów; przykład w C# zwalnia model w zwykłej ścieżce wykonania, dlatego podczas dostosowywania dodaj obsługę błędów i bezpieczne zwalnianie zasobów.

| Krok | Python | JavaScript | C# |
|------|--------|------------|----|
| Pobieranie | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Wczytywanie | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Zwalnianie | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Są to pojedyncze operacje wykonywane na modelu uzyskanym w kroku 2, a nie samodzielne programy. Pobrana kopia pozostaje w pamięci podręcznej po zwolnieniu modelu, więc można jej użyć ponownie podczas kolejnego uruchomienia.

Najpierw wypróbuj pełny cykl życia za pomocą CLI; jeśli alias jest niedostępny, zastąp go innym:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Oczekiwany wynik:** Model pozostaje na liście modeli w pamięci podręcznej po jego zwolnieniu. Pierwsze pobieranie może zająć trochę czasu. Te polecenia zarządzają demonem CLI; aplikacje SDK zarządzają własnym środowiskiem uruchomieniowym w procesie i mogą mieć inną konfigurację lub lokalizację pamięci podręcznej. Nie zakładaj, że lista wczytanych modeli demona jest taka sama jak lista modeli wczytanych przez aplikację SDK. Zobacz [dokumentację CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Aby sprawdzić ten sam cykl życia z poziomu SDK, użyj pełnego przykładu w JavaScript z ćwiczenia 5 poniżej. Za pomocą własnego menedżera sprawdza on modele zapisane w pamięci podręcznej i wczytane przed operacją oraz po niej.

> **Wskazówka:** Pierwsze pobieranie może zająć kilka minut i wymagać znacznej ilości miejsca na dysku. Dostępność, rozmiar modeli i zgodny sprzęt mogą się zmieniać, dlatego sprawdzaj aktualny katalog zamiast polegać na stałej liście. W [projekcie nadrzędnym](https://github.com/microsoft/Foundry-Local) opisano rodziny modeli, w tym GPT-OSS, Qwen, DeepSeek, Mistral i Phi; nie każdy model ani wariant jest dostępny na każdym urządzeniu.

### Ćwiczenie 4: Poznaj warianty i sprzęt

Wariant **to** model przygotowany dla określonego środowiska uruchomieniowego lub urządzenia. Dostawca **wykonawczy** ((EP)) łączy wnioskowanie ze sprzętem, takim jak procesor CPU, GPU lub NPU. Alias umożliwia SDK wybór odpowiedniego dostępnego wariantu; nie gwarantuje jednak użycia konkretnego urządzenia ani najlepszej wydajności w każdej konfiguracji.

Uruchom `foundry model list --variants` i `foundry model info <alias>` , aby sprawdzić dostępne opcje. Informacje o metadanych i metodach wyboru właściwych dla SDK znajdziesz w dokumentacji zainstalowanej wersji.

Metadane mogą pomóc porównać przeznaczenie, rozmiar, licencję i dostępne warianty modelu przed jego pobraniem. Sprawdź te informacje w aktualnym katalogu; model odpowiedni do czatu nie musi się nadawać do transkrypcji mowy ani wywoływania narzędzi.

Bieżący [przewodnik integracji wnioskowania](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) zawiera przykłady rejestracji dostawców wykonawczych. Obsługa sprzętu i konfiguracja różnią się w zależności od platformy i wersji pakietu. Nie zakładaj, że wymagany jest osobny pakiet WinML ani że dostępny jest konkretny dostawca NPU: sprawdź oficjalną konfigurację projektu i dostawców dostępnych na urządzeniu.

### Ćwiczenie 5: Wnioskowanie natywne czy lokalne HTTP?

Wnioskowanie natywne działa w procesie aplikacji. To dobry punkt wyjścia, jeśli modelu potrzebuje tylko ta aplikacja. Przewodnik [dotyczący natywnego czatu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) zawiera kompletne, aktualne przykłady dla każdego języka.

Lokalna usługa sieciowa udostępnia punkt końcowy REST zgodny z OpenAI. Użyj jej, gdy zestaw SDK OpenAI lub inny klient HTTP ma wywoływać model. Uruchom usługę przed odczytaniem przypisanego jej adresu URL, a następnie dodaj `/v1` dla klienta OpenAI, zgodnie z opisem w części 3. Port przydzielany dynamicznie pozwala uniknąć zakładania, że określony port jest wolny.

> **Uwaga:** SDK JavaScript 2.5.0 używa `ChatSession` w poniższym przykładzie natywnym. Starsze bezpośrednie `ChatClient` jest przestarzałe i zwraca dane w innym formacie. Zobacz [przewodnik dotyczący natywnego czatu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Wypróbuj jednocześnie natywne przesyłanie strumieniowe i inspekcję cyklu życia SDK. Zapisz ten kompletny przykład w JavaScript 2.5.0 jako `native-lifecycle.mjs` w katalogu `javascript` i uruchom `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**Oczekiwany wynik:** Tekst pojawia się fragmentami. Po zwolnieniu modelu nie jest już wyświetlany jako wczytany przez tego menedżera, ale pozostaje w pamięci podręcznej. Na listach mogą się również pojawić inne modele. Ten przykład nie uruchamia usługi sieciowej. Jeśli urządzenie wymaga dodatkowej konfiguracji dostawcy wykonawczego, zapoznaj się z [oficjalnym przewodnikiem integracji](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Rozwiązywanie problemów:** Generowanie natywne może wymagać znacznej ilości pamięci na pamięć podręczną kontekstu modelu. Jeśli alokacja się nie powiedzie, zamknij inne aplikacje intensywnie korzystające z pamięci lub spróbuj użyć mniejszego modelu, takiego jak `qwen2.5-0.5b`, zmieniając alias. Wyniki i wymagania dotyczące pamięci różnią się w zależności od modelu i urządzenia.

Użytkownicy Pythona i C# mogą prześledzić kompletne przykłady w [przewodniku po natywnym czacie](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), a następnie porównać wyniki z przykładem HTTP z części 3.

### Ćwiczenie 6: Sprawdzanie wersji modeli i aktualizacji katalogu

Dostępny katalog modeli zmienia się z czasem. W ćwiczeniu dotyczącym katalogu JavaScript 2.5.0 dodaj poniższy fragment po uzyskaniu `model` aby porównać wybrany wariant z najnowszą pasującą wersją w katalogu:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Oczekiwany rezultat:** Identyfikatory mogą być takie same lub różne. To sprawdza metadane katalogu SDK; nie wymusza odświeżenia, pobrania, załadowania ani aktualizacji modelu. Przed wyborem innej wersji sprawdź wariant, rozmiar, licencję i zgodność ze sprzętem. Metoda jest opisana w [źródle katalogu wersjonowanego](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Stare przykłady w Pythonie `refresh_catalog()`, `is_model_upgradeable()`, a `upgrade_model()` przykłady należą do przestarzałego API. Przed próbą jawnego odświeżenia lub aktualizacji sprawdź [aktualną dokumentację](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) i przewodnik migracji dla zainstalowanej wersji; to laboratorium nie zakłada istnienia równoważnej publicznej operacji bez potwierdzonego API.

### Ćwiczenie 7: Porównywanie modelu rozumującego

Wypróbuj drugi alias modelu czatu dostępny na Twoim urządzeniu. Jeśli katalog zawiera `phi-4-mini-reasoning` dla Twojego sprzętu, porównaj go z innym dostępnym modelem czatu, zadając to samo pytanie matematyczne. Karta modelu firmy Microsoft [modelu](https://huggingface.co/microsoft/Phi-4-mini-reasoning) opisuje jego ukierunkowanie na rozumowanie matematyczne.

Na przykład po sprawdzeniu aliasów w `foundry model list`uruchom osobno poniższy fragment:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Oczekiwany rezultat:** Porównaj odpowiedzi z liczbą 391 oraz sprawdź czas odpowiedzi i długość wyniku. Modele mogą udzielać różnych lub błędnych odpowiedzi. Model rozumujący może zawierać znaczniki charakterystyczne dla danego modelu; nie zakładaj, że wszystkie modele udostępniają rozumowanie lub używają tych samych znaczników. Jeśli alias modelu rozumującego jest niedostępny, porównaj zamiast tego dwa dostępne modele czatu.

Jeśli model nie zostanie znaleziony lub nie da się go załadować, ponownie wyświetl katalog i spróbuj użyć zgodnego wariantu. Przed zmianą ustawień sprzętu sprawdź [dokumentację CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) oraz dokumentację SDK dla zainstalowanej wersji.

---

## Najważniejsze wnioski

| Pojęcie | Czego się nauczysz |
|---------|------------------|
| Katalog i pamięć podręczna | Dostępne modele i pobrane modele to dwie różne listy. |
| Cykl życia | Wyszukiwanie → pobieranie → ładowanie → używanie → zwalnianie. |
| Aliasy | Krótkie nazwy ułatwiają wybór odpowiedniego wariantu obsługiwanego przez sprzęt. |
| Natywnie i przez REST | Wnioskowanie w procesie nie wymaga usługi internetowej; klienci zgodni z OpenAI korzystają z opcjonalnego lokalnego punktu końcowego. |
| Wersje | Kolejne generacje SDK mają różne API; używaj przykładów zgodnych z zainstalowanym pakietem. |

## Materiały

- [Aktualna dokumentacja SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Przewodnik migracji SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integracja z Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Natywne uzupełnianie czatu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Następne kroki

Przejdź do [Część 3: Korzystanie z SDK z OpenAI](part3-sdk-and-apis.md) aby połączyć klienta OpenAI z modelem lokalnym.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->