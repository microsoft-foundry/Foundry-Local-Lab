# Beispiel-Audiodateien für Teil 9: Whisper-Sprachtranskription

Diese WAV-Dateien verwenden `pyttsx3` Text-to-Speech und sind thematisch auf **Zava-DIY-Produkte** aus der Creative-Writer-Demo abgestimmt. Die eingecheckten Dateien wurden unter Windows mit SAPI5 generiert.

## Beispiele generieren

Installieren Sie `pyttsx3` in Ihrer Python-Umgebung und führen Sie anschließend den Generator im Stammverzeichnis des Repositorys aus:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Der Generator überspringt vorhandene, nicht leere Dateien. Um ein Beispiel neu zu generieren, verschieben oder löschen Sie zuerst die WAV-Datei, die Sie ersetzen möchten. Neue WAV-Dateien werden von Git ignoriert; die sechs bereits vorhandenen, getrackten Beispiele bleiben weiterhin getrackt.

## Beispieldateien

| Datei | Szenario | Dauer der eingecheckten Datei |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Kunde erkundigt sich nach dem **Zava ProGrip Cordless Drill** – Drehmoment, Akkulaufzeit, Transportkoffer | 23,4 Sek. |
| `zava-product-review.wav` | Kunde bewertet die **Zava UltraSmooth Interior Paint** – Deckkraft, Trocknungszeit, niedriger VOC-Gehalt | 34,9 Sek. |
| `zava-support-call.wav` | Supportanruf zum **Zava TitanLock Tool Chest** – Ersatzschlüssel, zusätzliche Schubladeneinlagen | 30,6 Sek. |
| `zava-project-planning.wav` | Heimwerker plant eine Terrasse im Garten mit **Zava EcoBoard Composite Decking** und BrightBeam-Leuchten | 38,3 Sek. |
| `zava-workshop-setup.wav` | Rundgang durch eine vollständig ausgestattete Werkstatt mit **allen fünf Zava-Produkten** | 48,9 Sek. |
| `zava-full-project-walkthrough.wav` | Ausführlicher Rundgang durch eine Garagenrenovierung mit **allen Zava-Produkten** (für Tests mit langen Audiodateien siehe [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 Sek. |

## Hinweise

- Das Skript bevorzugt eine installierte US-englische Stimme oder die Stimme David. Ist keine von beiden verfügbar, verwendet es die erste installierte Stimme oder die Standardstimme der Engine. Die Sprechgeschwindigkeit wird auf 160 Wörter pro Minute eingestellt. Dauer und Stimme der generierten Audiodateien hängen von der Plattform und den installierten Stimmen ab.
- Alle Szenarien beziehen sich auf Produkte von [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->