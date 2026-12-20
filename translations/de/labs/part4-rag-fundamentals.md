![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Teil 4: Erstellen einer RAG-Anwendung mit Foundry Local

## Überblick

Große Sprachmodelle sind leistungsstark, wissen aber nur, was in ihren Trainingsdaten enthalten war. **Retrieval-Augmented Generation (RAG)** löst dieses Problem, indem es dem Modell zum Abfragezeitpunkt relevanten Kontext bereitstellt – aus Ihren eigenen Dokumenten, Datenbanken oder Wissensdatenbanken.

In diesem Lab erstellen Sie eine vollständige RAG-Pipeline, die **vollständig auf Ihrem Gerät** mit Foundry Local ausgeführt wird. Keine Cloud-Dienste, keine Vektordatenbanken, keine Embeddings-API – nur lokale Suche und ein lokales Modell.

## Lernziele

Am Ende dieses Labs können Sie:

- erklären, was RAG ist und warum es für KI-Anwendungen wichtig ist
- eine lokale Wissensdatenbank aus Textdokumenten erstellen
- eine einfache Suchfunktion implementieren, um relevanten Kontext zu finden
- einen System-Prompt formulieren, der das Modell auf die abgerufenen Fakten stützt
- die vollständige Retrieve-→-Augment-→-Generate-Pipeline auf dem Gerät ausführen
- die Abwägungen zwischen einfacher Stichwortsuche und Vektorsuche nachvollziehen

---

## Voraussetzungen

- Schließen Sie [Teil 3: Verwenden des Foundry Local SDK mit OpenAI](part3-sdk-and-apis.md)
- Foundry Local CLI ist installiert und das `phi-3.5-mini` Modell wurde heruntergeladen

---

## Konzept: Was ist RAG?

Ohne RAG kann ein LLM nur auf Grundlage seiner Trainingsdaten antworten – die möglicherweise veraltet oder unvollständig sind oder Ihre privaten Informationen nicht enthalten:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Mit RAG **rufen Sie zunächst** relevante Dokumente ab und **ergänzen** den Prompt vor dem **Generieren** einer Antwort um diesen Kontext:

![RAG-Pipeline](../../../translated_images/de/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Die entscheidende Erkenntnis: **das Modell muss die Antwort nicht „kennen“; es muss nur die richtigen Dokumente lesen.**

---

## Lab-Übungen

### Übung 1: Die Wissensdatenbank verstehen

Öffnen Sie das RAG-Beispiel für Ihre Sprache und sehen Sie sich die Wissensdatenbank an:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Die Wissensdatenbank ist eine einfache Liste von Dictionaries mit den Feldern `title` und `content` :

```python
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription..."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model..."
        ),
    },
    # ... more entries
]
```

Jeder Eintrag steht für einen „Chunk“ an Wissen – eine konzentrierte Information zu einem Thema.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Die Wissensdatenbank verwendet dieselbe Struktur in Form eines Arrays von Objekten:

```javascript
const KNOWLEDGE_BASE = [
  {
    title: "Foundry Local Overview",
    content:
      "Foundry Local brings the power of Azure AI Foundry to your local " +
      "device without requiring an Azure subscription...",
  },
  {
    title: "Supported Hardware",
    content:
      "Foundry Local automatically selects the best model variant for " +
      "your hardware...",
  },
  // ... more entries
];
```

</details>

<details>
<summary><b>💜 C#: <code>csharp/RagPipeline.cs</code></b></summary>

Die Wissensdatenbank verwendet eine Liste benannter Tupel:

```csharp
private static readonly List<(string Title, string Content)> KnowledgeBase =
[
    ("Foundry Local Overview",
     "Foundry Local brings the power of Azure AI Foundry to your local " +
     "device without requiring an Azure subscription..."),

    ("Supported Hardware",
     "Foundry Local automatically selects the best model variant for " +
     "your hardware..."),

    // ... more entries
];
```

</details>

> **In einer realen Anwendung**, stammt die Wissensdatenbank aus Dateien auf dem Datenträger, einer Datenbank, einem Suchindex oder einer API. In diesem Lab verwenden wir der Einfachheit halber eine Liste im Arbeitsspeicher.

---

### Übung 2: Die Abruffunktion verstehen

Beim Abrufschritt werden die relevantesten Chunks für die Frage eines Benutzers gefunden. Dieses Beispiel verwendet **Stichwortüberschneidungen** – es wird gezählt, wie viele Wörter der Anfrage auch in jedem Chunk vorkommen:

<details>
<summary><b>🐍 Python</b></summary>

```python
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to the query."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]
```

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```javascript
function retrieve(query, topK = 2) {
  const queryWords = new Set(query.toLowerCase().split(/\s+/));
  const scored = KNOWLEDGE_BASE.map((chunk) => {
    const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
    let overlap = 0;
    for (const w of queryWords) {
      if (chunkWords.has(w)) overlap++;
    }
    return { overlap, chunk };
  });
  scored.sort((a, b) => b.overlap - a.overlap);
  return scored.slice(0, topK).map((s) => s.chunk);
}
```

</details>

<details>
<summary><b>💜 C#</b></summary>

```csharp
private static List<(string Title, string Content)> Retrieve(string query, int topK = 2)
{
    var queryWords = new HashSet<string>(
        query.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));

    return KnowledgeBase
        .Select(chunk =>
        {
            var chunkWords = new HashSet<string>(
                chunk.Content.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));
            var overlap = queryWords.Intersect(chunkWords).Count();
            return (Overlap: overlap, Chunk: chunk);
        })
        .OrderByDescending(x => x.Overlap)
        .Take(topK)
        .Select(x => x.Chunk)
        .ToList();
}
```

</details>

**So funktioniert es:**
1. Die Anfrage in einzelne Wörter aufteilen
2. Für jeden Wissens-Chunk zählen, wie viele Wörter der Anfrage darin vorkommen
3. Nach dem Überschneidungswert sortieren (höchster zuerst)
4. Die relevantesten Top-k-Chunks zurückgeben

> **Abwägung:** Stichwortüberschneidungen sind einfach, aber begrenzt; Synonyme oder Bedeutungen werden nicht erkannt. In produktiven RAG-Systemen werden typischerweise **Embedding-Vektoren** und eine **Vektordatenbank** für die semantische Suche verwendet. Stichwortüberschneidungen sind jedoch ein guter Einstieg und erfordern keine zusätzlichen Abhängigkeiten.

---

### Übung 3: Den erweiterten Prompt verstehen

Der abgerufene Kontext wird in den **System-Prompt** eingefügt, bevor er an das Modell gesendet wird:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Wichtige Designentscheidungen:
- **"NUR die bereitgestellten Informationen"** – verhindert, dass das Modell Fakten erfindet, die nicht im Kontext stehen
- **"Wenn der Kontext nicht genügend Informationen enthält, soll dies gesagt werden"** – fördert ehrliche Antworten im Sinne von „Ich weiß es nicht“
- Der Kontext wird in die Systemnachricht eingefügt, damit er alle Antworten beeinflusst

---

### Übung 4: Die RAG-Pipeline ausführen

Führen Sie das vollständige Beispiel aus:

**Python:**
```bash
cd python
python foundry-local-rag.py
```

**JavaScript:**
```bash
cd javascript
node foundry-local-rag.mjs
```

**C#:**
```bash
cd csharp
dotnet run rag
```

Sie sollten drei ausgegebene Elemente sehen:
1. **Die gestellte** Frage
2. **Den abgerufenen Kontext** – die aus der Wissensdatenbank ausgewählten Chunks
3. **Die Antwort** – vom Modell ausschließlich auf Grundlage dieses Kontexts generiert

Beispielausgabe:
```
Question: How do I install Foundry Local and what hardware does it support?

--- Retrieved Context ---
### Installation
On Windows install Foundry Local with: winget install Microsoft.FoundryLocal...

### Supported Hardware
Foundry Local automatically selects the best model variant for your hardware...
-------------------------

Answer: To install Foundry Local, you can use the following methods depending
on your operating system: On Windows, run `winget install Microsoft.FoundryLocal`.
On macOS, use `brew install microsoft/foundrylocal/foundrylocal`...
```

Beachten Sie, wie die Antwort des Modells **im Kontext verankert** ist – sie enthält nur Fakten aus den Dokumenten der Wissensdatenbank.

---

### Übung 5: Experimentieren und erweitern

Probieren Sie diese Änderungen aus, um Ihr Verständnis zu vertiefen:

1. **Ändern Sie die Frage** – fragen Sie nach etwas, das in der Wissensdatenbank enthalten ist, und nach etwas, das NICHT darin enthalten ist:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Sagt das Modell korrekt „Ich weiß es nicht“, wenn die Antwort nicht im Kontext enthalten ist?

2. **Fügen Sie einen neuen Wissens-Chunk hinzu** – hängen Sie einen neuen Eintrag an `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Fragen Sie nun erneut nach dem Preis.

3. **Ändern Sie `top_k`** – rufen Sie mehr oder weniger Chunks ab:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Wie wirkt sich die Menge des Kontexts auf die Antwortqualität aus?

4. **Entfernen Sie die Anweisung zur Verankerung** – ändern Sie den System-Prompt einfach in „Du bist ein hilfreicher Assistent.“ und beobachten Sie, ob das Modell beginnt, Fakten zu erfinden.

---

## Vertiefung: RAG für die Leistung auf dem Gerät optimieren

Die Ausführung von RAG auf dem Gerät bringt Einschränkungen mit sich, die es in der Cloud nicht gibt: begrenzter Arbeitsspeicher, keine dedizierte GPU (CPU/NPU-Ausführung)und ein kleines Kontextfenster des Modells. Die folgenden Designentscheidungen berücksichtigen diese Einschränkungen direkt und beruhen auf Mustern aus produktionsnahen lokalen RAG-Anwendungen mit Foundry Local.

### Chunking-Strategie: Schiebefenster mit fester Größe

Chunking – also das Aufteilen von Dokumenten in Abschnitte – ist eine der folgenreichsten Entscheidungen in jedem RAG-System. Für Szenarien auf dem Gerät ist ein **Schiebefenster mit fester Größe und Überlappung** der empfohlene Ausgangspunkt:

| Parameter | Empfohlener Wert | Warum |
|-----------|------------------|-----|
| **Chunk-Größe** | ~200 Tokens | Hält den abgerufenen Kontext kompakt und lässt im Kontextfenster von Phi-3.5 Mini Platz für den System-Prompt, den Gesprächsverlauf und die generierte Ausgabe |
| **Überlappung** | ~25 Tokens (12.5%) | Verhindert Informationsverlust an Chunk-Grenzen – wichtig bei Abläufen und Schritt-für-Schritt-Anleitungen |
| **Tokenisierung** | Aufteilung anhand von Leerzeichen | Keine Abhängigkeiten, keine Tokenizer-Bibliothek erforderlich. Das gesamte Rechenbudget bleibt dem LLM vorbehalten |

Die Überlappung funktioniert wie ein Schiebefenster: Jeder neue Chunk beginnt 25 Tokens vor dem Ende des vorherigen, sodass Sätze, die Chunk-Grenzen überschreiten, in beiden Chunks vorkommen.

> **Warum nicht andere Strategien??**
> - **Aufteilung nach Sätzen** führt zu unvorhersehbaren Chunk-Größen; manche Sicherheitsverfahren bestehen aus einem einzigen langen Satz, der sich nicht gut aufteilen lässt
> - **Aufteilung nach Abschnitten** (anhand von `##` Überschriften) erzeugt stark unterschiedliche Chunk-Größen – manche sind zu klein, andere zu groß für das Kontextfenster des Modells
> - **Semantisches Chunking** (themenbasierte Erkennung anhand von Embeddings) liefert die beste Abrufqualität, erfordert aber neben Phi-3.5 Mini ein zweites Modell im Arbeitsspeicher – riskant bei Hardware mit 8–16 GB gemeinsam genutztem Speicher

### Nächster Schritt beim Abruf: TF-IDF-Vektoren

Der Ansatz mit Stichwortüberschneidungen in diesem Lab funktioniert, aber wenn Sie bessere Suchergebnisse erzielen möchten, ohne ein Embedding-Modell hinzuzufügen, ist **TF-IDF (Term Frequency-Inverse Document Frequency)** ein hervorragender Mittelweg:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF wandelt jeden Chunk in einen numerischen Vektor um, der darauf basiert, wie wichtig jedes Wort innerhalb dieses Chunks ist *im Verhältnis zu allen Chunks*. Zur Abfragezeit wird die Frage auf dieselbe Weise in einen Vektor umgewandelt und mithilfe der Kosinusähnlichkeit verglichen. Dies lässt sich mit SQLite und reinem JavaScript/Python implementieren – ohne Vektordatenbank und ohne Embedding-API.

> **Leistung:** Die Kosinusähnlichkeit von TF-IDF über Chunks fester Größe ermöglicht typischerweise einen **~Abruf in 1 ms**, im Vergleich zu ~100–500 ms, wenn ein Embedding-Modell jede Anfrage codiert. Alle mehr als 20 Dokumente lassen sich in weniger als einer Sekunde in Chunks aufteilen und indizieren.

### Edge/Kompaktmodus für ressourcenbeschränkte Geräte

Bei der Ausführung auf stark eingeschränkter Hardware (ältere Laptops, Tablets, Feldgeräte)können Sie den Ressourcenverbrauch durch Anpassung von drei Parametern senken:

| Einstellung | Standardmodus | Edge/Kompaktmodus |
|---------|--------------|-------------------|
| **System-Prompt** | ~300 Tokens | ~80 Tokens |
| **Maximale Ausgabetokens** | 1024 | 512 |
| **Abgerufene Chunks (Top-k)** | 5 | 3 |

Weniger abgerufene Chunks bedeuten weniger Kontext, den das Modell verarbeiten muss, wodurch Latenz und Speicherbedarf sinken. Ein kürzerer System-Prompt schafft im Kontextfenster mehr Platz für die eigentliche Antwort. Dieser Kompromiss lohnt sich auf Geräten, bei denen jedes Token im Kontextfenster zählt.

### Ein einzelnes Modell im Arbeitsspeicher

Eines der wichtigsten Prinzipien für RAG auf dem Gerät: **nur ein Modell geladen halten**. Wenn Sie für den Abruf ein Embedding-Modell verwenden *und* für die Generierung ein Sprachmodell, teilen Sie die begrenzten NPU- und/RAM-Ressourcen auf zwei Modelle auf. Leichtgewichtiger Abruf durch (Stichwortüberschneidungen oder TF-IDF) vermeidet dies vollständig:

- Kein Embedding-Modell, das mit dem LLM um Arbeitsspeicher konkurriert
- Schnellerer Kaltstart – es muss nur ein Modell geladen werden
- Vorhersehbarer Speicherbedarf – dem LLM stehen alle verfügbaren Ressourcen zur Verfügung
- Funktioniert auf Geräten mit nur 8 GB RAM

### SQLite als lokaler Vektorspeicher

Für kleine bis mittelgroße Dokumentensammlungen (mit Hunderten bis wenigen Tausend Chunks), **ist SQLite schnell genug** für eine Brute-Force-Suche nach Kosinusähnlichkeit und benötigt keinerlei Infrastruktur:

- Eine einzelne `.db` Datei auf dem Datenträger – kein Serverprozess, keine Konfiguration
- Ist in jeder wichtigen Sprachlaufzeitumgebung enthalten (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Speichert Dokument-Chunks zusammen mit ihren TF-IDF-Vektoren in einer Tabelle
- In diesem Umfang sind Pinecone, Qdrant, Chroma oder FAISS nicht erforderlich

### Leistungsübersicht

Diese Designentscheidungen sorgen gemeinsam für eine reaktionsschnelle RAG-Ausführung auf handelsüblicher Hardware:

| Metrik | Leistung auf dem Gerät |
|--------|----------------------|
| **Abruflatenz** | ~1 ms (TF-IDF) bis ~5 ms (Stichwortüberschneidungen) |
| **Aufnahmegeschwindigkeit** | 20 Dokumente werden in Chunks aufgeteilt und indiziert in < 1 Sekunde |
| **Modelle im Arbeitsspeicher** | 1 (Nur das LLM – kein Embedding-Modell) |
| **Speicherbedarf** | < 1 MB für Chunks und Vektoren in SQLite |
| **Kaltstart** | Ein einzelnes Modell wird geladen, keine Startzeit für eine Embedding-Laufzeitumgebung |
| **Mindestanforderungen an die Hardware** | 8 GB RAM, nur CPU (keine GPU erforderlich) |

> **Wann sollte man aufrüsten?:** Wenn Sie auf Hunderte langer Dokumente, verschiedene Inhaltstypen (Tabellen, Code, Fließtext)oder semantisches Verständnis von Anfragen skalieren müssen, sollten Sie ein Embedding-Modell hinzufügen und auf eine Vektorähnlichkeitssuche umsteigen. Für die meisten Anwendungsfälle auf dem Gerät mit gezielten Dokumentensammlungen liefert TF-IDF + SQLite mit minimalem Ressourcenverbrauch hervorragende Ergebnisse.

---

## Wichtige Konzepte

| Konzept | Beschreibung |
|---------|-------------|
| **Abruf** | Relevante Dokumente anhand der Benutzeranfrage in einer Wissensdatenbank finden |
| **Erweiterung** | Abgerufene Dokumente als Kontext in den Prompt einfügen |
| **Generierung** | Das LLM erzeugt eine Antwort, die auf dem bereitgestellten Kontext beruht |
| **Chunking** | Große Dokumente in kleinere, thematisch fokussierte Abschnitte aufteilen |
| **Verankerung** | Das Modell darauf beschränken, ausschließlich den bereitgestellten Kontext zu verwenden (verringert Halluzinationen) |
| **Top-k** | Anzahl der relevantesten abzurufenden Chunks |

---

## RAG in der Produktion im Vergleich zu diesem Lab

| Aspekt | Dieses Lab | Für die Ausführung auf dem Gerät optimiert | Cloud-Produktion |
|--------|----------|--------------------|-----------------|
| **Wissensdatenbank** | Liste im Arbeitsspeicher | Dateien auf dem Datenträger, SQLite | Datenbank, Suchindex |
| **Abruf** | Stichwortüberschneidungen | TF-IDF + Kosinusähnlichkeit | Vektor-Embeddings + Ähnlichkeitssuche |
| **Embeddings** | Nicht erforderlich | Keine – TF-IDF-Vektoren | Embedding-Modell (lokal oder in der Cloud) |
| **Vektorspeicher** | Nicht erforderlich | SQLite (einzelne `.db` Datei) | FAISS, Chroma, Azure AI Search usw. |
| **Chunking** | Manuell | Schiebefenster mit fester Größe (~200 Tokens, 25 Tokens Überlappung) | Semantisches oder rekursives Chunking |
| **Modelle im Arbeitsspeicher** | 1 (LLM) | 1 (LLM) | 2+ (Embedding + LLM) |
| **Abruflatenz** | ~5 ms | ~1 ms | ~100–500 ms |
| **Skalierung** | 5 Dokumente | Hunderte von Dokumenten | Millionen von Dokumenten |

Die Muster, die Sie hier kennenlernen (abrufen, erweitern, generieren) sind bei jeder Skalierung gleich. Die Abrufmethode wird verbessert, aber die Gesamtarchitektur bleibt identisch. Die mittlere Spalte zeigt, was mit leichtgewichtigen Techniken auf dem Gerät möglich ist – oft der ideale Kompromiss für lokale Anwendungen, bei denen Sie zugunsten von Datenschutz, Offline-Fähigkeit und ohne Verzögerung durch externe Dienste auf die Skalierbarkeit der Cloud verzichten.

---

## Wichtigste Erkenntnisse

| Konzept | Das haben Sie gelernt |
|---------|------------------|
| RAG-Muster | Abrufen + Erweitern + Generieren: Geben Sie dem Modell den richtigen Kontext, und es kann Fragen zu Ihren Daten beantworten |
| Auf dem Gerät | Alles wird lokal ausgeführt, ohne Cloud-APIs oder Abonnements für Vektordatenbanken |
| Anweisungen zur Fundierung | Einschränkungen in der Systemaufforderung sind entscheidend, um Halluzinationen zu verhindern |
| Schlüsselwortübereinstimmung | Ein einfacher, aber effektiver Ausgangspunkt für den Abruf |
| TF-IDF + SQLite | Ein leichtgewichtiger Upgrade-Pfad, der den Abruf ohne Embedding-Modell unter 1 ms hält |
| Ein Modell im Speicher | Vermeiden Sie es, auf Geräten mit begrenzten Ressourcen zusätzlich zum LLM ein Embedding-Modell zu laden |
| Chunk-Größe | Etwa 200 Tokens mit Überlappung bieten ein ausgewogenes Verhältnis zwischen Abrufgenauigkeit und effizienter Nutzung des Kontextfensters |
| Edge/Kompaktmodus | Verwenden Sie weniger Chunks und kürzere Prompts für Geräte mit sehr begrenzten Ressourcen |
| Universelles Muster | Dieselbe RAG-Architektur funktioniert mit jeder Datenquelle: Dokumenten, Datenbanken, APIs oder Wikis |

> **Möchten Sie eine vollständige On-Device-RAG-Anwendung sehen?** Sehen Sie sich [Gas Field Local RAG](https://github.com/leestott/local-rag), einen produktionsreifen Offline-RAG-Agenten an, der mit Foundry Local und Phi-3.5 Mini entwickelt wurde und diese Optimierungsmuster anhand eines realen Dokumentensatzes veranschaulicht.

---

## Nächste Schritte

Weiter mit [Teil 5: KI-Agenten entwickeln](part5-single-agents.md) um zu erfahren, wie Sie mit dem Microsoft Agent Framework intelligente Agenten mit Personas, Anweisungen und mehrstufigen Unterhaltungen erstellen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->