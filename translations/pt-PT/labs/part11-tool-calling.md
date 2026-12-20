![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 11: Chamadas de ferramentas com modelos locais

> **Objetivo:** Permitir que o seu modelo local chame funções externas (ferramentas) para que possa obter dados em tempo real, efetuar cálculos ou interagir com APIs — tudo em privado no seu dispositivo.

## O que são chamadas de ferramentas?

As chamadas de ferramentas (também conhecidas como **chamadas de funções**) permitem que um modelo de linguagem solicite a execução de funções que definir. Em vez de tentar adivinhar uma resposta, o modelo reconhece quando uma ferramenta pode ser útil e devolve um pedido estruturado para o seu código executar. A sua aplicação executa a função, envia o resultado de volta e o modelo incorpora essa informação na resposta final.

![Fluxo de chamadas de ferramentas](../../../images/tool-calling-flow.svg)

Este padrão é essencial para criar agentes capazes de:

- **Consultar dados em tempo real** (meteorologia, cotações de ações, consultas a bases de dados)
- **Efetuar cálculos precisos** (matemática, conversões de unidades)
- **Executar ações** (enviar e-mails, criar tickets, atualizar registos)
- **Aceder a sistemas privados** (APIs internas, sistemas de ficheiros)

---

## Como funcionam as chamadas de ferramentas

O fluxo de chamadas de ferramentas tem quatro etapas:

| Etapa | O que acontece |
|-------|-------------|
| **1. Definir ferramentas** | Descreve as funções disponíveis com JSON Schema — nome, descrição e parâmetros |
| **2. O modelo decide** | O modelo recebe a sua mensagem juntamente com as definições das ferramentas. Se uma ferramenta puder ser útil, devolve uma `tool_calls` resposta em vez de uma resposta em texto |
| **3. Executar localmente** | O seu código analisa a chamada da ferramenta, executa a função e recolhe o resultado |
| **4. Resposta final** | Envia o resultado da ferramenta de volta ao modelo, que produz a resposta final |

> **Ponto-chave:** O modelo nunca executa código. Apenas *solicita* que uma ferramenta seja chamada. A sua aplicação decide se aceita o pedido — assim, mantém o controlo total.

---

## Que modelos suportam chamadas de ferramentas?

Nem todos os modelos suportam chamadas de ferramentas. O catálogo inclui modelos como `qwen2.5-0.5b`, `qwen3-0.6b` e `phi-4-mini` que indicam suportar esta capacidade. A disponibilidade, as capacidades e os tamanhos de transferência podem variar consoante a variante e mudar à medida que o catálogo é atualizado.

Verifique o modelo que pretende utilizar:

```bash
foundry model info qwen2.5-0.5b -o json
```

Procure `supportsToolCalling` e inspecione a variante selecionada antes de executar um exemplo. Este laboratório utiliza `qwen2.5-0.5b`; mesmo um modelo compatível pode gerar uma chamada de ferramenta inesperada ou optar por não fazer nenhuma chamada.

---

## Objetivos de aprendizagem

No final deste laboratório, será capaz de:

- Explicar o padrão de chamadas de ferramentas e a sua importância para os agentes de IA
- Definir esquemas de ferramentas no formato de chamadas de funções da OpenAI
- Gerir o fluxo de conversação de chamadas de ferramentas em várias interações
- Executar chamadas de ferramentas localmente e devolver os resultados ao modelo
- Escolher o modelo certo para cenários de chamadas de ferramentas

---

## Pré-requisitos

| Requisito | Detalhes |
|-------------|---------|
| **CLI do Foundry Local** | Instalado e no seu `PATH` ([Parte 1](part1-getting-started.md)) |
| **SDK do Foundry Local** | Python, JavaScript ou C# SDK instalado ([Parte 2](part2-foundry-local-sdk.md)) |
| **Um modelo com suporte para chamadas de ferramentas** | qwen2.5-0.5b (será transferido automaticamente) |

---

## Exercícios

### Exercício 1 — Compreender o fluxo de chamadas de ferramentas

Antes de escrever código, estude este diagrama de sequência:

![Diagrama de sequência de chamadas de ferramentas](../../../images/tool-calling-sequence.svg)

**Observações principais:**

1. Define antecipadamente as ferramentas como objetos JSON Schema
2. A resposta do modelo contém `tool_calls` em vez de conteúdo normal
3. Cada chamada de ferramenta tem um `id` único que tem de referenciar ao devolver os resultados
4. O modelo vê todas as mensagens anteriores *mais* os resultados das ferramentas ao gerar a resposta final
5. Podem ocorrer várias chamadas de ferramentas numa única resposta

> **Discussão:** Porque é que o modelo devolve chamadas de ferramentas em vez de executar diretamente as funções? Que vantagens de segurança proporciona esta abordagem?

---

### Exercício 2 — Definir esquemas de ferramentas

As ferramentas são definidas com o formato padrão de chamadas de funções da OpenAI. Cada ferramenta precisa de:

- **`type`**: Sempre `"function"`
- **`function.name`**: Um nome de função descritivo (por exemplo, `get_weather`)
- **`function.description`**: Uma descrição clara — o modelo utiliza-a para decidir quando chamar a ferramenta
- **`function.parameters`**: Um objeto JSON Schema que descreva os argumentos esperados

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **Boas práticas para descrições de ferramentas:**
> - Seja específico: «Obter a meteorologia atual de uma determinada cidade» é melhor do que «Obter meteorologia»
> - Descreva claramente os parâmetros: o modelo lê estas descrições para preencher os valores corretos
> - Indique quais os parâmetros obrigatórios e opcionais — isto ajuda o modelo a decidir o que deve perguntar

---

### Exercício 3 — Executar os exemplos de chamadas de ferramentas

Cada exemplo de linguagem define duas ferramentas (`get_weather` e `get_population`), envia uma pergunta que pode desencadear a utilização de ferramentas, executa localmente as ferramentas solicitadas e envia o resultado de volta para obter uma resposta final.

As ferramentas de exemplo devolvem **dados simulados**: a meteorologia está codificada diretamente no exemplo e os valores de população provêm de uma pequena tabela de pesquisa. Não contactam um serviço meteorológico nem obtêm informações em tempo real. O modelo também pode optar por não utilizar uma ferramenta, devolver uma resposta vazia ou dar uma resposta final imprecisa; por isso, compare a resposta com o resultado da ferramenta apresentado. Um pedido de função apresentado como texto normal não é uma chamada de ferramenta estruturada e não é executado pelos exemplos.

<details>
<summary><strong>🐍 Python</strong></summary>

**Pré-requisitos:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Executar:**
```bash
python foundry-local-tool-calling.py
```

> **Resolução de problemas:** No Windows, se o redirecionamento da saída gerar `UnicodeEncodeError`, execute `$env:PYTHONIOENCODING = "utf-8"` no PowerShell antes de iniciar o exemplo.

**Saída esperada:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Explicação do código** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**Pré-requisitos:**
```bash
cd javascript
npm install
```

**Executar:**
```bash
node foundry-local-tool-calling.mjs
```

**Saída esperada:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Explicação do código** (`javascript/foundry-local-tool-calling.mjs`):

O SDK do Foundry Local carrega o modelo e inicia o serviço local. O exemplo passa `model.id` como `modelId` a um auxiliar, que utiliza o SDK da OpenAI para enviar as mensagens e as definições das ferramentas:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

O resto do exemplo verifica `assistantMessage.tool_calls`, executa cada função local solicitada e envia os resultados de volta ao modelo. A saída varia consoante o modelo e a execução; verifique a resposta final comparando-a com o resultado da ferramenta.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Pré-requisitos:**
```bash
cd csharp
dotnet restore
```

**Executar:**
```bash
dotnet run toolcall
```

**Saída esperada:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Explicação do código** (`csharp/ToolCalling.cs`):

C# utiliza o auxiliar `ChatTool.CreateFunctionTool` para definir ferramentas:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### Exercício 4 — O fluxo de conversação de chamadas de ferramentas

Compreender a estrutura das mensagens é fundamental. Eis o fluxo completo, com o vetor `messages` em cada etapa:

**Etapa 1 — Pedido inicial:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Etapa 2 — O modelo responde com tool_calls (e não conteúdo):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**Etapa 3 — Adiciona a mensagem do assistente E o resultado da ferramenta:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**Etapa 4 — O modelo produz a resposta final utilizando o resultado da ferramenta.**

> **Importante:** O `tool_call_id` na mensagem da ferramenta tem de corresponder ao `id` da chamada da ferramenta. É assim que o modelo associa os resultados aos pedidos.

---

### Exercício 5 — Várias chamadas de ferramentas

Um modelo pode solicitar várias chamadas de ferramentas numa única resposta. Experimente alterar a mensagem do utilizador para desencadear várias chamadas:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

O modelo pode devolver duas `tool_calls` — uma para `get_weather` e outra para `get_population`. O exemplo gere várias chamadas percorrendo-as num ciclo, mas o modelo pode optar por fazer menos chamadas ou responder diretamente.

> **Experimente:** Modifique a mensagem do utilizador e execute novamente o exemplo. O modelo chama ambas as ferramentas?

---

### Exercício 6 — Adicionar a sua própria ferramenta

Amplie um dos exemplos com uma nova ferramenta. Por exemplo, adicione uma ferramenta de `get_time` :

1. Defina o esquema da ferramenta:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. Adicione a lógica de execução:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Adicione a ferramenta ao vetor `tools` e teste com: «Que horas são em Tóquio?»

> **Desafio:** Adicione uma ferramenta que efetue um cálculo, como uma ferramenta `convert_temperature` que converta entre Celsius e Fahrenheit. Teste com: «Converta 100°F para Celsius.»

---

### Exercício 7 — Comparar clientes locais de chamadas de ferramentas

Os exemplos de Python e JavaScript utilizam o SDK da OpenAI com o ponto final REST local do Foundry Local. O SDK do Foundry Local também oferece uma API de sessão nativa que não requer um cliente HTTP.

Compare o ciclo de pedidos e resultados de ferramentas do exemplo com o exemplo de JavaScript em [Utilizar chamadas de ferramentas com o Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Em ambas as abordagens, a sua aplicação gere a função solicitada e devolve o respetivo resultado ao modelo.

---

### Exercício 8 — Compreender tool_choice

O parâmetro `tool_choice` indica como o modelo deve utilizar as ferramentas:

| Valor | Comportamento |
|-------|-----------|
| `"auto"` | O modelo decide se chama uma ferramenta (predefinido) |
| `"none"` | O modelo não chamará nenhuma ferramenta, mesmo que lhe sejam fornecidas |
| `"required"` | Solicitar pelo menos uma chamada de ferramenta (melhor esforço) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Solicitar a ferramenta com o nome indicado (melhor esforço) |

Experimente cada opção no exemplo de Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Nota:** O suporte varia consoante o modelo. As opções `"required"` e de função com nome são tentativas de melhor esforço; por isso, verifique sempre se a resposta contém chamadas de ferramentas antes de as processar.

---

## Problemas comuns

| Problema | Solução |
|---------|----------|
| O modelo nunca chama ferramentas | Verifique se o modelo suporta chamadas de ferramentas e experimente um pedido que necessite de uma das ferramentas definidas. |
| `tool_call_id` incompatibilidade | Utilize sempre o `id` da resposta à chamada da ferramenta, e não um valor codificado diretamente |
| O modelo devolve JSON malformado em `arguments` | Os modelos mais pequenos produzem ocasionalmente JSON inválido. Envolva `JSON.parse()` num bloco try/catch |
| O modelo chama uma ferramenta inexistente | Adicione um gestor predefinido à sua função `execute_tool` function |
| Ciclo infinito de chamadas de ferramentas | Defina um número máximo de rondas (por exemplo, 5) para evitar ciclos sem fim |

---

## Principais conclusões

1. **As chamadas de ferramentas** permitem que os modelos solicitem a execução de funções em vez de tentarem adivinhar respostas
2. O modelo **nunca executa código**; a sua aplicação decide o que executar
3. As ferramentas são definidas como objetos **JSON Schema** que seguem o formato de chamadas de funções da OpenAI
4. A conversa segue um padrão de **várias interações**: utilizador, depois assistente (tool_calls), depois ferramenta (resultados), depois assistente (resposta final)
5. Verifique sempre se o **modelo e a variante escolhidos suportam chamadas de ferramentas**.
6. Utilize um ponto final local compatível com a OpenAI ou a API de sessão nativa do SDK para enviar pedidos de chamadas de ferramentas

---

Continue para [Parte 12: Criar uma interface Web para o Zava Creative Writer](part12-zava-ui.md) para adicionar uma interface de utilizador baseada no browser ao pipeline multiagente, com transmissão em fluxo em tempo real.

---

[← Parte 10: Modelos personalizados](part10-custom-models.md) | [Parte 12: Interface do Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->