<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Workshop do Foundry Local - Crie aplicações de IA no seu dispositivo

Um workshop prático para executar modelos de linguagem no seu próprio computador e criar aplicações inteligentes com o [Foundry Local](https://foundrylocal.ai) e o [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **O que é o Foundry Local?** O Foundry Local é um runtime leve que lhe permite transferir, gerir e disponibilizar modelos de linguagem totalmente no seu hardware. Expõe uma **API compatível com OpenAI** para que qualquer ferramenta ou SDK compatível com OpenAI se possa ligar — sem necessidade de uma conta na nuvem.

### 🌐 Suporte multilingue

#### Com suporte através de uma GitHub Action (Automatizado e sempre atualizado)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengali](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmanês (Myanmar)](../my/README.md) | [Chinês (Simplificado)](../zh-CN/README.md) | [Chinês (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chinês (Tradicional, Macau)](../zh-MO/README.md) | [Chinês (Tradicional, Taiwan)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Checo](../cs/README.md) | [Dinamarquês](../da/README.md) | [Neerlandês](../nl/README.md) | [Estónio](../et/README.md) | [Finlandês](../fi/README.md) | [Francês](../fr/README.md) | [Alemão](../de/README.md) | [Grego](../el/README.md) | [Hebraico](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonésio](../id/README.md) | [Italiano](../it/README.md) | [Japonês](../ja/README.md) | [Canarês](../kn/README.md) | [Khmer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malaio](../ms/README.md) | [Malaiala](../ml/README.md) | [Marata](../mr/README.md) | [Nepalês](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Norueguês](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polaco](../pl/README.md) | [Português (Brasil)](../pt-BR/README.md) | [Português (Portugal)](./README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romeno](../ro/README.md) | [Russo](../ru/README.md) | [Sérvio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Espanhol](../es/README.md) | [Suaíli](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tâmil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandês](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **Prefere clonar localmente?**
>
> Este repositório inclui traduções em mais de 50 idiomas, o que aumenta significativamente o tamanho da transferência. Para clonar sem as traduções, utilize o sparse checkout:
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
> Isto dá-lhe tudo o que precisa para concluir o curso, com uma transferência muito mais rápida.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Objetivos de aprendizagem

No final deste workshop, será capaz de:

| # | Objetivo |
|---|-----------|
| 1 | Instalar o Foundry Local e gerir modelos através da CLI |
| 2 | Dominar a API do SDK do Foundry Local para gerir modelos de forma programática |
| 3 | Ligar-se ao servidor de inferência local utilizando os SDKs de Python, JavaScript e C# SDKs |
| 4 | Criar um pipeline de geração aumentada por recuperação (RAG) que fundamenta as respostas nos seus próprios dados |
| 5 | Criar agentes de IA com instruções e personas persistentes |
| 6 | Orquestrar fluxos de trabalho multiagente com ciclos de feedback |
| 7 | Explorar uma aplicação final de nível de produção — o Zava Creative Writer |
| 8 | Criar estruturas de avaliação com conjuntos de dados de referência e classificação LLM-as-judge |
| 9 | Transcrever áudio com o Whisper — conversão de voz em texto no dispositivo através do SDK do Foundry Local |
| 10 | Compilar e executar modelos personalizados ou do Hugging Face com o ONNX Runtime GenAI e o Foundry Local |
| 11 | Permitir que modelos locais chamem funções externas através do padrão de chamada de ferramentas |
| 12 | Criar uma interface de utilizador baseada no browser para o Zava Creative Writer, com transmissão em tempo real |

---

## Pré-requisitos

| Requisito | Detalhes |
|-------------|---------|
| **Hardware** | Os requisitos variam consoante o modelo e o fornecedor de execução; garanta memória e espaço em disco suficientes para a variante selecionada. |
| **SO** | Windows, macOS em Apple Silicon ou Linux suportado. Consulte as [plataformas suportadas](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **CLI do Foundry Local** | Instale através de `winget install Microsoft.FoundryLocal` (Windows) ou `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Consulte a [referência da CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) e as [versões](https://github.com/microsoft/Foundry-Local/releases) para obter informações sobre a instalação. |
| **Runtime da linguagem** | **Python 3.11–3.14**, **.NET 10 SDK**, ou **Node.js 22+**, consoante o percurso escolhido |
| **Git** | Para clonar este repositório |

---

## Como começar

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

- O que é o Foundry Local e como funciona
- Instalar a CLI no Windows e no macOS
- Explorar modelos — listar, transferir e executar
- Compreender aliases de modelos e portas dinâmicas

---

### Parte 2: Exploração aprofundada do SDK do Foundry Local

**Guia do laboratório:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Porquê utilizar o SDK em vez da CLI para o desenvolvimento de aplicações
- Padrões atuais do SDK para Python, JavaScript e C#
- Gestão do serviço, exploração do catálogo e ciclo de vida dos modelos (transferir, carregar e descarregar)
- Padrões de início rápido: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metadados dos modelos, aliases e seleção de variantes dependente do hardware

---

### Parte 3: SDKs e APIs

**Guia do laboratório:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Ligar-se ao Foundry Local a partir de Python, JavaScript e C#
- Utilizar o SDK do Foundry Local para gerir o serviço de forma programática
- Transmitir conclusões de chat através da API compatível com OpenAI
- Referência dos métodos do SDK para cada linguagem

**Exemplos de código:**

| Linguagem | Ficheiro | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Chat básico em streaming |
| C# | `csharp/BasicChat.cs` | Chat em streaming com .NET |
| JavaScript | `javascript/foundry-local.mjs` | Chat em streaming com Node.js |

---

### Parte 4: Geração aumentada por recuperação (RAG)

**Guia do laboratório:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- O que é RAG e porque é importante
- Criar uma base de conhecimento em memória
- Recuperação por sobreposição de palavras-chave com classificação
- Compor prompts de sistema fundamentados
- Executar um pipeline RAG completo no dispositivo

**Exemplos de código:**

| Linguagem | Ficheiro |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Parte 5: Criar agentes de IA

**Guia do laboratório:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- O que é um agente de IA (em comparação com uma chamada direta a um LLM)
- O padrão `ChatAgent` e o Microsoft Agent Framework
- Instruções de sistema, personas e conversas com vários turnos
- Saída estruturada (JSON) de agentes

**Exemplos de código:**

| Linguagem | Ficheiro | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agente único com o Agent Framework |
| C# | `csharp/SingleAgent.cs` | Agente único (padrão ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Agente único (padrão ChatAgent) |

---

### Parte 6: Fluxos de trabalho multiagente

**Guia do laboratório:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Pipelines multiagente: Investigador → Escritor → Editor
- Orquestração sequencial e ciclos de feedback
- Configuração partilhada e transferências estruturadas
- Conceber o seu próprio fluxo de trabalho multiagente

**Exemplos de código:**

| Linguagem | Ficheiro | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline com três agentes |
| C# | `csharp/MultiAgent.cs` | Pipeline com três agentes |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline com três agentes |

---

### Parte 7: Zava Creative Writer — aplicação final

**Guia do laboratório:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Uma aplicação multiagente de nível de produção com 4 agentes especializados
- Pipeline sequencial com ciclos de feedback orientados por um avaliador
- Saída em streaming, pesquisa no catálogo de produtos e transferências estruturadas em JSON
- Implementação completa em Python (FastAPI), JavaScript (CLI do Node.js), e C# (consola .NET)

**Exemplos de código:**

| Linguagem | Diretório | Descrição |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Serviço Web FastAPI com orquestrador |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Aplicação CLI do Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Aplicação de consola .NET 10 |

---

### Parte 8: Desenvolvimento orientado pela avaliação

**Guia do laboratório:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Criar uma estrutura sistemática de avaliação para agentes de IA, utilizando conjuntos de dados de referência
- Verificações baseadas em regras (comprimento, cobertura de palavras-chave, termos proibidos) + classificação LLM-as-judge
- Comparação lado a lado de variantes de prompts com quadros de pontuação agregados
- Amplia o padrão do agente Zava Editor da Parte 7, transformando-o num conjunto de testes offline
- Python, JavaScript e C# percursos

**Exemplos de código:**

| Linguagem | Ficheiro | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Estrutura de avaliação |
| C# | `csharp/AgentEvaluation.cs` | Estrutura de avaliação |
| JavaScript | `javascript/foundry-local-eval.mjs` | Estrutura de avaliação |

---

### Parte 9: Transcrição de voz com o Whisper

**Guia do laboratório:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Transcrição de voz para texto com o OpenAI Whisper executado localmente
- Processamento de áudio com prioridade à privacidade — o áudio nunca sai do seu dispositivo
- Python, JavaScript e C# percursos; o exemplo de JavaScript utiliza um `AudioSession`
- Inclui ficheiros de áudio de exemplo com o tema Zava para praticar

**Exemplos de código:**

| Linguagem | Ficheiro | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Transcrição de voz com Whisper |
| C# | `csharp/WhisperTranscription.cs` | Transcrição de voz com Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Transcrição de voz com Whisper |

> **Nota:** Os exemplos utilizam o SDK do Foundry Local para transferir e carregar um modelo Whisper e, em seguida, transcrever usando sessões de áudio nativas ou clientes. Consulte o catálogo para ver os aliases Whisper disponíveis. A transferência dos modelos requer acesso à Internet; a inferência é executada localmente.

---

### Parte 10: Utilizar modelos personalizados ou do Hugging Face

**Guia do laboratório:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Compilar modelos do Hugging Face para o formato ONNX otimizado com o gerador de modelos ONNX Runtime GenAI
- Compilação específica do hardware (CPU, GPU NVIDIA, DirectML, WebGPU) e quantização (int4, fp16, bf16)
- Criar ficheiros de configuração de modelos de chat para o Foundry Local
- Adicionar modelos compilados à cache do Foundry Local
- Executar modelos personalizados através da CLI, da API REST e do SDK do OpenAI
- Exemplo de referência: compilar o Qwen/Qwen3-0.6B de ponta a ponta

---

### Parte 11: Chamadas de ferramentas com modelos locais

**Guia do laboratório:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Permitir que os modelos locais chamem funções externas (ferramenta/chamada de função)
- Definir esquemas de ferramentas com o formato de chamadas de função do OpenAI
- Gerir o fluxo de conversação de chamadas de ferramentas com vários turnos
- Executar chamadas de ferramentas localmente e devolver os resultados ao modelo
- Verificar as capacidades do modelo antes de utilizar chamadas de ferramentas
- Utilizar clientes compatíveis com o OpenAI para chamadas de ferramentas

**Exemplos de código:**

| Linguagem | Ficheiro | Descrição |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Chamadas de ferramentas com meteorologia/ferramentas de população |
| C# | `csharp/ToolCalling.cs` | Chamadas de ferramentas com .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Chamadas de ferramentas com o cliente OpenAI |

---

### Parte 12: Criar uma interface Web para o Zava Creative Writer

**Guia do laboratório:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Adicionar uma interface de utilizador baseada no browser ao Zava Creative Writer
- Servir a interface de utilizador partilhada com Python (FastAPI), JavaScript (HTTP do Node.js), e C# (ASP.NET Core)
- Consumir NDJSON em fluxo no browser com a Fetch API e ReadableStream
- Distintivos de estado do agente em tempo real e transmissão em fluxo do texto do artigo

**Código (interface de utilizador partilhada):**

| Ficheiro | Descrição |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Esquema da página |
| `zava-creative-writer-local/ui/style.css` | Estilos |
| `zava-creative-writer-local/ui/app.js` | Lógica de leitura do fluxo e atualização do DOM |

**Adições ao back-end:**

| Linguagem | Ficheiro | Descrição |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Atualizado para servir a interface de utilizador estática |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Novo servidor HTTP que envolve o orquestrador |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Novo projeto de API mínima ASP.NET Core |

---

### Parte 13: Conclusão do workshop

**Guia do laboratório:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Resumo de tudo o que criou ao longo das 12 partes
- Mais ideias para expandir as suas aplicações
- Ligações para recursos e documentação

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

| Recurso | Ligação |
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

Este projeto está licenciado ao abrigo da [licença MIT](../../LICENSE).

---

**Bom desenvolvimento! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->