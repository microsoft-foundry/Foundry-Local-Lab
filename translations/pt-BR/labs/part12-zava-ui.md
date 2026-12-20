![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 12: Criando uma interface web para o Zava Creative Writer

> **Objetivo:** Adicione uma interface de front-end baseada em navegador ao Zava Creative Writer para acompanhar o pipeline multiagente em tempo real, com indicadores de status dos agentes ao vivo e texto do artigo transmitido em fluxo, tudo servido por um único servidor web local.

Na [Parte 7](part7-zava-creative-writer.md) você explorou o Zava Creative Writer como um aplicativo de **linha de comando** (JavaScript, C#) e uma **API sem interface** (Python). Neste laboratório, você conectará um front-end compartilhado em **HTML puro/CSS/JavaScript** a cada back-end para que os usuários possam interagir com o pipeline pelo navegador, em vez de pelo terminal.

---

## O que você vai aprender

| Objetivo | Descrição |
|-----------|-------------|
| Servir arquivos estáticos de um back-end | Montar um diretório de HTML/CSS/e JS junto à rota da API |
| Consumir NDJSON transmitido em fluxo no navegador | Usar a API Fetch com `ReadableStream` para ler JSON delimitado por quebras de linha |
| Mensagens transmitidas em fluxo | Comparar as mensagens de progresso dos back-ends e suas diferenças conhecidas |
| Atualizações progressivas da interface | Atualizar os indicadores de status dos agentes e transmitir o texto do artigo token por token |
| Adicionar uma camada HTTP a um aplicativo de linha de comando | Envolver a lógica existente do orquestrador em um servidor no estilo Express (JS) ou uma API mínima do ASP.NET Core (C#) |

---

## Arquitetura

A interface consiste em um único conjunto de arquivos estáticos (`index.html`, `style.css`, `app.js`) compartilhado pelos três back-ends. Cada back-end expõe as mesmas duas rotas:

![Arquitetura da interface do Zava — front-end compartilhado com três back-ends](../../../images/part12-architecture.svg)

| Rota | Método | Finalidade |
|-------|--------|---------|
| `/` | GET | Serve a interface estática |
| `/api/article` | POST | Executa o pipeline multiagente e transmite mensagens de progresso |

O front-end envia um corpo JSON e lê a resposta como JSON delimitado por quebras de linha (NDJSON). Ele processa linhas de objetos com um campo `type` para atualizar o painel correto e ignora outras linhas JSON:

O corpo da solicitação contém `research`, `products`e campos do tipo `assignment` . Embora os back-ends definam o tipo de mídia da resposta como `text/event-stream`, eles não usam o enquadramento de Server-Sent Events (`data:` linhas e delimitadores de linhas em branco).

O back-end Python emite cada mensagem de progresso e o array de avaliação final em sua própria linha JSON. Não foi verificado se os três back-ends se comportam de forma idêntica.

| Tipo de mensagem | Significado |
|-------------|---------|
| `message` | Atualização de status (por exemplo, "Iniciando tarefa do agente pesquisador...") |
| `researcher` | Os resultados da pesquisa estão prontos |
| `marketing` | Os resultados da pesquisa de produtos estão prontos |
| `writer` | O redator começou ou terminou (contém `{ start: true }` ou `{ complete: true }`) |
| `partial` | Um único token transmitido em fluxo pelo Writer (contém `{ text: "..." }`) |
| `editor` | A avaliação do editor está pronta |
| `error` | Algo deu errado |

![Roteamento de tipos de mensagem no navegador](../../../images/part12-message-types.svg)

![Sequência de transmissão — comunicação entre navegador e back-end](../../../images/part12-streaming-sequence.svg)

---

## Pré-requisitos

- Conclua [Parte 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Uma plataforma compatível com Foundry Local: Windows 11, versão 24H2 (build 26100) ou posterior, ou macOS/Linux em uma arquitetura compatível. Consulte a [referência do SDK do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) para obter detalhes sobre as plataformas.
- O runtime do back-end que você pretende executar: **Python 3.11–3.14**, **Node.js 22 ou posterior**, ou o **.SDK do .NET 10**.
- Acesso à internet e espaço em disco suficiente para a primeira execução. Cada back-end usa o SDK para baixar `phi-3.5-mini` se ainda não estiver no cache; não é necessário instalar a CLI do Foundry Local nem baixar o modelo previamente.
- Um navegador web moderno (Chrome, Edge, Firefox ou Safari)

---

## A interface compartilhada

Antes de mexer no código de qualquer back-end, explore por um momento o front-end que será usado pelas trilhas das três linguagens. Os arquivos ficam em `zava-creative-writer-local/ui/`:

| Arquivo | Finalidade |
|------|---------|
| `index.html` | Layout da página: formulário de entrada, indicadores de status dos agentes, área de saída do artigo e painéis de detalhes recolhíveis |
| `style.css` | Estilo mínimo com estados de cores para os indicadores de status (aguardando, em execução, concluído, erro) |
| `app.js` | Chamada Fetch, `ReadableStream` leitor de linhas e lógica de atualização do DOM |

> **Dica:** Abra `index.html` diretamente no navegador para visualizar o layout. Nada funcionará ainda porque não há um back-end, mas você poderá ver a estrutura.

### Como funciona o leitor do fluxo

O trecho a seguir, de `app.js` lê o corpo da resposta bloco por bloco e o divide nos limites das quebras de linha:

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

Cada mensagem analisada é encaminhada para `handleMessage()`, que atualiza o elemento DOM relevante com base em `msg.type`. Leia a função completa em `app.js` para ver como ela lida com o buffer restante após o fim do fluxo.

---

## Exercícios

### Exercício 1: Execute o back-end Python com a interface

A variante Python com (FastAPI) já tem um endpoint de API com transmissão em fluxo. A única alteração é montar a pasta `ui/` como arquivos estáticos.

**1.1** Acesse o diretório da API Python e instale as dependências:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Inicie o servidor:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Abra no navegador `http://localhost:8000`. Você verá a interface do Zava Creative Writer com três campos de texto e um botão "Generate Article".

**1.4** Clique em **Generate Article** usando os valores padrão. Observe as mudanças de status dos agentes e o texto do artigo no painel de saída. Se o editor solicitar uma revisão, o redator e o editor serão executados novamente.

Se o editor retornar JSON inválido ou uma decisão não reconhecida, o back-end enviará um erro em vez de presumir que o artigo foi aprovado.

> **Solução de problemas:** Se a página mostrar uma resposta JSON em vez da interface, verifique se você está executando a versão atualizada de `main.py` que monta os arquivos estáticos. O endpoint `/api/article` continua funcionando no caminho original; a montagem de arquivos estáticos serve a interface em todas as outras rotas.

**Como funciona:** O `main.py` atualizado adiciona uma única linha no final:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Isso serve todos os arquivos de `zava-creative-writer-local/ui/` como recursos estáticos, com `index.html` como documento padrão. A rota `/api/article` POST é registrada antes da montagem estática, por isso tem prioridade.

---

### Exercício 2: Adicione um servidor web à variante JavaScript

Atualmente, a variante JavaScript é um aplicativo de linha de comando (`main.mjs`). Um novo arquivo, `server.mjs`, envolve os mesmos módulos de agentes em um servidor HTTP e serve a interface compartilhada.

**2.1** Acesse o diretório JavaScript e instale as dependências:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Inicie o servidor web:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Você deverá ver:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Abra `http://localhost:3000` no navegador e clique em **Generate Article**. O back-end JavaScript serve a mesma interface; compare suas mensagens de status com as do back-end Python.

**Examine o código:** Abra `server.mjs` e observe os principais padrões:

- **Serviço de arquivos estáticos** usa os módulos integrados do Node.js `http`, `fs`e `path` sem exigir uma estrutura externa.
- **Proteção contra travessia de diretórios** normaliza o caminho solicitado e verifica se ele permanece dentro do diretório `ui/` .
- **Transmissão de NDJSON** usa um auxiliar `sendLine()` que serializa cada objeto, remove quebras de linha internas e acrescenta uma quebra de linha no final.
- **Orquestração de agentes** reutiliza os módulos existentes `researcher.mjs`, `product.mjs`, `writer.mjs`e `editor.mjs` sem alterações.

<details>
<summary>Trecho principal de server.mjs</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### Exercício 3: Adicione uma API mínima ao C# Variante

A variante C# atualmente é um aplicativo de console. Um novo projeto, `csharp-web`, usa APIs mínimas do ASP.NET Core para expor o mesmo pipeline como um serviço web.

**3.1** Acesse o projeto web C# e restaure os pacotes:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Execute o servidor web:

```bash
dotnet run
```

```powershell
dotnet run
```

Você deverá ver:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Abra `http://localhost:5000` no navegador e clique em **Generate Article**.

**Examine o código:** Abra `Program.cs` no diretório `csharp-web` e observe:

- O arquivo do projeto usa `Microsoft.NET.Sdk.Web` em vez de `Microsoft.NET.Sdk`, o que adiciona suporte ao ASP.NET Core.
- Os arquivos estáticos são servidos por meio de `UseDefaultFiles` e `UseStaticFiles` apontados para o diretório compartilhado `ui/` .
- O endpoint `/api/article` grava linhas NDJSON diretamente em `HttpContext.Response` e descarrega o buffer após cada linha para transmissão em tempo real.
- Toda a lógica dos agentes (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) é igual à da versão de console.

<details>
<summary>Trecho principal de csharp-web/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### Exercício 4: Explore os indicadores de status dos agentes

Agora que você explorou a interface, veja como o front-end atualiza os indicadores de status. O progresso real depende do back-end, do modelo e da conclusão bem-sucedida do fluxo.

**4.1** Abra `zava-creative-writer-local/ui/app.js` no seu editor.

**4.2** Encontre a função `handleMessage()` . Observe como ela mapeia os tipos de mensagem para atualizações do DOM:

| Tipo de mensagem | Ação na interface |
|-------------|-----------|
| `message` que contém "researcher" | Define o indicador do Researcher como "Running" |
| `researcher` | Define o indicador do Researcher como "Done" e preenche o painel Research Results |
| `marketing` | Define o indicador do Product Search como "Done" e preenche o painel Product Matches |
| `writer` com `data.start` | Define o indicador do Writer como "Running" e limpa a saída do artigo |
| `partial` | Acrescenta o texto do token à saída do artigo |
| `writer` com `data.complete` | Define o indicador do Writer como "Done" |
| `editor` | Define o indicador do Editor como "Done" e preenche o painel Editor Feedback |

**4.3** Abra os painéis recolhíveis "Research Results", "Product Matches" e "Editor Feedback", abaixo do artigo, para inspecionar o JSON bruto produzido por cada agente.

---

### Exercício 5: Personalize a interface (Desafio extra)

Experimente uma ou mais destas melhorias:

**5.1 Adicione uma contagem de palavras.** Depois que o Writer terminar, exiba a contagem de palavras do artigo abaixo do painel de saída. Você pode calculá-la em `handleMessage` quando `type === "writer"` e `data.complete` forem verdadeiros:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Adicione um indicador de nova tentativa.** Quando o Editor solicita uma revisão, o pipeline é executado novamente. Mostre um banner "Revisão 1" ou "Revisão 2" no painel de status. Detecte um tipo `message` que contenha "Revision" e atualize um novo elemento do DOM.

**5.3 Modo escuro.** Adicione um botão de alternância e uma classe `.dark` ao `<body>`. Substitua as cores de fundo, texto e painéis em `style.css` com um seletor `body.dark` .

---

## Resumo

| O que você fez | Como |
|-------------|-----|
| Serviu a interface pelo back-end Python | Montou a pasta `ui/` com `StaticFiles` no FastAPI |
| Adicionou um servidor HTTP à variante JavaScript | Criou `server.mjs` usando o módulo integrado do Node.js `http` . |
| Adicionou uma API Web à variante C# de programação | Criou um novo `csharp-web` projeto com ASP.NET Core minimal APIs |
| Consumiu NDJSON em streaming no navegador | Usou `fetch()` com `ReadableStream` e análise de JSON linha por linha |
| Atualizou a interface em tempo real | Mapeou os tipos de mensagem para atualizações do DOM (badges, texto, painéis recolhíveis) |

---

## Principais conclusões

1. Um **front-end estático compartilhado** pode funcionar com qualquer back-end que use o mesmo protocolo de streaming, reforçando o valor do padrão de API compatível com OpenAI.
2. **JSON delimitado por quebras de linha (NDJSON)** é um formato de streaming simples que funciona nativamente com a API do navegador. `ReadableStream` API.
3. A **variante Python** precisou de menos alterações porque já tinha um endpoint FastAPI; as variantes de JavaScript e C# também precisaram de um wrapper HTTP simples.
4. Manter a interface como **HTML puro/CSS/JS** evita ferramentas de compilação, dependências de frameworks e complexidade adicional para quem participa do workshop.
5. Os mesmos módulos de agentes (Pesquisador, Produto, Redator, Editor) são reutilizados sem modificações; apenas a camada de transporte muda.

---

## Leitura complementar

| Recurso | Link |
|----------|------|
| MDN: Usando Readable Streams | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Arquivos estáticos do FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Arquivos estáticos do ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Especificação NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Continue para [Parte 13: Workshop concluído](part13-workshop-complete.md) para ver um resumo de tudo o que você construiu ao longo deste workshop.

---

[← Parte 11: Chamadas de ferramentas](part11-tool-calling.md) | [Parte 13: Workshop concluído →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->