# Kända problem – Foundry Local Workshop

Problem som uppstod när den här workshopen byggdes och testades på en **Snapdragon X Elite (ARM64)** enhet med Windows, med Foundry Local SDK v0.9.0, CLI v0.8.117 och .NET SDK 10.0.

> **Senaste hårdvaruvalidering:** 2026-03-11. Dessa rapporter beskriver versionerna som anges nedan, inte nödvändigtvis den aktuella SDK-versionen. De har ännu inte validerats på nytt på Snapdragon-hårdvara efter SDK-migreringen. De aktuella JavaScript-exemplen använder SDK 2.5.0.

I Windows kör du `.\validate-npu-workaround.ps1` från arkivets rot för att bygga och köra C# exemplen. Exemplen kan ladda ned modeller. Skriptet registrerar eventuella NPU-relaterade loggindikatorer, men dessa indikatorer bevisar inte i sig vilken hårdvara som körde inferensen.

---

## 1. Snapdragon X Elite-processor identifieras inte av ONNX Runtime

**Status:** Historisk rapport uppströms [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) stängdes; det aktuella beteendet har inte validerats på nytt
**Allvarlighetsgrad:** Varning (inte blockerande)
**Komponent:** ONNX Runtime / cpuinfo
**Historisk reproduktion:** Varje start av Foundry Local-tjänsten på den testade Snapdragon X Elite-enheten

Med den tidigare SDK-versionen visade varje start av Foundry Local-tjänsten två varningar:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Historisk påverkan:** Inferensen fungerade trots varningarna. Den aktuella kombinationen av SDK och enhet har inte kontrollerats.

**Förväntat:** Snapdragon X Elite bör identifieras som en ARM64-processor som stöds, utan att felmeddelanden visas.

---

## 2. NullReferenceException för SingleAgent vid första körningen

**Status:** Historisk rapport uppströms [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) stängdes; det aktuella beteendet har inte validerats på nytt
**Allvarlighetsgrad:** Kritisk (krasch)
**Komponent:** Foundry Local C# SDK + Microsoft Agent Framework
**Historisk reproduktion:** Med versionerna som anges nedan `dotnet run agent` kraschade direkt efter att modellen lästs in.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Kontext:** I den historiska versionen anropade rad 37 `model.IsCachedAsync(default)`. Kraschen inträffade vid den första körningen efter att tjänsten stoppats. Efterföljande körningar med samma kod lyckades. Exemplet och CLI-kommandona har ändrats sedan dess; den aktuella versionen behöver fortfarande valideras på hårdvara.

**Påverkan:** Återkommer sporadiskt — tyder på ett kapplöpningstillstånd vid SDK:ns tjänsteinitiering eller katalogfråga. Anropet `GetModelAsync()` kan returnera innan tjänsten är helt klar.

**Förväntat:** `GetModelAsync()` bör antingen vänta tills tjänsten är klar eller returnera ett tydligt felmeddelande om tjänsten inte har slutfört initieringen.

---

## 3. C# SDK:n kräver en explicit RuntimeIdentifier

**Status:** Historisk rapport uppströms [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) stängdes. I Windows x64 byggdes och kördes en kopia av ett exempel med SDK 2.5.0 och chatt med en cachad modell utan någon explicit RID. ARM64 och macOS har inte verifierats.
**Allvarlighetsgrad:** Dokumentationslucka
**Komponent:** `Microsoft.AI.Foundry.Local` NuGet-paket
**Historisk reproduktion:** Skapa ett .NET 8+-projekt utan `<RuntimeIdentifier>` i `.csproj`

Bygget misslyckas med:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Historisk kontext:** Den tidigare SDK-versionen levererades med inbyggda binärfiler och krävde att plattformsspecifika tillgångar identifierades. Kontrollen på Windows x64 ovan fastställer inte om samma lösning behövs på andra plattformar eller med andra SDK-versioner.

