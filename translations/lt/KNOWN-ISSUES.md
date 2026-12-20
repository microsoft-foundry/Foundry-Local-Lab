# Žinomos problemos — Foundry Local seminaras

Problemos, su kuriomis susidurta kuriant ir testuojant šį seminarą įrenginyje **Snapdragon X Elite (ARM64)** su Windows, naudojant Foundry Local SDK v0.9.0, CLI v0.8.117 ir .NET SDK 10.0.

> **Paskutinis aparatinės įrangos patvirtinimas:** 2026-03-11. Šiose ataskaitose aprašomos toliau nurodytos versijos, jos nebūtinai atitinka dabartinį SDK. Po SDK migravimo jos dar kartą nebuvo patikrintos naudojant Snapdragon aparatinę įrangą. Dabartiniuose „JavaScript“ pavyzdžiuose naudojamas SDK 2.5.0.

Windows sistemoje paleiskite `.\validate-npu-workaround.ps1` iš saugyklos šakninio katalogo, kad sukurtumėte ir išbandytumėte C# pavyzdžius. Pavyzdžiai gali atsisiųsti modelių. Scenarijus užfiksuoja bet kokius su NPU susijusius žurnalo rodiklius, tačiau vien šie rodikliai neįrodo, kokia aparatinė įranga vykdė išvadas.

---

## 1. ONNX Runtime neatpažįsta Snapdragon X Elite procesoriaus

**Būsena:** Istorinė pradinės saugyklos ataskaita [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) uždaryta; dabartinė elgsena nebuvo patikrinta iš naujo
**Rimties lygis:** Įspėjimas (neblokuojantis)
**Komponentas:** ONNX Runtime / cpuinfo
**Istorinis atkūrimo būdas:** Kiekvieną kartą paleidus Foundry Local tarnybą išbandytame Snapdragon X Elite įrenginyje

Naudojant ankstesnį SDK, kiekvieną kartą paleidus Foundry Local tarnybą būdavo pateikiami du įspėjimai:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Istorinis poveikis:** Nepaisant įspėjimų, išvados veikė. Dabartinis SDK ir įrenginio derinys nebuvo patikrintas.

**Tikėtina elgsena:** Snapdragon X Elite turėtų būti atpažįstamas kaip palaikomas ARM64 procesorius, nepateikiant klaidos lygio pranešimų.

---

## 2. „SingleAgent“ pirmojo paleidimo NullReferenceException išimtis

**Būsena:** Istorinė pradinės saugyklos ataskaita [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) uždaryta; dabartinė elgsena nebuvo patikrinta iš naujo
**Rimties lygis:** Kritinė (strigtis)
**Komponentas:** Foundry Local C# SDK + Microsoft Agent Framework
**Istorinis atkūrimo būdas:** Naudojant toliau nurodytas versijas, `dotnet run agent` užstrigdavo iškart įkėlus modelį.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Kontekstas:** Istorinėje versijoje 37 eilutėje buvo iškviečiamas `model.IsCachedAsync(default)`. Strigtis įvyko pirmą kartą paleidus po tarnybos sustabdymo. Vėlesni paleidimai su tuo pačiu kodu pavyko. Nuo tada pasikeitė pavyzdys ir CLI komandos; dabartinę versiją dar reikia patikrinti naudojant aparatinę įrangą.

**Poveikis:** Pasireiškia su pertrūkiais — tai leidžia įtarti lenktyniavimo sąlygą SDK tarnybos inicijavimo arba katalogo užklausos metu. Iškvietimas `GetModelAsync()` gali grįžti dar nepasirengus tarnybai.

**Tikėtina elgsena:** `GetModelAsync()` turėtų arba laukti, kol tarnyba bus parengta, arba pateikti aiškų klaidos pranešimą, jei tarnybos inicijavimas dar nebaigtas.

---

## 3. C# SDK reikalauja aiškiai nurodyti RuntimeIdentifier

**Būsena:** Istorinė pradinės saugyklos ataskaita [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) uždaryta. Windows x64 sistemoje naudojant pavyzdžio kopiją su SDK 2.5.0, projektas buvo sukurtas ir veikė pokalbis su talpykloje esančiu modeliu, nenurodžius RID. ARM64 ir „macOS“ veikimas nepatikrintas.
**Rimties lygis:** Dokumentacijos spraga
**Komponentas:** `Microsoft.AI.Foundry.Local` NuGet paketas
**Istorinis atkūrimo būdas:** Sukurkite .NET 8+ projektą be `<RuntimeIdentifier>` projekto `.csproj`

Sukurti nepavyksta; pateikiama klaida:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Istorinis kontekstas:** Ankstesniame SDK buvo pateikiami savieji dvejetainiai failai, todėl reikėjo išspręsti konkrečiai platformai skirtų išteklių parinkimą. Pirmiau minėtas Windows x64 patikrinimas nepatvirtina, ar tas pats sprendimo būdas reikalingas kitose platformose arba naudojant kitas SDK versijas.

