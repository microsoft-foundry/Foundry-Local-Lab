# Znane problemy — warsztaty Foundry Local

Problemy napotkane podczas tworzenia i testowania tych warsztatów na urządzeniu **Snapdragon X Elite (ARM64)** z systemem Windows, przy użyciu Foundry Local SDK v0.9.0, CLI v0.8.117 i .NET SDK 10.0.

> **Ostatnia walidacja sprzętowa:** 2026-03-11. Opisane problemy dotyczą wymienionych poniżej wersji, niekoniecznie bieżącego SDK. Po migracji SDK nie zostały jeszcze ponownie zweryfikowane na sprzęcie Snapdragon. Bieżące przykłady JavaScript używają SDK 2.5.0.

W systemie Windows uruchom `.\validate-npu-workaround.ps1` z katalogu głównego repozytorium, aby zbudować i przetestować przykłady w języku C# #. Przykłady mogą pobierać modele. Skrypt rejestruje wszelkie wskaźniki w logach związane z NPU, ale same te wskaźniki nie dowodzą, na jakim sprzęcie wykonywano wnioskowanie.

---

## 1. Procesor Snapdragon X Elite nierozpoznawany przez ONNX Runtime

**Stan:** Historyczne zgłoszenie upstream [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) zostało zamknięte; bieżące działanie nie zostało ponownie zweryfikowane
**Waga:** Ostrzeżenie (nieblokujące)
**Komponent:** ONNX Runtime / cpuinfo
**Historyczne odtworzenie problemu:** Każde uruchomienie usługi Foundry Local na testowanym urządzeniu Snapdragon X Elite

W starszej wersji SDK każde uruchomienie usługi Foundry Local powodowało wyświetlenie dwóch ostrzeżeń:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Historyczny wpływ:** Wnioskowanie działało pomimo ostrzeżeń. Bieżąca kombinacja SDK i urządzenia nie została sprawdzona.

**Oczekiwane działanie:** Procesor Snapdragon X Elite powinien być rozpoznawany jako obsługiwany procesor ARM64, bez wyświetlania komunikatów o poziomie błędu.

---

## 2. Wyjątek NullReferenceException w SingleAgent przy pierwszym uruchomieniu

**Stan:** Historyczne zgłoszenie upstream [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) zostało zamknięte; bieżące działanie nie zostało ponownie zweryfikowane
**Waga:** Krytyczna (awaria)
**Komponent:** Foundry Local C# # SDK + Microsoft Agent Framework
**Historyczne odtworzenie problemu:** Przy użyciu wymienionych poniżej wersji `dotnet run agent` ulegał awarii natychmiast po załadowaniu modelu.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Kontekst:** W wersji historycznej wiersz 37 wywoływał `model.IsCachedAsync(default)`. Awaria występowała przy pierwszym uruchomieniu po zatrzymaniu usługi. Kolejne uruchomienia z tym samym kodem kończyły się powodzeniem. Od tego czasu zmieniły się przykładowy kod i polecenia CLI; bieżąca wersja nadal wymaga walidacji na sprzęcie.

**Wpływ:** Sporadyczny — może wskazywać na wyścig w procesie inicjalizacji usługi SDK lub odpytywania katalogu. Wywołanie `GetModelAsync()` może zwrócić wynik, zanim usługa będzie w pełni gotowa.

**Oczekiwane działanie:** `GetModelAsync()` powinno albo blokować działanie do momentu gotowości usługi, albo zwracać czytelny komunikat o błędzie, jeśli inicjalizacja usługi nie została zakończona.

---

## 3. C# # SDK wymaga jawnego RuntimeIdentifier

**Stan:** Historyczne zgłoszenie upstream [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) zostało zamknięte. W systemie Windows x64 przykładowy projekt używający SDK 2.5.0 został zbudowany i uruchomił czat z modelem z pamięci podręcznej bez jawnego RID. ARM64 i macOS pozostają niezweryfikowane.
**Waga:** Brak w dokumentacji
**Komponent:** `Microsoft.AI.Foundry.Local` Pakiet NuGet
**Historyczne odtworzenie problemu:** Utwórz projekt .NET 8+ bez `<RuntimeIdentifier>` w `.csproj`

Kompilacja kończy się błędem:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Kontekst historyczny:** Starsza wersja SDK zawierała pliki binarne natywne i wymagała określenia zasobów specyficznych dla platformy. Powyższy test w systemie Windows x64 nie rozstrzyga, czy to samo obejście jest potrzebne na innych platformach lub w innych wersjach SDK.

