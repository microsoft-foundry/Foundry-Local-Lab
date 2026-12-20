# Instruções para agentes de codificação

Este arquivo fornece contexto para agentes de codificação com IA (GitHub Copilot, Copilot Workspace, Codex etc.) que trabalham neste repositório.

## Visão geral do projeto

Este é um **workshop prático** para criar aplicações de IA com o [Foundry Local](https://foundrylocal.ai) — um runtime leve que baixa, gerencia e disponibiliza modelos de linguagem inteiramente no dispositivo por meio de uma API compatível com OpenAI. O workshop inclui guias de laboratório passo a passo e exemplos de código executáveis em Python, JavaScript e C#.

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

## Detalhes de linguagens e frameworks

### Python
- **Localização:** `python/`, `zava-creative-writer-local/src/api/`
- **Dependências:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Pacotes principais:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Intervalo de versões compatível com o workshop:** Python 3.11–3.14 (Requisito do conector do Agent Framework)
- **Executar:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Localização:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Dependências:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Pacotes principais:** `foundry-local-sdk`, `openai`
- **SDK do Foundry Local:** Ambos os arquivos de manifesto do JavaScript fixam a versão `foundry-local-sdk` 2.5.0.
- **Sistema de módulos:** módulos ES (`.mjs` arquivos, `"type": "module"`)
- **Versão mínima:** Node.js 22+
- **Executar:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Localização:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Arquivos do projeto:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Pacotes principais:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Destino:** .NET 10.0 (TFM condicional: `net10.0-windows10.0.26100` no Windows, `net10.0` em outros sistemas)
- **Executar:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Convenções de codificação

### Geral
- Todos os exemplos de código são **exemplos autocontidos em um único arquivo** — sem bibliotecas utilitárias ou abstrações compartilhadas.
- Cada exemplo é executado de forma independente após a instalação de suas próprias dependências.
- As chaves de API são claramente marcadores fictícios, como `"foundry-local"` ou `"not-required"`.
- Descubra a URL dinâmica do serviço local durante a execução (`manager.urls[0]` em Python e JavaScript), e depois acrescente `/v1` para o cliente OpenAI.
- O SDK do Foundry Local gerencia a inicialização do serviço e a descoberta do endpoint; prefira os padrões do SDK em vez de portas codificadas diretamente.

### Python
- Use `openai` SDK com `OpenAI(base_url=..., api_key="not-required")`.
- Inicialize `FoundryLocalManager` com `Configuration` depois use `foundry_local_sdk`e então use `FoundryLocalManager.instance` para o ciclo de vida gerenciado pelo SDK.
- Streaming: percorra `stream` o objeto com `for chunk in stream:`.
- Os arquivos de exemplo não têm anotações de tipo (para manter os exemplos concisos para quem participa do workshop).

### JavaScript
- Sintaxe de módulo ES: `import ... from "..."`.
- Crie o gerenciador com `FoundryLocalManager.create({ appName })`, depois obtenha e carregue um modelo por meio de `manager.catalog`.
- Para chat nativo, use `ChatSession`, `Request` e `Item`; consuma `processStreamingRequest()` com `for await` e descarte a sessão e o gerenciador.
- O exemplo do Whisper usa `AudioSession` e `Item.audioFromUri()`; examine o `speechResult` texto retornado.
- Para exemplos HTTP compatíveis com OpenAI, inicie o serviço Web e use `OpenAI` de `"openai"` com a URL descoberta.
- O nível superior `await` é usado em todo o código.

### C#
- Nullable habilitado, using implícitos, .NET 10.
- Use `FoundryLocalManager.CreateAsync()` e `manager.StartWebServiceAsync()` para o ciclo de vida gerenciado pelo SDK.
- Streaming: `CompleteChatStreaming()` com `foreach (var update in completionUpdates)`.
- O principal `csharp/Program.cs` é um roteador CLI que despacha para métodos estáticos `RunAsync()` .

### Chamada de ferramentas
- O suporte à chamada de ferramentas varia conforme o modelo e a variante; consulte os metadados atuais do catálogo.
- Os esquemas de ferramentas seguem o formato JSON de chamada de funções da OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- A conversa segue um padrão de várias interações: usuário → assistente (tool_calls) → ferramenta (resultados) → assistente (resposta final).
- O `tool_call_id` nas mensagens de resultado da ferramenta deve corresponder ao `id` da chamada de ferramenta do modelo.
- Os exemplos usam clientes compatíveis com OpenAI; o C# define ferramentas com `ChatTool.CreateFunctionTool()`.

### Clientes do SDK nativo
- O SDK JavaScript 2.5.0 oferece suporte nativo a `ChatSession` e `AudioSession`. O uso direto legado de `ChatClient` e `AudioClient` está obsoleto; `completeStreamingChat()` retorna um iterável assíncrono.
- O exemplo de chamada de ferramentas em JavaScript mantém o uso de HTTP compatível com OpenAI porque a validação direta de `ChatClient` mensagens rejeita chamadas de ferramentas do assistente com conteúdo nulo.
- As APIs nativas variam conforme a versão do SDK; use exemplos da [referência atual do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) para o pacote instalado.

### Modelos de raciocínio
- Os marcadores de raciocínio são específicos de cada modelo. Consulte a documentação do modelo selecionado antes de analisá-los.

## Guias de laboratório

Os arquivos de laboratório estão em `labs/` no formato Markdown. Eles seguem uma estrutura consistente:
- Imagem de cabeçalho com logotipo
- Título e chamada de objetivo
- Visão geral, objetivos de aprendizagem, pré-requisitos
- Seções de explicação de conceitos com diagramas
- Exercícios numerados com blocos de código e saída esperada
- Tabela de resumo, principais aprendizados, leituras complementares
- Link de navegação para a próxima parte

Ao editar o conteúdo do laboratório:
- Mantenha o estilo de formatação Markdown e a hierarquia de seções existentes.
- Os blocos de código devem especificar a linguagem (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Forneça variantes em bash e PowerShell para comandos de shell quando o sistema operacional for relevante.
- Use os estilos de chamada `> **Note:**`, `> **Tip:**`e `> **Troubleshooting:**` .
- As tabelas usam o formato `| Header | Header |` com barras verticais.

## Comandos de compilação e teste

| Ação | Comando |
|--------|---------|
| **Exemplos Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Exemplos JS** | `cd javascript && npm install && node <script>.mjs` |
| **Exemplos em C# amostras** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (Web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (Web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI do Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Gerar diagramas** | `npx mmdc -i <input>.mmd -o <output>.svg` (requer root `npm install`) |

## Dependências externas

- **CLI do Foundry Local** é usado nos exercícios de CLI (`winget install Microsoft.FoundryLocal` ou `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- O serviço opcional do SDK, **serviço Web do Foundry Local** disponibiliza uma API REST compatível com OpenAI em uma porta dinâmica.
- Nenhum serviço de nuvem, chave de API ou assinatura do Azure é necessário para executar qualquer exemplo.
- A Parte 10 (modelos personalizados) também requer `onnxruntime-genai` e baixa os pesos do modelo do Hugging Face.

## Arquivos que não devem ser commitados

O `.gitignore` deve excluir (e o faz na maioria dos casos):
- `.venv/` — ambientes virtuais Python
- `node_modules/` — dependências npm
- `models/` — saída de modelo ONNX compilada (arquivos binários grandes, gerados pela Parte 10)
- `cache_dir/` — cache de modelos baixados do Hugging Face
- `.olive-cache/` — diretório de trabalho do Microsoft Olive
- `samples/audio/*.wav` — amostras de áudio geradas (regeneradas por meio de `python samples/audio/generate_samples.py`)
- Artefatos padrão de compilação do Python (`__pycache__/`, `*.egg-info/`, `dist/`, etc.)

## Licença

MIT — consulte `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->