Tai aprašyta MS Learn puslapyje ([Kaip naudoti savąjį pokalbio užbaigimą](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), kuriame vykdymo instrukcijose pateikiama:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Tačiau naudotojai turi kaskart nepamiršti `-r` vėliavėlės, kurią lengva pamiršti.

**Sprendimo būdas:** Pridėkite automatinio aptikimo atsarginį variantą prie savo `.csproj` kad `dotnet run` veiktų be jokių vėliavėlių:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` yra integruota MSBuild ypatybė, kuri automatiškai nustato pagrindinio kompiuterio RID. Paties SDK testų projektuose jau naudojamas šis šablonas. Aiškiai nurodytos `-r` vėliavėlės ir toliau bus taikomos, jei jos pateiktos.

> **Pastaba:** Seminare `.csproj` įtrauktas šis atsarginis variantas, todėl `dotnet run` veikia iškart bet kurioje platformoje.

**Tikėtina elgsena:** MS Learn dokumentacijos `.csproj` šablone turėtų būti šis automatinio aptikimo šablonas, kad naudotojams nereikėtų prisiminti `-r` vėliavėlės.

---

## 4. „JavaScript Whisper“ — garso transkripcija grąžina tuščią/dvejetainę išvestį

**Būsena:** Istorinės tuščios/dvejetainės išvesties nepavyko atkurti Windows x64 sistemoje, naudojant „JavaScript“ SDK 1.2.4 ir talpykloje esantį `whisper-tiny`; kitas trumpas WAV failas sugeneravo tekstą su keliomis atpažinimo klaidomis, o 23,4 sekundės įrašui nurodyta nulinė trukmė. Patikrinus trumpą failą su SDK 2.5.0, `AudioSession` taip pat grąžino tekstą, tačiau neteisingai atpažino produktų pavadinimus ir nenurodė trukmės. Originalus istorinis failas nepatikrintas.
**Rimties lygis:** Didelė
**Komponentas:** „JavaScript“ Whisper įgyvendinimas (`foundry-local-whisper.mjs`) / `AudioSession`
**Istorinis atkūrimo būdas:** Naudojant „JavaScript“ SDK v0.9.x, `node foundry-local-whisper.mjs` grąžino tuščią arba dvejetainę išvestį, o ne transkribuotą tekstą.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Iš pradžių tuščią išvestį grąžino tik 5-asis garso failas; nuo v0.9.x visuose 5 failuose vietoj transkribuoto teksto buvo grąžinamas vienas baitas (`\ufffd`) Vėlesnio x64 patikrinimo metu `zava-customer-inquiry.wav` sugeneravo netuščią transkripciją be pakeitimo simbolių, nors produktų pavadinimai buvo atpažinti neteisingai. Istorinio `zava-product-description.wav` dabartiniuose bandymų failuose nėra.

**Tikėtina elgsena:** `AudioSession` turėtų grąžinti tinkamą naudoti tekstinę transkripciją. Palyginkite pavadinimus ir kitą informaciją su įrašu; tikslumas gali skirtis priklausomai nuo modelių ir takelių.

---

## 5. Istorinis C# SDK 0.9.0 paskirties sistema

**Būsena:** Istorinis SDK 0.9.0 pastebėjimas; susijusi pradinės saugyklos ataskaita [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) uždaryta
**Rimties lygis:** Dokumentacijos spraga
**Komponentas:** `Microsoft.AI.Foundry.Local` NuGet paketas v0.9.0
**Diegimo komanda:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet pakete yra tik viena paskirties sistema:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Neįtrauktas `net9.0` arba `net10.0` TFM. Tačiau papildomame pakete `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) yra `net8.0`, `net9.0`, `net10.0`, `net472`, ir `netstandard2.0`.

### Suderinamumo testavimas

| Paskirties sistema | Sukurti | Paleisti | Pastabos |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Oficialiai palaikoma |
| net9.0 | ✅ | ✅ | Sukuriama dėl suderinamumo su naujesnėmis versijomis — naudojama seminaro pavyzdžiuose |
| net10.0 | ✅ | ✅ | Sukuriama ir paleidžiama dėl suderinamumo su naujesnėmis versijomis, naudojant .NET 10.0.3 vykdymo aplinką |

net8.0 rinkinys įkeliamas naujesnėse vykdymo aplinkose naudojant .NET suderinamumo su naujesnėmis versijomis mechanizmą, todėl projektą pavyksta sukurti. Tačiau tai nedokumentuota ir SDK komandos neišbandyta.

Įdiegtame SDK 2.5.0 pakete yra `net8.0`, `net9.0` ir `netstandard2.0` rinkiniai. Seminare naudojama .NET 10; visi trys projektai buvo sukurti Windows x64 sistemoje, tačiau dabartinė veikimo aplinka istoriniame ARM64 įrenginyje dar kartą nepatikrinta. Lentelėje pateikiami tik ankstesnių bandymų duomenys.

---

## Aplinkos informacija

| Komponentas | Versija |
|-----------|---------|
| OS | Windows 11 ARM64 |
| Aparatinė įranga | Snapdragon X Elite (X1E78100) |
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
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->