# Changelog — Foundry Local Workshop

Todas as alterações importantes neste workshop estão documentadas abaixo.

---

## Não lançado — atualização do SDK e do workshop

### Alterado
- Migração dos exemplos de Python, JavaScript e C# e dos back-ends Zava para as APIs atuais do Foundry Local SDK, incluindo o conector Python Agent Framework e sessões de áudio nativas.
- Atualização dos pré-requisitos do workshop para Python 3.11–3.14, Node.js 22+ e .NET 10, e alinhamento dos requisitos do mecanismo do pacote JavaScript.
- Atualização dos guias de laboratório em inglês e do README para os comandos atuais da CLI, descoberta de recursos dos modelos, ciclo de vida do SDK e registro de modelos personalizados.
- Esclarecimento sobre quais problemas conhecidos históricos ainda precisam ser validados com as versões atuais do SDK e do hardware.
- Adição de um relatório de validação e restauração de exercícios guiados de SDK e agentes.
- Tornar o script de validação de NPU independente de um checkout ou descrição de hardware específicos.
- Seleção do Agent Framework 1.28.0 para o projeto C# principal e registro da versão no laboratório de agente único.
- Atualização do JavaScript SDK para 2.5.0 e uso de sessões nativas para chat e transcrição.

### Corrigido
- Tratamento consistente de respostas inesperadas do avaliador em todos os exemplos de avaliação, sem inventar pontuações padrão.
- Substituição de um link indisponível para receitas do Olive pela documentação acessível do Olive.
- Correção do caminho do servidor Web JavaScript para a interface Zava compartilhada.
- Atualização do link de informações da plataforma após a alteração da âncora upstream.
- Ignorar arquivos WAV de exemplo recém-gerados e variantes locais de arquivos de ambiente.
- Relatar como erros arquivos de áudio gerados ausentes ou vazios e contar separadamente os arquivos existentes.
- Correção dos problemas de lint dos exemplos Python e do projeto final.
- Manter os eventos de revisão e avaliação final do projeto final Python corretamente formatados como NDJSON.
- Rejeitar decisões inválidas do editor do projeto final em vez de tratá-las como aceitação.
- Preservação do áudio PCM de arquivos WAV com blocos RIFF estendidos ou adicionais nos exemplos de JavaScript e C# de transcrição.
- Correção do número da parte, das durações e das instruções de geração no guia de áudio de exemplo.

---

## 2026-03-11 — Partes 12 e 13, interface Web, reformulação do Whisper, WinML/correção do QNN e validação

### Adicionado
- **Parte 12: Criação de uma interface Web para o Zava Creative Writer** — novo guia de laboratório (`labs/part12-zava-ui.md`) com exercícios sobre NDJSON em streaming, navegador `ReadableStream`, indicadores de status do agente ao vivo e transmissão em tempo real do texto do artigo
- **Parte 13: Workshop concluído** — novo laboratório de resumo (`labs/part13-workshop-complete.md`) com uma recapitulação de todas as 12 partes, ideias adicionais e links de recursos
- **Interface front-end do Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — interface compartilhada de navegador em HTML/CSS/e JS puro, consumida pelos três back-ends
- **Servidor HTTP JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — novo servidor HTTP no estilo Express que encapsula o orquestrador para acesso pelo navegador
- **Back-end ASP.NET Core em C# #:** `zava-creative-writer-local/src/csharp-web/Program.cs` e `ZavaCreativeWriterWeb.csproj` — novo projeto de API mínima que disponibiliza a interface e transmite NDJSON
- **Gerador de amostras de áudio:** `samples/audio/generate_samples.py` — script TTS offline que usa `pyttsx3` para gerar arquivos WAV com tema Zava para a Parte 9
- **Amostra de áudio:** `samples/audio/zava-full-project-walkthrough.wav` — nova amostra de áudio mais longa para testes de transcrição
- **Script de validação:** `validate-npu-workaround.ps1` — script automatizado do PowerShell para validar a solução alternativa de NPU/QNN em todos os exemplos de C# #
- **SVGs dos diagramas Mermaid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Suporte multiplataforma do WinML:** Todos os 3 arquivos de C# `.csproj` # (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) agora usam TFM condicional e referências de pacote mutuamente exclusivas para suporte multiplataforma. No Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superset que inclui o plug-in QNN EP). Em sistemas não Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (SDK básico). O `win-arm64` RID fixo nos projetos Zava foi substituído por detecção automática. Uma solução alternativa de dependência transitiva exclui os recursos nativos de `Microsoft.ML.OnnxRuntime.Gpu.Linux` que tem uma referência win-arm64 com defeito. A solução alternativa anterior de NPU com try/catch foi removida de todos os 7 arquivos de C# .

