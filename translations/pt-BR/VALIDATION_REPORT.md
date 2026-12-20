# Relatório de validação: atualização do SDK e do conteúdo

## Escopo e resumo

Este relatório abrange o workshop Foundry Local, os exemplos e os recursos de implantação em inglês. Ele registra as verificações concluídas e as áreas que não puderam ser validadas. As traduções geradas estão excluídas.

- Atualizados os exemplos de SDK de Python, JavaScript e C# e as orientações em inglês; as traduções geradas não foram editadas.
- No Windows x64, vários exemplos de Python foram executados com um modelo pequeno em cache. As avaliações com o modelo padrão concluíram as duas baterias de cinco casos nas três trilhas; as respostas finais de chamada de ferramentas em Python e JavaScript foram imprecisas, apesar das chamadas bem-sucedidas às ferramentas.
- Os testes de regressão de Python e os testes de chamada de ferramentas de JavaScript baseados em simulações foram aprovados. Os três projetos C# foram aprovados em compilações rigorosas após a seleção do Agent Framework 1.28.0 para o projeto principal. Execuções isoladas de JavaScript exercitaram o SDK, a chamada de ferramentas e um pipeline Zava limitado com um modelo em cache.
- macOS, Windows ARM64/NPU, conversão de modelos personalizados, cobertura completa do modelo padrão e o pipeline completo da interface do Zava continuam sem verificação.

## Ambiente de teste

As execuções ao vivo observadas usaram o Windows x64 em um Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 e o SDK de Python 2.5.0. O Python Agent Framework estava `1.0.0b261106`, e o SDK de Python OpenAI era a versão 2.54.0. O manifesto instalado do workshop permite um intervalo de versões; estas são as versões efetivamente testadas.

O pacote wheel do SDK de Python 2.3.1, a versão mínima do manifesto, declara as importações de áudio usadas pelo exemplo Whisper. Essa verificação estática não comprova que o exemplo seja executado com essa versão mais antiga.

As verificações de JavaScript usaram Node.js 24.24.0 e o SDK de JavaScript OpenAI 4.104.0. As execuções iniciais usaram o SDK de JavaScript Foundry Local 1.2.4. Verificações posteriores, somente com o cache, usaram o SDK 2.5.0, com ONNX Runtime 1.32.0 e ONNX Runtime GenAI 0.20.0 restaurados separadamente em uma área temporária da sessão. As verificações de compilação em C# usaram o .NET SDK 10.0.405.

Os testes anteriores de chat ao vivo em Python substituíram o alias do modelo e o cache em memória para usar a variante `qwen2.5-0.5b` de CPU em cache. Os arquivos de exemplo ainda usam os aliases documentados como padrão. Os testes bem-sucedidos do Whisper usaram `whisper-tiny`, e não o padrão do exemplo `whisper-medium`; as tentativas posteriores com o modelo padrão estão registradas abaixo.

As execuções ao vivo em C# usaram uma cópia local da sessão do projeto principal, com as mesmas dependências do projeto do workshop. Essa cópia usou modelos `qwen2.5-0.5b` ou `whisper-tiny` de CPU em cache, ignorou os downloads de provedores de execução e falhou em vez de baixar um modelo ausente. Elas não validam os aliases padrão nem a configuração de inicialização sem modificações.

Nessa cópia, `dotnet run --no-build --project <copy> -- <command>` foi concluído com êxito para `chat`, `rag`, `agent`, `multi`, `toolcall` e `whisper` (com `samples/audio/zava-customer-inquiry.wav` aprovados explicitamente). O comando `eval` foi interrompido por um JSON inválido do juiz após seis resultados. O encerramento bem-sucedido dos processos não comprova a qualidade das respostas.

O console do projeto final em C# também foi exercitado em uma cópia local da sessão, com o modelo pequeno em cache, downloads e novas tentativas desativados, além de prompts e limites de tokens reduzidos. O pipeline foi concluído, mas o artigo foi truncado e continha afirmações imprecisas. A cópia foi compilada sem metadados do SourceLink porque estava fora de um checkout do Git; o projeto real já havia sido aprovado em uma compilação rigorosa.

As execuções ao vivo de JavaScript usaram cópias isoladas e uma cópia local de `qwen2.5-0.5b`. Para o projeto final, as cópias substituíram o alias padrão por esse modelo de CPU, exigiram um modelo já armazenado em cache, desativaram downloads e novas tentativas e reduziram os prompts e os limites de tokens. A cópia web também usou uma porta efêmera de loopback. O pipeline CLI limitado foi repetido com o SDK 2.5.0. Essas execuções não comprovam o comportamento com o modelo padrão, o ciclo completo de feedback nem a qualidade geral das respostas.

## Inventário

O inventário abrange os arquivos rastreados em inglês e identifica testes específicos, não uma cobertura abrangente de testes. As datas do último commit referem-se a esta ramificação. As traduções geradas e as imagens traduzidas estão excluídas.

| Caminho | Tipo | Linguagem/ambiente de execução | Arquivo de dependências | Testes | Último commit |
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
| `samples/audio/README.md` | Recurso | Áudio/docs | Consulte o README de áudio | Não | 2026-03-11 |
| `samples/audio/generate_samples.py` | Script | Python | Consulte o README de áudio | Focado | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Recurso | Áudio/docs | Consulte o README de áudio | Não | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Recurso | Áudio/docs | Consulte o README de áudio | Não | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Recurso | Áudio/docs | Consulte o README de áudio | Não | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Recurso | Áudio/docs | Consulte o README de áudio | Não | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Recurso | Áudio/docs | Consulte o README de áudio | Não | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Recurso | Áudio/docs | Consulte o README de áudio | Não | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Teste | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Teste | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Configuração | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Teste | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Script | PowerShell | — | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Aplicativo | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Aplicativo | Python | `zava-creative-writer-local/src/api/requirements.txt` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Aplicativo | Python | `zava-creative-writer-local/src/api/requirements.txt` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Aplicativo | Python | `zava-creative-writer-local/src/api/requirements.txt` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Aplicativo | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Aplicativo | Python | `zava-creative-writer-local/src/api/requirements.txt` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Aplicativo | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Aplicativo | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Configuração | Python | `zava-creative-writer-local/src/api/requirements.txt` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Aplicativo | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Configuração | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Aplicativo | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Configuração | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Aplicativo | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Focado | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Aplicativo | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Aplicativo | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Configuração | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Aplicativo | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Aplicativo | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Aplicativo | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Aplicativo | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Focado | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Aplicativo | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Não | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Teste | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Teste | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Teste | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Teste | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Interface do usuário | Navegador | — | Não | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Interface do usuário | Navegador | — | Não | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Interface do usuário | Navegador | — | Não | 2026-03-11 |

