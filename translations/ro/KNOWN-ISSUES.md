# Probleme cunoscute — Atelier Foundry Local

Probleme întâmpinate la construirea și testarea acestui atelier pe un dispozitiv **Snapdragon X Elite (ARM64)** cu Windows, Foundry Local SDK v0.9.0, CLI v0.8.117 și .NET SDK 10.0.

> **Ultima validare hardware:** 2026-03-11. Aceste rapoarte descriu versiunile enumerate mai jos, nu neapărat SDK-ul actual. Încă nu au fost revalidate pe hardware Snapdragon după migrarea SDK-ului. Exemplele JavaScript actuale folosesc SDK 2.5.0.

În Windows, rulați `.\validate-npu-workaround.ps1` din rădăcina depozitului pentru a construi și testa exemplele# C. Exemplele pot descărca modele. Scriptul înregistrează orice indicatori din jurnale asociați cu NPU, dar acești indicatori nu dovedesc, prin ei înșiși, ce hardware a efectuat inferența.

---

## 1. CPU-ul Snapdragon X Elite nu este recunoscut de ONNX Runtime

**Stare:** Raport istoric în amonte [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) a fost închis; comportamentul actual nu a fost revalidat
**Severitate:** Avertisment (neblocant)
**Componentă:** ONNX Runtime / cpuinfo
**Reproducere istorică:** La fiecare pornire a serviciului Foundry Local pe dispozitivul Snapdragon X Elite testat

Cu SDK-ul anterior, fiecare pornire a serviciului Foundry Local genera două avertismente:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Impact istoric:** Inferența a funcționat în ciuda avertismentelor. Combinația actuală de SDK și dispozitiv nu a fost verificată.

**Așteptat:** Snapdragon X Elite ar trebui să fie recunoscut ca CPU ARM64 acceptat, fără a genera mesaje de nivel eroare.

---

## 2. Excepție NullReferenceException pentru SingleAgent la prima rulare

**Stare:** Raport istoric în amonte [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) a fost închis; comportamentul actual nu a fost revalidat
**Severitate:** Critică (blocare)
**Componentă:** Foundry Local C# SDK + Microsoft Agent Framework
**Reproducere istorică:** Cu versiunile enumerate mai jos, `dotnet run agent` se bloca imediat după încărcarea modelului.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Context:** În versiunea istorică, linia 37 apela `model.IsCachedAsync(default)`. Blocarea apărea la prima rulare după oprirea serviciului. Rulările ulterioare cu același cod reușeau. De atunci, exemplul și comenzile CLI s-au schimbat; versiunea actuală trebuie încă validată pe hardware.

**Impact:** Intermitent — sugerează o condiție de cursă în inițializarea serviciului sau interogarea catalogului din SDK. Apelul `GetModelAsync()` poate returna înainte ca serviciul să fie complet pregătit.

**Așteptat:** `GetModelAsync()` ar trebui fie să aștepte până când serviciul este pregătit, fie să returneze un mesaj de eroare clar dacă serviciul nu a terminat inițializarea.

---

## 3. SDK-ul C# necesită un RuntimeIdentifier explicit

**Stare:** Raport istoric în amonte [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) a fost închis. În Windows x64, o copie a exemplului care folosea SDK 2.5.0 s-a construit și a rulat o conversație cu un model din cache fără RID explicit. ARM64 și macOS rămân neverificate.
**Severitate:** Lacună în documentație
**Componentă:** `Microsoft.AI.Foundry.Local` pachetul NuGet
**Reproducere istorică:** Creați un proiect .NET 8+ fără `<RuntimeIdentifier>` în `.csproj`

Compilarea eșuează cu:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Context istoric:** SDK-ul anterior includea binare native și necesita rezolvarea elementelor specifice platformei. Verificarea Windows x64 de mai sus nu stabilește dacă este necesară aceeași soluție pe alte platforme sau cu alte versiuni ale SDK-ului.

