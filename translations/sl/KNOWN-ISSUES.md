# Znane težave — Foundry Local Workshop

Težave, na katere smo naleteli pri izdelavi in testiranju te delavnice v napravi **Snapdragon X Elite (ARM64)** z operacijskim sistemom Windows, Foundry Local SDK v0.9.0, CLI v0.8.117 in .NET SDK 10.0.

> **Zadnje preverjanje strojne opreme:** 2026-03-11. Ta poročila opisujejo spodaj navedene različice, ne nujno trenutnega SDK-ja. Po selitvi SDK-ja na strojni opremi Snapdragon še niso bila ponovno preverjena. Trenutni vzorci JavaScript uporabljajo SDK 2.5.0.

V sistemu Windows zaženite `.\validate-npu-workaround.ps1` iz korenske mape repozitorija, da zgradite in preizkusite vzorce C# Ti vzorci lahko prenesejo modele. Skript beleži morebitne kazalnike v dnevniku, povezane z NPU, vendar ti sami po sebi ne dokazujejo, katera strojna oprema je izvajala sklepanje.

---

## 1. ONNX Runtime ne prepozna procesorja Snapdragon X Elite

**Stanje:** Zgodovinska prijava v upstreamu [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) je bila zaprta; trenutno vedenje ni bilo ponovno preverjeno
**Resnost:** Opozorilo (ne ovira delovanja)
**Komponenta:** ONNX Runtime / cpuinfo
**Zgodovinska reprodukcija:** Vsak zagon storitve Foundry Local na preizkušeni napravi Snapdragon X Elite

Pri starejši različici SDK-ja sta se ob vsakem zagonu storitve Foundry Local pojavili dve opozorili:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Zgodovinski vpliv:** Sklepanje je kljub opozorilom delovalo. Kombinacija trenutnega SDK-ja in naprave še ni bila preverjena.

**Pričakovano:** Procesor Snapdragon X Elite bi moral biti prepoznan kot podprt procesor ARM64, ne da bi se pojavila sporočila o napakah.

---

## 2. Izjema NullReferenceException v SingleAgent ob prvem zagonu

**Stanje:** Zgodovinska prijava v upstreamu [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) je bila zaprta; trenutno vedenje ni bilo ponovno preverjeno
**Resnost:** Kritična (sesutje)
**Komponenta:** Foundry Local C# SDK + Microsoft Agent Framework
**Zgodovinska reprodukcija:** Pri spodaj navedenih različicah se je `dotnet run agent` sesul takoj po nalaganju modela.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Ozadje:** V zgodovinski različici je vrstica 37 klicala `model.IsCachedAsync(default)`. Do sesutja je prišlo ob prvem zagonu po zaustavitvi storitve. Naslednji zagoni z isto kodo so bili uspešni. Vzorec in ukazi CLI so se od takrat spremenili; trenutno različico je treba še preveriti na strojni opremi.

**Vpliv:** Občasno — kaže na tekmovalno stanje pri inicializaciji storitve SDK-ja ali poizvedbi v katalogu. Klic `GetModelAsync()` se lahko vrne, še preden je storitev povsem pripravljena.

**Pričakovano:** `GetModelAsync()` bi moral počakati, da je storitev pripravljena, ali vrniti jasno sporočilo o napaki, če se inicializacija storitve še ni končala.

---

## 3. C# SDK zahteva izrecno navedbo RuntimeIdentifier

**Stanje:** Zgodovinska prijava v upstreamu [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) je bila zaprta. V sistemu Windows x64 se je kopija vzorca, ki uporablja SDK 2.5.0, zgradila in zagnala klepet z modelom iz predpomnilnika brez izrecno navedenega RID-a. Delovanje v sistemih ARM64 in macOS ni preverjeno.
**Resnost:** Pomanjkljivost dokumentacije
**Komponenta:** `Microsoft.AI.Foundry.Local` Paket NuGet
**Zgodovinska reprodukcija:** Ustvarite projekt .NET 8+ brez `<RuntimeIdentifier>` v `.csproj`

Gradnja se konča z napako:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Zgodovinsko ozadje:** Starejši SDK je vključeval izvorne binarne datoteke, zato je bilo treba razrešiti sredstva za posamezne platforme. Zgornje preverjanje v sistemu Windows x64 ne dokazuje, ali je enaka rešitev potrebna tudi na drugih platformah ali pri drugih različicah SDK-ja.

