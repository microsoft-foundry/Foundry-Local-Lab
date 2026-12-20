# Rapport de validation : actualisation du SDK et du contenu

## Périmètre et résumé

Ce rapport couvre l’atelier Foundry Local en anglais (source), les exemples et les ressources de déploiement. Il consigne les vérifications effectuées ainsi que les éléments qui n’ont pas pu être validés. Les traductions générées sont exclues.

- Mise à jour des exemples Python, JavaScript et C# Exemples du SDK et documentation en anglais ; les traductions générées n’ont pas été modifiées.
- Sous Windows x64, plusieurs exemples Python ont été exécutés avec un petit modèle mis en cache. Les évaluations avec le modèle par défaut ont terminé les deux grilles de notation à cinq cas dans les trois parcours ; les réponses finales aux appels d’outils en Python et JavaScript étaient inexactes malgré la réussite des appels d’outils.
- Les tests de régression Python et les tests JavaScript d’appels d’outils fondés sur des simulations ont réussi. Les trois projets C# ont réussi des compilations strictes après la sélection de Agent Framework 1.28.0 pour le projet principal. Des exécutions JavaScript isolées ont testé le SDK, les appels d’outils et un pipeline Zava limité avec un modèle mis en cache.
- macOS, Windows ARM64/Le NPU, la conversion de modèles personnalisés, la couverture complète avec le modèle par défaut et le pipeline complet de l’interface utilisateur Zava restent non vérifiés.

## Environnement de test

Les exécutions en direct observées ont utilisé Windows x64 sur un Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 et le SDK Python 2.5.0. La version de Python Agent Framework était `1.0.0b261106`, et celle du SDK OpenAI pour Python était 2.54.0. Le manifeste de l’atelier installé autorise une plage de versions ; il s’agit des versions effectivement testées.

La roue Python du SDK 2.3.1, version minimale indiquée dans le manifeste, déclare les imports audio utilisés par l’exemple Whisper. Cette vérification statique ne permet pas d’établir que l’exemple fonctionne avec cette ancienne version.

Les vérifications JavaScript ont utilisé Node.js 24.24.0 et le SDK OpenAI pour JavaScript 4.104.0. Les premières exécutions ont utilisé Foundry Local JavaScript SDK 1.2.4. Les vérifications ultérieures, limitées au cache, ont utilisé le SDK 2.5.0 avec ONNX Runtime 1.32.0 et ONNX Runtime GenAI 0.20.0 restaurés séparément dans un répertoire temporaire de session. Les vérifications de compilation C# ont utilisé le SDK .NET 10.0.405.

Les premiers tests de conversation Python en direct ont remplacé en mémoire l’alias du modèle et le cache afin d’utiliser la variante `qwen2.5-0.5b` CPU mise en cache. Les fichiers d’exemple conservent leurs alias documentés par défaut. Les tests Whisper réussis ont utilisé `whisper-tiny`, et non la version par défaut de l’exemple `whisper-medium`; les tentatives ultérieures avec le modèle par défaut sont consignées ci-dessous.

Les exécutions en direct C# ont utilisé une copie du projet principal propre à la session, avec les mêmes dépendances que le projet de l’atelier. Cette copie utilisait des modèles `qwen2.5-0.5b` ou `whisper-tiny` CPU mis en cache, ignorait les téléchargements de fournisseurs d’exécution et échouait plutôt que de télécharger un modèle manquant. Ces exécutions ne valident ni les alias par défaut ni la configuration de démarrage non modifiée.

Sur cette copie, `dotnet run --no-build --project <copy> -- <command>` s’est terminé avec succès pour `chat`, `rag`, `agent`, `multi`, `toolcall` et `whisper` (avec `samples/audio/zava-customer-inquiry.wav` explicitement indiqués ont réussi). La commande `eval` s’est arrêtée sur un JSON de juge invalide après six résultats. La réussite du processus ne permet pas d’établir la qualité des réponses.

La console de projet final C# a également été testée dans une copie propre à la session avec le petit modèle mis en cache, les téléchargements et les nouvelles tentatives désactivés, ainsi que des invites et des limites de jetons plus courtes. Le pipeline s’est terminé, mais l’article était tronqué et contenait des affirmations inexactes. La copie a été compilée sans métadonnées SourceLink, car elle se trouvait hors d’un dépôt Git ; le projet réel avait déjà réussi une compilation stricte.

Les exécutions JavaScript en direct ont utilisé des copies isolées et une copie locale de `qwen2.5-0.5b`. Pour le projet final, les copies ont remplacé l’alias par défaut par ce modèle CPU, exigé un modèle déjà mis en cache, désactivé les téléchargements et les nouvelles tentatives, et raccourci les invites et les limites de jetons. La copie Web a également utilisé un port de bouclage éphémère. Le pipeline CLI limité a été exécuté de nouveau avec le SDK 2.5.0. Ces exécutions ne permettent pas d’établir le comportement avec le modèle par défaut, la boucle de rétroaction complète ni la qualité globale des réponses.

## Inventaire

L’inventaire couvre les fichiers suivis dont la source est en anglais et recense les tests ciblés, sans prétendre à une couverture complète des tests. Les dates du dernier commit se rapportent à cette branche. Les traductions générées et les images traduites sont exclues.

