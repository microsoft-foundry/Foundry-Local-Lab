![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Teil 10: Benutzerdefinierte oder Hugging-Face-Modelle mit Foundry Local verwenden

> **Ziel:** Erkunden Sie, wie ein kompatibles Hugging-Face-Modell in das ONNX-Format kompiliert, bei Foundry Local registriert und über die CLI sowie eine OpenAI-kompatible API verwendet werden kann.

## Überblick

Foundry Local wird mit einem Katalog vorkompilierter Modelle ausgeliefert, aber Sie sind nicht auf diese Liste beschränkt. Einige Sprachmodelle, die auf [Hugging Face](https://huggingface.co/) verfügbar sind oder lokal im PyTorch- / Safetensors-Format gespeichert sind, können in ein kompatibles ONNX-Runtime-GenAI-Modell konvertiert werden. Die Unterstützung hängt von der Modellarchitektur, den Konvertierungstools und der Zielhardware ab.

In den folgenden Übungen wird der **ONNX Runtime GenAI Model Builder**. Microsoft dokumentiert außerdem [Olive zur Modellkompilierung](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) und empfiehlt, die aktuellen modellspezifischen Rezepte zu prüfen. Konvertierungsbefehle und unterstützte Architekturen können sich zwischen Releases ändern.

In diesem Lab wird **Qwen/Qwen3-0.6B** von Hugging Face als Beispiel verwendet. Für dieses Beispiel muss ein Modell heruntergeladen werden; es wurde nicht mit jeder aktuellen Version des Model Builders erneut überprüft. Falls die Konvertierung fehlschlägt, lesen Sie vor dem Fortfahren den aktuellen [Foundry-Local-Leitfaden zur Kompilierung](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) und das Rezept des Modells.

---

## Lernziele

Am Ende dieses Labs können Sie:

- erläutern, warum die Kompilierung benutzerdefinierter Modelle nützlich ist und wann sie erforderlich sein kann
- den ONNX-Runtime-GenAI-Model-Builder installieren
- ein Hugging-Face-Modell mit einem einzigen Befehl in ein optimiertes ONNX-Format kompilieren
- die wichtigsten Kompilierungsparameter verstehen (Ausführungsanbieter, Genauigkeit)
- Modellmetadaten für die Erkennung im SDK-Cache erstellen
- ein kompatibles kompiliertes Modell bei der Foundry-Local-CLI registrieren
- mit der CLI, der REST-API und dem OpenAI-SDK Inferenzen mit dem benutzerdefinierten Modell ausführen

---

## Voraussetzungen

| Anforderung | Details |
|-------------|---------|
| **Foundry-Local-CLI** | Installiert und auf Ihrem `PATH` ([Teil 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Der vom Workshop unterstützte Python-Versionsbereich; für den Builder gelten außerdem eigene Versionsanforderungen |
| **pip** | Python-Paketmanager |
| **Speicherplatz** | Mindestens 5 GB freier Speicherplatz für die Quelldateien und die kompilierten Modelldateien |
| **Hugging-Face-Konto** | Bei einigen Modellen müssen Sie vor dem Herunterladen einer Lizenz zustimmen. Qwen3-0.6B verwendet die Apache-2.0-Lizenz und ist kostenlos verfügbar. |

---

## Umgebung einrichten

Für die Modellkompilierung werden mehrere umfangreiche Python-Pakete benötigt (PyTorch, ONNX Runtime GenAI, Transformers). Erstellen Sie eine eigene virtuelle Umgebung, damit diese Pakete Ihre System-Python-Installation oder andere Projekte nicht beeinträchtigen.

```bash
# From the repository root
python -m venv .venv
```

Aktivieren Sie die Umgebung:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Aktualisieren Sie pip, um Probleme bei der Abhängigkeitsauflösung zu vermeiden:

```bash
python -m pip install --upgrade pip
```

> **Tipp:** Wenn Sie bereits eine `.venv` aus früheren Labs haben, können Sie sie wiederverwenden. Achten Sie darauf, dass sie vor dem Fortfahren aktiviert ist.

---

## Konzept: Die Kompilierungspipeline

Foundry Local benötigt Modelle im ONNX-Format mit einer ONNX-Runtime-GenAI-Konfiguration. Die meisten Open-Source-Modelle auf Hugging Face werden mit PyTorch- oder Safetensors-Gewichten bereitgestellt, daher ist eine Konvertierung erforderlich.

![Pipeline zur Kompilierung benutzerdefinierter Modelle](../../../images/custom-model-pipeline.svg)

### Was macht der Model Builder?

1. **Lädt** das Quellmodell von Hugging Face herunter (oder liest es von einem lokalen Pfad ein).
2. **Konvertiert** die PyTorch- oder / Safetensors-Gewichte in das ONNX-Format.
3. **Quantisiert** das Modell mit geringerer Genauigkeit (zum Beispiel mit int4,) um den Speicherbedarf zu reduzieren und den Durchsatz zu verbessern.
4. **Erstellt** die ONNX-Runtime-GenAI-Konfiguration (`genai_config.json`), die Chat-Vorlage (`chat_template.jinja`)sowie alle Tokenizer-Dateien, damit Foundry Local das Modell laden und bereitstellen kann.

### ONNX Runtime GenAI Model Builder im Vergleich zu Microsoft Olive

Möglicherweise stoßen Sie auf Verweise auf **Microsoft Olive** als alternatives Tool zur Modelloptimierung. Beide Tools können ONNX-Modelle erzeugen, dienen jedoch unterschiedlichen Zwecken und bringen verschiedene Kompromisse mit sich:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Paket** | `onnxruntime-genai` | `olive-ai` |
| **Hauptzweck** | Generative KI-Modelle für ONNX-Runtime-GenAI-Inferenz konvertieren und quantisieren | Framework zur durchgängigen Modelloptimierung mit Unterstützung für viele Backends und Hardwareziele |
| **Benutzerfreundlichkeit** | Einzelner Befehl – Konvertierung und Quantisierung in einem Schritt | Workflowbasiert – konfigurierbare Pipelines mit mehreren Durchläufen und YAML/JSON |
| **Ausgabeformat** | ONNX-Runtime-GenAI-Format | Generisches ONNX, ONNX Runtime GenAI oder andere Formate, je nach Workflow |
| **Hardwareziele** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN und mehr |
| **Quantisierungsoptionen** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 sowie Graphoptimierungen und schichtweise Abstimmung |
| **Modellumfang** | Generative KI-Modelle (LLMs, SLMs) | Jedes ONNX-konvertierbare Modell (Bildverarbeitung, NLP, Audio, multimodal) |
| **Am besten geeignet für** | Schnelle Kompilierung eines einzelnen Modells für lokale Inferenz | Produktionspipelines, die eine präzise Steuerung der Optimierung benötigen |
| **Abhängigkeitsumfang** | Mittel (PyTorch, Transformers, ONNX Runtime) | Größer (ergänzt um das Olive-Framework und optionale Extras je nach Workflow) |
| **Integration mit Foundry Local** | Erfordert kompatible Assets und Registrierung | Hängt vom ausgewählten Rezept und Ausgabeformat ab |

> **Hinweis:** Die Ausgabe des Model Builders und die Hardwareunterstützung variieren je nach Version und Modell. Der aktuelle [Foundry-Local-Leitfaden zur Kompilierung](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) verwendet Olive; lesen Sie ihn und die [Olive-Dokumentation](https://microsoft.github.io/Olive/) für einen aktuellen Konvertierungsweg. Das im Kompilierungsleitfaden verlinkte Rezept-Repository war zum Zeitpunkt der Überprüfung nicht verfügbar.

> **Hinweis:** Die Qwen3-Konvertierung und die anschließende Registrierung in diesem Lab wurden mit den aktuellen Tools nicht durchgängig erneut überprüft. Falls sie fehlschlagen, verwenden Sie den aktuellen Foundry-Local-Leitfaden zur Kompilierung und das darin unterstützte Rezept.

---

## Übungen

### Übung 1: ONNX Runtime GenAI Model Builder installieren

Installieren Sie das ONNX-Runtime-GenAI-Paket, das das Model-Builder-Tool enthält:

```bash
pip install onnxruntime-genai
```

Überprüfen Sie die Installation, indem Sie sicherstellen, dass der Model Builder verfügbar ist:

```bash
python -m onnxruntime_genai.models.builder --help
```

Die Hilfeausgabe sollte Parameter wie `-m` (Modellname), `-o` (Ausgabepfad), `-p` (Genauigkeit), sowie `-e` (Ausführungsanbieter).

> **Hinweis:** Der Model Builder hängt von PyTorch, Transformers, ONNX IR und weiteren Paketen ab. Das `onnxruntime-genai` Paket allein installiert diese Builder-Abhängigkeiten möglicherweise nicht. Wenn der Hilfebefehl ein fehlendes Modul meldet, installieren Sie die erforderlichen Abhängigkeiten aus einer genehmigten Paketquelle und versuchen Sie es erneut.

Laden Sie Modelle nur aus vertrauenswürdigen Quellen herunter und prüfen Sie deren Lizenzen. Die Option `hf_remote=true` des Builders ermöglicht die Ausführung von Code, der vom Modell bereitgestellt wird. Lassen Sie sie deaktiviert, sofern Sie diesen Code nicht überprüft haben und ihm vertrauen. Weitere Informationen finden Sie in der [Dokumentation des Builders](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Übung 2: Qwen3-0.6B für die CPU kompilieren

Führen Sie den folgenden Befehl aus, um das Modell Qwen3-0.6B von Hugging Face herunterzuladen und mit int4-Quantisierung für CPU-Inferenz zu kompilieren:

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### Bedeutung der einzelnen Parameter

| Parameter | Zweck | Verwendeter Wert |
|-----------|---------|------------|
| `-m` | Die Hugging-Face-Modell-ID oder ein lokaler Verzeichnispfad | `Qwen/Qwen3-0.6B` |
| `-o` | Verzeichnis, in dem das kompilierte ONNX-Modell gespeichert wird | `models/qwen3` |
| `-p` | Bei der Kompilierung angewendete Quantisierungsgenauigkeit | `int4` |
| `-e` | ONNX-Runtime-Ausführungsanbieter (Zielhardware) | `cpu` |
| `--extra_options hf_token=false` | Überspringt die Hugging-Face-Authentifizierung (für öffentliche Modelle geeignet) | `hf_token=false` |

Kompilierungsdauer und Speicherbedarf hängen von der Hardware, dem Modell und der Builder-Version ab.

Nach Abschluss des Befehls sollte ein `models/qwen3` Verzeichnis mit den kompilierten Modelldateien vorhanden sein. Überprüfen Sie die Ausgabe:

```bash
ls models/qwen3
```

Suchen Sie nach `genai_config.json`, ONNX-Modell-Assets und der Tokenizer-Konfiguration. Dateinamen und Begleitdateien können je nach Modell und Builder-Version abweichen.

---

### Übung 3: Für die GPU kompilieren (Optional)

Wenn Sie eine NVIDIA-GPU mit CUDA-Unterstützung haben, können Sie für schnellere Inferenz eine für die GPU optimierte Variante kompilieren:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Hinweis:** Für die GPU-Kompilierung werden `onnxruntime-gpu` und eine funktionierende CUDA-Installation benötigt. Sind diese nicht vorhanden, meldet der Model Builder einen Fehler. Sie können diese Übung überspringen und mit der CPU-Variante fortfahren.

#### Referenz zur hardwarespezifischen Kompilierung

| Ziel | Ausführungsanbieter (`-e`) | Empfohlene Genauigkeit (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA-GPU | `cuda` | `fp16` oder `int4` |
| DirectML (Windows-GPU) | `dml` | `fp16` oder `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Kompromisse bei der Genauigkeit

| Genauigkeit | Größe | Hinweise |
|-----------|------|----------------|
| `fp32` | Größer | Ausgangswert; auf Ihrer Hardware vergleichen |
| `fp16` | Kleiner als fp32 | Oft für unterstützte GPU-Hardware geeignet |
| `int8` | Kleinere Gewichte | Qualität und Geschwindigkeit für Ihr Modell messen |
| `int4` | Kleinere Gewichte | Qualität und Geschwindigkeit für Ihr Modell messen |

Quantisierung kann sich je nach Modell und Gerät unterschiedlich auf Qualität und Leistung auswirken. Benchmarken Sie die Optionen, die Ihr Modell und der Ausführungsanbieter unterstützen.

Für unterstützte CUDA-Konfigurationen bietet der Builder außerdem `--extra_options use_cuda_bf16=true` für BF16-Eingabe- und Ausgabetypen. Beachten Sie die [Referenz zum Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) bezüglich Modell- und Versionsbeschränkungen; BF16 ist kein allgemeiner Ersatz für die oben genannten `-p` Werte.

---

### Übung 4: Modellkonfiguration prüfen

Das kompilierte Verzeichnis sollte `genai_config.json` sowie die Tokenizer- und Chat-Vorlagendateien des Modells enthalten. Die genauen Dateien und das Vorlagenformat hängen vom Modell und dem Konvertierungstool ab. Prüfen Sie den [aktuellen Kompilierungsleitfaden](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) falls die Ausgabe abweicht.

#### Schritt 1: Kompilierte Ausgabe prüfen

Listen Sie den Inhalt des Verzeichnisses mit dem kompilierten Modell auf:

```bash
ls models/qwen3
```

Suchen Sie nach den generierten ONNX-Assets, `genai_config.json`sowie den Tokenizer-Dateien. Eine separate Datei für die Chat-Vorlage ist möglicherweise nicht vorhanden.

#### Schritt 2: Metadaten für die Erkennung im SDK-Cache erstellen

Der aktuelle Kompilierungsleitfaden verwendet eine `inference_model.json` Datei, um ein kompiliertes Modell für die Erkennung im SDK-Cache zu benennen. Erstellen Sie im Stammverzeichnis des Repositorys ein Python-Skript namens `generate_model_metadata.py` **im Stammverzeichnis des Repositorys**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

Führen Sie das Skript im Stammverzeichnis des Repositorys aus:

```bash
python generate_model_metadata.py
```

Das `Name` identifiziert das kompilierte Modell für das SDK-Cache-Beispiel. Auch bei der CLI-Registrierung in Übung 6 wird dieser eindeutige Name verwendet, damit es nicht mit dem Modell aus dem Katalog verwechselt wird. `qwen3-0.6b` -Modell.

#### Schritt 3: Konfiguration überprüfen

Öffnen Sie `models/qwen3/inference_model.json` und bestätigen Sie, dass das Feld `Name` enthalten ist. Die Tokenizer- und Chat-Vorlagendateien des Modells sind von diesen Metadaten getrennt.

---

### Übung 5: Verzeichnisstruktur des Modells überprüfen

Der Model Builder legt alle kompilierten Dateien direkt im angegebenen Ausgabeverzeichnis ab. Überprüfen Sie, ob die endgültige Struktur korrekt aussieht:

```bash
ls models/qwen3
```

Das Verzeichnis kann Dateien wie die folgenden enthalten; Namen und Begleit-Assets hängen vom Builder und vom Modell ab:

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

Die CLI benötigt ein kompatibles Verzeichnis mit `genai_config.json` und den zugehörigen Modell-Assets.

---

### Übung 6: Modell bei der CLI registrieren

Registrieren Sie den kompilierten Ordner mit einer eigenen Modell-ID. Bei der Registrierung werden die vorhandenen Dateien referenziert; sie werden nicht in den Cache kopiert:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Überprüfen Sie das registrierte Modell:

```bash
foundry model info qwen3-workshop:1
```

Lassen Sie das kompilierte Verzeichnis bestehen, solange die Registrierung verwendet wird. `foundry cache cd` ändert das Cache-Verzeichnis; es registriert kein Modell.

---

### Übung 7: Benutzerdefiniertes Modell mit der CLI ausführen

Starte eine interaktive Chatsitzung mit der registrierten Modell-ID:

```bash
foundry run qwen3-workshop:1 --verbose
```

Das `--verbose` Flag zeigt zusätzliche Diagnoseinformationen an, die hilfreich sind, wenn du ein benutzerdefiniertes Modell zum ersten Mal testest. Wenn das Modell erfolgreich geladen wird, erscheint eine interaktive Eingabeaufforderung. Probiere einige Nachrichten aus:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Gib `exit` ein oder drücke `Ctrl+C` , um die Sitzung zu beenden.

> **Fehlerbehebung:** Wenn das Modell nicht geladen werden kann, überprüfe Folgendes:
> - Die `genai_config.json` -Datei wurde vom Model Builder erstellt.
> - Der kompilierte Ordner befindet sich weiterhin unter dem Pfad, der an `foundry model register`.
> - Die ONNX-Modelldateien befinden sich im richtigen Verzeichnis.
> - Es ist genügend RAM für das Modell, die Laufzeitumgebung und den ausgewählten Ausführungsanbieter verfügbar.
> - Wenn das Modell `<think>...</think>` -Tags ausgibt, prüfe in der modellspezifischen Dokumentation und der Chatvorlage, welche Einstellungen für das Denkverhalten unterstützt werden.

---

### Übung 8: Das benutzerdefinierte Modell über die REST-API abfragen

Wenn du die interaktive Sitzung in Übung 7 beendet hast, ist das Modell möglicherweise nicht mehr geladen. Starte zuerst den Foundry Local-Dienst und lade das Modell:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Prüfe, auf welchem Port der Dienst ausgeführt wird:

```bash
foundry server status
```

Sende dann eine Anfrage (Ersetze `5273` durch deinen tatsächlichen Port, falls dieser abweicht):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Hinweis für Windows:** Der `curl` obige Befehl verwendet Bash-Syntax. Verwende unter Windows stattdessen das folgende PowerShell- `Invoke-RestMethod` Cmdlet.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### Übung 9: Das benutzerdefinierte Modell mit dem OpenAI SDK verwenden

Du kannst dich mit deinem benutzerdefinierten Modell verbinden und dabei genau denselben OpenAI-SDK-Code verwenden wie für die integrierten Modelle (siehe [Teil 3](part3-sdk-and-apis.md)). Der einzige Unterschied ist der Modellname.

Ersetze in jedem Beispiel `5273` durch den in `foundry server status` Übung 8 gemeldeten Port. Lass den Dienst ausgeführt und das registrierte Modell geladen, solange du die Anfrage stellst.

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **Wichtiger Hinweis:** Kompatible registrierte Modelle verwenden dieselbe lokale API. Einzelne Modelle unterstützen möglicherweise unterschiedliche Funktionen und Anfrageparameter.

---

### Übung 10: Das benutzerdefinierte Modell mit dem Foundry Local SDK testen

Die Registrierung über die CLI und ein vom SDK verwalteter Modellkatalog sind separate Möglichkeiten, ein benutzerdefiniertes Modell zu finden. Um die vom SDK verwaltete Inferenz zu erkunden, verwende die Python-, JavaScript- oder C-# Beispiele im [aktuellen Kompilierungshandbuch](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Lege das Modellcache-Verzeichnis des SDK auf das **übergeordnete Verzeichnis** deines kompilierten Modellverzeichnisses fest, wähle `qwen3-workshop:1` aus den zwischengespeicherten Modellen aus und entlade es nach der Verwendung. Die Beispiele im Handbuch verwenden einen anderen Modellnamen und Pfad; passe daher beides für diese Übung an. Die Erkennung über den SDK-Cache und die Qwen3-Konvertierung wurden für diesen Workshop nicht erneut vollständig überprüft.

---

## Ein Modell zum Kompilieren auswählen

Qwen3-0.6B dient in diesem Lab als Referenzbeispiel, da es klein und schnell zu kompilieren ist und unter der Apache-2.0-Lizenz frei verfügbar ist. Du kannst jedoch viele andere Modelle kompilieren. Hier sind einige Vorschläge:

| Modell | Hugging-Face-ID | Parameter | Lizenz | Hinweise |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0,6B | Apache 2.0 | Sehr klein, schnelle Kompilierung, gut zum Testen |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1,7B | Apache 2.0 | Bessere Qualität, weiterhin schnell zu kompilieren |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Hohe Qualität, benötigt mehr RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Die Lizenz muss auf Hugging Face akzeptiert werden |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Hohe Qualität, größerer Download und längere Kompilierung |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3,8B | MIT | Bereits im Foundry Local-Katalog enthalten (nützlich zum Vergleichen) |

> **Lizenzhinweis:** Prüfe immer die Lizenz des Modells auf Hugging Face, bevor du es verwendest. Bei einigen Modellen (wie Llama) musst du eine Lizenzvereinbarung akzeptieren und dich bei `huggingface-cli login` authentifizieren, bevor du das Modell herunterlädst.

---

## Konzepte: Wann benutzerdefinierte Modelle verwenden

| Szenario | Warum ein eigenes Modell kompilieren? |
|----------|----------------------|
| **Ein benötigtes Modell ist nicht im Katalog enthalten** | Der Foundry Local-Katalog wird kuratiert. Wenn das gewünschte Modell nicht aufgeführt ist, kannst du es selbst kompilieren. |
| **Feinabgestimmte Modelle** | Wenn du ein Modell mit domänenspezifischen Daten feinabgestimmt hast, musst du deine eigenen Gewichte kompilieren. |
| **Spezielle Quantisierungsanforderungen** | Möglicherweise möchtest du eine Präzision oder Quantisierungsstrategie verwenden, die von der Standardeinstellung des Katalogs abweicht. |
| **Neuere Modellversionen** | Wenn ein neues Modell auf Hugging Face veröffentlicht wird, ist es möglicherweise noch nicht im Foundry Local-Katalog enthalten. Wenn du es selbst kompilierst, erhältst du sofortigen Zugriff. |
| **Forschung und Experimente** | Verschiedene Modellarchitekturen, Größen oder Konfigurationen lokal ausprobieren, bevor du dich für eine Produktionslösung entscheidest. |

---

## Zusammenfassung

In diesem Lab hast du gelernt:

| Schritt | Deine Tätigkeit |
|------|-------------|
| 1 | Den ONNX Runtime GenAI Model Builder installiert |
| 2 | Kompiliert `Qwen/Qwen3-0.6B` von Hugging Face zu einem optimierten ONNX-Modell |
| 3 | Modellmetadaten für die Erkennung durch den SDK-Cache erstellt |
| 4 | Das kompilierte Modell mit der CLI registriert |
| 5 | Mit dem benutzerdefinierten Modell über die CLI einen interaktiven Chat ausgeführt |
| 6 | Das Modell über die OpenAI-kompatible REST-API abgefragt |
| 7 | Eine Verbindung über Python, JavaScript und C hergestellt# und dabei das OpenAI SDK verwendet |
| 8 | Die aktuellen SDK-Beispiele für benutzerdefinierte Modelle erkundet |

Kompatible Modelle benötigen eine unterstützte Architektur, ONNX Runtime GenAI-Ressourcen und eine geeignete Konfiguration. Über die OpenAI-kompatible API können Clients ein registriertes Modell über den lokalen Dienst verwenden.

---

## Wichtigste Erkenntnisse

| Konzept | Details |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Konvertiert Hugging-Face-Modelle mit Quantisierung in einem einzigen Befehl in das ONNX-Format |
| ONNX-Format | Foundry Local benötigt ONNX-Modelle mit ONNX Runtime GenAI-Konfiguration |
| Chatvorlagen | Der Tokenizer und die Vorlage des Modells legen fest, wie Prompts formatiert werden |
| Hardwareziele | Für CPU, NVIDIA GPU (CUDA), DirectML (Windows GPU)oder WebGPU kompilieren – je nach deiner Hardware |
| Quantisierung | Niedrigere Präzision (int4) verringert die Größe und erhöht die Geschwindigkeit, geht jedoch zulasten einer gewissen Genauigkeit; fp16 erhält eine hohe Qualität auf GPUs |
| API-Kompatibilität | Benutzerdefinierte Modelle verwenden dieselbe OpenAI-kompatible API wie integrierte Modelle |
| Foundry Local SDK | Konfiguriere den Cache oder lokalen Katalog des SDK, damit ein benutzerdefiniertes Modell gefunden werden kann |

---

## Weiterführende Informationen

| Ressource | Link |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Anleitung für benutzerdefinierte Foundry Local-Modelle | [Modelle für Foundry Local kompilieren](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3-Modellfamilie | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive-Dokumentation | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Nächste Schritte

Weiter mit [Teil 11: Tool-Aufrufe mit lokalen Modellen](part11-tool-calling.md) um zu erfahren, wie du deine lokalen Modelle externe Funktionen aufrufen lässt.

[← Teil 9: Sprachtranskription mit Whisper](part9-whisper-voice-transcription.md) | [Teil 11: Tool-Aufrufe →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->