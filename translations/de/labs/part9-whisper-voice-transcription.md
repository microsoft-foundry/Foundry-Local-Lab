![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Teil 9: Sprachtranskription mit Whisper und Foundry Local

> **Ziel:** Verwenden Sie ein lokales Whisper-Modell, um eine Audioaufnahme in Text umzuwandeln, und vergleichen Sie anschließend das Transkript mit dem Gesagten.

## Überblick

In den vorherigen Übungen haben Sie Text an ein Chatmodell gesendet. Hier verwenden Sie stattdessen ein Sprach-zu-Text-Modell: Es nimmt eine Aufnahme entgegen und gibt die erkannten Wörter zurück.

Die Python-, JavaScript- und C# Beispiele laden `whisper-medium` über Foundry Local und transkribieren Dateien auf Ihrem Gerät. Beim ersten Durchlauf ist möglicherweise eine Internetverbindung erforderlich, um die SDK-Abhängigkeiten und das Modell herunterzuladen.

---

## Lernziele

Am Ende dieser Übung können Sie:

- den Unterschied zwischen Chatgenerierung und Sprach-zu-Text erklären.
- ein Audiomodell vorbereiten und ein Transkriptionsbeispiel in Ihrer ausgewählten Sprache ausführen.
- ein Transkript mit seiner Quelle vergleichen und Erkennungsfehler identifizieren.
- die verschiedenen Ansätze für lange Audiodateien beschreiben, die in den Beispielen verwendet werden.

---

## Voraussetzungen

Schließen Sie [Teil 2: Foundry Local SDK Deep Dive](part2-foundry-local-sdk.md) und [Teil 3: SDKs und APIs](part3-sdk-and-apis.md). Wählen Sie einen Sprachzweig aus und stellen Sie sicher, dass auf Ihrem Gerät genügend Speicherplatz für das Modell vorhanden ist.

| Sprachzweig | Laufzeitumgebung | Beispiel |
|-------|---------|--------|
| Python | Python 3.11–3.14 gemäß den Workshop-Anforderungen | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 oder höher | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Hinweis:** Modellverfügbarkeit, Downloadgröße und kompatible Hardware können variieren. Die Beispiele fordern den `whisper-medium` Alias an; das SDK wählt eine verfügbare Variante aus. Das C# Beispiel ermittelt außerdem Ausführungsanbieter und registriert sie bei Bedarf.

---

## Funktionsweise der Transkription

Stellen Sie sich das Modell als Zuhörer vor, der sich Notizen macht. Eine Aufnahme wird in das Sprachmodell eingegeben, das ein Texttranskript erstellt. Anders als bei den Chatbeispielen beginnt diese Aufgabe nicht mit einer Benutzernachricht für ein dialogorientiertes Modell.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Die Beispiele erstellen anhand des Dateipfads ein Audioelement und senden es an ein natives `AudioSession`. Alle drei fordern eine englische Transkription an. C# verarbeitet intern gestreamte Sprachsegmente und gibt anschließend das fertige Transkript für jede Datei oder jeden Abschnitt aus.

| Schritt | Python-Beispiel | JavaScript-Beispiel | C# Beispiel |
|------|---------------|-------------------|-----------|
| Modell auswählen | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Vorbereiten | `model.download()` und `model.load()` | `model.download()` und `model.load()` | `model.DownloadAsync()` und `model.LoadAsync()` |
| Transkribieren | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Text auslesen | `transcription_text(response)` extrahiert Text aus den Antwortobjekten | Suchen Sie das `speechResult` Element und lesen Sie `result.text` | Das Beispiel fügt die `SpeechSegmentItem.Text` Werte zusammen |

> **Hinweis:** [Microsoft Learn: Audioanleitung](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) demonstriert native Audiositzungen und Audioelemente. Das Python-Beispiel verarbeitet außerdem Text innerhalb von `MessageItem` Antworten.

---

## Übung 1 – Audio vorbereiten

Sie können eine eigene kurze WAV-Aufnahme verwenden oder die sechs Zava-Aufnahmen des Workshops erzeugen. Der Generator verwendet `pyttsx3` und eine installierte System-Text-to-Speech-Stimme; in der dokumentierten Windows-Einrichtung wird SAPI5 verwendet. Die erzeugte Stimme und die Audioeigenschaften hängen vom jeweiligen Computer ab.

Erstellen Sie im Stammverzeichnis des Repositorys eine Python-Umgebung und generieren Sie die Dateien. Wenn Sie bereits eine geeignete WAV-Datei haben, können Sie diesen Schritt überspringen.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Problembehandlung:** Es werden eine funktionierende System-Sprachausgabe und eine Stimme benötigt. Falls die Generierung fehlschlägt, verwenden Sie stattdessen eine eigene kurze PCM-WAV-Datei. Vorhandene, nicht leere Beispieldateien werden vom Generator übersprungen.

Die Dateien werden geschrieben nach `samples/audio/`:

| Datei | Szenario |
|------|----------|
| `zava-customer-inquiry.wav` | Eine Frage zu einem Akku-Bohrschrauber |
| `zava-product-review.wav` | Eine Bewertung von Innenfarbe |
| `zava-support-call.wav` | Eine Supportanfrage zu einem Werkzeugschrank |
| `zava-project-planning.wav` | Planung eines Terrassenprojekts |
| `zava-workshop-setup.wav` | Beschreibung einer Werkstatt |
| `zava-full-project-walkthrough.wav` | Ein längerer Rundgang durch eine Renovierung |

Die erwarteten Wörter stehen in `samples/audio/generate_samples.py`. Halten Sie die Datei bereit, damit Sie überprüfen können, was das Modell verstanden hat.

### Ihre WAV-Datei verstehen

Eine WAV-Datei ist ein Container für Audiodaten. **PCM** ist eine Möglichkeit, unkomprimierten Ton darin zu speichern. Die **Abtastrate** gibt die Anzahl der Schallmessungen pro Sekunde an: 16 kHz bedeutet 16.000 Messungen pro Sekunde. **Mono** bedeutet, dass ein Audiokanal verwendet wird.

Verwenden Sie als Ausgangspunkt eine kurze, deutlich gesprochene 16-kHz-Mono-WAV-Datei mit 16-Bit-PCM. Dies ist eine praktisch geeignete Testeingabe, aber keine Garantie für Kompatibilität oder Genauigkeit. Die Beispiele führen keine ausdrückliche Neuabtastung Ihrer Eingabe durch. Python liest PCM-WAV-Dateien mit dem Standardmodul `wave` . JavaScript und C# lesen die RIFF-Chunks der WAV-Datei aus, um deren Format und Audiodaten zu finden, auch wenn zusätzliche Chunks vorhanden sind.

Sie können die Eigenschaften einer PCM-WAV-Datei mit dem Python-Standardmodul `wave` überprüfen. Ersetzen Sie im Stammverzeichnis des Repositorys bei Bedarf den Beispielpfad durch den Pfad Ihrer Datei:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Derselbe Befehl funktioniert in PowerShell; lassen Sie die Schrägstriche innerhalb der Python-Zeichenfolge unverändert. Ein 16-Bit-Sample ist zwei Byte breit. Diese Prüfung meldet grundlegende Eigenschaften; sie garantiert nicht, dass das Modell das Audio akzeptiert oder korrekt transkribiert. Wenn `wave` Ihre Aufnahme nicht öffnen kann, exportieren Sie eine kompatible PCM-WAV-Datei und versuchen Sie es erneut.

---

## Übung 2 – Ein Beispiel ausführen

Jedes Beispiel akzeptiert einen Dateipfad. Ohne Pfadangabe sucht es nach allen `zava-*.wav` Dateien in `samples/audio/`. Beginnen Sie mit einer kurzen Aufnahme, damit Sie das Ergebnis überprüfen können, bevor Sie eine längere ausprobieren.

### Python

Installieren Sie die Anforderungen in Ihrer ausgewählten Python-Umgebung und führen Sie das Beispiel anschließend im Stammverzeichnis des Repositorys aus:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

In PowerShell werden die Pfade entsprechend mit umgekehrten Schrägstrichen angegeben:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Das Programm lädt das Modell herunter, falls es noch nicht im Cache liegt, lädt es, gibt den erkannten Text aus und schließt seine Audiositzung. Bei Dateien mit einer Länge von mehr als 30 Sekunden erstellt es temporäre PCM-WAV-Abschnitte und fügt deren Transkripte zusammen. Das temporäre Verzeichnis wird beim Verlassen des Chunk-Kontexts bereinigt; das Modell wird entladen und der Manager in einem `finally` Block geschlossen.

### JavaScript

Installieren Sie die Abhängigkeiten aus dem JavaScript-Verzeichnis und führen Sie das Beispiel anschließend im Stammverzeichnis des Repositorys aus:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

Verwenden Sie in PowerShell dieselben Befehle mit `javascript\foundry-local-whisper.mjs` und `samples\audio\zava-customer-inquiry.wav` im letzten Befehl.

Das Beispiel erstellt eine `AudioSession`, setzt die Anfragesprache auf `"en"`und gibt den Text des `speechResult` Elements aus. Es gibt die Sitzung und den Manager frei und entlädt das Modell in `finally`; es startet keinen Webdienst.

### C#

Führen Sie das vorhandene Projekt im Stammverzeichnis des Repositorys aus. `whisper` wählt diese Übung über den Befehlsrouter des Projekts aus:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Der entsprechende PowerShell-Pfad lautet:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Das Beispiel erstellt eine native `AudioSession`, setzt die Sprache über `"en"` auf `RequestOptions`und aktiviert Streaming. Es sammelt den `SpeechSegmentItem` Text, bevor das Transkript ausgegeben wird. Nach erfolgreicher Verarbeitung wird die Sitzung freigegeben und das Modell entladen.

> **Problembehandlung:** Wenn das Modell im Katalog fehlt oder nicht geladen werden kann, überprüfen Sie Ihr Gerät, die Laufzeitumgebung, den Speicherplatz und die Foundry Local-Installation. Der erste Modell-Download kann mehrere Minuten dauern.

---

## Übung 3 – Den Code nachvollziehen

Verfolgen Sie nun den Weg von der Aufnahme über die Modellauswahl bis zum Transkript. Die folgenden Ausschnitte stammen aus den vorhandenen Beispielen und sind keine eigenständigen Programme; führen Sie die Dateien aus Übung 2 aus, um deren Einrichtung und Bereinigung einzubeziehen.

### Mit einem Modell beginnen

In Python ist der Alias der benutzerfreundliche Name, mit dem das Modell im Katalog gefunden wird:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Das vollständige Beispiel prüft, ob das Modell fehlt, lädt es bei Bedarf herunter und lädt es anschließend. Dadurch steht das Modell für eine Audiositzung zur Verfügung.

### Eine Anfrage hinzufügen

Das Python-Beispiel stellt eine Aufnahme oder einen Abschnitt als Audioelement dar. Dieser Ausschnitt verwendet ein ausgewähltes `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` gibt die zu transkribierende Datei an. Wie im nächsten Abschnitt gezeigt, erstellt und schließt das vollständige Beispiel die Anfrage in einem Kontextmanager.

### Die Anfrage verarbeiten

Die Sitzung verwaltet den Transkriptionsvorgang. Der `audio_chunks()` Kontextmanager liefert bei einer kurzen Datei den ursprünglichen Pfad oder bei einer längeren Datei Pfade zu temporären Abschnitten; Anfrage- und Antwortkontextmanager geben ihre Ressourcen nach der Verwendung frei:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Die Sitzungsoptionen fordern eine englische Transkription an. Der Hilfsprogrammcode liest WAV-Frames mit `wave` und bereinigt beim Verlassen des Kontexts das temporäre Verzeichnis, auch bei einer Ausnahme. Das Hilfsprogramm des Beispiels fügt Text aus `transcription_text()` und `SpeechResultItem` Antworten sowie `TextItem` Teilen innerhalb einer `TextItem` zusammen `MessageItem`. Es löst einen Fehler aus, wenn keine Transkriptionstextelemente zurückgegeben werden.

### Die JavaScript-Sitzung vergleichen

Auch das JavaScript-Beispiel verwendet eine native Sitzung. Dieser Ausschnitt setzt voraus, dass `AudioSession`, `Request`und `Item` importiert und das Modell bereits geladen ist:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

Der `audioPath` verweist auf die ursprüngliche kurze WAV-Datei oder bei einer längeren Aufnahme auf einen der temporären Abschnitte. Das vollständige Beispiel erstellt eine Sitzung und verwendet sie für jede Datei oder jeden Abschnitt erneut.

### Die C# -Sitzung vergleichen

Das C# Beispiel verwendet ebenfalls eine native Sitzung, fordert jedoch gestreamte Ergebnisse an. Das Hilfsprogramm sammelt jedes Segment in einem Transkript, anstatt die Segmente bei ihrem Eintreffen auszugeben. Dieser Ausschnitt setzt voraus, dass die Sitzung bereits erstellt und Streaming aktiviert wurde:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

Das vollständige Hilfsprogramm gibt `transcript.ToString()`zurück. Durch Freigeben der Antwortobjekte, der endgültigen Antwort und der Sitzung werden deren Ressourcen freigegeben.

---

## Übung 4 – Kurze und lange Aufnahmen vergleichen

Vergleichen Sie zunächst das kurze Transkript mit dem Text im Generator. Achten Sie besonders auf Produktnamen, Zahlen und Fachbegriffe. Die Modellausgabe kann variieren; ein plausibles Transkript ist daher nicht unbedingt korrekt.

Bei einem Test unter Windows x64 mit dem JavaScript SDK 2.5.0 wurde für eine kurze Aufnahme Text ausgegeben, aber Produktnamen wurden falsch erkannt; es wurde keine Audiodauer zurückgegeben. Die vom Beispiel ausgegebene verstrichene Zeit ist die Verarbeitungszeit, nicht die Dauer der Aufnahme.

Probieren Sie anschließend eine längere Aufnahme aus und achten Sie auf die Unterschiede zwischen den Implementierungen:

| Sprachzweig | Ansatz des Repositorys für lange Audiodateien |
|-------|---------------------------------------|
| Python | Verwendet `wave` zum Lesen von PCM-WAV-Frames, schreibt bei Dateien mit einer Länge von mehr als 30 Sekunden temporäre Abschnitte und fügt deren Transkripte zusammen. |
| JavaScript | Ermittelt die Format- und Daten-Chunks in einer PCM-WAV-Datei, schreibt bei Dateien mit einer Länge von mehr als 30 Sekunden temporäre Abschnitte und fügt deren Transkripte zusammen. |
| C# | Ermittelt die Format- und Daten-Chunks in einer PCM-WAV-Datei und verwendet temporäre 30-Sekunden-Abschnitte, bevor die Ergebnisse zusammengefügt werden. |

> **Wichtig:** Das Aufteilen in Abschnitte garantiert kein vollständiges Transkript. Bei einem Test unter Windows x64 erreichten die Python- und JavaScript- `whisper-medium` Beispiele das Ende der langen Aufnahme, ließen jedoch umfangreiche Passagen darin aus. Ein Vergleich mit 15-Sekunden-Abschnitten erfasste mehr von dieser Aufnahme, ließ dafür aber bei zwei anderen mehr Wörter aus. Vergleichen Sie das gesamte Transkript mit der Quelle, nicht nur Anfang und Ende. Die Ergebnisse können je nach Modell und Gerät variieren.

Die JavaScript- und C# Chunker unterstützen unkomprimierte PCM-WAV-Dateien mit 8-, 16-, 24- oder 32-Bit-Samples; fehlerhafte oder nicht unterstützte Formate werden abgelehnt. Für komprimiertes Audio, MP3 und M4A ist die Unterstützung durch diese Repository-Beispiele nicht nachgewiesen. Alle drei Beispiele bereinigen temporäre Chunk-Dateien nach der Verarbeitung, auch wenn die Transkription fehlschlägt. Verwenden Sie nur Aufnahmen, zu deren Verarbeitung Sie berechtigt sind.

### Die Batch-Beispiele ausprobieren

Sobald eine kurze Datei funktioniert, führen Sie das ausgewählte Beispiel **ohne Dateiargument** im Stammverzeichnis des Repositorys aus. Es erkennt jede `zava-*.wav` Datei, einschließlich des längeren Rundgangs, falls vorhanden:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

Verwenden Sie in PowerShell `python python\foundry-local-whisper.py` oder `node javascript\foundry-local-whisper.mjs`; der C# Befehl ist derselbe. Diese Befehle können viel Zeit in Anspruch nehmen: Führen Sie nur den Sprachzweig aus, den Sie erkunden möchten.

### Vergleichen Sie mit dem Gehörten

1. Wählen Sie ein kurzes Beispiel aus und suchen Sie dessen `text` in `samples/audio/generate_samples.py`. Lesen Sie den Originaltext, während Sie sich die Aufnahme anhören.
2. Vergleichen Sie das Transkript mit diesem Text. Notieren Sie einen Produktnamen, eine Zahl oder einen Fachbegriff, den das Modell richtig erkannt hat, und einen, den es nicht erkannt hat. Wenn es keine Fehler gibt, probieren Sie eine andere Aufnahme aus.
3. Wenn Sie eine weitere Sprachspur konfiguriert haben, führen Sie **dieselbe WAV-Datei** damit aus und vergleichen Sie Auslassungen und Formulierungen. Unterschiede können durch den Anfragepfad oder die Modellvariante entstehen; dies ist eine Beobachtungsübung und kein Paritätstest.
4. Transkribieren Sie optional `zava-full-project-walkthrough.wav` explizit. Achten Sie in der ausgewählten Spur auf Chunk-Nachrichten und vergleichen Sie anschließend den Anfang, eine scheinbare Grenze und das Ende mit dem Original. Halten Sie an und untersuchen Sie die Ursache, wenn die Verarbeitung fehlschlägt; eine erfolgreiche Ausgabe beweist keine vollständige Abdeckung.

> **Tipp:** Ein Chunk ist ein kurzer Abschnitt einer Aufnahme. Alle drei Beispiele teilen lange Audiodateien an festen Grenzen von 30 Sekunden auf, nicht an Satzgrenzen. Daher können Wörter oder Kontext in der Nähe einer Teilungsstelle verloren gehen oder verändert werden.

### Zu bedenkende Fragen

1. Welche Wörter hat das Modell falsch verstanden, und wie könnten Sie sie überprüfen?
2. Welche Informationen könnten verloren gehen, wenn ein Satz eine Chunk-Grenze überschreitet?
3. Warum muss ein Transkript möglicherweise von einem Menschen überprüft werden, bevor es weitergegeben wird?

---

## Übung 5 – Experimentieren und Fehler beheben

Nehmen Sie eine kleine Änderung an Ihrer Eingabe vor und beobachten Sie das Ergebnis. Ein ruhiger Raum, deutliche Sprache und eine kurze Aufnahme erleichtern die Feststellung, ob die Pipeline funktioniert.

1. **Nehmen Sie einen kurzen Satz auf:** Speichern Sie mit Ihrem üblichen Aufnahmeprogramm eine PCM-WAV-Datei, überprüfen Sie deren Eigenschaften wie in Übung 1 und übergeben Sie ihren Pfad an eines der Beispiele. Vergleichen Sie das Transkript mit Ihrem Satz.
2. **Ändern Sie das Thema:** Probieren Sie ein anderes Zava-Beispiel oder eine eigene autorisierte Aufnahme aus. Prüfen Sie, ob Namen und Zahlen zuverlässig erkannt werden.
3. **Verwenden Sie den Text in einer Chat-Aufgabe:** Nachdem Sie das Transkript auf Fehler überprüft haben, fügen Sie einen kurzen Abschnitt in ein Chat-Beispiel aus Teil 3 ein und bitten Sie um eine Zusammenfassung. Vergleichen Sie die Zusammenfassung mit dem Transkript; dabei können zusätzliche Fehler entstehen.

Wenn ein Ergebnis nicht Ihren Erwartungen entspricht, verwenden Sie das Symptom, um den nächsten Schritt einzugrenzen:

| Symptom | Zu überprüfen |
|---------|---------------|
| Datei nicht gefunden oder keine Beispiele | Führen Sie den Befehl im Stammverzeichnis des Repositorys aus, überprüfen Sie den Pfad und die Dateierweiterung oder erzeugen Sie die Beispiel-WAV-Dateien in Übung 1. |
| Modelldownload oder -laden schlägt fehl | Überprüfen Sie die Verbindung für den ersten Download, den verfügbaren Speicherplatz, die Laufzeitversion und die Geräteunterstützung. Die C# Ausgabe meldet außerdem den Status der Einrichtung des Ausführungsanbieters. |
| WAV-Datei kann nicht gelesen oder in Chunks aufgeteilt werden | Überprüfen Sie Format und Dauer; exportieren Sie eine unkomprimierte PCM-WAV-Datei und versuchen Sie es erneut. |
| Leeres oder ungenaues Transkript | Versuchen Sie eine kurze, deutliche englische Aufnahme, überprüfen Sie die Spracheinstellung und vergleichen Sie das Ergebnis mit dem Original. Python meldet einen Fehler, wenn die Antwort keine Transkriptionstextelemente enthält. |
| Lange Ausgabe scheint unvollständig | Vergleichen Sie das gesamte Transkript mit der Quelle. Versuchen Sie kürzere Aufnahmen oder manuell vorbereitete kürzere Abschnitte und überprüfen Sie auch diese Ergebnisse; kürzere Abschnitte sind nicht zwangsläufig vollständig. |

---

## Wichtige Erkenntnisse

Sie sind von einer Texteingabe zu einer Audioeingabe übergegangen und führen die Inferenz weiterhin lokal aus. Der Katalog hilft nach wie vor dabei, ein Modell zu finden und zu laden, aber für die Transkription werden audiospezifische APIs verwendet.

Die Repository-Beispiele verwenden unterschiedliche Anfragepfade für Audio und unterschiedliche Verfahren zur Verarbeitung langer Dateien. Vergleichen Sie ihre Ergebnisse, statt eine gleichwertige Genauigkeit oder Abdeckung anzunehmen.

| Konzept | Wissenswertes |
|---------|------------------|
| Modellvorbereitung | Auswählen, bei Bedarf herunterladen und laden `whisper-medium`. |
| Sprache | Alle drei Beispiele fordern Englisch an. Überprüfen Sie die Ausgabe immer. |
| Audioverarbeitung | Alle drei teilen längere PCM-WAV-Dateien in Chunks auf; Python verwendet `wave`, während JavaScript und C# das RIFF-Format und die Daten-Chunks lokalisieren. |
| Überprüfung | Die Parität bei langen Audiodateien und die Transkriptionsgenauigkeit wurden nicht ermittelt. |

---

## Ressourcen

- [Microsoft Learn: Audiodateien mit Foundry Local transkribieren](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Mit Inference-SDKs integrieren](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Nächster Schritt

Fahren Sie fort mit [Teil 10: Benutzerdefinierte Modelle oder Hugging-Face-Modelle verwenden](part10-custom-models.md) und erfahren Sie, wie Sie ein anderes Modell in Foundry Local einbinden können.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->