| Chemin | Type | Langue/environnement d’exécution | Fichier de dépendances | Tests | Dernier commit |
|---|---|---|---|---|---|
| `.gitignore` | Configuration | Divers | — | N/A | 2026-03-10 |
| `AGENTS.md` | Documentation | Markdown/texte | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Documentation | Markdown/texte | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Documentation | Markdown/texte | — | N/A | 2026-12-13 |
| `LICENSE` | Documentation | Markdown/texte | — | N/A | 2026-03-06 |
| `README.md` | Documentation | Markdown/texte | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Documentation | Markdown/texte | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Exemple | .NET | `csharp/csharp.csproj` | Non | 2026-12-13 |
| `csharp/BasicChat.cs` | Exemple | .NET | `csharp/csharp.csproj` | Non | 2026-12-13 |
| `csharp/MultiAgent.cs` | Exemple | .NET | `csharp/csharp.csproj` | Non | 2026-12-13 |
| `csharp/Program.cs` | Exemple | .NET | `csharp/csharp.csproj` | Non | 2026-03-11 |
| `csharp/RagPipeline.cs` | Exemple | .NET | `csharp/csharp.csproj` | Non | 2026-12-13 |
| `csharp/SingleAgent.cs` | Exemple | .NET | `csharp/csharp.csproj` | Non | 2026-12-13 |
| `csharp/ToolCalling.cs` | Exemple | .NET | `csharp/csharp.csproj` | Non | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Exemple | .NET | `csharp/csharp.csproj` | Ciblés | 2026-12-13 |
| `csharp/csharp.csproj` | Configuration | .NET | `csharp/csharp.csproj` | Non | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Ressource | Image | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Ressource | Image | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Ressource | Image | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Ressource | Image | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Ressource | Image | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Ressource | Image | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Ressource | Image | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Ressource | Image | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Ressource | Image | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Ressource | Image | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Ressource | Image | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Ressource | Image | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Ressource | Image | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Ressource | Image | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Ressource | Image | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Ressource | Image | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Ressource | Image | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Ressource | Image | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Exemple | Node.js | `javascript/package.json` | Ciblés | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Exemple | Node.js | `javascript/package.json` | Non | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Exemple | Node.js | `javascript/package.json` | Non | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Exemple | Node.js | `javascript/package.json` | Ciblés | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Exemple | Node.js | `javascript/package.json` | Ciblés | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Exemple | Node.js | `javascript/package.json` | Non | 2026-12-13 |
| `javascript/foundry-local.mjs` | Exemple | Node.js | `javascript/package.json` | Non | 2026-12-13 |
| `javascript/package.json` | Configuration | Node.js | `javascript/package.json` | Non | 2026-12-13 |
| `labs/part1-getting-started.md` | Atelier | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Atelier | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Atelier | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Atelier | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Atelier | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Atelier | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Atelier | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Atelier | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Atelier | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Atelier | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Atelier | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Atelier | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Atelier | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Configuration | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Exemple | Python | `python/requirements.txt` | Ciblés | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Exemple | Python | `python/requirements.txt` | Non | 2026-12-13 |
| `python/foundry-local-rag.py` | Exemple | Python | `python/requirements.txt` | Non | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Exemple | Python | `python/requirements.txt` | Ciblés | 2026-12-13 |
| `python/foundry-local-whisper.py` | Exemple | Python | `python/requirements.txt` | Ciblés | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Exemple | Python | `python/requirements.txt` | Non | 2026-12-13 |
| `python/foundry-local.py` | Exemple | Python | `python/requirements.txt` | Non | 2026-12-13 |
| `python/requirements.txt` | Configuration | Python | `python/requirements.txt` | Non | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Ressource | Audio/docs | Voir le README audio | Non | 2026-03-11 |
| `samples/audio/generate_samples.py` | Script | Python | Voir le README audio | Ciblé | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Ressource | Audio/docs | Voir le README audio | Non | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Ressource | Audio/docs | Voir le README audio | Non | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Ressource | Audio/docs | Voir le README audio | Non | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Ressource | Audio/docs | Voir le README audio | Non | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Ressource | Audio/docs | Voir le README audio | Non | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Ressource | Audio/docs | Voir le README audio | Non | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Configuration | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Script | PowerShell | — | Ciblé | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Application | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ciblé | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Application | Python | `zava-creative-writer-local/src/api/requirements.txt` | Non | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Application | Python | `zava-creative-writer-local/src/api/requirements.txt` | Non | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Application | Python | `zava-creative-writer-local/src/api/requirements.txt` | Non | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Application | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ciblé | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Application | Python | `zava-creative-writer-local/src/api/requirements.txt` | Non | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Application | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ciblé | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Application | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ciblé | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Configuration | Python | `zava-creative-writer-local/src/api/requirements.txt` | Non | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Application | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Ciblé | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Configuration | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Non | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Application | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Ciblé | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Configuration | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Non | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Application | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ciblé | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Application | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Non | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Application | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Non | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Configuration | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Non | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Application | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Non | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Application | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Non | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Application | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Non | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Application | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ciblé | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Application | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Non | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Interface utilisateur | Navigateur | — | Non | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Interface utilisateur | Navigateur | — | Non | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Interface utilisateur | Navigateur | — | Non | 2026-03-11 |

