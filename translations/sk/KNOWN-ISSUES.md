# Známe problémy — workshop Foundry Local

Problémy, na ktoré sme narazili pri zostavovaní a testovaní tohto workshopu na zariadení **Snapdragon X Elite (ARM64)** so systémom Windows, s Foundry Local SDK v0.9.0, CLI v0.8.117 a .NET SDK 10.0.

> **Posledná hardvérová validácia:** prebehla 11. 3. 2026. Tieto hlásenia opisujú nižšie uvedené verzie a nemusia sa vzťahovať na aktuálne SDK. Po migrácii SDK ešte neboli opätovne overené na hardvéri Snapdragon. Aktuálne ukážky JavaScriptu používajú SDK 2.5.0.

V systéme Windows spustite `.\validate-npu-workaround.ps1` z koreňového adresára repozitára na zostavenie a spustenie ukážok C# #. Ukážky môžu sťahovať modely. Skript zaznamenáva všetky indikátory v protokole súvisiace s NPU, no samotné tieto indikátory nedokazujú, na ktorom hardvéri prebiehala inferencia.

---

## 1. Procesor Snapdragon X Elite nerozpozná ONNX Runtime

**Stav:** Historické hlásenie upstreamu [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) bolo uzavreté; aktuálne správanie nebolo opätovne overené
**Závažnosť:** Upozornenie (neblokujúce)
**Komponent:** ONNX Runtime / cpuinfo
**Historická reprodukcia:** Pri každom spustení služby Foundry Local na testovanom zariadení Snapdragon X Elite

Pri používaní staršej verzie SDK sa pri každom spustení služby Foundry Local zobrazili dve upozornenia:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Historický vplyv:** Inferencia fungovala aj napriek upozorneniam. Aktuálna kombinácia SDK a zariadenia nebola otestovaná.

**Očakávané správanie:** Snapdragon X Elite by sa mal rozpoznať ako podporovaný procesor ARM64 bez zobrazovania správ na úrovni chyby.

---

## 2. Výnimka NullReferenceException v SingleAgent pri prvom spustení

**Stav:** Historické hlásenie upstreamu [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) bolo uzavreté; aktuálne správanie nebolo opätovne overené
**Závažnosť:** Kritická (zlyhanie)
**Komponent:** Foundry Local C# SDK + Microsoft Agent Framework
**Historická reprodukcia:** Pri nižšie uvedených verziách `dotnet run agent` došlo k zlyhaniu ihneď po načítaní modelu.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Kontext:** V historickej verzii sa na riadku 37 volalo `model.IsCachedAsync(default)`. K zlyhaniu došlo pri prvom spustení po zastavení služby. Ďalšie spustenia s rovnakým kódom prebehli úspešne. Ukážka a príkazy CLI sa odvtedy zmenili; aktuálnu verziu ešte treba overiť na hardvéri.

**Vplyv:** Občasné — naznačuje súbehový problém pri inicializácii služby alebo dopyte v katalógu v SDK. Volanie `GetModelAsync()` môže vrátiť výsledok skôr, než bude služba úplne pripravená.

**Očakávané správanie:** `GetModelAsync()` by malo počkať, kým bude služba pripravená, alebo vrátiť zrozumiteľnú chybovú správu, ak sa inicializácia služby ešte nedokončila.

---

## 3. C# SDK vyžaduje explicitný RuntimeIdentifier

**Stav:** Historické hlásenie upstreamu [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) bolo uzavreté. V systéme Windows x64 sa ukážka skopírovaná a používajúca SDK 2.5.0 zostavila a spustila chat s modelom z vyrovnávacej pamäte bez explicitného RID. ARM64 a macOS zostávajú neoverené.
**Závažnosť:** Nedostatok v dokumentácii
**Komponent:** `Microsoft.AI.Foundry.Local` Balík NuGet
**Historická reprodukcia:** Vytvorte projekt pre .NET 8+ bez `<RuntimeIdentifier>` v `.csproj`

Zostavenie zlyhá s hlásením:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Historický kontext:** Staršie SDK obsahovalo natívne binárne súbory a vyžadovalo rozlíšenie prostriedkov špecifických pre platformu. Vyššie uvedený test v systéme Windows x64 nedokazuje, či je rovnaké náhradné riešenie potrebné aj na iných platformách alebo s inými verziami SDK.

