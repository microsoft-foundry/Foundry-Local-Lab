# Problèmes connus — Atelier Foundry Local

Problèmes rencontrés lors de la création et des tests de cet atelier sur un **Snapdragon X Elite (ARM64)** appareil fonctionnant sous Windows, avec Foundry Local SDK v0.9.0, CLI v0.8.117 et .NET SDK 10.0.

> **Dernière validation matérielle:** 2026-03-11. Ces rapports décrivent les versions répertoriées ci-dessous, qui ne correspondent pas nécessairement au SDK actuel. Ils n’ont pas encore été revalidés sur du matériel Snapdragon après la migration du SDK. Les exemples JavaScript actuels utilisent le SDK 2.5.0.

Sous Windows, exécutez `.\validate-npu-workaround.ps1` depuis la racine du dépôt pour compiler et tester les exemples C# Les exemples peuvent télécharger des modèles. Le script consigne tout indicateur de journal lié au NPU, mais ces indicateurs seuls ne prouvent pas sur quel matériel l’inférence a été exécutée.

---

## 1. Le processeur Snapdragon X Elite n’est pas reconnu par ONNX Runtime

**Statut:** Signalement historique en amont [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) a été fermé ; le comportement actuel n’a pas été revalidé
**Gravité:** Avertissement (non bloquant)
**Composant:** ONNX Runtime / cpuinfo
**Reproduction historique:** À chaque démarrage du service Foundry Local sur l’appareil Snapdragon X Elite testé

Avec le SDK précédent, chaque démarrage du service Foundry Local émettait deux avertissements :

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Impact historique:** L’inférence fonctionnait malgré les avertissements. La combinaison actuelle du SDK et de l’appareil n’a pas été vérifiée.

**Comportement attendu:** Le Snapdragon X Elite devrait être reconnu comme processeur ARM64 pris en charge, sans émettre de messages de niveau erreur.

---

## 2. NullReferenceException de SingleAgent lors du premier lancement

**Statut:** Signalement historique en amont [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) a été fermé ; le comportement actuel n’a pas été revalidé
**Gravité:** Critique (plantage)
**Composant:** Foundry Local C# SDK + Microsoft Agent Framework
**Reproduction historique:** Avec les versions indiquées ci-dessous, `dotnet run agent` a planté immédiatement après le chargement du modèle.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Contexte:** Dans la version historique, la ligne 37 appelait `model.IsCachedAsync(default)`. Le plantage s’est produit lors du premier lancement après l’arrêt du service. Les lancements suivants avec le même code ont réussi. Les commandes de l’exemple et de la CLI ont depuis changé ; la version actuelle doit encore être validée sur du matériel.

**Impact:** Intermittent — laisse penser à une condition de concurrence dans l’initialisation du service ou la requête du catalogue du SDK. L’appel `GetModelAsync()` peut renvoyer un résultat avant que le service soit entièrement prêt.

**Comportement attendu:** `GetModelAsync()` devrait soit attendre que le service soit prêt, soit renvoyer un message d’erreur clair si l’initialisation du service n’est pas terminée.

---

## 3. SDK C# nécessitant un RuntimeIdentifier explicite

**Statut:** Signalement historique en amont [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) a été fermé. Sous Windows x64, une copie de l’exemple utilisant le SDK 2.5.0 a été compilée et a exécuté une conversation avec un modèle en cache sans RID explicite. ARM64 et macOS restent non vérifiés.
**Gravité:** Lacune dans la documentation
**Composant:** `Microsoft.AI.Foundry.Local` Package NuGet
**Reproduction historique:** Créez un projet .NET 8+ sans `<RuntimeIdentifier>` dans le `.csproj`

Échec de la compilation avec :

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Contexte historique:** Le SDK précédent fournissait des binaires natifs et nécessitait la résolution des ressources propres à la plateforme. La vérification sous Windows x64 ci-dessus ne permet pas d’établir si la même solution de contournement est nécessaire sur d’autres plateformes ou avec d’autres versions du SDK.