Aucun `.github/` répertoire, workflow CI du dépôt, configuration de Dependabot, workflow CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` ni `CONTRIBUTING.md` n’a été trouvé dans l’extraction. Les paramètres du dépôt et les fonctionnalités de sécurité au niveau de l’organisation n’ont pas été vérifiés.

## Correspondance entre les laboratoires et le code

| Partie | Python | JavaScript | C# |
|---|---|---|---|
| 1 : CLI | Exercices CLI | Exercices CLI | Exercices CLI |
| 2–3 : SDK et conversation | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4 : RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5 : Agent unique | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6 : Multi-agent | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7 : Projet final Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8 : Évaluation | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9 : Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10 : Modèles personnalisés | Commandes de laboratoire et exemples intégrés | Commandes de laboratoire et exemples intégrés | Commandes de laboratoire et exemples intégrés |
| 11 : Appel d’outils | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12 : Interface web | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13 : Conclusion | Résumé | Résumé | Résumé |

La partie 12 partage les fichiers dans `zava-creative-writer-local/ui/`. La partie 9 utilise `samples/audio/`. Les parties 1, 10 et 13 n’ont pas de fichier d’exemple dédié dans chaque langage. Les fichiers indiqués existent ; cette vérification ne permet pas d’établir que chaque extrait a été exécuté.

## Résultats par partie et parcours

| Partie | Python | JavaScript | C# |
|---|---|---|---|
| 1 : CLI | La version CLI, le catalogue et les commandes d’informations sur les modèles ont été observés sous Windows. L’exécution interactive du modèle par défaut n’a pas été vérifiée à nouveau. | Même CLI. | Même CLI. |
| 2–3 : SDK et conversation | Le gestionnaire SDK, le chargement du modèle, le point de terminaison découvert dynamiquement et la conversation en continu ont fonctionné avec le petit modèle mis en cache. | Une copie en mode cache de l’exemple natif de conversation du SDK 2.5.0 a diffusé une réponse en continu. L’alias par défaut n’a pas été testé lors de cette exécution et la réponse contenait des erreurs factuelles. | L’exemple de conversation par défaut a fonctionné après la configuration du fournisseur. |
| 4 : RAG | L’exemple a fonctionné avec le petit modèle mis en cache. La qualité de la sortie n’a pas été évaluée systématiquement. | Une copie limitée du SDK 2.5.0 a fonctionné avec le modèle mis en cache, mais a inclus des détails d’installation absents du contexte récupéré. | L’exemple RAG par défaut a fonctionné après la configuration du fournisseur ; la qualité de l’ancrage n’a pas été évaluée systématiquement. |
| 5–6 : Agents | Les exemples d’agent unique et multi-agent ont fonctionné avec le petit modèle mis en cache. Le fonctionnement complet d’Agent Framework et les réponses en continu ont été observés ; une session de deux tours a rappelé le nom fourni au premier tour. | Des copies limitées du SDK 2.5.0 ont effectué les appels d’agent unique et multi-agent avec le modèle mis en cache ; la sortie multi-agent a été tronquée. | Les exemples par défaut d’agent unique et multi-agent se sont exécutés jusqu’au bout après la configuration du fournisseur ; la qualité de la sortie n’a pas été évaluée systématiquement. |
| 7 : Projet final Zava | Les tests d’agent simulés couvrent l’acceptation et deux passes de révision. Le pipeline complet avec API en direct n’a pas été exécuté. | Une copie CLI limitée, utilisant le modèle en cache, a terminé la recherche, la recherche de produit, la rédaction et la révision avec le SDK 2.5.0. Les paramètres par défaut et les révisions n’ont pas été testés. | Une copie console limitée, utilisant le modèle en cache, a terminé le pipeline. Son article était tronqué et comportait des inexactitudes ; les paramètres par défaut et les révisions restent à vérifier. |
| 8 : Évaluation | Le modèle par défaut a terminé les deux grilles d’évaluation de cinq cas. Une exécution antérieure avec un petit modèle s’est arrêtée après sept résultats en raison d’une sortie de juge non valide. | Le modèle par défaut a terminé les deux grilles d’évaluation de cinq cas. Une précédente exécution limitée avec un petit modèle s’est arrêtée après un résultat en raison d’une sortie de juge non valide. | Après la configuration réussie du fournisseur, le modèle par défaut a terminé les deux grilles d’évaluation de cinq cas. Une précédente exécution avec le modèle en cache s’est arrêtée après six résultats en raison d’une sortie de juge non valide. |
| 9 : Whisper | L’ `whisper-medium` exemple par défaut a renvoyé du texte pour les six fichiers WAV avec découpage en segments, mais la longue transcription comportait des omissions. L’exactitude de la transcription complète n’a pas été évaluée. | L’ `whisper-medium` exemple par défaut a renvoyé du texte pour les six fichiers WAV avec découpage en segments, mais la longue transcription comportait des omissions. L’exactitude de la transcription complète n’a pas été évaluée. | Une copie de validation sélectionnant le processeur `whisper-medium` a transcrit les six fichiers dans la comparaison ci-dessous. La variante CUDA par défaut s’est chargée, mais la transcription a échoué sur le premier fichier, car les dépendances d’exécution étaient indisponibles. |
| 10 : Modèles personnalisés | La conversion, l’enregistrement et l’inférence de Qwen3 n’ont pas été exécutés. | Inférence de modèle personnalisé non exécutée. | Inférence de modèle personnalisé non exécutée. |
| 11 : Appel d’outils | Le modèle mis en cache a demandé `get_weather`; sa réponse finale a affirmé à tort qu’une erreur s’était produite. | Les tests basés sur des simulations couvrent la conversation avec le résultat de l’outil et une réponse directe. Une exécution avec le SDK 2.5.0 et le modèle en cache a demandé `get_weather`; sa réponse finale a affirmé à tort qu’une erreur s’était produite. | La copie de validation a demandé `get_weather`; sa réponse finale a affirmé à tort qu’une erreur s’était produite. |
| 12 : Interface web | Une exécution FastAPI par défaut a diffusé un NDJSON valide et le texte du rédacteur dans Edge, mais n’a pas atteint l’éditeur en dix minutes. | Une exécution web par défaut a diffusé un NDJSON valide et le texte du rédacteur dans Edge, mais n’a pas atteint l’éditeur en dix minutes. | Une exécution web par défaut a diffusé un NDJSON valide dans Edge et a atteint une révision demandée par l’éditeur. La réponse suivante de l’éditeur était invalide et l’interface a affiché une erreur ; tous les badges sont néanmoins restés `done`. La réussite complète n’est pas vérifiée. |

La partie 13 et le reste du contenu non modifié de l’atelier ne faisaient pas partie de cette révision ciblée. Le statut « non exécuté » ne constitue pas un résultat positif.

### Vérifications supplémentaires avec le modèle par défaut

Ces vérifications ont été effectuées sous Windows x64, avec le téléchargement des modèles et des fournisseurs d’exécution activé. Elles ne permettent pas d’établir les résultats sur d’autres plateformes ou matériels.

| Domaine | Résultat observé |
|---|---|
| Conversation et RAG en Python | Les exemples documentés de `phi-3.5-mini` conversation et de RAG ont produit des réponses. La redirection de la sortie de conversation a d’abord échoué à cause de l’encodage de la console Windows ; la définition de `PYTHONUTF8=1` a permis à la conversation d’aboutir. La qualité des réponses RAG n’a pas été évaluée systématiquement. |
| Appel d’outils en Python | L’exemple par défaut de `qwen2.5-0.5b` a demandé l’outil météo, mais a fourni une réponse finale incorrecte. Une copie locale à la session, qui ne modifiait que l’invite, a demandé l’outil de population et a renvoyé 8,8 millions. La redirection de la sortie nécessitait UTF-8. |
| Appel d’outils en Python / Qwen3 | Des copies en mémoire utilisant `qwen3-0.6b` ont demandé les outils météo et population pour leurs invites respectives. Toutes deux ont d’abord renvoyé des réponses finales vides. Une exécution météo ultérieure avec l’exemple mis à jour a affiché le résultat de l’outil et s’est terminée avec une erreur explicite signalant une réponse vide. |
| Appel d’outils Python / Phi-4-mini | Une copie en mémoire utilisant `phi-4-mini` a téléchargé et chargé le modèle, mais a renvoyé une requête de fonction JSON textuelle comme réponse directe au lieu d’un appel d’outil structuré. L’outil n’a pas été exécuté. |
| Agent Python et FastAPI | Les premiers démarrages avec les paramètres par défaut ont échoué après des erreurs de transport du catalogue, indiquant que le modèle sélectionné était introuvable. Cela ne prouve pas que les alias n’existent pas. Une nouvelle tentative ultérieure avec FastAPI a chargé le modèle par défaut et servi l’interface partagée dans Edge sans interface graphique. La requête d’article a renvoyé HTTP 200 et 789 enregistrements NDJSON valides, y compris le texte diffusé en continu par le rédacteur ; les badges du chercheur et du marketing ont atteint `done`, tandis que celui du rédacteur est resté à `running` et celui du rédacteur en chef à `waiting`. La requête ne s’est pas terminée dans les dix minutes ; la boucle de rétroaction de l’évaluateur n’a donc pas été vérifiée. |
| Whisper Python | La première exécution par défaut `whisper-medium` a échoué après des erreurs de transport du catalogue. Une nouvelle tentative avec garde-fous a ensuite téléchargé le modèle, renvoyé du texte pour les six fichiers WAV et s’est terminée avec succès ; le fichier le plus long a été divisé en neuf segments, mais le résultat omettait des passages importants. L’exactitude complète de la transcription n’a pas été évaluée. |
| Évaluation Python | Après l’arrêt d’une première exécution en raison d’une pression mémoire, une exécution avec garde-fous du modèle CPU par défaut `phi-3.5-mini` a terminé les deux tableaux de scores de cinq cas. Le score combiné de référence était de 0,95 et celui du modèle spécialisé de 0,97 ; le juge modèle a attribué 5/sur 5 aux dix réponses. Ces scores automatiques ne permettent pas d’établir la qualité des réponses. |
| Conversation JavaScript | Le modèle par défaut `phi-3.5-mini` a été téléchargé et chargé, mais la génération native a échoué lors de l’allocation d’un cache clé-valeur pour le contexte de 131 072 jetons du modèle. Une nouvelle tentative avec une limite de sortie plus faible a produit une réponse, mais a été interrompue avant confirmation de son achèvement, lorsque les vérifications concurrentes ont presque épuisé la mémoire disponible. Une autre tentative avec garde-fous a été arrêtée lorsque la mémoire libre est passée sous le seuil de sécurité. Il n’a pas été vérifié que la limite corrigeait le problème. |
| Évaluation JavaScript | Le modèle par défaut `phi-3.5-mini` a terminé les deux tableaux de scores de cinq cas. Le score combiné de référence était de 0,95 et celui du modèle spécialisé de 0,97 ; le juge modèle a attribué 5/sur 5 aux dix réponses. Ces scores automatiques ne permettent pas d’établir la qualité des réponses. |
| Appel d’outils JavaScript | L’exemple par défaut `qwen2.5-0.5b` a demandé l’outil météo et affiché son résultat simulé, mais la réponse finale a prétendu à tort qu’une erreur s’était produite. |
| Appel d’outils JavaScript / Qwen3 | Une copie isolée ne modifiant que l’alias pour `qwen3-0.6b` a demandé l’outil météo et affiché le résultat, puis s’est terminée avec la nouvelle erreur explicite de réponse vide. |
| Appel d’outils JavaScript / Phi-4-mini | Une copie isolée ne modifiant que l’alias pour `phi-4-mini` a été interrompue après que le téléchargement du modèle n’a pas abouti dans les huit minutes. L’appel d’outils n’a pas été testé. |
| Whisper JavaScript | L’exemple par défaut utilisait `openai-whisper-medium-generic-cpu:4`, a renvoyé du texte pour les six fichiers WAV et s’est terminé avec succès. L’enregistrement le plus long a été divisé en neuf segments ; le résultat comportait des omissions et l’exactitude complète de la transcription n’a pas été évaluée. |
| Web JavaScript | Le backend par défaut a d’abord échoué après des erreurs de transport du catalogue ; une nouvelle tentative a chargé le modèle CPU par défaut et servi l’interface partagée dans Edge sans interface graphique. La requête d’article a renvoyé HTTP 200 et 724 enregistrements NDJSON valides, y compris le texte diffusé en continu par le rédacteur ; les badges du chercheur et du marketing ont atteint `done`, tandis que celui du rédacteur est resté à `running` et celui du rédacteur en chef à `waiting`. La requête ne s’est pas terminée dans les dix minutes ; la boucle de rétroaction de l’évaluateur n’a donc pas été vérifiée. |
| C# conversation, RAG et agents | La configuration initiale de la conversation a échoué lorsque le SDK a sélectionné un modèle TensorRT RTX après l’échec du téléchargement du fournisseur CUDA. Après la configuration réussie du fournisseur, les commandes `chat`, `rag`, `agent` et `multi` non modifiées se sont terminées avec `phi-3.5-mini-instruct-trtrtx-gpu:2`. La qualité des résultats n’a pas fait l’objet d’une évaluation systématique. |
| C# web | Une première exécution a sélectionné une variante TensorRT RTX après l’échec du téléchargement du fournisseur CUDA ; le chargement du modèle a échoué, car la bibliothèque CUDA était manquante. Une nouvelle tentative a ensuite terminé la configuration du fournisseur et servi l’interface dans Edge sans interface graphique. La requête d’article a renvoyé HTTP 200 et 3 016 enregistrements NDJSON valides. Le rédacteur en chef a demandé une révision, ce qui a relancé la recherche et la rédaction, mais la réponse suivante du rédacteur en chef était invalide et l’interface a affiché une erreur, alors que les quatre badges sont restés à `done`. |
| C# appel d’outils | Lors d’une exécution ultérieure, la configuration du fournisseur d’exécution a été déclarée réussie et le modèle par défaut `qwen2.5-0.5b` a été téléchargé, mais la variante OpenVINO NPU sélectionnée n’a pas pu être chargée, car une fonction expérimentale d’ONNX Runtime était indisponible. L’appel d’outil et sa réponse finale n’ont pas été atteints. |
| C# évaluation | Après que la configuration du fournisseur d’exécution a été déclarée réussie, le modèle par défaut `phi-3.5-mini-instruct-trtrtx-gpu:2` a terminé les deux tableaux de scores de cinq cas. Le score combiné de référence était de 0,93 et celui du modèle spécialisé de 0,94 ; le juge modèle a attribué 5/sur 5 aux dix réponses. Ces scores automatiques ne permettent pas d’établir la qualité des réponses. |
| C# Whisper | Le téléchargement et le `whisper-medium` chargement du modèle par défaut `openai-whisper-medium-cuda-gpu:3` ont réussi après la configuration du fournisseur. La transcription du premier fichier WAV a échoué : l’environnement d’exécution a signalé `nvrtc64_120_0.dll` manquant ainsi qu’une erreur de graphe Flash Attention cuDNN. |
| Générateur de la partie 10 | `onnxruntime-genai` 0.20.0 a été installé, mais l’aide du générateur a échoué, car `onnx_ir` était manquant. L’installation des prérequis du générateur depuis la source de paquets configurée a rencontré des délais d’attente TLS et une incohérence d’intégrité de paquet. Une nouvelle tentative ultérieure a de nouveau échoué au contrôle d’intégrité, qui n’a pas été contourné. La configuration du modèle Hugging Face était accessible, mais la conversion, l’enregistrement du cache et l’inférence n’ont pas été exécutés. |

### Suivi audio long de la partie 9

Les exécutions Python et JavaScript initiales avec les paramètres par défaut ont toutes deux omis des passages importants de `zava-full-project-walkthrough.wav` malgré l’affichage de la dernière phrase. Une vérification Python distincte et limitée avec le SDK 2.5.0 a utilisé la même variante de modèle `openai-whisper-medium-generic-cpu:4` et l’option anglaise sur le segment de 30 à 60 secondes de l’enregistrement. Elle n’a renvoyé que `the`. Le découpage de ce même intervalle en deux requêtes de 15 secondes a permis de restituer bien davantage de formulations présentes dans le texte de référence du générateur. Ce seul segment ne permet pas d’établir une taille de segment fiable.

Avant une exécution A/B ultérieure, la comparaison a défini le **rappel des mots dans l’ordre** comme la longueur de la plus longue sous-séquence commune de jetons de mots alphanumériques ASCII en minuscules, divisée par le nombre de jetons de référence dans `samples/audio/generate_samples.py`. Cette mesure ignore la casse et la ponctuation, mais ne normalise pas les nombres prononcés ni les noms de produits ; elle mesure le recoupement des mots, et non le sens ou l’exactitude factuelle. Pour passer à 15 secondes, une amélioration d’au moins 0,05 de la moyenne non pondérée des six fichiers était requise dans chaque piste terminée, sans qu’aucun fichier ne baisse de plus de 0,02. Il s’agit de critères pratiques, et non de garanties statistiques.

Des copies limitées à la session des exemples Python, JavaScript et C# ont traité les six fichiers WAV inclus dans le dépôt sous Windows x64 avec le SDK 2.5.0, en anglais et `openai-whisper-medium-generic-cpu:4`, une fois avec des segments de 30 secondes et une fois avec des segments de 15 secondes. Les copies utilisaient un cache de modèle limité à la session ; C# a explicitement sélectionné la variante CPU et ignoré les téléchargements de fournisseurs. Son lot de 15 secondes a atteint le dernier fichier avant que la limite de cinq minutes ne l’arrête ; ce fichier a été traité séparément dans une nouvelle session avec le même modèle et la même durée de segment. Les scores de rappel arrondis étaient identiques pour les trois pistes :

| Enregistrement | 30 secondes | 15 secondes |
|---|---:|---:|
| Demande d’un client | 1.000 | 1.000 |
| Présentation complète du projet | 0.717 | 0.752 |
| Avis sur un produit | 0.926 | 0.543 |
| Planification du projet | 0.876 | 0.570 |
| Appel au support | 0.988 | 0.988 |
| Installation d’un atelier | 0.940 | 0.933 |
| **Moyenne non pondérée** | **0.908** | **0.798** |

Les segments plus courts ont amélioré le score du fichier long, mais l’ont considérablement réduit pour deux autres ; le critère prédéfini n’a donc pas été satisfait et les exemples conservent des segments de 30 secondes. Il s’agit d’une seule exécution par réglage sur une variante CPU, le fichier final de C# ayant été exécuté séparément ; cela ne prouve ni une parité générale, ni l’exactitude, ni la cause des omissions. Vérifiez les transcriptions complètes en les comparant aux enregistrements.

### Comparaison répétée de la partie 8

Une exécution supplémentaire de l’évaluation du modèle par défaut non modifié a été menée séquentiellement dans chaque piste sur la même machine Windows x64, avec le même jeu de données, les mêmes variantes de requête, les mêmes versions du SDK et les mêmes variantes de modèle que pour les exécutions terminées ci-dessus. Python et JavaScript utilisaient `Phi-3.5-mini-instruct-generic-cpu:2`; C# utilisait `phi-3.5-mini-instruct-trtrtx-gpu:2`. Les trois répétitions se sont terminées.

Avant les répétitions, cette vérification a défini des tolérances de filtrage pratiques sur les scores affichés et arrondis : un écart absolu maximal de 0,05 pour les scores combinés, de 0,10 pour chaque score de règle et d’un point pour chaque score de juge sur une échelle de 1 à 5. Le seuil combiné correspond à un écart de cinq points de pourcentage ; le seuil des règles tient compte d’une légère variation du décompte discret des mots-clés, et celui du juge autorise un échelon ordinal. Ces choix servent à la comparaison et ne constituent ni des limites établies statistiquement ni des garanties de qualité.

| Piste | Score combiné de référence : première exécution → répétition | Score combiné spécialisé : première exécution → répétition | Comparaison par cas |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Les dix scores de règle, scores de juge, fractions de mots-clés et contrôles de longueur/et de termes interdits étaient inchangés. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Les dix scores de règle, scores de juge, fractions de mots-clés et contrôles de longueur/et de termes interdits étaient inchangés. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Sept scores de règle sur dix ont changé ; trois dépassaient la tolérance de 0,10 par cas. Les dix scores de juge sont restés à 5/sur 5, et les contrôles de longueur étaient inchangés. Un contrôle des termes interdits est passé d’échec à réussite. |

Pour C#, les scores de règle modifiés étaient les suivants : cas de référence 2 : 0,87 → 1,00, 3 : 0,93 → 0,87 et 4 : 0,87 → 1,00 ; cas spécialisés 1 : 1,00 → 0,93, 2 : 1,00 → 0,93, 3 : 0,87 → 0,93 et 4 : 0,67 → 0,93. Le changement concernant les termes interdits s’est produit dans le cas spécialisé 4. Tous les changements de score combiné respectaient le seuil de 0,05 ; la variation# par cas de C dépassait son seuil de score de règle malgré le résultat agrégé. Les exemples ne définissent pas de seuil global de réussite par cas.

Il s’agit d’observations issues de deux exécutions par piste, et non d’une preuve de reproductibilité générale ou d’exactitude factuelle. Des scores affichés identiques ne prouvent pas que les réponses du modèle étaient identiques.

## Vérifications et limites

| Vérification | Résultat |
|---|---|
| `python -m unittest discover -s python/tests -v` | Quinze tests Python ciblés ont réussi, notamment ceux portant sur la sortie des résultats d’outils et la gestion des réponses vides, la gestion des erreurs du générateur audio, l’analyse des réponses du juge, le découpage des fichiers WAV longs, le nettoyage des flux du rédacteur et le cadrage des révisions par l’orchestrateur. |
| Vérifications de régression du rédacteur en chef du projet de synthèse | Deux tests Python, deux tests JavaScript et un banc d’essai C# couvrent les décisions acceptées, révisées et mal formées du rédacteur en chef. Les tests Python et JavaScript couvrent aussi les événements d’erreur lors du traitement initial et des révisions. Les deux projets de synthèse en C# ont été compilés avec les avertissements traités comme des erreurs. |
| Vérifications de régression du découpage WAV | Neuf tests inter-pistes configurés ont réussi, notamment pour les en-têtes des six fichiers WAV inclus dans le dépôt, les segments canoniques et complétés, la préservation octet par octet du PCM et le rejet des entrées mal formées en JavaScript et en C#. L’exécution JavaScript seule a réussi quatre tests et ignoré cinq cas inter-pistes lorsque les bancs d’essai n’étaient pas configurés. |
| Compilation Python | Les 20 fichiers Python suivis dans les sources anglaises ont été compilés à l’aide de chemins de sortie courts et isolés. |
| Test rapide Web Python | Avec des agents simulés, un client de test FastAPI a renvoyé les fichiers d’interface partagée correspondants et 30 enregistrements NDJSON valides pour une requête d’article avec deux révisions. Ce test n’a pas utilisé de modèle actif ni de navigateur. |
| `node --test` pour les tests d’appel d’outils et d’évaluation | Cinq tests ont réussi avec une installation isolée du SDK 2.5.0, y compris le test de régression ajouté pour les réponses vides ; les réponses de l’API étaient simulées. |
| Vérifications des dépendances JavaScript | Des installations temporaires des deux manifestes JavaScript ont résolu le SDK 2.5.0 et les contraintes de dépendances déclarées. Les requêtes d’avis de sécurité pour les deux graphes résolus n’ont signalé aucun problème ; l’exhaustivité des sources d’avis est inconnue. Aucun fichier de verrouillage n’a été généré dans le dépôt. |
| `node --check` | Les 18 fichiers JavaScript ont passé les vérifications syntaxiques. Après restauration de la charge utile native correspondante dans un répertoire temporaire, une sonde isolée du SDK et des exécutions sélectionnées avec modèle mis en cache ont démarré avec succès. |
| Test rapide Web JavaScript | Une copie isolée a démarré avec `node --no-warnings server.mjs` et un modèle mis en cache. Une requête limitée `POST /api/article` a renvoyé 200 avec des événements de pipeline et de rédaction partielle. Après la correction du chemin, `GET /` et `GET /app.js` ont renvoyé 200 et correspondaient aux fichiers d’interface partagée ; la requête POST n’a pas été répétée. |
| `dotnet build -warnaserror` | Les deux projets de synthèse ont été restaurés et compilés après une mise à jour de dépendance de compilation. Le projet principal a été restauré et compilé avec Agent Framework 1.28.0 et OpenAI 2.15.0. La version 1.29.0 avait été sélectionnée comme dernière version stable, mais elle n’était pas disponible depuis la source configurée (`NU1102`); son comportement à l’exécution n’a pas été vérifié. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | La commande n’a signalé aucun paquet vulnérable avec les sources actuelles. Cela ne permet pas d’établir que les sources contiennent une base de données complète des avis de sécurité. |
| Compilation de compatibilité du projet principal | Une copie du projet propre à la session a été compilée avec le catalogue de la partie 2, la conversation de la partie 5 et les extraits de titres de la partie 6, à l’aide d’Agent Framework 1.28.0. Un banc d’essai distinct a réussi 12 cas du parseur de jugement sur cette copie. |
| Contrôle# sans RID | Sous Windows x64, une copie du projet propre à la session dont la `RuntimeIdentifier` propriété a été supprimée a été compilée avec les avertissements traités comme des erreurs. Elle a ensuite exécuté une conversation avec le modèle en cache à l’aide du SDK 2.5.0 ; ARM64 et macOS n’ont pas été vérifiés. |
| Ruff | Les exemples Python, les tests, le générateur audio et l’API de projet de synthèse ont réussi `ruff check` après résolution de neuf problèmes. |
| Documentation | La vérification des liens locaux Markdown et HTML, des références aux images et des ancres locales n’a révélé aucun échec parmi 136 références. Après correction du lien de plateforme, 58 URL publiques et leurs ancres référencées ont répondu avec succès. Neuf exemples locaux, trois identifiants d’espaces de noms XML et une URL de service de paquets ont été exclus. La vérification ne couvre pas tous les formats de liens Markdown et n’exécute pas tous les extraits. |
| Ressources image et audio | Les 18 images suivies ont toutes été analysées comme SVG ou ont réussi les contrôles CRC PNG et les vérifications des flux d’image. Les en-têtes des six fichiers WAV suivis étaient tous lisibles. Un essai temporaire sous Windows a généré six fichiers WAV avec pyttsx3 2.99 ; le script mis à jour a généré et vérifié séparément un court fichier WAV, puis l’a correctement ignoré lors d’une deuxième exécution. |
| CLI Mermaid | Une installation temporaire du manifeste racine, scripts désactivés, a rendu un petit diagramme de test en SVG à l’aide d’un navigateur Edge local déjà installé. Le dépôt ne contient aucun fichier source suivi `.mmd` dans le dépôt. |
| Ressources générées | Aucun fichier traduit, aucune ressource de modèle ni aucun fichier audio généré n’ont été inclus dans les commits de mise à jour. |
| Script de validation NPU | `tests/validate-npu-workaround.tests.ps1` a réussi avec des cas de réussite et d’échec simulés dans Windows PowerShell et PowerShell 7. Sous Windows x64, le contrôle préalable réel s’est arrêté à `NU1102` avant l’exécution des exemples ; l’exécution NPU n’a pas été établie. |

La première requête Whisper Python sans découpage a tronqué un enregistrement de 34,9 secondes. Avec le découpage, un enregistrement de 251,8 secondes a atteint sa phrase finale. Les trois pistes ont renvoyé du texte pour les six enregistrements fournis, à l’aide de copies de validation en cache uniquement. `whisper-tiny` Cela témoigne d’une meilleure couverture, et non d’une évaluation complète de la qualité de transcription ou de la parité entre langues. JavaScript et C# localisent désormais les blocs de format RIFF et de données ; Python utilise l’analyseur standard `wave` .

Pour les vérifications des six fichiers, les commandes étaient `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` et `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Les copies utilisaient le répertoire WAV fourni et le modèle CPU en cache, et refusaient les téléchargements de modèles ; elles n’ont pas testé la configuration par défaut `whisper-medium` . La découverte complète des tests JavaScript a été bloquée par l’absence de dépendances dans le dépôt pour deux autres tests ; les tests ciblés WAV et éditeur ont réussi.