Nenhum `.github/` diretório, fluxo de trabalho de CI do repositório, configuração do Dependabot, fluxo de trabalho do CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` ou `CONTRIBUTING.md` foi encontrado no checkout. As configurações do repositório e os recursos de segurança no nível da organização não foram verificados.

## Mapeamento de laboratório para código

| Parte | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Exercícios de CLI | Exercícios de CLI | Exercícios de CLI |
| 2–3: SDK e chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Agente único | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Múltiplos agentes | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Projeto final Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Avaliação | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Modelos personalizados | Comandos de laboratório e exemplos em linha | Comandos de laboratório e exemplos em linha | Comandos de laboratório e exemplos em linha |
| 11: Chamada de ferramentas | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Interface Web | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Encerramento | Resumo | Resumo | Resumo |

A Parte 12 compartilha os arquivos em `zava-creative-writer-local/ui/`. A Parte 9 usa `samples/audio/`. As Partes 1, 10 e 13 não têm um arquivo de exemplo dedicado em cada linguagem. Os arquivos mapeados existem; esta verificação não confirma que todos os trechos foram executados.

## Resultados por parte e trilha

| Parte | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Os comandos de versão, catálogo e informações do modelo da CLI foram observados no Windows. A execução do modelo interativo padrão não foi verificada novamente. | Mesma CLI. | Mesma CLI. |
| 2–3: SDK e chat | O gerenciador do SDK, o carregamento do modelo, o endpoint descoberto dinamicamente e o chat com respostas em fluxo foram executados com o modelo pequeno em cache. | Uma cópia do exemplo nativo de chat do SDK 2.5.0, executada apenas com o cache, transmitiu uma resposta. O alias padrão não foi testado nessa execução, e a resposta continha erros factuais. | O exemplo de chat padrão foi executado com sucesso após a configuração do provedor. |
| 4: RAG | O exemplo foi executado com o modelo pequeno em cache. A qualidade da saída não foi avaliada sistematicamente. | Uma cópia limitada do SDK 2.5.0 foi executada com o modelo em cache, mas incluiu detalhes de instalação ausentes do contexto recuperado. | O exemplo padrão de RAG foi executado após a configuração do provedor; a qualidade da fundamentação não foi avaliada sistematicamente. |
| 5–6: Agentes | Os exemplos de agente único e múltiplos agentes foram executados com o modelo pequeno em cache. Foram observadas respostas completas e transmitidas do Agent Framework; uma sessão de dois turnos lembrou o nome fornecido no primeiro turno. | Cópias limitadas do SDK 2.5.0 concluíram chamadas de agente único e múltiplos agentes com o modelo em cache; a saída de múltiplos agentes foi truncada. | Os exemplos padrão de agente único e múltiplos agentes foram concluídos após a configuração do provedor; a qualidade da saída não foi avaliada sistematicamente. |
| 7: Projeto final Zava | Os testes de agente com simulações cobrem a aceitação e duas rodadas de revisão. O pipeline completo com API ativa não foi executado. | Uma cópia limitada da CLI com o modelo em cache concluiu pesquisa, consulta de produto, redação e edição com o SDK 2.5.0. As configurações padrão e as revisões não foram testadas. | Uma cópia limitada do console com o modelo em cache concluiu o pipeline. O artigo foi truncado e continha imprecisões; as configurações padrão e as revisões continuam sem verificação. |
| 8: Avaliação | O modelo padrão concluiu as duas tabelas de pontuação de cinco casos. Uma execução anterior com o modelo pequeno foi interrompida após sete resultados devido a uma saída inválida do avaliador. | O modelo padrão concluiu as duas tabelas de pontuação de cinco casos. Uma execução anterior limitada com o modelo pequeno foi interrompida após um resultado devido a uma saída inválida do avaliador. | Após a configuração bem-sucedida do provedor, o modelo padrão concluiu as duas tabelas de pontuação de cinco casos. Uma execução anterior com o modelo em cache foi interrompida após seis resultados devido a uma saída inválida do avaliador. |
| 9: Whisper | O padrão `whisper-medium` exemplo retornou texto para os seis arquivos WAV com divisão em blocos, mas a transcrição longa continha omissões. A precisão completa da transcrição não foi avaliada. | O padrão `whisper-medium` exemplo retornou texto para os seis arquivos WAV com divisão em blocos, mas a transcrição longa continha omissões. A precisão completa da transcrição não foi avaliada. | Uma cópia de validação selecionada para CPU `whisper-medium` transcreveu os seis arquivos na comparação abaixo. A variante CUDA padrão foi carregada, mas a transcrição falhou no primeiro arquivo porque as dependências de execução não estavam disponíveis. |
| 10: Modelos personalizados | A conversão, o registro e a inferência do Qwen3 não foram executados. | A inferência de modelos personalizados não foi executada. | A inferência de modelos personalizados não foi executada. |
| 11: Chamada de ferramentas | O modelo em cache solicitou `get_weather`; a resposta final afirmou incorretamente que houve um erro. | Os testes com simulações cobrem a conversa com o resultado da ferramenta e uma resposta direta. Uma execução do SDK 2.5.0 com o modelo em cache solicitou `get_weather`, mas a resposta final afirmou incorretamente que houve um erro. | A cópia de validação solicitou `get_weather`, mas a resposta final afirmou incorretamente que houve um erro. |
| 12: Interface Web | Uma execução padrão do FastAPI transmitiu NDJSON válido e texto do redator no Edge, mas não chegou ao editor em dez minutos. | Uma execução padrão da Web transmitiu NDJSON válido e texto do redator no Edge, mas não chegou ao editor em dez minutos. | Uma execução padrão da Web transmitiu NDJSON válido no Edge e chegou a uma revisão solicitada pelo editor. A resposta seguinte do editor era inválida e a interface exibiu um erro; mesmo assim, todos os indicadores permaneceram `done`. A conclusão bem-sucedida não foi verificada. |

A Parte 13 e o restante do conteúdo inalterado do workshop ficaram fora desta análise de atualização focada. O status “não executado” não representa um resultado aprovado.

### Verificações adicionais com o modelo padrão

Essas verificações foram executadas no Windows x64, com downloads de modelos e provedores de execução habilitados. Elas não comprovam resultados em outras plataformas ou hardwares.

| Área | Resultado observado |
|---|---|
| Chat e RAG em Python | Os exemplos documentados de `phi-3.5-mini` chat e RAG produziram respostas. A saída redirecionada do chat inicialmente falhou devido à codificação do console do Windows; definir `PYTHONUTF8=1` permitiu que o chat fosse concluído. A qualidade das respostas de RAG não foi avaliada sistematicamente. |
| Chamada de ferramentas em Python | O exemplo padrão `qwen2.5-0.5b` solicitou a ferramenta de clima, mas forneceu uma resposta final incorreta. Uma cópia restrita à sessão, que alterava apenas o prompt, solicitou a ferramenta de população e retornou 8,8 milhões. A saída redirecionada exigiu UTF-8. |
| Chamada de ferramentas em Python / Qwen3 | Cópias em memória usando `qwen3-0.6b` solicitaram as ferramentas de clima e população para os respectivos prompts. Ambas retornaram inicialmente respostas finais vazias. Uma execução subsequente de clima com o exemplo atualizado exibiu o resultado da ferramenta e terminou com um erro explícito de resposta vazia. |
| Chamada de ferramentas em Python / Phi-4-mini | Uma cópia em memória usando `phi-4-mini` baixou e carregou o modelo, mas retornou uma solicitação de função em JSON textual como resposta direta, em vez de uma chamada de ferramenta estruturada. A ferramenta não foi executada. |
| Agente Python e FastAPI | As primeiras inicializações com o padrão falharam após erros de transporte do catálogo, informando que o modelo selecionado não foi encontrado. Isso não é evidência de que os aliases não existam. Uma tentativa posterior com FastAPI carregou o modelo padrão e disponibilizou a interface compartilhada no Edge sem interface gráfica. A solicitação do artigo retornou HTTP 200 e 789 registros NDJSON válidos, incluindo texto transmitido em streaming pelo redator; os indicadores de pesquisador e marketing chegaram a `done`, enquanto o redator permaneceu em `running` e o editor em `waiting`. A solicitação não foi concluída em dez minutos, portanto o ciclo de feedback do avaliador não foi verificado. |
| Whisper em Python | A primeira execução padrão `whisper-medium` falhou após erros de transporte do catálogo. Uma tentativa posterior com proteções baixou o modelo, retornou texto para os seis arquivos WAV e foi encerrada com sucesso; o arquivo mais longo foi dividido em nove partes, mas a saída omitiu trechos substanciais. A precisão da transcrição completa não foi avaliada. |
| Avaliação em Python | Após uma execução inicial ser interrompida devido à pressão de memória, uma execução com proteções do modelo de CPU `phi-3.5-mini` padrão concluiu os dois conjuntos de pontuação de cinco casos. A pontuação combinada da linha de base foi 0.95 e a especializada foi 0.97; o juiz do modelo atribuiu nota 5 às dez respostas/de 5. Essas pontuações automáticas não comprovam a qualidade das respostas. |
| Chat em JavaScript | O modelo `phi-3.5-mini` padrão foi baixado e carregado, mas a geração nativa falhou ao alocar um cache de valores-chave para o contexto de 131,072 tokens do modelo. Uma nova tentativa com um limite de saída menor produziu uma resposta, mas foi interrompida antes que a conclusão fosse confirmada, quando verificações simultâneas quase esgotaram a memória disponível. Outra tentativa com proteções foi interrompida quando a memória livre caiu abaixo do limite de segurança. Não foi verificado se o limite resolve o problema. |
| Avaliação em JavaScript | O modelo padrão `phi-3.5-mini` concluiu os dois conjuntos de pontuação de cinco casos. A pontuação combinada da linha de base foi 0.95 e a especializada foi 0.97; o juiz do modelo atribuiu nota 5 às dez respostas/de 5. Essas pontuações automáticas não comprovam a qualidade das respostas. |
| Chamada de ferramentas em JavaScript | O exemplo padrão `qwen2.5-0.5b` solicitou a ferramenta de clima e exibiu o resultado simulado, mas a resposta final afirmou incorretamente que houve um erro. |
| Chamada de ferramentas em JavaScript / Qwen3 | Uma cópia isolada que alterava somente o alias para `qwen3-0.6b` solicitou a ferramenta de clima e exibiu o resultado, depois encerrou com o novo erro explícito de resposta vazia. |
| Chamada de ferramentas em JavaScript / Phi-4-mini | Uma cópia isolada que alterava somente o alias para `phi-4-mini` foi interrompida porque o download do modelo não terminou em oito minutos. A chamada de ferramentas não foi testada. |
| Whisper em JavaScript | O exemplo padrão usou `openai-whisper-medium-generic-cpu:4`, retornou texto para os seis arquivos WAV e foi encerrado com sucesso. A gravação mais longa foi dividida em nove partes; a saída continha omissões e a precisão da transcrição completa não foi avaliada. |
| Web em JavaScript | O backend padrão falhou inicialmente após erros de transporte do catálogo; uma nova tentativa carregou o modelo de CPU padrão e disponibilizou a interface compartilhada no Edge sem interface gráfica. A solicitação do artigo retornou HTTP 200 e 724 registros NDJSON válidos, incluindo texto transmitido em streaming pelo redator; os indicadores de pesquisador e marketing chegaram a `done`, enquanto o redator permaneceu em `running` e o editor em `waiting`. A solicitação não foi concluída em dez minutos, portanto o ciclo de feedback do avaliador não foi verificado. |
| C# chat, RAG e agentes | A configuração inicial do chat falhou quando o SDK selecionou um modelo TensorRT RTX após uma falha no download do provedor CUDA. Depois que a configuração do provedor foi concluída com sucesso, os comandos `chat`, `rag`, `agent` e `multi` sem modificações foram concluídos com `phi-3.5-mini-instruct-trtrtx-gpu:2`. A qualidade da saída não foi avaliada sistematicamente. |
| C# web | Uma execução inicial selecionou uma variante TensorRT RTX após falha no download do provedor CUDA; o carregamento do modelo falhou porque a biblioteca CUDA estava ausente. Uma tentativa posterior concluiu a configuração do provedor e disponibilizou a interface no Edge sem interface gráfica. A solicitação do artigo retornou HTTP 200 e 3.016 registros NDJSON válidos. O editor solicitou uma revisão, que repetiu a pesquisa e a redação, mas a resposta seguinte do editor era inválida e a interface exibiu um erro enquanto os quatro indicadores continuavam `done`. |
| C# chamada de ferramentas | Em uma execução posterior, a configuração do provedor de execução foi concluída com sucesso e o modelo padrão `qwen2.5-0.5b` foi baixado, mas a variante OpenVINO para NPU selecionada não carregou porque uma função experimental do ONNX Runtime não estava disponível. Não se chegou à chamada da ferramenta nem à resposta final. |
| C# avaliação | Após a configuração do provedor de execução ser concluída com sucesso, o modelo padrão `phi-3.5-mini-instruct-trtrtx-gpu:2` concluiu os dois conjuntos de pontuação de cinco casos. A pontuação combinada da linha de base foi 0.93 e a especializada foi 0.94; o juiz do modelo atribuiu nota 5 às dez respostas/de 5. Essas pontuações automáticas não comprovam a qualidade das respostas. |
| C# Whisper | O `whisper-medium` download e o `openai-whisper-medium-cuda-gpu:3` carregamento do modelo padrão foram concluídos com sucesso após a configuração do provedor. A transcrição falhou no primeiro arquivo WAV: o ambiente de execução informou que `nvrtc64_120_0.dll` estava ausente e apresentou um erro de grafo Flash Attention do cuDNN. |
| Construtor da Parte 10 | `onnxruntime-genai` 0.20.0 foi instalado, mas a ajuda do construtor falhou porque `onnx_ir` estava ausente. A instalação dos pré-requisitos do construtor a partir da fonte de pacotes configurada encontrou tempos limite de TLS e uma divergência na integridade do pacote. Uma tentativa posterior falhou novamente na verificação de integridade; ela não foi ignorada. A configuração do modelo no Hugging Face estava acessível, mas a conversão, o registro no cache e a inferência não foram executados. |

### Acompanhamento de áudio longo da Parte 9

As execuções padrão originais em Python e JavaScript omitiram trechos substanciais de `zava-full-project-walkthrough.wav` apesar de imprimir a frase final. Uma verificação separada e limitada com o SDK Python 2.5.0 usou a mesma `openai-whisper-medium-generic-cpu:4` variante do modelo e a opção de inglês no trecho de 30 a 60 segundos da gravação. Ela retornou apenas `the`. Dividir esse mesmo intervalo em duas solicitações de 15 segundos retornou muito mais do texto presente na referência do gerador. Esse único trecho não estabeleceu um tamanho de divisão confiável.

Antes de uma execução A/B posterior, a comparação definiu **recall ordenado de palavras** como a subsequência comum mais longa de tokens de palavras alfanuméricos ASCII em minúsculas, dividida pelo número de tokens de referência em `samples/audio/generate_samples.py`. Isso ignora maiúsculas e pontuação, mas não normaliza números falados nem nomes de produtos; mede a sobreposição de palavras, não o significado ou a precisão factual. Uma alteração para 15 segundos exigia uma melhoria de pelo menos 0.05 na média não ponderada dos seis arquivos em cada trilha concluída, sem que nenhum arquivo diminuísse mais de 0.02. São verificações práticas, não garantias estatísticas.

Cópias locais da sessão dos exemplos em Python, JavaScript e C# processaram os seis arquivos WAV incluídos no repositório no Windows x64 com o SDK 2.5.0, a opção de inglês e `openai-whisper-medium-generic-cpu:4`, uma vez com partes de 30 segundos e outra com partes de 15 segundos. As cópias usaram um cache de modelo local da sessão; C# selecionou explicitamente a variante de CPU e ignorou os downloads de provedores. O lote de 15 segundos chegou ao último arquivo antes de o limite de cinco minutos interrompê-lo; esse arquivo foi concluído separadamente em uma nova sessão com o mesmo modelo e tamanho de parte. As pontuações de recall arredondadas foram idênticas nas três trilhas:

| Gravação | 30 segundos | 15 segundos |
|---|---:|---:|
| Consulta de cliente | 1.000 | 1.000 |
| Apresentação completa do projeto | 0.717 | 0.752 |
| Avaliação de produto | 0.926 | 0.543 |
| Planejamento de projeto | 0.876 | 0.570 |
| Chamada de suporte | 0.988 | 0.988 |
| Preparação de oficina | 0.940 | 0.933 |
| **Média não ponderada** | **0.908** | **0.798** |

As partes mais curtas melhoraram a pontuação do arquivo longo, mas a reduziram substancialmente em outros dois; portanto, a verificação predefinida falhou e os exemplos mantêm partes de 30 segundos. São execuções únicas por configuração em uma variante de CPU, com o arquivo final de C# executado separadamente; elas não comprovam paridade geral, precisão nem a causa das omissões. Revise as transcrições completas comparando-as com as gravações.

### Comparação de repetição da Parte 8

Foi realizada uma avaliação adicional do modelo padrão sem modificações, sequencialmente em cada trilha, na mesma máquina Windows x64, com o mesmo conjunto de dados, variantes de prompt, versões do SDK e variantes do modelo das execuções concluídas acima. Python e JavaScript usaram `Phi-3.5-mini-instruct-generic-cpu:2`; C# usou `phi-3.5-mini-instruct-trtrtx-gpu:2`. As três repetições foram concluídas.

Antes das repetições, esta verificação definiu tolerâncias práticas de triagem para as pontuações exibidas e arredondadas: diferença absoluta de até 0.05 para pontuações combinadas, 0.10 para cada pontuação de regra e um ponto para cada nota de avaliação de 1 a 5. O limite combinado é uma verificação de cinco pontos percentuais; o limite da regra admite uma pequena alteração na cobertura discreta de palavras-chave, e o limite do avaliador permite um nível ordinal de diferença. Essas são escolhas para comparação, não limites estabelecidos estatisticamente nem garantias de qualidade.

| Trilha | Pontuação combinada da linha de base: primeira → repetição | Pontuação combinada especializada: primeira → repetição | Comparação por caso |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | As dez pontuações de regra, notas do avaliador, frações de palavras-chave e verificações de comprimento/e de termos proibidos não sofreram alterações. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | As dez pontuações de regra, notas do avaliador, frações de palavras-chave e verificações de comprimento/e de termos proibidos não sofreram alterações. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Sete das dez pontuações de regra mudaram; três ultrapassaram a tolerância de 0.10 por caso. Todas as dez notas do avaliador permaneceram em 5/de 5, e as verificações de comprimento não sofreram alterações. Uma verificação de termo proibido mudou de reprovada para aprovada. |

Para C#, as pontuações de regra alteradas foram: casos da linha de base 2: 0.87 → 1.00, 3: 0.93 → 0.87 e 4: 0.87 → 1.00; casos especializados 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 e 4: 0.67 → 0.93. A alteração na verificação de termo proibido ocorreu no caso especializado 4. Todas as alterações nas pontuações combinadas ficaram dentro do limite de 0.05; a variação por caso de C# ultrapassou o limite definido para as pontuações de regra, apesar do resultado agregado. Os exemplos não definem um limite geral de aprovação por caso.

São observações de duas execuções por trilha, não provas de reprodutibilidade geral ou precisão factual. Pontuações exibidas idênticas não comprovam que as respostas do modelo também eram idênticas.

## Verificações e limitações

| Verificação | Resultado |
|---|---|
| `python -m unittest discover -s python/tests -v` | Quinze testes focados em Python foram aprovados, incluindo a saída do resultado da ferramenta e o tratamento de respostas vazias, o tratamento de erros do gerador de áudio, a análise do avaliador, a divisão de WAVs longos em partes, a limpeza do fluxo do redator e o enquadramento de revisões do orquestrador. |
| Verificações de regressão do editor do projeto final | Dois testes em Python, dois testes em JavaScript e um harness de C# abrangem decisões de editor aceitas, revisadas e malformadas. Os testes em Python e JavaScript também abrangem eventos de erro nos caminhos inicial e de revisão. Ambos os projetos finais em C# foram compilados com os avisos tratados como erros. |
| Verificações de regressão da divisão de WAVs em partes | Nove testes configurados entre as trilhas foram aprovados, incluindo os cabeçalhos dos seis arquivos WAV incluídos no repositório, partes canônicas e com preenchimento, preservação de PCM byte a byte e rejeição de entradas malformadas em JavaScript e C#. A execução somente em JavaScript aprovou quatro testes e ignorou cinco casos entre trilhas quando os harnesses não estavam configurados. |
| Compilação de Python | Todos os 20 arquivos Python rastreados do código-fonte em inglês foram compilados usando caminhos de saída isolados e curtos. |
| Verificação básica do serviço web em Python | Com agentes simulados, um cliente de teste do FastAPI retornou os arquivos correspondentes da interface compartilhada e 30 registros NDJSON válidos para uma solicitação de artigo com duas revisões. Isso não exercitou um modelo ativo nem um navegador. |
| `node --test` nos testes de chamada de ferramentas e avaliação | Cinco testes foram aprovados em uma instalação isolada do SDK 2.5.0, incluindo a regressão adicionada para resposta vazia; as respostas da API foram simuladas. |
| Verificações de dependências do JavaScript | Instalações temporárias de ambos os manifestos JavaScript resolveram o SDK 2.5.0 e as restrições de dependências declaradas. As consultas de avisos para ambos os grafos resolvidos não apontaram problemas; não se sabe se as fontes de avisos são completas. Nenhum arquivo de bloqueio foi gerado no repositório. |
| `node --check` | Todos os 18 arquivos JavaScript passaram nas verificações de sintaxe. Após restaurar a carga nativa correspondente em uma área temporária, uma sondagem isolada do SDK e execuções selecionadas com modelos em cache foram iniciadas com sucesso. |
| Verificação básica do serviço web em JavaScript | Uma cópia isolada foi iniciada com `node --no-warnings server.mjs` e um modelo em cache. Uma solicitação limitada `POST /api/article` retornou 200 com eventos do pipeline e do redator parcial. Após a correção do caminho, `GET /` e `GET /app.js` retornaram 200 e correspondiam aos arquivos da interface compartilhada; a solicitação POST não foi repetida. |
| `dotnet build -warnaserror` | Ambos os projetos finais foram restaurados e compilados após uma atualização das dependências de compilação. O projeto principal foi restaurado e compilado com Agent Framework 1.28.0 e OpenAI 2.15.0. A versão 1.29.0 havia sido selecionada como a versão estável mais recente, mas não estava disponível na fonte configurada (`NU1102`); seu comportamento em tempo de execução não foi verificado. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | O comando não informou nenhum pacote vulnerável nas fontes atuais. Isso não comprova que as fontes contenham um banco de dados completo de avisos de segurança. |
| Compilação de compatibilidade do projeto principal | Uma cópia local à sessão, compilada com o catálogo da Parte 2, os trechos de conversa da Parte 5 e os trechos de título da Parte 6, usando o Agent Framework 1.28.0. Um harness separado passou em 12 casos do analisador do juiz com esta cópia. |
| C# verificação sem RID | No Windows x64, uma cópia local à sessão do projeto com a `RuntimeIdentifier` propriedade removida foi compilada com avisos tratados como erros. Em seguida, ela executou o chat com modelo em cache usando o SDK 2.5.0; ARM64 e macOS continuam sem verificação. |
| Ruff | Os exemplos, testes, gerador de áudio e API do projeto final em Python passaram `ruff check` após a resolução de nove problemas. |
| Documentação | Uma verificação de links locais em Markdown e HTML, referências a imagens e âncoras locais não encontrou falhas entre 136 referências. Após a correção do link da plataforma, 58 URLs públicas e suas âncoras referenciadas responderam com sucesso. Nove exemplos locais, três identificadores de namespace XML e uma URL de serviço de pacotes foram excluídos. A verificação não abrange todos os formatos de links Markdown nem executa todos os trechos de código. |
| Recursos de imagem e áudio | Todas as 18 imagens rastreadas foram analisadas como SVG ou passaram nas verificações de CRC de PNG e de fluxo de imagem. Os cabeçalhos dos seis arquivos WAV rastreados puderam ser lidos. Uma execução temporária no Windows gerou seis arquivos WAV com pyttsx3 2.99; o script atualizado gerou e verificou separadamente um WAV curto e o ignorou corretamente em uma segunda execução. |
| CLI do Mermaid | Uma instalação temporária do manifesto raiz, com os scripts desativados, renderizou um pequeno diagrama de teste em SVG usando um navegador Edge local já existente. O repositório não tem arquivos `.mmd` de origem rastreados. |
| Recursos gerados | Nenhum arquivo traduzido, recurso de modelo ou áudio gerado foi incluído nos commits de atualização. |
| Script de validação de NPU | `tests/validate-npu-workaround.tests.ps1` passou com casos simulados de sucesso e falha no Windows PowerShell e no PowerShell 7. No Windows x64, a verificação prévia real parou em `NU1102` antes de executar os exemplos; a execução em NPU não foi comprovada. |

A primeira solicitação Python Whisper sem divisão em partes truncou uma gravação de 34,9 segundos. Com divisão em partes, uma gravação de 251,8 segundos chegou à frase final. As três faixas retornaram texto para todas as seis gravações incluídas usando cópias de validação com cache local. Isso é uma evidência de maior cobertura, não um teste completo da qualidade da transcrição nem de paridade entre linguagens. JavaScript e C `whisper-tiny` agora localizam os blocos de formato e dados RIFF; Python usa o analisador padrão# agora localizam os blocos de formato e dados RIFF; Python usa o analisador padrão `wave` analisador.

Para as verificações com os seis arquivos, os comandos foram `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` e `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. As cópias usaram o diretório WAV incluído e o modelo de CPU em cache, e recusaram downloads de modelos; elas não testaram a configuração padrão `whisper-medium` . A execução completa da descoberta de testes JavaScript foi impedida pela ausência de dependências do checkout em outros dois testes; os testes direcionados de WAV e do editor passaram.

