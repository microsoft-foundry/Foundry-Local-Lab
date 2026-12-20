# Bekende problemen — Foundry Local-workshop

Problemen die zijn opgetreden bij het bouwen en testen van deze workshop op een **Snapdragon X Elite (ARM64)** apparaat met Windows, Foundry Local SDK v0.9.0, CLI v0.8.117 en .NET SDK 10.0.

> **Laatste hardwarevalidatie:** 2026-03-11. Deze rapporten beschrijven de hieronder vermelde versies, die niet noodzakelijk overeenkomen met de huidige SDK. Na de SDK-migratie zijn ze nog niet opnieuw gevalideerd op Snapdragon-hardware. De huidige JavaScript-voorbeelden gebruiken SDK 2.5.0.

Voer op Windows `.\validate-npu-workaround.ps1` uit vanuit de hoofdmap van de repository om de C# -voorbeelden te bouwen en te testen. De voorbeelden kunnen modellen downloaden. Het script registreert eventuele NPU-gerelateerde logindicatoren, maar die indicatoren bewijzen op zichzelf niet welke hardware de inferentie heeft uitgevoerd.

---

## 1. ONNX Runtime herkent de Snapdragon X Elite-CPU niet

**Status:** Historisch upstream-rapport [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) is gesloten; het huidige gedrag is niet opnieuw gevalideerd
**Ernst:** Waarschuwing (blokkeert niet)
**Component:** ONNX Runtime / cpuinfo
**Historische reproductie:** Elke start van de Foundry Local-service op het geteste Snapdragon X Elite-apparaat

Met de eerdere SDK gaf elke start van de Foundry Local-service twee waarschuwingen:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Historische impact:** Ondanks de waarschuwingen werkte de inferentie. De huidige combinatie van SDK en apparaat is niet getest.

**Verwacht:** De Snapdragon X Elite moet worden herkend als een ondersteunde ARM64-CPU, zonder berichten met ernstniveau error te genereren.

---

## 2. NullReferenceException bij de eerste uitvoering van SingleAgent

**Status:** Historisch upstream-rapport [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) is gesloten; het huidige gedrag is niet opnieuw gevalideerd
**Ernst:** Kritiek (crash)
**Component:** Foundry Local C# SDK + Microsoft Agent Framework
**Historische reproductie:** Met de hieronder vermelde versies `dotnet run agent` crashte het direct na het laden van het model.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Context:** In de historische versie riep regel 37 `model.IsCachedAsync(default)`aan. De crash trad op bij de eerste uitvoering nadat de service was gestopt. Volgende uitvoeringen met dezelfde code slaagden wel. De voorbeeld- en CLI-opdrachten zijn sindsdien gewijzigd; de huidige versie moet nog op hardware worden gevalideerd.

**Impact:** Niet-reproduceerbaar bij elke uitvoering — dit wijst mogelijk op een raceconditie tijdens de service-initialisatie of catalogusquery van de SDK. De `GetModelAsync()` aanroep kan terugkeren voordat de service volledig gereed is.

**Verwacht:** `GetModelAsync()` moet wachten totdat de service gereed is, of een duidelijke foutmelding geven als de initialisatie van de service nog niet is voltooid.

---

## 3. C# SDK vereist een expliciete RuntimeIdentifier

**Status:** Historisch upstream-rapport [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) is gesloten. Op Windows x64 is een voorbeeldproject met SDK 2.5.0 gebouwd en is chatten met een model uit de cache uitgevoerd zonder expliciete RID. ARM64 en macOS zijn nog niet geverifieerd.
**Ernst:** Documentatiehiaat
**Component:** `Microsoft.AI.Foundry.Local` NuGet-pakket
**Historische reproductie:** Maak een .NET 8+-project zonder `<RuntimeIdentifier>` in de `.csproj`

Build mislukt met:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Historische context:** De eerdere SDK leverde native binaire bestanden mee en vereiste dat platformspecifieke assets werden opgehaald. De hierboven beschreven controle op Windows x64 toont niet aan of dezelfde tijdelijke oplossing nodig is op andere platforms of met andere SDK-versies.

