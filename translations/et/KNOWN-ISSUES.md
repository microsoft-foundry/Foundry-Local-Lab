# Teadaolevad probleemid — Foundry Locali töötuba

Probleemid, mis ilmnesid selle töötoa koostamisel ja testimisel seadmel **Snapdragon X Elite (ARM64)** seadmes, kus töötab Windows ning Foundry Local SDK v0.9.0, CLI v0.8.117 ja .NET SDK 10.0.

> **Viimane riistvara valideerimine:** 2026-03-11. Need aruanded kirjeldavad allpool loetletud versioone, mitte tingimata praegust SDK-d. Pärast SDK migreerimist pole neid Snapdragon-riistvaral veel uuesti valideeritud. Praegused JavaScripti näited kasutavad SDK-d 2.5.0.

Windowsis käivitage `.\validate-npu-workaround.ps1` hoidla juurkataloogist C# näidete koostamiseks ja käivitamiseks. Näited võivad mudeleid alla laadida. Skript salvestab kõik NPU-ga seotud logitähised, kuid need üksi ei tõesta, milline riistvara järelduste tegemiseks kasutusel oli.

---

## 1. ONNX Runtime ei tuvasta Snapdragon X Elite protsessorit

**Olek:** Ajalooline ülesvoolu raport [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) suleti; praegust käitumist pole uuesti valideeritud
**Tõsidus:** Hoiatus (mittetakistav)
**Komponent:** ONNX Runtime / cpuinfo
**Ajalooline taasesitus:** Foundry Locali teenuse iga käivitamine testitud Snapdragon X Elite seadmes

Varasema SDK-ga väljastas iga Foundry Locali teenuse käivitamine kaks hoiatust:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Ajalooline mõju:** Hoiatustest hoolimata töötas järelduste tegemine. Praeguse SDK ja seadme kombinatsiooni pole kontrollitud.

**Oodatav:** Snapdragon X Elite tuleks tuvastada toetatud ARM64 protsessorina, ilma veataseme sõnumiteta.

---

## 2. SingleAgenti NullReferenceException esmakordsel käivitamisel

**Olek:** Ajalooline ülesvoolu raport [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) suleti; praegust käitumist pole uuesti valideeritud
**Tõsidus:** Kriitiline (krahh)
**Komponent:** Foundry Locali C# SDK + Microsoft Agent Framework
**Ajalooline taasesitus:** Allpool loetletud versioonidega `dotnet run agent` jooksis pärast mudeli laadimist kohe kokku.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Taust:** Ajaloolises versioonis kutsus rida 37 välja `model.IsCachedAsync(default)`. Krahh toimus esimesel käivitamisel pärast teenuse peatamist. Sama koodiga hilisemad käivitused õnnestusid. Näidis ja CLI-käsud on vahepeal muutunud; praegune versioon vajab endiselt riistvaralist valideerimist.

**Mõju:** Vahelduv — viitab võistlusolukorrale SDK teenuse lähtestamisel või kataloogi päringul. Väljakutse `GetModelAsync()` võib naasta enne, kui teenus on täielikult valmis.

**Oodatav:** `GetModelAsync()` peaks kas ootama teenuse valmimiseni või tagastama selge veateate, kui teenuse lähtestamine pole veel lõppenud.

---

## 3. C# SDK nõuab sõnaselget RuntimeIdentifier-it

**Olek:** Ajalooline ülesvoolu raport [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) suleti. Windowsi x64-s ehitati SDK-d 2.5.0 kasutav näidise koopia ja käivitati vahemällu salvestatud mudeliga vestlus ilma sõnaselge RID-ita. ARM64 ja macOS pole kontrollitud.
**Tõsidus:** Dokumentatsioonilünk
**Komponent:** `Microsoft.AI.Foundry.Local` NuGeti pakett
**Ajalooline taasesitus:** Loo .NET 8+ projekt ilma `<RuntimeIdentifier>` failis `.csproj`

Järk ebaõnnestub järgmise veaga:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Ajalooline taust:** Varasem SDK tarniti omakäitatavate binaarfailidega ning nõudis platvormikohaste varade lahendamist. Ülaltoodud Windowsi x64 kontroll ei näita, kas sama lahendust on vaja ka teistel platvormidel või muude SDK versioonidega.

See on dokumenteeritud MS Learnis ([Natiivsete vestluse lõpuleviimiste kasutamine](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp))kus käivitamisjuhised näitavad järgmist:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Kasutajad peavad aga meeles pidama `-r` lippu iga kord, mida on lihtne unustada.