Detta dokumenteras på MS Learn ([Så här använder du inbyggda chattkompletteringar](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), där körinstruktionerna visar:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Användarna måste dock komma ihåg `-r` flaggan varje gång, vilket är lätt att glömma.

**Lösning:** Lägg till en automatisk identifieringsreservlösning i din `.csproj` så att `dotnet run` fungerar utan några flaggor:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` är en inbyggd MSBuild-egenskap som automatiskt identifierar värddatorns RID. SDK:ns egna testprojekt använder redan detta mönster. Explicit angivna `-r` flaggor används fortfarande om de anges.

> **Obs!:** Workshopen `.csproj` innehåller den här reservlösningen så att `dotnet run` fungerar direkt på alla plattformar.

**Förväntat:** Mallen `.csproj` i MS Learn-dokumentationen bör innehålla det här mönstret för automatisk identifiering, så att användarna inte behöver komma ihåg `-r` flaggan.

---

## 4. JavaScript Whisper – ljudtranskribering returnerar tom/binär utdata

**Status:** Den historiskt tomma/binära utdatan kunde inte återskapas i Windows x64 med JavaScript SDK 1.2.4 och en cachad `whisper-tiny`; en annan kort WAV-fil gav text med några igenkänningsfel och angav en längd på noll för en 23,4 sekunder lång inspelning. En kontroll med SDK 2.5.0 på en kort fil `AudioSession` gav också text, men kände fel på produktnamn och angav ingen längd. Den ursprungliga historiska filen har inte verifierats.
**Allvarlighetsgrad:** Hög
**Komponent:** JavaScript-implementeringen av Whisper (`foundry-local-whisper.mjs`) / `AudioSession`
**Historisk reproduktion:** Med JavaScript SDK v0.9.x `node foundry-local-whisper.mjs` returnerade tom eller binär utdata i stället för en texttranskribering.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Ursprungligen gav bara den femte ljudfilen tom utdata; från och med v0.9.x returnerade alla fem filer en enda byte (`\ufffd`) i stället för transkriberad text. I den senare x64-kontrollen `zava-customer-inquiry.wav` producerade en icke-tom transkribering utan ersättningstecken, även om produktnamnen kändes igen fel. Den historiska `zava-product-description.wav` finns inte bland de aktuella testfilerna.

**Förväntat:** `AudioSession` bör returnera en användbar texttranskribering. Jämför namn och andra detaljer med inspelningen; träffsäkerheten kan variera mellan modeller och spår.

---

## 5. Historiskt C# SDK 0.9.0-målramverk

**Status:** Historisk observation av SDK 0.9.0; relaterad rapport uppströms [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) stängdes
**Allvarlighetsgrad:** Dokumentationslucka
**Komponent:** `Microsoft.AI.Foundry.Local` NuGet-paket v0.9.0
**Installationskommando:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet-paketet levereras endast med ett enda målramverk:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Ingen `net9.0` eller `net10.0` TFM ingår. Däremot levereras det tillhörande paketet `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) med `net8.0`, `net9.0`, `net10.0`, `net472`, och `netstandard2.0`.

### Kompatibilitetstestning

| Målramverk | Bygg | Kör | Kommentarer |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Stöds officiellt |
| net9.0 | ✅ | ✅ | Byggs med hjälp av framåtkompatibilitet – används i workshopens exempel |
| net10.0 | ✅ | ✅ | Byggs och körs med hjälp av framåtkompatibilitet med .NET 10.0.3-körningen |

net8.0-assemblen läses in i nyare körningar genom .NET:s mekanism för framåtkompatibilitet, så bygget lyckas. Detta är dock inte dokumenterat eller testat av SDK-teamet.

Det installerade SDK 2.5.0-paketet innehåller `net8.0`, `net9.0` och `netstandard2.0` assemblies. Workshopen riktar in sig på .NET 10; alla tre projekten byggdes i Windows x64, men det aktuella körningsbeteendet på den historiska ARM64-enheten har inte validerats på nytt. Tabellen visar endast de tidigare testerna.

---

## Miljöinformation

| Komponent | Version |
|-----------|---------|
| Operativsystem | Windows 11 ARM64 |
| Hårdvara | Snapdragon X Elite (X1E78100) |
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
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->