Les exemples d’évaluation acceptent désormais un score JSON brut ou un score explicitement identifiable dans un texte non JSON, et signalent l’absence de raisonnement. Les autres réponses de jugement non valides interrompent l’exécution au lieu de générer un score par défaut. Les ateliers examinés reprennent la structure existante et ajoutent des explications et des mises en garde ciblées, mais la liste complète des critères de rédaction pour débutants — notamment les exemples de code progressifs et les introductions de section — n’est pas respectée de manière uniforme. Une révision pédagogique supplémentaire est nécessaire avant de revendiquer une conformité complète au style.

## État des problèmes et des demandes de tirage

La requête en lecture seule du 2026-12-13 a renvoyé trois problèmes ouverts, aucune demande de tirage ouverte et aucun problème fermé au cours des 90 jours précédents. Les trois problèmes ouverts n’avaient ni étiquette ni personne assignée ; #le problème 7 n’avait connu aucune activité depuis plus de 60 jours. Les recommandations ci-dessous ne sont pas des actions GitHub.

| Problème | Partie / langue | Catégorie | Gravité | État | Doublon / en amont | Action recommandée |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | SDK Python | SDK/Modification de l’API | Élevée | Confirmé dans `origin/main`: la dépendance 0.x et les imports signalés sont toujours présents. La branche de mise à jour migre les exemples. | — | Examiner la migration avant de décider de la clôture. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Installation / Windows ARM64 | Matériel / programme d’installation | Élevée | L’échec d’installation initial n’a pas été reproduit sur ARM64. L’élément de version indiqué a renvoyé HTTP 200 à une requête HEAD. | Lié au problème #30 ; équivalence sous-jacente non confirmée. | Demander un nouveau résultat d’installation ARM64 avant de décider de la suite. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Installation / Windows x64 | Programme d’installation | Élevée | La capture d’écran d’origine montre une erreur 404. L’élément de version indiqué a renvoyé HTTP 200 à une requête HEAD ; aucune nouvelle installation n’a été tentée. | Lié au problème #29 ; architecture différente. | Demander un nouveau résultat d’installation x64 avant de décider de la suite. |

