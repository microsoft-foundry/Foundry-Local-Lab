# Známé problémy — Foundry Local Workshop

Problémy zjištěné při sestavování a testování tohoto workshopu na zařízení **Snapdragon X Elite (ARM64)** se systémem Windows, s Foundry Local SDK v0.9.0, CLI v0.8.117 a .NET SDK 10.0.

> **Poslední hardwarové ověření:** 2026-03-11. Tyto zprávy popisují níže uvedené verze, nikoli nutně aktuální SDK. Po migraci SDK zatím nebyly znovu ověřeny na hardwaru Snapdragon. Aktuální ukázky JavaScriptu používají SDK 2.5.0.

V systému Windows spusťte `.\validate-npu-workaround.ps1` z kořenového adresáře repozitáře, abyste sestavili a otestovali ukázky v jazyce C# Ukázky mohou stahovat modely. Skript zaznamenává všechny indikátory v protokolu související s NPU, samotné tyto indikátory však nedokazují, který hardware prováděl inferenci.

---

## 1. Procesor Snapdragon X Elite není rozpoznán prostředím ONNX Runtime

**Stav:** Historické hlášení v upstream projektu [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) bylo uzavřeno; aktuální chování nebylo znovu ověřeno
**Závažnost:** Upozornění (neblokující)
**Komponenta:** ONNX Runtime / cpuinfo
**Historická reprodukce:** při každém spuštění služby Foundry Local na testovaném zařízení Snapdragon X Elite

Ve starší verzi SDK se při každém spuštění služby Foundry Local zobrazila dvě upozornění:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Historický dopad:** Inference navzdory upozorněním fungovala. Kombinace aktuálního SDK a zařízení nebyla ověřena.

**Očekávaný stav:** Procesor Snapdragon X Elite by měl být rozpoznán jako podporovaný procesor ARM64, aniž by se zobrazovaly zprávy na úrovni chyby.

---

## 2. Výjimka NullReferenceException při prvním spuštění SingleAgent

**Stav:** Historické hlášení v upstream projektu [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) bylo uzavřeno; aktuální chování nebylo znovu ověřeno
**Závažnost:** Kritická (pád)
**Komponenta:** Foundry Local C# SDK + Microsoft Agent Framework
**Historická reprodukce:** U níže uvedených verzí `dotnet run agent` došlo k okamžitému pádu po načtení modelu.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Kontext:** V historické verzi řádek 37 volal `model.IsCachedAsync(default)`. K pádu došlo při prvním spuštění po zastavení služby. Následující spuštění se stejným kódem proběhla úspěšně. Ukázka i příkazy CLI se od té doby změnily; aktuální verzi je stále třeba ověřit na hardwaru.

**Dopad:** Občasné — naznačuje závodní podmínku při inicializaci služby nebo dotazu do katalogu v SDK. Volání `GetModelAsync()` může vrátit výsledek dříve, než je služba plně připravena.

**Očekávaný stav:** `GetModelAsync()` by mělo buď počkat, dokud nebude služba připravena, nebo vrátit jasnou chybovou zprávu, pokud se služba ještě neinicializovala.

---

## 3. C# SDK vyžaduje explicitní RuntimeIdentifier

**Stav:** Historické hlášení v upstream projektu [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) bylo uzavřeno. V systému Windows x64 se zkopírovaná ukázka používající SDK 2.5.0 sestavila a spustila chat s modelem uloženým v mezipaměti bez explicitního RID. ARM64 a macOS zůstávají neověřené.
**Závažnost:** Nedostatek v dokumentaci
**Komponenta:** `Microsoft.AI.Foundry.Local` Balíček NuGet
**Historická reprodukce:** Vytvořte projekt .NET 8+ bez `<RuntimeIdentifier>` v souboru `.csproj`

Sestavení se nezdaří s chybou:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Historický kontext:** Starší verze SDK obsahovala nativní binární soubory a vyžadovala vyřešení prostředků specifických pro platformu. Výše uvedená kontrola v systému Windows x64 nepotvrzuje, zda je stejné řešení potřeba i na jiných platformách nebo s jinými verzemi SDK.