Agora, os exemplos de avaliação aceitam uma pontuação JSON simples ou uma pontuação explicitamente identificável em texto que não seja JSON, e informam quando falta o raciocínio. Outras respostas inválidas do juiz interrompem a execução em vez de gerar uma pontuação padrão. Os laboratórios revisados usam a estrutura de workshop existente e acrescentam explicações e ressalvas direcionadas, mas a lista completa de verificação para escrita para iniciantes — incluindo exemplos progressivos de código e introduções de seção — não é atendida de maneira uniforme. É necessária uma revisão pedagógica adicional antes de afirmar conformidade total com o estilo.

## Status de issues e pull requests

A consulta somente leitura de 2026-12-13 retornou três issues abertas, nenhum pull request aberto e nenhuma issue fechada nos 90 dias anteriores. As três issues abertas não tinham rótulos nem responsáveis; a #7 estava sem atividade havia mais de 60 dias. As recomendações abaixo não são ações no GitHub.

| Issue | Parte / idioma | Categoria | Gravidade | Status | Duplicata / upstream | Ação recomendada |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | SDK Python | SDK/Alteração da API | Alta | Confirmado em `origin/main`: a dependência 0.x e as importações relatadas permanecem. A ramificação de atualização migra os exemplos. | — | Revise a migração antes de decidir se deve fechar. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Instalação / Windows ARM64 | Hardware / instalador | Alta | A falha de instalação original não foi reproduzida em ARM64. O recurso de lançamento relatado retornou HTTP 200 em uma solicitação HEAD. | Relacionado a #30; equivalência subjacente não confirmada. | Solicite um resultado de instalação recente em ARM64 antes de decidir o encaminhamento. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Instalação / Windows x64 | Instalador | Alta | A captura de tela original mostra um 404. O recurso de lançamento relatado retornou HTTP 200 em uma solicitação HEAD; não foi feita uma nova tentativa de instalação. | Relacionado a #29; a arquitetura é diferente. | Solicite um resultado de instalação recente em x64 antes de decidir o encaminhamento. |