To je dokumentirano na spletnem mestu MS Learn ([Kako uporabljati izvorna dokončanja klepeta](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), kjer so v navodilih za zagon prikazani naslednji ukazi:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Vendar si morajo uporabniki zapomniti zastavico `-r` vsakič, kar zlahka spregledajo.

**Rešitev:** V svoj `.csproj` dodajte samodejno zaznano nadomestno vrednost, da bo `dotnet run` deloval brez zastavic:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` je vgrajena lastnost MSBuild, ki se samodejno razreši v RID gostiteljskega računalnika. Testni projekti samega SDK-ja že uporabljajo ta vzorec. Izrecne `-r` zastavice se še vedno upoštevajo, če so navedene.

> **Opomba:** Delavnica `.csproj` vključuje to nadomestno vrednost, zato `dotnet run` deluje takoj po namestitvi na kateri koli platformi.

**Pričakovano:** Predloga `.csproj` v dokumentaciji MS Learn bi morala vključevati ta vzorec samodejnega zaznavanja, da si uporabnikom ne bi bilo treba zapomniti `-r` zastavice.

---

## 4. JavaScript Whisper — prepis zvoka vrne prazen/binarni izhod

**Stanje:** Zgodovinski prazen/binarni izhod se v sistemu Windows x64 ni ponovil z JavaScript SDK 1.2.4 in predpomnjenim `whisper-tiny`; druga kratka datoteka WAV je ustvarila besedilo z nekaj napakami pri prepoznavi, trajanje posnetka, dolgega 23,4 sekunde, pa je bilo navedeno kot nič. Tudi kratko preverjanje s SDK 2.5.0 `AudioSession` je vrnilo besedilo, vendar napačno prepoznalo imena izdelkov in ni navedlo trajanja. Izvirna zgodovinska datoteka še ni bila preverjena.
**Resnost:** Večja
**Komponenta:** Izvedba JavaScript Whisper (`foundry-local-whisper.mjs`) / `AudioSession`
**Zgodovinska reprodukcija:** Z JavaScript SDK v0.9.x je `node foundry-local-whisper.mjs` vrnil prazen ali binarni izhod namesto prepisa besedila.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Prvotno je bil prazen le 5. zvočni posnetek; od različice v0.9.x naprej je vseh 5 posnetkov vrnilo en sam bajt (`\ufffd`) namesto prepisanega besedila. Pri poznejšem preverjanju v okolju x64 je `zava-customer-inquiry.wav` ustvaril neprazen prepis brez nadomestnih znakov, čeprav so bila imena izdelkov napačno prepoznana. Zgodovinski `zava-product-description.wav` ni prisoten v trenutnih testnih datotekah.

**Pričakovano:** `AudioSession` bi moral vrniti uporaben prepis besedila. Imena in druge podrobnosti primerjajte s posnetkom; natančnost se lahko razlikuje med modeli in zvočnimi posnetki.

---

## 5. Zgodovinski C# SDK 0.9.0 in ciljni ogrodni sistem

**Stanje:** Zgodovinska ugotovitev za SDK 0.9.0; povezana prijava v upstreamu [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) je bila zaprta
**Resnost:** Pomanjkljivost dokumentacije
**Komponenta:** `Microsoft.AI.Foundry.Local` Paket NuGet v0.9.0
**Ukaz za namestitev:** `dotnet add package Microsoft.AI.Foundry.Local`

Paket NuGet vključuje samo en ciljni ogrodni sistem:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Noben `net9.0` ali `net10.0` ciljni ogrodni sistem ni vključen. Nasprotno pa spremljevalni paket `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) vključuje `net8.0`, `net9.0`, `net10.0`, `net472`, in `netstandard2.0`.

### Preverjanje združljivosti

| Ciljni ogrodni sistem | Gradnja | Zagon | Opombe |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Uradno podprto |
| net9.0 | ✅ | ✅ | Zgradi se zaradi združljivosti z novejšimi različicami — uporablja se v vzorcih delavnice |
| net10.0 | ✅ | ✅ | Zgradi se in deluje zaradi združljivosti z novejšimi različicami, z izvajalnim okoljem .NET 10.0.3 |

Sestav net8.0 se v novejših izvajalnih okoljih naloži prek mehanizma .NET za združljivost s prihodnjimi različicami, zato je gradnja uspešna. Vendar ekipa SDK-ja tega ne dokumentira in ni preizkusila.

Nameščeni paket SDK 2.5.0 vsebuje `net8.0`, `net9.0` in `netstandard2.0` sestave. Delavnica cilja .NET 10; vsi trije projekti so se zgradili v sistemu Windows x64, vendar trenutno vedenje izvajalnega okolja na zgodovinski napravi ARM64 ni bilo ponovno preverjeno. Tabela prikazuje samo starejše preizkuse.

---

## Podrobnosti okolja

| Komponenta | Različica |
|-----------|---------|
| Operacijski sistem | Windows 11 ARM64 |
| Strojna oprema | Snapdragon X Elite (X1E78100) |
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
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->