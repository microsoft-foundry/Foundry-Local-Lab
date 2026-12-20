![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partie 3 : Utiliser le SDK Foundry Local avec OpenAI

> **Objectif:** Se connecter à un modèle local et observer une réponse en continu.

## Présentation

Dans la partie 2, vous avez découvert comment le SDK Foundry Local prépare un modèle. Dans cet atelier, vous lui poserez une question au moyen d’une session native ou d’un client compatible avec OpenAI.

Le SDK gère le **plan de contrôle**: qui consiste à trouver, télécharger et charger le modèle. Pour le **plan de données**, un client OpenAI peut envoyer une requête de chat au service Web local facultatif, tandis qu’une session native s’exécute dans le processus. Choisissez Python, JavaScript ou C#.

![Architecture du SDK](../../../translated_images/fr/part3-sdk-architecture.9925e51f20a277e5.webp)

## Objectifs pédagogiques

À la fin de cet atelier, vous pourrez :

- Préparer un modèle avec le SDK Foundry Local.
- Décrire le service Web facultatif et son URL locale.
- Envoyer une requête de complétion de chat avec une session native ou un client du SDK OpenAI.
- Expliquer en quoi la diffusion en continu diffère de la réception d’une réponse complète.
- Comparer le chat natif dans le processus au protocole HTTP compatible avec OpenAI.

---

## Prérequis

Terminez [la partie 1](part1-getting-started.md) et [la partie 2](part2-foundry-local-sdk.md). Installez Python 3.11 à 3.14, Node.js 22 ou une version ultérieure, ou le SDK .NET 10 pour le parcours de votre choix. La plage de versions de Python couvre également la dépendance Agent Framework requise par l’atelier.

Le projet C# cible .NET 10. Consultez le [cycle de vie de .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Vous aurez besoin d’un accès à Internet pour télécharger les premiers packages et modèles. La disponibilité des modèles et la prise en charge matérielle varient ; utilisez `foundry model list` pour voir les alias disponibles sur votre appareil.

---

## Exercices de l’atelier

### Exercice 1 : configurer votre environnement

Utilisez le manifeste des dépendances fourni avec l’exemple de votre choix. Vous utiliserez ainsi les versions correspondantes de l’API et de l’exemple, sans mélanger différentes générations du SDK.

<details>
<summary><b>🐍 Python</b></summary>

À la racine du dépôt, créez et activez un environnement virtuel :

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sur macOS ou Linux :

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Le package Foundry actuel est `foundry-local-sdk`, importé sous le nom `foundry_local_sdk`; `openai` fournit le client. L’ancien `foundry_local` import et l’ancien `FoundryLocalManager(alias)` bootstrap sont des API obsolètes. Consultez le [guide de migration](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Le projet installe `foundry-local-sdk` et `openai`. Son `package.json` détermine la version du SDK : vérifiez-la avant d’utiliser un exemple d’une autre version.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Le projet utilise les packages NuGet Foundry Local et OpenAI. Pour un nouveau projet, utilisez la [configuration actuelle du projet SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) et les instructions d’utilisation du fournisseur d’exécution adaptées à votre plateforme. Les anciens fichiers de projet qui font référence au package `0.9.x` WinML sont obsolètes ; ne combinez pas leurs paramètres avec les instructions actuelles du SDK sans les migrer.

</details>

### Exercice 2 : exécuter une complétion de chat en continu

Ouvrez l’exemple complet correspondant à votre parcours et suivez ces étapes avant de l’exécuter :

1. **Initialisez le gestionnaire** et récupérez un modèle par alias dans son catalogue.
2. **Téléchargez et chargez le modèle** afin qu’il soit prêt pour l’inférence.
3. **Choisissez le chemin de la requête:** Python et C# utilisent le service Web local et un client OpenAI. JavaScript crée une session native `ChatSession`, et ne démarre donc pas le service Web.
4. **Envoyez une complétion de chat** à l’aide du modèle chargé. Affichez chaque fragment de texte dès sa réception, puis procédez au nettoyage.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Lisez [`foundry-local.py`](../../../python/foundry-local.py), puis exécutez le script depuis le répertoire `python` :

```bash
python foundry-local.py
```

Recherchez `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, ainsi que `model.download()` / `model.load()`. Après `manager.start_web_service()`, l’exemple construit l’URL de base OpenAI à partir de `manager.urls[0]`. La clé API est une valeur fictive pour ce point de terminaison local.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Lisez [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), puis exécutez le script depuis le répertoire `javascript` :

```bash
node foundry-local.mjs
```

La valeur renvoyée par `FoundryLocalManager.create()`est le gestionnaire. L’exemple récupère et charge un modèle via `manager.catalog`, puis crée un `ChatSession` et un `Request`. Sa `for await` boucle affiche les éléments de texte provenant de `processStreamingRequest()`. La session, le modèle et le gestionnaire sont nettoyés dans `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Lisez [`BasicChat.cs`](../../../csharp/BasicChat.cs). Le routeur du dépôt exécute cet exemple depuis le répertoire `csharp` :

```bash
dotnet run chat
```

Suivez `CreateAsync`, la recherche dans le catalogue, le téléchargement et le chargement, puis l’appel OpenAI `ChatClient` . Pour un autre exemple actuel, consultez l’exemple officiel du [C# serveur Web](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Vous devriez voir une réponse à une question sur le nombre d’or. La formulation exacte varie. Lors de la première exécution, le téléchargement d’un modèle ou des fournisseurs d’exécution peut prendre du temps ; si un alias n’est pas disponible, choisissez un autre modèle de chat dans le catalogue.

> **Résolution des problèmes:** Si le client OpenAI ne parvient pas à se connecter, vérifiez que le service Web a démarré avant la lecture de son URL et que le client utilise cette URL avec `/v1`. Ne remplacez pas le port par une valeur devinée. Pour connaître la configuration et l’inscription actuelles du fournisseur, consultez les [exemples officiels d’intégration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Sous Windows, si la redirection de la sortie Python génère `UnicodeEncodeError`, définissez `$env:PYTHONIOENCODING = "utf-8"` dans PowerShell avant d’exécuter l’exemple. Les réponses du modèle peuvent contenir des caractères qui ne figurent pas dans l’encodage par défaut du terminal.

### Exercice 3 : tester des invites

Une fois votre exemple exécuté, ne changez qu’un seul élément à la fois et comparez les résultats :

1. Modifiez la question de l’utilisateur. De quelles informations le modèle a-t-il besoin pour y répondre ?
2. Ajoutez un message système qui décrit le rôle de l’assistant, puis gardez la même question utilisateur.
3. Essayez une complétion sans diffusion en continu : le client renvoie la réponse complète au lieu d’afficher les fragments au fur et à mesure. Suivez le [guide d’intégration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) correspondant à votre langage et à la version du SDK installée.
4. Remplacez l’alias par un autre modèle de chat disponible. Comparez le temps de réponse et la qualité, pas seulement la taille du téléchargement.

Un alias est le nom court utilisé pour rechercher un modèle dans le catalogue ; `model.id` identifie la variante sélectionnée. Les clients HTTP utilisent cet ID dans leurs requêtes, tandis que la session native JavaScript est créée à partir de l’objet modèle.

### Exercice 4 : essayer le chat natif

Les exemples Python et C# ci-dessus utilisent un point de terminaison HTTP local. L’exemple JavaScript utilise le chat natif, qui s’exécute dans le processus et ne nécessite pas le démarrage de ce point de terminaison. C’est utile lorsque votre application n’a pas besoin d’un client HTTP externe.

Les API diffèrent selon la génération du SDK. Le package JavaScript 2.5.0 prend en charge `ChatSession`; son ancien `ChatClient` direct est obsolète. Le [guide sur le chat natif](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) présente les sessions natives. Utilisez l’exemple complet et les versions de dépendances correspondant à l’API choisie.

---

## Points clés à retenir

| Concept | Ce que vous avez appris |
|---------|------------------|
| Plan de contrôle | Foundry Local prépare et gère le modèle. |
| Plan de données | Le client d’inférence envoie une invite et reçoit une réponse. |
| Point de terminaison dynamique | Lisez l’URL du service après son démarrage et utilisez-la avec `/v1`. |
| Diffusion en continu | Une réponse arrive par fragments au lieu d’être transmise en un seul message complet. |
| Compatibilité | Foundry Local prend en charge les interfaces compatibles avec OpenAI ; les fonctionnalités et les modèles peuvent varier. |
| Chat natif | L’inférence dans le processus est une alternative à l’utilisation d’un client HTTP local. |

## Ressources

- [Référence actuelle du SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guide de migration du SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Intégration de l’inférence compatible avec OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Complétions de chat natives](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Étapes suivantes

Passez à [la partie 4 : créer une application RAG](part4-rag-fundamentals.md) pour apprendre à ancrer les réponses d’un modèle local dans vos propres documents.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->