| PR | Título | Tipo | CI | Conflitos | Risco | Ação recomendada |
|---|---|---|---|---|---|---|
| — | Nenhum pull request aberto foi retornado | — | — | — | — | Nenhuma ação. |

Não foram realizadas ações de adicionar rótulos, comentar, fechar ou mesclar. Os status das issues acima são um retrato do momento, não uma reprodução exaustiva.

## Constatações sobre conteúdo e validação

| ID | Área | Constatação | Categoria | Gravidade | Decisão / evidência | Issue vinculada |
|---|---|---|---|---|---|---|
| C1 | Parte 8 / todas as faixas | A saída do juiz poderia causar uma falha em Python ou produzir silenciosamente uma pontuação padrão. | Exemplo com defeito | Média | Corrigido o processamento e adicionados testes direcionados em Python e JavaScript. As execuções com o modelo padrão e uma repetição concluíram ambos os scorecards nas três faixas; execuções anteriores com modelos pequenos pararam diante de uma saída inválida do juiz. C# apresentou variação entre casos na repetição; a reprodutibilidade mais ampla continua sem verificação. | — |
| C2 | Parte 10 | O repositório de receitas Olive vinculado retornou HTTP 404. | Link quebrado | Baixa | O link foi substituído por documentação Olive acessível; o guia atual do Microsoft Learn ainda aponta para o repositório indisponível. Um relato para o upstream é uma possibilidade, mas não foi enviado. | — |
| C3 | Script de validação de NPU | O script usava um caminho local de checkout fixo e afirmava resultados históricos de dispositivo, versão e execução. | Script | Média | Os caminhos e os relatórios foram corrigidos, foi adicionada uma verificação prévia de compilação e os indicadores de log foram identificados como inconclusivos. A execução real em NPU continua bloqueada. | — |
| C4 | C# / projeto principal | O Agent Framework 1.29.0 não estava disponível na fonte de pacotes configurada. | Disponibilidade da dependência | Alta | Foi escolhida a versão estável 1.28.0; o projeto real restaurou dependências e foi compilado, e uma cópia com modelo em cache exercitou as chamadas completas e de streaming do Agent Framework. Versões posteriores e execuções com o modelo padrão continuam sem verificação. | — |
| C5 | JavaScript / todos os exemplos e o projeto final | As instalações do SDK com scripts desativados não continham todos os componentes nativos necessários ao runtime. | Ambiente / Instalação do SDK | Alta | Os componentes nativos correspondentes foram restaurados separadamente em um ambiente temporário; a inicialização do SDK 2.5.0 e as execuções selecionadas com modelo em cache foram bem-sucedidas. A instalação padrão e os demais exemplos continuam sem verificação. | — |
| C6 | Instalação / Windows | Foram relatados erros 404 nos instaladores para ARM64 e x64. | Instalação do runtime / do modelo | Alta | As duas URLs históricas de recursos retornaram HTTP 200 em solicitações HEAD; a instalação do pacote e a execução em ARM64 não foram testadas novamente. | #29, #30 |
| C7 | Parte 12 / JavaScript | O servidor web resolveu a interface compartilhada abaixo de `src` em vez de na raiz do projeto final, portanto as solicitações de arquivos estáticos retornaram 404. | Aplicativo com defeito | Média | O caminho relativo da interface foi corrigido; um servidor isolado retornou os arquivos HTML e JavaScript correspondentes. | — |
| C8 | Parte 9 / gerador de áudio | O script informava que a execução havia sido concluída com sucesso mesmo quando um arquivo WAV estava ausente ou vazio. | Script com defeito | Média | Foi gerado um erro para saídas ausentes ou vazias, o mecanismo passou a ser interrompido em caso de falha e foram adicionados testes direcionados. | — |
| C9 | Parte 9 / JavaScript | Uma transcrição curta retornou texto legível, mas não informou a duração do áudio com o SDK 1.2.4 e 2.5.0. | SDK / Comportamento da API | Baixa | Compare os metadados de duração com o contrato atual do SDK antes de considerar enviar um relato ao upstream. | — |
| C10 | Partes 7 e 12 / Python | As notificações de revisão eram tuplas e os arrays da avaliação final não tinham terminadores de linha, quebrando o enquadramento NDJSON; os eventos de conclusão da última revisão também foram omitidos. | Aplicativo com defeito | Média | O enquadramento e os eventos de status finais foram corrigidos; testes direcionados cobrem a aceitação, duas revisões e a resposta HTTP simulada. Uma execução ao vivo transmitiu NDJSON válido, mas não chegou ao editor em dez minutos. | — |
| C11 | Partes 7 e 12 / todas as faixas | Uma saída inválida do editor era tratada como aceitação, permitindo que um artigo não revisado parecesse aprovado. | Aplicativo com defeito | Alta | Decisões inválidas ou não reconhecidas são rejeitadas em Python, JavaScript e nos dois aplicativos C# ; os back-ends web emitem um erro. Testes offline direcionados cobrem cada faixa. | — |
| C12 | Parte 9 / JavaScript e C# | Os divisores em partes presumiam um cabeçalho WAV de 44 bytes, mas as seis gravações incluídas iniciam os dados de áudio no byte 46. | Exemplo com defeito | Média | Os blocos RIFF são analisados e os quadros PCM são preservados; testes entre faixas comparam os dados dos blocos byte a byte, e cópias de validação com modelo em cache transcreveram os seis arquivos. | — |
| C13 | Chat nativo em JavaScript | A geração padrão `phi-3.5-mini` falhou ao alocar o cache de contexto no Windows x64. | SDK / comportamento do modelo | Alta | Foram adicionadas orientações para solução de problemas; um limite de saída menor não comprovou uma execução padrão segura e concluída. Reproduza e investigue a alocação de contexto antes de enviar um relato ao upstream. | — |
| C14 | C# / provedores de execução | A seleção do provedor e do modelo levou a falhas de inferência. | SDK / seleção de provedor | Alta | Inicialmente, o chat padrão e a inicialização da web falharam após a configuração do provedor CUDA falhar e um modelo TensorRT RTX ser selecionado; uma execução de avaliação posterior foi bem-sucedida após a configuração do provedor. A variante OpenVINO NPU de chamada de ferramenta falhou devido a uma função experimental de runtime indisponível. O Whisper CUDA padrão falhou durante a inferência por falta de NVRTC e por um erro de cuDNN. O download isolado da variante de CPU falhou em todas as oito regiões candidatas, portanto não foi adicionado um fallback. | — |
| C15 | Parte 11 / todas as faixas | O laboratório instruía os alunos a comparar a resposta com os resultados das ferramentas, mas os exemplos não exibiam os resultados retornados. | Saída do exemplo | Média | Cada resultado simulado de ferramenta é exibido antes da resposta final nas três faixas. As regressões de saída de Python e JavaScript passaram, a execução padrão de Python exibiu o resultado e C# passou em uma compilação rigorosa; a saída ao vivo de C# continua sem verificação. | — |
| C16 | Parte 11 / todas as faixas | Um modelo pode retornar um texto de resposta vazio após uma chamada de ferramenta, enquanto os exemplos informavam sucesso do processo ou não exibiam uma resposta útil. | Tratamento de erros do exemplo | Média | Respostas diretas ou pós-ferramenta vazias são reportadas como erros. Testes direcionados em Python e JavaScript cobrem ambos os caminhos, e verificações ao vivo com Qwen3 exercitaram o erro pós-ferramenta nas duas faixas. C# passou em uma compilação rigorosa, mas seu caminho de resposta ao vivo continua sem verificação. | — |
| C17 | Parte 12 / interface compartilhada | Após uma falha do editor durante uma# revisão, a interface exibia o erro, mas os quatro indicadores de agente ainda mostravam `done`. | Relatório de status | Média | Foram adicionados eventos de início do pesquisador na revisão em todas as faixas e eventos de início do editor nos fluxos de revisão em C# e JavaScript. Um fluxo determinístico de revisão seguida de erro em JavaScript no Edge exibiu o erro e deixou o indicador do editor como `running`, e não como `error`. O tratamento do estado de erro na interface compartilhada e um teste de regressão no navegador aprovado continuam pendentes. | — |
| C18 | Parte 9 / áudio longo | As transcrições padrão de Python e JavaScript omitiram trechos substanciais, apesar de chegarem à frase final. | Modelo / comportamento do SDK | Alta | Uma comparação em CPU, com seis arquivos e três faixas, constatou que blocos de 15 segundos melhoraram a pontuação de um arquivo longo, mas reduziram bastante a de outros dois. Foram mantidos os blocos de 30 segundos e adicionadas orientações para os alunos; a causa, uma estratégia confiável de divisão em partes e uma paridade mais ampla continuam sem verificação. | — |

