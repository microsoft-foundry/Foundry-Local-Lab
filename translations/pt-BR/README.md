<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Workshop do Foundry Local - Crie aplicativos de IA no dispositivo

Um workshop prático para executar modelos de linguagem em sua própria máquina e criar aplicativos inteligentes com o [Foundry Local](https://foundrylocal.ai) e o [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **O que é o Foundry Local?** O Foundry Local é um runtime leve que permite baixar, gerenciar e servir modelos de linguagem inteiramente no seu hardware. Ele disponibiliza uma **API compatível com OpenAI** para que qualquer ferramenta ou SDK que se comunique com a OpenAI possa se conectar — sem precisar de uma conta na nuvem.

### 🌐 Suporte a vários idiomas

#### Compatível com a ação do GitHub (Automatizado e sempre atualizado)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengali](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmanês (Mianmar)](../my/README.md) | [Chinês (Simplificado)](../zh-CN/README.md) | [Chinês (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chinês (Tradicional, Macau)](../zh-MO/README.md) | [Chinês (Tradicional, Taiwan)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Tcheco](../cs/README.md) | [Dinamarquês](../da/README.md) | [Holandês](../nl/README.md) | [Estoniano](../et/README.md) | [Finlandês](../fi/README.md) | [Francês](../fr/README.md) | [Alemão](../de/README.md) | [Grego](../el/README.md) | [Hebraico](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonésio](../id/README.md) | [Italiano](../it/README.md) | [Japonês](../ja/README.md) | [Canarês](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malaio](../ms/README.md) | [Malaiala](../ml/README.md) | [Marata](../mr/README.md) | [Nepalês](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norueguês](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polonês](../pl/README.md) | [Português (Brasil)](./README.md) | [Português (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romeno](../ro/README.md) | [Russo](../ru/README.md) | [Sérvio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Espanhol](../es/README.md) | [Suaíli](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tâmil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandês](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Prefere clonar localmente?**
>
> Este repositório inclui traduções para mais de 50 idiomas, o que aumenta significativamente o tamanho do download. Para clonar sem as traduções, use o checkout esparso:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Assim, você terá tudo o que precisa para concluir o curso com um download muito mais rápido.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Objetivos de aprendizagem

Ao final deste workshop, você será capaz de:

| # | Objetivo |
|---|-----------|
| 1 | Instalar o Foundry Local e gerenciar modelos com a CLI |
| 2 | Dominar a API do SDK do Foundry Local para o gerenciamento programático de modelos |
| 3 | Conectar-se ao servidor de inferência local usando os SDKs Python, JavaScript e C# SDKs |
| 4 | Criar um pipeline de geração aumentada por recuperação (RAG) que fundamenta as respostas em seus próprios dados |
| 5 | Criar agentes de IA com instruções e personas persistentes |
| 6 | Orquestrar fluxos de trabalho multiagente com ciclos de feedback |
| 7 | Explorar um aplicativo final de nível de produção: o Zava Creative Writer |
| 8 | Criar frameworks de avaliação com conjuntos de dados de referência e pontuação de LLM como avaliador |
| 9 | Transcrever áudio com o Whisper — conversão de fala em texto no dispositivo usando o SDK do Foundry Local |
| 10 | Compilar e executar modelos personalizados ou do Hugging Face com o ONNX Runtime GenAI e o Foundry Local |
| 11 | Permitir que modelos locais chamem funções externas usando o padrão de chamada de ferramentas |
| 12 | Criar uma interface baseada em navegador para o Zava Creative Writer com streaming em tempo real |

---

## Pré-requisitos

| Requisito | Detalhes |
|-------------|---------|
| **Hardware** | Os requisitos variam conforme o modelo e o provedor de execução; reserve memória e espaço em disco suficientes para a variante selecionada. |
| **Sistema operacional** | Windows, macOS em Apple silicon ou Linux compatível. Consulte [as plataformas compatíveis](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **CLI do Foundry Local** | Instale via `winget install Microsoft.FoundryLocal` (Windows) ou `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Consulte a [referência da CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) e as [versões](https://github.com/microsoft/Foundry-Local/releases) para obter detalhes da instalação. |
| **Runtime de linguagem** | **Python 3.11–3.14**, **.NET 10 SDK**, ou **Node.js 22+**, dependendo da trilha escolhida |
| **Git** | Para clonar este repositório |

---

## Introdução

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Linguagem | Início rápido |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Partes do workshop

### Parte 1: Introdução ao Foundry Local

**Guia do laboratório:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- O que é o Foundry Local e como ele funciona
- Instalação da CLI no Windows e no macOS
- Exploração dos modelos — listagem, download e execução
- Entendendo aliases de modelos e portas dinâmicas

---

### Parte 2: Aprofundamento no SDK do Foundry Local

**Guia do laboratório:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Por que usar o SDK em vez da CLI no desenvolvimento de aplicativos
- Padrões atuais do SDK para Python, JavaScript e C#
- Gerenciamento de serviços, navegação pelo catálogo e ciclo de vida dos modelos (download, carregamento e descarregamento)
- Padrões de início rápido: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metadados de modelos, aliases e seleção de variantes conforme o hardware

---

### Parte 3: SDKs e APIs

**Guia do laboratório:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Conexão ao Foundry Local com Python, JavaScript e C#
- Uso do SDK do Foundry Local para gerenciar o serviço programaticamente
- Streaming de conclusões de chat pela API compatível com OpenAI
- Referência dos métodos do SDK para cada linguagem

**Exemplos de código:**

| Linguagem | Arquivo | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Chat básico com streaming |
| C# | `csharp/BasicChat.cs` | Chat com streaming usando .NET |
| JavaScript | `javascript/foundry-local.mjs` | Chat com streaming usando Node.js |

---

### Parte 4: Geração aumentada por recuperação (RAG)

**Guia do laboratório:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- O que é RAG e por que é importante
- Criação de uma base de conhecimento em memória
- Recuperação por correspondência de palavras-chave com pontuação
- Composição de prompts de sistema fundamentados
- Execução de um pipeline RAG completo no dispositivo

**Exemplos de código:**

| Linguagem | Arquivo |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Parte 5: Criação de agentes de IA

**Guia do laboratório:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- O que é um agente de IA (em comparação com uma chamada direta a um LLM)
- O padrão `ChatAgent` e o Microsoft Agent Framework
- Instruções de sistema, personas e conversas com várias interações
- Saída estruturada (JSON) de agentes

**Exemplos de código:**

| Linguagem | Arquivo | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agente único com o Agent Framework |
| C# | `csharp/SingleAgent.cs` | Agente único (padrão ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Agente único (padrão ChatAgent) |

---

### Parte 6: Fluxos de trabalho multiagente

**Guia do laboratório:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Pipelines multiagente: Pesquisador → Redator → Editor
- Orquestração sequencial e ciclos de feedback
- Configuração compartilhada e transferências estruturadas
- Criação do seu próprio fluxo de trabalho multiagente

**Exemplos de código:**

| Linguagem | Arquivo | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline com três agentes |
| C# | `csharp/MultiAgent.cs` | Pipeline com três agentes |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline com três agentes |

---

### Parte 7: Zava Creative Writer — Aplicativo final

**Guia do laboratório:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Um aplicativo multiagente no estilo de produção com 4 agentes especializados
- Pipeline sequencial com ciclos de feedback orientados por avaliador
- Saída em streaming, pesquisa no catálogo de produtos e transferências estruturadas em JSON
- Implementação completa em Python (FastAPI), JavaScript (CLI do Node.js), e C# (console .NET)

**Exemplos de código:**

| Linguagem | Diretório | Descrição |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Serviço Web FastAPI com orquestrador |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Aplicativo CLI do Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Aplicativo de console .NET 10 |

---

### Parte 8: Desenvolvimento orientado por avaliação

**Guia do laboratório:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Crie um framework sistemático de avaliação para agentes de IA usando conjuntos de dados de referência
- Verificações baseadas em regras (comprimento, cobertura de palavras-chave e termos proibidos) + pontuação de LLM como avaliador
- Comparação lado a lado de variantes de prompt com tabelas de pontuação agregadas
- Amplia o padrão do agente Editor do Zava da Parte 7, transformando-o em um conjunto de testes offline
- Trilhas de Python, JavaScript e C# de desenvolvimento

**Exemplos de código:**

| Linguagem | Arquivo | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Framework de avaliação |
| C# | `csharp/AgentEvaluation.cs` | Framework de avaliação |
| JavaScript | `javascript/foundry-local-eval.mjs` | Framework de avaliação |

---

### Parte 9: Transcrição de voz com o Whisper

**Guia do laboratório:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Transcrição de fala em texto usando o OpenAI Whisper executado localmente
- Processamento de áudio com foco em privacidade — o áudio nunca sai do seu dispositivo
- Trilhas de Python, JavaScript e C# de desenvolvimento; o exemplo em JavaScript usa um `AudioSession`
- Inclui arquivos de áudio de exemplo com o tema Zava para praticar

**Exemplos de código:**

| Linguagem | Arquivo | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Transcrição de voz com o Whisper |
| C# | `csharp/WhisperTranscription.cs` | Transcrição de voz com Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Transcrição de voz com Whisper |

> **Observação:** Os exemplos usam o SDK do Foundry Local para baixar e carregar um modelo Whisper e, em seguida, transcrever usando sessões ou clientes de áudio nativos. Consulte o catálogo para ver os aliases do Whisper disponíveis. Os downloads de modelos exigem acesso à internet; a inferência é executada localmente.

---

### Parte 10: Usando modelos personalizados ou do Hugging Face

**Guia de laboratório:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Compilando modelos do Hugging Face para o formato ONNX otimizado usando o gerador de modelos do ONNX Runtime GenAI
- Compilação específica para hardware (CPU, GPU NVIDIA, DirectML, WebGPU) e quantização (int4, fp16, bf16)
- Criando arquivos de configuração de modelos de chat para o Foundry Local
- Adicionando modelos compilados ao cache do Foundry Local
- Executando modelos personalizados pela CLI, pela API REST e pelo SDK do OpenAI
- Exemplo de referência: compilando o Qwen/Qwen3-0.6B de ponta a ponta

---

### Parte 11: Chamada de ferramentas com modelos locais

**Guia de laboratório:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Permitir que modelos locais chamem funções externas (ferramentas/chamada de funções)
- Definir esquemas de ferramentas usando o formato de chamada de funções do OpenAI
- Lidar com o fluxo de conversa de várias interações com chamadas de ferramentas
- Executar chamadas de ferramentas localmente e retornar os resultados ao modelo
- Verificar os recursos do modelo antes de usar chamadas de ferramentas
- Usar clientes compatíveis com OpenAI para chamadas de ferramentas

**Exemplos de código:**

| Linguagem | Arquivo | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Chamada de ferramentas com ferramentas de clima/e de população |
| C# | `csharp/ToolCalling.cs` | Chamada de ferramentas com .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Chamada de ferramentas com o cliente do OpenAI |

---

### Parte 12: Criando uma interface web para o Zava Creative Writer

**Guia de laboratório:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Adicionar uma interface de front-end baseada em navegador ao Zava Creative Writer
- Disponibilizar a interface compartilhada usando Python (FastAPI), JavaScript (HTTP do Node.js), e C# (ASP.NET Core)
- Consumir NDJSON em streaming no navegador com a API Fetch e ReadableStream
- Emblemas de status do agente ao vivo e transmissão de texto do artigo em tempo real

**Código (interface compartilhada):**

| Arquivo | Descrição |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Layout da página |
| `zava-creative-writer-local/ui/style.css` | Estilização |
| `zava-creative-writer-local/ui/app.js` | Leitor de fluxo e lógica de atualização do DOM |

**Adições ao back-end:**

| Linguagem | Arquivo | Descrição |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Atualizado para disponibilizar a interface estática |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Novo servidor HTTP que envolve o orquestrador |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Novo projeto de API mínima do ASP.NET Core |

---

### Parte 13: Workshop concluído

**Guia de laboratório:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Resumo de tudo o que você criou ao longo das 12 partes
- Mais ideias para ampliar seus aplicativos
- Links para recursos e documentação

---

## Estrutura do projeto

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## Recursos

| Recurso | Link |
|----------|------|
| Site do Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Catálogo de modelos | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| GitHub do Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Guia de introdução | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Referência do SDK do Foundry Local | [Microsoft Learn - Referência do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licença

Este projeto está licenciado sob a [Licença MIT](../../LICENSE).

---

**Bom desenvolvimento! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->