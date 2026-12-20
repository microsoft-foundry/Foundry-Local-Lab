# Bekannte Probleme – Foundry Local Workshop

Probleme, die beim Erstellen und Testen dieses Workshops auf einem **Snapdragon X Elite (ARM64)** Gerät mit Windows, Foundry Local SDK v0.9.0, CLI v0.8.117 und .NET SDK 10.0 aufgetreten sind.

> **Letzte Hardwarevalidierung:** 2026-03-11. Diese Berichte beschreiben die unten aufgeführten Versionen, nicht unbedingt das aktuelle SDK. Nach der SDK-Migration wurden sie auf Snapdragon-Hardware noch nicht erneut überprüft. Die aktuellen JavaScript-Beispiele verwenden SDK 2.5.0.

Führen Sie unter Windows `.\validate-npu-workaround.ps1` im Stammverzeichnis des Repositorys aus, um die C# -Beispiele zu erstellen und auszuführen. Die Beispiele laden möglicherweise Modelle herunter. Das Skript erfasst alle NPU-bezogenen Protokollindikatoren, aber diese Indikatoren allein belegen nicht, auf welcher Hardware die Inferenz ausgeführt wurde.

---

## 1. ONNX Runtime erkennt Snapdragon X Elite CPU nicht

**Status:** Historischer Upstream-Bericht [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) wurde geschlossen; das aktuelle Verhalten wurde nicht erneut überprüft
**Schweregrad:** Warnung (nicht blockierend)
**Komponente:** ONNX Runtime / cpuinfo
**Historische Reproduktion:** Bei jedem Start des Foundry Local-Dienstes auf dem getesteten Snapdragon-X-Elite-Gerät

Mit dem früheren SDK wurden bei jedem Start des Foundry Local-Dienstes zwei Warnungen ausgegeben:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Historische Auswirkung:** Die Inferenz funktionierte trotz der Warnungen. Die aktuelle SDK- und Gerätekombination wurde nicht überprüft.

**Erwartetes Verhalten:** Snapdragon X Elite sollte als unterstützte ARM64-CPU erkannt werden, ohne Meldungen mit Fehlerstufe auszugeben.

---

## 2. NullReferenceException in SingleAgent beim ersten Start

**Status:** Historischer Upstream-Bericht [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) wurde geschlossen; das aktuelle Verhalten wurde nicht erneut überprüft
**Schweregrad:** Kritisch (Absturz)
**Komponente:** Foundry Local C# SDK + Microsoft Agent Framework
**Historische Reproduktion:** Mit den unten aufgeführten Versionen `dotnet run agent` stürzte es unmittelbar nach dem Laden des Modells ab.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Kontext:** In der historischen Version wurde in Zeile 37 `model.IsCachedAsync(default)`aufgerufen. Der Absturz trat beim ersten Lauf nach dem Beenden des Dienstes auf. Nachfolgende Läufe mit demselben Code waren erfolgreich. Die Beispiel- und CLI-Befehle wurden inzwischen geändert; die aktuelle Version muss noch auf Hardware überprüft werden.

**Auswirkung:** Gelegentlich – deutet auf eine Race Condition bei der Dienstinitialisierung des SDK oder bei der Katalogabfrage hin. Der `GetModelAsync()` Aufruf wird möglicherweise zurückgegeben, bevor der Dienst vollständig bereit ist.

**Erwartetes Verhalten:** `GetModelAsync()` sollte entweder warten, bis der Dienst bereit ist, oder eine aussagekräftige Fehlermeldung zurückgeben, wenn die Initialisierung des Dienstes noch nicht abgeschlossen ist.

---

## 3. Das C# SDK erfordert eine explizite RuntimeIdentifier

**Status:** Historischer Upstream-Bericht [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) wurde geschlossen. Unter Windows x64 wurde eine Beispielkopie mit SDK 2.5.0 erstellt und führte Chat mit einem zwischengespeicherten Modell ohne explizite RID aus. ARM64 und macOS wurden nicht überprüft.
**Schweregrad:** Dokumentationslücke
**Komponente:** `Microsoft.AI.Foundry.Local` NuGet-Paket
**Historische Reproduktion:** Erstellen Sie ein .NET-8+-Projekt ohne `<RuntimeIdentifier>` in der `.csproj`

Der Build schlägt mit folgender Meldung fehl:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Historischer Kontext:** Das frühere SDK enthielt native Binärdateien und erforderte die Auflösung plattformspezifischer Assets. Die oben genannte Prüfung unter Windows x64 belegt nicht, ob dieselbe Problemumgehung auf anderen Plattformen oder mit anderen SDK-Versionen erforderlich ist.