Jest to opisane w MS Learn ([Jak używać natywnych uzupełnień czatu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), gdzie instrukcje uruchamiania zawierają:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Użytkownicy muszą jednak pamiętać o fladze `-r` za każdym razem, o czym łatwo zapomnieć.

**Obejście:** Dodaj mechanizm awaryjnego automatycznego wykrywania do `.csproj` aby `dotnet run` działało bez żadnych flag:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` to wbudowana właściwość MSBuild, która automatycznie ustala RID komputera hosta. Własne projekty testowe SDK już stosują ten wzorzec. Jawne `-r` flagi są nadal uwzględniane, jeśli zostaną podane.

> **Uwaga:** Warsztaty `.csproj` zawierają ten mechanizm awaryjny, dzięki czemu `dotnet run` działa od razu na dowolnej platformie.

**Oczekiwane działanie:** Szablon `.csproj` w dokumentacji MS Learn powinien zawierać ten wzorzec automatycznego wykrywania, aby użytkownicy nie musieli pamiętać o `-r` fladze.

---

## 4. JavaScript Whisper — transkrypcja audio zwraca pusty// wynik binarny

**Stan:** Historyczny problem pustego/wyniku binarnego nie wystąpił ponownie w systemie Windows x64 z JavaScript SDK 1.2.4 i modelem z pamięci podręcznej `whisper-tiny`; inny krótki plik WAV wygenerował tekst z pewnymi błędami rozpoznawania, a dla nagrania trwającego 23,4 sekundy zgłoszono zerowy czas trwania. Test krótkiego pliku w SDK 2.5.0 `AudioSession` również zwrócił tekst, ale błędnie rozpoznał nazwy produktów i nie zwrócił czasu trwania. Oryginalny plik z historycznego zgłoszenia pozostaje niezweryfikowany.
**Waga:** Poważna
**Komponent:** Implementacja JavaScript Whisper (`foundry-local-whisper.mjs`) / `AudioSession`
**Historyczne odtworzenie problemu:** W JavaScript SDK v0.9.x `node foundry-local-whisper.mjs` zwracało pusty wynik lub dane binarne zamiast transkrypcji tekstowej.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Początkowo tylko piąty plik audio zwracał pusty wynik; od wersji v0.9.x wszystkie 5 plików zwracało pojedynczy bajt (`\ufffd`) zamiast transkrybowanego tekstu. W późniejszym teście x64 `zava-customer-inquiry.wav` wygenerowało niepustą transkrypcję bez znaków zastępczych, choć nazwy produktów zostały błędnie rozpoznane. Historycznego pliku `zava-product-description.wav` nie ma w bieżących plikach testowych.

**Oczekiwane działanie:** `AudioSession` powinno zwracać użyteczną transkrypcję tekstową. Porównaj nazwy i inne szczegóły z nagraniem; dokładność może się różnić w zależności od modeli i ścieżek audio.

---

## 5. Historyczne C# # docelowy framework SDK 0.9.0

**Stan:** Obserwacja dotycząca historycznego SDK 0.9.0; powiązane zgłoszenie upstream [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) zostało zamknięte
**Waga:** Brak w dokumentacji
**Komponent:** `Microsoft.AI.Foundry.Local` Pakiet NuGet v0.9.0
**Polecenie instalacji:** `dotnet add package Microsoft.AI.Foundry.Local`

Pakiet NuGet zawiera tylko jeden docelowy framework:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Nie zawiera `net9.0` ani `net10.0` TFM. Natomiast towarzyszący pakiet `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) zawiera `net8.0`, `net9.0`, `net10.0`, `net472`, a `netstandard2.0`.

### Testy zgodności

| Docelowy framework | Kompilacja | Uruchomienie | Uwagi |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Oficjalnie obsługiwany |
| net9.0 | ✅ | ✅ | Kompiluje się dzięki zgodności w przód — używany w przykładach warsztatowych |
| net10.0 | ✅ | ✅ | Kompiluje się i działa dzięki zgodności w przód ze środowiskiem uruchomieniowym .NET 10.0.3 |

Zestaw net8.0 ładuje się w nowszych środowiskach uruchomieniowych dzięki mechanizmowi zgodności w przód platformy .NET, dlatego kompilacja kończy się powodzeniem. Nie jest to jednak udokumentowane ani przetestowane przez zespół SDK.

Zainstalowany pakiet SDK 2.5.0 zawiera `net8.0`, `net9.0` i `netstandard2.0` zestawy. Warsztaty są przeznaczone dla .NET 10; wszystkie trzy projekty zostały skompilowane w systemie Windows x64, ale bieżące działanie w środowisku uruchomieniowym na historycznym urządzeniu ARM64 nie zostało ponownie zweryfikowane. Tabela przedstawia wyłącznie wcześniejsze testy.

---

## Szczegóły środowiska

| Komponent | Wersja |
|-----------|---------|
| System operacyjny | Windows 11 ARM64 |
| Sprzęt | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# # SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->