As issues históricas conhecidas 1–3 e 5 apontam para relatos ao upstream encerrados como concluídos; esses encerramentos não comprovam que o SDK atual foi validado em hardware Snapdragon. O pacote atual do SDK 2.5.0 inclui `net8.0`, `net9.0` e `netstandard2.0` assemblies. A issue do Whisper em JavaScript continua sem verificação e não tem um link confirmado para uma issue correspondente.

## Revisão de segurança

Uma revisão privada e direcionada examinou a atualização e os limites relevantes do repositório. Ela não identificou nenhum problema explorável específico da atualização. Uma varredura com regex dos patches de commit da ramificação não encontrou correspondências para os padrões testados de chave privada, token e string de conexão; conteúdo binário e formatos de segredo não reconhecidos não foram abrangidos. Uma verificação anterior do histórico cobriu 1.654 blobs de texto, mas ignorou 611 blobs binários e dois blobs com mais de 2 MiB. Nenhuma das verificações substitui uma varredura dedicada e completa de segredos no histórico.

As consultas ao GitHub Advisory Database abrangeram 359 versões distintas do ambiente local de validação Python e dos grafos de dependências npm e NuGet em cache. Os resultados foram mantidos em sigilo para análise dos mantenedores. São retratos das versões resolvidas, não uma auditoria de todas as versões permitidas pelos manifestos nem de todas as dependências específicas de plataforma. Não foi possível determinar as configurações de segurança do repositório.