### Alterado
- **Parte 9 (Whisper):** Grande reformulação — agora o JavaScript usa o recurso integrado `AudioClient` (`model.createAudioClient()`) do SDK em vez da inferência manual do ONNX Runtime; descrições da arquitetura, tabelas de comparação e diagramas do pipeline atualizados para refletir a abordagem de JS/e C# `AudioClient` em comparação com a abordagem de ONNX Runtime do Python
- **Parte 11:** Links de navegação atualizados (agora apontam para a Parte 12); inclusão de diagramas SVG renderizados para o fluxo e a sequência de chamadas de ferramentas
- **Parte 10:** Navegação atualizada para passar pela Parte 12 em vez de encerrar o workshop
- **Whisper em Python (`foundry-local-whisper.py`):** Expandido com amostras de áudio adicionais e tratamento de erros aprimorado
- **Whisper em JavaScript (`foundry-local-whisper.mjs`):** Reescrito para usar `model.createAudioClient()` com `audioClient.transcribe()` em vez de sessões manuais do ONNX Runtime
- **FastAPI em Python (`zava-creative-writer-local/src/api/main.py`):** Atualizado para disponibilizar arquivos estáticos da interface junto com a API
- **Console Zava em C# # (`zava-creative-writer-local/src/csharp/Program.cs`):** Solução alternativa de NPU removida (agora tratada pelo pacote WinML)
- **README.md:** Adicionada a seção da Parte 12 com tabelas de exemplos de código e acréscimos aos back-ends; adicionada a seção da Parte 13; objetivos de aprendizagem e estrutura do projeto atualizados
- **KNOWN-ISSUES.md:** Problema resolvido #7 (C# — variante de modelo de NPU do SDK, agora tratada pelo pacote WinML). Os problemas restantes foram renumerados para #1–#6. Detalhes do ambiente atualizados com o .NET SDK 10.0.104
- **AGENTS.md:** Árvore da estrutura do projeto atualizada com novas `zava-creative-writer-local` entradas (`ui/`, `csharp-web/`, `server.mjs`); pacotes principais de C# e detalhes do TFM condicional atualizados
- **laboratórios/part2-foundry-local-sdk.md:** Exemplo atualizado `.csproj` para mostrar o padrão multiplataforma completo com TFM condicional, referências de pacote mutuamente exclusivas e nota explicativa

### Validado
- Todos os 3 projetos de C# # (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) compilam com sucesso no Windows ARM64
- Exemplo de chat (`dotnet run chat`): o modelo é carregado como `phi-3.5-mini-instruct-qnn-npu:1` pelo WinML/QNN — a variante de NPU é carregada diretamente, sem fallback para CPU
- Exemplo de agente (`dotnet run agent`): executa de ponta a ponta com conversa de vários turnos, código de saída 0
- Foundry Local CLI v0.8.117 e SDK v0.9.0 no .NET SDK 9.0.312

---

## 2026-03-11 — Correções de código, limpeza de modelos, diagramas Mermaid e validação