Tento postup je zdokumentován na webu MS Learn ([Jak používat nativní dokončování chatu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), kde pokyny ke spuštění ukazují:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Uživatelé si však musí pokaždé pamatovat příznak `-r` , na který lze snadno zapomenout.

**Alternativní řešení:** Přidejte do svého `.csproj` automatické záložní řešení pro detekci, aby `dotnet run` fungovalo bez jakýchkoli příznaků:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` je předdefinovaná vlastnost MSBuild, která automaticky určuje RID hostitelského počítače. Testovací projekty samotného SDK již tento vzor používají. Explicitně zadané `-r` příznaky se nadále respektují.

> **Poznámka:** Workshop `.csproj` obsahuje toto záložní řešení, takže `dotnet run` funguje ihned po instalaci na jakékoli platformě.

**Očekávaný stav:** Šablona `.csproj` v dokumentaci MS Learn by měla obsahovat tento vzor automatické detekce, aby si uživatelé nemuseli pamatovat `-r` příznak.

---

## 4. JavaScript Whisper — Přepis zvuku vrací prázdný/binární výstup

**Stav:** Historický prázdný/binární výstup se nepodařilo reprodukovat v systému Windows x64 s JavaScript SDK 1.2.4 a souborem uloženým v mezipaměti `whisper-tiny`; jiný krátký soubor WAV vytvořil text s několika chybami rozpoznávání a u záznamu dlouhého 23,4 sekundy uvedl nulovou délku. Také kontrola krátkého souboru pomocí SDK 2.5.0 `AudioSession` vrátila text, ale chybně rozpoznala názvy produktů a neuvedla délku. Původní historický soubor zůstává neověřený.
**Závažnost:** Vysoká
**Komponenta:** Implementace JavaScript Whisper (`foundry-local-whisper.mjs`) / `AudioSession`
**Historická reprodukce:** V JavaScript SDK v0.9.x `node foundry-local-whisper.mjs` byl místo textového přepisu vrácen prázdný nebo binární výstup.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Původně vracel prázdný výstup pouze 5. zvukový soubor; od verze v0.9.x vracelo všech 5 souborů jediný bajt (`\ufffd`) místo přepsaného textu. Při pozdější kontrole v x64 `zava-customer-inquiry.wav` vytvořil neprázdný přepis bez náhradních znaků, ačkoli názvy produktů byly chybně rozpoznány. Historický soubor `zava-product-description.wav` není součástí aktuálních testovacích souborů.

**Očekávaný stav:** `AudioSession` by měl vracet použitelný textový přepis. Porovnejte názvy a další podrobnosti se záznamem; přesnost se může u různých modelů a stop lišit.

---

## 5. Historický C# Cílový framework SDK 0.9.0

**Stav:** Pozorování historického SDK 0.9.0; související hlášení v upstream projektu [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) bylo uzavřeno
**Závažnost:** Nedostatek v dokumentaci
**Komponenta:** `Microsoft.AI.Foundry.Local` Balíček NuGet v0.9.0
**Příkaz instalace:** `dotnet add package Microsoft.AI.Foundry.Local`

Balíček NuGet obsahuje pouze jediný cílový framework:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Není zahrnut žádný `net9.0` ani `net10.0` cílový framework TFM. Naproti tomu doprovodný balíček `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) obsahuje `net8.0`, `net9.0`, `net10.0`, `net472`, a `netstandard2.0`.

### Testování kompatibility

| Cílový framework | Sestavení | Spuštění | Poznámky |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Oficiálně podporováno |
| net9.0 | ✅ | ✅ | Sestaví se díky dopředné kompatibilitě — používá se v ukázkách workshopu |
| net10.0 | ✅ | ✅ | Sestaví se a spustí díky dopředné kompatibilitě s modulem runtime .NET 10.0.3 |

Sestavení net8.0 se načítá v novějších modulech runtime prostřednictvím mechanismu dopředné kompatibility .NET, takže sestavení proběhne úspěšně. Tento postup však není zdokumentován ani otestován týmem SDK.

Nainstalovaný balíček SDK 2.5.0 obsahuje `net8.0`, `net9.0` a `netstandard2.0` sestavení. Workshop cílí na .NET 10; všechny tři projekty se v systému Windows x64 sestavily, aktuální chování za běhu na historickém zařízení ARM64 však nebylo znovu ověřeno. Tabulka uvádí pouze dřívější testy.

---

## Podrobnosti o prostředí

| Komponenta | Verze |
|-----------|---------|
| Operační systém | Windows 11 ARM64 |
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
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->