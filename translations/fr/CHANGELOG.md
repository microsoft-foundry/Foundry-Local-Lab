# Journal des modifications — Foundry Local Workshop

Toutes les modifications notables apportées à cet atelier sont documentées ci-dessous.

---

## À venir — actualisation du SDK et de l’atelier

### Modifié
- Migration des exemples Python, JavaScript et C# et des backends Zava vers les API actuelles du SDK Foundry Local, notamment le connecteur Python Agent Framework et les sessions audio natives.
- Mise à jour des prérequis de l’atelier : Python 3.11–3.14, Node.js 22+ et .NET 10 ; harmonisation des exigences du moteur de package JavaScript.
- Actualisation des guides de travaux pratiques en anglais et du fichier README pour les commandes CLI actuelles, la découverte des fonctionnalités des modèles, le cycle de vie du SDK et l’inscription de modèles personnalisés.
- Précision des problèmes connus historiques qui nécessitent toujours une validation avec les versions actuelles du SDK et le matériel disponible.
- Ajout d’un rapport de validation et rétablissement des exercices guidés sur le SDK et les agents.
- Rendre le script de validation NPU indépendant d’un dépôt ou d’une description matérielle spécifique.
- Sélection d’Agent Framework 1.28.0 pour le projet C# principal et mention de la version dans le TP sur un seul agent.
- Mise à jour du SDK JavaScript vers la version 2.5.0 et utilisation de sessions natives pour la conversation et la transcription.

### Corrigé
- Gestion cohérente des réponses inattendues du juge dans tous les exemples d’évaluation, sans inventer de scores par défaut.
- Remplacement d’un lien vers des recettes Olive indisponible par le lien vers la documentation Olive accessible.
- Correction du chemin vers l’interface utilisateur Zava partagée dans le serveur Web JavaScript.
- Mise à jour du lien vers les informations sur la plateforme après la modification de l’ancre en amont.
- Ignorer les nouveaux fichiers WAV d’exemple générés ainsi que les variantes locales des fichiers d’environnement.
- Signaler comme erreurs les fichiers audio générés manquants ou vides et comptabiliser séparément les fichiers existants.
- Résolution des problèmes de lint des exemples Python et du projet final.
- Conserver le bon encadrement NDJSON des événements de révision et d’évaluation finale du projet Python.
- Rejeter les décisions invalides de l’éditeur du projet final au lieu de les traiter comme une acceptation.
- Conserver l’audio PCM des fichiers WAV contenant des blocs RIFF étendus ou supplémentaires dans les exemples JavaScript et C# de transcription.
- Correction du numéro de partie, des durées et des instructions de génération dans le guide audio d’exemple.

---

## 2026-03-11 — Parties 12 et 13, interface Web, réécriture de Whisper, correction de WinML/avec QNN et validation

### Ajouté
- **Partie 12 : création d’une interface Web pour Zava Creative Writer** — nouveau guide de TP (`labs/part12-zava-ui.md`) avec des exercices sur NDJSON en continu, l’interface du navigateur `ReadableStream`, les badges d’état de l’agent en direct et la diffusion en temps réel du texte de l’article
- **Partie 13 : atelier terminé** — nouveau TP récapitulatif (`labs/part13-workshop-complete.md`) avec un récapitulatif des 12 parties, des pistes pour aller plus loin et des liens vers des ressources
- **Interface frontale Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — interface partagée en HTML/CSS/et JS vanilla, utilisée par les trois backends
- **Serveur HTTP JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — nouveau serveur HTTP de style Express qui enveloppe l’orchestrateur pour un accès depuis un navigateur
- **Backend ASP.NET Core en C# #:** `zava-creative-writer-local/src/csharp-web/Program.cs` et `ZavaCreativeWriterWeb.csproj` — nouveau projet d’API minimale qui sert l’interface et diffuse NDJSON en continu
- **Générateur d’échantillons audio:** `samples/audio/generate_samples.py` — script TTS hors ligne utilisant `pyttsx3` pour générer des fichiers WAV sur le thème de Zava pour la partie 9
- **Échantillon audio:** `samples/audio/zava-full-project-walkthrough.wav` — nouvel échantillon audio plus long pour tester la transcription
- **Script de validation:** `validate-npu-workaround.ps1` — script PowerShell automatisé pour valider la solution de contournement NPU/QNN pour tous les exemples C# #
- **Diagrammes Mermaid au format SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Prise en charge multiplateforme de WinML:** Les 3 fichiers C# `.csproj` # (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) utilisent désormais un TFM conditionnel et des références de package mutuellement exclusives pour la prise en charge multiplateforme. Sous Windows : `net9.0-windows10.0.26100` TFM `Microsoft.AI.Foundry.Local.WinML` (et le plugin QNN EP de la suite). Hors Windows : `net9.0` TFM `Microsoft.AI.Foundry.Local` (et SDK de base). Le `win-arm64` RID codé en dur dans les projets Zava a été remplacé par la détection automatique. Une solution de contournement pour une dépendance transitive exclut les ressources natives de `Microsoft.ML.OnnxRuntime.Gpu.Linux` qui comporte une référence win-arm64 défectueuse. La solution de contournement NPU try/catch précédente a été supprimée des 7 fichiers C# .

