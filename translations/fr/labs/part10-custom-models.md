![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partie 10 : utiliser des modèles personnalisés ou Hugging Face avec Foundry Local

> **Objectif:** Découvrir comment compiler un modèle Hugging Face compatible au format ONNX, l’enregistrer avec Foundry Local et utiliser l’interface CLI ainsi qu’une API compatible avec OpenAI.

## Présentation

Foundry Local est fourni avec un catalogue de modèles précompilés, mais vous n’êtes pas limité à cette liste. Certains modèles de langage disponibles sur [Hugging Face](https://huggingface.co/) ou stockés localement au format PyTorch / Safetensors peuvent être convertis en modèles compatibles avec ONNX Runtime GenAI. La prise en charge dépend de l’architecture du modèle, des outils de conversion et du matériel cible.

Les exercices ci-dessous explorent le **ONNX Runtime GenAI Model Builder**. Microsoft documente également [Olive pour la compilation de modèles](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) et recommande de consulter les recettes actuelles propres à chaque modèle. Les commandes de conversion et les architectures prises en charge peuvent changer d’une version à l’autre.

Ce TP utilise **Qwen/Qwen3-0.6B** de Hugging Face comme exemple. Cet exemple nécessite le téléchargement d’un modèle et n’a pas été revalidé avec toutes les versions actuelles du Model Builder. Si la conversion échoue, consultez le [guide de compilation actuel de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) et la recette du modèle avant de continuer.

---

## Objectifs pédagogiques

À la fin de ce TP, vous serez en mesure de :

- Expliquer l’intérêt de compiler des modèles personnalisés et les situations où cela peut être nécessaire
- Installer l’ONNX Runtime GenAI Model Builder
- Compiler un modèle Hugging Face au format ONNX optimisé à l’aide d’une seule commande
- Comprendre les principaux paramètres de compilation (fournisseur d’exécution, précision)
- Créer des métadonnées de modèle pour la découverte du cache du SDK
- Enregistrer un modèle compilé compatible avec l’interface CLI de Foundry Local
- Exécuter des inférences avec le modèle personnalisé à l’aide de l’interface CLI, de l’API REST et du SDK OpenAI

---

## Prérequis

| Prérequis | Détails |
|-------------|---------|
| **Interface CLI Foundry Local** | Installée et disponible sur votre `PATH` ([Partie 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Plage de versions de Python prise en charge par l’atelier ; le Model Builder a également ses propres exigences de version |
| **pip** | Gestionnaire de paquets Python |
| **Espace disque** | Au moins 5 Go d’espace libre pour les fichiers du modèle source et du modèle compilé |
| **Compte Hugging Face** | Pour certains modèles, vous devez accepter une licence avant le téléchargement. Qwen3-0.6B utilise la licence Apache 2.0 et est disponible gratuitement. |

---

## Configuration de l’environnement

La compilation de modèles nécessite plusieurs paquets Python volumineux (PyTorch, ONNX Runtime GenAI, Transformers). Créez un environnement virtuel dédié afin qu’ils n’interfèrent pas avec votre installation système de Python ou d’autres projets.

```bash
# From the repository root
python -m venv .venv
```

Activez l’environnement :

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Mettez pip à niveau pour éviter les problèmes de résolution des dépendances :

```bash
python -m pip install --upgrade pip
```

> **Conseil:** Si vous disposez déjà d’un `.venv` issu des TP précédents, vous pouvez le réutiliser. Veillez simplement à l’activer avant de continuer.

---

## Concept : le pipeline de compilation

Foundry Local nécessite des modèles au format ONNX avec une configuration ONNX Runtime GenAI. La plupart des modèles open source sur Hugging Face sont distribués sous forme de poids PyTorch ou Safetensors ; une étape de conversion est donc nécessaire.

![Pipeline de compilation d’un modèle personnalisé](../../../images/custom-model-pipeline.svg)

### Que fait le Model Builder ?

1. **Télécharge** le modèle source depuis Hugging Face (ou le lit depuis un chemin local).
2. **Convertit** les poids PyTorch / ou Safetensors au format ONNX.
3. **Quantifie** le modèle avec une précision réduite (par exemple, int4) pour réduire l’utilisation de la mémoire et améliorer le débit.
4. **Génère** la configuration ONNX Runtime GenAI (`genai_config.json`), le modèle de conversation (`chat_template.jinja`)et tous les fichiers du tokenizer afin que Foundry Local puisse charger et servir le modèle.

### ONNX Runtime GenAI Model Builder ou Microsoft Olive

Vous pouvez trouver des références à **Microsoft Olive** comme outil alternatif d’optimisation de modèles. Les deux outils peuvent produire des modèles ONNX, mais ils ont des objectifs et des compromis différents :

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Paquet** | `onnxruntime-genai` | `olive-ai` |
| **Objectif principal** | Convertir et quantifier des modèles d’IA générative pour l’inférence avec ONNX Runtime GenAI | Cadre d’optimisation de modèles de bout en bout prenant en charge de nombreux backends et matériels cibles |
| **Facilité d’utilisation** | Une seule commande : conversion et quantification en une étape | Basé sur des workflows : pipelines configurables à plusieurs étapes avec YAML/JSON |
| **Format de sortie** | Format ONNX Runtime GenAI | ONNX générique, ONNX Runtime GenAI ou d’autres formats selon le workflow |
| **Matériel cible** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN et autres |
| **Options de quantification** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, ainsi que des optimisations de graphe et un réglage couche par couche |
| **Portée des modèles** | Modèles d’IA générative (LLM, SLM) | Tout modèle convertible en ONNX (vision, NLP, audio, multimodal) |
| **Idéal pour** | Compiler rapidement un seul modèle pour l’inférence locale | Pipelines de production nécessitant un contrôle précis de l’optimisation |
| **Empreinte des dépendances** | Modérée (PyTorch, Transformers, ONNX Runtime) | Plus importante (ajoute le framework Olive et des extras facultatifs selon le workflow) |
| **Intégration à Foundry Local** | Nécessite des ressources compatibles et un enregistrement | Dépend de la recette sélectionnée et du format de sortie |

> **Remarque:** La sortie du Model Builder et la prise en charge du matériel varient selon la version et le modèle. Le [guide de compilation de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) actuel utilise Olive ; consultez-le ainsi que la [documentation Olive](https://microsoft.github.io/Olive/) pour connaître la méthode de conversion à jour. Le dépôt de recettes lié depuis le guide de compilation était indisponible lors de la vérification.

> **Remarque:** La conversion de Qwen3 et son enregistrement ultérieur dans ce TP n’ont pas été revalidés de bout en bout avec les outils actuels. En cas d’échec, utilisez le guide de compilation actuel de Foundry Local et la recette prise en charge qui y est indiquée.

---

## Exercices pratiques

### Exercice 1 : installer l’ONNX Runtime GenAI Model Builder

Installez le paquet ONNX Runtime GenAI, qui comprend l’outil Model Builder :

```bash
pip install onnxruntime-genai
```

Vérifiez l’installation en contrôlant que le Model Builder est disponible :

```bash
python -m onnxruntime_genai.models.builder --help
```

L’aide affichée doit répertorier des paramètres tels que `-m` (nom du modèle), `-o` (chemin de sortie), `-p` (précision)et `-e` (fournisseur d’exécution).

> **Remarque:** Le Model Builder dépend de PyTorch, Transformers, ONNX IR et d’autres paquets. Le paquet `onnxruntime-genai` à lui seul risque de ne pas installer les dépendances du Model Builder. Si la commande d’aide signale un module manquant, installez les dépendances requises depuis votre source de paquets approuvée, puis réessayez.

Téléchargez uniquement des modèles depuis des sources fiables et vérifiez leurs licences. L’option `hf_remote=true` du Model Builder autorise l’exécution du code fourni par le modèle ; laissez-la désactivée à moins d’avoir examiné ce code et de lui faire confiance. Consultez la [documentation du Model Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Exercice 2 : compiler Qwen3-0.6B pour le CPU

Exécutez la commande suivante pour télécharger le modèle Qwen3-0.6B depuis Hugging Face et le compiler pour l’inférence sur CPU avec une quantification int4 :

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### Rôle de chaque paramètre

| Paramètre | Rôle | Valeur utilisée |
|-----------|---------|------------|
| `-m` | ID du modèle Hugging Face ou chemin d’un répertoire local | `Qwen/Qwen3-0.6B` |
| `-o` | Répertoire où le modèle ONNX compilé sera enregistré | `models/qwen3` |
| `-p` | Précision de quantification appliquée pendant la compilation | `int4` |
| `-e` | Fournisseur d’exécution ONNX Runtime (matériel cible) | `cpu` |
| `--extra_options hf_token=false` | Ignore l’authentification Hugging Face (convient aux modèles publics) | `hf_token=false` |

La durée de compilation et l’utilisation de la mémoire dépendent du matériel, du modèle et de la version du Model Builder.

Une fois la commande terminée, vous devriez voir un répertoire `models/qwen3` contenant les fichiers du modèle compilé. Vérifiez la sortie :

```bash
ls models/qwen3
```

Vérifiez la présence de `genai_config.json`, des ressources du modèle ONNX et de la configuration du tokenizer. Les noms et les fichiers associés peuvent varier selon le modèle et la version du Model Builder.

---

### Exercice 3 : compiler pour le GPU (Facultatif)

Si vous disposez d’un GPU NVIDIA compatible CUDA, vous pouvez compiler une variante optimisée pour GPU afin d’accélérer l’inférence :

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Remarque:** La compilation pour GPU nécessite `onnxruntime-gpu` et une installation CUDA fonctionnelle. Si ces éléments sont absents, le Model Builder signalera une erreur. Vous pouvez ignorer cet exercice et poursuivre avec la variante CPU.

#### Référence de compilation spécifique au matériel

| Cible | Fournisseur d’exécution (`-e`) | Précision recommandée (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU NVIDIA | `cuda` | `fp16` ou `int4` |
| DirectML (GPU Windows) | `dml` | `fp16` ou `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Compromis liés à la précision

| Précision | Taille | Considérations |
|-----------|------|----------------|
| `fp32` | Plus grande | Référence ; comparez les résultats sur votre matériel |
| `fp16` | Plus petite que fp32 | Souvent adaptée au matériel GPU pris en charge |
| `int8` | Poids plus petits | Mesurez la qualité et la vitesse pour votre modèle |
| `int4` | Poids plus petits | Mesurez la qualité et la vitesse pour votre modèle |

La quantification peut avoir des effets différents sur la qualité et les performances selon les modèles et les appareils. Évaluez les options prises en charge par votre modèle et votre fournisseur d’exécution.

Pour les configurations CUDA prises en charge, le Model Builder expose également `--extra_options use_cuda_bf16=true` pour les types d’entrée et de sortie BF16. Consultez la [référence du Model Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) pour connaître les contraintes liées au modèle et à la version ; BF16 ne remplace pas universellement les valeurs `-p` ci-dessus.

---

### Exercice 4 : examiner la configuration du modèle

Le répertoire compilé doit contenir `genai_config.json` ainsi que les fichiers du tokenizer et du modèle de conversation. Les fichiers exacts et le format du modèle de conversation dépendent du modèle et de l’outil de conversion. Consultez le [guide de compilation actuel](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) si la sortie est différente.

#### Étape 1 : examiner la sortie compilée

Affichez le contenu du répertoire du modèle compilé :

```bash
ls models/qwen3
```

Vérifiez la présence des ressources ONNX générées, de `genai_config.json`et des fichiers du tokenizer. Il se peut qu’aucun fichier de modèle de conversation distinct ne soit présent.

#### Étape 2 : créer des métadonnées pour la découverte du cache du SDK

Le guide de compilation actuel utilise un fichier `inference_model.json` pour nommer un modèle compilé afin de permettre sa découverte dans le cache du SDK. Créez un script Python nommé `generate_model_metadata.py` **à la racine du dépôt**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

Exécutez le script depuis la racine du dépôt :

```bash
python generate_model_metadata.py
```

Le champ `Name` identifie le modèle compilé pour l’exemple de cache du SDK. L’enregistrement CLI de l’exercice 6 utilise également ce nom unique pour éviter de le confondre avec le modèle `qwen3-0.6b` du catalogue.

#### Étape 3 : vérifier la configuration

Ouvrez `models/qwen3/inference_model.json` et vérifiez qu’il contient le champ `Name` . Les fichiers du tokenizer et du modèle de conversation sont séparés de ces métadonnées.

---

### Exercice 5 : vérifier la structure du répertoire du modèle

Le Model Builder place tous les fichiers compilés directement dans le répertoire de sortie que vous avez indiqué. Vérifiez que la structure finale est correcte :

```bash
ls models/qwen3
```

Le répertoire peut contenir des fichiers comme ceux-ci ; les noms et les ressources associées dépendent du Model Builder et du modèle :

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

L’interface CLI nécessite un répertoire compatible contenant `genai_config.json` et les ressources de son modèle.

---

### Exercice 6 : enregistrer le modèle avec l’interface CLI

Enregistrez le dossier compilé en utilisant un ID de modèle distinct. L’enregistrement fait référence aux fichiers existants ; il ne les copie pas dans le cache :

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Examinez le modèle enregistré :

```bash
foundry model info qwen3-workshop:1
```

Conservez le répertoire compilé en place tant que l’enregistrement est utilisé. `foundry cache cd` modifie le répertoire du cache ; cette commande n’enregistre pas de modèle.

---

### Exercice 7 : exécuter le modèle personnalisé avec l’interface CLI

Démarrez une session de chat interactive avec l’ID du modèle que vous avez enregistré :

```bash
foundry run qwen3-workshop:1 --verbose
```

L’ `--verbose` indicateur affiche des informations de diagnostic supplémentaires, utiles lorsque vous testez un modèle personnalisé pour la première fois. Si le modèle se charge correctement, une invite interactive s’affiche. Essayez quelques messages :

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Saisissez `exit` ou appuyez sur `Ctrl+C` pour terminer la session.

> **Dépannage:** Si le modèle ne se charge pas, vérifiez les points suivants :
> - Le fichier `genai_config.json` a été généré par le générateur de modèles.
> - Le dossier compilé se trouve toujours à l’emplacement transmis à `foundry model register`.
> - Les fichiers du modèle ONNX se trouvent dans le bon répertoire.
> - Vous disposez de suffisamment de RAM pour le modèle, l’environnement d’exécution et le fournisseur d’exécution sélectionné.
> - Si le modèle émet des balises `<think>...</think>` , consultez sa documentation et son modèle de conversation pour connaître les paramètres de réflexion pris en charge.

---

### Exercice 8 : interroger le modèle personnalisé via l’API REST

Si vous avez quitté la session interactive de l’exercice 7, il se peut que le modèle ne soit plus chargé. Démarrez le service Foundry Local et chargez d’abord le modèle :

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Vérifiez sur quel port le service fonctionne :

```bash
foundry server status
```

Envoyez ensuite une requête ((remplacez `5273` par votre port réel si celui-ci est différent)):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Remarque pour Windows:** La commande `curl` ci-dessus utilise une syntaxe bash. Sous Windows, utilisez plutôt l’applet de commande PowerShell `Invoke-RestMethod` ci-dessous.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### Exercice 9 : utiliser le modèle personnalisé avec le SDK OpenAI

Vous pouvez vous connecter à votre modèle personnalisé en utilisant exactement le même code du SDK OpenAI que pour les modèles intégrés ((voir [la partie 3](part3-sdk-and-apis.md))). La seule différence concerne le nom du modèle.

Dans chaque exemple, remplacez `5273` par le port indiqué par `foundry server status` dans l’exercice 8. Laissez le service en cours d’exécution et le modèle enregistré chargé pendant l’envoi de la requête.

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **Point important:** Les modèles enregistrés compatibles utilisent la même API locale. Les fonctionnalités et les paramètres de requête pris en charge peuvent varier d’un modèle à l’autre.

---

### Exercice 10 : tester le modèle personnalisé avec le SDK Foundry Local

L’enregistrement via l’interface de ligne de commande et un catalogue de modèles géré par le SDK sont deux moyens distincts de trouver un modèle personnalisé. Pour découvrir l’inférence gérée par le SDK, consultez les exemples Python, JavaScript ou C# du [guide de compilation actuel](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Définissez le répertoire de cache des modèles du SDK sur le **répertoire parent** de votre répertoire de modèle compilé, sélectionnez `qwen3-workshop:1` parmi les modèles mis en cache, puis déchargez-le après utilisation. Les exemples du guide utilisent un autre nom et un autre chemin de modèle : adaptez-les tous deux à cet exercice. La découverte dans le cache du SDK et la conversion de Qwen3 n’ont pas été revalidées de bout en bout pour cet atelier.

---

## Choisir un modèle à compiler

Qwen3-0.6B sert d’exemple de référence dans cet atelier, car il est compact, rapide à compiler et disponible gratuitement sous licence Apache 2.0. Vous pouvez toutefois compiler de nombreux autres modèles. Voici quelques suggestions :

| Modèle | ID Hugging Face | Paramètres | Licence | Remarques |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0,6B | Apache 2.0 | Très compact, compilation rapide, idéal pour les tests |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1,7B | Apache 2.0 | Meilleure qualité, compilation toujours rapide |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Excellente qualité, nécessite davantage de RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | L’acceptation de la licence sur Hugging Face est requise |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Haute qualité, téléchargement plus volumineux et compilation plus longue |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3,8B | MIT | Déjà présent dans le catalogue Foundry Local (utile pour la comparaison) |

> **Rappel concernant les licences:** Vérifiez toujours la licence du modèle sur Hugging Face avant de l’utiliser. Certains modèles, (comme Llama,) nécessitent que vous acceptiez un contrat de licence et que vous vous authentifiiez auprès de `huggingface-cli login` avant le téléchargement.

---

## Concepts : quand utiliser des modèles personnalisés

| Scénario | Pourquoi compiler votre propre modèle ? |
|----------|----------------------|
| **Un modèle dont vous avez besoin ne figure pas dans le catalogue** | Le catalogue Foundry Local est sélectionné avec soin. Si le modèle souhaité n’y figure pas, compilez-le vous-même. |
| **Modèles affinés** | Si vous avez affiné un modèle sur des données propres à un domaine, vous devez compiler vos propres poids. |
| **Exigences spécifiques de quantification** | Vous pouvez souhaiter une précision ou une stratégie de quantification différente de celle définie par défaut dans le catalogue. |
| **Nouvelles versions de modèles** | Lorsqu’un nouveau modèle est publié sur Hugging Face, il se peut qu’il ne figure pas encore dans le catalogue Foundry Local. Le compiler vous-même vous permet d’y accéder immédiatement. |
| **Recherche et expérimentation** | Essayer localement différentes architectures, tailles ou configurations de modèles avant d’arrêter un choix pour la production. |

---

## Résumé

Dans cet atelier, vous avez appris à :

| Étape | Ce que vous avez fait |
|------|-------------|
| 1 | Installer le générateur de modèles ONNX Runtime GenAI |
| 2 | Compiler `Qwen/Qwen3-0.6B` depuis Hugging Face en un modèle ONNX optimisé |
| 3 | Créer des métadonnées de modèle pour la découverte dans le cache du SDK |
| 4 | Enregistrer le modèle compilé à l’aide de l’interface de ligne de commande |
| 5 | Lancer une conversation interactive avec le modèle personnalisé via l’interface de ligne de commande |
| 6 | Interroger le modèle via l’API REST compatible avec OpenAI |
| 7 | Se connecter depuis Python, JavaScript et C# à l’aide du SDK OpenAI |
| 8 | Explorer les exemples actuels du SDK pour les modèles personnalisés |

Les modèles compatibles nécessitent une architecture prise en charge, des ressources ONNX Runtime GenAI et une configuration appropriée. L’API compatible avec OpenAI permet aux clients d’utiliser un modèle enregistré via le service local.

---

## Points clés à retenir

| Concept | Détail |
|---------|--------|
| Générateur de modèles ONNX Runtime GenAI | Convertit les modèles Hugging Face au format ONNX avec quantification en une seule commande |
| Format ONNX | Foundry Local nécessite des modèles ONNX avec une configuration ONNX Runtime GenAI |
| Modèles de conversation | Le tokenizer et le modèle de conversation du modèle décrivent la mise en forme des invites |
| Cibles matérielles | Compiler pour processeur, GPU NVIDIA (CUDA), DirectML (GPU Windows)ou WebGPU, selon votre matériel |
| Quantification | Une précision inférieure (int4) réduit la taille et améliore la vitesse au prix d’une certaine précision ; fp16 conserve une haute qualité sur les GPU |
| Compatibilité de l’API | Les modèles personnalisés utilisent la même API compatible avec OpenAI que les modèles intégrés |
| SDK Foundry Local | Configurez le cache ou le catalogue local du SDK pour découvrir un modèle personnalisé |

---

## Pour aller plus loin

| Ressource | Lien |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Guide des modèles personnalisés Foundry Local | [Compiler des modèles pour Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Famille de modèles Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Documentation Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Étapes suivantes

Passez à [la partie 11 : appel d’outils avec des modèles locaux](part11-tool-calling.md) pour apprendre à permettre à vos modèles locaux d’appeler des fonctions externes.

[← Partie 9 : transcription vocale avec Whisper](part9-whisper-voice-transcription.md) | [Partie 11 : appel d’outils →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->