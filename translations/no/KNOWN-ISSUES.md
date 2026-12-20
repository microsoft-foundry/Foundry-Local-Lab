# Kjente problemer – Foundry Local Workshop

Problemer som oppstod under bygging og testing av denne workshopen på en **Snapdragon X Elite (ARM64)** enhet med Windows, Foundry Local SDK v0.9.0, CLI v0.8.117 og .NET SDK 10.0.

> **Sist maskinvarevalidert:** 2026-03-11. Disse rapportene beskriver versjonene som er oppført nedenfor, og ikke nødvendigvis gjeldende SDK. De er ennå ikke validert på nytt på Snapdragon-maskinvare etter SDK-migreringen. De gjeldende JavaScript-eksemplene bruker SDK 2.5.0.

På Windows kjører du `.\validate-npu-workaround.ps1` fra roten av repositoriet for å bygge og teste C# eksemplene. Eksemplene kan laste ned modeller. Skriptet registrerer eventuelle NPU-relaterte loggindikatorer, men disse indikatorene alene beviser ikke hvilken maskinvare som kjørte inferensen.

---

## 1. Snapdragon X Elite-prosessoren gjenkjennes ikke av ONNX Runtime

**Status:** Historisk rapport oppstrøms [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) ble lukket; gjeldende virkemåte er ikke validert på nytt
**Alvorlighetsgrad:** Advarsel (blokkerer ikke)
**Komponent:** ONNX Runtime / cpuinfo
**Historisk gjenskaping:** Hver oppstart av Foundry Local-tjenesten på den testede Snapdragon X Elite-enheten

Med den tidligere SDK-en viste hver oppstart av Foundry Local-tjenesten to advarsler:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Historisk påvirkning:** Inferensen fungerte til tross for advarslene. Den gjeldende kombinasjonen av SDK og enhet er ikke kontrollert.

**Forventet:** Snapdragon X Elite skal gjenkjennes som en støttet ARM64-prosessor uten å vise meldinger på feilnivå.

---

## 2. NullReferenceException for SingleAgent ved første kjøring

**Status:** Historisk rapport oppstrøms [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) ble lukket; gjeldende virkemåte er ikke validert på nytt
**Alvorlighetsgrad:** Kritisk (krasj)
**Komponent:** Foundry Local C# SDK + Microsoft Agent Framework
**Historisk gjenskaping:** Med versjonene som er oppført nedenfor, `dotnet run agent` krasjet umiddelbart etter at modellen ble lastet inn.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Kontekst:** I den historiske versjonen kalte linje 37 `model.IsCachedAsync(default)`. Krasjet skjedde første gang etter at tjenesten var stoppet. Senere kjøringer med samme kode fungerte. Eksempel- og CLI-kommandoene er endret siden den gang; den gjeldende versjonen må fortsatt valideres på maskinvare.

**Påvirkning:** Uregelmessig – tyder på en kappløpstilstand under initialisering av SDK-tjenesten eller katalogforespørselen. Kallet `GetModelAsync()` kan returnere før tjenesten er helt klar.

**Forventet:** `GetModelAsync()` skal enten vente til tjenesten er klar eller returnere en tydelig feilmelding hvis tjenesten ikke er ferdig initialisert.

---

## 3. C# SDK krever en eksplisitt RuntimeIdentifier

**Status:** Historisk rapport oppstrøms [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) ble lukket. På Windows x64 ble et eksemplar som brukte SDK 2.5.0, bygget og kjørte chat med en modell i hurtigbufferen uten eksplisitt RID. ARM64 og macOS er fortsatt ikke verifisert.
**Alvorlighetsgrad:** Mangler i dokumentasjonen
**Komponent:** `Microsoft.AI.Foundry.Local` NuGet-pakke
**Historisk gjenskaping:** Opprett et .NET 8+-prosjekt uten `<RuntimeIdentifier>` i `.csproj`

Byggingen mislykkes med:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Historisk kontekst:** Den tidligere SDK-en leverte opprinnelige binærfiler og krevde at plattformspesifikke ressurser ble løst. Kontrollen på Windows x64 viser ikke om den samme løsningen er nødvendig på andre plattformer eller med andre SDK-versjoner.