| Demande de tirage | Titre | Type | CI | Conflits | Risque | Action recommandée |
|---|---|---|---|---|---|---|
| — | Aucune demande de tirage ouverte renvoyée | — | — | — | — | Aucune action. |

Aucune étiquette, aucun commentaire, aucune clôture ni fusion n’ont été effectués. Les états des problèmes ci-dessus sont un instantané, et non une reproduction exhaustive.

## Constats relatifs au contenu et à la validation

| ID | Domaine | Constat | Catégorie | Gravité | Décision / éléments probants | Problème lié |
|---|---|---|---|---|---|---|
| C1 | Partie 8 / toutes les pistes | La sortie du juge pouvait faire échouer Python ou produire silencieusement un score par défaut. | Exemple défectueux | Moyenne | Analyse corrigée et tests ciblés Python et JavaScript ajoutés. Les exécutions avec le modèle par défaut et une répétition ont toutes deux terminé les deux grilles d’évaluation sur les trois pistes ; des exécutions antérieures avec un petit modèle s’étaient arrêtées sur des sorties de juge non valides. C# a révélé des variations au niveau des cas lors de la répétition ; la reproductibilité à plus grande échelle reste à vérifier. | — |
| C2 | Partie 10 | Le dépôt de recettes Olive indiqué par le lien a renvoyé une erreur HTTP 404. | Lien défectueux | Faible | Lien remplacé par la documentation Olive accessible ; le guide Microsoft Learn actuel renvoie toujours au dépôt indisponible. Un signalement en amont est envisageable, mais n’a pas été déposé. | — |
| C3 | Script de validation NPU | Le script utilisait un chemin local codé en dur et affirmait des résultats historiques de périphérique, de version et d’exécution. | Script | Moyenne | Chemins et rapports corrigés, contrôle préalable de compilation ajouté et indicateurs de journal qualifiés de non concluants. L’exécution NPU réelle reste bloquée. | — |
| C4 | Projet principal C# / principal | Agent Framework 1.29.0 n’était pas disponible depuis la source de paquets configurée. | Disponibilité des dépendances | Élevée | La version stable 1.28.0 a été retenue ; le projet réel a été restauré et compilé, et une copie avec modèle en cache a exercé les appels complets et en flux d’Agent Framework. Les versions ultérieures et les exécutions avec le modèle par défaut restent à vérifier. | — |
| C5 | JavaScript / tous les exemples et le projet de synthèse | Les installations du SDK sans scripts n’incluaient pas l’intégralité de leurs charges utiles d’exécution natives. | Environnement / Installation du SDK | Élevée | Les charges utiles natives correspondantes ont été restaurées séparément dans un environnement temporaire ; le démarrage du SDK 2.5.0 et certaines exécutions avec modèle en cache ont réussi. L’installation par défaut et les autres exemples restent à vérifier. | — |
| C6 | Installation / Windows | Des erreurs 404 des programmes d’installation ont été signalées pour ARM64 et x64. | Installation du moteur / d’exécution du modèle | Élevée | Les deux URL historiques des ressources ont renvoyé HTTP 200 à une requête HEAD ; l’installation des paquets et l’exécution ARM64 n’ont pas été retestées. | #29, #30 |
| C7 | Partie 12 / JavaScript | Le serveur Web résolvait l’interface utilisateur partagée sous `src` au lieu de la racine du projet de synthèse, de sorte que les requêtes statiques renvoyaient une erreur 404. | Application défectueuse | Moyenne | Chemin relatif de l’interface utilisateur corrigé ; un serveur isolé a renvoyé les fichiers HTML et JavaScript correspondants. | — |
| C8 | Partie 9 / générateur audio | Le script indiquait que l’exécution avait réussi même si un fichier WAV était manquant ou vide. | Script défectueux | Moyenne | Une erreur est désormais levée si la sortie est manquante ou vide ; le moteur s’arrête en cas d’échec et des tests ciblés ont été ajoutés. | — |
| C9 | Partie 9 / JavaScript | Une transcription courte renvoyait du texte lisible, mais aucune durée audio n’était indiquée avec les SDK 1.2.4 et 2.5.0. | SDK / Comportement de l’API | Faible | Comparer les métadonnées de durée au contrat actuel du SDK avant d’envisager un signalement en amont. | — |
| C10 | Parties 7 et 12 / Python | Les notifications de révision étaient des tuples et les tableaux d’évaluation finaux ne comportaient pas de terminateur de ligne, ce qui rompait le cadrage NDJSON ; les événements d’achèvement de la dernière révision étaient également omis. | Application défectueuse | Moyenne | Cadrage et événements d’état final corrigés ; les tests ciblés couvrent l’acceptation, deux révisions et la réponse HTTP simulée. Une exécution en direct a diffusé du NDJSON valide, mais n’a pas atteint l’éditeur en dix minutes. | — |
| C11 | Parties 7 et 12 / toutes les pistes | Une sortie d’éditeur non valide était considérée comme une acceptation, ce qui permettait à un article non révisé d’être affiché comme approuvé. | Application défectueuse | Élevée | Rejeter les décisions non valides ou non reconnues dans Python, JavaScript et les deux applications C# ; les backends Web émettent une erreur. Des tests hors ligne ciblés couvrent chaque piste. | — |
| C12 | Partie 9 / JavaScript et C# | Les découpeurs supposaient un en-tête WAV de 44 octets, alors que les données audio des six enregistrements fournis commencent à l’octet 46. | Exemple défectueux | Moyenne | Analyser les blocs RIFF et préserver les trames PCM ; les tests inter-pistes comparent les données des blocs octet par octet et les copies de validation avec modèle en cache ont transcrit les six fichiers. | — |
| C13 | Conversation JavaScript native | La génération par défaut `phi-3.5-mini` n’a pas réussi à allouer le cache de contexte sous Windows x64. | SDK / comportement du modèle | Élevée | Des consignes de dépannage ont été ajoutées ; une limite de sortie plus faible n’a pas permis d’établir qu’une exécution par défaut était sûre et complète. Reproduire et examiner l’allocation du contexte avant de déposer un signalement en amont. | — |
| C14 | Fournisseurs d’exécution C# / d’exécution | Le choix du fournisseur et du modèle entraînait des échecs d’inférence. | SDK / sélection du fournisseur | Élevée | La conversation par défaut et le démarrage Web ont d’abord échoué après l’échec de la configuration du fournisseur CUDA et la sélection d’un modèle TensorRT RTX ; une exécution d’évaluation ultérieure a réussi après la configuration du fournisseur. La variante d’appel d’outil OpenVINO NPU a échoué sur une fonction expérimentale d’exécution indisponible. Whisper CUDA par défaut a échoué pendant l’inférence, avec NVRTC manquant et une erreur cuDNN. Le téléchargement isolé de la variante CPU a échoué dans les huit régions candidates ; aucun mécanisme de repli n’a donc été ajouté. | — |
| C15 | Partie 11 / toutes les pistes | L’atelier demandait aux apprenants de comparer la réponse aux résultats des outils, mais les exemples n’affichaient pas les résultats renvoyés. | Sortie de l’exemple | Moyenne | Afficher chaque résultat d’outil simulé avant la réponse finale dans les trois pistes. Les tests de régression de sortie Python et JavaScript ont réussi, l’exécution Python par défaut a affiché le résultat et C# a réussi une compilation stricte ; la sortie en direct de C# reste à vérifier. | — |
| C16 | Partie 11 / toutes les pistes | Un modèle peut renvoyer un texte de réponse vide après un appel d’outil, alors que les exemples signalaient la réussite du processus ou n’affichaient aucune réponse utile. | Gestion des erreurs de l’exemple | Moyenne | Signaler comme erreurs les réponses directes ou postérieures à un appel d’outil qui sont vides. Des tests ciblés Python et JavaScript couvrent les deux cas, et des vérifications en direct avec Qwen3 ont exercé l’erreur postérieure à l’appel d’outil dans les deux pistes. C# a réussi une compilation stricte, mais son chemin de réponse en direct reste à vérifier. | — |
| C17 | Partie 12 / interface utilisateur partagée | Après un échec de l’éditeur pendant une révision# C, l’interface affichait l’erreur, mais les quatre badges d’agent indiquaient toujours `done`. | Rapport d’état | Moyenne | Ajout d’événements de démarrage du chercheur lors des révisions dans toutes les pistes et d’événements de démarrage de l’éditeur dans les flux de révision C# et JavaScript. Un flux de révision puis d’erreur JavaScript déterministe dans Edge a affiché l’erreur et laissé le badge de l’éditeur `running`, et non `error`. La gestion de l’état d’erreur de l’interface partagée et la réussite d’une régression navigateur restent à obtenir. | — |
| C18 | Partie 9 / audio long | Les transcriptions Python et JavaScript par défaut omettaient des passages substantiels malgré l’atteinte de la phrase finale. | Modèle / Comportement du SDK | Élevée | Une comparaison CPU portant sur six fichiers et trois pistes a révélé que des segments de 15 secondes amélioraient le score d’un fichier long, mais réduisaient considérablement celui de deux autres. Les segments de 30 secondes ont été conservés et des conseils destinés aux apprenants ont été ajoutés ; la cause, une stratégie de découpage fiable et une parité plus large restent à vérifier. | — |

