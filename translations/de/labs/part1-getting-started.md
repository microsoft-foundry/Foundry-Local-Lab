# Teil 1: Erste Schritte mit Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Was ist Foundry Local?

[Mit Foundry Local](https://foundrylocal.ai) können Sie KI-Modelle ausführen **direkt auf Ihrem Computer**, ohne Azure-Abonnement. Für den erstmaligen Download von Modellen und Ausführungsanbietern ist eine Internetverbindung erforderlich; nach der Einrichtung läuft die Inferenz lokal. Foundry Local:

- **Lädt Modelle herunter und führt sie lokal aus** mit automatischer Hardwareoptimierung (GPU, CPU oder NPU)
- **Bietet eine OpenAI-kompatible API** sodass Sie vertraute SDKs und Tools verwenden können
- **Erfordert kein Azure-Abonnement** und keine Registrierung – einfach installieren und mit der Entwicklung beginnen

Stellen Sie es sich wie Ihre eigene private KI vor, die vollständig auf Ihrem Computer läuft.

## Lernziele

Am Ende dieses Labs können Sie:

- die Foundry Local CLI auf Ihrem Betriebssystem installieren
- verstehen, was Modell-Aliase sind und wie sie funktionieren
- Ihr erstes lokales KI-Modell herunterladen und ausführen
- über die Befehlszeile eine Chatnachricht an ein lokales Modell senden
- den Unterschied zwischen lokalen und in der Cloud gehosteten KI-Modellen verstehen

---

## Voraussetzungen

### Systemanforderungen

| Anforderung | Minimum | Empfohlen |
|-------------|---------|-------------|
| **RAM** | Variiert je nach Modell | Mindestens 8 GB für die Workshop-Beispiele |
| **Speicherplatz** | Variiert je nach Modell und Ausführungsanbieter | 10 GB freier Speicherplatz für Workshop-Downloads |
| **CPU / GPU / NPU** | Ein unterstütztes Gerät und ein unterstützter Ausführungsanbieter | Informationen zu den [Hardwareanforderungen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) für Ihr Gerät |
| **Betriebssystem** | Windows, macOS auf Apple-Silicon-Geräten oder unterstütztes Linux | Siehe die [Plattforminformationen](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Hinweis:** Ein Alias wählt eine für Ihre Hardware verfügbare Variante aus. Welche CPU-, GPU- und NPU-Anbieter verfügbar sind, hängt von Ihrem Gerät, Ihren Treibern und dem Modell ab.

### Foundry Local CLI installieren

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Informationen zu verfügbaren Linux-Paketen und Plattformanforderungen finden Sie in den [Foundry Local-Releases](https://github.com/microsoft/Foundry-Local/releases) .

Überprüfen Sie die Installation:
```bash
foundry --version
```

---

## Lab-Übungen

### Übung 1: Verfügbare Modelle erkunden

Foundry Local enthält einen Katalog voroptimierter Open-Source-Modelle. Listen Sie sie auf:

```bash
foundry model list
```

Der Katalog umfasst Chatmodelle wie `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` und `qwen3-0.6b`, sowie Sprachmodelle wie `whisper-base` und `whisper-large-v3-turbo`. Verfügbarkeit, Downloadgröße und unterstützte Funktionen variieren je nach Modellvariante. Verwenden Sie `foundry model info <alias>` und `foundry model list --variants` , um den aktuellen Katalog zu überprüfen.

> **Was ist ein Modell-Alias?** Ein Alias wie `phi-3.5-mini` ist ein kurzer Modellname. Foundry Local wählt eine für Ihre Hardware verfügbare Variante aus. Geben Sie eine Varianten-ID an, wenn Sie ein bestimmtes Gerät benötigen.

### Übung 2: Ihr erstes Modell ausführen

Laden Sie ein Modell herunter und beginnen Sie interaktiv damit zu chatten:

```bash
foundry run phi-3.5-mini
```

Wenn Sie diesen Befehl zum ersten Mal ausführen, wird Foundry Local Folgendes tun:
1. Ihre Hardware erkennen
2. die optimale Modellvariante herunterladen (Dies kann einige Minuten dauern.)
3. Das Modell in den Speicher laden
4. eine interaktive Chatsitzung starten

Stellen Sie ihm einige Fragen:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Geben Sie `exit` ein oder drücken Sie `Ctrl+C` , um den Vorgang zu beenden.

### Übung 3: Ein Modell vorab herunterladen

Wenn Sie ein Modell herunterladen möchten, ohne einen Chat zu starten:

```bash
foundry model download phi-3.5-mini
```

Überprüfen Sie, welche Modelle bereits auf Ihrem Computer heruntergeladen wurden:

```bash
foundry cache list
```

### Übung 4: Die Architektur verstehen

Das SDK kann Inferenz in Ihrer Anwendung ausführen oder einen optionalen **lokalen HTTP-Dienst** mit einer OpenAI-kompatiblen REST-API bereitstellen. Für die dienstbasierten Beispiele in diesem Workshop:

1. Starten Sie den lokalen Dienst, wenn Ihr Client HTTP-Zugriff benötigt.
2. Ermitteln Sie seinen Endpunkt, anstatt einen Port vorauszusetzen. Verwenden Sie `foundry server status` für den CLI-Dienst oder die Endpunktinformationen des SDK für einen vom SDK verwalteten Dienst.
3. Verwenden Sie eine kompatible Clientbibliothek, um Anfragen an diesen Endpunkt zu senden.

![Foundry-Local-Architektur](../../../translated_images/de/part1-architecture.f6887b84d23f9e1d.webp)

> **Wichtig:** Ein lokaler Dienst kann einen dynamischen oder einen konfigurierten Port verwenden. Überprüfen Sie den aktuellen Endpunkt, bevor Sie Anfragen senden; gehen Sie nicht davon aus, dass ein Beispielport auf Ihrem Computer verwendet wird.

---

## Wichtige Erkenntnisse

| Konzept | Das haben Sie gelernt |
|---------|------------------|
| KI auf dem Gerät | Die Inferenz läuft auf Ihrem Gerät; für den erstmaligen Download von Modellen und Anbietern ist eine Internetverbindung erforderlich |
| Modell-Aliase | Aliase wie `phi-3.5-mini` wählen automatisch die für Ihre Hardware am besten geeignete Variante aus |
| Dienstports | Überprüfen Sie den Dienstendpunkt, statt einen Port vorauszusetzen |
| CLI und SDK | Verwenden Sie die CLI (`foundry run`) oder das SDK; der HTTP-Dienst des SDK ist optional |

---

## Nächste Schritte

Fahren Sie fort mit [Teil 2: Ein umfassender Einblick in das Foundry Local SDK](part2-foundry-local-sdk.md) um die SDK-API zur programmgesteuerten Verwaltung von Modellen, Diensten und Caching kennenzulernen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->