Toto je zdokumentované na MS Learn ([Ako používať natívne dokončovanie chatu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), kde pokyny na spustenie uvádzajú:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Používatelia si však musia zakaždým zapamätať príznak `-r` , na čo sa dá ľahko zabudnúť.

**Náhradné riešenie:** Pridajte do svojho `.csproj` automatické záložné zisťovanie, aby `dotnet run` fungovalo bez akýchkoľvek príznakov:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` je vstavaná vlastnosť MSBuild, ktorá automaticky určuje RID hostiteľského počítača. Vlastné testovacie projekty SDK už používajú tento postup. Explicitné `-r` príznaky sa naďalej uplatnia, ak sú zadané.

> **Poznámka:** Workshop `.csproj` obsahuje toto záložné riešenie, takže `dotnet run` funguje okamžite na akejkoľvek platforme.

**Očakávané správanie:** Šablóna `.csproj` v dokumentácii MS Learn by mala obsahovať tento vzor automatického zisťovania, aby si používatelia nemuseli pamätať `-r` príznak.

---

## 4. JavaScript Whisper — prepis zvuku vracia prázdny/binárny výstup

**Stav:** Historický prázdny/binárny výstup sa nepodarilo reprodukovať v systéme Windows x64 s JavaScript SDK 1.2.4 a modelom z vyrovnávacej pamäte `whisper-tiny`; iný krátky súbor WAV vytvoril text s niekoľkými chybami rozpoznávania a pri 23,4-sekundovej nahrávke uviedol nulové trvanie. Test krátkeho súboru v SDK 2.5.0 `AudioSession` tiež vrátil text, ale nesprávne rozpoznal názvy produktov a nevrátil trvanie. Pôvodný historický súbor zostáva neoverený.
**Závažnosť:** Závažná
**Komponent:** Implementácia JavaScript Whisper (`foundry-local-whisper.mjs`) / `AudioSession`
**Historická reprodukcia:** V JavaScript SDK v0.9.x `node foundry-local-whisper.mjs` vracalo prázdny alebo binárny výstup namiesto textového prepisu.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Pôvodne vracal prázdny výstup iba 5. zvukový súbor; od verzie v0.9.x všetkých 5 súborov vracalo jediný bajt (`\ufffd`) namiesto prepísaného textu. Pri neskoršom teste x64 `zava-customer-inquiry.wav` vznikol neprázdny prepis bez náhradných znakov, hoci názvy produktov boli nesprávne rozpoznané. Historický súbor `zava-product-description.wav` sa v aktuálnych testovacích súboroch nenachádza.

**Očakávané správanie:** `AudioSession` by malo vrátiť použiteľný textový prepis. Názvy a ďalšie podrobnosti porovnajte s nahrávkou; presnosť sa môže líšiť podľa modelov a stôp.

---

## 5. Historická verzia C# SDK 0.9.0 a cieľový framework

**Stav:** Pozorovanie historického SDK 0.9.0; súvisiace hlásenie upstreamu [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) bolo uzavreté
**Závažnosť:** Nedostatok v dokumentácii
**Komponent:** `Microsoft.AI.Foundry.Local` Balík NuGet v0.9.0
**Príkaz na inštaláciu:** `dotnet add package Microsoft.AI.Foundry.Local`

Balík NuGet obsahuje iba jeden cieľový framework:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Nie je zahrnutý `net9.0` ani `net10.0` TFM. Naproti tomu sprievodný balík `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) obsahuje `net8.0`, `net9.0`, `net10.0`, `net472`, a `netstandard2.0`.

### Testovanie kompatibility

| Cieľový framework | Zostavenie | Spustenie | Poznámky |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Oficiálne podporované |
| net9.0 | ✅ | ✅ | Zostavuje sa vďaka spätnej kompatibilite — používa sa v ukážkach workshopu |
| net10.0 | ✅ | ✅ | Zostavuje sa a spúšťa vďaka spätnej kompatibilite s runtime .NET 10.0.3 |

Zostava net8.0 sa načíta v novších runtime prostredníctvom mechanizmu spätnej kompatibility .NET, takže zostavenie prebehne úspešne. SDK tím to však nezdokumentoval ani netestoval.

Nainštalovaný balík SDK 2.5.0 obsahuje `net8.0`, `net9.0` a `netstandard2.0` zostavy. Workshop používa cieľovú platformu .NET 10; všetky tri projekty sa zostavili v systéme Windows x64, no aktuálne správanie runtime na historickom zariadení ARM64 nebolo opätovne overené. Tabuľka uvádza iba skoršie testy.

---

## Podrobnosti o prostredí

| Komponent | Verzia |
|-----------|---------|
| OS | Windows 11 ARM64 |
| Hardvér | Snapdragon X Elite (X1E78100) |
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
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->