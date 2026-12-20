# Relatório de validação: atualização do SDK e do conteúdo

## Âmbito e resumo

Este relatório abrange o workshop Foundry Local de origem inglesa, os exemplos e os recursos de implementação. Regista as verificações concluídas e as áreas que não foi possível validar. As traduções geradas estão excluídas.

- Atualizados os exemplos de Python, JavaScript e C# Exemplos do SDK e documentação em inglês; as traduções geradas não foram editadas.
- No Windows x64, vários exemplos de Python foram executados com um modelo pequeno em cache. As avaliações com o modelo predefinido concluíram os dois conjuntos de avaliação de cinco casos nas três vertentes; as respostas finais de Python e JavaScript à chamada de ferramentas foram imprecisas, apesar de as chamadas às ferramentas terem sido bem-sucedidas.
- Os testes de regressão de Python e os testes de chamada de ferramentas de JavaScript baseados em simulações passaram. Os três projetos C# passaram compilações rigorosas depois de se selecionar o Agent Framework 1.28.0 para o projeto principal. As execuções isoladas de JavaScript exercitaram o SDK, a chamada de ferramentas e um pipeline Zava limitado com um modelo em cache.
- macOS, Windows ARM64/NPU, a conversão de modelos personalizados, a cobertura completa do modelo predefinido e o pipeline completo da interface de utilizador do Zava continuam por verificar.

## Ambiente de teste

As execuções reais observadas utilizaram o Windows x64 num Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 e o SDK Python 2.5.0. O Python Agent Framework era `1.0.0b261106`, e o SDK Python da OpenAI era 2.54.0. O manifesto do workshop instalado permite um intervalo de versões; estas são as versões efetivamente testadas.

O wheel do SDK Python 2.3.1, a versão mínima indicada no manifesto, declara as importações de áudio utilizadas pelo exemplo Whisper. Esta verificação estática não demonstra que o exemplo seja executado com esta versão mais antiga.

As verificações de JavaScript utilizaram Node.js 24.24.0 e o SDK JavaScript da OpenAI 4.104.0. As execuções iniciais utilizaram o SDK JavaScript do Foundry Local 1.2.4. As verificações posteriores, apenas com a cache, utilizaram o SDK 2.5.0, com ONNX Runtime 1.32.0 e ONNX Runtime GenAI 0.20.0 restaurados separadamente numa área temporária da sessão. As verificações de compilação C# utilizaram o .NET SDK 10.0.405.

Os testes anteriores de chat em Python com execução real substituíram em memória o alias do modelo e a cache para utilizar a variante `qwen2.5-0.5b` CPU em cache. Os ficheiros de exemplo continuam a utilizar os aliases documentados por predefinição. Os testes Whisper bem-sucedidos utilizaram `whisper-tiny`, não a predefinição do exemplo `whisper-medium`; as tentativas posteriores com o modelo predefinido são registadas abaixo.

As execuções reais de C# utilizaram uma cópia local da sessão do projeto principal, com as mesmas dependências do projeto do workshop. Essa cópia utilizou modelos em cache `qwen2.5-0.5b` ou `whisper-tiny` CPU, ignorou as transferências dos fornecedores de execução e falhou em vez de transferir um modelo em falta. Estas execuções não validam os aliases predefinidos nem a configuração de arranque sem modificações.

Nessa cópia, `dotnet run --no-build --project <copy> -- <command>` terminou com êxito para `chat`, `rag`, `agent`, `multi`, `toolcall` e `whisper` (com `samples/audio/zava-customer-inquiry.wav` transmitido explicitamente). O comando `eval` parou devido a JSON inválido do avaliador, após seis resultados. O êxito do processo não demonstra a qualidade das respostas.

A consola de conclusão do curso C# também foi testada numa cópia local da sessão, com o modelo pequeno em cache, transferências e novas tentativas desativadas e limites de instruções e tokens mais baixos. O pipeline foi concluído, mas o artigo ficou truncado e continha afirmações imprecisas. A cópia foi compilada sem metadados SourceLink por estar fora de um checkout Git; o projeto real já tinha passado uma compilação rigorosa.

As execuções reais de JavaScript utilizaram cópias isoladas e uma cópia local de `qwen2.5-0.5b`. Para a conclusão do curso, as cópias substituíram o alias predefinido por esse modelo de CPU, exigiram um modelo já em cache, desativaram as transferências e novas tentativas e reduziram os limites de instruções e tokens. A cópia Web também utilizou uma porta efémera de loopback. O pipeline CLI limitado foi repetido com o SDK 2.5.0. Estas execuções não demonstram o comportamento com o modelo predefinido, o ciclo de feedback completo nem a qualidade integral das respostas.

## Inventário

O inventário abrange os ficheiros de origem inglesa controlados e identifica testes específicos, não uma cobertura de testes abrangente. As datas do último commit referem-se a este ramo. As traduções geradas e as imagens traduzidas estão excluídas.

