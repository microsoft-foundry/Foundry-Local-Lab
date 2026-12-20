# Registo de alterações — Foundry Local Workshop

Todas as alterações relevantes a este workshop estão documentadas abaixo.

---

## Por lançar — atualização do SDK e do workshop

### Alterado
- Migrados os exemplos de Python, JavaScript e C# e os backends Zava para as APIs atuais do Foundry Local SDK, incluindo o conector Python Agent Framework e sessões de áudio nativas.
- Atualizados os pré-requisitos do workshop para Python 3.11–3.14, Node.js 22+ e .NET 10, e alinhados os requisitos do motor dos pacotes JavaScript.
- Atualizados os guias dos exercícios em inglês e o README para incluir os comandos CLI atuais, a deteção das capacidades dos modelos, o ciclo de vida do SDK e o registo de modelos personalizados.
- Clarificado quais os problemas conhecidos históricos que ainda necessitam de validação com as versões atuais do SDK e o hardware.
- Adicionado um relatório de validação e repostos os exercícios guiados do SDK e dos agentes.
- Tornado o script de validação da NPU independente de uma determinada cópia do repositório e descrição do hardware.
- Selecionada a versão 1.28.0 do Agent Framework para o projeto principal em C# e indicada a versão no exercício de agente único.
- Atualizado o SDK de JavaScript para a versão 2.5.0 e utilizadas sessões nativas para o chat e a transcrição.

### Corrigido
- Tratadas de forma consistente as respostas inesperadas do juiz em todos os exemplos de avaliação, sem inventar pontuações predefinidas.
- Substituído um link indisponível para as receitas do Olive pela documentação acessível do Olive.
- Corrigido o caminho do servidor Web JavaScript para a interface de utilizador Zava partilhada.
- Atualizado o link para as informações da plataforma após a alteração da âncora a montante.
- Ignorados os novos ficheiros WAV de exemplo gerados e as variantes locais dos ficheiros de ambiente.
- Assinalados como erros os ficheiros de áudio gerados em falta ou vazios e contados separadamente os ficheiros existentes.
- Corrigidos os problemas encontrados pelo lint nos exemplos Python e no projeto final.
- Mantidos os eventos de revisão e avaliação final do projeto final Python devidamente formatados como NDJSON.
- Rejeitadas as decisões inválidas do editor do projeto final em vez de as tratar como aceitação.
- Preservado o áudio PCM dos ficheiros WAV com blocos RIFF alargados ou adicionais nos exemplos de transcrição em JavaScript e C# transcription.
- Corrigidos o número da parte, as durações e as instruções de geração no guia de áudio de exemplo.

---

## 2026-03-11 — Partes 12 e 13, interface Web, reescrita do Whisper, correção do WinML/QNN e validação

### Adicionado
- **Parte 12: Criar uma interface Web para o Zava Creative Writer** — novo guia de exercícios (`labs/part12-zava-ui.md`) com exercícios sobre NDJSON em fluxo, o navegador `ReadableStream`, indicadores de estado do agente em tempo real e transmissão em fluxo do texto do artigo
- **Parte 13: Workshop concluído** — novo exercício de síntese (`labs/part13-workshop-complete.md`) com uma recapitulação das 12 partes, ideias adicionais e ligações para recursos
- **Interface de utilizador Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — interface partilhada em HTML simples/CSS/interface de navegador em JS utilizada pelos três backends
- **Servidor HTTP JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — novo servidor HTTP ao estilo Express que envolve o orquestrador para permitir o acesso através do navegador
- **Backend ASP.NET Core em C# #:** `zava-creative-writer-local/src/csharp-web/Program.cs` e `ZavaCreativeWriterWeb.csproj` — novo projeto de API minimalista que disponibiliza a interface de utilizador e transmite NDJSON em fluxo
- **Gerador de exemplos de áudio:** `samples/audio/generate_samples.py` — script TTS offline que utiliza `pyttsx3` para gerar ficheiros WAV com o tema Zava para a Parte 9
- **Exemplo de áudio:** `samples/audio/zava-full-project-walkthrough.wav` — novo exemplo de áudio mais longo para testar a transcrição
- **Script de validação:** `validate-npu-workaround.ps1` — script PowerShell automatizado para validar a solução alternativa da NPU/QNN em todos os exemplos em C# #
- **Diagramas Mermaid em SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Suporte multiplataforma para WinML:** Todos os 3 ficheiros C# `.csproj` agora utilizam um TFM condicional e referências de pacotes mutuamente exclusivas para permitir o suporte multiplataforma. No Windows: (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) ; `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superset que inclui o plug-in QNN EP). Em sistemas não Windows: `net9.0` ; `Microsoft.AI.Foundry.Local` (TFM +)SDK base `win-arm64` . O `Microsoft.ML.OnnxRuntime.Gpu.Linux` RID codificado diretamente nos projetos Zava foi substituído por deteção automática. Uma solução alternativa para uma dependência transitiva exclui os recursos nativos de/, que contém uma referência win-arm64 com problemas. A solução alternativa anterior para a NPU com try# catch foi removida dos 7 ficheiros C.

