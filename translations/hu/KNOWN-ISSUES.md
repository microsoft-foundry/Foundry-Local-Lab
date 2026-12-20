# Ismert problémák — Foundry Local Workshop

A workshop felépítése és tesztelése során tapasztalt problémák egy **Snapdragon X Elite (ARM64)** eszközön, amelyen Windows, Foundry Local SDK v0.9.0, CLI v0.8.117 és .NET SDK 10.0 fut.

> **Utolsó hardveres ellenőrzés:** 2026-03-11. Ezek a jelentések az alább felsorolt verziókat írják le, nem feltétlenül a jelenlegi SDK-t. Az SDK átállítása óta még nem ellenőriztük újra őket Snapdragon hardveren. A jelenlegi JavaScript-minták az SDK 2.5.0-t használják.

Windows rendszeren futtassa a `.\validate-npu-workaround.ps1` parancsot a tároló gyökeréből a C# minták felépítéséhez és futtatásához. A minták modelleket tölthetnek le. A szkript rögzíti az NPU-hoz kapcsolódó naplójelzéseket, de ezek önmagukban nem bizonyítják, hogy az inferenciát melyik hardver végezte.

---

## 1. Az ONNX Runtime nem ismeri fel a Snapdragon X Elite CPU-t

**Állapot:** Korábbi upstream jelentés [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) lezárult; a jelenlegi működést nem ellenőriztük újra
**Súlyosság:** Figyelmeztetés (nem akadályozza a működést)
**Összetevő:** ONNX Runtime / cpuinfo
**Korábbi reprodukció:** A Foundry Local szolgáltatás minden indításakor a tesztelt Snapdragon X Elite eszközön

A korábbi SDK-val a Foundry Local szolgáltatás minden indításakor két figyelmeztetés jelent meg:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Korábbi hatás:** A figyelmeztetések ellenére az inferencia működött. A jelenlegi SDK és eszköz kombinációját nem ellenőriztük.

**Elvárt működés:** A Snapdragon X Elite processzornak támogatott ARM64 CPU-ként kell megjelennie, hibaüzenet-szintű üzenetek kibocsátása nélkül.

---

## 2. NullReferenceException a SingleAgent első futtatásakor

**Állapot:** Korábbi upstream jelentés [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) lezárult; a jelenlegi működést nem ellenőriztük újra
**Súlyosság:** Kritikus (összeomlás)
**Összetevő:** Foundry Local C# SDK + Microsoft Agent Framework
**Korábbi reprodukció:** Az alább felsorolt verziókkal a `dotnet run agent` a modell betöltése után azonnal összeomlott.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Háttér:** A korábbi verzióban a 37. sor meghívta a `model.IsCachedAsync(default)`metódust. Az összeomlás a szolgáltatás leállítása utáni első futtatáskor történt. Ugyanazzal a kóddal a későbbi futtatások sikeresek voltak. A minta és a CLI-parancsok azóta megváltoztak; a jelenlegi verzió hardveres ellenőrzése még szükséges.

**Hatás:** Időszakos — versenyhelyzetre utal az SDK szolgáltatás-inicializálása vagy katalóguslekérdezése során. A `GetModelAsync()` hívás még azelőtt visszatérhet, hogy a szolgáltatás teljesen készen állna.

**Elvárt működés:** `GetModelAsync()` vagy várjon addig, amíg a szolgáltatás készen áll, vagy adjon egyértelmű hibaüzenetet, ha a szolgáltatás inicializálása még nem fejeződött be.

---

## 3. C# Az SDK használatához explicit RuntimeIdentifier szükséges

**Állapot:** Korábbi upstream jelentés [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) lezárult. Windows x64 rendszeren az SDK 2.5.0-t használó mintamásolat explicit RID nélkül is felépült, és a gyorsítótárazott modellel folytatott csevegés is működött. Az ARM64 és a macOS még nincs ellenőrizve.
**Súlyosság:** Dokumentációs hiányosság
**Összetevő:** `Microsoft.AI.Foundry.Local` NuGet-csomag
**Korábbi reprodukció:** Hozzon létre egy .NET 8+ projektet `<RuntimeIdentifier>` nélkül a `.csproj`

A felépítés sikertelen, a következő üzenettel:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Korábbi háttér:** A korábbi SDK natív binárisokat tartalmazott, ezért fel kellett oldani a platformfüggő eszközöket. A fenti Windows x64-es ellenőrzés nem bizonyítja, hogy ugyanerre a megoldásra van-e szükség más platformokon vagy más SDK-verziókkal.