Acest lucru este documentat în MS Learn ([Cum se utilizează completările native pentru chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), unde instrucțiunile de rulare indică:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Totuși, utilizatorii trebuie să-și amintească de `-r` de fiecare dată, lucru ușor de uitat.

**Soluție alternativă:** Adăugați o rezervă de detectare automată la `.csproj` astfel încât `dotnet run` să funcționeze fără niciun indicator:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` este o proprietate MSBuild încorporată care se rezolvă automat la RID-ul mașinii gazdă. Proiectele de testare ale SDK-ului folosesc deja acest model. Indicatorii `-r` sunt respectați în continuare atunci când sunt furnizați explicit.

> **Notă:** Atelierul `.csproj` include această rezervă, astfel încât `dotnet run` să funcționeze imediat pe orice platformă.

**Așteptat:** Șablonul `.csproj` din documentația MS Learn ar trebui să includă acest model de detectare automată, astfel încât utilizatorii să nu fie nevoiți să-și amintească de indicatorul `-r` .

---

## 4. Whisper JavaScript — Transcrierea audio returnează un rezultat gol/Ieșire binară

**Stare:** Rezultatul istoric gol, de tip/binar, nu s-a reprodus în Windows x64 cu JavaScript SDK 1.2.4 și un `whisper-tiny`din cache; un alt fișier WAV scurt a produs text cu câteva erori de recunoaștere și a raportat o durată de zero pentru o înregistrare de 23,4 secunde. O altă `AudioSession` verificare cu SDK 2.5.0 pe un fișier scurt a returnat, de asemenea, text, dar a recunoscut greșit numele produselor și nu a returnat nicio durată. Fișierul istoric original rămâne neverificat.
**Severitate:** Majoră
**Componentă:** implementarea Whisper JavaScript (`foundry-local-whisper.mjs`) / `AudioSession`
**Reproducere istorică:** Cu JavaScript SDK v0.9.x, `node foundry-local-whisper.mjs` returna un rezultat gol sau binar în locul unei transcrieri text.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Inițial, numai al cincilea fișier audio returna un rezultat gol; începând cu v0.9.x, toate cele 5 fișiere returnau un singur octet (`\ufffd`) în locul textului transcris. În verificarea ulterioară pe x64, `zava-customer-inquiry.wav` a produs o transcriere nevidă, fără caractere de înlocuire, deși numele produselor au fost recunoscute greșit. Fișierul istoric `zava-product-description.wav` nu este prezent în setul actual de fișiere de testare.

**Așteptat:** `AudioSession` ar trebui să returneze o transcriere text utilizabilă. Comparați numele și alte detalii cu înregistrarea; precizia poate varia în funcție de modele și piste.

---

## 5. Versiunea istorică a SDK-ului C# 0.9.0 și framework-ul țintă

**Stare:** Observație istorică despre SDK 0.9.0; raport asociat în amonte [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) a fost închis
**Severitate:** Lacună în documentație
**Componentă:** `Microsoft.AI.Foundry.Local` pachet NuGet v0.9.0
**Comandă de instalare:** `dotnet add package Microsoft.AI.Foundry.Local`

Pachetul NuGet include un singur framework țintă:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Nu este inclus niciun `net9.0` sau `net10.0` TFM. În schimb, pachetul însoțitor `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) include `net8.0`, `net9.0`, `net10.0`, `net472`, iar `netstandard2.0`.

### Testarea compatibilității

| Framework țintă | Compilare | Rulare | Note |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Acceptat oficial |
| net9.0 | ✅ | ✅ | Se compilează prin compatibilitate cu versiunile viitoare — utilizat în exemplele atelierului |
| net10.0 | ✅ | ✅ | Se compilează și rulează prin compatibilitate cu versiunile viitoare, folosind runtime-ul .NET 10.0.3 |

Asamblarea net8.0 se încarcă pe runtime-uri mai noi prin mecanismul .NET de compatibilitate cu versiunile viitoare, astfel că compilarea reușește. Totuși, acest lucru nu este documentat și nu a fost testat de echipa SDK-ului.

Pachetul instalat SDK 2.5.0 conține `net8.0`, `net9.0` și `netstandard2.0` asamblări. Atelierul vizează .NET 10; toate cele trei proiecte s-au compilat în Windows x64, dar comportamentul actual la rulare pe dispozitivul ARM64 istoric nu a fost revalidat. Tabelul consemnează doar testele anterioare.

---

## Detalii despre mediu

| Componentă | Versiune |
|-----------|---------|
| Sistem de operare | Windows 11 ARM64 |
| Hardware | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| C OpenAI# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->