### Alterado
- **Parte 9 (Whisper):** Reescrita substancial — o JavaScript utiliza agora o `AudioClient` (`model.createAudioClient()`) integrado no SDK em vez da inferência manual do ONNX Runtime; foram atualizadas as descrições da arquitetura, as tabelas comparativas e os diagramas do fluxo de processamento para refletir a abordagem de JS/e C# `AudioClient` em comparação com a abordagem Python com ONNX Runtime
- **Parte 11:** Atualizadas as ligações de navegação (agora aponta para a Parte 12); adicionados diagramas SVG renderizados para o fluxo de chamadas de ferramentas e a sequência
- **Parte 10:** Atualizada a navegação para encaminhar para a Parte 12 em vez de terminar o workshop
- **Whisper em Python (`foundry-local-whisper.py`):** Expandido com exemplos de áudio adicionais e tratamento de erros melhorado
- **Whisper em JavaScript (`foundry-local-whisper.mjs`):** Reescrito para utilizar `model.createAudioClient()` com `audioClient.transcribe()` em vez de sessões manuais do ONNX Runtime
- **FastAPI em Python (`zava-creative-writer-local/src/api/main.py`):** Atualizado para disponibilizar ficheiros de interface estáticos juntamente com a API
- **Consola Zava em C# # (`zava-creative-writer-local/src/csharp/Program.cs`):** Removida a solução alternativa da NPU (agora tratada pelo pacote WinML)
- **README.md:** Adicionada uma secção da Parte 12 com tabelas de exemplos de código e adições aos backends; adicionada uma secção da Parte 13; atualizados os objetivos de aprendizagem e a estrutura do projeto
- **KNOWN-ISSUES.md:** Removido o problema resolvido #7 (C# Variante de modelo NPU do SDK — agora tratada pelo pacote WinML). Os restantes problemas foram renumerados para #1–#6. Detalhes do ambiente atualizados com o .NET SDK 10.0.104
- **AGENTS.md:** Árvore da estrutura do projeto atualizada com novas `zava-creative-writer-local` entradas (`ui/`, `csharp-web/`, `server.mjs`); atualizados os principais pacotes C# # e os detalhes do TFM condicional
- **Exercícios/part2-foundry-local-sdk.md:** Atualizado o `.csproj` exemplo para apresentar o padrão multiplataforma completo, com TFM condicional, referências de pacotes mutuamente exclusivas e uma nota explicativa

### Validado
- Todos os 3 projetos em C# # (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) compilam com êxito no Windows ARM64
- Exemplo de chat (`dotnet run chat`): o modelo é carregado como `phi-3.5-mini-instruct-qnn-npu:1` através do WinML/QNN — a variante NPU é carregada diretamente sem recurso à CPU
- Exemplo de agente (`dotnet run agent`): executa de ponta a ponta com uma conversa com várias interações e código de saída 0
- Foundry Local CLI v0.8.117 e SDK v0.9.0 no .NET SDK 9.0.312

---

## 2026-03-11 — Correções de código, limpeza de modelos, diagramas Mermaid e validação

