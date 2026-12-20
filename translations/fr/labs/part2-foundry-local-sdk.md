![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partie 2 : exploration approfondie du SDK Foundry Local

> **Objectif:** Utiliser le SDK Foundry Local pour découvrir et gérer des modèles locaux, et comprendre quand utiliser un service web local.

## Vue d’ensemble

Dans la partie 1, vous avez utilisé l’interface en ligne de commande de Foundry Local (CLI) pour explorer les modèles. Vous pouvez maintenant effectuer le même travail depuis une application à l’aide d’un kit de développement logiciel (SDK). Considérez le SDK comme la partie de votre application qui prépare un modèle ; votre code de conversation peut ensuite l’utiliser pour répondre aux questions.

Vous explorerez le cycle de vie des modèles en Python, JavaScript ou C#. Choisissez un langage et réalisez les exercices à votre rythme. La [référence actuelle du SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) fait autorité pour l’API complète.

## Objectifs d’apprentissage

À la fin de ce laboratoire, vous pourrez :

- Expliquer la différence entre le CLI et le SDK.
- Initialiser un gestionnaire et rechercher des modèles dans son catalogue.
- Décrire la différence entre télécharger, charger et décharger un modèle.
- Expliquer les alias, les variantes matérielles et les fournisseurs d’exécution.
- Choisir entre l’inférence native et le service web local facultatif.

---

## Prérequis

Terminez la [partie 1](part1-getting-started.md). Pour les exemples de l’atelier, utilisez Python 3.11–3.14, Node.js 22 ou une version ultérieure, ou le SDK .NET 10. La plage de versions Python tient également compte de la dépendance Agent Framework utilisée dans les exercices suivants.

Le CLI est utile pour explorer le catalogue, mais le SDK actuel n’exige pas que le CLI soit installé sur l’appareil de l’utilisateur final d’une application. Vous avez besoin d’un accès à Internet pour télécharger initialement les packages, les modèles et, éventuellement, les fournisseurs d’exécution.

> **Remarque:** Le projet C# de l’atelier cible .NET 10, une version bénéficiant d’un support à long terme. Le support de .NET 9 a pris fin le 10 novembre 2026 ; consultez le [cycle de vie de .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Concept : SDK et CLI

Les deux outils gèrent les modèles locaux, mais répondent à des besoins différents. Utilisez le CLI de manière interactive ; utilisez le SDK lorsque votre programme doit gérer lui-même les modèles.

| Tâche | CLI | SDK |
|------|-----|-----|
| Découvrir des modèles | `foundry model list` | Parcourir le catalogue du gestionnaire |
| Télécharger un modèle | `foundry model download <alias>` | Télécharger via un objet modèle |
| Inspecter le serveur | `foundry server status` | Démarrer le service web facultatif et lire ses URL |
| Exécuter l’inférence | Commandes CLI | Inférence native dans le processus ou point de terminaison local compatible avec OpenAI |

Le **plan de contrôle** prépare le modèle : il le découvre, le télécharge, le charge et le décharge. Le **plan de données** gère l’inférence : l’envoi d’une invite et la réception de la réponse générée. L’inférence native ne nécessite pas de serveur HTTP ; un SDK d’inférence externe utilise le service web local facultatif.

---

## Exercices pratiques

### Exercice 1 : installer le SDK

Utilisez le fichier de dépendances du projet de l’atelier plutôt que de combiner du code provenant de différentes générations du SDK. Vérifiez les fichiers de votre copie de travail pour connaître les versions réellement installées.

<details>
<summary><h3>🐍 Python</h3></summary>

Depuis la racine du dépôt, créez un environnement virtuel et activez-le :

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sur macOS ou Linux, utilisez :

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Le package actuel est `foundry-local-sdk`, importé sous le nom `foundry_local_sdk`. L’importation et l’initialisation du constructeur plus anciennes relèvent de l’ancien SDK ; consultez le `foundry_local` guide de migration [.](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Les dépendances de l’atelier `package.json` verrouillent `foundry-local-sdk` la version 2.5.0. Le code source JavaScript v2 se trouve dans [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); l’ancien `sdk/js` répertoire décrit l’implémentation héritée. Ne mélangez pas des exemples provenant de différentes versions majeures du package.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Pour un nouveau projet, la [référence actuelle du SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) utilise `Microsoft.AI.Foundry.Local`. Ses paramètres de projet propres à la plateforme, son identificateur d’exécution et ses dépendances GPU facultatives sous Linux sont importants : suivez cette référence et le [projet officiel du serveur web](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), au lieu de reprendre une ancienne plage de versions du package WinML. La [page du package NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) répertorie les versions publiées.

> **Remarque:** La configuration du projet de l’exemple officiel peut elle-même cibler .NET 9. Vérifiez sa cible et adaptez-la à un framework pris en charge avant de l’utiliser pour un nouveau projet ; vérifiez le résultat sur votre plateforme.

</details>

### Exercice 2 : explorer le catalogue

Un **catalogue** répertorie les modèles disponibles pour le SDK ; cela ne signifie pas que tous les modèles ont été téléchargés. Commencez par le guide de démarrage rapide correspondant à votre langage dans la [référence actuelle du SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Il crée un gestionnaire et répertorie les modèles sans en charger un.

| Langage | Initialisation et catalogue |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, puis `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, puis `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, puis `FoundryLocalManager.Instance.GetCatalogAsync()` et `ListModelsAsync()` |

L’accès au singleton Python fait partie de l’API Python actuelle. Avec JavaScript 2.5.0, utilisez le gestionnaire renvoyé par `create()` et libérez-le lorsque vous avez terminé.

<details>
<summary><h3>🐍 Python</h3></summary>

Enregistrez cet exemple sous le nom `inspect_catalog.py` dans `python`, puis exécutez `python inspect_catalog.py` depuis ce répertoire :

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**Résultat attendu:** Le nombre et jusqu’à dix alias s’affichent. Cette liste ne télécharge aucun modèle. Le gestionnaire est fermé même si l’énumération échoue.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Essayez cet exemple JavaScript 2.5.0 complet après avoir installé les dépendances de l’atelier. Enregistrez-le sous le nom `inspect-catalog.mjs` dans `javascript`, puis exécutez `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**Résultat attendu:** Le nombre d’alias, l’ID sélectionné, ainsi que les ID et les métadonnées disponibles pour les variantes de cet alias s’affichent. Le nombre et les champs varient selon l’appareil et le catalogue. Si cet alias est absent, choisissez-en un dans `foundry model list`. L’inspection du catalogue ne télécharge pas le modèle. Cet exemple suit l’ [API de modèle JavaScript versionnée](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) et les [types de métadonnées](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Dans [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), insérez ce qui suit immédiatement après `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Exécutez `dotnet run chat` à partir de `csharp`. **Résultat attendu:** Le nombre et jusqu’à dix alias s’affichent avant que l’exemple ne poursuive en téléchargeant et en chargeant le modèle choisi. Cet extrait complète la méthode existante ; ce n’est pas un programme autonome.

</details>

Pour inspecter les métadonnées sur plusieurs pistes, utilisez `foundry model info phi-3.5-mini` et `foundry model list --variants` sans vous appuyer sur les champs de l’ancienne `FoundryModelInfo` API.

### Exercice 3 : télécharger, charger et décharger

Suivez maintenant le parcours du modèle. Un **cache** est un espace de stockage sur disque ; le chargement place le modèle sélectionné dans l’environnement d’exécution pour l’inférence. Le déchargement le libère de la mémoire, mais ne supprime pas le modèle téléchargé du cache.

1. Choisissez un alias dans `foundry model list` ou dans le catalogue du SDK. Un **alias** est un nom court tel que `phi-4-mini`, `phi-3.5-mini`, ou `qwen2.5-0.5b`.
2. Obtenez l’objet modèle avec `manager.catalog.get_model(alias)` en Python, `await manager.catalog.getModel(alias)` en JavaScript ou `await catalog.GetModelAsync(alias)` en C#.
3. Vérifiez que la recherche a réussi. Téléchargez le modèle si nécessaire, puis chargez-le. Après utilisation, déchargez-le et libérez les ressources.

Pour consulter un exemple de conversation complet, lisez l’exemple d’atelier correspondant : [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), ou [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). La partie 3 vous guide dans son exécution. Les exemples Python et JavaScript utilisent `finally` pour le nettoyage ; l’exemple C# décharge le modèle dans son parcours normal. Ajoutez un nettoyage sûr en cas d’erreur lorsque vous l’adaptez.

| Étape | Python | JavaScript | C# |
|------|--------|------------|----|
| Télécharger | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Charger | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Décharger | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Il s’agit d’opérations distinctes sur le modèle obtenu à l’étape 2, et non de programmes autonomes. La copie téléchargée reste dans le cache après le déchargement ; une exécution ultérieure peut donc la réutiliser.

Essayez d’abord le cycle de vie complet avec le CLI ; remplacez l’alias s’il n’est pas disponible :

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Résultat attendu:** Le modèle mis en cache figure toujours dans la liste après son déchargement. Le premier téléchargement peut prendre du temps. Ces commandes gèrent le démon du CLI ; les applications SDK gèrent leur propre environnement d’exécution dans le processus et peuvent avoir une configuration ou des emplacements de cache différents. Ne supposez pas que la liste des modèles chargés du démon correspond à celle de l’application SDK. Consultez la [référence du CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Pour observer le même cycle de vie du point de vue du SDK, utilisez l’exemple JavaScript complet de l’exercice 5 ci-dessous. Il vérifie les modèles en cache et chargés avec son propre gestionnaire avant et après l’opération.

> **Conseil:** Un premier téléchargement peut prendre plusieurs minutes et occuper beaucoup d’espace disque. La disponibilité, la taille des modèles et le matériel compatible peuvent changer ; consultez donc le catalogue en temps réel plutôt que de vous fier à une liste fixe. Le [projet en amont](https://github.com/microsoft/Foundry-Local) présente des familles de modèles comme GPT-OSS, Qwen, DeepSeek, Mistral et Phi ; tous les modèles ou toutes les variantes ne sont pas disponibles sur tous les appareils.

### Exercice 4 : comprendre les variantes et le matériel

Une **variante** est un modèle préparé pour un environnement d’exécution ou un appareil donné. Un **fournisseur d’exécution** ((EP)) relie l’inférence à du matériel tel qu’un CPU, un GPU ou un NPU. Un alias permet au SDK de sélectionner une variante disponible adaptée ; il ne garantit pas l’utilisation d’un appareil précis ni les meilleures performances dans toutes les configurations.

Exécutez `foundry model list --variants` et `foundry model info <alias>` pour examiner les options disponibles. Pour les métadonnées et les méthodes de sélection propres au SDK, consultez la référence correspondant à la version installée.

Les métadonnées peuvent vous aider à comparer la tâche, la taille, la licence et les variantes disponibles du modèle avant son téléchargement. Vérifiez ces détails dans le catalogue en temps réel ; un modèle adapté à la conversation ne convient pas nécessairement à la transcription vocale ou à l’appel d’outils.

Le guide actuel d’ [intégration de l’inférence](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) inclut l’enregistrement des fournisseurs d’exécution dans ses exemples. La prise en charge et la configuration du matériel varient selon la plateforme et la version du package. Ne supposez pas qu’un package WinML distinct est nécessaire ni qu’un fournisseur NPU spécifique est présent : vérifiez la configuration du projet officiel et les fournisseurs disponibles sur votre appareil.

### Exercice 5 : inférence native ou HTTP local ?

L’inférence native s’exécute dans le processus de l’application. C’est un bon point de départ lorsqu’une seule application a besoin du modèle. Le [guide de conversation native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) propose des exemples complets et à jour pour chaque langage.

Le service web local expose un point de terminaison REST compatible avec OpenAI. Utilisez-le lorsqu’un SDK OpenAI ou un autre client HTTP doit appeler le modèle. Démarrez le service avant de lire l’URL qui lui a été attribuée, puis ajoutez `/v1` pour le client OpenAI, comme indiqué dans la partie 3. Un port attribué dynamiquement évite de supposer qu’un port fixe est libre.

> **Remarque:** Le SDK JavaScript 2.5.0 utilise `ChatSession` pour l’exemple natif ci-dessous. Son ancien `ChatClient` direct est obsolète et utilise un format de réponse différent. Consultez le [guide de conversation native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Essayez ensemble le streaming natif et l’inspection du cycle de vie du SDK. Enregistrez cet exemple JavaScript 2.5.0 complet sous le nom `native-lifecycle.mjs` dans `javascript` et exécutez `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**Résultat attendu:** Le texte arrive par fragments. Après le déchargement, le modèle n’apparaît plus comme chargé par ce gestionnaire, mais il reste en cache. D’autres modèles peuvent également apparaître dans les listes. Cet exemple ne démarre pas le service web. Si votre appareil nécessite une configuration supplémentaire des fournisseurs d’exécution, consultez le [guide officiel d’intégration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Dépannage:** La génération native peut nécessiter une quantité importante de mémoire pour le cache de contexte du modèle. Si l’allocation échoue, fermez les autres applications gourmandes en mémoire ou essayez un modèle plus petit, comme `qwen2.5-0.5b`, en modifiant l’alias. Les résultats et les besoins en mémoire varient selon le modèle et l’appareil.

Python et C# les apprenants peuvent suivre les exemples complets du [guide de conversation native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), puis comparer les résultats avec leur exemple HTTP de la partie 3.

### Exercice 6 : vérifier les versions des modèles et les mises à jour du catalogue

Le catalogue de modèles disponibles évolue au fil du temps. Dans l’exercice sur le catalogue de JavaScript 2.5.0, ajoutez ce qui suit après avoir obtenu `model` pour comparer la variante sélectionnée à la version correspondante la plus récente du catalogue :

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Résultat attendu:** Les identifiants peuvent correspondre ou différer. Cela vérifie les métadonnées du catalogue du SDK ; cela ne force ni actualisation, ni téléchargement, ni chargement, ni mise à niveau d’un modèle. Vérifiez la variante, la taille, la licence et la compatibilité matérielle avant de choisir une autre version. La méthode est documentée dans la [source du catalogue versionnée](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Les anciennes versions de Python `refresh_catalog()`, `is_model_upgradeable()`, ainsi que les `upgrade_model()` exemples, correspondent à une ancienne API. Consultez la [référence actuelle](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) et le guide de migration correspondant à la version installée avant de tenter une actualisation ou une mise à niveau explicite ; cet atelier ne prétend pas qu’une opération publique équivalente existe sans API vérifiée.

### Exercice 7 : comparer un modèle de raisonnement

Essayez un deuxième alias de modèle de conversation disponible sur votre appareil. Si le catalogue propose `phi-4-mini-reasoning` pour votre matériel, comparez-le à un autre modèle de conversation disponible en utilisant la même question de mathématiques. La [fiche du modèle](https://huggingface.co/microsoft/Phi-4-mini-reasoning) de Microsoft décrit son orientation vers le raisonnement mathématique.

Par exemple, après avoir vérifié les alias dans `foundry model list`, exécutez séparément ce qui suit :

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Résultat attendu:** Comparez les réponses avec 391 et observez le temps de réponse et la longueur de sortie. Les modèles peuvent fournir des réponses différentes ou incorrectes. Un modèle de raisonnement peut inclure des marqueurs qui lui sont propres ; ne supposez pas que tous les modèles exposent leur raisonnement ou utilisent les mêmes balises. Si l’alias de raisonnement n’est pas disponible, comparez plutôt deux modèles de conversation disponibles.

Si un modèle est introuvable ou ne se charge pas, affichez à nouveau le catalogue et essayez une variante compatible. Consultez la [référence de l’interface en ligne de commande](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) et la référence du SDK correspondant à votre version installée avant de modifier les paramètres matériels.

---

## Points clés à retenir

| Concept | Ce que vous avez appris |
|---------|------------------|
| Catalogue et cache | Les modèles disponibles et les modèles téléchargés figurent dans des listes différentes. |
| Cycle de vie | Découvrir → télécharger → charger → utiliser → décharger. |
| Alias | Les noms abrégés aident à sélectionner une variante adaptée au matériel disponible. |
| Natif et REST | L’inférence en processus ne nécessite pas de service Web ; les clients compatibles avec OpenAI utilisent le point de terminaison local facultatif. |
| Versions | Les différentes générations du SDK ont des API différentes ; utilisez des exemples adaptés au package installé. |

## Ressources

- [Référence actuelle du SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guide de migration du SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Intégration du SDK d’inférence](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Complétions de conversation natives](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Étapes suivantes

Passez à [Partie 3 : utiliser le SDK avec OpenAI](part3-sdk-and-apis.md) pour connecter un client OpenAI à un modèle local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->