Ce point est documenté sur MS Learn ([Comment utiliser les complétions de chat natives](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), où les instructions d’exécution montrent :

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Cependant, les utilisateurs doivent penser à ajouter l’indicateur `-r` à chaque fois, ce qu’il est facile d’oublier.

**Solution de contournement:** Ajoutez une solution de repli avec détection automatique à votre `.csproj` afin que `dotnet run` fonctionne sans aucun indicateur :

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` est une propriété MSBuild intégrée qui se résout automatiquement en RID de la machine hôte. Les projets de test du SDK lui-même utilisent déjà cette méthode. Les indicateurs `-r` explicites restent pris en compte lorsqu’ils sont fournis.

> **Remarque:** L’atelier `.csproj` inclut cette solution de repli afin que `dotnet run` fonctionne immédiatement sur n’importe quelle plateforme.

**Comportement attendu:** Le `.csproj` modèle de la documentation MS Learn devrait inclure cette détection automatique afin que les utilisateurs n’aient pas à penser à l’indicateur `-r` .

---

## 4. Whisper JavaScript — la transcription audio renvoie une sortie/binaire vide

**Statut:** La sortie binaire historique vide/ne s’est pas reproduite sous Windows x64 avec le SDK JavaScript 1.2.4 et un `whisper-tiny`en cache ; un autre fichier WAV court a produit du texte avec quelques erreurs de reconnaissance et a indiqué une durée nulle pour un enregistrement de 23,4 secondes. Une `AudioSession` vérification avec le SDK 2.5.0 sur un fichier court a également renvoyé du texte, mais a mal reconnu des noms de produits et n’a renvoyé aucune durée. Le fichier historique d’origine reste non vérifié.
**Gravité:** Majeure
**Composant:** Implémentation JavaScript de Whisper (`foundry-local-whisper.mjs`) / `AudioSession`
**Reproduction historique:** Avec le SDK JavaScript v0.9.x, `node foundry-local-whisper.mjs` renvoyait une sortie vide ou binaire au lieu d’une transcription textuelle.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

À l’origine, seul le 5e fichier audio renvoyait une sortie vide ; à partir de la version v0.9.x, les 5 fichiers renvoyaient un seul octet (`\ufffd`) au lieu du texte transcrit. Lors de la vérification ultérieure sur x64, `zava-customer-inquiry.wav` a produit une transcription non vide sans caractères de remplacement, bien que les noms de produits aient été mal reconnus. Le fichier historique `zava-product-description.wav` n’est pas présent dans les fixtures actuelles.

**Comportement attendu:** `AudioSession` devrait renvoyer une transcription textuelle exploitable. Comparez les noms et autres détails avec l’enregistrement ; la précision peut varier selon les modèles et les pistes.

---

## 5. Framework cible historique du SDK C# 0.9.0

**Statut:** Observation historique du SDK 0.9.0 ; signalement associé en amont [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) a été fermé
**Gravité:** Lacune dans la documentation
**Composant:** `Microsoft.AI.Foundry.Local` Package NuGet v0.9.0
**Commande d’installation:** `dotnet add package Microsoft.AI.Foundry.Local`

Le package NuGet ne fournit qu’un seul framework cible :

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Aucun `net9.0` ni `net10.0` TFM n’est inclus. En revanche, le package compagnon `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) fournit `net8.0`, `net9.0`, `net10.0`, `net472`, et `netstandard2.0`.

### Tests de compatibilité

| Framework cible | Compilation | Exécution | Remarques |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Officiellement pris en charge |
| net9.0 | ✅ | ✅ | Se compile grâce à la compatibilité ascendante — utilisé dans les exemples de l’atelier |
| net10.0 | ✅ | ✅ | Se compile et s’exécute grâce à la compatibilité ascendante avec le runtime .NET 10.0.3 |

L’assembly net8.0 se charge sur les runtimes plus récents grâce au mécanisme de compatibilité ascendante de .NET, ce qui permet à la compilation de réussir. Toutefois, cela n’est ni documenté ni testé par l’équipe du SDK.

Le package SDK 2.5.0 installé contient `net8.0`, `net9.0` et `netstandard2.0` des assemblies. L’atelier cible .NET 10 ; les trois projets ont été compilés sous Windows x64, mais le comportement d’exécution actuel sur l’appareil ARM64 historique n’a pas été revalidé. Le tableau ne répertorie que les tests antérieurs.

---

## Détails de l’environnement

| Composant | Version |
|-----------|---------|
| Système d’exploitation | Windows 11 ARM64 |
| Matériel | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| SDK C OpenAI# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->