| Caminho | Tipo | Linguagem/de execução | Ficheiro de dependências | Testes | Último commit |
|---|---|---|---|---|---|
| `.gitignore` | Configuração | Vários | — | N/A | 2026-03-10 |
| `AGENTS.md` | Documentação | Markdown/texto | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Documentação | Markdown/texto | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Documentação | Markdown/texto | — | N/A | 2026-12-13 |
| `LICENSE` | Documentação | Markdown/texto | — | N/A | 2026-03-06 |
| `README.md` | Documentação | Markdown/texto | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Documentação | Markdown/texto | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Exemplo | .NET | `csharp/csharp.csproj` | Não | 2026-12-13 |
| `csharp/BasicChat.cs` | Exemplo | .NET | `csharp/csharp.csproj` | Não | 2026-12-13 |
| `csharp/MultiAgent.cs` | Exemplo | .NET | `csharp/csharp.csproj` | Não | 2026-12-13 |
| `csharp/Program.cs` | Exemplo | .NET | `csharp/csharp.csproj` | Não | 2026-03-11 |
| `csharp/RagPipeline.cs` | Exemplo | .NET | `csharp/csharp.csproj` | Não | 2026-12-13 |
| `csharp/SingleAgent.cs` | Exemplo | .NET | `csharp/csharp.csproj` | Não | 2026-12-13 |
| `csharp/ToolCalling.cs` | Exemplo | .NET | `csharp/csharp.csproj` | Não | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Exemplo | .NET | `csharp/csharp.csproj` | Específico | 2026-12-13 |
| `csharp/csharp.csproj` | Configuração | .NET | `csharp/csharp.csproj` | Não | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Recurso | Imagem | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Recurso | Imagem | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Recurso | Imagem | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Recurso | Imagem | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Recurso | Imagem | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Recurso | Imagem | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Recurso | Imagem | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Recurso | Imagem | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Recurso | Imagem | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Recurso | Imagem | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Recurso | Imagem | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Recurso | Imagem | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Recurso | Imagem | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Recurso | Imagem | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Recurso | Imagem | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Recurso | Imagem | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Recurso | Imagem | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Recurso | Imagem | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Exemplo | Node.js | `javascript/package.json` | Específico | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Teste | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Exemplo | Node.js | `javascript/package.json` | Não | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Exemplo | Node.js | `javascript/package.json` | Não | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Exemplo | Node.js | `javascript/package.json` | Específico | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Teste | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Exemplo | Node.js | `javascript/package.json` | Específico | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Teste | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Exemplo | Node.js | `javascript/package.json` | Não | 2026-12-13 |
| `javascript/foundry-local.mjs` | Exemplo | Node.js | `javascript/package.json` | Não | 2026-12-13 |
| `javascript/package.json` | Configuração | Node.js | `javascript/package.json` | Não | 2026-12-13 |
| `labs/part1-getting-started.md` | Laboratório | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Laboratório | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Laboratório | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Laboratório | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Laboratório | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Laboratório | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Laboratório | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Laboratório | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Laboratório | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Laboratório | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Laboratório | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Laboratório | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Laboratório | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Configuração | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Exemplo | Python | `python/requirements.txt` | Específico | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Exemplo | Python | `python/requirements.txt` | Não | 2026-12-13 |
| `python/foundry-local-rag.py` | Exemplo | Python | `python/requirements.txt` | Não | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Exemplo | Python | `python/requirements.txt` | Específico | 2026-12-13 |
| `python/foundry-local-whisper.py` | Exemplo | Python | `python/requirements.txt` | Específico | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Exemplo | Python | `python/requirements.txt` | Não | 2026-12-13 |
| `python/foundry-local.py` | Exemplo | Python | `python/requirements.txt` | Não | 2026-12-13 |
| `python/requirements.txt` | Configuração | Python | `python/requirements.txt` | Não | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Teste | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Teste | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Teste | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Teste | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Teste | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Teste | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Recurso | Áudio/documentação | Consulte o README de áudio | Não | 2026-03-11 |
| `samples/audio/generate_samples.py` | Script | Python | Consulte o README de áudio | Focado | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Recurso | Áudio/documentação | Consulte o README de áudio | Não | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Recurso | Áudio/documentação | Consulte o README de áudio | Não | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Recurso | Áudio/documentação | Consulte o README de áudio | Não | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Recurso | Áudio/documentação | Consulte o README de áudio | Não | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Recurso | Áudio/documentação | Consulte o README de áudio | Não | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Recurso | Áudio/documentação | Consulte o README de áudio | Não | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Teste | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Teste | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Configuração | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Teste | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Script | PowerShell | — | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Aplicação | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Aplicação | Python | `zava-creative-writer-local/src/api/requirements.txt` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Aplicação | Python | `zava-creative-writer-local/src/api/requirements.txt` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Aplicação | Python | `zava-creative-writer-local/src/api/requirements.txt` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Aplicação | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Aplicação | Python | `zava-creative-writer-local/src/api/requirements.txt` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Aplicação | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Aplicação | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Configuração | Python | `zava-creative-writer-local/src/api/requirements.txt` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Aplicação | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Configuração | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Aplicação | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Configuração | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Aplicação | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Aplicação | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Aplicação | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Configuração | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Aplicação | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Aplicação | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Aplicação | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Aplicação | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Focado | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Aplicação | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Teste | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Teste | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Teste | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Teste | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | IU | Browser | — | Não | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | IU | Browser | — | Não | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | IU | Browser | — | Não | 2026-03-11 |

