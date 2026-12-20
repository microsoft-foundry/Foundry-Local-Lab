# Instructions pour les agents de programmation

Ce fichier fournit un contexte aux agents de programmation IA (GitHub Copilot, Copilot Workspace, Codex, etc.) travaillant dans ce dépôt.

## Présentation du projet

Il s’agit d’un **atelier pratique** pour créer des applications d’IA avec [Foundry Local](https://foundrylocal.ai) — un environnement d’exécution léger qui télécharge, gère et sert des modèles de langage entièrement sur l’appareil via une API compatible avec OpenAI. L’atelier comprend des guides de laboratoire étape par étape et des exemples de code exécutables en Python, JavaScript et C#.

## Structure du dépôt

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Détails des langages et frameworks

### Python
- **Emplacement:** `python/`, `zava-creative-writer-local/src/api/`
- **Dépendances:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Packages clés:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Plage de versions prise en charge par l’atelier:** Python 3.11–3.14 (Exigence du connecteur Agent Framework)
- **Exécuter:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Emplacement:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Dépendances:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Packages clés:** `foundry-local-sdk`, `openai`
- **SDK Foundry Local:** Les deux manifestes JavaScript fixent `foundry-local-sdk` 2.5.0.
- **Système de modules:** Modules ES (`.mjs` fichiers, `"type": "module"`)
- **Version minimale:** Node.js 22+
- **Exécuter:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Emplacement:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Fichiers du projet:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Packages clés:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Cible:** .NET 10.0 (TFM conditionnel : `net10.0-windows10.0.26100` sous Windows, `net10.0` ailleurs)
- **Exécuter:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Conventions de programmation

### Généralités
- Tous les exemples de code sont des **exemples autonomes dans un seul fichier** — sans bibliothèques utilitaires ni abstractions partagées.
- Chaque exemple s’exécute indépendamment après l’installation de ses propres dépendances.
- Les clés API sont clairement des valeurs fictives, telles que `"foundry-local"` ou `"not-required"`.
- Découvrez l’URL dynamique du service local à l’exécution (`manager.urls[0]` en Python et JavaScript)puis ajoutez `/v1` pour le client OpenAI.
- Le SDK Foundry Local gère le démarrage du service et la découverte du point de terminaison ; privilégiez les modèles du SDK plutôt que les ports codés en dur.

### Python
- Utilisez `openai` du SDK avec `OpenAI(base_url=..., api_key="not-required")`.
- Initialisez `FoundryLocalManager` avec `Configuration` depuis `foundry_local_sdk`puis utilisez `FoundryLocalManager.instance` pour le cycle de vie géré par le SDK.
- Pour le streaming, parcourez l’objet `stream` avec `for chunk in stream:`.
- Aucune annotation de type dans les fichiers d’exemple (pour que les exemples restent concis pour les participants à l’atelier).

### JavaScript
- Syntaxe des modules ES : `import ... from "..."`.
- Créez le gestionnaire avec `FoundryLocalManager.create({ appName })`puis récupérez et chargez un modèle via `manager.catalog`.
- Pour le chat natif, utilisez `ChatSession`, `Request` et `Item`; consommez `processStreamingRequest()` avec `for await` et libérez la session et le gestionnaire.
- L’exemple Whisper utilise `AudioSession` et `Item.audioFromUri()`; examinez le `speechResult` texte renvoyé.
- Pour les exemples HTTP compatibles avec OpenAI, démarrez le service Web et utilisez `OpenAI` depuis `"openai"` avec l’URL découverte.
- Le niveau supérieur `await` est utilisé partout.

### C#
- Valeurs nullables activées, imports implicites, .NET 10.
- Utilisez `FoundryLocalManager.CreateAsync()` et `manager.StartWebServiceAsync()` pour le cycle de vie géré par le SDK.
- Pour le streaming, utilisez `CompleteChatStreaming()` avec `foreach (var update in completionUpdates)`.
- Le programme principal `csharp/Program.cs` est un routeur CLI qui distribue les appels aux méthodes statiques `RunAsync()` .

### Appel d’outils
- La prise en charge de l’appel d’outils varie selon le modèle et sa variante ; consultez les métadonnées actuelles du catalogue.
- Les schémas d’outils suivent le format JSON d’appel de fonctions d’OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- La conversation suit un modèle à plusieurs tours : utilisateur → assistant (tool_calls) → outil (résultats) → assistant (réponse finale).
- Le `tool_call_id` dans les messages de résultat d’outil doit correspondre au `id` de l’appel d’outil du modèle.
- Les exemples utilisent des clients compatibles avec OpenAI ; C# définit les outils avec `ChatTool.CreateFunctionTool()`.

### Clients du SDK natif
- Le SDK JavaScript 2.5.0 prend en charge nativement `ChatSession` et `AudioSession`Son ancien accès direct à `ChatClient` et à `AudioClient` sont obsolètes ; `completeStreamingChat()` renvoie un itérable asynchrone.
- L’exemple JavaScript d’appel d’outils conserve HTTP compatible avec OpenAI, car l’accès direct à `ChatClient` échoue à la validation des messages lorsque les appels d’outils de l’assistant ont un contenu nul.
- Les API natives varient selon la version du SDK ; utilisez les exemples de la [référence actuelle du SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) pour le package installé.

### Modèles de raisonnement
- Les marqueurs de raisonnement dépendent du modèle. Consultez la documentation du modèle sélectionné avant de les analyser.

## Guides de laboratoire

Les fichiers de laboratoire se trouvent dans `labs/` au format Markdown. Ils suivent une structure cohérente :
- Image de bannière avec logo
- Titre et encadré présentant l’objectif
- Présentation, objectifs pédagogiques, prérequis
- Sections explicatives sur les concepts, avec des diagrammes
- Exercices numérotés avec blocs de code et résultats attendus
- Tableau récapitulatif, points clés à retenir, lectures complémentaires
- Lien de navigation vers la partie suivante

Lors de la modification du contenu des laboratoires :
- Conservez le style de mise en forme Markdown et la hiérarchie des sections existants.
- Les blocs de code doivent préciser le langage (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Fournissez des variantes bash et PowerShell pour les commandes shell lorsque le système d’exploitation importe.
- Utilisez `> **Note:**`, `> **Tip:**`, ainsi que `> **Troubleshooting:**` les styles d’encadré.
- Les tableaux utilisent le `| Header | Header |` format avec barres verticales.

## Commandes de compilation et de test

| Action | Commande |
|--------|---------|
| **Exemples Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Exemples JS** | `cd javascript && npm install && node <script>.mjs` |
| **Exemples C# Exemples** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (Web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (Web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Générer des diagrammes** | `npx mmdc -i <input>.mmd -o <output>.svg` (nécessite les privilèges root `npm install`) |

## Dépendances externes

- **CLI Foundry Local** est utilisé pour les exercices sur l’interface en ligne de commande (`winget install Microsoft.FoundryLocal` ou `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Le service facultatif **Web Foundry Local** expose une API REST compatible avec OpenAI sur un port dynamique.
- Aucun service cloud, aucune clé API ni aucun abonnement Azure ne sont nécessaires pour exécuter les exemples.
- Partie 10 (modèles personnalisés) nécessite également `onnxruntime-genai` et télécharge les poids du modèle depuis Hugging Face.

## Fichiers à ne pas valider dans le dépôt

Le fichier `.gitignore` doit exclure (et le fait pour la plupart):
- `.venv/` — environnements virtuels Python
- `node_modules/` — dépendances npm
- `models/` — fichiers de sortie ONNX compilés (fichiers binaires volumineux générés par la partie 10)
- `cache_dir/` — cache de téléchargement des modèles Hugging Face
- `.olive-cache/` — répertoire de travail Microsoft Olive
- `samples/audio/*.wav` — échantillons audio générés (régénérés avec `python samples/audio/generate_samples.py`)
- Artefacts de compilation Python standard (`__pycache__/`, `*.egg-info/`, `dist/`, etc.)

## Licence

MIT — voir `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->