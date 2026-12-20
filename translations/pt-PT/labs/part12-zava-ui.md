![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 12: Criar uma interface Web para o Zava Creative Writer

> **Objetivo:** Adicionar uma interface de front-end baseada no browser ao Zava Creative Writer, para poder acompanhar o pipeline multiagente em tempo real, com indicadores de estado dos agentes em direto e texto do artigo transmitido em fluxo, tudo servido a partir de um único servidor Web local.

Na [Parte 7](part7-zava-creative-writer.md) explorou o Zava Creative Writer como uma **aplicação CLI** (JavaScript, C#) e uma **API sem interface** (Python). Neste laboratório, vai ligar um front-end partilhado em **HTML simples/CSS/JavaScript** a cada back-end, para que os utilizadores possam interagir com o pipeline através de um browser, em vez de um terminal.

---

## O que vai aprender

| Objetivo | Descrição |
|-----------|-------------|
| Servir ficheiros estáticos a partir de um back-end | Montar um diretório de HTML/CSS/e JS juntamente com a rota da API |
| Consumir NDJSON transmitido em fluxo no browser | Utilizar a Fetch API com `ReadableStream` para ler JSON delimitado por linhas |
| Mensagens de transmissão em fluxo | Comparar as mensagens de progresso dos back-ends e as diferenças conhecidas entre eles |
| Atualizações progressivas da interface | Atualizar os indicadores de estado dos agentes e transmitir o texto do artigo token a token |
| Adicionar uma camada HTTP a uma aplicação CLI | Envolver a lógica existente do orquestrador num servidor ao estilo Express (JS) ou uma API mínima do ASP.NET Core (C#) |

---

## Arquitetura

A interface é um único conjunto de ficheiros estáticos (`index.html`, `style.css`, `app.js`) partilhado pelos três back-ends. Cada back-end expõe as mesmas duas rotas:

![Arquitetura da interface do Zava — front-end partilhado com três back-ends](../../../images/part12-architecture.svg)

| Rota | Método | Finalidade |
|-------|--------|---------|
| `/` | GET | Serve a interface estática |
| `/api/article` | POST | Executa o pipeline multiagente e transmite mensagens de progresso |

O front-end envia um corpo JSON e lê a resposta como JSON delimitado por linhas (NDJSON). Processa linhas de objetos com um campo `type` para atualizar o painel correto e ignora as outras linhas JSON:

O corpo do pedido contém `research`, `products`, e campos do tipo `assignment` . Embora os back-ends definam o tipo de conteúdo da resposta como `text/event-stream`, não utilizam o enquadramento de Server-Sent Events (`data:` linhas e delimitadores de linhas vazias).

O back-end Python emite cada mensagem de progresso e o vetor de avaliação final na sua própria linha JSON. Não foi verificado se os três back-ends se comportam de forma idêntica.

| Tipo de mensagem | Significado |
|-------------|---------|
| `message` | Atualização de estado (por exemplo, «A iniciar a tarefa do agente de investigação...») |
| `researcher` | Os resultados da investigação estão prontos |
| `marketing` | Os resultados da pesquisa de produtos estão prontos |
| `writer` | O escritor iniciou ou terminou (contém `{ start: true }` ou `{ complete: true }`) |
| `partial` | Um único token transmitido em fluxo pelo Escritor (contém `{ text: "..." }`) |
| `editor` | O veredito do Editor está pronto |
| `error` | Ocorreu um erro |

![Encaminhamento dos tipos de mensagem no browser](../../../images/part12-message-types.svg)

![Sequência de transmissão em fluxo — comunicação entre o browser e o back-end](../../../images/part12-streaming-sequence.svg)

---

## Pré-requisitos

- Concluir [Parte 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Uma plataforma compatível com Foundry Local: Windows 11, versão 24H2 (compilação 26100) ou posterior, ou macOS/Linux numa arquitetura compatível. Consulte a [referência do SDK do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) para obter informações sobre as plataformas.
- O runtime do back-end que pretende executar: **Python 3.11–3.14**, **Node.js 22 ou posterior**, ou o **.SDK do .NET 10**.
- Acesso à Internet e espaço em disco suficiente para a primeira execução. Cada back-end utiliza o SDK para transferir `phi-3.5-mini` se ainda não estiver na cache; não é necessário instalar a CLI do Foundry Local nem transferir previamente o modelo.
- Um browser moderno (Chrome, Edge, Firefox ou Safari)

---

## A interface partilhada

Antes de alterar qualquer código de back-end, explore por momentos o front-end que será utilizado pelas três variantes linguísticas. Os ficheiros encontram-se em `zava-creative-writer-local/ui/`:

| Ficheiro | Finalidade |
|------|---------|
| `index.html` | Esquema da página: formulário de entrada, indicadores de estado dos agentes, área de saída do artigo e painéis de detalhes recolhíveis |
| `style.css` | Estilo minimalista com estados de cor para os indicadores de estado (à espera, em execução, concluído, erro) |
| `app.js` | Chamada Fetch, `ReadableStream` leitor de linhas e lógica de atualização do DOM |

> **Sugestão:** Abra `index.html` diretamente no browser para pré-visualizar o esquema. Ainda nada funcionará porque não existe um back-end, mas poderá ver a estrutura.

### Como funciona o leitor do fluxo

O excerto seguinte de `app.js` lê o corpo da resposta bloco a bloco e divide-o nos limites das linhas:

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

Cada mensagem analisada é encaminhada para `handleMessage()`, que atualiza o elemento DOM relevante com base em `msg.type`. Consulte a função completa em `app.js` para ver como processa o buffer restante depois de o fluxo terminar.

---

## Exercícios

### Exercício 1: Executar o back-end Python com a interface

A variante Python (FastAPI) já tem um ponto final de API de transmissão em fluxo. A única alteração é montar a `ui/` pasta como ficheiros estáticos.

**1.1** Aceda ao diretório da API Python e instale as dependências:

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

**1.3** Abra `http://localhost:8000`no browser. Deverá ver a interface do Zava Creative Writer com três campos de texto e um botão «Generate Article».

**1.4** Clique em **Generate Article** com os valores predefinidos. Observe as alterações de estado dos agentes e o texto do artigo no painel de saída. Se o editor pedir uma revisão, o escritor e o editor são executados novamente.

Se o editor devolver JSON inválido ou uma decisão não reconhecida, o back-end envia um erro em vez de assumir que o artigo foi aprovado.

> **Resolução de problemas:** Se a página apresentar uma resposta JSON em vez da interface, certifique-se de que está a executar a versão atualizada de `main.py` que monta os ficheiros estáticos. O ponto final `/api/article` continua a funcionar no respetivo caminho original; a montagem dos ficheiros estáticos serve a interface em todas as outras rotas.

**Como funciona:** A versão atualizada de `main.py` adiciona uma única linha no final:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Isto serve todos os ficheiros de `zava-creative-writer-local/ui/` como recursos estáticos, com `index.html` como documento predefinido. A rota `/api/article` POST é registada antes da montagem estática, pelo que tem prioridade.

---

### Exercício 2: Adicionar um servidor Web à variante JavaScript

A variante JavaScript é atualmente uma aplicação CLI (`main.mjs`). Um novo ficheiro, `server.mjs`, envolve os mesmos módulos de agentes num servidor HTTP e serve a interface partilhada.

**2.1** Aceda ao diretório JavaScript e instale as dependências:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Inicie o servidor Web:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Deverá ver:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Abra `http://localhost:3000` no browser e clique em **Generate Article**. O back-end JavaScript serve a mesma interface; compare as mensagens de estado com as do back-end Python.

**Analise o código:** Abra `server.mjs` e observe os principais padrões:

- **Serviço de ficheiros estáticos** utiliza os módulos integrados do Node.js `http`, `fs`, e `path` sem necessidade de uma framework externa.
- **Proteção contra traversal de caminhos** normaliza o caminho pedido e verifica se este permanece dentro do diretório `ui/` .
- **Transmissão em fluxo de NDJSON** utiliza um auxiliar `sendLine()` que serializa cada objeto, remove as quebras de linha internas e acrescenta uma quebra de linha final.
- **Orquestração dos agentes** reutiliza os módulos existentes de `researcher.mjs`, `product.mjs`, `writer.mjs`, e `editor.mjs` sem alterações.

<details>
<summary>Excerto importante de server.mjs</summary>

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

### Exercício 3: Adicionar uma API mínima à variante C# #

A variante C# é atualmente uma aplicação de consola. Um novo projeto, `csharp-web`, utiliza as APIs mínimas do ASP.NET Core para expor o mesmo pipeline como serviço Web.

**3.1** Aceda ao projeto Web C# e restaure os pacotes:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Execute o servidor Web:

```bash
dotnet run
```

```powershell
dotnet run
```

Deverá ver:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Abra `http://localhost:5000` no browser e clique em **Generate Article**.

**Analise o código:** Abra `Program.cs` no diretório `csharp-web` e observe:

- O ficheiro do projeto utiliza `Microsoft.NET.Sdk.Web` em vez de `Microsoft.NET.Sdk`, o que adiciona suporte para ASP.NET Core.
- Os ficheiros estáticos são servidos através de `UseDefaultFiles` e `UseStaticFiles` apontam para o diretório partilhado `ui/` .
- O ponto final `/api/article` escreve linhas NDJSON diretamente em `HttpContext.Response` e limpa o buffer após cada linha para permitir a transmissão em fluxo em tempo real.
- Toda a lógica dos agentes (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) é igual à da versão de consola.

<details>
<summary>Excerto importante de csharp-web/Program.cs</summary>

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

### Exercício 4: Explorar os indicadores de estado dos agentes

Agora que já explorou a interface, veja como o front-end atualiza os indicadores de estado. O progresso efetivo depende de o back-end, o modelo e o fluxo serem concluídos com êxito.

**4.1** Abra `zava-creative-writer-local/ui/app.js` no seu editor.

**4.2** Localize a função `handleMessage()` . Repare como associa os tipos de mensagem às atualizações do DOM:

| Tipo de mensagem | Ação da interface |
|-------------|-----------|
| `message` que contém «researcher» | Define o indicador do investigador como «Em execução» |
| `researcher` | Define o indicador do investigador como «Concluído» e preenche o painel de resultados da investigação |
| `marketing` | Define o indicador de pesquisa de produtos como «Concluído» e preenche o painel de produtos encontrados |
| `writer` com `data.start` | Define o indicador do escritor como «Em execução» e limpa a saída do artigo |
| `partial` | Acrescenta o texto do token à saída do artigo |
| `writer` com `data.complete` | Define o indicador do escritor como «Concluído» |
| `editor` | Define o indicador do editor como «Concluído» e preenche o painel de comentários do editor |

**4.3** Abra os painéis recolhíveis «Resultados da investigação», «Produtos encontrados» e «Comentários do editor», abaixo do artigo, para inspecionar o JSON em bruto produzido por cada agente.

---

### Exercício 5: Personalizar a interface (Desafio)

Experimente uma ou mais destas melhorias:

**5.1 Adicionar uma contagem de palavras.** Quando o Escritor terminar, apresente a contagem de palavras do artigo por baixo do painel de saída. Pode calculá-la em `handleMessage` quando `type === "writer"` e `data.complete` forem verdadeiros:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Adicionar um indicador de nova tentativa.** Quando o Editor pede uma revisão, o pipeline é executado novamente. Apresente uma faixa «Revisão 1» ou «Revisão 2» no painel de estado. Procure um tipo `message` que contenha «Revision» e atualize um novo elemento DOM.

**5.3 Modo escuro.** Adicione um botão de alternância e uma classe `.dark` ao elemento `<body>`. Substitua as cores de fundo, texto e painéis em `style.css` com um seletor `body.dark` .

---

## Resumo

| O que fez | Como |
|-------------|-----|
| Serviu a interface a partir do back-end Python | Montou a pasta `ui/` com `StaticFiles` no FastAPI |
| Adicionou um servidor HTTP à variante JavaScript | Criou `server.mjs` utilizando o módulo integrado do Node.js `http` . |
| Adicionada uma API Web à implementação C# alternativa | Criado um novo `csharp-web` projeto com APIs mínimas do ASP.NET Core |
| Consumo de NDJSON em fluxo no browser | Utilizou `fetch()` com `ReadableStream` e análise de JSON linha a linha |
| Atualização da interface em tempo real | Associou os tipos de mensagem a atualizações do DOM (emblemas, texto, painéis recolhíveis) |

---

## Principais conclusões

1. Uma **interface estática partilhada** pode funcionar com qualquer back-end que utilize o mesmo protocolo de transmissão em fluxo, reforçando o valor do padrão de API compatível com a OpenAI.
2. **JSON delimitado por quebras de linha (NDJSON)** é um formato de transmissão em fluxo simples que funciona nativamente com a API do `ReadableStream` browser.
3. A **variante Python** precisou de menos alterações porque já tinha um endpoint FastAPI; as variantes JavaScript e C# precisaram de um wrapper HTTP simples.
4. Manter a interface como **HTML simples/CSS/JS** evita ferramentas de compilação, dependências de frameworks e complexidade adicional para quem participa no workshop.
5. Os mesmos módulos do agente (Investigador, Gestor de produto, Redator, Editor) são reutilizados sem alterações; só muda a camada de transporte.

---

## Leitura complementar

| Recurso | Ligação |
|----------|------|
| MDN: Utilizar fluxos legíveis | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Ficheiros estáticos do FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Ficheiros estáticos do ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Especificação NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Continue para a [Parte 13: Workshop concluído](part13-workshop-complete.md) para consultar um resumo de tudo o que criou ao longo deste workshop.

---

[← Parte 11: Invocação de ferramentas](part11-tool-calling.md) | [Parte 13: Workshop concluído →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->