Erről a Microsoft Learn dokumentációja ír ([Natív csevegésbefejezések használata](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), ahol a futtatási utasítások a következőt mutatják:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

A felhasználóknak azonban minden alkalommal meg kell adniuk a `-r` jelzőt, amit könnyű elfelejteni.

**Megkerülő megoldás:** Adjon automatikus felismerést használó tartalék megoldást a `.csproj` fájlhoz, hogy a `dotnet run` jelzők nélkül is működjön:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` egy beépített MSBuild-tulajdonság, amely automatikusan feloldja a gazdagép gépének RID-értékét. Az SDK saját tesztprojektjei már ezt a mintát használják. A megadott explicit `-r` jelzők továbbra is érvényesülnek.

> **Megjegyzés:** A workshop `.csproj` tartalmazza ezt a tartalék megoldást, így a `dotnet run` minden platformon azonnal működik.

**Elvárt működés:** A Microsoft Learn dokumentációjában szereplő `.csproj` sablonnak tartalmaznia kellene ezt az automatikus felismerési mintát, hogy a felhasználóknak ne kelljen észben tartaniuk a `-r` jelzőt.

---

## 4. JavaScript Whisper — a hangátírás üres/bináris kimenetet ad

**Állapot:** A korábban tapasztalt üres/bináris kimenet nem jelentkezett újra Windows x64 rendszeren, JavaScript SDK 1.2.4-gyel és gyorsítótárazott `whisper-tiny`használatakor; egy másik rövid WAV-fájl szöveget eredményezett néhány felismerési hibával, és 23,4 másodperces felvétel esetén nulla időtartamot jelzett. Egy rövid fájllal végzett SDK 2.5.0-s `AudioSession` ellenőrzés szintén szöveget adott, de hibásan ismerte fel a termékneveket, és nem adott meg időtartamot. Az eredeti, korábban használt fájl ellenőrzése továbbra sem történt meg.
**Súlyosság:** Jelentős
**Összetevő:** JavaScript Whisper-megvalósítás (`foundry-local-whisper.mjs`) / `AudioSession`
**Korábbi reprodukció:** A JavaScript SDK v0.9.x verziójával a `node foundry-local-whisper.mjs` átírt szöveg helyett üres vagy bináris kimenetet adott.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Eredetileg csak az 5. hangfájl adott üres eredményt; a v0.9.x verziótól kezdve mind az 5 fájl egyetlen bájtot adott vissza (`\ufffd`) átírt szöveg helyett. A későbbi x64-es ellenőrzés során a `zava-customer-inquiry.wav` nem üres átiratot adott helyettesítő karakterek nélkül, bár a termékneveket hibásan ismerte fel. A korábbi `zava-product-description.wav` nem szerepel a jelenlegi tesztfájlok között.

**Elvárt működés:** `AudioSession` használható szöveges átiratot kellene visszaadnia. Hasonlítsa össze a neveket és egyéb részleteket a felvétellel; a pontosság modellenként és sávonként változhat.

---

## 5. A korábbi C# SDK 0.9.0 célkeretrendszere

**Állapot:** A korábbi SDK 0.9.0-s megfigyelés; kapcsolódó upstream jelentés [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) lezárult
**Súlyosság:** Dokumentációs hiányosság
**Összetevő:** `Microsoft.AI.Foundry.Local` NuGet-csomag v0.9.0
**Telepítési parancs:** `dotnet add package Microsoft.AI.Foundry.Local`

A NuGet-csomag egyetlen célkeretrendszerhez készült:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Nincs benne `net9.0` vagy `net10.0` TFM. Ezzel szemben a kiegészítő csomag `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) a következőket tartalmazza: `net8.0`, `net9.0`, `net10.0`, `net472`, valamint `netstandard2.0`.

### Kompatibilitási tesztelés

| Célkeretrendszer | Felépítés | Futtatás | Megjegyzések |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Hivatalosan támogatott |
| net9.0 | ✅ | ✅ | Továbbkompatibilitással felépül — a workshop mintái ezt használják |
| net10.0 | ✅ | ✅ | A .NET 10.0.3 futtatókörnyezet továbbkompatibilitásával felépül és fut |

A net8.0-s assembly a .NET továbbkompatibilitási mechanizmusán keresztül betöltődik az újabb futtatókörnyezetekben, ezért a felépítés sikeres. Ezt azonban az SDK csapata nem dokumentálta és nem tesztelte.

A telepített SDK 2.5.0-s csomag tartalmaz `net8.0`, `net9.0` és `netstandard2.0` assemblyket. A workshop .NET 10-et céloz meg; mindhárom projekt felépült Windows x64 rendszeren, de a jelenlegi futásidejű működést a korábban használt ARM64 eszközön nem ellenőriztük újra. A táblázat csak a korábbi teszteket rögzíti.

---

## Környezeti adatok

| Összetevő | Verzió |
|-----------|---------|
| Operációs rendszer | Windows 11 ARM64 |
| Hardver | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->