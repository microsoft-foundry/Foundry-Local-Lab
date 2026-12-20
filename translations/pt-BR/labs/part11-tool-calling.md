![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 11: Chamada de ferramentas com modelos locais

> **Objetivo:** Permitir que seu modelo local chame funções externas (ferramentas) para que ele possa obter dados em tempo real, fazer cálculos ou interagir com APIs — tudo isso em execução privada no seu dispositivo.

## O que é chamada de ferramentas?

A chamada de ferramentas (também conhecida como **chamada de funções**) permite que um modelo de linguagem solicite a execução de funções definidas por você. Em vez de adivinhar uma resposta, o modelo identifica quando uma ferramenta pode ajudar e retorna uma solicitação estruturada para que seu código a execute. Seu aplicativo executa a função, envia o resultado de volta e o modelo incorpora essas informações à resposta final.

![Fluxo de chamada de ferramentas](../../../images/tool-calling-flow.svg)

Esse padrão é essencial para criar agentes capazes de:

- **Consultar dados atualizados** (previsão do tempo, cotações de ações, consultas a bancos de dados)
- **Fazer cálculos precisos** (matemática, conversões de unidades)
- **Executar ações** (enviar e-mails, criar chamados, atualizar registros)
- **Acessar sistemas privados** (APIs internas, sistemas de arquivos)

---

## Como funciona a chamada de ferramentas

O fluxo de chamada de ferramentas tem quatro etapas:

| Etapa | O que acontece |
|-------|-------------|
| **1. Definir ferramentas** | Você descreve as funções disponíveis usando JSON Schema — nome, descrição e parâmetros |
| **2. O modelo decide** | O modelo recebe sua mensagem junto com as definições das ferramentas. Se uma ferramenta puder ajudar, ele retorna uma `tool_calls` resposta em vez de uma resposta em texto |
| **3. Executar localmente** | Seu código analisa a chamada da ferramenta, executa a função e coleta o resultado |
| **4. Resposta final** | Você envia o resultado da ferramenta de volta ao modelo, que produz a resposta final |

> **Ponto principal:** O modelo nunca executa código. Ele apenas *solicita* que uma ferramenta seja chamada. Seu aplicativo decide se atenderá a essa solicitação — assim, você mantém o controle total.

---

## Quais modelos oferecem suporte à chamada de ferramentas?

Nem todos os modelos oferecem suporte à chamada de ferramentas. O catálogo inclui modelos como `qwen2.5-0.5b`, `qwen3-0.6b` e `phi-4-mini` que anunciam esse recurso. A disponibilidade, os recursos e os tamanhos de download podem variar conforme a variante e mudar à medida que o catálogo é atualizado.

Verifique o modelo que você pretende usar:

```bash
foundry model info qwen2.5-0.5b -o json
```

Procure `supportsToolCalling` e confira a variante selecionada antes de executar um exemplo. Este laboratório usa `qwen2.5-0.5b`; mesmo um modelo compatível pode gerar uma chamada de ferramenta inesperada ou optar por não fazer nenhuma chamada.

---

## Objetivos de aprendizagem

Ao final deste laboratório, você será capaz de:

- Explicar o padrão de chamada de ferramentas e sua importância para agentes de IA
- Definir esquemas de ferramentas usando o formato de chamada de funções da OpenAI
- Lidar com o fluxo de conversa de chamada de ferramentas em várias etapas
- Executar chamadas de ferramentas localmente e retornar os resultados ao modelo
- Escolher o modelo certo para cenários de chamada de ferramentas

---

## Pré-requisitos

| Requisito | Detalhes |
|-------------|---------|
| **CLI do Foundry Local** | Instalado e no seu `PATH` ([Parte 1](part1-getting-started.md)) |
| **SDK do Foundry Local** | Python, JavaScript ou C# SDK instalado ([Parte 2](part2-foundry-local-sdk.md)) |
| **Um modelo compatível com chamada de ferramentas** | qwen2.5-0.5b (será baixado automaticamente) |

---

## Exercícios

### Exercício 1 — Entender o fluxo de chamada de ferramentas

Antes de escrever código, estude este diagrama de sequência:

![Diagrama de sequência da chamada de ferramentas](../../../images/tool-calling-sequence.svg)

**Principais observações:**

1. Você define as ferramentas antecipadamente como objetos JSON Schema
2. A resposta do modelo contém `tool_calls` em vez de conteúdo comum
3. Cada chamada de ferramenta tem um `id` exclusivo que você precisa referenciar ao retornar os resultados
4. O modelo vê todas as mensagens anteriores *além dos* resultados das ferramentas ao gerar a resposta final
5. Várias chamadas de ferramentas podem ocorrer em uma única resposta

> **Discussão:** Por que o modelo retorna chamadas de ferramentas em vez de executar funções diretamente? Quais vantagens de segurança isso oferece?

---

### Exercício 2 — Definir esquemas de ferramentas

As ferramentas são definidas usando o formato padrão de chamada de funções da OpenAI. Cada ferramenta precisa de:

- **`type`**: Sempre `"function"`
- **`function.name`**: Um nome de função descritivo (por exemplo, `get_weather`)
- **`function.description`**: Uma descrição clara — o modelo a usa para decidir quando chamar a ferramenta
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

> **Práticas recomendadas para descrições de ferramentas:**
> - Seja específico: "Obter a previsão do tempo atual para uma cidade" é melhor do que "Obter previsão do tempo"
> - Descreva os parâmetros com clareza: o modelo lê essas descrições para preencher os valores corretos
> - Indique quais parâmetros são obrigatórios e quais são opcionais — isso ajuda o modelo a decidir o que perguntar

---

### Exercício 3 — Executar os exemplos de chamada de ferramentas

Cada exemplo de linguagem define duas ferramentas (`get_weather` e `get_population`), envia uma pergunta que pode acionar o uso de ferramentas, executa localmente qualquer ferramenta solicitada e envia o resultado de volta para obter uma resposta final.

As ferramentas de exemplo retornam **dados simulados**: a previsão do tempo é codificada diretamente e os valores de população vêm de uma pequena tabela de consulta. Elas não contatam um serviço meteorológico nem obtêm informações atualizadas. O modelo também pode optar por não usar uma ferramenta, retornar uma resposta vazia ou fornecer uma resposta final imprecisa; portanto, compare a resposta com o resultado da ferramenta exibido. Uma solicitação de função impressa como texto comum não é uma chamada de ferramenta estruturada e não é executada pelos exemplos.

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

> **Solução de problemas:** No Windows, se a saída redirecionada gerar `UnicodeEncodeError`, execute `$env:PYTHONIOENCODING = "utf-8"` no PowerShell antes de iniciar o exemplo.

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

O SDK do Foundry Local carrega o modelo e inicia o serviço local. O exemplo passa `model.id` como `modelId` para uma função auxiliar, que usa o SDK da OpenAI para enviar as mensagens e as definições das ferramentas:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

O restante do exemplo verifica `assistantMessage.tool_calls`, executa cada função local solicitada e envia os resultados de volta ao modelo. A saída varia conforme o modelo e a execução; confira a resposta final com o resultado da ferramenta.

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

C# usa o auxiliar `ChatTool.CreateFunctionTool` para definir ferramentas:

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

### Exercício 4 — O fluxo de conversa da chamada de ferramentas

Entender a estrutura das mensagens é fundamental. Veja aqui o fluxo completo, com o `messages` array em cada etapa:

**Etapa 1 — Solicitação inicial:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Etapa 2 — O modelo responde com tool_calls (e não com conteúdo):**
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

**Etapa 3 — Você adiciona a mensagem do assistente E o resultado da ferramenta:**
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

**Etapa 4 — O modelo produz a resposta final usando o resultado da ferramenta.**

> **Importante:** O `tool_call_id` na mensagem da ferramenta precisa corresponder ao `id` da chamada de ferramenta. É assim que o modelo associa os resultados às solicitações.

---

### Exercício 5 — Várias chamadas de ferramentas

Um modelo pode solicitar várias chamadas de ferramentas em uma única resposta. Experimente alterar a mensagem do usuário para acionar várias chamadas:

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

O modelo pode retornar duas `tool_calls` — uma para `get_weather` e outra para `get_population`. O exemplo lida com várias chamadas percorrendo-as em um loop, mas o modelo pode escolher fazer menos chamadas ou responder diretamente.

> **Experimente:** Modifique a mensagem do usuário e execute o exemplo novamente. O modelo chama as duas ferramentas?

---

### Exercício 6 — Adicionar sua própria ferramenta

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

3. Adicione a ferramenta ao `tools` array e teste com: "Que horas são em Tóquio?"

> **Desafio:** Adicione uma ferramenta que faça um cálculo, como uma `convert_temperature` que converta entre Celsius e Fahrenheit. Teste com: "Converta 100°F para Celsius."

---

### Exercício 7 — Comparar clientes locais de chamada de ferramentas

Os exemplos em Python e JavaScript usam o SDK da OpenAI com o endpoint REST local do Foundry Local. O SDK do Foundry Local também oferece uma API de sessão nativa que não exige um cliente HTTP.

Compare o ciclo de solicitação e resultado da ferramenta do exemplo com o exemplo em JavaScript de [Usar chamada de ferramentas com o Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Em ambas as abordagens, seu aplicativo lida com a função solicitada e retorna o resultado ao modelo.

---

### Exercício 8 — Entender tool_choice

O parâmetro `tool_choice` solicita como o modelo deve usar as ferramentas:

| Valor | Comportamento |
|-------|-----------|
| `"auto"` | O modelo decide se chama uma ferramenta (padrão) |
| `"none"` | O modelo não chamará nenhuma ferramenta, mesmo que elas sejam fornecidas |
| `"required"` | Solicita pelo menos uma chamada de ferramenta (melhor esforço) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Solicita a ferramenta nomeada (melhor esforço) |

Experimente cada opção no exemplo em Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Observação:** O suporte varia conforme o modelo. As opções `"required"` e de função nomeada são tentativas de melhor esforço; portanto, sempre verifique se a resposta contém chamadas de ferramentas antes de processá-la.

---

## Problemas comuns

| Problema | Solução |
|---------|----------|
| O modelo nunca chama ferramentas | Verifique se o modelo é compatível com chamadas de ferramentas e tente um prompt que exija uma das ferramentas definidas. |
| `tool_call_id` incompatibilidade | Use sempre o `id` da resposta da chamada de ferramenta, e não um valor codificado diretamente |
| O modelo retorna JSON malformado em `arguments` | Modelos menores ocasionalmente produzem JSON inválido. Envolva `JSON.parse()` em um bloco try/catch |
| O modelo chama uma ferramenta inexistente | Adicione um manipulador padrão à sua função `execute_tool` de |
| Loop infinito de chamadas de ferramentas | Defina um número máximo de iterações (por exemplo, 5) para evitar loops intermináveis |

---

## Principais conclusões

1. **A chamada de ferramentas** permite que os modelos solicitem a execução de funções em vez de adivinhar respostas
2. O modelo **nunca executa código**; seu aplicativo decide o que executar
3. As ferramentas são definidas como objetos **JSON Schema** que seguem o formato de chamada de funções da OpenAI
4. A conversa usa um padrão **de várias etapas**: usuário, depois assistente (tool_calls), depois ferramenta (resultados), depois assistente (resposta final)
5. Sempre verifique se o **modelo e a variante escolhidos são compatíveis com chamadas de ferramentas**.
6. Use um endpoint local compatível com a OpenAI ou a API de sessão nativa do SDK para enviar solicitações de chamada de ferramentas

---

Continue para [Parte 12: Criar uma interface web para o Zava Creative Writer](part12-zava-ui.md) para adicionar uma interface de navegador ao pipeline multiagente, com transmissão em tempo real.

---

[← Parte 10: Modelos personalizados](part10-custom-models.md) | [Parte 12: Interface do Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->