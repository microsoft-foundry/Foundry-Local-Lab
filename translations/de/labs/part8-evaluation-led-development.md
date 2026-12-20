![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Teil 8: Evaluierungsorientierte Entwicklung mit Foundry Local

> **Ziel:** Erstellen Sie ein Evaluierungsframework, das Ihre KI-Agenten systematisch testet und bewertet. Verwenden Sie dabei dasselbe lokale Modell sowohl als zu testenden Agenten als auch als Prüfer, damit Sie Prompts vor der Bereitstellung zuverlässig optimieren können.

## Warum evaluierungsorientierte Entwicklung?

Beim Erstellen von KI-Agenten reicht „sieht ungefähr richtig aus“ nicht aus. **Evaluierungsorientierte Entwicklung** behandelt Agentenausgaben wie Code: Sie schreiben zuerst Tests, messen die Qualität und stellen erst dann bereit, wenn die Bewertungen einen Schwellenwert erreichen.

Im Zava Creative Writer (Teil 7)fungiert der **Editor-Agent** bereits als einfacher Evaluator; er entscheidet zwischen ACCEPT und REVISE. In diesem Lab wird dieses Muster zu einem wiederholbaren Evaluierungsframework formalisiert, das Sie auf jeden Agenten und jede Pipeline anwenden können.

| Problem | Lösung |
|---------|----------|
| Promptänderungen verschlechtern unbemerkt die Qualität | **Ein Golden Dataset** erkennt Regressionen |
| Verzerrung durch „Funktioniert bei einem Beispiel“ | **Mehrere Testfälle** decken Grenzfälle auf |
| Subjektive Qualitätsbewertung | **Regelbasierte Bewertung + LLM als Prüfer** liefert Zahlen |
| Keine Möglichkeit, Promptvarianten zu vergleichen | **Direkte Evaluierungsläufe im Vergleich** mit aggregierten Bewertungen |

---

## Kernkonzepte

### 1. Golden Datasets

Ein **Golden Dataset** ist eine kuratierte Sammlung von Testfällen mit bekannten erwarteten Ausgaben. Jeder Testfall umfasst:

- **Eingabe**: Der an den Agenten zu sendende Prompt oder die Frage
- **Erwartete Ausgabe**: Was eine korrekte oder hochwertige Antwort enthalten sollte (Schlüsselwörter, Struktur, Fakten)
- **Kategorie**: Gruppierung für Berichte (z. B. „Faktentreue“, „Tonalität“, „Vollständigkeit“)

### 2. Regelbasierte Prüfungen

Schnelle, deterministische Prüfungen, für die kein LLM erforderlich ist:

| Prüfung | Was geprüft wird |
|-------|--------------|
| **Längengrenzen** | Die Antwort ist nicht zu kurz (nachlässig) oder zu lang (weitschweifig) |
| **Erforderliche Schlüsselwörter** | Die Antwort nennt erwartete Begriffe oder Entitäten |
| **Formatvalidierung** | JSON ist parsebar, Markdown-Überschriften sind vorhanden |
| **Unzulässige Inhalte** | Keine halluzinierten Markennamen, keine Erwähnungen von Mitbewerbern |

### 3. LLM als Prüfer

Verwenden Sie dasselbe **lokale Modell** um seine eigenen Ausgaben zu bewerten (oder Ausgaben einer anderen Promptvariante). Der Prüfer erhält:

- Die ursprüngliche Frage
- Die Antwort des Agenten
- Bewertungskriterien

Und gibt eine strukturierte Bewertung zurück. Das entspricht dem Editor-Muster aus Teil 7, wird hier jedoch systematisch auf eine Testsuite angewendet.

### 4. Durch Evaluierung gesteuerte Iterationsschleife

![Durch Evaluierung gesteuerte Iterationsschleife](../../../images/eval-loop-flowchart.svg)

---

## Voraussetzungen

| Anforderung | Details |
|-------------|---------|
| **Foundry Local SDK** | Die Beispiele verwenden das SDK direkt; die Installation der Foundry Local CLI ist optional. Sie laden `phi-3.5-mini` herunter, wenn es noch nicht zwischengespeichert ist. Sorgen Sie daher beim ersten Durchlauf für Internetzugang und ausreichend Speicherplatz. |
| **Unterstützte Plattform** | Windows 11, Version 24H2 (Build 26100) oder höher; das SDK unterstützt außerdem macOS und Linux auf unterstützten Architekturen. Plattformdetails finden Sie in der [Foundry Local SDK-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) . |
| **Laufzeitumgebung** | Verwenden Sie die Laufzeitumgebung für den gewählten Track: **Python 3.11–3.14**, **Node.js 22 oder höher**, oder das **.NET 10 SDK**. |
| **Abgeschlossen** | [Teil 5: Einzelne Agenten](part5-single-agents.md) und [Teil 6: Multi-Agent-Workflows](part6-multi-agent-workflows.md) |

---

## Lab-Übungen

### Übung 1 – Evaluierungsframework ausführen

Der Workshop enthält ein vollständiges Evaluierungsbeispiel, das einen Foundry Local-Agenten anhand eines Golden Dataset mit Fragen zu Zava-DIY testet.

<details>
<summary><strong>🐍 Python</strong></summary>

**Einrichtung:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Ausführen:**
```bash
python foundry-local-eval.py
```

**Was geschieht:**
1. Verbindet sich mit Foundry Local und lädt das Modell
2. Definiert ein Golden Dataset mit 5 Testfällen (Fragen zu Zava-Produkten)
3. Führt zwei Promptvarianten für jeden Testfall aus
4. Bewertet jede Antwort mit **regelbasierten Prüfungen** (Länge, Schlüsselwörter, Format)
5. Bewertet jede Antwort mit **LLM als Prüfer** (dasselbe Modell bewertet die Qualität auf einer Skala von 1 bis 5)
6. Gibt eine Bewertungstabelle aus, in der die beiden Promptvarianten verglichen werden

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Einrichtung:**
```bash
cd javascript
npm install
```

**Ausführen:**
```bash
node foundry-local-eval.mjs
```

**Dieselbe Evaluierungspipeline:** Golden Dataset, zwei Promptdurchläufe, regelbasierte Bewertung + LLM-Bewertung, Bewertungstabelle.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Einrichtung:**
```bash
cd csharp
dotnet restore
```

**Ausführen:**
```bash
dotnet run eval
```

**Dieselbe Evaluierungspipeline:** Golden Dataset, zwei Promptdurchläufe, regelbasierte Bewertung + LLM-Bewertung, Bewertungstabelle.

</details>

---

### Übung 2 – Golden Dataset verstehen

Untersuchen Sie die im Evaluierungsbeispiel definierten Testfälle. Jeder Testfall enthält:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Zu beantwortende Fragen:**
1. Warum sind die erwarteten Werte **Schlüsselwörter** und keine vollständigen Sätze?
2. Wie viele Testfälle benötigen Sie für eine zuverlässige Evaluierung?
3. Welche Kategorien würden Sie für Ihre eigene Anwendung ergänzen?

---

### Übung 3 – Regelbasierte Bewertung und LLM-Bewertung als Prüfer verstehen

Das Evaluierungsframework verwendet **zwei Bewertungsebenen**:

#### Regelbasierte Prüfungen (schnell, deterministisch)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM als Prüfer (nuanciert, qualitativ)

Dasselbe lokale Modell fungiert mit einem strukturierten Bewertungsraster als Prüfer:

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Zu beantwortende Fragen:**
1. Wann würden Sie regelbasierten Prüfungen eher vertrauen als einem LLM als Prüfer?
2. Kann ein Modell seine eigene Ausgabe zuverlässig beurteilen? Welche Einschränkungen gibt es?
3. Wie unterscheidet sich das vom Editor-Agenten-Muster aus Teil 7?

---

### Übung 4 – Promptvarianten vergleichen

Das Beispiel führt **zwei Promptvarianten** mit denselben Testfällen aus:

| Variante | Stil des System-Prompts |
|---------|-------------------|
| **Ausgangsbasis** | Allgemein: „Du bist ein hilfreicher Assistent“ |
| **Spezialisiert** | Detailliert: „Du bist ein Zava-DIY-Experte, der bestimmte Produkte empfiehlt und Schritt-für-Schritt-Anleitungen bereitstellt“ |

Nach der Ausführung sehen Sie eine Bewertungstabelle wie diese:

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

Diese Zahlen dienen nur zur Veranschaulichung und sind keine erwarteten Ergebnisse. Wenn der Prüfer eine JSON-Zahl von 1 bis 5 statt des angeforderten Objekts zurückgibt, speichern die Beispiele die Bewertung ohne Begründung. Eine nicht als JSON formatierte Antwort mit einer einzelnen gekennzeichneten Bewertung oder einer Bewertung in der ersten Zeile wird ebenfalls gekennzeichnet. Andere ungültige Antworten brechen die Evaluierung ab, statt eine Bewertung zu erfinden. Ein abgeschlossener Durchlauf garantiert nicht, dass ein späterer Durchlauf ebenfalls abgeschlossen wird oder dieselben Bewertungen liefert. Bewertungen sind kein Beweis für Faktentreue. Prüfen Sie daher die Antworten und vergleichen Sie sie mit vertrauenswürdigen Referenzen.

**Übungen:**
1. Führen Sie die Evaluierung aus und notieren Sie die Bewertungen für jede Variante.
2. Gestalten Sie den spezialisierten Prompt noch spezifischer. Verbessert sich die Bewertung?
3. Fügen Sie eine dritte Promptvariante hinzu und vergleichen Sie alle drei.
4. Ändern Sie den Modellalias (z. B. `phi-4-mini` gegenüber `phi-3.5-mini`) und vergleichen Sie die Ergebnisse.

---

### Übung 5 – Evaluierung auf den eigenen Agenten anwenden

Verwenden Sie das Evaluierungsframework als Vorlage für Ihre eigenen Agenten:

1. **Golden Dataset definieren**: Schreiben Sie 5 bis 10 Testfälle mit erwarteten Schlüsselwörtern.
2. **System-Prompt verfassen**: die Agentenanweisungen, die Sie testen möchten.
3. **Evaluierung ausführen**: Ermitteln Sie die Ausgangsbewertungen.
4. **Iterieren**: Passen Sie den Prompt an, führen Sie die Evaluierung erneut aus und vergleichen Sie die Ergebnisse.
5. **Schwellenwert festlegen**: z. B. „Nicht bereitstellen, wenn die Gesamtbewertung unter 0,75 liegt“.

---

### Übung 6 – Verbindung zum Zava-Editor-Muster

Sehen Sie sich noch einmal den Editor-Agenten des Zava Creative Writer an (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Dies ist dasselbe **Konzept** wie das LLM als Prüfer in Teil 8, aber in die Produktionspipeline eingebettet statt in eine Offline-Testsuite. Beide Muster:

- verwenden strukturierte JSON-Ausgaben des Modells.
- wenden im System-Prompt definierte Qualitätskriterien an.
- Treffen eine Pass- oder/Fail-Entscheidung.

**Der Unterschied:** Der Editor wird in der Produktion (bei jeder Anfrage)ausgeführt. Das Evaluierungsframework wird während der Entwicklung ausgeführt (bevor Sie die Bereitstellung vornehmen).

---

## Wichtige Erkenntnisse

| Konzept | Erkenntnis |
|---------|----------|
| **Golden Datasets** | Erstellen Sie frühzeitig eine kuratierte Sammlung von Testfällen; sie dienen als Regressionstests für KI. |
| **Regelbasierte Prüfungen** | Schnell, deterministisch und geeignet, offensichtliche Fehler zu erkennen (Länge, Schlüsselwörter, Format) |
| **LLM als Prüfer** | Nuancierte Qualitätsbewertung mit demselben lokalen Modell |
| **Promptvergleich** | Führen Sie mehrere Varianten mit derselben Testsuite aus, um die beste auszuwählen. |
| **Vorteil der lokalen Ausführung** | Alle Evaluierungsläufe erfolgen lokal: keine API-Kosten, keine Ratenbegrenzungen, keine Daten verlassen Ihren Rechner. |
| **Vor der Bereitstellung evaluieren** | Legen Sie Qualitätsschwellenwerte fest und machen Sie die Freigabe von Evaluierungsbewertungen abhängig. |

---

## Nächste Schritte

- **Ausbauen**: Ergänzen Sie Ihr Golden Dataset um weitere Testfälle und Kategorien.
- **Automatisieren**: Integrieren Sie die Evaluierung in Ihre CI-/CD-Pipeline.
- **Erweiterte Prüfer**: Verwenden Sie beim Testen der Ausgabe eines kleineren Modells ein größeres Modell als Prüfer.
- **Im Laufe der Zeit verfolgen**: Speichern Sie Evaluierungsergebnisse, um Prompt- und Modellversionen miteinander zu vergleichen.

---

## Nächstes Lab

Fahren Sie fort mit [Teil 9: Sprachtranskription mit Whisper](part9-whisper-voice-transcription.md) , um mit dem Foundry Local SDK die Spracherkennung direkt auf dem Gerät zu erkunden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->