Não foi encontrado nenhum `.github/` diretório, fluxo de trabalho de CI do repositório, configuração do Dependabot, fluxo de trabalho do CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` nem `CONTRIBUTING.md` foi encontrado no checkout. As definições do repositório e as funcionalidades de segurança ao nível da organização não foram verificadas.

## Mapa de laboratórios para código

| Parte | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Exercícios de CLI | Exercícios de CLI | Exercícios de CLI |
| 2–3: SDK e chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Agente único | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Vários agentes | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Projeto final Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Avaliação | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Modelos personalizados | Comandos de laboratório e exemplos em linha | Comandos de laboratório e exemplos em linha | Comandos de laboratório e exemplos em linha |
| 11: Invocação de ferramentas | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: IU Web | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Conclusão | Resumo | Resumo | Resumo |

A Parte 12 partilha os ficheiros em `zava-creative-writer-local/ui/`. A Parte 9 utiliza `samples/audio/`. As Partes 1, 10 e 13 não têm um ficheiro de exemplo dedicado em cada linguagem. Os ficheiros mapeados existem; esta verificação não demonstra que todos os excertos tenham sido executados.

## Resultados por parte e percurso

| Parte | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Foram observados no Windows os comandos da CLI para a versão, o catálogo e as informações do modelo. A execução interativa do modelo predefinido não foi novamente verificada. | A mesma CLI. | A mesma CLI. |
| 2–3: SDK e chat | O gestor do SDK, o carregamento do modelo, o endpoint descoberto dinamicamente e o chat transmitido em fluxo foram executados com o modelo pequeno em cache. | Uma cópia apenas de cache do exemplo de chat nativo do SDK 2.5.0 transmitiu uma resposta. O alias predefinido não foi testado nessa execução e a resposta continha erros factuais. | O exemplo de chat predefinido foi executado com êxito após a configuração do fornecedor. |
| 4: RAG | O exemplo foi executado com o modelo pequeno em cache. A qualidade da saída não foi avaliada sistematicamente. | Foi executada uma cópia limitada do SDK 2.5.0 com o modelo em cache, mas esta incluiu detalhes de instalação ausentes do contexto recuperado. | O exemplo RAG predefinido foi executado após a configuração do fornecedor; a qualidade da fundamentação não foi avaliada sistematicamente. |
| 5–6: Agentes | Os exemplos de agente único e de vários agentes foram executados com o modelo pequeno em cache. Foram observadas respostas completas e transmitidas em fluxo do Agent Framework; uma sessão de dois turnos recordou o nome indicado no primeiro turno. | Cópias limitadas do SDK 2.5.0 concluíram chamadas de agente único e de vários agentes com o modelo em cache; a saída de vários agentes foi truncada. | Os exemplos predefinidos de agente único e de vários agentes foram concluídos após a configuração do fornecedor; a qualidade da saída não foi avaliada sistematicamente. |
| 7: Projeto final Zava | Os testes de agentes simulados abrangem os critérios de aceitação e duas rondas de revisão. O pipeline completo com API real não foi executado. | Uma cópia limitada da CLI com o modelo em cache concluiu a pesquisa, a consulta de produtos, a redação e a edição com o SDK 2.5.0. As predefinições e as revisões não foram testadas. | Uma cópia limitada da consola com o modelo em cache concluiu o pipeline. O artigo foi truncado e continha imprecisões; as predefinições e as revisões continuam por verificar. |
| 8: Avaliação | O modelo predefinido concluiu ambas as grelhas de avaliação de cinco casos. Uma execução anterior com um modelo pequeno foi interrompida após sete resultados devido a uma saída inválida do avaliador. | O modelo predefinido concluiu ambas as grelhas de avaliação de cinco casos. Uma execução anterior limitada com um modelo pequeno foi interrompida após um resultado devido a uma saída inválida do avaliador. | Após a configuração bem-sucedida do fornecedor, o modelo predefinido concluiu ambas as grelhas de avaliação de cinco casos. Uma execução anterior com o modelo em cache foi interrompida após seis resultados devido a uma saída inválida do avaliador. |
| 9: Whisper | O exemplo `whisper-medium` predefinido devolveu texto para os seis ficheiros WAV com segmentação, mas a transcrição longa continha omissões. A precisão da transcrição completa não foi avaliada. | O exemplo `whisper-medium` predefinido devolveu texto para os seis ficheiros WAV com segmentação, mas a transcrição longa continha omissões. A precisão da transcrição completa não foi avaliada. | Uma cópia de validação selecionada para CPU `whisper-medium` transcreveu os seis ficheiros na comparação abaixo. A variante CUDA predefinida foi carregada, mas a transcrição falhou no primeiro ficheiro porque as dependências de execução não estavam disponíveis. |
| 10: Modelos personalizados | A conversão, o registo e a inferência do Qwen3 não foram executados. | A inferência de modelos personalizados não foi executada. | A inferência de modelos personalizados não foi executada. |
| 11: Invocação de ferramentas | O modelo em cache pediu `get_weather`; a resposta final afirmou incorretamente que tinha ocorrido um erro. | Os testes baseados em simulações abrangem a conversa com o resultado da ferramenta e uma resposta direta. Uma execução do SDK 2.5.0 com o modelo em cache pediu `get_weather`, mas a resposta final afirmou incorretamente que tinha ocorrido um erro. | A cópia de validação pediu `get_weather`, mas a resposta final afirmou incorretamente que tinha ocorrido um erro. |
| 12: IU Web | Uma execução predefinida do FastAPI transmitiu NDJSON válido e texto do redator no Edge, mas não chegou ao editor no espaço de dez minutos. | Uma execução Web predefinida transmitiu NDJSON válido e texto do redator no Edge, mas não chegou ao editor no espaço de dez minutos. | Uma execução Web predefinida transmitiu NDJSON válido no Edge e chegou a uma revisão solicitada pelo editor. A resposta seguinte do editor era inválida e a IU apresentou um erro; ainda assim, todas as etiquetas permaneceram `done`. A conclusão bem-sucedida não foi verificada. |

A Parte 13 e o restante conteúdo inalterado do workshop ficaram fora desta revisão de atualização focada. Um estado «não executado» não constitui um resultado aprovado.

### Verificações adicionais com o modelo predefinido

Estas verificações foram executadas no Windows x64 com as transferências do modelo e do fornecedor de execução ativadas. Não estabelecem resultados noutras plataformas ou hardware.

| Área | Resultado observado |
|---|---|
| Chat e RAG em Python | Os exemplos documentados de `phi-3.5-mini` chat e RAG produziram respostas. O redirecionamento da saída do chat falhou inicialmente devido à codificação da consola do Windows; a definição de `PYTHONUTF8=1` permitiu concluir o chat. A qualidade da resposta RAG não foi avaliada sistematicamente. |
| Invocação de ferramentas em Python | O exemplo predefinido `qwen2.5-0.5b` pediu a ferramenta meteorológica, mas deu uma resposta final incorreta. Uma cópia local da sessão que alterava apenas a instrução pediu a ferramenta de população e devolveu 8,8 milhões. A saída redirecionada exigiu UTF-8. |
| Invocação de ferramentas em Python / Qwen3 | Cópias em memória que utilizavam `qwen3-0.6b` pediram as ferramentas meteorológica e de população para as respetivas instruções. Ambas devolveram inicialmente respostas finais vazias. Uma execução meteorológica subsequente com o exemplo atualizado apresentou o resultado da ferramenta e terminou com um erro explícito de resposta vazia. |
| Chamadas de ferramentas em Python / Phi-4-mini | Uma cópia em memória que utilizou `phi-4-mini` transferiu e carregou o modelo, mas devolveu um pedido de função em JSON textual como resposta direta, em vez de uma chamada de ferramenta estruturada. A ferramenta não foi executada. |
| Agente Python e FastAPI | As primeiras tentativas com as predefinições falharam após erros de transporte do catálogo, indicando que o modelo selecionado não foi encontrado. Isto não prova que os aliases não existam. Uma tentativa posterior com FastAPI carregou o modelo predefinido e serviu a interface partilhada no Edge sem interface gráfica. O pedido do artigo devolveu HTTP 200 e 789 registos NDJSON válidos, incluindo texto do redator transmitido em fluxo; as etiquetas do investigador e do marketing chegaram a `done`, enquanto a do redator permaneceu em `running` e a do editor em `waiting`. O pedido não foi concluído em dez minutos, pelo que o ciclo de feedback do avaliador não foi verificado. |
| Whisper em Python | A primeira execução com as predefinições `whisper-medium` falhou após erros de transporte do catálogo. Uma tentativa posterior com salvaguardas transferiu o modelo, devolveu texto para os seis ficheiros WAV e terminou com êxito; o ficheiro mais longo foi dividido em nove segmentos, mas o resultado omitiu passagens substanciais. A precisão integral da transcrição não foi avaliada. |
| Avaliação em Python | Depois de uma execução inicial ter sido interrompida devido à pressão sobre a memória, uma execução com salvaguardas do modelo predefinido de `phi-3.5-mini` CPU concluiu ambos os conjuntos de avaliação de cinco casos. A pontuação combinada de referência foi 0.95 e a especializada foi 0.97; o avaliador baseado no modelo atribuiu 5/5 a todas as dez respostas. Estas pontuações automáticas não comprovam a qualidade das respostas. |
| Chat em JavaScript | O modelo predefinido `phi-3.5-mini` foi transferido e carregado, mas a geração nativa falhou ao alocar uma cache de valores-chave para o contexto de 131,072 tokens do modelo. Uma tentativa com um limite de saída inferior gerou uma resposta, mas foi interrompida antes de se confirmar a conclusão, quando as verificações simultâneas quase esgotaram a memória disponível. Uma nova tentativa com salvaguardas foi interrompida quando a memória livre desceu abaixo do limite de segurança. Não se verificou que o limite resolvesse o problema. |
| Avaliação em JavaScript | O modelo predefinido `phi-3.5-mini` concluiu ambos os conjuntos de avaliação de cinco casos. A pontuação combinada de referência foi 0.95 e a especializada foi 0.97; o avaliador baseado no modelo atribuiu 5/5 a todas as dez respostas. Estas pontuações automáticas não comprovam a qualidade das respostas. |
| Chamadas de ferramentas em JavaScript | O exemplo predefinido `qwen2.5-0.5b` solicitou a ferramenta meteorológica e apresentou o resultado simulado, mas a resposta final alegou incorretamente que tinha ocorrido um erro. |
| Chamadas de ferramentas em JavaScript / Qwen3 | Uma cópia isolada que alterava apenas o alias para `qwen3-0.6b` solicitou a ferramenta meteorológica e apresentou o resultado, mas terminou com o novo erro explícito de resposta vazia. |
| Chamadas de ferramentas em JavaScript / Phi-4-mini | Uma cópia isolada que alterava apenas o alias para `phi-4-mini` foi interrompida depois de a transferência do modelo não ter sido concluída em oito minutos. As chamadas de ferramentas não foram testadas. |
| Whisper em JavaScript | O exemplo predefinido utilizou `openai-whisper-medium-generic-cpu:4`, devolveu texto para os seis ficheiros WAV e terminou com êxito. A gravação mais longa foi dividida em nove segmentos; o resultado continha omissões e a precisão integral da transcrição não foi avaliada. |
| Web em JavaScript | O backend predefinido falhou inicialmente após erros de transporte do catálogo; uma nova tentativa carregou o modelo predefinido de CPU e serviu a interface partilhada no Edge sem interface gráfica. O pedido do artigo devolveu HTTP 200 e 724 registos NDJSON válidos, incluindo texto do redator transmitido em fluxo; as etiquetas do investigador e do marketing chegaram a `done`, enquanto a do redator permaneceu em `running` e a do editor em `waiting`. O pedido não foi concluído em dez minutos, pelo que o ciclo de feedback do avaliador não foi verificado. |
| C# chat, RAG e agentes | A configuração inicial do chat falhou quando o SDK selecionou um modelo TensorRT RTX após uma falha na transferência do fornecedor CUDA. Após a configuração bem-sucedida do fornecedor, os comandos `chat`, `rag`, `agent` e `multi` inalterados foram concluídos com `phi-3.5-mini-instruct-trtrtx-gpu:2`. A qualidade dos resultados não foi avaliada sistematicamente. |
| C# web | Uma execução inicial selecionou uma variante TensorRT RTX após uma falha na transferência do fornecedor CUDA; o carregamento do modelo falhou porque faltava a biblioteca CUDA. Uma nova tentativa concluiu posteriormente a configuração do fornecedor e serviu a interface no Edge sem interface gráfica. O pedido do artigo devolveu HTTP 200 e 3,016 registos NDJSON válidos. O editor pediu uma revisão, que voltou a executar a pesquisa e a redação, mas a resposta seguinte do editor era inválida e a interface apresentou um erro, mantendo-se as quatro etiquetas em `done`. |
| C# chamadas de ferramentas | Numa execução posterior, a configuração do fornecedor de execução foi dada como bem-sucedida e o modelo predefinido `qwen2.5-0.5b` foi transferido, mas a variante OpenVINO NPU selecionada não carregou porque uma função experimental do ONNX Runtime não estava disponível. Não se chegou à chamada da ferramenta nem à resposta final. |
| C# avaliação | Após a configuração do fornecedor de execução ter sido dada como bem-sucedida, o modelo predefinido `phi-3.5-mini-instruct-trtrtx-gpu:2` concluiu ambos os conjuntos de avaliação de cinco casos. A pontuação combinada de referência foi 0.93 e a especializada foi 0.94; o avaliador baseado no modelo atribuiu 5/5 a todas as dez respostas. Estas pontuações automáticas não comprovam a qualidade das respostas. |
| C# Whisper | A transferência e o `whisper-medium` carregamento do modelo predefinido `openai-whisper-medium-cuda-gpu:3` foram bem-sucedidos após a configuração do fornecedor. A transcrição falhou no primeiro ficheiro WAV: o runtime indicou que `nvrtc64_120_0.dll` estava em falta e apresentou um erro do grafo Flash Attention do cuDNN. |
| Compilador da Parte 10 | `onnxruntime-genai` 0.20.0 foi instalado, mas a ajuda do compilador falhou porque `onnx_ir` estava em falta. A instalação dos pré-requisitos do compilador a partir da origem de pacotes configurada encontrou timeouts TLS e uma incompatibilidade na integridade de um pacote. Uma tentativa subsequente voltou a falhar na verificação de integridade; não se contornou essa verificação. A configuração do modelo no Hugging Face estava acessível, mas a conversão, o registo da cache e a inferência não foram executados. |

### Seguimento da Parte 9 sobre áudio longo

As execuções originais com as predefinições, em Python e JavaScript, omitiram ambas passagens substanciais de `zava-full-project-walkthrough.wav` apesar de imprimirem a frase final. Uma verificação independente e limitada com o SDK Python 2.5.0 utilizou a mesma variante do modelo `openai-whisper-medium-generic-cpu:4` e a opção para inglês no segmento dos 30 aos 60 segundos da gravação. Devolveu apenas `the`. A divisão desse mesmo intervalo em dois pedidos de 15 segundos devolveu muito mais do texto presente na referência do gerador. Este único segmento não permitiu determinar um tamanho de segmento fiável.

Antes de uma execução A/B posterior, a comparação definiu **recuperação ordenada de palavras** como a subsequência comum mais longa de tokens de palavras alfanuméricos ASCII em minúsculas, dividida pelo número de tokens da referência em `samples/audio/generate_samples.py`. Isto ignora maiúsculas e pontuação, mas não normaliza números ditos em voz alta nem nomes de produtos; mede a sobreposição de palavras, não o significado nem a precisão factual. Uma alteração para 15 segundos exigia uma melhoria de pelo menos 0.05 na média não ponderada dos seis ficheiros em cada percurso concluído, sem que nenhum ficheiro diminuísse mais de 0.02. São critérios práticos, não garantias estatísticas.

Cópias locais à sessão dos exemplos em Python, JavaScript e C# processaram os seis ficheiros WAV incluídos no repositório em Windows x64, com o SDK 2.5.0, a opção para inglês e `openai-whisper-medium-generic-cpu:4`, uma vez com segmentos de 30 segundos e outra com segmentos de 15 segundos. As cópias utilizaram uma cache de modelos local à sessão; o C# selecionou explicitamente a variante de CPU e ignorou as transferências de fornecedores. O lote de 15 segundos chegou ao último ficheiro antes de o limite de cinco minutos o interromper; esse ficheiro foi concluído separadamente numa nova sessão, com o mesmo modelo e tamanho de segmento. As pontuações de recuperação arredondadas foram idênticas nos três percursos:

| Gravação | 30 segundos | 15 segundos |
|---|---:|---:|
| Pedido de cliente | 1.000 | 1.000 |
| Apresentação completa do projeto | 0.717 | 0.752 |
| Avaliação de produto | 0.926 | 0.543 |
| Planeamento do projeto | 0.876 | 0.570 |
| Chamada de apoio | 0.988 | 0.988 |
| Preparação de oficina | 0.940 | 0.933 |
| **Média não ponderada** | **0.908** | **0.798** |

Os segmentos mais curtos melhoraram a pontuação do ficheiro longo, mas reduziram-na substancialmente em dois outros ficheiros, pelo que o critério definido antecipadamente não foi cumprido e os exemplos mantêm segmentos de 30 segundos. Trata-se de execuções únicas por configuração numa variante de CPU, com o ficheiro final de C# executado separadamente; não demonstram paridade geral, precisão nem a causa das omissões. Compare as transcrições completas com as respetivas gravações.

### Comparação repetida da Parte 8

Foi executada mais uma avaliação inalterada com o modelo predefinido, sequencialmente em cada percurso, na mesma máquina Windows x64 e com o mesmo conjunto de dados, variantes de prompt, versões do SDK e variantes do modelo das execuções concluídas acima. Python e JavaScript utilizaram `Phi-3.5-mini-instruct-generic-cpu:2`; C# utilizou `phi-3.5-mini-instruct-trtrtx-gpu:2`. As três repetições foram concluídas.

Antes das repetições, esta verificação definiu tolerâncias práticas para os valores apresentados e arredondados: uma diferença absoluta máxima de 0.05 para as pontuações combinadas, de 0.10 para cada pontuação de regra e de um ponto para cada pontuação do avaliador de 1 a 5. O limite combinado corresponde a um critério de cinco pontos percentuais; o limite das regras permite uma pequena alteração na cobertura discreta de palavras-chave, e o limite do avaliador permite um passo ordinal. Estas são opções de comparação, não limites estabelecidos estatisticamente nem garantias de qualidade.

| Percurso | Combinada de referência: primeira → repetição | Combinada especializada: primeira → repetição | Comparação por caso |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | As dez pontuações de regras, as pontuações do avaliador, as frações de palavras-chave e os controlos de comprimento/e de termos proibidos não sofreram alterações. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | As dez pontuações de regras, as pontuações do avaliador, as frações de palavras-chave e os controlos de comprimento/e de termos proibidos não sofreram alterações. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Sete das dez pontuações de regras mudaram; três ultrapassaram a tolerância de 0.10 por caso. As dez pontuações do avaliador mantiveram-se em 5/5, e os controlos de comprimento não sofreram alterações. Uma verificação de termos proibidos mudou de reprovada para aprovada. |

Para C#, as pontuações de regras alteradas foram: casos de referência 2: 0.87 → 1.00, 3: 0.93 → 0.87 e 4: 0.87 → 1.00; casos especializados 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 e 4: 0.67 → 0.93. A alteração relativa a termos proibidos ocorreu no caso especializado 4. Todas as alterações das pontuações combinadas ficaram dentro do critério de 0.05; a variação por caso em C# ultrapassou o respetivo critério para a pontuação de regras, apesar do resultado agregado. Os exemplos não definem um limiar geral de aprovação por caso.

São observações de duas execuções por percurso, não uma prova de reprodutibilidade geral nem de precisão factual. Pontuações apresentadas idênticas não demonstram que as respostas do modelo tenham sido idênticas.

## Verificações e limitações

| Verificação | Resultado |
|---|---|
| `python -m unittest discover -s python/tests -v` | Foram aprovados quinze testes específicos em Python, incluindo a apresentação do resultado da ferramenta e o tratamento de respostas vazias, o tratamento de erros do gerador de áudio, a análise das respostas do avaliador, a divisão de ficheiros WAV longos em segmentos, a limpeza do fluxo do redator e o enquadramento das revisões pelo orquestrador. |
| Verificações de regressão do editor do projeto final | Dois testes Python, dois testes JavaScript e um teste# em C abrangem decisões do editor aceites, revistas e malformadas. Os testes Python e JavaScript também abrangem eventos de erro nos percursos inicial e de revisão. Ambos os projetos finais em C# foram compilados tratando os avisos como erros. |
| Verificações de regressão da divisão de WAV em segmentos | Foram aprovados nove testes configurados para vários percursos, incluindo os cabeçalhos dos seis ficheiros WAV incluídos no repositório, segmentos canónicos e preenchidos, preservação byte a byte do PCM e rejeição de entradas malformadas em JavaScript e C#. A execução apenas em JavaScript aprovou quatro testes e ignorou cinco casos comuns aos vários percursos quando os respetivos testes auxiliares não estavam configurados. |
| Compilação de Python | Foram compilados os 20 ficheiros Python de origem inglesa sob controlo de versões, utilizando caminhos de saída isolados e curtos. |
| Verificação rápida da aplicação Web em Python | Com agentes simulados, um cliente de teste FastAPI devolveu os ficheiros correspondentes da interface partilhada e 30 registos NDJSON válidos para um pedido de artigo com duas revisões. Isto não testou um modelo ativo nem um navegador. |
| `node --test` nos testes de chamadas de ferramentas e de avaliação | Foram aprovados cinco testes numa instalação isolada do SDK 2.5.0, incluindo o teste de regressão acrescentado para respostas vazias; as respostas da API foram simuladas. |
| Verificações das dependências de JavaScript | Instalações temporárias de ambos os manifestos JavaScript resolveram o SDK 2.5.0 e as restrições de dependências declaradas. As consultas de avisos de segurança para ambos os grafos de dependências resolvidos não indicaram problemas; não se sabe se as fontes de avisos eram completas. Não foram gerados ficheiros de bloqueio no repositório. |
| `node --check` | Os 18 ficheiros JavaScript passaram as verificações de sintaxe. Depois de restaurar a carga nativa correspondente para uma área temporária, uma verificação isolada do SDK e execuções selecionadas com modelos em cache foram iniciadas com êxito. |
| Verificação rápida da aplicação Web em JavaScript | Uma cópia isolada foi iniciada com `node --no-warnings server.mjs` e um modelo em cache. Um pedido `POST /api/article` com tempo limitado devolveu 200, com eventos do pipeline e do redator parcial. Após a correção do caminho, `GET /` e `GET /app.js` devolveram 200 e corresponderam aos ficheiros da interface partilhada; o pedido POST não foi repetido. |
| `dotnet build -warnaserror` | Ambos os projetos finais foram restaurados e compilados após uma atualização das dependências de compilação. O projeto principal foi restaurado e compilado com Agent Framework 1.28.0 e OpenAI 2.15.0. A versão 1.29.0 tinha sido selecionada como a versão estável mais recente, mas não estava disponível na origem configurada (`NU1102`); o comportamento em tempo de execução não foi verificado. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | O comando não comunicou pacotes vulneráveis com as fontes atuais. Isto não demonstra que as fontes contenham uma base de dados completa de avisos de segurança. |
| Compilação de compatibilidade do projeto principal | Uma cópia local da sessão compilada com o catálogo da Parte 2, a conversa da Parte 5 e os snippets de título da Parte 6, usando o Agent Framework 1.28.0. Um harness separado passou 12 casos do analisador do avaliador nesta cópia. |
| C# verificação sem RID | No Windows x64, uma cópia do projeto local à sessão, sem a propriedade `RuntimeIdentifier` , foi compilada com os avisos tratados como erros. Em seguida, executou uma conversa com modelo em cache usando o SDK 2.5.0; ARM64 e macOS continuam por verificar. |
| Ruff | Os exemplos, testes, gerador de áudio e API do projeto final em Python passaram `ruff check` após a resolução de nove problemas. |
| Documentação | Uma verificação das ligações locais em Markdown e HTML, das referências a imagens e das âncoras locais não encontrou falhas entre 136 referências. Depois de corrigida a ligação da plataforma, 58 URLs públicas e as respetivas âncoras referenciadas responderam com êxito. Foram excluídos nove exemplos locais, três identificadores de espaço de nomes XML e um URL de serviço de pacotes. A verificação não abrange todos os formatos de ligações Markdown nem executa todos os snippets. |
| Recursos de imagem e áudio | As 18 imagens controladas pelo sistema de versões foram analisadas como SVG ou passaram as verificações de CRC e de fluxo de imagem PNG. Os cabeçalhos dos seis ficheiros WAV controlados pelo sistema de versões eram legíveis. Uma execução de teste no Windows gerou seis ficheiros WAV com pyttsx3 2.99; o script atualizado gerou e verificou separadamente um WAV curto e ignorou-o corretamente na segunda execução. |
| CLI do Mermaid | Uma instalação de teste do manifesto raiz, com os scripts desativados, gerou um pequeno diagrama de teste em SVG usando um navegador Edge local já existente. O repositório não contém ficheiros de código-fonte `.mmd` controlados pelo sistema de versões. |
| Recursos gerados | Não foram incluídos ficheiros traduzidos, recursos de modelos nem áudio gerado nos commits de atualização. |
| Script de validação de NPU | `tests/validate-npu-workaround.tests.ps1` passou com casos de sucesso e falha simulados no Windows PowerShell e no PowerShell 7. No Windows x64, a verificação prévia real parou em `NU1102` antes de executar os exemplos; a execução em NPU não foi comprovada. |

O primeiro pedido Whisper em Python, sem divisão em segmentos, truncou uma gravação de 34,9 segundos. Com divisão em segmentos, uma gravação de 251,8 segundos chegou à frase final. As três implementações devolveram texto para as seis gravações incluídas no pacote, usando cópias de validação com `whisper-tiny` apenas o conteúdo em cache. Isto é um indício de melhor cobertura, não um teste completo da qualidade da transcrição ou da paridade entre linguagens. JavaScript e C# localizam agora os blocos de formato RIFF e de dados; Python usa o analisador padrão `wave` .

Nas verificações dos seis ficheiros, os comandos foram `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` e `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. As cópias usaram o diretório WAV incluído no pacote e o modelo de CPU em cache, recusando transferências de modelos; não testaram a configuração `whisper-medium` predefinida. A execução completa da descoberta de testes JavaScript foi impedida pela ausência de dependências do checkout noutros dois testes; os testes direcionados de WAV e do editor passaram.

