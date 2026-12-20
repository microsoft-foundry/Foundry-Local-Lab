![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partie 5 : Créer des agents IA avec Agent Framework

> **Objectif:** Créer un agent doté d’instructions et d’un rôle défini, propulsé par un modèle Foundry Local exécuté localement.

## Qu’est-ce qu’un agent IA ?

Dans la partie 3, vous avez envoyé une invite à un modèle. Un agent ajoute des instructions et un moyen d’exécuter des tâches avec ce modèle : par exemple, vous pouvez lui demander d’agir comme un réviseur de code utile. Certains agents peuvent aussi utiliser des outils ou conserver l’historique d’une conversation, mais ces fonctionnalités doivent être configurées ; le terme « agent » ne les garantit pas.

Dans cet atelier, vous exécuterez un agent, modifierez son rôle et découvrirez comment conserver le contexte d’un échange à l’autre. Le modèle génère toujours la réponse : vérifiez donc les résultats importants.

![Modèle ChatAgent](../../../translated_images/fr/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) fournit des abstractions d’agent pour différents fournisseurs de modèles. Python utilise son intégration Foundry Local. C# encapsule un client de conversation générique compatible avec OpenAI, pointé vers le service local ; le framework [Guide d’intégration Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) ne répertorie actuellement aucun fournisseur .NET natif. L’exemple JavaScript implémente plutôt un petit **écrit à la main** `ChatAgent` wrapper autour du client OpenAI ; il ne s’agit pas d’une intégration à Agent Framework.

| Concept | Dans cet atelier |
|---------|------------------|
| Client | Connecte l’agent à un modèle local. |
| Instructions | Décrivent le rôle et le comportement souhaité. |
| Exécution | Envoie une tâche et reçoit une réponse. |
| Session ou historique | Conserve les échanges précédents lorsqu’il est explicitement réutilisé. |

---

## Exercices

### Exercice 1 - Comprendre le modèle d’agent

Un agent associe un client de modèle à des instructions et à un appel. Les instructions sont différentes du message de l’utilisateur : elles décrivent le rôle permanent de l’agent, tandis que le message de l’utilisateur lui donne une tâche à accomplir pour cette exécution.

Prenons l’exemple d’un réviseur de code. Ses instructions pourraient lui demander de fournir des commentaires constructifs ; le message d’un utilisateur lui fournit le code à réviser. Comment la réponse pourrait-elle changer si les instructions demandaient plutôt un bref résumé ?

### Exercice 2 - Exécuter l’exemple à agent unique

Choisissez un langage. La première exécution peut télécharger un modèle et des fournisseurs d’exécution : prévoyez donc suffisamment de temps et d’espace disque. Les exemples utilisent des alias différents : Python utilise `phi-4-mini`; JavaScript et C# utilisent `phi-3.5-mini`. Si un alias n’est pas disponible, choisissez un modèle de conversation compatible parmi `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Utilisez Python 3.11–3.14. À la racine du dépôt, configurez l’environnement de l’atelier :

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Sur macOS ou Linux :

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Consultez [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Il importe `Agent` depuis `agent_framework` et `FoundryLocalClient` depuis `agent_framework.foundry`, crée `FoundryLocalClient(model=alias)`et le transmet à `Agent(client=client, ...)`. Il affiche `result.text`, puis utilise `agent.run(..., stream=True)` pour une réponse diffusée en continu. Le client prépare le modèle et le service HTTP local ; l’exemple ferme le client et le gestionnaire à l’arrêt. Consultez le [guide officiel d’intégration Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Utilisez Node.js 22 ou une version ultérieure. Consultez [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` renvoie le gestionnaire, qui démarre le service Web. L’exemple charge le modèle et construit un client OpenAI à l’aide de l’URL découverte, à laquelle il ajoute `/v1`. Son propre `ChatAgent` envoie les instructions, l’historique enregistré et le message de l’utilisateur ; il enregistre chaque échange dans un tableau en mémoire.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Consultez [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). L’exemple prépare les fournisseurs d’exécution et un modèle, démarre un service local et crée un client OpenAI `ChatClient` pointant vers l’URL découverte. `AsAIAgent()` encapsule ce client sous la forme d’un agent Agent Framework `AIAgent`. `RunAsync()` renvoie une réponse ; `RunStreamingAsync()` génère des mises à jour. Le projet cible .NET 10 et référence `Microsoft.Agents.AI.OpenAI` 1.28.0. Pour les versions plus récentes, consultez les [notes de version d’Agent Framework](https://github.com/microsoft/agent-framework/releases) et l’ [intégration officielle à OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Résultat attendu:** Python et C# affichent une blague complète et une réponse diffusée en continu. L’exemple JavaScript affiche une réponse complète. La formulation varie selon le modèle et l’exécution.

> **Dépannage:** Si le modèle est introuvable ou ne se charge pas, vérifiez les alias disponibles et le matériel indiqué dans les parties 1 et 2. Vérifiez les versions des dépendances dans le manifeste du projet sélectionné plutôt que de mélanger des exemples provenant d’anciens SDK.

### Exercice 3 - Modifier le personnage

Les instructions contribuent à façonner la réponse d’un agent. Essayez l’un des rôles suivants en remplaçant le `instructions` texte dans l’exemple de votre choix :

| Personnage | Exemple d’instructions |
|---------|----------------------|
| Réviseur de code | « Fournis des commentaires constructifs sur la lisibilité et la correction du code. » |
| Guide touristique | « Propose des activités à un visiteur et explique brièvement chaque choix. » |
| Tuteur socratique | « Guide l’apprenant en lui posant des questions plutôt qu’en donnant immédiatement la réponse. » |
| Rédacteur technique | « Explique clairement les notions techniques et inclus un bref exemple. » |

1. Modifiez l’invite de l’utilisateur pour l’adapter au rôle.
2. Exécutez à nouveau l’exemple et comparez la réponse à l’originale.
3. Précisez davantage les instructions et faites un nouvel essai.

**Résultat attendu:** La réponse devrait refléter le nouveau rôle, même si une instruction ne garantit pas que la réponse sera correcte ou conforme.

### Exercice 4 - Conserver le contexte d’un échange à l’autre

Les instructions d’un agent ne signifient pas automatiquement que des appels indépendants partagent une conversation. Une **session** conserve le contexte d’une conversation ; réutilisez-la pour les deux appels. Les exemples à agent unique de l’atelier en Python et en C# ne transmettent pas de session partagée : leurs deux appels ne doivent donc pas être présentés comme une démonstration de mémoire. Pour cet exercice, modifiez les instructions de l’agent et remplacez-les par « Vous êtes un assistant utile » avant de remplacer les appels.

Dans l’exemple Python, après avoir créé `agent`, remplacez les blocs de démonstration sans diffusion en continu et avec diffusion en continu à l’intérieur de `try` par :

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

Dans l’exemple C# , après avoir créé `joker`, remplacez le code allant de `var prompt` jusqu’à la sortie diffusée en continu par :

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Ces ajouts s’insèrent dans les méthodes existantes de l’exemple ; ce ne sont pas des fichiers autonomes. En JavaScript, l’exemple à agent unique conserve déjà `this.history`. Remplacez son appel `agent.run()` et son instruction d’affichage existants, avant le nettoyage, par :

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Les deux appels utilisent la même instance d’agent. Son historique est conservé uniquement en mémoire et est perdu à la fin du processus.

**Résultat attendu:** La deuxième réponse peut reprendre le nom fourni lors du premier échange. Si ce n’est pas le cas, inspectez les messages ou la session et réessayez ; les réponses générées ne sont pas déterministes. Consultez [Conversations et mémoire dans Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Exercice 5 - Demander une sortie structurée

Demandez à l’agent de renvoyer un objet JSON comportant les champs `sentiment` et `summary` pour une courte phrase. L’exercice Python suivant s’appuie sur l’exemple à agent unique existant : ajoutez `import json` près des imports, remplacez les instructions de l’agent par `Return only JSON with string fields sentiment and summary.`, puis remplacez les appels de démonstration à l’intérieur de `try` par :

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

En JavaScript ou en C#, apportez la même modification aux instructions et utilisez le texte renvoyé par l’exemple avec `JSON.parse` ou `System.Text.Json.JsonDocument.Parse`, respectivement. Gérez les erreurs d’analyse et vérifiez que les deux champs existent et contiennent des chaînes avant de les utiliser. Exécutez l’exemple plusieurs fois et comparez les réponses brutes si la validation échoue.

**Résultat attendu:** Vous pourriez obtenir un objet JSON utile, mais les instructions à elles seules n’imposent pas de schéma et ne garantissent pas une réponse valide. Ne considérez jamais la confiance déclarée par un modèle comme une probabilité calibrée. Pour connaître les options de sortie structurée prises en charge, consultez le [guide des sorties structurées d’Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Points clés à retenir

| Concept | Ce que vous avez appris |
|---------|-----------------|
| Rôle | Les instructions orientent le comportement sans le garantir. |
| Framework et code personnalisé | Python et C# utilisent Agent Framework ; JavaScript implémente son propre wrapper. |
| Conversation | Réutilisez une session ou conservez explicitement l’historique pour maintenir le contexte. |
| Sortie structurée | Analysez et validez la sortie du modèle, même lorsque vous demandez du JSON. |
| Exécution locale | Foundry Local exécute le modèle sur l’appareil ; une connexion est nécessaire pour les téléchargements initiaux. |

## Étapes suivantes

Passez à la [Partie 6 : Flux de travail multi-agents](part6-multi-agent-workflows.md) pour relier des agents spécialisés dans un pipeline.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->