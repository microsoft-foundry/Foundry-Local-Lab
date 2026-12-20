# Instruções para agentes de programação

Este ficheiro fornece contexto para agentes de programação com IA (GitHub Copilot, Copilot Workspace, Codex, etc.) que trabalham neste repositório.

## Descrição geral do projeto

Esta é uma **oficina prática** para criar aplicações de IA com o [Foundry Local](https://foundrylocal.ai) — um runtime leve que transfere, gere e disponibiliza modelos de linguagem inteiramente no dispositivo, através de uma API compatível com OpenAI. A oficina inclui guias passo a passo e exemplos de código executáveis em Python, JavaScript e C#.

## Estrutura do repositório

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Detalhes das linguagens e das frameworks

### Python
- **Localização:** `python/`, `zava-creative-writer-local/src/api/`
- **Dependências:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Pacotes principais:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Intervalo de versões suportadas na oficina:** Python 3.11–3.14 (Requisito do conector do Agent Framework)
- **Executar:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Localização:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Dependências:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Pacotes principais:** `foundry-local-sdk`, `openai`
- **SDK do Foundry Local:** Ambos os manifestos de JavaScript fixam a versão `foundry-local-sdk` 2.5.0.
- **Sistema de módulos:** Módulos ES (`.mjs` ficheiros, `"type": "module"`)
- **Versão mínima:** Node.js 22+
- **Executar:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Localização:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Ficheiros do projeto:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Pacotes principais:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Destino:** .NET 10.0 (TFM condicional: `net10.0-windows10.0.26100` no Windows, `net10.0` noutros sistemas)
- **Executar:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Convenções de programação

### Geral
- Todos os exemplos de código são **exemplos autónomos num único ficheiro** — sem bibliotecas utilitárias partilhadas nem abstrações.
- Cada exemplo é executado de forma independente depois de instalar as respetivas dependências.
- As chaves de API são claramente valores fictícios, como `"foundry-local"` ou `"not-required"`.
- Detete o URL dinâmico do serviço local em tempo de execução (`manager.urls[0]` em Python e JavaScript), e acrescente `/v1` para o cliente OpenAI.
- O SDK do Foundry Local trata do arranque do serviço e da deteção do endpoint; prefira os padrões do SDK em vez de portas codificadas.

### Python
- Utilize `openai` SDK com `OpenAI(base_url=..., api_key="not-required")`.
- Inicialize `FoundryLocalManager` com `Configuration` depois, utilize `foundry_local_sdk`para o ciclo de vida gerido pelo SDK. `FoundryLocalManager.instance` Transmissão em fluxo: percorra iterativamente o objeto
- com `stream` Não existem anotações de tipos nos ficheiros de exemplo `for chunk in stream:`.
- mantenha os exemplos concisos para os participantes na oficina (JavaScript).

### Sintaxe de módulos ES:
- Crie o gestor com `import ... from "..."`.
- , depois obtenha e carregue um modelo através de `FoundryLocalManager.create({ appName })`Para conversação nativa, utilize `manager.catalog`.
- e `ChatSession`, `Request` ; consuma `Item`com `processStreamingRequest()` e elimine a sessão e o gestor. `for await` O exemplo do Whisper utiliza
- e `AudioSession` ; examine o `Item.audioFromUri()`texto `speechResult` Para exemplos HTTP compatíveis com OpenAI, inicie o serviço Web e utilize
- de `OpenAI` com o URL detetado. `"openai"` O nível superior
- é utilizado em todo o código. `await` C

### Nullable ativado, usings implícitos, .NET 10.#
- Utilize
- e `FoundryLocalManager.CreateAsync()` para o ciclo de vida gerido pelo SDK. `manager.StartWebServiceAsync()` Transmissão em fluxo:
- com `CompleteChatStreaming()` O método principal `foreach (var update in completionUpdates)`.
- é um encaminhador de CLI que direciona para métodos estáticos `csharp/Program.cs` . `RunAsync()` Chamada de ferramentas

### O suporte para chamadas de ferramentas varia consoante o modelo e a variante; consulte os metadados atuais do catálogo.
- Os esquemas das ferramentas seguem o formato JSON de chamada de funções da OpenAI
- A conversa segue um padrão com várias interações: utilizador → assistente (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- → ferramenta (tool_calls) resultados (→ assistente) resposta final (O).
- nas mensagens de resultado da ferramenta tem de corresponder ao `tool_call_id` da chamada de ferramenta do modelo. `id` Os exemplos utilizam clientes compatíveis com OpenAI; em C
- as ferramentas são definidas com# Clientes do SDK nativo `ChatTool.CreateFunctionTool()`.

### O SDK de JavaScript 2.5.0 suporta nativamente
- e `ChatSession` . Os métodos diretos antigos `AudioSession`e `ChatClient` estão obsoletos; `AudioClient` devolve um iterável assíncrono. `completeStreamingChat()` O exemplo de chamada de ferramentas em JavaScript mantém o HTTP compatível com OpenAI porque a validação direta das mensagens
- rejeita chamadas de ferramentas do assistente com conteúdo nulo. `ChatClient` As APIs nativas variam consoante a versão do SDK; utilize exemplos da
- referência atual do SDK [para o pacote instalado.](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) Modelos de raciocínio

### Os marcadores de raciocínio são específicos de cada modelo. Consulte a documentação do modelo selecionado antes de os analisar.
- Guias das aulas práticas

## Os ficheiros das aulas práticas encontram-se em

em formato Markdown. Seguem uma estrutura consistente: `labs/` Imagem de cabeçalho com logótipo
- Título e chamada de atenção com o objetivo
- Descrição geral, objetivos de aprendizagem e pré-requisitos
- Secções de explicação de conceitos com diagramas
- Exercícios numerados com blocos de código e resultados esperados
- Tabela de síntese, principais conclusões e leituras adicionais
- Ligação de navegação para a parte seguinte
- Ao editar o conteúdo das aulas práticas:

Mantenha o estilo de formatação Markdown existente e a hierarquia das secções.
- Os blocos de código têm de especificar a linguagem
- Forneça variantes em bash e PowerShell para comandos de shell quando o sistema operativo for relevante. (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Utilize os estilos de
- e `> **Note:**`, `> **Tip:**`para as chamadas de atenção. `> **Troubleshooting:**` As tabelas utilizam o formato
- com barras verticais. `| Header | Header |` Comandos de compilação e teste

## Ação

| Comando | Exemplos de Python |
|--------|---------|
| **Exemplos de JS** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Exemplos de C** | `cd javascript && npm install && node <script>.mjs` |
| **Zava Python# Zava JS** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava JS** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **web** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava C (Zava C)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **web#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **CLI do Foundry Local# (Gerar diagramas)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **requer privilégios de root** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Licença** | `npx mmdc -i <input>.mmd -o <output>.svg` (CLI do Foundry Local `npm install`) |

## é utilizada nos exercícios da CLI

- **ou** O (`winget install Microsoft.FoundryLocal` serviço Web opcional do Foundry Local `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- disponibiliza uma API REST compatível com OpenAI numa porta dinâmica. **Não são necessários serviços na cloud, chaves de API nem subscrições do Azure para executar qualquer exemplo.** A Parte 10
- modelos personalizados
- também requer (e transfere os pesos do modelo do Hugging Face.) Ficheiros que não devem ser submetidos `onnxruntime-genai` O

## deve excluir

e fá-lo na maioria dos casos `.gitignore` — ambientes virtuais Python (— dependências do npm):
- `.venv/` — ficheiros ONNX compilados
- `node_modules/` — ficheiros binários grandes gerados pela Parte 10
- `models/` — cache de transferências de modelos do Hugging Face (— diretório de trabalho do Microsoft Olive)
- `cache_dir/` — exemplos de áudio gerados
- `.olive-cache/` regenerados através de
- `samples/audio/*.wav` Artefactos de compilação Python padrão (, etc. `python samples/audio/generate_samples.py`)
- Licença (`__pycache__/`, `*.egg-info/`, `dist/`MIT — consulte)

## Geral

O ficheiro `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->