Os exemplos de avaliação aceitam agora uma pontuação JSON simples ou uma pontuação identificável de forma explícita em texto não JSON, e assinalam quando falta o raciocínio. As outras respostas inválidas do avaliador interrompem a execução em vez de gerarem uma pontuação predefinida. Os laboratórios revistos seguem a estrutura existente do workshop e acrescentam explicações e ressalvas direcionadas, mas a lista de verificação completa para a redação destinada a principiantes — incluindo exemplos de código progressivos e introduções às secções — não é cumprida de forma uniforme. É necessária uma revisão pedagógica adicional antes de se afirmar a conformidade total com o estilo.

## Estado dos problemas e dos pedidos de integração

A consulta só de leitura de 2026-12-13 devolveu três problemas abertos, nenhum pedido de integração aberto e nenhum problema encerrado nos 90 dias anteriores. Os três problemas abertos não tinham etiquetas nem responsáveis; #o n.º 7 não tinha atividade há mais de 60 dias. As recomendações abaixo não são ações no GitHub.

| Problema | Parte / linguagem | Categoria | Gravidade | Estado | Duplicado / a montante | Ação recomendada |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | SDK de Python | SDK/Alteração da API | Alta | Confirmado em relação a `origin/main`: a dependência e as importações 0.x referidas continuam presentes. O ramo de atualização migra os exemplos. | — | Rever a migração antes de decidir se o problema deve ser encerrado. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Instalação / Windows ARM64 | Hardware / instalador | Alta | A falha de instalação original não foi reproduzida em ARM64. O recurso de versão indicado devolveu HTTP 200 a um pedido HEAD. | Relacionado com #29; a equivalência subjacente não foi confirmada. | Pedir um resultado de instalação ARM64 recente antes de decidir o que fazer. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Instalação / Windows x64 | Instalador | Alta | A captura de ecrã original mostra um 404. O recurso de versão indicado devolveu HTTP 200 a um pedido HEAD; não foi feita uma nova tentativa de instalação. | Relacionado com #29; a arquitetura é diferente. | Pedir um resultado de instalação x64 recente antes de decidir o que fazer. |