### Corrigido
- **Todas as 21 amostras de código (7 de Python, 7 de JavaScript, 7 de C#):** # `model.unload()` / `unload_model()` / `model.UnloadAsync()` Adicionada limpeza ao encerrar para resolver avisos de vazamento de memória do OGA (Problema conhecido #4)
- **csharp/WhisperTranscription.cs:** Caminho relativo frágil `AppContext.BaseDirectory` substituído por `FindSamplesDirectory()` que percorre os diretórios superiores para localizar `samples/audio` com confiabilidade (Problema conhecido #7)
- **csharp/csharp.csproj:** Valor fixo `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` substituído por fallback de detecção automática usando `$(NETCoreSdkRuntimeIdentifier)` para que `dotnet run` funcione em qualquer plataforma sem a flag `-r` # ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Alterado
- **Parte 8:** Diagrama do loop de iteração orientado por avaliação convertido de um diagrama ASCII em caixa para uma imagem SVG renderizada
- **Parte 10:** Diagrama do pipeline de compilação convertido de setas ASCII para uma imagem SVG renderizada
- **Parte 11:** Diagramas do fluxo e da sequência de chamadas de ferramentas convertidos em imagens SVG renderizadas
- **Parte 10:** Seção "Workshop concluído!" movida para a Parte 11 (o laboratório final); substituída pelo link "Próximas etapas"
- **KNOWN-ISSUES.md:** Revalidação completa de todos os problemas com a CLI v0.8.117. Removidos os resolvidos: vazamento de memória do OGA (limpeza adicionada), caminho do Whisper (FindSamplesDirectory), inferência sustentada com HTTP 500 (não reproduzível, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice limitações (agora funciona com `"required"` e direcionamento de função específico no qwen2.5-0.5b). Problema do Whisper em JS atualizado — agora todos os arquivos retornam saída vazia/binária (regressão da v0.9.x, gravidade elevada para Major). Atualizado #4 RIDs de C# com solução alternativa de detecção automática e [#497](https://github.com/microsoft/Foundry-Local/issues/497) link. Restam 7 problemas em aberto.
- **javascript/foundry-local-whisper.mjs:** Nome da variável de limpeza corrigido (`whisperModel` → `model`)

### Validado
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — executados com sucesso com limpeza
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — executados com sucesso com limpeza
- C#: `dotnet build` compila sem avisos e sem erros (destino net9.0)
- Todos os 7 arquivos Python passam na `py_compile` verificação de sintaxe
- Todos os 7 arquivos JavaScript passam na `node --check` validação de sintaxe

---

## 2026-03-10 — Parte 11: chamadas de ferramentas, expansão da API do SDK e cobertura de modelos

### Adicionado
- **Parte 11: chamadas de ferramentas com modelos locais** — novo guia de laboratório (`labs/part11-tool-calling.md`) com 8 exercícios sobre esquemas de ferramentas, fluxo de vários turnos, várias chamadas de ferramentas, ferramentas personalizadas, chamadas de ferramentas com ChatClient e `tool_choice`
- **Exemplo em Python:** `python/foundry-local-tool-calling.py` — chamadas de ferramentas com `get_weather`/`get_population` ferramentas usando o OpenAI SDK
- **Exemplo em JavaScript:** `javascript/foundry-local-tool-calling.mjs` — chamadas de ferramentas usando o recurso nativo do SDK `ChatClient` (`model.createChatClient()`)
- **Exemplo em C# #:** `csharp/ToolCalling.cs` — chamadas de ferramentas usando `ChatTool.CreateFunctionTool()` com o OpenAI C# SDK
- **Parte 2, Exercício 7:** Nativo `ChatClient` — `model.createChatClient()` (JS) e `model.GetChatClientAsync()` (C#) como alternativas ao OpenAI SDK
- **Parte 2, Exercício 8:** Variantes de modelo e seleção de hardware — `selectVariant()`, `variants`, tabela de variantes de NPU (7 modelos)
- **Parte 2, Exercício 9:** Atualização de modelos e do catálogo — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Parte 2, Exercício 10:** Modelos de raciocínio — `phi-4-mini-reasoning` com `<think>` exemplos de análise de tags
- **Parte 3, Exercício 4:** `createChatClient` como alternativa ao OpenAI SDK, com documentação do padrão de callback de streaming
- **AGENTS.md:** Adicionadas convenções de programação para chamadas de ferramentas, ChatClient e modelos de raciocínio

### Alterado
- **Parte 1:** Catálogo de modelos expandido — adicionados phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Parte 2:** Tabelas de referência da API expandidas — adicionados `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Parte 2:** Exercícios renumerados de 7–9 para 10–13 para acomodar os novos exercícios
- **Parte 3:** Tabela de principais aprendizados atualizada para incluir o ChatClient nativo
- **README.md:** Adicionada a seção da Parte 11 com uma tabela de exemplos de código; adicionado objetivo de aprendizagem #11; árvore da estrutura do projeto atualizada
- **csharp/Program.cs:** Adicionado `toolcall` case ao roteador da CLI e texto de ajuda atualizado

---

## 2026-03-09 — Atualização do SDK v0.9.0, inglês britânico e etapa de validação

### Alterado
- **Todas as amostras de código (Python, JavaScript, C#):** Atualizadas para a API do Foundry Local SDK v0.9.0 — corrigido `await catalog.getModel()` (estava ausente `await`), atualizado `FoundryLocalManager` os padrões de inicialização e corrigida a descoberta do endpoint
- **Todos os guias de laboratório (Partes 1–10):** Convertidos para inglês britânico (colour, catalogue, optimised etc.)
- **Todos os guias de laboratório:** Exemplos de código do SDK atualizados para corresponder à superfície da API v0.9.0
- **Todos os guias de laboratório:** Tabelas de referência da API e blocos de código dos exercícios atualizados
- **Correção crítica de JavaScript:** Adicionado o elemento ausente `await` em `catalog.getModel()` — retornava um `Promise` e não um `Model` objeto, causando falhas silenciosas nas etapas seguintes

### Validados
- Todos os exemplos de Python são executados com sucesso no serviço Foundry Local
- Todos os exemplos de JavaScript são executados com sucesso (Node.js 18+)
- C# o projeto compila e é executado no .NET 9.0 (compatibilidade futura com o assembly do SDK net8.0)
- 29 arquivos modificados e validados em todo o workshop

---

## Índice de arquivos

| Arquivo | Última atualização | Descrição |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Catálogo de modelos ampliado |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Novos exercícios 7–10, tabelas da API ampliadas |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Novo exercício 4 (ChatClient), principais aprendizados atualizados |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + inglês britânico |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + inglês britânico |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + inglês britânico |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + inglês britânico |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diagrama Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + inglês britânico |
| `labs/part10-custom-models.md` | 2026-03-11 | Diagrama Mermaid, Workshop Complete movido para a Parte 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Novo laboratório, diagramas Mermaid, seção Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Novo: exemplo de chamada de ferramentas |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Novo: exemplo de chamada de ferramentas |
| `csharp/ToolCalling.cs` | 2026-03-10 | Novo: exemplo de chamada de ferramentas |
| `csharp/Program.cs` | 2026-03-10 | Adicionado `toolcall` comando da CLI |
| `README.md` | 2026-03-10 | Parte 11, estrutura do projeto |
| `AGENTS.md` | 2026-03-10 | Chamada de ferramentas + convenções de ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Problema resolvido removido #7; restam 6 problemas em aberto |
| `csharp/csharp.csproj` | 2026-03-11 | TFM multiplataforma, WinML/referências condicionais ao SDK base |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM multiplataforma, detecção automática de RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM multiplataforma, detecção automática de RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Removida a tentativa de NPU/solução alternativa com catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | Removida a tentativa de NPU/solução alternativa com catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | Removida a tentativa de NPU/solução alternativa com catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | Removida a tentativa de NPU/solução alternativa com catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Removida a tentativa de NPU/solução alternativa com catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Exemplo de .csproj multiplataforma |
| `AGENTS.md` | 2026-03-11 | Pacotes do C# e detalhes de TFM |
| `CHANGELOG.md` | 2026-03-11 | Este arquivo |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->