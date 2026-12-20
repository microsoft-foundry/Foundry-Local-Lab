<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Atelier Foundry Local - Créer des applications d’IA sur l’appareil

Un atelier pratique pour exécuter des modèles de langage sur votre propre machine et créer des applications intelligentes avec [Foundry Local](https://foundrylocal.ai) et le [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Qu’est-ce que Foundry Local?** Foundry Local est un environnement d’exécution léger qui vous permet de télécharger, de gérer et de servir des modèles de langage entièrement sur votre matériel. Il expose une **API compatible avec OpenAI** afin que tout outil ou SDK prenant en charge OpenAI puisse se connecter, sans compte cloud.

### 🌐 Prise en charge multilingue

#### Pris en charge via GitHub Action (Automatisé et toujours à jour)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabe](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgare](../bg/README.md) | [Birman (Myanmar)](../my/README.md) | [Chinois (Simplifié)](../zh-CN/README.md) | [Chinois (Traditionnel, Hong Kong)](../zh-HK/README.md) | [Chinois (Traditionnel, Macao)](../zh-MO/README.md) | [Chinois (Traditionnel, Taïwan)](../zh-TW/README.md) | [Croate](../hr/README.md) | [Tchèque](../cs/README.md) | [Danois](../da/README.md) | [Néerlandais](../nl/README.md) | [Estonien](../et/README.md) | [Finnois](../fi/README.md) | [Français](./README.md) | [Allemand](../de/README.md) | [Grec](../el/README.md) | [Hébreu](../he/README.md) | [Hindi](../hi/README.md) | [Hongrois](../hu/README.md) | [Indonésien](../id/README.md) | [Italien](../it/README.md) | [Japonais](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Coréen](../ko/README.md) | [Lituanien](../lt/README.md) | [Malais](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Népalais](../ne/README.md) | [Pidgin nigérian](../pcm/README.md) | [Norvégien](../no/README.md) | [Persan (Farsi)](../fa/README.md) | [Polonais](../pl/README.md) | [Portugais (Brésil)](../pt-BR/README.md) | [Portugais (Portugal)](../pt-PT/README.md) | [Pendjabi (Gurmukhi)](../pa/README.md) | [Roumain](../ro/README.md) | [Russe](../ru/README.md) | [Serbe (Cyrillique)](../sr/README.md) | [Slovaque](../sk/README.md) | [Slovène](../sl/README.md) | [Espagnol](../es/README.md) | [Swahili](../sw/README.md) | [Suédois](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamoul](../ta/README.md) | [Télougou](../te/README.md) | [Thaï](../th/README.md) | [Turc](../tr/README.md) | [Ukrainien](../uk/README.md) | [Ourdou](../ur/README.md) | [Vietnamien](../vi/README.md)

> **Vous préférez cloner le dépôt localement?**
>
> Ce dépôt comprend plus de 50 traductions, ce qui augmente considérablement la taille du téléchargement. Pour le cloner sans les traductions, utilisez le clonage partiel :
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Vous disposerez ainsi de tout ce dont vous avez besoin pour suivre le cours, avec un téléchargement beaucoup plus rapide.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Objectifs pédagogiques

À la fin de cet atelier, vous serez en mesure de :

| # | Objectif |
|---|-----------|
| 1 | Installer Foundry Local et gérer les modèles avec la CLI |
| 2 | Maîtriser l’API du SDK Foundry Local pour gérer les modèles par programmation |
| 3 | Se connecter au serveur d’inférence local à l’aide des SDK Python, JavaScript et C# SDK |
| 4 | Créer un pipeline de génération augmentée par récupération (RAG) qui ancre les réponses dans vos propres données |
| 5 | Créer des agents d’IA dotés d’instructions et de personnalités persistantes |
| 6 | Orchestrer des flux de travail multi-agents avec des boucles de rétroaction |
| 7 | Découvrir une application de synthèse de production : Zava Creative Writer |
| 8 | Créer des cadres d’évaluation à l’aide de jeux de données de référence et de l’évaluation par un LLM |
| 9 | Transcrire de l’audio avec Whisper : conversion de la parole en texte sur l’appareil à l’aide du SDK Foundry Local |
| 10 | Compiler et exécuter des modèles personnalisés ou issus de Hugging Face avec ONNX Runtime GenAI et Foundry Local |
| 11 | Permettre aux modèles locaux d’appeler des fonctions externes grâce au modèle d’appel d’outils |
| 12 | Créer une interface utilisateur Web pour Zava Creative Writer avec diffusion en continu en temps réel |

---

## Prérequis

| Exigence | Détails |
|-------------|---------|
| **Matériel** | Les exigences varient selon le modèle et le fournisseur d’exécution ; prévoyez suffisamment de mémoire et d’espace disque pour la variante sélectionnée. |
| **Système d’exploitation** | Windows, macOS sur Apple silicon ou Linux pris en charge. Consultez les [plateformes prises en charge](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **CLI Foundry Local** | Installez via `winget install Microsoft.FoundryLocal` (Windows) ou `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Consultez la [référence de la CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) et les [versions](https://github.com/microsoft/Foundry-Local/releases) pour connaître les détails d’installation. |
| **Environnement d’exécution du langage** | **Python 3.11–3.14**, **.SDK .NET 10**, ou **Node.js 22+**, selon le parcours choisi |
| **Git** | Pour cloner ce dépôt |

---

## Pour commencer

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Langage | Démarrage rapide |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Parties de l’atelier

### Partie 1 : Premiers pas avec Foundry Local

**Guide de laboratoire:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Qu’est-ce que Foundry Local et comment fonctionne-t-il
- Installer la CLI sur Windows et macOS
- Explorer les modèles : les répertorier, les télécharger et les exécuter
- Comprendre les alias de modèles et les ports dynamiques

---

### Partie 2 : Exploration approfondie du SDK Foundry Local

**Guide de laboratoire:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Pourquoi utiliser le SDK plutôt que la CLI pour développer des applications
- Modèles actuels d’utilisation du SDK pour Python, JavaScript et C#
- Gestion du service, exploration du catalogue, cycle de vie des modèles (télécharger, charger, décharger)
- Modèles de démarrage rapide : Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Métadonnées des modèles, alias et sélection de variantes en fonction du matériel

---

### Partie 3 : SDK et API

**Guide de laboratoire:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Se connecter à Foundry Local depuis Python, JavaScript et C#
- Utiliser le SDK Foundry Local pour gérer le service par programmation
- Diffuser des complétions de chat en continu via l’API compatible avec OpenAI
- Référence des méthodes du SDK pour chaque langage

**Exemples de code:**

| Langage | Fichier | Description |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Chat en continu de base |
| C# | `csharp/BasicChat.cs` | Chat en continu avec .NET |
| JavaScript | `javascript/foundry-local.mjs` | Chat en continu avec Node.js |

---

### Partie 4 : Génération augmentée par récupération (RAG)

**Guide de laboratoire:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Qu’est-ce que le RAG et pourquoi est-il important
- Créer une base de connaissances en mémoire
- Récupération par chevauchement de mots-clés avec notation
- Composer des invites système ancrées dans les sources
- Exécuter un pipeline RAG complet sur l’appareil

**Exemples de code:**

| Langage | Fichier |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Partie 5 : Créer des agents d’IA

**Guide de laboratoire:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Qu’est-ce qu’un agent d’IA (par rapport à un simple appel de LLM)
- Le `ChatAgent` modèle et Microsoft Agent Framework
- Instructions système, personnalités et conversations à plusieurs tours
- Sortie structurée (JSON) des agents

**Exemples de code:**

| Langage | Fichier | Description |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent unique avec Agent Framework |
| C# | `csharp/SingleAgent.cs` | Agent unique (modèle ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Agent unique (modèle ChatAgent) |

---

### Partie 6 : Flux de travail multi-agents

**Guide de laboratoire:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Pipelines multi-agents : chercheur → rédacteur → éditeur
- Orchestration séquentielle et boucles de rétroaction
- Configuration partagée et transmissions structurées
- Concevoir votre propre flux de travail multi-agents

**Exemples de code:**

| Langage | Fichier | Description |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline à trois agents |
| C# | `csharp/MultiAgent.cs` | Pipeline à trois agents |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline à trois agents |

---

### Partie 7 : Zava Creative Writer - Application de synthèse

**Guide de laboratoire:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Application de type production avec 4 agents spécialisés
- Pipeline séquentiel avec boucles de rétroaction guidées par un évaluateur
- Sortie en continu, recherche dans le catalogue de produits, transmissions JSON structurées
- Implémentation complète en Python (FastAPI), JavaScript (CLI Node.js), et C# (console .NET)

**Exemples de code:**

| Langage | Répertoire | Description |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Service Web FastAPI avec orchestrateur |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Application CLI Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Application console .NET 10 |

---

### Partie 8 : Développement guidé par l’évaluation

**Guide de laboratoire:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Créer un cadre d’évaluation systématique pour les agents d’IA à l’aide de jeux de données de référence
- Vérifications fondées sur des règles (longueur, couverture des mots-clés, termes interdits) + évaluation par un LLM
- Comparer côte à côte différentes variantes d’invites avec des tableaux de scores agrégés
- Étendre le modèle de l’agent éditeur Zava de la partie 7 pour en faire une suite de tests hors ligne
- Parcours Python, JavaScript et C# de développement

**Exemples de code:**

| Langage | Fichier | Description |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Cadre d’évaluation |
| C# | `csharp/AgentEvaluation.cs` | Cadre d’évaluation |
| JavaScript | `javascript/foundry-local-eval.mjs` | Cadre d’évaluation |

---

### Partie 9 : Transcription vocale avec Whisper

**Guide de laboratoire:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Transcription de la parole en texte avec OpenAI Whisper exécuté localement
- Traitement audio axé sur la confidentialité : l’audio ne quitte jamais votre appareil
- Parcours Python, JavaScript et C# de développement ; l’exemple JavaScript utilise un module natif `AudioSession`
- Comprend des fichiers audio d’exemple sur le thème de Zava pour s’exercer

**Exemples de code:**

| Langage | Fichier | Description |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Transcription vocale avec Whisper |
| C# | `csharp/WhisperTranscription.cs` | Transcription vocale avec Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Transcription vocale avec Whisper |

> **Remarque:** Les exemples utilisent le SDK Foundry Local pour télécharger et charger un modèle Whisper, puis effectuer la transcription à l’aide de sessions ou de clients audio natifs. Consultez le catalogue pour connaître les alias Whisper disponibles. Le téléchargement des modèles nécessite une connexion Internet ; l’inférence s’exécute localement.

---

### Partie 10 : Utiliser des modèles personnalisés ou Hugging Face

**Guide de l’atelier:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Compiler des modèles Hugging Face au format ONNX optimisé à l’aide du générateur de modèles ONNX Runtime GenAI
- Compilation spécifique au matériel (CPU, GPU NVIDIA, DirectML, WebGPU) et quantification (int4, fp16, bf16)
- Créer des fichiers de configuration de modèles de conversation pour Foundry Local
- Ajouter les modèles compilés au cache Foundry Local
- Exécuter des modèles personnalisés via l’interface de ligne de commande, l’API REST et le SDK OpenAI
- Exemple de référence : compiler Qwen/Qwen3-0.6B de bout en bout

---

### Partie 11 : Appels d’outils avec des modèles locaux

**Guide de l’atelier:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Permettre aux modèles locaux d’appeler des fonctions externes (outil/appel de fonctions)
- Définir des schémas d’outils au format d’appel de fonctions OpenAI
- Gérer le flux de conversation à plusieurs tours avec appels d’outils
- Exécuter les appels d’outils localement et renvoyer les résultats au modèle
- Vérifier les capacités du modèle avant d’utiliser les appels d’outils
- Utiliser des clients compatibles avec OpenAI pour les appels d’outils

**Exemples de code:**

| Langage | Fichier | Description |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Appels d’outils avec les outils météo/et de population |
| C# | `csharp/ToolCalling.cs` | Appels d’outils avec .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Appels d’outils avec le client OpenAI |

---

### Partie 12 : Créer une interface web pour Zava Creative Writer

**Guide de l’atelier:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Ajouter une interface frontale accessible depuis un navigateur à Zava Creative Writer
- Servir l’interface utilisateur partagée avec Python (FastAPI), JavaScript (Node.js HTTP), et C# (ASP.NET Core)
- Consommer du NDJSON en continu dans le navigateur avec l’API Fetch et ReadableStream
- Badges d’état de l’agent en direct et diffusion en continu du texte de l’article en temps réel

**Code (interface utilisateur partagée):**

| Fichier | Description |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Mise en page |
| `zava-creative-writer-local/ui/style.css` | Styles |
| `zava-creative-writer-local/ui/app.js` | Logique de lecture du flux et de mise à jour du DOM |

**Modifications du serveur principal:**

| Langage | Fichier | Description |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Mis à jour pour servir une interface utilisateur statique |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Nouveau serveur HTTP enveloppant l’orchestrateur |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Nouveau projet d’API minimale ASP.NET Core |

---

### Partie 13 : Atelier terminé

**Guide de l’atelier:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Récapitulatif de tout ce que vous avez créé au fil des 12 parties
- Autres idées pour étendre vos applications
- Liens vers des ressources et de la documentation

---

## Structure du projet

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## Ressources

| Ressource | Lien |
|----------|------|
| Site web Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Catalogue des modèles | [foundrylocal.ai/modèles](https://www.foundrylocal.ai/models) |
| Foundry Local sur GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Guide de démarrage | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Référence du SDK Foundry Local | [Microsoft Learn - Référence du SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licence

Ce projet est distribué sous la [licence MIT](../../LICENSE).

---

**Bon développement ! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->