| PI | Título | Tipo | CI | Conflitos | Risco | Ação recomendada |
|---|---|---|---|---|---|---|
| — | Não foram devolvidos pedidos de integração abertos | — | — | — | — | Nenhuma ação. |

Não foram feitas alterações a etiquetas, comentários, encerramentos ou integrações. Os estados dos problemas acima são um retrato pontual, não uma reprodução exaustiva.

## Constatações sobre conteúdo e validação

| ID | Área | Constatação | Categoria | Gravidade | Decisão / evidência | Problema associado |
|---|---|---|---|---|---|---|
| C1 | Parte 8 / todas as implementações | A saída do avaliador podia fazer o Python falhar ou produzir silenciosamente uma pontuação predefinida. | Exemplo com falhas | Média | Corrigida a análise e adicionados testes Python e JavaScript específicos. As execuções com o modelo predefinido e uma repetição concluíram ambas os três cartões de pontuação em todas as implementações; as execuções anteriores com um modelo pequeno pararam devido a saídas inválidas do avaliador. C# apresentou variações entre casos na repetição; a reprodutibilidade mais ampla continua por verificar. | — |
| C2 | Parte 10 | O repositório de receitas Olive associado devolveu HTTP 404. | Ligação inválida | Baixa | A ligação foi substituída por documentação Olive acessível; o guia atual do Microsoft Learn continua a apontar para o repositório indisponível. Um relato a montante é uma possibilidade, mas não foi apresentado. | — |
| C3 | Script de validação de NPU | O script usava um caminho fixo para um checkout local e afirmava resultados históricos relativos ao dispositivo, à versão e à execução. | Script | Média | Corrigidos os caminhos e os relatórios, adicionada uma verificação prévia da compilação e identificados os indicadores dos registos como inconclusivos. A execução real em NPU continua bloqueada. | — |
| C4 | C# / projeto principal | O Agent Framework 1.29.0 não estava disponível na origem de pacotes configurada. | Disponibilidade da dependência | Alta | Selecionada a versão estável 1.28.0; o projeto real restaurou as dependências e foi compilado, e uma cópia com modelo em cache testou as chamadas completas e de transmissão em fluxo do Agent Framework. As versões posteriores e as execuções com o modelo predefinido continuam por verificar. | — |
| C5 | JavaScript / todos os exemplos e o projeto final | As instalações do SDK com os scripts desativados não incluíam a totalidade dos respetivos componentes nativos de execução. | Ambiente / Instalação do SDK | Alta | Os componentes nativos correspondentes foram restaurados separadamente num ambiente de teste; o arranque do SDK 2.5.0 e as execuções selecionadas com modelos em cache foram bem-sucedidos. A instalação predefinida e os restantes exemplos continuam por verificar. | — |
| C6 | Instalação / Windows | Foram comunicados erros 404 nos instaladores para ARM64 e x64. | Instalação do / ambiente de execução do modelo | Alta | Os dois URLs históricos dos recursos devolveram HTTP 200 a pedidos HEAD; a instalação do pacote e a execução em ARM64 não foram novamente testadas. | #29, #30 |
| C7 | Parte 12 / JavaScript | O servidor Web resolveu a interface partilhada num caminho subordinado a `src` em vez de na raiz do projeto final, pelo que os pedidos de ficheiros estáticos devolviam 404. | Aplicação com falhas | Média | Corrigido o caminho relativo da interface; um servidor isolado devolveu os ficheiros HTML e JavaScript correspondentes. | — |
| C8 | Parte 9 / gerador de áudio | O script comunicava a conclusão com êxito mesmo quando um ficheiro WAV estava em falta ou vazio. | Script com falhas | Média | Foi gerado um erro para ficheiros de saída em falta ou vazios, o motor é parado em caso de falha e foram adicionados testes específicos. | — |
| C9 | Parte 9 / JavaScript | Uma transcrição curta devolveu texto legível, mas não indicou a duração do áudio com os SDK 1.2.4 e 2.5.0. | SDK / Comportamento da API | Baixa | Comparar os metadados de duração com o contrato atual do SDK antes de considerar a apresentação de um relato a montante. | — |
| C10 | Partes 7 e 12 / Python | As notificações de revisão eram tuplos e os arrays de avaliação finais não tinham terminadores de linha, o que quebrava o enquadramento NDJSON; também eram omitidos os eventos de conclusão da última revisão. | Aplicação com falhas | Média | Corrigidos o enquadramento e os eventos de estado final; os testes específicos abrangem a aceitação, duas revisões e a resposta HTTP simulada. Uma execução em tempo real transmitiu NDJSON válido, mas não chegou ao editor em dez minutos. | — |
| C11 | Partes 7 e 12 / todas as implementações | Uma saída inválida do editor era tratada como aceitação, permitindo que um artigo não revisto parecesse aprovado. | Aplicação com falhas | Alta | Rejeitar decisões inválidas ou não reconhecidas em Python, JavaScript e nas duas aplicações# C; os backends Web emitem um erro. Testes offline específicos abrangem todas as implementações. | — |
| C12 | Parte 9 / JavaScript e C# | Os segmentadores presumiam um cabeçalho WAV de 44 bytes, mas as seis gravações incluídas no pacote começam os dados de áudio no byte 46. | Exemplo com falhas | Média | Analisar os blocos RIFF e preservar os fotogramas PCM; os testes entre implementações comparam os dados dos segmentos byte a byte e as cópias de validação com modelos em cache transcreveram os seis ficheiros. | — |
| C13 | Conversa JavaScript nativa | A geração `phi-3.5-mini` predefinida não conseguiu alocar a cache de contexto no Windows x64. | SDK / comportamento do modelo | Alta | Adicionadas orientações para resolução de problemas; um limite de saída inferior não comprovou uma execução predefinida segura e concluída. Reproduzir e investigar a alocação de contexto antes de apresentar um relato a montante. | — |
| C14 | C# / de execução | A seleção do fornecedor e do modelo provocou falhas de inferência. | SDK / seleção do fornecedor | Alta | A conversa predefinida e o arranque Web falharam inicialmente após a falha de configuração do fornecedor CUDA e a seleção de um modelo TensorRT RTX; uma execução de avaliação posterior foi bem-sucedida após a configuração do fornecedor. A variante OpenVINO NPU de chamadas a ferramentas falhou devido a uma função experimental indisponível no ambiente de execução. O Whisper CUDA predefinido falhou durante a inferência devido à ausência de NVRTC e a um erro de cuDNN. A transferência isolada da variante de CPU falhou nas oito regiões candidatas, pelo que não foi adicionada uma alternativa. | — |
| C15 | Parte 11 / todas as implementações | O laboratório instruía os alunos a comparar a resposta com os resultados das ferramentas, mas os exemplos não apresentavam os resultados devolvidos. | Saída do exemplo | Média | Imprimir cada resultado de ferramenta simulado antes da resposta final nas três implementações. As regressões de saída de Python e JavaScript passaram, a execução predefinida de Python apresentou o resultado e C# passou uma compilação rigorosa; a saída em tempo real de C# continua por verificar. | — |
| C16 | Parte 11 / todas as implementações | Um modelo pode devolver texto de resposta vazio após uma chamada de ferramenta, enquanto os exemplos indicavam que o processo tinha sido bem-sucedido ou não apresentavam nenhuma resposta útil. | Tratamento de erros do exemplo | Média | Comunicar como erros as respostas diretas vazias ou as respostas vazias após a utilização de ferramentas. Os testes específicos de Python e JavaScript abrangem ambos os casos, e as verificações em tempo real do Qwen3 exercitaram o erro após a utilização de ferramentas nas duas implementações. C# passou uma compilação rigorosa, mas o respetivo fluxo de resposta em tempo real continua por verificar. | — |
| C17 | Parte 12 / interface partilhada | Após uma falha do editor durante uma revisão de C# , a interface apresentava o erro, mas os quatro emblemas dos agentes continuavam todos a indicar `done`. | Comunicação do estado | Média | Foram adicionados eventos de início de investigação durante as revisões em todas as implementações e eventos de início do editor nos fluxos de revisão de C# e JavaScript. Um fluxo determinístico de revisão seguida de erro em JavaScript, executado no Edge, apresentou o erro e deixou o emblema do editor em estado `running`, e não em `error`. Continuam por resolver o tratamento do estado de erro na interface partilhada e a aprovação de uma regressão no navegador. | — |
| C18 | Parte 9 / áudio longo | As transcrições predefinidas de Python e JavaScript omitiram passagens substanciais, apesar de chegarem à frase final. | Modelo / Comportamento do SDK | Alta | Uma comparação de seis ficheiros, três implementações e CPU concluiu que segmentos de 15 segundos melhoravam a pontuação de um ficheiro longo, mas reduziam substancialmente a de outros dois. Foram mantidos os segmentos de 30 segundos e adicionadas orientações para os alunos; a causa, uma estratégia de segmentação fiável e uma paridade mais ampla continuam por verificar. | — |

