![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partie 6 : Flux de travail multi-agents

> **Objectif:** Relier des agents spécialisés dans un flux de travail local et séquentiel, et comprendre comment les informations passent de l’un à l’autre.

## Pourquoi utiliser plusieurs agents ?

Dans la partie 5, vous avez attribué un rôle à un agent. Un flux de travail multi-agents divise une tâche plus vaste en rôles plus restreints : par exemple, un agent propose des notes, un autre rédige un brouillon et un troisième le relit.

Cette séparation facilite l’examen de chaque étape, mais ne garantit pas l’exactitude des résultats. Chaque agent peut répéter ou introduire des erreurs ; vérifiez donc les affirmations importantes à l’aide de sources fiables.

![Flux de travail multi-agents](../../../translated_images/fr/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Modèle | Description |
|---------|-------------|
| Séquentiel | La sortie d’une étape devient l’entrée de la suivante. |
| Boucle de rétroaction | Les commentaires d’un évaluateur déclenchent une révision, sous réserve d’une règle d’arrêt. |
| Modèle partagé | Les agents utilisent le même modèle ou point de terminaison local, mais des instructions différentes. Cela ne partage pas automatiquement leur historique de conversation. |
| Transmission structurée | Une structure validée, comme un objet JSON, peut faciliter le traitement des sorties. |

---

## Exercices

### Exercice 1 - Exécuter le pipeline multi-agents

Les exemples utilisent une séquence Chercheur → Rédacteur → Éditeur. Choisissez un langage et exécutez l’exemple complet depuis la racine du dépôt. Le téléchargement initial des modèles et des fournisseurs d’exécution peut prendre du temps.

<details>
<summary><strong>🐍 Python</strong></summary>

Avec Python 3.11–3.14, configurez l’environnement de l’atelier :

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Sur macOS ou Linux :

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Consultez [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Il crée trois objets Agent Framework `Agent` à l’aide d’un seul `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Consultez [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Il utilise trois instances de l’exemple, implémentées manuellement, de `ChatAgent`, et non Microsoft Agent Framework. Les instances partagent un client OpenAI configuré pour utiliser le service local ; cette enveloppe multi-agents ne conserve pas l’historique des conversations.

Utilisez Node.js 22 ou une version ultérieure, comme indiqué dans le `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Consultez [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Il utilise `AsAIAgent()` pour créer trois agents Agent Framework à partir d’un seul client de discussion OpenAI local. Le projet cible .NET 10.

</details>

**Résultat attendu:** Le programme affiche des notes de recherche, un brouillon et un verdict éditorial. L’exemple Python utilise `phi-4-mini`; les exemples JavaScript et C# utilisent `phi-3.5-mini`. Les sorties et la disponibilité des modèles varient. Choisissez un autre alias de modèle de discussion disponible si nécessaire.

### Exercice 2 - Suivre les transmissions

Repérez ces trois appels dans votre exemple et suivez le cheminement des données :

1. Le **Chercheur** reçoit le sujet et produit des notes.
2. Le **Rédacteur** reçoit ces notes et rédige un article.
3. L’ **Éditeur** reçoit les notes et le brouillon, puis produit un verdict.

En Python et en JavaScript, les transmissions utilisent le résultat précédent, via son `.text`output# ; en C# utilisent Agent Framework **agents**, aucun de ces trois exemples ne construit un flux de travail Agent Framework : l’enchaînement est écrit manuellement dans le code de l’application.

**Résultat attendu:** Vous pouvez déterminer précisément quel texte chaque agent reçoit. Dans ces exemples, le Chercheur ne dispose d’aucun outil de recherche sur le Web : ses « recherches » sont générées à partir des connaissances préexistantes du modèle et ne constituent pas des éléments vérifiés. L’Éditeur peut comparer le brouillon aux notes, mais ne peut pas établir de manière indépendante si les notes sont exactes.

> **Conseil:** accepté `ACCEPT` ou `REVISE` rejeté ne sont ici que du texte généré. Les exemples l’affichent, mais ne l’analysent pas, ne réessaient pas et n’appliquent aucune règle de publication.

### Exercice 3 - Ajouter un quatrième agent

À partir d’une copie de l’exemple de votre choix, ajoutez un rédacteur de titres après l’appel à l’éditeur. Demandez-lui de proposer trois titres distincts et transmettez-lui le brouillon. Reprenez le modèle de création des agents existants : en Python `Agent(client=client, ...)`, en JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, ou en C# `chatClient.AsAIAgent(...)`.

Insérez l’exemple correspondant après l’affichage du verdict de l’éditeur, mais avant le nettoyage. Ces extraits utilisent les variables déjà créées par les exemples ; ce ne sont pas des programmes autonomes.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Placez l’extrait dans le bloc `try` existant afin que le client reste ouvert.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Résultat attendu:** La nouvelle étape affiche des suggestions de titres fondées sur le brouillon. Dans la séquence existante, elle s’exécute quel que soit le verdict de l’éditeur. Pour ne l’exécuter qu’en cas d’acceptation, implémentez cette décision explicitement et validez-la, au lieu de supposer qu’un verdict textuel est fiable.

Vous pourriez plutôt ajouter un « vérificateur de faits » qui compare les affirmations aux notes fournies. Décrivez-le comme un **vérificateur de cohérence** sauf s’il a accès à des sources indépendantes et fiables.

### Exercice 4 - Concevoir un flux de travail

Choisissez un domaine et décrivez les entrées et les sorties de chaque rôle avant d’écrire du code :

| Domaine | Exemple de séquence |
|--------|------------------|
| Révision de code | Analyste → Réviseur → Résumeur |
| Assistance à la clientèle | Classificateur → Répondant → Contrôleur qualité |
| Éducation | Créateur de quiz → Répondant → Correcteur |
| Analyse de données | Interpréteur → Analyste → Rapporteur |

1. Définissez trois rôles et leurs instructions.
2. Décidez quelles informations sont transmises à chaque étape et ce qui se passe si une réponse est manquante.
3. Implémentez une version séquentielle en vous appuyant sur l’exemple de votre langage.
4. Vous pouvez ajouter une boucle de révision avec un nombre maximal de tentatives et un résultat clairement défini lorsque cette limite est atteinte.

**Résultat attendu:** Vous pouvez expliquer l’ordre des appels, le contexte reçu par chaque rôle et le moment où le flux de travail s’arrête. L’ajout d’une boucle de rétroaction est une extension, et non une fonctionnalité déjà présente dans l’exemple.

---

## Modèles d’orchestration

### Pipeline séquentiel

![Pipeline séquentiel](../../../translated_images/fr/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Dans un pipeline séquentiel, chaque étape s’exécute après la précédente. Le débogage est simple, car vous pouvez examiner chaque transmission.

### Boucle de rétroaction

![Boucle de rétroaction](../../../translated_images/fr/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Un réviseur peut demander une nouvelle tentative. Implémentez une décision explicite, une limite de tentatives et la gestion des erreurs ; le verdict d’un modèle, à lui seul, n’est pas un mécanisme de contrôle fiable.

### Contexte partagé

![Contexte partagé](../../../translated_images/fr/part6-shared-context.63704188ab4995e4.webp)

Un client ou un modèle partagé évite de répéter la configuration, mais ne partage pas en soi l’historique des conversations. Dans les exemples, les notes et le brouillon sont transmis explicitement dans les invites. Pour les pipelines plus complexes, [l’orchestration séquentielle d’Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) propose des outils de création de flux de travail ; les transmissions de conversation y diffèrent de celles de ces invites écrites manuellement. Consultez donc le guide au lieu de supposer que le comportement est identique.

---

## Points clés à retenir

| Concept | Ce que vous avez appris |
|---------|-----------------|
| Spécialisation | Les instructions attribuent un rôle distinct à chaque agent. |
| Transmissions | Le code de l’application transmet certaines sorties aux étapes suivantes. |
| Orchestration | Les exemples appellent les agents de manière séquentielle ; ils n’utilisent pas de générateur de flux de travail de framework. |
| Vérification | Les recherches générées et les verdicts éditoriaux nécessitent des vérifications indépendantes. |
| Rétroaction | Les nouvelles tentatives et les conditions d’arrêt doivent être implémentées explicitement. |

## Ressources

- [Intégration de Foundry Local à Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Intégration d’OpenAI à Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Orchestration séquentielle](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Étapes suivantes

Passez à [Partie 7 : Zava Creative Writer](part7-zava-creative-writer.md) pour découvrir une application multi-agents plus complète.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->