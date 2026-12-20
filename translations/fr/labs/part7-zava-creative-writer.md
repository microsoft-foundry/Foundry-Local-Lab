![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partie 7 : Zava Creative Writer - Application de synthèse

> **Objectif:** Découvrez une application multi-agent dans laquelle quatre agents spécialisés collaborent pour rédiger des articles pour Zava Retail DIY à l’aide d’un modèle local.

Il s’agit du **atelier de synthèse** de la formation. Il réunit tout ce que vous avez appris : l’intégration du SDK (Partie 3), la récupération de données locales (Partie 4), les personas des agents (Partie 5)et l’orchestration multi-agent (Partie 6) pour créer une application complète disponible en **Python**, **JavaScript**, et **C#**.

---

## Ce que vous allez découvrir

| Concept | Dans Zava Writer |
|---------|----------------------------|
| Préparation du modèle | La configuration partagée sélectionne, télécharge et charge un modèle local |
| Récupération de type RAG | L’agent Produit recherche dans un catalogue local |
| Spécialisation des agents | 4 agents avec des invites système distinctes |
| Sortie en continu | Writer génère des jetons en temps réel |
| Transferts structurés | Researcher → JSON, Editor → décision JSON |
| Boucles de rétroaction | Editor peut demander jusqu’à deux révisions |

---

## Architecture

Zava Creative Writer utilise un **pipeline séquentiel avec rétroaction pilotée par un évaluateur**. Les implémentations dans les trois langages suivent la même architecture :

![Architecture de Zava Creative Writer](../../../translated_images/fr/part7-zava-architecture.6abd0d700b667bf6.webp)

### Les quatre agents

| Agent | Entrée | Sortie | Objectif |
|-------|-------|--------|---------|
| **Researcher** | Sujet + commentaires facultatifs | `{"web": [{url, name, description}, ...]}` | Rassemble des informations de fond à l’aide d’un LLM |
| **Recherche de produits** | Chaîne de contexte des produits | Liste des produits correspondants | Requêtes générées par le LLM + recherche par mots-clés dans le catalogue local |
| **Writer** | Recherche + produits + consigne + commentaires | Texte d’article généré en continu (séparé au niveau de `---`) | Rédige en temps réel un article de qualité magazine |
| **Editor** | Article + autoévaluation de Writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Évalue la qualité et déclenche une nouvelle tentative si nécessaire |

### Déroulement du pipeline

1. **Researcher** reçoit le sujet et produit des notes de recherche structurées (JSON)
2. **Recherche de produits** interroge le catalogue de produits local à l’aide de termes de recherche générés par le LLM
3. **Writer** combine la recherche, les produits et la consigne pour produire un article en continu, puis ajoute son autoévaluation après un `---` séparateur
4. **Editor** examine l’article et renvoie un verdict JSON :
   - `"accept"` → le pipeline se termine
   - `"revise"` → les commentaires sont renvoyés à Researcher et Writer (2 nouvelles tentatives maximum)

> **Important:** Researcher génère des notes à l’aide du modèle ; il n’effectue pas de recherche sur le Web et ne vérifie pas les sources. Vérifiez tous les faits et toutes les citations avant d’utiliser un article. Le verdict d’Editor est également généré par le modèle et ne garantit pas la qualité.

Si Editor renvoie un JSON non valide ou une décision non reconnue, le pipeline signale une erreur au lieu de considérer l’article comme accepté.

---

## Prérequis

- Terminer [Partie 6 : Workflows multi-agent](part6-multi-agent-workflows.md)
- Un appareil pris en charge et suffisamment d’espace disque pour le `phi-3.5-mini` modèle, que les exemples téléchargent si nécessaire
- Python 3.11–3.14 pour le service Python ; Node.js 22 ou version ultérieure pour JavaScript ; ou le SDK .NET 10 pour C#

---

## Exercices

### Exercice 1 - Exécuter Zava Creative Writer

Choisissez votre langage et exécutez l’application :

<details>
<summary><strong>🐍 Python - Service Web FastAPI</strong></summary>

La version Python s’exécute en tant que **service Web** avec une API REST. Il s’agit d’un exemple de formation, et non d’un backend renforcé pour la production.

**Configuration (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Configuration (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Exécuter:**
```bash
uvicorn main:app --reload
```

**Testez-le depuis un autre terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Testez-le depuis un autre terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Le point de terminaison déclare `text/event-stream` mais émet du JSON délimité par des retours à la ligne plutôt que des événements envoyés par le serveur. PowerShell peut mettre la réponse en mémoire tampon. Les révisions d’Editor et les enregistrements d’évaluation finaux apparaissent chacun sur leur propre ligne JSON.

</details>

<details>
<summary><strong>📦 JavaScript - CLI Node.js</strong></summary>

La version JavaScript s’exécute en tant qu’ **application CLI**, qui affiche directement dans la console la progression des agents et l’article.

**Configuration:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Exécuter:**
```bash
node main.mjs
```

Vous verrez :
1. L’état du téléchargement et du chargement du modèle Foundry Local
2. Chaque agent s’exécutant à tour de rôle avec des messages d’état
3. L’article généré en continu dans la console, en temps réel
4. La décision d’acceptation/ou de révision d’Editor

</details>

<details>
<summary><strong>💜 C# - Application console .NET</strong></summary>

La version C# s’exécute en tant qu’application console **..NET** avec le même pipeline et la même sortie en continu.

**Configuration:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Exécuter:**
```bash
dotnet run
```

Même type de sortie que la version JavaScript : messages d’état des agents, article généré en continu et verdict d’Editor.

</details>

---

### Exercice 2 - Étudier la structure du code

Chaque implémentation linguistique comporte les mêmes composants logiques. Comparez les structures :

**Python** (`src/api/`):
| Fichier | Objectif |
|------|---------|
| `foundry_config.py` | Gestionnaire, modèle et client Foundry Local partagés |
| `orchestrator.py` | Coordination du pipeline avec boucle de rétroaction |
| `main.py` | Points de terminaison FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Recherche basée sur un LLM avec sortie JSON |
| `agents/product/product.py` | Requêtes générées par le LLM + recherche par mots-clés |
| `agents/writer/writer.py` | Génération d’articles en continu |
| `agents/editor/editor.py` | Décision JSON d’acceptation/ou de révision |

**JavaScript** (`src/javascript/`):
| Fichier | Objectif |
|------|---------|
| `foundryConfig.mjs` | Configuration Foundry Local partagée et état du téléchargement |
| `main.mjs` | Orchestrateur + point d’entrée CLI |
| `researcher.mjs` | Agent de recherche basé sur un LLM |
| `product.mjs` | Génération de requêtes par LLM + recherche par mots-clés |
| `writer.mjs` | Génération d’articles en continu (générateur asynchrone) |
| `editor.mjs` | Décision JSON d’acceptation/ou de révision |
| `products.mjs` | Données du catalogue de produits |

**C#** (`src/csharp/`):
| Fichier | Objectif |
|------|---------|
| `Program.cs` | Pipeline complet : chargement du modèle, agents, orchestrateur, boucle de rétroaction |
| `ZavaCreativeWriter.csproj` | Projet .NET 10 avec les packages Foundry Local et OpenAI |

> **Note de conception:** Python place chaque agent dans son propre fichier/répertoire (adapté aux équipes plus grandes). JavaScript utilise un module par agent (adapté aux projets de taille moyenne). C# regroupe tout dans un seul fichier avec des fonctions locales (adapté aux exemples autonomes). En production, choisissez le modèle qui correspond aux conventions de votre équipe.

---

### Exercice 3 - Suivre la configuration partagée

Chaque agent du pipeline partage un même client de modèle Foundry Local. Étudiez sa configuration dans chaque langage :

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

Cet extrait montre comment l’alias devient un modèle chargé et un client HTTP local. Tous les agents importent `client` et `model_id`; le fichier complet gère également les échecs de configuration et ferme le client, le service, le modèle et le gestionnaire à l’arrêt.

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

Cet extrait démarre le service et prépare un modèle avant de construire le client. Tous les agents importent `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - début de Program.cs</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

Les fonctions des agents utilisent le `chatClient` partagé dans le même fichier. L’exemple complet détecte également les fournisseurs d’exécution, qui sont des composants d’exécution pouvant activer l’accélération matérielle.

</details>

> **Modèle essentiel:** Sélectionnez un modèle, téléchargez-le si nécessaire, puis chargez-le avant d’envoyer des requêtes. L’exemple Python démarre son service Web après le chargement ; ceux en JavaScript et en C# le démarrent d’abord. Chacun utilise l’URL du service attribuée dynamiquement.

---

### Exercice 4 - Comprendre la boucle de rétroaction

La boucle de rétroaction rend ce pipeline « intelligent » : Editor peut renvoyer le travail pour révision. Suivez la logique :

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**Questions à examiner:**
- Pourquoi la limite de nouvelles tentatives est-elle fixée à 2 ? Que se passe-t-il si vous l’augmentez ?
- Pourquoi Researcher reçoit-il `researchFeedback` alors que Writer reçoit `editorFeedback`?
- Que se passerait-il si Editor demandait toujours une révision ?

---

### Exercice 5 - Modifier un agent

Essayez de modifier le comportement d’un agent et observez l’effet sur le pipeline :

| Modification | Élément à modifier |
|-------------|----------------|
| **Éditeur plus strict** | Modifiez l’invite système d’Editor pour qu’il demande toujours au moins une révision |
| **Articles plus longs** | Remplacez « 800-1000 mots » par « 1500-2000 mots » dans l’invite de Writer |
| **Autres produits** | Ajoutez ou modifiez des produits dans le catalogue de produits |
| **Nouveau sujet de recherche** | Remplacez la valeur par défaut `researchContext` par un autre sujet |
| **Researcher renvoyant uniquement du JSON** | Faites en sorte que Researcher renvoie 10 éléments au lieu de 3 à 5 |

> **Conseil:** Comme les trois langages implémentent la même architecture, vous pouvez effectuer la même modification dans le langage avec lequel vous êtes le plus à l’aise.

---

### Exercice 6 - Ajouter un cinquième agent

Étendez le pipeline avec un nouvel agent. Voici quelques idées :

| Agent | Emplacement dans le pipeline | Objectif |
|-------|-------------------|---------|
| **Vérificateur des faits** | Après Writer, avant Editor | Vérifier les affirmations à partir des données de recherche |
| **Optimiseur SEO** | Après l’acceptation par Editor | Ajouter une méta-description, des mots-clés et un slug |
| **Illustrateur** | Après l’acceptation par Editor | Générer des invites d’image pour l’article |
| **Traducteur** | Après l’acceptation par Editor | Traduire l’article dans une autre langue |

**Étapes:**
1. Rédigez l’invite système de l’agent
2. Créez la fonction de l’agent (en suivant le modèle existant dans votre langage)
3. Insérez-le au bon endroit dans l’orchestrateur
4. Mettez à jour la journalisation/de sortie pour montrer la contribution du nouvel agent

---

## Fonctionnement conjoint de Foundry Local et des agents

Cette application utilise des appels de conversation ordinaires et des invites ciblées pour créer des agents spécialisés. L’orchestration est écrite dans l’application et n’est pas fournie par un framework d’agents :

| Couche | Composant | Rôle |
|-------|-----------|------|
| **Exécution** | Foundry Local | Télécharge, gère et fournit le modèle localement |
| **Client** | SDK OpenAI | Envoie des complétions de conversation au point de terminaison local |
| **Agent** | Invite système + appel de conversation | Comportement spécialisé grâce à des instructions ciblées |
| **Orchestrateur** | Coordinateur du pipeline | Gère le flux de données, l’enchaînement et les boucles de rétroaction |

À retenir : les mêmes principes généraux d’orchestration peuvent s’appliquer avec un point de terminaison local. Les capacités du modèle, la qualité des résultats et les API prises en charge peuvent différer d’un service cloud. Pour découvrir une approche distincte basée sur un framework, consultez [Foundry Local avec Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Points clés à retenir

| Concept | Ce que vous avez appris |
|---------|-----------------|
| Architecture de l’application | Comment structurer un exemple multi-agent avec une configuration partagée et des agents distincts |
| Préparation du modèle | Comment sélectionner, mettre en cache, charger un modèle et s’y connecter |
| Spécialisation des agents | Chacun des 4 agents possède des instructions ciblées et un format de sortie spécifique |
| Génération en continu | Writer génère des jetons en temps réel, ce qui permet de créer des interfaces réactives |
| Boucles de rétroaction | Les nouvelles tentatives demandées par Editor peuvent entraîner des révisions, mais les résultats doivent toujours être examinés |
| Modèles multilingues | La même architecture fonctionne en Python, JavaScript et C# |
| API locale | Foundry Local fournit un point de terminaison compatible avec OpenAI pour l’inférence locale |

---

## Étape suivante

Poursuivez avec la [Partie 8 : Développement guidé par l’évaluation](part8-evaluation-led-development.md) pour créer un cadre d’évaluation systématique de vos agents à l’aide de jeux de données de référence, de contrôles fondés sur des règles et d’une notation par LLM évaluateur.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->