Os problemas conhecidos históricos 1–3 e 5 apontam para relatos a montante encerrados como concluídos; esses encerramentos não provam que o SDK atual tenha sido validado em hardware Snapdragon. O pacote atual do SDK 2.5.0 inclui `net8.0`, `net9.0` e `netstandard2.0` assemblagens. O problema de Whisper em JavaScript continua por verificar e não tem uma ligação confirmada para um problema correspondente.

## Revisão de segurança

Uma revisão privada e direcionada examinou a atualização e os limites relevantes do repositório. Não identificou nenhum problema específico da atualização que pudesse ser explorado. Uma pesquisa com expressões regulares nos patches dos commits do ramo não encontrou correspondências para os padrões testados de chaves privadas, tokens e cadeias de ligação; o conteúdo binário e os formatos de segredos não reconhecidos não foram abrangidos. Uma verificação anterior do histórico abrangeu 1654 blobs de texto, mas ignorou 611 blobs binários e dois blobs com mais de 2 MiB. Nenhuma das verificações substitui uma pesquisa dedicada de segredos em todo o histórico.

As consultas à GitHub Advisory Database abrangeram 359 versões distintas do ambiente de validação local de Python e dos grafos de dependências npm e NuGet em cache. Os resultados são guardados em privado para revisão pelos responsáveis pela manutenção. São instantâneos das versões resolvidas, não uma auditoria de todas as versões permitidas pelos manifestos ou de todas as dependências específicas de cada plataforma. Não foi possível determinar as definições de segurança do repositório.

