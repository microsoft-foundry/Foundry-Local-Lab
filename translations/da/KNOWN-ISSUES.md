# Kendte problemer — Foundry Local-workshoppen

Problemer, der blev oplevet under opbygning og test af denne workshop på en **Snapdragon X Elite (ARM64)** enhed med Windows, Foundry Local SDK v0.9.0, CLI v0.8.117 og .NET SDK 10.0.

> **Seneste hardwarevalidering:** 2026-03-11. Disse rapporter beskriver versionerne nedenfor og afspejler ikke nødvendigvis det aktuelle SDK. De er endnu ikke blevet valideret igen på Snapdragon-hardware efter migreringen af SDK'et. De aktuelle JavaScript-eksempler bruger SDK 2.5.0.

På Windows skal du køre `.\validate-npu-workaround.ps1` fra repositoryets rodmappe for at bygge og afprøve C# eksemplerne. Eksemplerne kan downloade modeller. Scriptet registrerer eventuelle NPU-relaterede logindikatorer, men disse indikatorer alene beviser ikke, hvilken hardware der udførte inferensen.

---

## 1. Snapdragon X Elite-CPU genkendes ikke af ONNX Runtime

**Status:** Historisk rapport fra upstream [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) blev lukket; den aktuelle funktion er ikke blevet valideret igen
**Alvorlighed:** Advarsel (ikke-blokerende)
**Komponent:** ONNX Runtime / cpuinfo
**Historisk reproduktion:** Hver start af Foundry Local-tjenesten på den testede Snapdragon X Elite-enhed

Med det tidligere SDK udsendte hver start af Foundry Local-tjenesten to advarsler:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Historisk påvirkning:** Inferensen fungerede trods advarslerne. Den aktuelle kombination af SDK og enhed er ikke blevet kontrolleret.

**Forventet:** Snapdragon X Elite bør genkendes som en understøttet ARM64-CPU uden at udsende meddelelser på fejlniveau.

---

## 2. SingleAgent NullReferenceException ved første kørsel

**Status:** Historisk rapport fra upstream [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) blev lukket; den aktuelle funktion er ikke blevet valideret igen
**Alvorlighed:** Kritisk (nedbrud)
**Komponent:** Foundry Local C# SDK + Microsoft Agent Framework
**Historisk reproduktion:** Med versionerne angivet nedenfor `dotnet run agent` gik ned umiddelbart efter indlæsning af modellen.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Kontekst:** I den historiske version kaldte linje 37 `model.IsCachedAsync(default)`. Nedbruddet opstod ved første kørsel efter stop af tjenesten. Efterfølgende kørsler med den samme kode lykkedes. Eksemplet og CLI-kommandoerne er siden ændret; den aktuelle version skal stadig valideres på hardware.

**Påvirkning:** Periodisk — tyder på en race condition i SDK'ets initialisering af tjenesten eller katalogforespørgsel. Kaldet `GetModelAsync()` kan returnere, før tjenesten er helt klar.

**Forventet:** `GetModelAsync()` bør enten vente, indtil tjenesten er klar, eller returnere en tydelig fejlmeddelelse, hvis tjenesten ikke er færdig med at initialisere.

---

## 3. C# SDK'et kræver en eksplicit RuntimeIdentifier

**Status:** Historisk rapport fra upstream [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) blev lukket. På Windows x64 blev et eksempelprojekt, der brugte SDK 2.5.0, bygget og kunne køre chat med en cachelagret model uden en eksplicit RID. ARM64 og macOS er stadig ikke verificeret.
**Alvorlighed:** Dokumentationsmangel
**Komponent:** `Microsoft.AI.Foundry.Local` NuGet-pakke
**Historisk reproduktion:** Opret et .NET 8+-projekt uden `<RuntimeIdentifier>` i `.csproj`

Bygningen mislykkes med:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Historisk kontekst:** Det tidligere SDK leverede native binære filer og krævede, at platformspecifikke aktiver blev fundet. Kontrollen på Windows x64 ovenfor fastslår ikke, om den samme løsning er nødvendig på andre platforme eller med andre SDK-versioner.

