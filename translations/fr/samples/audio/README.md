# Fichiers audio d’exemple pour la partie 9 : transcription vocale avec Whisper

Ces fichiers WAV utilisent `pyttsx3` la synthèse vocale et sont inspirés de **produits de bricolage Zava** du démonstrateur Creative Writer. Les fichiers inclus dans le dépôt ont été générés sous Windows avec SAPI5.

## Générer les échantillons

Installez `pyttsx3` dans votre environnement Python, puis exécutez le générateur depuis la racine du dépôt :

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Le générateur ignore les fichiers existants non vides. Pour régénérer un échantillon, déplacez ou supprimez d’abord le fichier WAV précis que vous souhaitez remplacer. Les nouveaux fichiers WAV sont ignorés par Git ; les six échantillons déjà suivis restent suivis.

## Fichiers d’exemple

| Fichier | Scénario | Durée du fichier inclus dans le dépôt |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Client qui se renseigne sur la **perceuse sans fil Zava ProGrip** - couple, autonomie de la batterie, mallette de transport | 23,4 s |
| `zava-product-review.wav` | Client qui donne son avis sur la **peinture d’intérieur Zava UltraSmooth** - pouvoir couvrant, temps de séchage, faibles émissions de COV | 34,9 s |
| `zava-support-call.wav` | Appel au service d’assistance au sujet du **coffre à outils Zava TitanLock** - clés de rechange, tapis de tiroir supplémentaires | 30,6 s |
| `zava-project-planning.wav` | Bricoleur qui prévoit de construire une terrasse dans son jardin avec le **revêtement de terrasse composite Zava EcoBoard** et les luminaires BrightBeam | 38,3 s |
| `zava-workshop-setup.wav` | Visite guidée d’un atelier complet utilisant les **cinq produits Zava** | 48,9 s |
| `zava-full-project-walkthrough.wav` | Visite guidée détaillée de la rénovation d’un garage utilisant **tous les produits Zava** (pour tester l’audio long, consultez [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 s |

## Remarques

- Le script privilégie une voix installée en anglais américain ou la voix David ; si aucune des deux n’est disponible, il utilise la première voix installée ou celle par défaut du moteur. Il règle le débit de parole à 160 mots par minute. La durée générée et la voix dépendent de la plateforme et des voix installées.
- Tous les scénarios font référence à des produits issus de [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->