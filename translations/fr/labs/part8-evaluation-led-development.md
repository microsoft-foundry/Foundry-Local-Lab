![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partie 8 : Développement guidé par l’évaluation avec Foundry Local

> **Objectif:** Créer un cadre d’évaluation qui teste et note systématiquement vos agents d’IA, en utilisant le même modèle local à la fois comme agent testé et comme évaluateur, afin de pouvoir affiner les prompts en toute confiance avant le déploiement.

## Pourquoi un développement guidé par l’évaluation ?

Lors de la création d’agents d’IA, « ça semble à peu près correct » ne suffit pas. **Le développement guidé par l’évaluation** traite les résultats des agents comme du code : vous écrivez d’abord des tests, mesurez la qualité et ne déployez que lorsque les scores atteignent un seuil.

Dans Zava Creative Writer (la partie 7), l’agent **Editor** joue déjà le rôle d’un évaluateur léger ; il décide d’ACCEPTER ou de RÉVISER. Cet atelier formalise ce principe en un cadre d’évaluation reproductible que vous pouvez appliquer à n’importe quel agent ou pipeline.

| Problème | Solution |
|---------|----------|
| Les modifications de prompt dégradent la qualité sans qu’on s’en aperçoive | **Un jeu de données de référence** détecte les régressions |
| Biais du « ça marche sur un exemple » | **Plusieurs cas de test** révèlent les cas limites |
| Évaluation subjective de la qualité | **Notation fondée sur des règles et sur un LLM comme évaluateur** fournit des chiffres |
| Impossible de comparer les variantes de prompt | **Exécutions d’évaluation côte à côte** avec des scores agrégés |

---

## Concepts clés

### 1. Jeux de données de référence

Un **jeu de données de référence** est un ensemble sélectionné de cas de test avec des résultats attendus connus. Chaque cas de test comprend :

- **Entrée**: Le prompt ou la question à envoyer à l’agent
- **Résultat attendu**: Ce qu’une réponse correcte ou de grande qualité devrait contenir (mots-clés, structure, faits)
- **Catégorie**: Regroupement pour les rapports (par ex. « exactitude factuelle », « ton », « exhaustivité »)

### 2. Vérifications fondées sur des règles

Des vérifications rapides et déterministes qui ne nécessitent pas de LLM :

| Vérification | Ce qui est testé |
|-------|--------------|
| **Limites de longueur** | La réponse n’est ni trop courte (bâclée) ni trop longue (verbeuse) |
| **Mots-clés requis** | La réponse mentionne les termes ou entités attendus |
| **Validation du format** | Le JSON peut être analysé, les titres Markdown sont présents |
| **Contenu interdit** | Aucun nom de marque inventé, aucune mention de concurrents |

### 3. LLM comme évaluateur

Utilisez le **même modèle local** pour noter ses propres résultats (ou les résultats d’une autre variante de prompt). L’évaluateur reçoit :

- La question d’origine
- La réponse de l’agent
- Les critères de notation

Et renvoie un score structuré. Cela reprend le principe de l’agent Editor de la partie 7, mais l’applique systématiquement à une suite de tests.

### 4. Boucle d’itération guidée par l’évaluation

![Boucle d’itération guidée par l’évaluation](../../../images/eval-loop-flowchart.svg)

---

## Prérequis

| Exigence | Détails |
|-------------|---------|
| **SDK Foundry Local** | Les exemples utilisent directement le SDK ; l’installation de l’interface CLI de Foundry Local est facultative. Ils téléchargent `phi-3.5-mini` le modèle s’il n’est pas déjà en cache : prévoyez donc un accès à Internet et suffisamment d’espace disque lors de la première exécution. |
| **Plateforme prise en charge** | Windows 11, version 24H2 (build 26100) ou ultérieure ; le SDK prend également en charge macOS et Linux sur les architectures prises en charge. Consultez la [référence du SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) pour connaître les détails concernant les plateformes. |
| **Environnement d’exécution** | Utilisez l’environnement d’exécution correspondant au parcours choisi : **Python 3.11–3.14**, **Node.js 22 ou ultérieur**, ou le SDK **..NET 10**. |
| **Terminé** | [Partie 5 : Agents simples](part5-single-agents.md) et [Partie 6 : Flux de travail multi-agents](part6-multi-agent-workflows.md) |

---

## Exercices pratiques

### Exercice 1 - Exécuter le cadre d’évaluation

L’atelier comprend un exemple complet d’évaluation qui teste un agent Foundry Local à partir d’un jeu de données de référence contenant des questions sur le bricolage liées à Zava.

<details>
<summary><strong>🐍 Python</strong></summary>

**Configuration:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Exécution:**
```bash
python foundry-local-eval.py
```

**Déroulement:**
1. Se connecte à Foundry Local et charge le modèle
2. Définit un jeu de données de référence comprenant 5 cas de test (Questions sur les produits Zava)
3. Exécute deux variantes de prompt pour chaque cas de test
4. Note chaque réponse à l’aide de **vérifications fondées sur des règles** (longueur, mots-clés, format)
5. Note chaque réponse à l’aide d’un **LLM comme évaluateur** (le même modèle évalue la qualité sur une échelle de 1 à 5)
6. Affiche un tableau de scores comparant les deux variantes de prompt

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Configuration:**
```bash
cd javascript
npm install
```

**Exécution:**
```bash
node foundry-local-eval.mjs
```

**Même pipeline d’évaluation:** jeu de données de référence, deux exécutions de prompt, notation fondée sur des règles et par LLM, tableau de scores.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Configuration:**
```bash
cd csharp
dotnet restore
```

**Exécution:**
```bash
dotnet run eval
```

**Même pipeline d’évaluation:** jeu de données de référence, deux exécutions de prompt, notation fondée sur des règles et par LLM, tableau de scores.

</details>

---

### Exercice 2 - Comprendre le jeu de données de référence

Examinez les cas de test définis dans l’exemple d’évaluation. Chaque cas de test comprend :

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Questions à examiner:**
1. Pourquoi les valeurs attendues sont-elles des **mots-clés** plutôt que des phrases complètes ?
2. De combien de cas de test avez-vous besoin pour obtenir une évaluation fiable ?
3. Quelles catégories ajouteriez-vous pour votre propre application ?

---

### Exercice 3 - Comprendre la notation fondée sur des règles et celle réalisée par un LLM évaluateur

Le cadre d’évaluation utilise **deux niveaux de notation**:

#### Vérifications fondées sur des règles (rapides et déterministes)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM comme évaluateur (nuancé et qualitatif)

Le même modèle local joue le rôle d’évaluateur en suivant une grille structurée :

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Questions à examiner:**
1. Dans quels cas feriez-vous davantage confiance aux vérifications fondées sur des règles qu’à un LLM évaluateur ?
2. Un modèle peut-il évaluer de manière fiable ses propres résultats ? Quelles sont ses limites ?
3. En quoi cela se compare-t-il au principe de l’agent Editor de la partie 7 ?

---

### Exercice 4 - Comparer des variantes de prompt

L’exemple exécute **deux variantes de prompt** sur les mêmes cas de test :

| Variante | Style du prompt système |
|---------|-------------------|
| **De base** | Générique : « Vous êtes un assistant serviable » |
| **Spécialisée** | Détaillé : « Vous êtes un expert en bricolage Zava qui recommande des produits précis et fournit des instructions étape par étape » |

Après l’exécution, vous verrez un tableau de scores semblable à celui-ci :

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

Ces chiffres sont donnés à titre d’illustration et ne constituent pas des résultats attendus. Si l’évaluateur renvoie un nombre JSON de 1 à 5 au lieu de l’objet demandé, les exemples enregistrent le score sans justification. Ils signalent également les réponses qui ne sont pas au format JSON et qui ne contiennent qu’un score étiqueté ou un score sur la première ligne. Les autres réponses non valides interrompent l’évaluation au lieu d’inventer un score. Une exécution terminée ne garantit pas qu’une exécution ultérieure se terminera ou produira les mêmes scores. Les scores ne prouvent pas l’exactitude factuelle : examinez les réponses et comparez-les à des sources fiables.

**Exercices:**
1. Exécutez l’évaluation et notez les scores de chaque variante
2. Modifiez le prompt spécialisé pour le rendre encore plus précis. Le score s’améliore-t-il ?
3. Ajoutez une troisième variante de prompt et comparez les trois.
4. Essayez de modifier l’alias du modèle (par ex. `phi-4-mini` contre `phi-3.5-mini`) et comparez les résultats.

---

### Exercice 5 - Appliquer l’évaluation à votre propre agent

Utilisez le cadre d’évaluation comme modèle pour vos propres agents :

1. **Définissez votre jeu de données de référence**: rédigez 5 à 10 cas de test avec les mots-clés attendus.
2. **Rédigez votre prompt système**: les instructions de l’agent que vous souhaitez tester.
3. **Exécutez l’évaluation**: pour obtenir des scores de référence.
4. **Itérez**: modifiez le prompt, relancez l’évaluation et comparez les résultats.
5. **Définissez un seuil**: par ex. « ne pas déployer si le score combiné est inférieur à 0,75 ».

---

### Exercice 6 - Lien avec le principe de l’éditeur Zava

Revenez à l’agent Editor de Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Il s’agit du **même concept** que le LLM évaluateur de la partie 8, mais intégré au pipeline de production plutôt qu’à une suite de tests hors ligne. Les deux principes :

- utilisent une sortie JSON structurée du modèle.
- appliquent des critères de qualité définis dans le prompt système.
- prennent une décision/de réussite ou d’échec.

**La différence:** L’éditeur s’exécute en production (à chaque requête). Le cadre d’évaluation s’exécute pendant le développement (avant le déploiement).

---

## Principaux enseignements

| Concept | À retenir |
|---------|----------|
| **Jeux de données de référence** | Constituez tôt des cas de test ; ils constituent vos tests de régression pour l’IA |
| **Vérifications fondées sur des règles** | Rapides, déterministes et capables de détecter les échecs évidents (longueur, mots-clés, format) |
| **LLM comme évaluateur** | Notation nuancée de la qualité à l’aide du même modèle local |
| **Comparaison de prompts** | Exécutez plusieurs variantes sur la même suite de tests pour choisir la meilleure |
| **Avantage du traitement sur l’appareil** | Toutes les évaluations s’exécutent localement : aucun coût d’API, aucune limite de débit, aucune donnée ne quitte votre machine |
| **Évaluer avant de déployer** | Définissez des seuils de qualité et conditionnez les mises en production aux scores d’évaluation |

---

## Étapes suivantes

- **Passez à l’échelle**: Ajoutez des cas de test et des catégories à votre jeu de données de référence.
- **Automatisez**: Intégrez l’évaluation à votre pipeline/CI/CD.
- **Évaluateurs avancés**: Utilisez un modèle plus grand comme évaluateur lors du test des résultats d’un modèle plus petit.
- **Suivez l’évolution dans le temps**: Enregistrez les résultats d’évaluation pour les comparer entre les versions de prompts et de modèles.

---

## Atelier suivant

Poursuivez avec la [Partie 9 : Transcription vocale avec Whisper](part9-whisper-voice-transcription.md) pour découvrir la conversion de la parole en texte sur l’appareil avec le SDK Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->