Les problèmes historiques connus 1 à 3 et 5 renvoient à des signalements en amont clôturés comme terminés ; ces clôtures ne prouvent pas que le SDK actuel a été validé sur du matériel Snapdragon. Le paquet actuel du SDK 2.5.0 comprend `net8.0`, `net9.0` et `netstandard2.0` assemblies. Le problème Whisper JavaScript reste à vérifier et aucun lien correspondant vers un problème confirmé n’existe.

## Examen de sécurité

Un examen privé et ciblé a porté sur la mise à jour et les frontières pertinentes du dépôt. Il n’a pas établi l’existence d’un problème exploitable propre à la mise à jour. Une analyse par expressions régulières des correctifs des commits de la branche n’a trouvé aucune correspondance avec les motifs testés de clé privée, de jeton et de chaîne de connexion ; le contenu binaire et les formats de secrets non reconnus n’étaient pas couverts. Une vérification antérieure de l’historique a couvert 1 654 blobs texte, mais a ignoré 611 blobs binaires et deux blobs de plus de 2 Mio. Aucune de ces vérifications ne remplace une analyse dédiée des secrets dans l’historique complet.

Les requêtes à la base de données GitHub Advisory ont couvert 359 versions distinctes provenant de l’environnement local de validation Python et des graphes de dépendances npm et NuGet en cache. Les résultats sont conservés en privé pour examen par les responsables de maintenance. Il s’agit d’instantanés des versions résolues, et non d’un audit de toutes les versions autorisées par les manifestes ni de toutes les dépendances propres aux plateformes. Les paramètres de sécurité du dépôt n’ont pas pu être déterminés.