### Modifié
- **Partie 9 (Whisper):** Réécriture majeure — JavaScript utilise désormais la fonctionnalité intégrée du SDK `AudioClient` (`model.createAudioClient()`) au lieu de l’inférence manuelle avec ONNX Runtime ; actualisation des descriptions d’architecture, des tableaux comparatifs et des diagrammes de pipeline pour refléter l’approche JS/et C# `AudioClient` par rapport à l’approche Python avec ONNX Runtime
- **Partie 11:** Mise à jour des liens de navigation (pointe désormais vers la partie 12); ajout de diagrammes SVG rendus pour le flux d’appels d’outils et la séquence
- **Partie 10:** Mise à jour de la navigation pour passer par la partie 12 au lieu de terminer l’atelier
- **Whisper Python (`foundry-local-whisper.py`):** Enrichi avec des échantillons audio supplémentaires et une meilleure gestion des erreurs
- **Whisper JavaScript (`foundry-local-whisper.mjs`):** Réécrit pour utiliser `model.createAudioClient()` avec `audioClient.transcribe()` au lieu de sessions manuelles ONNX Runtime
- **FastAPI Python (`zava-creative-writer-local/src/api/main.py`):** Mis à jour pour servir des fichiers d’interface statiques en plus de l’API
- **Console Zava en C# # (`zava-creative-writer-local/src/csharp/Program.cs`):** Suppression de la solution de contournement NPU (désormais gérée par le package WinML)
- **README.md:** Ajout d’une section sur la partie 12 avec des tableaux d’exemples de code et les ajouts aux backends ; ajout d’une section sur la partie 13 ; mise à jour des objectifs d’apprentissage et de la structure du projet
- **KNOWN-ISSUES.md:** Suppression du problème résolu #7 (du SDK C# — variante de modèle NPU, désormais gérée par le package WinML). Renumérotation des problèmes restants de #1–#6. Mise à jour des informations d’environnement avec .NET SDK 10.0.104
- **AGENTS.md:** Mise à jour de l’arborescence de la structure du projet avec les nouvelles `zava-creative-writer-local` entrées (`ui/`, `csharp-web/`, `server.mjs`); mise à jour des packages clés C# et des détails sur les TFM conditionnels
- **TP/part2-foundry-local-sdk.md:** Mise à jour de l’ `.csproj` exemple afin de montrer le modèle multiplateforme complet avec TFM conditionnel, références de package mutuellement exclusives et remarque explicative

### Validé
- Les 3 projets C# # (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) se compilent correctement sous Windows ARM64
- Exemple de conversation (`dotnet run chat`): le modèle se charge en tant que `phi-3.5-mini-instruct-qnn-npu:1` via WinML/QNN — la variante NPU se charge directement sans basculer sur le processeur
- Exemple d’agent (`dotnet run agent`): s’exécute de bout en bout avec une conversation à plusieurs tours, code de sortie 0
- Foundry Local CLI v0.8.117 et SDK v0.9.0 sur .NET SDK 9.0.312

---

## 2026-03-11 — Corrections de code, nettoyage des modèles, diagrammes Mermaid et validation