Dit is gedocumenteerd op MS Learn ([Native chatcompletions gebruiken](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), waar de uitvoerinstructies het volgende tonen:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Gebruikers moeten echter telkens de vlag `-r` onthouden, wat gemakkelijk te vergeten is.

**Tijdelijke oplossing:** Voeg een automatische detectie als terugvaloptie toe aan je `.csproj` zodat die `dotnet run` zonder vlaggen werkt:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` is een ingebouwde MSBuild-eigenschap die automatisch wordt ingesteld op de RID van de hostcomputer. De eigen testprojecten van de SDK gebruiken dit patroon al. Expliciete `-r` vlaggen worden nog steeds gebruikt als ze zijn opgegeven.

> **Opmerking:** De workshop `.csproj` bevat deze terugvaloptie, zodat die `dotnet run` op elk platform direct werkt.

**Verwacht:** De `.csproj` template in de MS Learn-documentatie moet dit patroon voor automatische detectie bevatten, zodat gebruikers de `-r` vlag niet hoeven te onthouden.

---

## 4. JavaScript Whisper — audiotranscriptie levert lege/binaire uitvoer op

**Status:** De historisch lege/binaire uitvoer kon niet opnieuw worden gereproduceerd op Windows x64 met JavaScript SDK 1.2.4 en een model uit de cache; een ander kort WAV-bestand leverde tekst op met enkele herkenningsfouten en rapporteerde een duur van nul voor een opname van 23,4 seconden. Een controle met SDK 2.5.0 op een kort bestand `whisper-tiny`leverde ook tekst op, maar herkende productnamen verkeerd en gaf geen duur terug. Het oorspronkelijke historische bestand is nog niet geverifieerd. `AudioSession` Ernst
**Belangrijk:** Component
**JavaScript Whisper-implementatie:** Historische reproductie (`foundry-local-whisper.mjs`) / `AudioSession`
**Met JavaScript SDK v0.9.x:** leverde `node foundry-local-whisper.mjs` lege of binaire uitvoer op in plaats van een teksttranscriptie.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Oorspronkelijk leverde alleen het vijfde audiobestand lege uitvoer op; vanaf v0.9.x leverden alle vijf bestanden één byte op (`\ufffd`) in plaats van getranscribeerde tekst. Bij de latere x64-controle `zava-customer-inquiry.wav` werd een niet-leeg transcript zonder vervangende tekens gegenereerd, hoewel productnamen verkeerd werden herkend. Het historische `zava-product-description.wav` is niet aanwezig in de huidige testbestanden.

**Verwacht:** `AudioSession` moet een bruikbare teksttranscriptie opleveren. Vergelijk namen en andere details met de opname; de nauwkeurigheid kan per model en track verschillen.

---

## 5. Historisch C# SDK 0.9.0-doelframework

**Status:** Historische waarneming met SDK 0.9.0; gerelateerd upstream-rapport [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) is gesloten
**Ernst:** Documentatiehiaat
**Component:** `Microsoft.AI.Foundry.Local` NuGet-pakket v0.9.0
**Installatieopdracht:** `dotnet add package Microsoft.AI.Foundry.Local`

Het NuGet-pakket bevat slechts één doelframework:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Er is geen `net9.0` of `net10.0` TFM opgenomen. Het bijbehorende pakket `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) bevat `net8.0`, `net9.0`, `net10.0`, `net472`en `netstandard2.0`.

### Compatibiliteitstests

| Doelframework | Build | Uitvoering | Opmerkingen |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Officieel ondersteund |
| net9.0 | ✅ | ✅ | Wordt gebouwd via voorwaartse compatibiliteit — gebruikt in de voorbeelden van de workshop |
| net10.0 | ✅ | ✅ | Wordt gebouwd en uitgevoerd via voorwaartse compatibiliteit met de .NET 10.0.3-runtime |

De net8.0-assembly wordt dankzij het mechanisme voor voorwaartse compatibiliteit van .NET geladen op nieuwere runtimes, zodat de build slaagt. Dit is echter niet gedocumenteerd en niet getest door het SDK-team.

Het geïnstalleerde pakket van SDK 2.5.0 bevat `net8.0`, `net9.0` en `netstandard2.0` -assemblies. De workshop is gericht op .NET 10; alle drie de projecten zijn gebouwd op Windows x64, maar het huidige runtimegedrag op het historische ARM64-apparaat is niet opnieuw gevalideerd. De tabel bevat alleen de eerdere testresultaten.

---

## Omgevingsgegevens

| Component | Versie |
|-----------|---------|
| Besturingssysteem | Windows 11 ARM64 |
| Hardware | Snapdragon X Elite (X1E78100) |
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
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->