Dies ist in MS Learn dokumentiert ([So verwenden Sie native Chatvervollständigungen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), wo die Anleitung zum Ausführen Folgendes zeigt:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Allerdings müssen sich Benutzer jedes Mal an das `-r` Flag erinnern, was leicht vergessen wird.

**Problemumgehung:** Fügen Sie Ihrer `.csproj` eine automatische Erkennung als Fallback hinzu, sodass `dotnet run` ohne Flags funktioniert:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` ist eine integrierte MSBuild-Eigenschaft, die automatisch zur RID des Hostcomputers aufgelöst wird. Die Testprojekte des SDK selbst verwenden dieses Muster bereits. Explizite `-r` Flags werden weiterhin berücksichtigt, wenn sie angegeben werden.

> **Hinweis:** Der Workshop `.csproj` enthält diesen Fallback, damit `dotnet run` auf jeder Plattform sofort funktioniert.

**Erwartetes Verhalten:** Die `.csproj` Vorlage in der MS Learn-Dokumentation sollte dieses Muster zur automatischen Erkennung enthalten, damit Benutzer sich nicht an das `-r` Flag erinnern müssen.

---

## 4. JavaScript Whisper – Audiotranskription gibt leere/Binärausgabe zurück

**Status:** Die historisch leere/Binärausgabe ließ sich unter Windows x64 mit JavaScript SDK 1.2.4 und einem zwischengespeicherten `whisper-tiny`nicht reproduzieren; eine andere kurze WAV-Datei lieferte Text mit einigen Erkennungsfehlern und meldete für eine 23,4 Sekunden lange Aufnahme eine Dauer von null. Eine Prüfung mit SDK 2.5.0 und einer kurzen Datei `AudioSession` lieferte ebenfalls Text, erkannte jedoch Produktnamen falsch und gab keine Dauer zurück. Die ursprünglich verwendete historische Datei wurde nicht überprüft.
**Schweregrad:** Erheblich
**Komponente:** JavaScript-Whisper-Implementierung (`foundry-local-whisper.mjs`) / `AudioSession`
**Historische Reproduktion:** Mit JavaScript SDK v0.9.x `node foundry-local-whisper.mjs` gab

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Ursprünglich lieferte nur die 5. Audiodatei ein leeres Ergebnis; ab v0.9.x gaben alle 5 Dateien statt transkribiertem Text ein einzelnes Byte (`\ufffd`) zurück. Bei der späteren x64-Prüfung erzeugte `zava-customer-inquiry.wav` ein nicht leeres Transkript ohne Ersatzzeichen, obwohl Produktnamen falsch erkannt wurden. Die historische `zava-product-description.wav` ist in den aktuellen Testdateien nicht enthalten.

**Erwartetes Verhalten:** `AudioSession` sollte ein brauchbares Texttranskript zurückgeben. Vergleichen Sie Namen und andere Details mit der Aufnahme; die Genauigkeit kann je nach Modell und Audiospur variieren.

---

## 5. Historisches C# SDK 0.9.0-Ziel-Framework

**Status:** Beobachtung mit dem historischen SDK 0.9.0; zugehöriger Upstream-Bericht [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) wurde geschlossen
**Schweregrad:** Dokumentationslücke
**Komponente:** `Microsoft.AI.Foundry.Local` NuGet-Paket v0.9.0
**Installationsbefehl:** `dotnet add package Microsoft.AI.Foundry.Local`

Das NuGet-Paket enthält nur ein einziges Zielframework:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Kein `net9.0` oder `net10.0` TFM ist enthalten. Im Gegensatz dazu enthält das Begleitpaket `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) liefert `net8.0`, `net9.0`, `net10.0`, `net472`, und `netstandard2.0`.

### Kompatibilitätstests

| Zielframework | Build | Ausführung | Hinweise |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Offiziell unterstützt |
| net9.0 | ✅ | ✅ | Wird durch Vorwärtskompatibilität erstellt – wird in den Workshop-Beispielen verwendet |
| net10.0 | ✅ | ✅ | Wird durch Vorwärtskompatibilität mit der .NET-10.0.3-Runtime erstellt und ausgeführt |

Die net8.0-Assembly wird über den Vorwärtskompatibilitätsmechanismus von .NET in neueren Runtimes geladen, sodass der Build erfolgreich ist. Dies ist jedoch nicht dokumentiert und wurde vom SDK-Team nicht getestet.

Das installierte SDK-2.5.0-Paket enthält `net8.0`, `net9.0` und `netstandard2.0` Assemblys. Der Workshop zielt auf .NET 10 ab; alle drei Projekte wurden unter Windows x64 erstellt, aber das aktuelle Laufzeitverhalten auf dem historischen ARM64-Gerät wurde nicht erneut überprüft. Die Tabelle enthält nur die früheren Testergebnisse.

---

## Umgebungsdetails

| Komponente | Version |
|-----------|---------|
| Betriebssystem | Windows 11 ARM64 |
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
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->