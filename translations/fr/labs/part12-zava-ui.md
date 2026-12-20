![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partie 12 : Créer une interface web pour Zava Creative Writer

> **Objectif:** Ajouter une interface frontale accessible par navigateur à Zava Creative Writer afin de suivre en temps réel l’exécution du pipeline multi-agents, avec des badges d’état des agents mis à jour en direct et le texte de l’article diffusé progressivement, le tout servi par un unique serveur web local.

Dans [la partie 7](part7-zava-creative-writer.md) vous avez découvert Zava Creative Writer sous la forme d’une **application CLI** (JavaScript, C#) et d’une **API sans interface graphique** (Python). Dans cet atelier, vous allez relier une interface frontale commune en **HTML sans framework/CSS/JavaScript** à chaque backend, afin que les utilisateurs puissent interagir avec le pipeline dans un navigateur plutôt que dans un terminal.

---

## Ce que vous allez apprendre

| Objectif | Description |
|-----------|-------------|
| Servir des fichiers statiques depuis un backend | Monter un répertoire HTML/CSS/JS à côté de votre route d’API |
| Consommer un flux NDJSON dans le navigateur | Utiliser l’API Fetch avec `ReadableStream` pour lire du JSON délimité par des retours à la ligne |
| Messages diffusés progressivement | Comparer les messages de progression des backends et leurs différences connues |
| Mises à jour progressives de l’interface | Mettre à jour les badges d’état des agents et diffuser le texte de l’article jeton par jeton |
| Ajouter une couche HTTP à une application CLI | Envelopper la logique d’orchestration existante dans un serveur de type Express (JS) ou une API minimale ASP.NET Core (C#) |

---

## Architecture

L’interface utilisateur consiste en un ensemble unique de fichiers statiques (`index.html`, `style.css`, `app.js`) partagé par les trois backends. Chaque backend expose les deux mêmes routes :

![Architecture de l’interface Zava — interface frontale commune avec trois backends](../../../images/part12-architecture.svg)

| Route | Méthode | Rôle |
|-------|--------|---------|
| `/` | GET | Sert l’interface statique |
| `/api/article` | POST | Exécute le pipeline multi-agents et diffuse les messages de progression |

L’interface frontale envoie un corps JSON et lit la réponse sous forme de JSON délimité par des retours à la ligne (NDJSON). Elle traite les lignes contenant des objets avec un champ `type` pour mettre à jour le panneau approprié et ignore les autres lignes JSON :

Le corps de la requête contient `research`, `products`, et des champs de type `assignment` . Même si les backends définissent le type de média de la réponse sur `text/event-stream`, ils n’utilisent pas le formatage des événements envoyés par le serveur (`data:` lignes et délimiteurs de lignes vides).

Le backend Python émet chaque message de progression et le tableau d’évaluation final sur sa propre ligne JSON. Il n’a pas été vérifié que les trois backends se comportent de manière identique.

| Type de message | Signification |
|-------------|---------|
| `message` | Mise à jour de l’état (par ex. « Démarrage de la tâche de l’agent chercheur… ») |
| `researcher` | Les résultats de recherche sont prêts |
| `marketing` | Les résultats de recherche de produits sont prêts |
| `writer` | Le rédacteur a démarré ou terminé (contient `{ start: true }` ou `{ complete: true }`) |
| `partial` | Un seul jeton diffusé par le rédacteur (contient `{ text: "..." }`) |
| `editor` | Le verdict de l’éditeur est prêt |
| `error` | Une erreur s’est produite |

![Routage des types de message dans le navigateur](../../../images/part12-message-types.svg)

![Séquence de diffusion — communication entre le navigateur et le backend](../../../images/part12-streaming-sequence.svg)

---

## Prérequis

- Terminer [Partie 7 : Zava Creative Writer](part7-zava-creative-writer.md)
- Une plateforme Foundry Local prise en charge : Windows 11, version 24H2 (build 26100) ou ultérieure, ou macOS/Linux sur une architecture prise en charge. Consultez la [documentation de référence du SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) pour plus de détails sur les plateformes.
- L’environnement d’exécution correspondant au backend que vous prévoyez d’utiliser : **Python 3.11–3.14**, **Node.js 22 ou ultérieur**, ou le **.SDK .NET 10**.
- Un accès à Internet et suffisamment d’espace disque pour la première exécution. Chaque backend utilise le SDK pour télécharger `phi-3.5-mini` s’il n’est pas déjà dans le cache ; il n’est pas nécessaire d’installer la CLI Foundry Local ni de télécharger le modèle au préalable.
- Un navigateur web récent (Chrome, Edge, Firefox ou Safari)

---

## L’interface utilisateur commune

Avant de toucher au code d’un backend, prenez un moment pour découvrir l’interface frontale utilisée par les trois parcours de langage. Les fichiers se trouvent dans `zava-creative-writer-local/ui/`:

| Fichier | Rôle |
|------|---------|
| `index.html` | Mise en page : formulaire de saisie, badges d’état des agents, zone d’affichage de l’article, panneaux de détails repliables |
| `style.css` | Style minimal avec différents états de couleur pour les badges d’état (en attente, en cours, terminé, erreur) |
| `app.js` | Appel Fetch, `ReadableStream` lecteur de lignes et logique de mise à jour du DOM |

> **Conseil:** Ouvrez `index.html` directement dans votre navigateur pour prévisualiser la mise en page. Rien ne fonctionnera pour le moment, car il n’y a pas encore de backend, mais vous pouvez en voir la structure.

### Fonctionnement du lecteur de flux

L’extrait suivant de `app.js` lit le corps de la réponse bloc par bloc et le découpe aux limites des lignes :

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

Chaque message analysé est distribué à `handleMessage()`, qui met à jour l’élément DOM correspondant en fonction de `msg.type`. Consultez la fonction complète dans `app.js` pour voir comment elle traite le tampon restant à la fin du flux.

---

## Exercices

### Exercice 1 : Exécuter le backend Python avec l’interface utilisateur

La variante Python (FastAPI) comprend déjà un point de terminaison d’API avec diffusion progressive. La seule modification consiste à monter le `ui/` répertoire en tant que fichiers statiques.

**1.1** Accédez au répertoire de l’API Python et installez les dépendances :

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Démarrez le serveur :

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Ouvrez votre navigateur à l’adresse `http://localhost:8000`. Vous devriez voir l’interface de Zava Creative Writer avec trois champs de texte et un bouton « Générer l’article ».

**1.4** Cliquez sur **Générer l’article** en conservant les valeurs par défaut. Observez les changements d’état des agents et le texte de l’article dans le panneau de sortie. Si l’éditeur demande une révision, le rédacteur et l’éditeur s’exécutent à nouveau.

Si l’éditeur renvoie un JSON invalide ou une décision non reconnue, le backend envoie une erreur au lieu de supposer que l’article est approuvé.

> **Dépannage:** Si la page affiche une réponse JSON au lieu de l’interface utilisateur, vérifiez que vous exécutez la version mise à jour de `main.py` qui monte les fichiers statiques. Le point de terminaison `/api/article` fonctionne toujours à son chemin d’origine ; le montage des fichiers statiques sert l’interface utilisateur sur toutes les autres routes.

**Fonctionnement:** La version mise à jour de `main.py` ajoute une seule ligne en bas du fichier :

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Cela sert tous les fichiers depuis `zava-creative-writer-local/ui/` en tant que ressources statiques, avec `index.html` comme document par défaut. La route `/api/article` POST est enregistrée avant le montage statique ; elle est donc prioritaire.

---

### Exercice 2 : Ajouter un serveur web à la variante JavaScript

La variante JavaScript est actuellement une application CLI (`main.mjs`). Un nouveau fichier, `server.mjs`, enveloppe les mêmes modules d’agent derrière un serveur HTTP et sert l’interface utilisateur commune.

**2.1** Accédez au répertoire JavaScript et installez les dépendances :

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Démarrez le serveur web :

```bash
node server.mjs
```

```powershell
node server.mjs
```

Vous devriez voir :

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Ouvrez `http://localhost:3000` dans votre navigateur et cliquez sur **Générer l’article**. Le backend JavaScript sert la même interface utilisateur ; comparez ses messages d’état avec ceux du backend Python.

**Étudier le code:** Ouvrez `server.mjs` et observez les principaux mécanismes :

- **Service des fichiers statiques** utilise les modules intégrés de Node.js `http`, `fs`, ainsi que les modules `path` sans nécessiter de framework externe.
- **Protection contre la traversée de répertoires** normalise le chemin demandé et vérifie qu’il reste dans le répertoire `ui/` .
- **Diffusion NDJSON** utilise un utilitaire `sendLine()` qui sérialise chaque objet, supprime les retours à la ligne internes et ajoute un retour à la ligne final.
- **Orchestration des agents** réutilise sans modification les modules existants `researcher.mjs`, `product.mjs`, `writer.mjs`, et `editor.mjs` .

<details>
<summary>Extrait clé de server.mjs</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### Exercice 3 : Ajouter une API minimale à la variante# C

La variante# est actuellement une application console. Un nouveau projet, `csharp-web`, utilise les API minimales ASP.NET Core pour exposer le même pipeline sous forme de service web.

**3.1** Accédez au projet web C# et restaurez les packages :

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Exécutez le serveur web :

```bash
dotnet run
```

```powershell
dotnet run
```

Vous devriez voir :

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Ouvrez `http://localhost:5000` dans votre navigateur et cliquez sur **Générer l’article**.

**Étudier le code:** Ouvrez `Program.cs` dans le répertoire `csharp-web` et observez les points suivants :

- Le fichier de projet utilise `Microsoft.NET.Sdk.Web` à la place de `Microsoft.NET.Sdk`, ce qui ajoute la prise en charge d’ASP.NET Core.
- Les fichiers statiques sont servis via `UseDefaultFiles` et `UseStaticFiles` pointent vers le répertoire commun `ui/` .
- Le point de terminaison `/api/article` écrit directement les lignes NDJSON dans `HttpContext.Response` et effectue un flush après chaque ligne pour assurer une diffusion en temps réel.
- Toute la logique des agents (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) est identique à celle de la version console.

<details>
<summary>Extrait clé de csharp-web/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### Exercice 4 : Découvrir les badges d’état des agents

Maintenant que vous avez découvert l’interface utilisateur, examinez comment l’interface frontale met à jour les badges d’état. La progression réelle dépend du backend, du modèle et de la réussite du flux.

**4.1** Ouvrez `zava-creative-writer-local/ui/app.js` dans votre éditeur.

**4.2** Repérez la fonction `handleMessage()` . Observez comment elle associe les types de message aux mises à jour du DOM :

| Type de message | Action de l’interface |
|-------------|-----------|
| `message` contenant « researcher » | Définit l’état du badge Chercheur sur « En cours » |
| `researcher` | Définit l’état du badge Chercheur sur « Terminé » et remplit le panneau Résultats de recherche |
| `marketing` | Définit l’état du badge Recherche de produits sur « Terminé » et remplit le panneau Correspondances de produits |
| `writer` avec `data.start` | Définit l’état du badge Rédacteur sur « En cours » et vide la sortie de l’article |
| `partial` | Ajoute le texte du jeton à la sortie de l’article |
| `writer` avec `data.complete` | Définit l’état du badge Rédacteur sur « Terminé » |
| `editor` | Définit l’état du badge Éditeur sur « Terminé » et remplit le panneau Commentaires de l’éditeur |

**4.3** Ouvrez les panneaux repliables « Résultats de recherche », « Correspondances de produits » et « Commentaires de l’éditeur » sous l’article pour examiner le JSON brut produit par chaque agent.

---

### Exercice 5 : Personnaliser l’interface utilisateur (Pour aller plus loin)

Essayez une ou plusieurs des améliorations suivantes :

**5.1 Ajouter un compteur de mots.** Une fois le rédacteur terminé, affichez le nombre de mots de l’article sous le panneau de sortie. Vous pouvez le calculer dans `handleMessage` lorsque `type === "writer"` et `data.complete` est vrai :

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Ajouter un indicateur de nouvelle tentative.** Lorsque l’éditeur demande une révision, le pipeline est exécuté à nouveau. Affichez une bannière « Révision 1 » ou « Révision 2 » dans le panneau d’état. Écoutez un type `message` contenant « Revision » et mettez à jour un nouvel élément DOM.

**5.3 Mode sombre.** Ajoutez un bouton à bascule et une classe `.dark` à l’élément `<body>`. Remplacez les couleurs d’arrière-plan, de texte et des panneaux dans `style.css` à l’aide d’un sélecteur `body.dark` .

---

## Résumé

| Ce que vous avez fait | Comment |
|-------------|-----|
| Servi l’interface depuis le backend Python | Monté le répertoire `ui/` avec `StaticFiles` dans FastAPI |
| Ajouté un serveur HTTP à la variante JavaScript | Créé `server.mjs` à l’aide du module Node.js intégré `http` .NET |
| API web ajoutée à la variante C# variante | Création d’un nouveau `csharp-web` projet avec les API minimales ASP.NET Core |
| Consommation de NDJSON en continu dans le navigateur | Utilisation de `fetch()` avec `ReadableStream` et analyse JSON ligne par ligne |
| Mise à jour de l’interface en temps réel | Association des types de messages aux mises à jour du DOM (badges, texte, panneaux repliables) |

---

## Points clés à retenir

1. Une **interface frontale statique partagée** peut fonctionner avec n’importe quel backend qui utilise le même protocole de diffusion en continu, ce qui confirme la valeur du modèle d’API compatible avec OpenAI.
2. **JSON délimité par des sauts de ligne (NDJSON)** est un format de diffusion en continu simple qui fonctionne nativement avec l’API du navigateur `ReadableStream` .
3. La **variante Python** nécessitait le moins de modifications, car elle disposait déjà d’un point de terminaison FastAPI ; les variantes JavaScript et C# avaient besoin d’un simple wrapper HTTP.
4. Garder l’interface sous forme de **HTML natif/CSS/JS** permet d’éviter les outils de compilation, les dépendances aux frameworks et toute complexité supplémentaire pour les participants à l’atelier.
5. Les mêmes modules d’agent (Researcher, Product, Writer, Editor) sont réutilisés sans modification ; seule la couche de transport change.

---

## Pour aller plus loin

| Ressource | Lien |
|----------|------|
| MDN : Utiliser les flux lisibles | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Fichiers statiques FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Fichiers statiques ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Spécification NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Passez à la [Partie 13 : Atelier terminé](part13-workshop-complete.md) pour récapituler tout ce que vous avez créé au cours de cet atelier.

---

[← Partie 11 : Appel d’outils](part11-tool-calling.md) | [Partie 13 : Atelier terminé →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->