### Corrigé
- **Les 21 exemples de code (7 Python, 7 JavaScript, 7 C#):** Ajout d’un `model.unload()` / `unload_model()` / `model.UnloadAsync()` nettoyage à la fermeture pour résoudre les avertissements de fuite de mémoire OGA (Problème connu #4)
- **csharp/WhisperTranscription.cs:** Remplacement du `AppContext.BaseDirectory` chemin relatif fragile par `FindSamplesDirectory()` un parcours des répertoires parents pour localiser `samples/audio` de façon fiable (Problème connu #7)
- **csharp/csharp.csproj:** Remplacement de `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` codé en dur par une solution de repli avec détection automatique utilisant `$(NETCoreSdkRuntimeIdentifier)` afin que `dotnet run` fonctionne sur toute plateforme sans l’indicateur `-r` # ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Modifié
- **Partie 8:** Conversion de la boucle d’itération pilotée par l’évaluation, d’un diagramme en ASCII en image SVG rendue
- **Partie 10:** Conversion du diagramme du pipeline de compilation, de flèches ASCII en image SVG rendue
- **Partie 11:** Conversion des diagrammes de flux et de séquence des appels d’outils en images SVG rendues
- **Partie 10:** Déplacement de la section « Atelier terminé!» vers la partie 11 (le TP final); remplacement par un lien « Étapes suivantes »
- **KNOWN-ISSUES.md:** Nouvelle validation complète de tous les problèmes par rapport à la CLI v0.8.117. Suppression des problèmes résolus : fuite de mémoire OGA (nettoyage ajouté), chemin Whisper (FindSamplesDirectory), inférence prolongée avec HTTP 500 (non reproductible, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice limitations (fonctionne désormais avec `"required"` et le ciblage de fonctions spécifiques sur qwen2.5-0.5b). Mise à jour du problème Whisper JS — tous les fichiers renvoient désormais une sortie/binaire vide (régression depuis la version v0.9.x, gravité portée à Majeure). Mise à jour du #RID C# avec une solution de contournement par détection automatique et un [#497](https://github.com/microsoft/Foundry-Local/issues/497) lien. Il reste 7 problèmes ouverts.
- **javascript/foundry-local-whisper.mjs:** Correction du nom de la variable de nettoyage (`whisperModel` → `model`)

### Validé
- Python : `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — exécution réussie avec nettoyage
- JavaScript : `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — exécution réussie avec nettoyage
- C#: `dotnet build` se compile avec 0 avertissement et 0 erreur (cible net9.0)
- Les 7 fichiers Python passent la `py_compile` vérification syntaxique
- Les 7 fichiers JavaScript passent la `node --check` validation syntaxique

---

## 2026-03-10 — Partie 11 : appels d’outils, extension de l’API du SDK et couverture des modèles

### Ajouté
- **Partie 11 : appels d’outils avec des modèles locaux** — nouveau guide de TP (`labs/part11-tool-calling.md`) avec 8 exercices couvrant les schémas d’outils, les flux à plusieurs tours, les appels multiples d’outils, les outils personnalisés, les appels d’outils ChatClient et `tool_choice`
- **Exemple Python:** `python/foundry-local-tool-calling.py` — appels d’outils avec des `get_weather`/`get_population` outils via le SDK OpenAI
- **Exemple JavaScript:** `javascript/foundry-local-tool-calling.mjs` — appels d’outils avec le `ChatClient` (`model.createChatClient()`)
- **C# exemple:** `csharp/ToolCalling.cs` — appels d’outils avec `ChatTool.CreateFunctionTool()` et le SDK OpenAI C# #
- **Partie 2, exercice 7:** natif `ChatClient` — `model.createChatClient()` (JS) et `model.GetChatClientAsync()` (C#) comme solutions de remplacement au SDK OpenAI
- **Partie 2, exercice 8:** Variantes de modèles et sélection du matériel — `selectVariant()`, `variants`, tableau des variantes NPU (7 modèles)
- **Partie 2, exercice 9:** Mise à niveau des modèles et actualisation du catalogue — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Partie 2, exercice 10:** Modèles de raisonnement — `phi-4-mini-reasoning` avec des exemples d’analyse des balises `<think>` #
- **Partie 3, exercice 4:** `createChatClient` comme solution de remplacement au SDK OpenAI, avec documentation sur le modèle de rappel de diffusion en continu
- **AGENTS.md:** Ajout de conventions de programmation pour les appels d’outils, ChatClient et les modèles de raisonnement

### Modifié
- **Partie 1:** Catalogue de modèles enrichi — ajout de phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Partie 2:** Tableaux de référence de l’API enrichis — ajout de `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Partie 2:** Renumérotation des exercices 7 à 9 → 10 à 13 pour intégrer les nouveaux exercices
- **Partie 3:** Mise à jour du tableau des principaux points à retenir pour inclure ChatClient natif
- **README.md:** Ajout d’une section sur la partie 11 avec un tableau d’exemples de code ; ajout d’un objectif d’apprentissage #11 ; mise à jour de l’arborescence de la structure du projet
- **csharp/Program.cs:** Ajout d’un cas `toolcall` au routeur CLI et mise à jour du texte d’aide

---

## 2026-03-09 — Mise à jour vers le SDK v0.9.0, anglais britannique et passe de validation

### Modifié
- **Tous les exemples de code (Python, JavaScript, C#):** Mise à jour vers l’API Foundry Local SDK v0.9.0 — correction de `await catalog.getModel()` (qui était manquant `await`), mise à jour de `FoundryLocalManager` des modèles d’initialisation, correction de la découverte du point de terminaison
- **Tous les guides de TP (Parties 1 à 10):** Convertis en anglais britannique (couleur, catalogue, optimisé, etc.)
- **Tous les guides de laboratoire:** Exemples de code du SDK mis à jour pour correspondre à l’API v0.9.0
- **Tous les guides de laboratoire:** Tableaux de référence de l’API et blocs de code des exercices mis à jour
- **Correctif critique JavaScript:** Ajout de l’élément manquant `await` sur `catalog.getModel()` — renvoyait un `Promise` pas un `Model` objet, entraînant des échecs silencieux en aval

### Validé
- Tous les exemples Python s’exécutent correctement avec le service Foundry Local
- Tous les exemples JavaScript s’exécutent correctement (Node.js 18 ou version ultérieure)
- C# Le projet se compile et s’exécute sur .NET 9.0 (Compatibilité ascendante avec l’assembly du SDK net8.0)
- 29 fichiers modifiés et validés dans l’ensemble de l’atelier

---

## Index des fichiers

| Fichier | Dernière mise à jour | Description |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Catalogue des modèles enrichi |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nouveaux exercices 7 à 10, tableaux de l’API enrichis |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Nouvel exercice 4 (ChatClient), points à retenir mis à jour |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + anglais britannique |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + anglais britannique |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + anglais britannique |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + anglais britannique |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diagramme Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + anglais britannique |
| `labs/part10-custom-models.md` | 2026-03-11 | Diagramme Mermaid, déplacement de « Atelier terminé » à la partie 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Nouveau laboratoire, diagrammes Mermaid, section « Atelier terminé » |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Nouveau : exemple d’appel d’outil |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Nouveau : exemple d’appel d’outil |
| `csharp/ToolCalling.cs` | 2026-03-10 | Nouveau : exemple d’appel d’outil |
| `csharp/Program.cs` | 2026-03-10 | Ajout de la commande `toolcall` CLI |
| `README.md` | 2026-03-10 | Partie 11, structure du projet |
| `AGENTS.md` | 2026-03-10 | Appel d’outil + conventions ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Problème résolu supprimé #7, il reste 6 problèmes ouverts |
| `csharp/csharp.csproj` | 2026-03-11 | TFM multiplateforme, WinML/références conditionnelles du SDK de base |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM multiplateforme, détection automatique du RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM multiplateforme, détection automatique du RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Suppression de la solution de contournement try/catch pour NPU |
| `csharp/SingleAgent.cs` | 2026-03-11 | Suppression de la solution de contournement try/catch pour NPU |
| `csharp/MultiAgent.cs` | 2026-03-11 | Suppression de la solution de contournement try/catch pour NPU |
| `csharp/RagPipeline.cs` | 2026-03-11 | Suppression de la solution de contournement try/catch pour NPU |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Suppression de la solution de contournement try/catch pour NPU |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Exemple de fichier .csproj multiplateforme |
| `AGENTS.md` | 2026-03-11 | Mise à jour de C# des packages et des détails du TFM |
| `CHANGELOG.md` | 2026-03-11 | Ce fichier |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->