## Referências

- [Referência do Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guia de migração do Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Orientações sobre áudio nativo do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Guia de compilação de modelos personalizados do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Criador de modelos do ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Próximas etapas recomendadas

1. Valide os modelos padrão do projeto principal em C# cujos modelos padrão devem ser verificados, e considere versões mais recentes do Agent Framework após consultar as respectivas notas de versão.
2. Execute cada exemplo com o modelo padrão e todos os back-ends do Zava no Windows e no macOS, incluindo streaming, revisões, avaliação, transcrição e qualidade dos resultados de chamadas de ferramentas. Registre a variante do modelo e o hardware.
3. Valide de ponta a ponta o caminho de conversão e registro do Qwen3 ou substitua-o por uma receita atual verificada.
4. Verifique novamente os problemas históricos conhecidos no hardware pertinente. Conclua os fluxos de trabalho separados de problemas, pull requests e segurança privada antes de afirmar que o repositório foi validado por completo.
5. Adicione um fluxo de trabalho de pull request sem modelos para Windows e macOS que restaure as dependências, compile e execute o lint do Python, rode os testes específicos de Python e JavaScript, verifique a sintaxe do JavaScript e compile os três projetos em C# projetos. Adicione um teste de fumaça em C# #.

## Lista de ações dos mantenedores

- **Pull requests:** O snapshot anterior não retornou nenhum pull request aberto. A atualização agora está aberta como #31; analise as lacunas de validação listadas antes de mesclar.
- **Problemas:** Peça aos autores de #29 e #30 que tentem novamente as respectivas instalações. Analise a migração #7 antes de decidir se deve fechá-la. Não se propõe nenhum fechamento ou merge sem a confirmação dos mantenedores.
- **Upstream:** O guia de modelos personalizados do Microsoft Learn contém um link para um repositório indisponível de receitas do Olive. Informe esse link quebrado à equipe upstream após confirmar o canal apropriado; nenhum problema upstream foi aberto.
- **Saúde e segurança da comunidade:** Considere as orientações padrão da Microsoft sobre `SECURITY.md` e contribuições/. As configurações de segurança do repositório não foram verificadas. Um mantenedor deve verificar e, conforme apropriado, habilitar os alertas e as atualizações de segurança do Dependabot, a verificação de segredos com proteção contra envio e o CodeQL.
- **Segredos:** Não havia uma verificação dedicada de segredos em todo o histórico, portanto não é possível tirar conclusões sobre a rotação.
- **Runtimes e modelos:** Conclua as execuções com os modelos padrão, especialmente os casos de alocação nativa em JavaScript e seleção de provedor em C# ; as execuções no macOS e em NPU ainda não foram verificadas. Avalie separadamente as versões mais recentes do Agent Framework.

### Rascunhos de relatórios upstream

Estes candidatos a upstream são apenas rascunhos. Confirme o repositório correto e reproduza o comportamento antes de abrir um relatório.

**Alocação de contexto em JavaScript nativo**

> **Título:** A conversa nativa padrão com Phi-3.5 tenta alocar um cache de contexto grande
>
> No Windows x64, o SDK JavaScript 2.5.0 do Foundry Local carregou `Phi-3.5-mini-instruct-generic-cpu:2`, mas `ChatSession.processStreamingRequest()` falhou ao alocar um cache de chave-valor para um contexto de 131.072 tokens. Um limite de saída não resultou em uma execução concluída e verificada. Esclareça como limitar a alocação de contexto nativo e se o comprimento de contexto informado pelo modelo é esperado.

**Seleção de modelos ciente do provedor em C# #**

> **Título:** Variante TensorRT RTX selecionada após falha na configuração do provedor CUDA
>
> No Windows x64 com o SDK C do Foundry Local# 2.5.0, o download do provedor CUDA falhou enquanto outros provedores foram registrados. A pesquisa padrão `phi-3.5-mini` selecionou uma variante TensorRT RTX, cujo carregamento falhou porque `onnxruntime-genai-cuda.dll` estava ausente. Esclareça como os aplicativos devem escolher uma variante utilizável após uma configuração parcial do provedor.

**Link da documentação de modelos personalizados**

> **Título:** O guia de compilação de modelos personalizados contém um link para receitas do Olive indisponíveis
>
> O guia de compilação de modelos personalizados do Foundry Local contém um link para um repositório de receitas do Olive que retornou HTTP 404 quando verificado. Confirme a localização atual das receitas e atualize o link. O workshop aponta para a documentação do Olive como alternativa temporária.

**Metadados de duração de áudio em JavaScript**

> **Título:** Esclareça os metadados de duração retornados pela transcrição de áudio nativa
>
> Em uma verificação apenas do cache no Windows x64 com o SDK JavaScript 2.5.0 do Foundry Local e `whisper-tiny`, um arquivo WAV curto retornou o texto da transcrição sem que fosse observada a duração do áudio. Confirme se os metadados de duração são esperados e, em caso afirmativo, documente como obtê-los. Reproduza o caso com o SDK atual antes de abrir um relatório.

**Omissões em áudios longos no Whisper**

> **Título:** O Whisper medium pode omitir a maior parte de uma solicitação de áudio de 30 segundos
>
> No Windows x64 com o SDK Python 2.5.0 e `openai-whisper-medium-generic-cpu:4`, o intervalo de 30 a 60 segundos do `zava-full-project-walkthrough.wav` do workshop retornou apenas `the` com a opção de inglês. Duas solicitações separadas de 15 segundos para o mesmo intervalo retornaram uma quantidade substancialmente maior de fala. Os exemplos inalterados de Python e JavaScript também omitiram trechos em suas saídas completas. Investigue a duração esperada da solicitação e se esse comportamento é específico da variante do modelo ou do runtime. Este é um rascunho; nenhum problema upstream foi aberto.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->