Dette er dokumenteret på MS Learn ([Sådan bruger du native chatfuldførelser](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), hvor kørselsvejledningen viser:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Brugerne skal dog huske `-r` flaget hver gang, hvilket er let at glemme.

**Løsning:** Tilføj en automatisk registreringsreserve til din `.csproj` så `dotnet run` fungerer uden flag:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` er en indbygget MSBuild-egenskab, der automatisk finder værtens RID. SDK'ets egne testprojekter bruger allerede dette mønster. Eksplicitte `-r` flag respekteres stadig, når de angives.

> **Bemærk:** Workshoppen `.csproj` indeholder denne reserve, så `dotnet run` fungerer direkte på alle platforme.

**Forventet:** Skabelonen `.csproj` i MS Learn-dokumentationen bør indeholde dette mønster med automatisk registrering, så brugerne ikke behøver at huske `-r` flaget.

---

## 4. JavaScript Whisper — lydtransskription returnerer tomt/binært output

**Status:** Det historiske tomme/binære output blev ikke reproduceret på Windows x64 med JavaScript SDK 1.2.4 og en cachelagret `whisper-tiny`; en anden kort WAV-fil gav tekst med nogle genkendelsesfejl og rapporterede en varighed på nul for en optagelse på 23,4 sekunder. En kontrol med SDK 2.5.0 på en kort fil `AudioSession` returnerede også tekst, men genkendte produktnavne forkert og returnerede ingen varighed. Den oprindelige historiske fil er stadig ikke verificeret.
**Alvorlighed:** Høj
**Komponent:** JavaScript Whisper-implementering (`foundry-local-whisper.mjs`) / `AudioSession`
**Historisk reproduktion:** Med JavaScript SDK v0.9.x `node foundry-local-whisper.mjs` returnerede tomt eller binært output i stedet for en teksttransskription.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Oprindeligt var det kun den 5. lydfil, der returnerede tomt; fra og med v0.9.x returnerede alle 5 filer én byte (`\ufffd`) i stedet for transskriberet tekst. I den senere x64-kontrol `zava-customer-inquiry.wav` gav en ikke-tom transskription uden erstatningstegn, selvom produktnavne blev genkendt forkert. Den historiske `zava-product-description.wav` findes ikke i de aktuelle testfiler.

**Forventet:** `AudioSession` bør returnere en brugbar teksttransskription. Sammenlign navne og andre detaljer med optagelsen; nøjagtigheden kan variere mellem modeller og lydspor.

---

## 5. Historisk C# SDK 0.9.0-målframework

**Status:** Historisk observation af SDK 0.9.0; relateret upstream-rapport [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) blev lukket
**Alvorlighed:** Dokumentationsmangel
**Komponent:** `Microsoft.AI.Foundry.Local` NuGet-pakke v0.9.0
**Installationskommando:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet-pakken leveres kun med ét målframework:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Der medfølger ingen `net9.0` eller `net10.0` TFM. Til sammenligning leveres den tilhørende pakke `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) med `net8.0`, `net9.0`, `net10.0`, `net472`, og `netstandard2.0`.

### Kompatibilitetstest

| Målframework | Byg | Kør | Bemærkninger |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Officielt understøttet |
| net9.0 | ✅ | ✅ | Bygges via fremadkompatibilitet — bruges i workshop-eksemplerne |
| net10.0 | ✅ | ✅ | Bygges og køres via fremadkompatibilitet med .NET 10.0.3-runtime |

net8.0-samlingen indlæses på nyere runtimes via .NETs mekanisme for fremadkompatibilitet, så bygningen lykkes. Dette er dog udokumenteret og ikke testet af SDK-teamet.

Den installerede SDK 2.5.0-pakke indeholder `net8.0`, `net9.0` og `netstandard2.0` samlinger. Workshoppen målretter .NET 10; alle tre projekter blev bygget på Windows x64, men den aktuelle runtime-adfærd på den historiske ARM64-enhed er ikke blevet valideret igen. Tabellen viser kun de tidligere testresultater.

---

## Miljøoplysninger

| Komponent | Version |
|-----------|---------|
| Operativsystem | Windows 11 ARM64 |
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
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->