### Corrigido
- **Todos os 21 exemplos de código (7 em Python, 7 em JavaScript e 7 em C##):** Adicionada `model.unload()` / `unload_model()` / `model.UnloadAsync()` a limpeza à saída para resolver os avisos de fuga de memória do OGA (Problema conhecido #4)
- **csharp/WhisperTranscription.cs:** Substituído o caminho relativo `AppContext.BaseDirectory` frágil por `FindSamplesDirectory()` que percorre os diretórios ascendentes para localizar `samples/audio` de forma fiável (Problema conhecido #7)
- **csharp/csharp.csproj:** Substituído o valor `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` codificado diretamente por deteção automática com recurso a `$(NETCoreSdkRuntimeIdentifier)` para que `dotnet run` funcione em qualquer plataforma sem a opção `-r` # ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Alterado
- **Parte 8:** Convertido o diagrama ASCII em caixa do ciclo de iteração orientado pela avaliação numa imagem SVG renderizada
- **Parte 10:** Convertido o diagrama ASCII de setas do fluxo de compilação numa imagem SVG renderizada
- **Parte 11:** Convertidos os diagramas do fluxo de chamadas de ferramentas e da sequência em imagens SVG renderizadas
- **Parte 10:** Movida a secção «Workshop concluído!» para a Parte 11 (o exercício final); substituída pela ligação «Próximos passos»
- **KNOWN-ISSUES.md:** Revalidação completa de todos os problemas em relação à CLI v0.8.117. Removidos os problemas resolvidos: fuga de memória do OGA (a limpeza foi adicionada), caminho do Whisper (FindSamplesDirectory), inferência prolongada com HTTP 500 (não foi possível reproduzir, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice limitações (agora funciona com `"required"` e seleção de funções específicas no qwen2.5-0.5b). Problema do Whisper em JS atualizado — todos os ficheiros devolvem agora uma saída binária/vazia (regressão da versão v0.9.x, gravidade elevada para Major). Atualizados #4 RID em C# com solução alternativa de deteção automática e [#497](https://github.com/microsoft/Foundry-Local/issues/497) ligação. Restam 7 problemas em aberto.
- **javascript/foundry-local-whisper.mjs:** Corrigido o nome da variável de limpeza (`whisperModel` → `model`)

### Validado
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — executado com êxito com limpeza
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — executado com êxito com limpeza
- C##: `dotnet build` é executado com 0 avisos e 0 erros (destino net9.0)
- Os 7 ficheiros Python passam na `py_compile` verificação de sintaxe
- Os 7 ficheiros JavaScript passam na `node --check` validação de sintaxe

---

## 2026-03-10 — Parte 11: chamadas de ferramentas, expansão da API do SDK e cobertura de modelos

### Adicionado
- **Parte 11: Chamadas de ferramentas com modelos locais** — novo guia de exercícios (`labs/part11-tool-calling.md`) com 8 exercícios sobre esquemas de ferramentas, fluxo com várias interações, chamadas a várias ferramentas, ferramentas personalizadas, chamadas de ferramentas do ChatClient e `tool_choice`
- **Exemplo em Python:** `python/foundry-local-tool-calling.py` — chamadas de ferramentas com `get_weather`/`get_population` ferramentas através do OpenAI SDK
- **Exemplo em JavaScript:** `javascript/foundry-local-tool-calling.mjs` — chamadas de ferramentas com o `ChatClient` (`model.createChatClient()`)
- **Exemplo em C# #:** `csharp/ToolCalling.cs` — chamadas de ferramentas com `ChatTool.CreateFunctionTool()` OpenAI em C# SDK
- **Parte 2, Exercício 7:** Nativo `ChatClient` — `model.createChatClient()` (JS) e `model.GetChatClientAsync()` (C#) como alternativas ao OpenAI SDK
- **Parte 2, Exercício 8:** Variantes de modelos e seleção de hardware — `selectVariant()`, `variants`, tabela de variantes NPU (7 modelos)
- **Parte 2, Exercício 9:** Atualização de modelos e do catálogo — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Parte 2, Exercício 10:** Modelos de raciocínio — `phi-4-mini-reasoning` com `<think>` exemplos de análise de etiquetas
- **Parte 3, Exercício 4:** `createChatClient` como alternativa ao OpenAI SDK, com documentação do padrão de callback de transmissão em fluxo
- **AGENTS.md:** Adicionadas convenções de programação para chamadas de ferramentas, ChatClient e modelos de raciocínio

### Alterado
- **Parte 1:** Catálogo de modelos expandido — adicionados phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b e whisper-large-v3-turbo
- **Parte 2:** Tabelas de referência da API expandidas — adicionados `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Parte 2:** Exercícios 7–9 renumerados para 10–13 para acomodar os novos exercícios
- **Parte 3:** Tabela de principais conclusões atualizada para incluir o ChatClient nativo
- **README.md:** Adicionada a secção da Parte 11 com uma tabela de exemplos de código; adicionado um objetivo de aprendizagem #11; atualizada a árvore da estrutura do projeto
- **csharp/Program.cs:** Adicionado o caso `toolcall` ao encaminhador da CLI e atualizado o texto de ajuda

---

## 2026-03-09 — Atualização para SDK v0.9.0, inglês britânico e ronda de validação

### Alterado
- **Todos os exemplos de código (Python, JavaScript, C#):** Atualizados para a API Foundry Local SDK v0.9.0 — corrigido o problema de `await catalog.getModel()` (em falta `await`), atualizado `FoundryLocalManager` os padrões de inicialização e corrigida a deteção do endpoint
- **Todos os guias de exercícios (Partes 1–10):** Convertidos para inglês britânico (colour, catalogue, optimised, etc.)
- **Todos os guias de laboratório:** Exemplos de código do SDK atualizados para corresponder à superfície da API v0.9.0
- **Todos os guias de laboratório:** Tabelas de referência da API e blocos de código dos exercícios atualizados
- **Correção crítica de JavaScript:** Adicionado o elemento em falta `await` em `catalog.getModel()` — devolvia um `Promise` não um `Model` objeto, causando falhas silenciosas a jusante

### Validado
- Todos os exemplos de Python são executados com sucesso com o serviço Foundry Local
- Todos os exemplos de JavaScript são executados com sucesso (Node.js 18 ou posterior)
- C# o projeto compila e é executado no .NET 9.0 (compatibilidade futura com o assembly do SDK net8.0)
- 29 ficheiros modificados e validados ao longo do workshop

---

## Índice de ficheiros

| Ficheiro | Última atualização | Descrição |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Catálogo de modelos expandido |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Novos exercícios 7–10, tabelas da API expandidas |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Novo exercício 4 (ChatClient), conclusões atualizadas |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + inglês britânico |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + inglês britânico |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + inglês britânico |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + inglês britânico |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diagrama Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + inglês britânico |
| `labs/part10-custom-models.md` | 2026-03-11 | Diagrama Mermaid, Workshop Complete transferido para a Parte 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Novo laboratório, diagramas Mermaid, secção Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Novo: exemplo de chamada de ferramentas |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Novo: exemplo de chamada de ferramentas |
| `csharp/ToolCalling.cs` | 2026-03-10 | Novo: exemplo de chamada de ferramentas |
| `csharp/Program.cs` | 2026-03-10 | Adicionado `toolcall` comando CLI |
| `README.md` | 2026-03-10 | Parte 11, estrutura do projeto |
| `AGENTS.md` | 2026-03-10 | Chamada de ferramentas + convenções do ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Removido o problema resolvido #7; permanecem 6 problemas em aberto |
| `csharp/csharp.csproj` | 2026-03-11 | TFM multiplataforma, WinML/referências condicionais ao SDK base |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM multiplataforma, deteção automática do RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM multiplataforma, deteção automática do RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Removida a solução alternativa try/catch para NPU |
| `csharp/SingleAgent.cs` | 2026-03-11 | Removida a solução alternativa try/catch para NPU |
| `csharp/MultiAgent.cs` | 2026-03-11 | Removida a solução alternativa try/catch para NPU |
| `csharp/RagPipeline.cs` | 2026-03-11 | Removida a solução alternativa try/catch para NPU |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Removida a solução alternativa try/catch para NPU |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Exemplo de .csproj multiplataforma |
| `AGENTS.md` | 2026-03-11 | Atualizados os pacotes de C# e os detalhes do TFM |
| `CHANGELOG.md` | 2026-03-11 | Este ficheiro |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->