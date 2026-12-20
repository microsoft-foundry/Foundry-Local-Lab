![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partie 4 : Créer une application RAG avec Foundry Local

## Présentation

Les grands modèles de langage sont puissants, mais ils ne connaissent que les informations présentes dans leurs données d’entraînement. **La génération augmentée par récupération (RAG)** résout ce problème en fournissant au modèle un contexte pertinent au moment de la requête, extrait de vos propres documents, bases de données ou bases de connaissances.

Dans cet atelier, vous allez créer un pipeline RAG complet qui s’exécute **entièrement sur votre appareil** avec Foundry Local. Aucun service cloud, aucune base de données vectorielle, aucune API d’embeddings : uniquement une récupération locale et un modèle local.

## Objectifs d’apprentissage

À la fin de cet atelier, vous serez en mesure de :

- Expliquer ce qu’est le RAG et pourquoi il est important pour les applications d’IA
- Créer une base de connaissances locale à partir de documents texte
- Implémenter une fonction de récupération simple pour trouver un contexte pertinent
- Composer une invite système qui ancre le modèle dans les faits récupérés
- Exécuter sur l’appareil le pipeline complet Récupérer → Augmenter → Générer
- Comprendre les compromis entre la récupération simple par mots-clés et la recherche vectorielle

---

## Prérequis

- Terminer [Partie 3 : Utiliser le SDK Foundry Local avec OpenAI](part3-sdk-and-apis.md)
- La CLI Foundry Local est installée et le `phi-3.5-mini` modèle est téléchargé

---

## Concept : qu’est-ce que le RAG ?

Sans RAG, un LLM ne peut répondre qu’à partir de ses données d’entraînement, qui peuvent être obsolètes, incomplètes ou ne pas contenir vos informations privées :

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Avec le RAG, vous **récupérez** d’abord des documents pertinents, puis vous **augmentez** l’invite avec ce contexte avant de **générer** une réponse :

![Pipeline RAG](../../../translated_images/fr/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

L’idée essentielle : **le modèle n’a pas besoin de « connaître » la réponse ; il lui suffit de lire les bons documents.**

---

## Exercices pratiques

### Exercice 1 : comprendre la base de connaissances

Ouvrez l’exemple RAG correspondant à votre langage et examinez la base de connaissances :

<details>
<summary><b>🐍 Python : <code>python/foundry-local-rag.py</code></b></summary>

La base de connaissances est une simple liste de dictionnaires contenant les champs `title` et `content` :

```python
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription..."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model..."
        ),
    },
    # ... more entries
]
```

Chaque entrée représente un « fragment » de connaissances, c’est-à-dire une information ciblée sur un sujet.

</details>

<details>
<summary><b>📘 JavaScript : <code>javascript/foundry-local-rag.mjs</code></b></summary>

La base de connaissances utilise la même structure sous forme de tableau d’objets :

```javascript
const KNOWLEDGE_BASE = [
  {
    title: "Foundry Local Overview",
    content:
      "Foundry Local brings the power of Azure AI Foundry to your local " +
      "device without requiring an Azure subscription...",
  },
  {
    title: "Supported Hardware",
    content:
      "Foundry Local automatically selects the best model variant for " +
      "your hardware...",
  },
  // ... more entries
];
```

</details>

<details>
<summary><b>💜 C#: <code>csharp/RagPipeline.cs</code></b></summary>

La base de connaissances utilise une liste de tuples nommés :

```csharp
private static readonly List<(string Title, string Content)> KnowledgeBase =
[
    ("Foundry Local Overview",
     "Foundry Local brings the power of Azure AI Foundry to your local " +
     "device without requiring an Azure subscription..."),

    ("Supported Hardware",
     "Foundry Local automatically selects the best model variant for " +
     "your hardware..."),

    // ... more entries
];
```

</details>

> **Dans une application réelle**, la base de connaissances proviendrait de fichiers sur disque, d’une base de données, d’un index de recherche ou d’une API. Pour cet atelier, nous utilisons une liste en mémoire afin de simplifier les choses.

---

### Exercice 2 : comprendre la fonction de récupération

L’étape de récupération trouve les fragments les plus pertinents pour la question de l’utilisateur. Cet exemple utilise le **chevauchement des mots-clés** : il compte le nombre de mots de la requête qui apparaissent également dans chaque fragment :

<details>
<summary><b>🐍 Python</b></summary>

```python
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to the query."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]
```

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```javascript
function retrieve(query, topK = 2) {
  const queryWords = new Set(query.toLowerCase().split(/\s+/));
  const scored = KNOWLEDGE_BASE.map((chunk) => {
    const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
    let overlap = 0;
    for (const w of queryWords) {
      if (chunkWords.has(w)) overlap++;
    }
    return { overlap, chunk };
  });
  scored.sort((a, b) => b.overlap - a.overlap);
  return scored.slice(0, topK).map((s) => s.chunk);
}
```

</details>

<details>
<summary><b>💜 C#</b></summary>

```csharp
private static List<(string Title, string Content)> Retrieve(string query, int topK = 2)
{
    var queryWords = new HashSet<string>(
        query.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));

    return KnowledgeBase
        .Select(chunk =>
        {
            var chunkWords = new HashSet<string>(
                chunk.Content.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));
            var overlap = queryWords.Intersect(chunkWords).Count();
            return (Overlap: overlap, Chunk: chunk);
        })
        .OrderByDescending(x => x.Overlap)
        .Take(topK)
        .Select(x => x.Chunk)
        .ToList();
}
```

</details>

**Fonctionnement:**
1. Diviser la requête en mots individuels
2. Pour chaque fragment de connaissances, compter le nombre de mots de la requête qui y apparaissent
3. Trier selon le score de chevauchement (du plus élevé au plus faible)
4. Renvoyer les k fragments les plus pertinents

> **Compromis:** Le chevauchement des mots-clés est simple, mais limité ; il ne comprend ni les synonymes ni le sens. Les systèmes RAG de production utilisent généralement des **vecteurs d’embeddings** et une **base de données vectorielle** pour la recherche sémantique. Toutefois, le chevauchement des mots-clés est un excellent point de départ et ne nécessite aucune dépendance supplémentaire.

---

### Exercice 3 : comprendre l’invite augmentée

Le contexte récupéré est injecté dans l’ **invite système** avant l’envoi au modèle :

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Principales décisions de conception :
- **"UNIQUEMENT les informations fournies"** - empêche le modèle d’halluciner des faits absents du contexte
- **"Si le contexte ne contient pas suffisamment d’informations, dites-le"** - encourage des réponses honnêtes du type « Je ne sais pas »
- Le contexte est placé dans le message système afin d’influencer toutes les réponses

---

### Exercice 4 : exécuter le pipeline RAG

Exécutez l’exemple complet :

**Python:**
```bash
cd python
python foundry-local-rag.py
```

**JavaScript:**
```bash
cd javascript
node foundry-local-rag.mjs
```

**C#:**
```bash
cd csharp
dotnet run rag
```

Trois éléments devraient s’afficher :
1. **La question** posée
2. **Le contexte récupéré** - les fragments sélectionnés dans la base de connaissances
3. **La réponse** - générée par le modèle en utilisant uniquement ce contexte

Exemple de résultat :
```
Question: How do I install Foundry Local and what hardware does it support?

--- Retrieved Context ---
### Installation
On Windows install Foundry Local with: winget install Microsoft.FoundryLocal...

### Supported Hardware
Foundry Local automatically selects the best model variant for your hardware...
-------------------------

Answer: To install Foundry Local, you can use the following methods depending
on your operating system: On Windows, run `winget install Microsoft.FoundryLocal`.
On macOS, use `brew install microsoft/foundrylocal/foundrylocal`...
```

Remarquez que la réponse du modèle est **ancrée** dans le contexte récupéré : elle ne mentionne que des faits provenant des documents de la base de connaissances.

---

### Exercice 5 : expérimenter et développer

Essayez les modifications suivantes pour approfondir votre compréhension :

1. **Modifier la question** - posez une question dont la réponse figure dans la base de connaissances, puis une autre dont la réponse n’y figure PAS :
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Le modèle répond-il correctement « Je ne sais pas » lorsque la réponse ne figure pas dans le contexte ?

2. **Ajouter un nouveau fragment de connaissances** - ajoutez une nouvelle entrée à `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Posez ensuite à nouveau la question sur les tarifs.

3. **Modifier `top_k`** - le nombre de fragments récupérés :
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Comment la quantité de contexte influe-t-elle sur la qualité de la réponse ?

4. **Supprimer l’instruction d’ancrage** - remplacez l’invite système par « Vous êtes un assistant serviable. » et observez si le modèle commence à halluciner des faits.

---

## Analyse approfondie : optimiser le RAG pour les performances sur l’appareil

L’exécution du RAG sur l’appareil impose des contraintes absentes du cloud : RAM limitée, absence de GPU dédié (CPU/ou d’exécution sur NPU), et une fenêtre de contexte réduite pour le modèle. Les décisions de conception ci-dessous répondent directement à ces contraintes et s’appuient sur des modèles issus d’applications RAG locales de type production, conçues avec Foundry Local.

### Stratégie de découpage : fenêtre glissante de taille fixe

Le découpage — la manière de répartir les documents en morceaux — est l’une des décisions les plus déterminantes dans tout système RAG. Pour les scénarios sur appareil, une **fenêtre glissante de taille fixe avec chevauchement** constitue le point de départ recommandé :

| Paramètre | Valeur recommandée | Pourquoi |
|-----------|------------------|-----|
| **Taille des fragments** | ~200 tokens | Garde le contexte récupéré compact et laisse de la place dans la fenêtre de contexte de Phi-3.5 Mini pour l’invite système, l’historique de la conversation et la sortie générée |
| **Chevauchement** | ~25 tokens (12.5%) | Évite la perte d’informations aux limites des fragments, ce qui est important pour les procédures et les instructions étape par étape |
| **Tokenisation** | Découpage sur les espaces blancs | Aucune dépendance ; aucune bibliothèque de tokenisation nécessaire. Toute la capacité de calcul reste disponible pour le LLM |

Le chevauchement fonctionne comme une fenêtre glissante : chaque nouveau fragment commence 25 tokens avant la fin du précédent, de sorte que les phrases qui traversent les limites des fragments apparaissent dans les deux.

> **Pourquoi ne pas choisir d’autres stratégies?**
> - **Découpage par phrases** produit des fragments de taille imprévisible ; certaines procédures de sécurité sont constituées d’une seule longue phrase qui se découperait mal
> - **Découpage tenant compte des sections** (fondé sur les `##` titres) produit des fragments de tailles très différentes, certains trop petits, d’autres trop grands pour la fenêtre de contexte du modèle
> - **Découpage sémantique** (détection thématique basée sur les embeddings) offre la meilleure qualité de récupération, mais nécessite un second modèle en mémoire en plus de Phi-3.5 Mini, ce qui est risqué sur du matériel doté de 8 à 16 Go de mémoire partagée

### Améliorer la récupération : vecteurs TF-IDF

L’approche par chevauchement des mots-clés utilisée dans cet atelier fonctionne, mais si vous souhaitez améliorer la récupération sans ajouter de modèle d’embeddings, **TF-IDF (fréquence des termes–fréquence inverse des documents)** constitue un excellent compromis :

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF convertit chaque fragment en un vecteur numérique fondé sur l’importance de chaque mot dans ce fragment *par rapport à tous les fragments*. Au moment de la requête, la question est vectorisée de la même manière et comparée à l’aide de la similarité cosinus. Vous pouvez implémenter cela avec SQLite et JavaScript pur/ou Python, sans base de données vectorielle ni API d’embeddings.

> **Performances:** La similarité cosinus TF-IDF sur des fragments de taille fixe permet généralement une **~récupération en 1 ms**, contre ~100 à 500 ms lorsqu’un modèle d’embeddings encode chaque requête. Les 20 documents ou plus peuvent être découpés et indexés en moins d’une seconde.

### Mode/compact Edge pour les appareils aux ressources limitées

Lorsque vous utilisez du matériel aux ressources très limitées (ordinateurs portables anciens, tablettes, appareils de terrain), vous pouvez réduire la consommation de ressources en ajustant trois paramètres :

| Paramètre | Mode standard | Mode Edge/compact |
|---------|--------------|-------------------|
| **Invite système** | ~300 tokens | ~80 tokens |
| **Nombre maximal de tokens générés** | 1024 | 512 |
| **Fragments récupérés (top-k)** | 5 | 3 |

Un nombre inférieur de fragments récupérés fournit moins de contexte à traiter par le modèle, ce qui réduit la latence et la pression sur la mémoire. Une invite système plus courte libère davantage d’espace dans la fenêtre de contexte pour la réponse proprement dite. Ce compromis est intéressant sur les appareils où chaque token de la fenêtre de contexte compte.

### Un seul modèle en mémoire

L’un des principes les plus importants du RAG sur appareil : **ne charger qu’un seul modèle à la fois**. Si vous utilisez un modèle d’embeddings pour la récupération *et* un modèle de langage pour la génération, vous répartissez les ressources limitées du NPU et de la/RAM entre deux modèles. La récupération légère par (chevauchement des mots-clés ou TF-IDF) évite entièrement ce problème :

- Aucun modèle d’embeddings ne concurrence le LLM pour la mémoire
- Démarrage à froid plus rapide : un seul modèle à charger
- Utilisation prévisible de la mémoire : le LLM dispose de toutes les ressources disponibles
- Fonctionne sur des machines disposant d’à peine 8 Go de RAM

### SQLite comme magasin vectoriel local

Pour les collections de documents petites ou moyennes (de quelques centaines à quelques milliers de fragments), **SQLite est suffisamment rapide** pour une recherche par similarité cosinus exhaustive et n’ajoute aucune infrastructure :

- Un seul `.db` fichier sur disque : aucun processus serveur, aucune configuration
- Fourni avec les principaux environnements d’exécution des langages (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Stocke les fragments de documents et leurs vecteurs TF-IDF dans une seule table
- Inutile d’utiliser Pinecone, Qdrant, Chroma ou FAISS à cette échelle

### Résumé des performances

Ces choix de conception permettent d’obtenir un RAG réactif sur du matériel grand public :

| Mesure | Performances sur appareil |
|--------|----------------------|
| **Latence de récupération** | ~1 ms (TF-IDF) à ~5 ms (pour le chevauchement des mots-clés) |
| **Vitesse d’ingestion** | 20 documents découpés et indexés en < 1 seconde |
| **Modèles en mémoire** | 1 (LLM uniquement, sans modèle d’embeddings) |
| **Espace de stockage supplémentaire** | < 1 Mo pour les fragments et les vecteurs dans SQLite |
| **Démarrage à froid** | Chargement d’un seul modèle, sans démarrage de l’environnement d’exécution des embeddings |
| **Configuration matérielle minimale** | 8 Go de RAM, CPU uniquement (aucun GPU requis) |

> **Quand passer à une solution supérieure:** Si vous traitez des centaines de longs documents, des types de contenu mixtes (tableaux, code, prose), ou si vous avez besoin d’une compréhension sémantique des requêtes, envisagez d’ajouter un modèle d’embeddings et de passer à une recherche par similarité vectorielle. Pour la plupart des cas d’utilisation sur appareil avec des ensembles de documents ciblés, TF-IDF et SQLite offrent d’excellents résultats avec une consommation minimale de ressources.

---

## Concepts clés

| Concept | Description |
|---------|-------------|
| **Récupération** | Recherche de documents pertinents dans une base de connaissances à partir de la requête de l’utilisateur |
| **Augmentation** | Insertion des documents récupérés dans l’invite en tant que contexte |
| **Génération** | Le LLM produit une réponse ancrée dans le contexte fourni |
| **Découpage** | Division de documents volumineux en fragments plus petits et ciblés |
| **Ancrage** | Restriction du modèle à l’utilisation du seul contexte fourni (réduit les hallucinations) |
| **Top-k** | Nombre de fragments les plus pertinents à récupérer |

---

## Le RAG en production par rapport à cet atelier

| Aspect | Cet atelier | Optimisé pour appareil | Production cloud |
|--------|----------|--------------------|-----------------|
| **Base de connaissances** | Liste en mémoire | Fichiers sur disque, SQLite | Base de données, index de recherche |
| **Récupération** | Chevauchement des mots-clés | TF-IDF et similarité cosinus | Embeddings vectoriels et recherche par similarité |
| **Embeddings** | Aucun nécessaire | Aucun : vecteurs TF-IDF | Modèle d’embeddings (local ou cloud) |
| **Magasin vectoriel** | Aucun nécessaire | SQLite (un seul `.db` fichier) | FAISS, Chroma, Azure AI Search, etc. |
| **Découpage** | Manuel | Fenêtre glissante de taille fixe (~200 tokens, chevauchement de 25 tokens) | Découpage sémantique ou récursif |
| **Modèles en mémoire** | 1 (LLM) | 1 (LLM) | 2+ (embeddings + LLM) |
| **Latence de récupération** | ~5 ms | ~1 ms | ~100–500 ms |
| **Échelle** | 5 documents | Des centaines de documents | Des millions de documents |

Les modèles que vous découvrez ici (récupérer, enrichir, générer) sont les mêmes quelle que soit l’échelle. La méthode de récupération s’améliore, mais l’architecture globale reste identique. La colonne du milieu montre ce qui est réalisable sur l’appareil à l’aide de techniques légères, souvent le meilleur compromis pour les applications locales, où vous échangez l’échelle du cloud contre la confidentialité, le fonctionnement hors ligne et l’absence de latence liée aux services externes.

---

## Points clés à retenir

| Concept | Ce que vous avez appris |
|---------|------------------|
| Modèle RAG | Récupérer + enrichir + générer : donnez au modèle le bon contexte et il pourra répondre aux questions sur vos données |
| Sur l’appareil | Tout s’exécute localement, sans API cloud ni abonnement à une base de données vectorielle |
| Consignes d’ancrage | Les contraintes de l’invite système sont essentielles pour éviter les hallucinations |
| Chevauchement des mots-clés | Un point de départ simple, mais efficace, pour la récupération |
| TF-IDF + SQLite | Une mise à niveau légère qui maintient la récupération sous la milliseconde sans modèle d’intégration |
| Un seul modèle en mémoire | Évitez de charger un modèle d’intégration en plus du LLM sur du matériel aux ressources limitées |
| Taille des fragments | Environ 200 jetons, avec chevauchement, offre un bon équilibre entre la précision de la récupération et l’efficacité de la fenêtre de contexte |
| Périphérie/mode compact | Utilisez moins de fragments et des invites plus courtes sur les appareils aux ressources très limitées |
| Modèle universel | La même architecture RAG fonctionne avec n’importe quelle source de données : documents, bases de données, API ou wikis |

> **Vous souhaitez découvrir une application RAG complète sur l’appareil?** Découvrez [Gas Field Local RAG](https://github.com/leestott/local-rag), un agent RAG hors ligne de qualité production, conçu avec Foundry Local et Phi-3.5 Mini, qui illustre ces modèles d’optimisation à l’aide d’un ensemble de documents du monde réel.

---

## Étapes suivantes

Poursuivez avec [Partie 5 : créer des agents d’IA](part5-single-agents.md) pour découvrir comment créer des agents intelligents dotés de personas et d’instructions, et capables de mener des conversations à plusieurs tours avec Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->