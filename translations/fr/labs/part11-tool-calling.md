![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partie 11 : Appel d’outils avec des modèles locaux

> **Objectif:** Permettre à votre modèle local d’appeler des fonctions externes (outils) afin qu’il puisse récupérer des données en temps réel, effectuer des calculs ou interagir avec des API — le tout en privé sur votre appareil.

## Qu’est-ce que l’appel d’outils ?

L’appel d’outils (également appelé **appel de fonction**) permet à un modèle de langage de demander l’exécution des fonctions que vous définissez. Au lieu de deviner une réponse, le modèle reconnaît quand un outil serait utile et renvoie une demande structurée à exécuter par votre code. Votre application exécute la fonction, renvoie le résultat et le modèle intègre ces informations à sa réponse finale.

![Flux d’appel d’outils](../../../images/tool-calling-flow.svg)

Ce modèle est essentiel pour créer des agents capables de :

- **Rechercher des données en temps réel** (météo, cours des actions, requêtes de base de données)
- **Effectuer des calculs précis** (mathématiques, conversions d’unités)
- **Effectuer des actions** (envoyer des e-mails, créer des tickets, mettre à jour des enregistrements)
- **Accéder à des systèmes privés** (API internes, systèmes de fichiers)

---

## Comment fonctionne l’appel d’outils

Le flux d’appel d’outils comporte quatre étapes :

| Étape | Ce qui se passe |
|-------|-------------|
| **1. Définir les outils** | Vous décrivez les fonctions disponibles à l’aide de JSON Schema — nom, description et paramètres |
| **2. Le modèle prend une décision** | Le modèle reçoit votre message ainsi que les définitions des outils. Si un outil peut être utile, il renvoie une `tool_calls` réponse au lieu d’une réponse textuelle |
| **3. Exécuter localement** | Votre code analyse l’appel d’outil, exécute la fonction et recueille le résultat |
| **4. Réponse finale** | Vous renvoyez le résultat de l’outil au modèle, qui produit sa réponse finale |

> **Point clé:** Le modèle n’exécute jamais de code. Il se contente de *demander* l’appel d’un outil. Votre application décide de donner suite ou non à cette demande — vous gardez ainsi le contrôle total.

---

## Quels modèles prennent en charge l’appel d’outils ?

Tous les modèles ne prennent pas en charge l’appel d’outils. Le catalogue comprend des modèles tels que `qwen2.5-0.5b`, `qwen3-0.6b` et `phi-4-mini` qui annoncent cette fonctionnalité. La disponibilité, les capacités et les tailles de téléchargement peuvent varier selon la variante et évoluer au gré des mises à jour du catalogue.

Vérifiez le modèle que vous prévoyez d’utiliser :

```bash
foundry model info qwen2.5-0.5b -o json
```

Recherchez `supportsToolCalling` et examinez la variante sélectionnée avant d’exécuter un exemple. Cet atelier utilise `qwen2.5-0.5b`; même un modèle compatible peut générer un appel d’outil inattendu ou choisir de ne pas en effectuer.

---

## Objectifs pédagogiques

À la fin de cet atelier, vous serez en mesure de :

- Expliquer le modèle d’appel d’outils et son importance pour les agents d’IA
- Définir des schémas d’outils au format d’appel de fonctions OpenAI
- Gérer le flux de conversation d’appel d’outils à plusieurs tours
- Exécuter des appels d’outils localement et renvoyer les résultats au modèle
- Choisir le modèle adapté aux scénarios d’appel d’outils

---

## Prérequis

| Exigence | Détails |
|-------------|---------|
| **CLI Foundry Local** | Installée et sur votre `PATH` ([Partie 1](part1-getting-started.md)) |
| **SDK Foundry Local** | Python, JavaScript ou C# SDK installé ([Partie 2](part2-foundry-local-sdk.md)) |
| **Un modèle prenant en charge l’appel d’outils** | qwen2.5-0.5b (sera téléchargé automatiquement) |

---

## Exercices

### Exercice 1 — Comprendre le flux d’appel d’outils

Avant d’écrire du code, étudiez ce diagramme de séquence :

![Diagramme de séquence d’appel d’outils](../../../images/tool-calling-sequence.svg)

**Observations clés:**

1. Vous définissez les outils à l’avance sous forme d’objets JSON Schema
2. La réponse du modèle contient `tool_calls` à la place d’un contenu ordinaire
3. Chaque appel d’outil possède un `id` unique auquel vous devez faire référence lors du renvoi des résultats
4. Le modèle voit tous les messages précédents *ainsi que* les résultats des outils lors de la génération de la réponse finale
5. Plusieurs appels d’outils peuvent être effectués dans une même réponse

> **Discussion:** Pourquoi le modèle renvoie-t-il des appels d’outils au lieu d’exécuter directement les fonctions ? Quels avantages en matière de sécurité cela procure-t-il ?

---

### Exercice 2 — Définir des schémas d’outils

Les outils sont définis au format standard d’appel de fonctions OpenAI. Chaque outil nécessite :

- **`type`**: Toujours `"function"`
- **`function.name`**: Un nom de fonction descriptif (par exemple `get_weather`)
- **`function.description`**: Une description claire — le modèle s’en sert pour décider quand appeler l’outil
- **`function.parameters`**: Un objet JSON Schema décrivant les arguments attendus

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **Bonnes pratiques pour les descriptions d’outils:**
> - Soyez précis : « Obtenir la météo actuelle pour une ville donnée » vaut mieux que « Obtenir la météo »
> - Décrivez clairement les paramètres : le modèle lit ces descriptions pour renseigner les valeurs appropriées
> - Indiquez les paramètres obligatoires et facultatifs — cela aide le modèle à décider ce qu’il doit demander

---

### Exercice 3 — Exécuter les exemples d’appel d’outils

Chaque exemple de langage définit deux outils (`get_weather` et `get_population`), envoie une question susceptible de déclencher l’utilisation d’un outil, exécute localement tout outil demandé, puis renvoie le résultat pour obtenir une réponse finale.

Les outils d’exemple renvoient des **données simulées**: la météo est codée en dur et les valeurs de population proviennent d’une petite table de recherche. Ils ne contactent pas de service météorologique et ne récupèrent pas d’informations en direct. Un modèle peut aussi choisir de ne pas utiliser d’outil, renvoyer une réponse vide ou fournir une réponse finale inexacte ; comparez donc sa réponse au résultat affiché par l’outil. Une demande de fonction affichée comme du texte ordinaire n’est pas un appel d’outil structuré et n’est pas exécutée par les exemples.

<details>
<summary><strong>🐍 Python</strong></summary>

**Prérequis:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Exécution:**
```bash
python foundry-local-tool-calling.py
```

> **Dépannage:** Sous Windows, si la redirection de la sortie génère `UnicodeEncodeError`, exécutez `$env:PYTHONIOENCODING = "utf-8"` dans PowerShell avant de lancer l’exemple.

**Résultat attendu:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Explication du code** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**Prérequis:**
```bash
cd javascript
npm install
```

**Exécution:**
```bash
node foundry-local-tool-calling.mjs
```

**Résultat attendu:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Explication du code** (`javascript/foundry-local-tool-calling.mjs`):

Le SDK Foundry Local charge le modèle et démarre le service local. L’exemple transmet `model.id` sous forme de `modelId` à une fonction auxiliaire, qui utilise le SDK OpenAI pour envoyer les messages et les définitions d’outils :

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Le reste de l’exemple vérifie `assistantMessage.tool_calls`, exécute chaque fonction locale demandée et renvoie les résultats au modèle. La sortie varie selon le modèle et l’exécution ; vérifiez la réponse finale par rapport au résultat de l’outil.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Prérequis:**
```bash
cd csharp
dotnet restore
```

**Exécution:**
```bash
dotnet run toolcall
```

**Résultat attendu:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Explication du code** (`csharp/ToolCalling.cs`):

C# utilise l’assistant `ChatTool.CreateFunctionTool` pour définir les outils :

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### Exercice 4 — Le flux de conversation d’appel d’outils

Il est essentiel de comprendre la structure des messages. Voici le flux complet, avec le tableau `messages` à chaque étape :

**Étape 1 — Requête initiale:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Étape 2 — Le modèle répond avec tool_calls (et non du contenu):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**Étape 3 — Vous ajoutez le message de l’assistant ET le résultat de l’outil:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**Étape 4 — Le modèle produit la réponse finale à partir du résultat de l’outil.**

> **Important:** Le `tool_call_id` dans le message de l’outil doit correspondre à celui de `id` de l’appel d’outil. C’est ainsi que le modèle associe les résultats aux demandes.

---

### Exercice 5 — Plusieurs appels d’outils

Un modèle peut demander plusieurs appels d’outils dans une seule réponse. Essayez de modifier le message de l’utilisateur pour déclencher plusieurs appels :

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

Le modèle peut renvoyer deux `tool_calls` — un pour `get_weather` et un pour `get_population`. L’exemple gère plusieurs appels en les parcourant dans une boucle, mais le modèle peut en choisir moins ou répondre directement.

> **À vous de jouer:** Modifiez le message de l’utilisateur et relancez l’exemple. Le modèle appelle-t-il les deux outils ?

---

### Exercice 6 — Ajouter votre propre outil

Étendez l’un des exemples en y ajoutant un outil. Par exemple, ajoutez un outil `get_time` :

1. Définissez le schéma de l’outil :
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. Ajoutez la logique d’exécution :
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Ajoutez l’outil au tableau `tools` et testez avec : « Quelle heure est-il à Tokyo ? »

> **Défi:** Ajoutez un outil qui effectue un calcul, par exemple un outil `convert_temperature` qui convertit les degrés Celsius en degrés Fahrenheit et inversement. Testez-le avec : « Convertis 100 °F en Celsius. »

---

### Exercice 7 — Comparer les clients locaux d’appel d’outils

Les exemples Python et JavaScript utilisent le SDK OpenAI avec le point de terminaison REST local de Foundry Local. Le SDK Foundry Local propose également une API de session native qui ne nécessite pas de client HTTP.

Comparez la boucle de requête et de résultat d’outil de l’exemple à l’exemple JavaScript de [Utiliser l’appel d’outils avec Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Dans les deux approches, votre application gère la fonction demandée et renvoie son résultat au modèle.

---

### Exercice 8 — Comprendre tool_choice

Le paramètre `tool_choice` indique comment le modèle doit utiliser les outils :

| Valeur | Comportement |
|-------|-----------|
| `"auto"` | Le modèle décide s’il doit appeler un outil (par défaut) |
| `"none"` | Le modèle n’appellera aucun outil, même si des outils sont fournis |
| `"required"` | Demander au moins un appel d’outil (au mieux) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Demander l’outil nommé (au mieux) |

Essayez chaque option dans l’exemple Python :

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Remarque:** La prise en charge varie selon le modèle. Les options `"required"` et de fonction nommée sont des demandes au mieux ; vérifiez donc toujours la présence d’appels d’outils dans la réponse avant de la traiter.

---

## Pièges courants

| Problème | Solution |
|---------|----------|
| Le modèle n’appelle jamais les outils | Vérifiez que le modèle prend en charge l’appel d’outils et essayez une invite qui nécessite l’un des outils définis. |
| `tool_call_id` non concordance | Utilisez toujours le `id` de la réponse à l’appel d’outil, et non une valeur codée en dur |
| Le modèle renvoie un JSON mal formé dans `arguments` | Les petits modèles produisent parfois un JSON non valide. Encadrez `JSON.parse()` dans un bloc try/catch |
| Le modèle appelle un outil inexistant | Ajoutez un gestionnaire par défaut dans votre fonction `execute_tool` function |
| Boucle infinie d’appels d’outils | Définissez un nombre maximal de tours (par exemple 5) pour éviter les boucles incontrôlées |

---

## Points clés à retenir

1. **L’appel d’outils** permet aux modèles de demander l’exécution d’une fonction au lieu de deviner les réponses
2. Le modèle **n’exécute jamais de code**; votre application décide ce qui doit être exécuté
3. Les outils sont définis sous forme d’objets **JSON Schema** conformes au format d’appel de fonctions OpenAI
4. La conversation suit un **modèle à plusieurs tours**: utilisateur, puis assistant (tool_calls), puis outil (résultats), puis assistant (réponse finale)
5. Vérifiez toujours que le **modèle et la variante choisis prennent en charge l’appel d’outils**.
6. Utilisez un point de terminaison local compatible avec OpenAI ou l’API de session native du SDK pour envoyer des requêtes d’appel d’outils

---

Passez à la [Partie 12 : Créer une interface Web pour Zava Creative Writer](part12-zava-ui.md) pour ajouter une interface côté navigateur au pipeline multi-agent avec diffusion en continu en temps réel.

---

[← Partie 10 : Modèles personnalisés](part10-custom-models.md) | [Partie 12 : Interface de Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->