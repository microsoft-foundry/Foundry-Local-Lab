![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 7: Zava Creative Writer - Aplicativo final

> **Objetivo:** Explore um aplicativo multiagente no qual quatro agentes especializados colaboram para redigir artigos para a Zava Retail DIY usando um modelo local.

Este é o **laboratório final** do workshop. Ele reúne tudo o que você aprendeu: integração com o SDK (Parte 3), recuperação de dados locais (Parte 4), personas de agentes (Parte 5)e orquestração multiagente (Parte 6) em um aplicativo completo disponível em **Python**, **JavaScript**, e **C#**.

---

## O que você vai explorar

| Conceito | Onde aparece no Zava Writer |
|---------|----------------------------|
| Preparação do modelo | A configuração compartilhada seleciona, baixa e carrega um modelo local |
| Recuperação no estilo RAG | O agente de produtos pesquisa um catálogo local |
| Especialização dos agentes | 4 agentes com prompts de sistema distintos |
| Saída em streaming | O Writer gera tokens em tempo real |
| Transferências estruturadas | Pesquisador → JSON, Editor → decisão em JSON |
| Ciclos de feedback | O Editor pode solicitar até duas revisões |

---

## Arquitetura

O Zava Creative Writer usa um **pipeline sequencial com feedback orientado por avaliador**. As implementações nas três linguagens seguem a mesma arquitetura:

![Arquitetura do Zava Creative Writer](../../../translated_images/pt-BR/part7-zava-architecture.6abd0d700b667bf6.webp)

### Os quatro agentes

| Agente | Entrada | Saída | Finalidade |
|-------|-------|--------|---------|
| **Pesquisador** | Tópico + feedback opcional | `{"web": [{url, name, description}, ...]}` | Reúne informações de contexto por meio de um LLM |
| **Pesquisa de produtos** | String de contexto do produto | Lista de produtos correspondentes | Consultas geradas por LLM + pesquisa por palavras-chave no catálogo local |
| **Writer** | Pesquisa + produtos + tarefa + feedback | Texto do artigo em streaming (dividido em `---`) | Redige um artigo com qualidade de revista em tempo real |
| **Editor** | Artigo + autoavaliação do Writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Avalia a qualidade e inicia uma nova tentativa se necessário |

### Fluxo do pipeline

1. **O Pesquisador** recebe o tópico e produz notas de pesquisa estruturadas (JSON)
2. **A Pesquisa de produtos** consulta o catálogo local de produtos usando termos de pesquisa gerados por LLM
3. **O Writer** combina pesquisa + produtos + tarefa em um artigo em streaming, acrescentando sua autoavaliação após um `---` separador
4. **O Editor** avalia o artigo e retorna um parecer em JSON:
   - `"accept"` → o pipeline é concluído
   - `"revise"` → o feedback é enviado de volta ao Pesquisador e ao Writer (no máximo 2 novas tentativas)

> **Importante:** O Pesquisador gera notas usando o modelo; ele não pesquisa na web nem verifica fontes. Confira todos os fatos e citações antes de usar um artigo. O parecer do Editor também é gerado pelo modelo e não garante qualidade.

Se o Editor retornar um JSON inválido ou uma decisão não reconhecida, o pipeline informará um erro em vez de considerar o artigo aprovado.

---

## Pré-requisitos

- Conclua a [Parte 6: Fluxos de trabalho multiagente](part6-multi-agent-workflows.md)
- Um dispositivo compatível e espaço em disco suficiente para o `phi-3.5-mini` modelo, que os exemplos baixam se necessário
- Python 3.11–3.14 para o serviço Python; Node.js 22 ou posterior para JavaScript; ou o SDK do .NET 10 para C##

---

## Exercícios

### Exercício 1 - Execute o Zava Creative Writer

Escolha sua linguagem e execute o aplicativo:

<details>
<summary><strong>🐍 Python - Serviço Web FastAPI</strong></summary>

A versão em Python é executada como um **serviço Web** local com uma API REST. É um exemplo de workshop, não um back-end reforçado para produção.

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

**Teste em outro terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Teste em outro terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

O endpoint declara `text/event-stream` mas emite JSON delimitado por novas linhas em vez de Server-Sent Events. O PowerShell pode armazenar a resposta em buffer. As revisões do Editor e os registros da avaliação final aparecem cada um em sua própria linha JSON.

</details>

<details>
<summary><strong>📦 JavaScript - CLI do Node.js</strong></summary>

A versão em JavaScript é executada como um **aplicativo de CLI**, que imprime diretamente no console o progresso dos agentes e o artigo.

**Configuração:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Executar:**
```bash
node main.mjs
```

Você verá:
1. O status do download e do carregamento do modelo do Foundry Local
2. Cada agente executando em sequência, com mensagens de status
3. O artigo sendo transmitido para o console em tempo real
4. A decisão de aprovação ou/revisão do Editor

</details>

<details>
<summary><strong>💜 C# - Aplicativo de console .NET</strong></summary>

A versão em C# é executada como um aplicativo de console **.NET** com o mesmo pipeline e saída em streaming.

**Configuração:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Executar:**
```bash
dotnet run
```

O mesmo padrão de saída da versão em JavaScript: mensagens de status dos agentes, artigo em streaming e parecer do Editor.

</details>

---

### Exercício 2 - Estude a estrutura do código

A implementação de cada linguagem tem os mesmos componentes lógicos. Compare as estruturas:

**Python** (`src/api/`):
| Arquivo | Finalidade |
|------|---------|
| `foundry_config.py` | Gerenciador compartilhado do Foundry Local, modelo e cliente |
| `orchestrator.py` | Coordenação do pipeline com ciclo de feedback |
| `main.py` | Endpoints do FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Pesquisa baseada em LLM com saída em JSON |
| `agents/product/product.py` | Consultas geradas por LLM + pesquisa por palavras-chave |
| `agents/writer/writer.py` | Geração de artigo em streaming |
| `agents/editor/editor.py` | Decisão de aprovação ou/revisão baseada em JSON |

**JavaScript** (`src/javascript/`):
| Arquivo | Finalidade |
|------|---------|
| `foundryConfig.mjs` | Configuração compartilhada do Foundry Local e status do download |
| `main.mjs` | Orquestrador + ponto de entrada da CLI |
| `researcher.mjs` | Agente de pesquisa baseado em LLM |
| `product.mjs` | Geração de consultas por LLM + pesquisa por palavras-chave |
| `writer.mjs` | Geração de artigo em streaming (gerador assíncrono) |
| `editor.mjs` | Aprovação em JSON/decisão de revisão |
| `products.mjs` | Dados do catálogo de produtos |

**C#** (`src/csharp/`):
| Arquivo | Finalidade |
|------|---------|
| `Program.cs` | Pipeline completo: carregamento do modelo, agentes, orquestrador e ciclo de feedback |
| `ZavaCreativeWriter.csproj` | Projeto do .NET 10 com pacotes do Foundry Local + OpenAI |

> **Observação de design:** Python separa cada agente em seu próprio arquivo/diretório (bom para equipes maiores). JavaScript usa um módulo por agente (bom para projetos de médio porte). C# mantém tudo em um único arquivo com funções locais (bom para exemplos autocontidos). Em produção, escolha o padrão que se encaixa nas convenções da sua equipe.

---

### Exercício 3 - Analise a configuração compartilhada

Todos os agentes do pipeline compartilham um único cliente de modelo do Foundry Local. Veja como isso é configurado em cada linguagem:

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

Este trecho mostra como o alias se transforma em um modelo carregado e em um cliente HTTP local. Todos os agentes importam `client` e `model_id`; o arquivo completo também trata falhas de configuração e fecha o cliente, o serviço, o modelo e o gerenciador durante o encerramento.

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

Este trecho inicia o serviço e prepara um modelo antes de construir o cliente. Todos os agentes importam `{ client, modelId } from "./foundryConfig.mjs"`.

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

As funções dos agentes usam o `chatClient` compartilhado no mesmo arquivo. O exemplo completo também descobre provedores de execução, que são componentes de tempo de execução capazes de habilitar a aceleração de hardware.

</details>

> **Padrão principal:** Selecione um modelo, baixe-o se necessário e carregue-o antes de enviar solicitações. O exemplo em Python inicia o serviço Web após o carregamento; os exemplos em JavaScript e C# iniciam seus serviços primeiro. Cada um usa a URL do serviço atribuída dinamicamente.

---

### Exercício 4 - Entenda o ciclo de feedback

O ciclo de feedback é o que torna esse pipeline "inteligente": o Editor pode devolver o trabalho para revisão. Acompanhe a lógica:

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

**Perguntas para considerar:**
- Por que o limite de novas tentativas é 2? O que acontece se você aumentá-lo?
- Por que o Pesquisador recebe `researchFeedback` mas o Writer recebe `editorFeedback`?
- O que aconteceria se o Editor sempre dissesse "revisar"?

---

### Exercício 5 - Modifique um agente

Experimente alterar o comportamento de um agente e observe como isso afeta o pipeline:

| Modificação | O que alterar |
|-------------|----------------|
| **Editor mais rigoroso** | Altere o prompt de sistema do Editor para que ele sempre solicite pelo menos uma revisão |
| **Artigos mais longos** | Altere o prompt do Writer de "800-1000 palavras" para "1500-2000 palavras" |
| **Produtos diferentes** | Adicione ou modifique produtos no catálogo de produtos |
| **Novo tópico de pesquisa** | Altere o valor padrão de `researchContext` para outro assunto |
| **Pesquisador somente com JSON** | Faça o Pesquisador retornar 10 itens em vez de 3 a 5 |

> **Dica:** Como as três linguagens implementam a mesma arquitetura, você pode fazer a mesma modificação na linguagem com a qual se sentir mais à vontade.

---

### Exercício 6 - Adicione um quinto agente

Amplie o pipeline com um novo agente. Algumas ideias:

| Agente | Posição no pipeline | Finalidade |
|-------|-------------------|---------|
| **Verificador de fatos** | Após o Writer e antes do Editor | Verificar afirmações com base nos dados da pesquisa |
| **Otimizador de SEO** | Após a aprovação do Editor | Adicionar meta descrição, palavras-chave e slug |
| **Ilustrador** | Após a aprovação do Editor | Gerar prompts de imagem para o artigo |
| **Tradutor** | Após a aprovação do Editor | Traduzir o artigo para outro idioma |

**Etapas:**
1. Escreva o prompt de sistema do agente
2. Crie a função do agente (seguindo o padrão existente na sua linguagem)
3. Insira-o no orquestrador no ponto adequado
4. Atualize o registro/da saída para mostrar a contribuição do novo agente

---

## Como o Foundry Local e os agentes trabalham juntos

Este aplicativo usa chamadas de chat comuns e prompts específicos para criar agentes especializados. A orquestração é escrita no aplicativo, não fornecida por uma estrutura de agentes:

| Camada | Componente | Função |
|-------|-----------|------|
| **Ambiente de execução** | Foundry Local | Baixa, gerencia e disponibiliza o modelo localmente |
| **Cliente** | SDK do OpenAI | Envia conclusões de chat para o endpoint local |
| **Agente** | Prompt de sistema + chamada de chat | comportamento especializado por meio de instruções específicas |
| **Orquestrador** | Coordenador do pipeline | Gerencia o fluxo de dados, o sequenciamento e os ciclos de feedback |

A principal conclusão: as mesmas ideias gerais de orquestração podem ser usadas com um endpoint local. Os recursos do modelo, a qualidade da saída e as APIs compatíveis podem ser diferentes dos de um serviço na nuvem. Para uma abordagem separada baseada em estrutura, consulte [Foundry Local com o Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Principais aprendizados

| Conceito | O que você aprendeu |
|---------|-----------------|
| Arquitetura do aplicativo | Como estruturar um exemplo multiagente com configuração compartilhada e agentes separados |
| Preparação do modelo | Como selecionar, armazenar em cache, carregar e conectar-se a um modelo |
| Especialização dos agentes | Cada um dos 4 agentes tem instruções específicas e um formato de saída próprio |
| Geração em streaming | O Writer gera tokens em tempo real, permitindo interfaces responsivas |
| Ciclos de feedback | As novas tentativas orientadas pelo Editor podem solicitar revisões, mas a saída ainda precisa ser revisada |
| Padrões entre linguagens | A mesma arquitetura funciona em Python, JavaScript e C# |
| API local | O Foundry Local fornece um endpoint compatível com OpenAI para inferência local |

---

## Próxima etapa

Continue para [Parte 8: Desenvolvimento orientado por avaliação](part8-evaluation-led-development.md) para criar uma estrutura sistemática de avaliação para seus agentes, usando conjuntos de dados de referência, verificações baseadas em regras e pontuação por LLM como juiz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->