## Referências

- [Referência do Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guia de migração do Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Orientações sobre áudio nativo do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Guia de compilação de modelos personalizados do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Criador de modelos do ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Próximos passos recomendados

1. Validar os modelos predefinidos do projeto C# e considerar versões mais recentes do Agent Framework após consultar as respetivas notas de versão.
2. Execute cada exemplo com modelos predefinidos e todos os backends Zava no Windows e no macOS, incluindo streaming, revisões, avaliação, transcrição e qualidade dos resultados das chamadas a ferramentas. Registe a variante do modelo e o hardware.
3. Valide de ponta a ponta o processo de conversão e registo do Qwen3 ou substitua-o por um procedimento atual verificado.
4. Volte a verificar os problemas conhecidos históricos no hardware relevante. Conclua os fluxos de trabalho separados de problemas, pedidos de pull e segurança privada antes de afirmar que o repositório foi validado na sua totalidade.
5. Adicione um fluxo de trabalho de pedidos de pull sem modelos, no Windows e no macOS, que restaure as dependências, compile e verifique o Python com o linter, execute os testes específicos de Python e JavaScript, verifique a sintaxe de JavaScript e compile os três# projetos# teste de smoke.

## Lista de ações dos responsáveis pela manutenção

- **Pedidos de pull:** O instantâneo anterior não apresentou pedidos de pull abertos. A atualização está agora aberta como #31; reveja as lacunas de validação indicadas antes de a integrar.
- **Problemas:** Peça aos autores dos relatos #29 e #30 que voltem a tentar as respetivas instalações. Analise a migração #7 antes de decidir se deve encerrá-la. Não se propõe qualquer encerramento ou integração sem confirmação dos responsáveis pela manutenção.
- **A montante:** O guia de modelos personalizados do Microsoft Learn aponta para um repositório de receitas do Olive que não está disponível. Comunique esse problema na documentação a montante depois de confirmar o canal adequado; não foi criado qualquer problema a montante.
- **Saúde da comunidade e segurança:** Considere as orientações padrão da Microsoft `SECURITY.md` sobre contribuições e/apoio. As definições de segurança do repositório não foram determinadas. Um responsável pela manutenção deve verificar e ativar, conforme adequado, os alertas e as atualizações de segurança do Dependabot, a análise de segredos com proteção contra envio e o CodeQL.
- **Segredos:** Não estava disponível uma análise dedicada de segredos de todo o histórico, pelo que não é possível tirar conclusões sobre a rotação.
- **Ambientes de execução e modelos:** Conclua as execuções com modelos predefinidos, sobretudo os casos de alocação nativa de JavaScript e de seleção do fornecedor C# ; as execuções no macOS e em NPU continuam por verificar. Avalie separadamente as versões mais recentes do Agent Framework.

### Rascunhos de relatos a montante

Estes potenciais relatos a montante são apenas rascunhos. Confirme o repositório correto e reproduza o comportamento antes de os submeter.

**Alocação de contexto em JavaScript nativo**

> **Título:** A conversação nativa predefinida com o Phi-3.5 tenta uma alocação de cache de contexto de grandes dimensões
>
> No Windows x64, o SDK de JavaScript 2.5.0 do Foundry Local carregou `Phi-3.5-mini-instruct-generic-cpu:2`, mas `ChatSession.processStreamingRequest()` não conseguiu alocar uma cache de chave-valor para um contexto de 131 072 tokens. Um limite de saída não permitiu verificar a conclusão da execução. Esclareçam como limitar a alocação de contexto nativa e se o comprimento de contexto comunicado pelo modelo é o esperado.

**C# seleção de modelos com conhecimento do fornecedor**

> **Título:** Variante TensorRT RTX selecionada após falha na configuração do fornecedor CUDA
>
> No Windows x64, com o SDK de C do Foundry Local# 2.5.0, a transferência do fornecedor CUDA falhou enquanto os outros fornecedores foram registados. A pesquisa predefinida `phi-3.5-mini` selecionou uma variante TensorRT RTX, cujo carregamento falhou depois porque faltava `onnxruntime-genai-cuda.dll` . Esclareçam como as aplicações devem escolher uma variante utilizável após uma configuração parcial dos fornecedores.

**Ligação para a documentação de modelos personalizados**

> **Título:** O guia de compilação de modelos personalizados aponta para receitas do Olive indisponíveis
>
> O guia de compilação de modelos personalizados do Foundry Local aponta para um repositório de receitas do Olive que, quando verificado, devolveu o erro HTTP 404. Confirmem a localização atual das receitas e atualizem a ligação. Como alternativa temporária, o workshop aponta para a documentação do Olive.

**Metadados da duração do áudio em JavaScript**

> **Título:** Esclarecer os metadados de duração devolvidos pela transcrição de áudio nativa
>
> Numa verificação apenas da cache no Windows x64, com o SDK de JavaScript 2.5.0 do Foundry Local e `whisper-tiny`, um ficheiro WAV curto devolveu texto de transcrição sem que fosse observada a duração do áudio. Confirmem se são esperados metadados de duração e, em caso afirmativo, documentem como os obter. Reproduzam o problema com o SDK atual antes de o submeter.

**Omissões em áudio longo com Whisper**

> **Título:** O Whisper medium pode omitir a maior parte de um pedido de áudio de 30 segundos
>
> No Windows x64, com o SDK de Python 2.5.0 e `openai-whisper-medium-generic-cpu:4`, o intervalo de 30 a 60 segundos do `zava-full-project-walkthrough.wav` do workshop devolveu apenas `the` com a opção de inglês. Dois pedidos separados de 15 segundos para o mesmo intervalo devolveram substancialmente mais fala. Os exemplos de Python e JavaScript sem modificações também omitiram segmentos nos resultados completos. Investiguem qual é a duração esperada dos pedidos e se este comportamento é específico da variante do modelo ou do ambiente de execução. Este é um rascunho; não foi criado qualquer problema a montante.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->