## Références

- [Référence du SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guide de migration du SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Conseils sur l’audio natif de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Guide de compilation de modèles personnalisés Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Générateur de modèles ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Étapes suivantes recommandées

1. Valider les modèles par défaut du projet C# et envisager les versions plus récentes d’Agent Framework après avoir consulté leurs notes de version.
2. Exécuter chaque exemple avec le modèle par défaut et tous les backends Zava sous Windows et macOS, notamment pour la diffusion en continu, les révisions, l’évaluation, la transcription et la qualité des résultats des appels d’outils. Consigner la variante de modèle et le matériel utilisé.
3. Valider de bout en bout le processus de conversion et d’enregistrement de Qwen3, ou le remplacer par une procédure actuelle vérifiée.
4. Revérifier les problèmes connus historiques sur le matériel concerné. Terminer les travaux distincts sur les problèmes, les demandes de tirage et la sécurité privée avant de déclarer que l’ensemble du dépôt a été validé.
5. Ajouter un workflow de demande de tirage indépendant des modèles, sous Windows et macOS, qui restaure les dépendances, compile et vérifie le code Python, exécute les tests Python et JavaScript ciblés, vérifie la syntaxe JavaScript et génère les trois projets C# projets# Test de fumée.

## Liste des actions pour les responsables de maintenance

- **Demandes de tirage:** L’instantané précédent ne recensait aucune demande de tirage ouverte. La mise à jour est maintenant ouverte sous le numéro #31 ; examiner les lacunes de validation qui y sont répertoriées avant de la fusionner.
- **Problèmes:** Demander aux auteurs des signalements des problèmes #29 et #30 de réessayer leurs installations respectives. Examiner la migration #7 avant de décider s’il faut la clôturer. Aucune clôture ni fusion n’est proposée sans confirmation d’un responsable de maintenance.
- **Projet en amont:** Le guide Microsoft Learn sur les modèles personnalisés renvoie vers un dépôt de recettes Olive indisponible. Signaler ce lien dans la documentation au projet en amont après avoir confirmé le canal approprié ; aucun problème n’a été signalé en amont.
- **État de la communauté et sécurité:** Envisagez les ressources standard de Microsoft en matière de sécurité `SECURITY.md` et de contribution, ainsi que les recommandations/d’assistance. Les paramètres de sécurité du dépôt n’ont pas été vérifiés. Un responsable de maintenance devrait vérifier et, le cas échéant, activer les alertes Dependabot et les mises à jour de sécurité, l’analyse des secrets avec protection lors des envois, ainsi que CodeQL.
- **Secrets:** Aucune analyse dédiée de l’historique complet des secrets n’était disponible ; aucune conclusion sur leur rotation ne peut donc être tirée.
- **Environnements d’exécution et modèles:** Terminer les exécutions avec les modèles par défaut, en particulier les cas d’allocation native JavaScript et de sélection du fournisseur C# ; les exécutions sous macOS et sur NPU restent à vérifier. Évaluer séparément les versions plus récentes d’Agent Framework.

### Projets de signalements en amont

Ces propositions de signalement en amont ne sont que des brouillons. Confirmer le dépôt approprié et reproduire le comportement avant de les soumettre.

**Allocation de contexte en JavaScript natif**

> **Titre:** La conversation native par défaut avec Phi-3.5 tente une allocation importante du cache de contexte
>
> Sous Windows x64, le SDK JavaScript Foundry Local 2.5.0 a chargé `Phi-3.5-mini-instruct-generic-cpu:2`, mais `ChatSession.processStreamingRequest()` a échoué lors de l’allocation d’un cache clé-valeur pour un contexte de 131 072 jetons. Une limite de sortie n’a pas permis de vérifier qu’une exécution avait abouti. Veuillez préciser comment limiter l’allocation du contexte natif et si la longueur de contexte indiquée pour le modèle est attendue.

**Sélection de modèle tenant compte du fournisseur# C**

> **Titre:** La variante TensorRT RTX a été sélectionnée après l’échec de la configuration du fournisseur CUDA
>
> Sous Windows x64 avec le SDK Foundry Local C# 2.5.0, le téléchargement du fournisseur CUDA a échoué alors que les autres fournisseurs étaient enregistrés. La recherche par défaut `phi-3.5-mini` a sélectionné une variante TensorRT RTX, dont le chargement a ensuite échoué parce que `onnxruntime-genai-cuda.dll` était absent. Veuillez préciser comment les applications doivent choisir une variante utilisable après une configuration partielle des fournisseurs.

**Lien vers la documentation sur les modèles personnalisés**

> **Titre:** Le guide de compilation de modèles personnalisés renvoie vers des recettes Olive indisponibles
>
> Le guide de compilation de modèles personnalisés Foundry Local renvoie vers un dépôt de recettes Olive qui renvoyait une erreur HTTP 404 lors de la vérification. Veuillez confirmer l’emplacement actuel des recettes et mettre à jour le lien. L’atelier renvoie vers la documentation Olive comme solution de remplacement temporaire.

**Métadonnées de durée audio JavaScript**

> **Titre:** Préciser les métadonnées de durée renvoyées par la transcription audio native
>
> Lors d’une vérification limitée au cache sous Windows x64 avec le SDK JavaScript Foundry Local 2.5.0 et `whisper-tiny`, un court fichier WAV a renvoyé du texte transcrit sans durée audio observée. Veuillez confirmer si des métadonnées de durée sont attendues et, le cas échéant, indiquer comment les obtenir. Reproduire le problème avec le SDK actuel avant de le signaler.

**Omissions sur les longs fichiers audio avec Whisper**

> **Titre:** Whisper medium peut omettre la majeure partie d’une requête audio de 30 secondes
>
> Sous Windows x64 avec le SDK Python 2.5.0 et `openai-whisper-medium-generic-cpu:4`, l’intervalle de 30 à 60 secondes de l’ `zava-full-project-walkthrough.wav` n’a renvoyé que `the` avec l’option anglaise. Deux requêtes distinctes de 15 secondes portant sur le même intervalle ont renvoyé nettement plus de paroles. Les exemples Python et JavaScript non modifiés ont également omis des passages dans leurs sorties complètes. Veuillez examiner la durée de requête attendue et déterminer si ce comportement est propre à la variante de modèle ou à l’environnement d’exécution. Il s’agit d’un brouillon ; aucun problème n’a été signalé en amont.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->