Dette er dokumentert på MS Learn ([Slik bruker du opprinnelige chatfullføringer](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), der kjøreinstruksjonene viser:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Brukere må imidlertid huske `-r` flagget hver gang, noe som er lett å glemme.

**Midlertidig løsning:** Legg til en automatisk gjenkjenning som reserve i `.csproj` slik at `dotnet run` fungerer uten flagg:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` er en innebygd MSBuild-egenskap som automatisk løses til RID-en for vertsmaskinen. SDK-ens egne testprosjekter bruker allerede dette mønsteret. Eksplisitte `-r` flagg brukes fortsatt hvis de oppgis.

> **Merk:** Workshopen `.csproj` inkluderer denne reservefunksjonen, slik at `dotnet run` fungerer rett ut av boksen på alle plattformer.

**Forventet:** Malen `.csproj` i MS Learn-dokumentasjonen bør inkludere dette mønsteret for automatisk gjenkjenning, slik at brukerne ikke trenger å huske `-r` flagget.

---

## 4. JavaScript Whisper – lydtranskripsjon returnerer tomt/binærutdata

**Status:** Det historiske tomme/binærutdataene ble ikke gjenskapt på Windows x64 med JavaScript SDK 1.2.4 og en modell i hurtigbufferen `whisper-tiny`; en annen kort WAV-fil ga tekst med noen gjenkjenningsfeil og rapporterte en varighet på null for et opptak på 23,4 sekunder. En kontroll med SDK 2.5.0 på en kort fil `AudioSession` ga også tekst, men feilgjenkjente produktnavn og returnerte ingen varighet. Den opprinnelige historiske filen er fortsatt ikke verifisert.
**Alvorlighetsgrad:** Alvorlig
**Komponent:** JavaScript Whisper-implementasjon (`foundry-local-whisper.mjs`) / `AudioSession`
**Historisk gjenskaping:** Med JavaScript SDK v0.9.x `node foundry-local-whisper.mjs` returnerte tomme data eller binærutdata i stedet for teksttranskripsjon.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Opprinnelig var det bare den femte lydfilen som ga tomt resultat; fra og med v0.9.x returnerte alle fem filene én byte (`\ufffd`) i stedet for transkribert tekst. I den senere x64-kontrollen `zava-customer-inquiry.wav` ga en ikke-tom transkripsjon uten erstatningstegn, men produktnavn ble feilgjenkjent. Den historiske `zava-product-description.wav` finnes ikke i de gjeldende testfilene.

**Forventet:** `AudioSession` skal returnere en brukbar teksttranskripsjon. Sammenlign navn og andre detaljer med opptaket; nøyaktigheten kan variere mellom modeller og lydspor.

---

## 5. Historisk C# målrammeverk for SDK 0.9.0

**Status:** Observasjon med historisk SDK 0.9.0; relatert rapport oppstrøms [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) ble lukket
**Alvorlighetsgrad:** Mangler i dokumentasjonen
**Komponent:** `Microsoft.AI.Foundry.Local` NuGet-pakke v0.9.0
**Installasjonskommando:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet-pakken leveres bare med ett målrammeverk:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Ingen `net9.0` eller `net10.0` TFM er inkludert. Til sammenligning leverer den tilhørende pakken `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) leveres med `net8.0`, `net9.0`, `net10.0`, `net472`, og `netstandard2.0`.

### Kompatibilitetstesting

| Målrammeverk | Bygg | Kjør | Merknader |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Offisielt støttet |
| net9.0 | ✅ | ✅ | Bygges med fremoverkompatibilitet – brukes i workshopeksemplene |
| net10.0 | ✅ | ✅ | Bygges og kjøres med fremoverkompatibilitet med .NET 10.0.3-runtime |

net8.0-samlingen lastes inn på nyere runtime-versjoner ved hjelp av .NETs mekanisme for fremoverkompatibilitet, slik at byggingen lykkes. Dette er imidlertid udokumentert og ikke testet av SDK-teamet.

Den installerte SDK 2.5.0-pakken inneholder `net8.0`, `net9.0` og `netstandard2.0` samlinger. Workshopen retter seg mot .NET 10; alle de tre prosjektene ble bygget på Windows x64, men den gjeldende virkemåten under kjøring på den historiske ARM64-enheten er ikke validert på nytt. Tabellen viser bare de tidligere testene.

---

## Miljødetaljer

| Komponent | Versjon |
|-----------|---------|
| Operativsystem | Windows 11 ARM64 |
| Maskinvare | Snapdragon X Elite (X1E78100) |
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
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->