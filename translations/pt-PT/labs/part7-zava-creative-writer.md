![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 7: Zava Creative Writer - Aplicação final

> **Objetivo:** Explorar uma aplicação multiagente em que quatro agentes especializados colaboram na redação de artigos para a Zava Retail DIY utilizando um modelo local.

Este é o **laboratório final** do workshop. Reúne tudo o que aprendeu: integração do SDK (Parte 3), recuperação de dados locais (Parte 4), personas dos agentes (Parte 5), e orquestração multiagente (Parte 6) — numa aplicação completa disponível em **Python**, **JavaScript**, e **C#**.

---

## O que vai explorar

| Conceito | Onde aparece no Zava Writer |
|---------|----------------------------|
| Preparação do modelo | A configuração partilhada seleciona, transfere e carrega um modelo local |
| Recuperação ao estilo RAG | O agente de produtos pesquisa um catálogo local |
| Especialização dos agentes | 4 agentes com instruções de sistema distintas |
| Saída em fluxo | O Writer emite tokens em tempo real |
| Transferências estruturadas | Researcher → JSON, Editor → decisão em JSON |
| Ciclos de feedback | O Editor pode pedir até duas revisões |

---

## Arquitetura

O Zava Creative Writer utiliza um **pipeline sequencial com feedback orientado por um avaliador**. As três implementações linguísticas seguem a mesma arquitetura:

![Arquitetura do Zava Creative Writer](../../../translated_images/pt-PT/part7-zava-architecture.6abd0d700b667bf6.webp)

### Os quatro agentes

| Agente | Entrada | Saída | Finalidade |
|-------|-------|--------|---------|
| **Researcher** | Tema + feedback opcional | `{"web": [{url, name, description}, ...]}` | Reúne informação de contexto através do LLM |
| **Pesquisa de produtos** | Texto de contexto dos produtos | Lista de produtos correspondentes | Consultas geradas pelo LLM + pesquisa por palavras-chave no catálogo local |
| **Writer** | Pesquisa + produtos + tarefa + feedback | Texto do artigo em fluxo (dividido em `---`) | Redige em tempo real um artigo com qualidade de revista |
| **Editor** | Artigo + feedback do próprio Writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Avalia a qualidade e inicia uma nova tentativa, se necessário |

### Fluxo do pipeline

1. **Researcher** recebe o tema e produz notas de pesquisa estruturadas (JSON)
2. **Pesquisa de produtos** consulta o catálogo de produtos local utilizando termos de pesquisa gerados pelo LLM
3. **Writer** combina a pesquisa + os produtos + a tarefa num artigo em fluxo, acrescentando o feedback próprio após um `---` separador
4. **Editor** avalia o artigo e devolve um veredito em JSON:
   - `"accept"` → o pipeline termina
   - `"revise"` → o feedback é enviado de volta ao Researcher e ao Writer (no máximo 2 novas tentativas)

> **Importante:** O Researcher gera notas utilizando o modelo; não pesquisa na Web nem verifica fontes. Verifique todos os factos e as citações antes de utilizar um artigo. O veredito do Editor também é gerado pelo modelo e não garante a qualidade.

Se o Editor devolver JSON inválido ou uma decisão não reconhecida, o pipeline comunica um erro em vez de considerar o artigo aceite.

---

## Pré-requisitos

- Concluir [Parte 6: Fluxos de trabalho multiagente](part6-multi-agent-workflows.md)
- Um dispositivo compatível e espaço em disco suficiente para o `phi-3.5-mini` modelo, que os exemplos transferem, se necessário
- Python 3.11–3.14 para o serviço Python; Node.js 22 ou posterior para JavaScript; ou o SDK .NET 10 para C#

---

## Exercícios

### Exercício 1 - Executar o Zava Creative Writer

Escolha a sua linguagem e execute a aplicação:

<details>
<summary><strong>🐍 Python - Serviço Web FastAPI</strong></summary>

A versão Python é executada como um **serviço Web** local com uma API REST. É um exemplo de workshop, não um backend preparado para utilização em produção.

**Configuração (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Configuração (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Executar:**
```bash
uvicorn main:app --reload
```

**Testar a partir de outro terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Testar a partir de outro terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

O ponto de acesso declara `text/event-stream` mas emite JSON delimitado por novas linhas, em vez de Server-Sent Events. O PowerShell pode colocar a resposta em buffer. As revisões do Editor e os registos da avaliação final aparecem cada um numa linha JSON própria.

</details>

<details>
<summary><strong>📦 JavaScript - CLI Node.js</strong></summary>

A versão JavaScript é executada como uma **aplicação CLI**, que apresenta diretamente na consola o progresso dos agentes e o artigo.

**Configuração:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Executar:**
```bash
node main.mjs
```

Irá ver:
1. Estado da transferência e do carregamento do modelo Foundry Local
2. A execução sequencial de cada agente, com mensagens de estado
3. O artigo transmitido em fluxo para a consola em tempo real
4. A decisão de aceitação/ou revisão do Editor

</details>

<details>
<summary><strong>💜 C# - Aplicação de consola .NET</strong></summary>

A versão C# é executada como uma aplicação de consola **.NET** com o mesmo pipeline e saída em fluxo.

**Configuração:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Executar:**
```bash
dotnet run
```

O mesmo padrão de saída da versão JavaScript: mensagens de estado dos agentes, artigo em fluxo e veredito do Editor.

</details>

---

### Exercício 2 - Analisar a estrutura do código

Cada implementação linguística tem os mesmos componentes lógicos. Compare as estruturas:

**Python** (`src/api/`):
| Ficheiro | Finalidade |
|------|---------|
| `foundry_config.py` | Gestor, modelo e cliente Foundry Local partilhados |
| `orchestrator.py` | Coordenação do pipeline com ciclo de feedback |
| `main.py` | Pontos de acesso FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Pesquisa baseada em LLM com saída JSON |
| `agents/product/product.py` | Consultas geradas pelo LLM + pesquisa por palavras-chave |
| `agents/writer/writer.py` | Geração de artigos em fluxo |
| `agents/editor/editor.py` | Decisão de aceitação/ou revisão baseada em JSON |

**JavaScript** (`src/javascript/`):
| Ficheiro | Finalidade |
|------|---------|
| `foundryConfig.mjs` | Configuração Foundry Local partilhada e estado da transferência |
| `main.mjs` | Orquestrador + ponto de entrada da CLI |
| `researcher.mjs` | Agente de pesquisa baseado em LLM |
| `product.mjs` | Geração de consultas pelo LLM + pesquisa por palavras-chave |
| `writer.mjs` | Geração de artigos em fluxo (gerador assíncrono) |
| `editor.mjs` | Aceitação em JSON/ou decisão de revisão |
| `products.mjs` | Dados do catálogo de produtos |

**C#** (`src/csharp/`):
| Ficheiro | Finalidade |
|------|---------|
| `Program.cs` | Pipeline completo: carregamento do modelo, agentes, orquestrador, ciclo de feedback |
| `ZavaCreativeWriter.csproj` | Projeto .NET 10 com pacotes Foundry Local + OpenAI |

> **Nota de conceção:** Python separa cada agente no seu próprio ficheiro/diretório (adequado a equipas maiores). JavaScript utiliza um módulo por agente (adequado a projetos de média dimensão). C# mantém tudo num único ficheiro com funções locais (adequado a exemplos autónomos). Em produção, escolha o padrão que melhor se adapta às convenções da sua equipa.

---

### Exercício 3 - Analisar a configuração partilhada

Todos os agentes do pipeline partilham um único cliente de modelo Foundry Local. Analise a configuração em cada linguagem:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

Este excerto mostra como o alias se transforma num modelo carregado e num cliente HTTP local. Todos os agentes importam `client` e `model_id`; o ficheiro completo também trata de falhas na configuração e fecha o cliente, o serviço, o modelo e o gestor durante o encerramento.

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

Este excerto inicia o serviço e prepara um modelo antes de construir o cliente. Todos os agentes importam `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - início de Program.cs</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

As funções dos agentes utilizam o elemento partilhado `chatClient` no mesmo ficheiro. O exemplo completo também deteta fornecedores de execução, que são componentes de tempo de execução que podem permitir a aceleração por hardware.

</details>

> **Padrão principal:** Selecione um modelo, transfira-o se necessário e carregue-o antes de enviar pedidos. O exemplo Python inicia o serviço Web após o carregamento; os exemplos JavaScript e C# iniciam-no primeiro. Cada um utiliza o URL do serviço atribuído dinamicamente.

---

### Exercício 4 - Compreender o ciclo de feedback

O ciclo de feedback é o que torna este pipeline «inteligente»: o Editor pode devolver o trabalho para revisão. Acompanhe a lógica:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**Questões a considerar:**
- Porque é que o limite de novas tentativas é 2? O que acontece se o aumentar?
- Porque é que o Researcher recebe `researchFeedback` mas o Writer recebe `editorFeedback`?
- O que aconteceria se o Editor dissesse sempre «rever»?

---

### Exercício 5 - Modificar um agente

Experimente alterar o comportamento de um agente e observe o efeito no pipeline:

| Modificação | O que alterar |
|-------------|----------------|
| **Editor mais rigoroso** | Altere as instruções de sistema do Editor para pedir sempre pelo menos uma revisão |
| **Artigos mais longos** | Altere a instrução do Writer de «800-1000 palavras» para «1500-2000 palavras» |
| **Produtos diferentes** | Adicione ou modifique produtos no catálogo de produtos |
| **Novo tema de pesquisa** | Altere o valor predefinido `researchContext` para um tema diferente |
| **Researcher apenas com JSON** | Faça com que o Researcher devolva 10 elementos em vez de 3-5 |

> **Sugestão:** Como as três linguagens implementam a mesma arquitetura, pode fazer a mesma modificação na linguagem com que se sentir mais à vontade.

---

### Exercício 6 - Adicionar um quinto agente

Amplie o pipeline com um novo agente. Algumas ideias:

| Agente | Localização no pipeline | Finalidade |
|-------|-------------------|---------|
| **Verificador de factos** | Após o Writer e antes do Editor | Verificar afirmações com base nos dados de pesquisa |
| **Otimizador SEO** | Após a aceitação do Editor | Adicionar uma meta descrição, palavras-chave e um slug |
| **Ilustrador** | Após a aceitação do Editor | Gerar instruções para imagens do artigo |
| **Tradutor** | Após a aceitação do Editor | Traduzir o artigo para outro idioma |

**Passos:**
1. Escreva as instruções de sistema do agente
2. Crie a função do agente (seguindo o padrão existente na sua linguagem)
3. Insira-o no orquestrador no ponto adequado
4. Atualize o registo/da saída para mostrar o contributo do novo agente

---

## Como o Foundry Local e os agentes trabalham em conjunto

Esta aplicação utiliza chamadas de chat comuns e instruções específicas para criar agentes especializados. A orquestração é implementada na aplicação, não é fornecida por uma framework de agentes:

| Camada | Componente | Função |
|-------|-----------|------|
| **Tempo de execução** | Foundry Local | Transfere, gere e disponibiliza o modelo localmente |
| **Cliente** | SDK OpenAI | Envia conclusões de chat para o ponto de acesso local |
| **Agente** | Instruções de sistema + chamada de chat | comportamento especializado através de instruções específicas |
| **Orquestrador** | Coordenador do pipeline | Gere o fluxo de dados, a sequenciação e os ciclos de feedback |

A principal conclusão: as mesmas ideias gerais de orquestração podem ser utilizadas com um ponto de acesso local. As capacidades do modelo, a qualidade da saída e as APIs suportadas podem ser diferentes das de um serviço na nuvem. Para uma abordagem distinta baseada numa framework, consulte [Foundry Local com o Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Principais conclusões

| Conceito | O que aprendeu |
|---------|-----------------|
| Arquitetura da aplicação | Como estruturar um exemplo multiagente com configuração partilhada e agentes separados |
| Preparação do modelo | Como selecionar, armazenar em cache, carregar e estabelecer ligação a um modelo |
| Especialização dos agentes | Cada um dos 4 agentes tem instruções específicas e um formato de saída próprio |
| Geração em fluxo | O Writer emite tokens em tempo real, permitindo interfaces de utilizador reativas |
| Ciclos de feedback | As novas tentativas solicitadas pelo Editor podem pedir revisões, mas a saída continua a precisar de ser revista |
| Padrões entre linguagens | A mesma arquitetura funciona em Python, JavaScript e C# |
| API local | O Foundry Local fornece um ponto de acesso compatível com OpenAI para inferência local |

---

## Próximo passo

Continue para [Parte 8: Desenvolvimento orientado pela avaliação](part8-evaluation-led-development.md) para criar uma estrutura de avaliação sistemática para os seus agentes, utilizando conjuntos de dados de referência, verificações baseadas em regras e pontuação por avaliação de LLM.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->