**Lahendus:** Lisa oma `.csproj` juurde automaattuvastuse varuvariant, et `dotnet run` töötaks ilma lippudeta:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` on sisseehitatud MSBuildi atribuut, mis määrab automaatselt hostmasina RID-i. SDK enda testprojektid kasutavad juba seda mustrit. Sõnaselged `-r` lipud toimivad nende määramisel endiselt.

> **Märkus:** Töötuba `.csproj` sisaldab seda varuvarianti, nii et `dotnet run` töötab kohe kõigil platvormidel.

**Oodatav:** MS Learni dokumentatsiooni `.csproj` mall peaks sisaldama seda automaattuvastuse mustrit, et kasutajad ei peaks `-r` lippu meeles pidama.

---

## 4. JavaScripti Whisper — heli transkriptsioon tagastab tühja/binaarväljundi

**Olek:** Ajalooline tühi/binaarväljund ei kordunud Windowsi x64-s JavaScripti SDK 1.2.4 ja vahemällu salvestatud `whisper-tiny`abil; teise lühikese WAV-faili põhjal saadi teksti koos mõne tuvastusveaga ning 23,4-sekundilise salvestise kestuseks teatati null. Ka lühikese faili SDK 2.5.0 `AudioSession` kontroll tagastas teksti, kuid tuvastas tootenimed valesti ega tagastanud kestust. Algset ajaloolist faili pole endiselt kontrollitud.
**Tõsidus:** Suur
**Komponent:** JavaScripti Whisperi teostus (`foundry-local-whisper.mjs`) / `AudioSession`
**Ajalooline taasesitus:** JavaScripti SDK v0.9.x korral `node foundry-local-whisper.mjs` tagastas teksti transkriptsiooni asemel tühja või binaarväljundi.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Algselt tagastas tühja tulemuse ainult viies helifail; alates versioonist v0.9.x tagastasid kõik viis faili transkribeeritud teksti asemel ühe baidi (`\ufffd`) Hilisemas x64 kontrollis `zava-customer-inquiry.wav` andis mittetühja transkriptsiooni ilma asendusmärkideta, kuid tuvastas tootenimed valesti. Ajaloolist `zava-product-description.wav` praegustes testandmetes pole.

**Oodatav:** `AudioSession` peaks tagastama kasutatava teksti transkriptsiooni. Võrdle nimesid ja muid üksikasju salvestisega; täpsus võib mudelite ja lugude lõikes erineda.

---

## 5. Ajalooline C# SDK 0.9.0 sihtraamistik

**Olek:** SDK 0.9.0 ajalooline tähelepanek; seotud ülesvoolu raport [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) suleti
**Tõsidus:** Dokumentatsioonilünk
**Komponent:** `Microsoft.AI.Foundry.Local` NuGeti pakett v0.9.0
**Installikäsk:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGeti pakett sisaldab ainult üht sihtraamistikku:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Ühtegi `net9.0` ega `net10.0` TFM-i pole kaasatud. Seevastu kaaslispakett `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) sisaldab `net8.0`, `net9.0`, `net10.0`, `net472`ning `netstandard2.0`.

### Ühilduvuse testimine

| Sihtraamistik | Koostamine | Käivitamine | Märkused |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Ametlikult toetatud |
| net9.0 | ✅ | ✅ | Koostub edasiühilduvuse kaudu — kasutatakse töötoa näidistes |
| net10.0 | ✅ | ✅ | Koostub ja töötab edasiühilduvuse kaudu .NET 10.0.3 käitusajaga |

net8.0 assembler laaditakse uuemates käituskeskkondades .NET-i edasiühilduvuse mehhanismi kaudu, mistõttu koostamine õnnestub. SDK meeskond pole seda aga dokumenteerinud ega testinud.

Installitud SDK 2.5.0 pakett sisaldab `net8.0`, `net9.0` ja `netstandard2.0` koosteid. Töötuba sihib .NET 10-t; kõik kolm projekti koostati Windowsi x64-s, kuid praegust käituskäitumist ajaloolises ARM64-seadmes pole uuesti valideeritud. Tabelis on kirjas ainult varasemad testid.

---

## Keskkonna üksikasjad

| Komponent | Versioon |
|-----------|---------|
| Operatsioonisüsteem | Windows 11 ARM64 |
| Riistvara | Snapdragon X Elite (X1E78100) |
| Foundry Locali CLI | 0.8.117 |
| Foundry Locali SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->