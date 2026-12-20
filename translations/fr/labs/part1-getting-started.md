# Partie 1 : Premiers pas avec Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Qu’est-ce que Foundry Local ?

[Foundry Local](https://foundrylocal.ai) vous permet d’exécuter des modèles d’IA **directement sur votre ordinateur**, sans abonnement Azure. Une connexion Internet est nécessaire pour télécharger initialement les modèles et les fournisseurs d’exécution ; après la configuration, l’inférence s’exécute localement. Foundry Local :

- **Télécharge et exécute des modèles localement** avec une optimisation automatique pour le matériel (GPU, CPU ou NPU)
- **Fournit une API compatible avec OpenAI** pour que vous puissiez utiliser des SDK et des outils familiers
- **Ne nécessite aucun abonnement Azure** ni inscription : installez-le et commencez à développer

Imaginez que vous disposiez de votre propre IA privée, exécutée entièrement sur votre machine.

## Objectifs d’apprentissage

À la fin de ce laboratoire, vous saurez :

- Installer l’interface CLI de Foundry Local sur votre système d’exploitation
- Comprendre ce que sont les alias de modèle et comment ils fonctionnent
- Télécharger et exécuter votre premier modèle d’IA local
- Envoyer un message de discussion à un modèle local depuis la ligne de commande
- Comprendre la différence entre les modèles d’IA locaux et ceux hébergés dans le cloud

---

## Prérequis

### Configuration système requise

| Exigence | Minimum | Recommandé |
|-------------|---------|-------------|
| **RAM** | Variable selon le modèle | 8 Go ou plus pour les exemples de l’atelier |
| **Espace disque** | Variable selon le modèle et le fournisseur d’exécution | 10 Go d’espace libre pour les téléchargements de l’atelier |
| **CPU / GPU / NPU** | Un appareil et un fournisseur d’exécution pris en charge | Consultez les recommandations relatives au [matériel](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) de votre appareil |
| **Système d’exploitation** | Windows, macOS sur Apple silicon ou Linux pris en charge | Consultez les [informations sur les plateformes](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Remarque:** Un alias sélectionne une variante disponible pour votre matériel. Les fournisseurs d’exécution CPU, GPU et NPU disponibles dépendent de votre appareil, de vos pilotes et du modèle.

### Installer l’interface CLI de Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Consultez les [versions de Foundry Local](https://github.com/microsoft/Foundry-Local/releases) pour connaître les packages Linux disponibles et la configuration requise pour les plateformes.

Vérifiez l’installation :
```bash
foundry --version
```

---

## Exercices pratiques

### Exercice 1 : Explorer les modèles disponibles

Foundry Local comprend un catalogue de modèles open source préoptimisés. Affichez la liste :

```bash
foundry model list
```

Le catalogue comprend des modèles de discussion tels que `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` et `qwen3-0.6b`, ainsi que des modèles vocaux tels que `whisper-base` et `whisper-large-v3-turbo`. La disponibilité, la taille du téléchargement et les fonctionnalités prises en charge varient selon la variante du modèle. Utilisez `foundry model info <alias>` et `foundry model list --variants` pour consulter le catalogue actuel.

> **Qu’est-ce qu’un alias de modèle?** Un alias tel que `phi-3.5-mini` est un nom de modèle court. Foundry Local sélectionne une variante disponible pour votre matériel ; indiquez un ID de variante si vous avez besoin d’un appareil particulier.

### Exercice 2 : Exécuter votre premier modèle

Téléchargez un modèle et commencez à discuter avec lui de manière interactive :

```bash
foundry run phi-3.5-mini
```

La première fois que vous exécutez cette commande, Foundry Local va :
1. Détecter votre matériel
2. Télécharger la variante de modèle optimale (cela peut prendre quelques minutes)
3. Charger le modèle en mémoire
4. Démarrer une session de discussion interactive

Essayez de lui poser quelques questions :
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Saisissez `exit` ou appuyez sur `Ctrl+C` pour quitter.

### Exercice 3 : Pré-télécharger un modèle

Si vous souhaitez télécharger un modèle sans démarrer de discussion :

```bash
foundry model download phi-3.5-mini
```

Vérifiez quels modèles sont déjà téléchargés sur votre machine :

```bash
foundry cache list
```

### Exercice 4 : Comprendre l’architecture

Le SDK peut exécuter l’inférence dans votre application ou exposer un service HTTP facultatif **local** avec une API REST compatible avec OpenAI. Pour les exemples de cet atelier qui utilisent un service :

1. Démarrez le service local lorsque votre client a besoin d’un accès HTTP.
2. Découvrez son point de terminaison au lieu de supposer un port. Utilisez `foundry server status` pour le service CLI ou les informations de point de terminaison du SDK pour un service géré par le SDK.
3. Utilisez une bibliothèque cliente compatible pour envoyer des requêtes à ce point de terminaison.

![Architecture de Foundry Local](../../../translated_images/fr/part1-architecture.f6887b84d23f9e1d.webp)

> **Important:** Un service local peut utiliser un port dynamique ou un port configuré. Vérifiez son point de terminaison actuel avant d’envoyer des requêtes ; ne supposez pas que le port indiqué dans un exemple correspond à celui de votre machine.

---

## Points clés à retenir

| Concept | Ce que vous avez appris |
|---------|------------------|
| IA sur l’appareil | L’inférence s’exécute sur votre appareil ; les téléchargements initiaux du modèle et du fournisseur nécessitent un accès à Internet |
| Alias de modèle | Les alias comme `phi-3.5-mini` sélectionnent automatiquement la variante la mieux adaptée à votre matériel |
| Ports de service | Vérifiez le point de terminaison du service au lieu de supposer un port |
| CLI et SDK | Utilisez l’interface CLI (`foundry run`) ou le SDK ; le service HTTP du SDK est facultatif |

---

## Étapes suivantes

Poursuivez avec [Partie 2 : Exploration approfondie du SDK Foundry Local](part2-foundry-local-sdk.md) pour maîtriser l’API du SDK et gérer les modèles, les services et la mise en cache par programmation.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->