![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 5: Criando agentes de IA com o Agent Framework

> **Objetivo:** Criar um agente com instruções e uma função definida, usando um modelo local do Foundry Local.

## O que é um agente de IA?

Na Parte 3, você enviou um prompt a um modelo. Um agente adiciona instruções e uma forma de executar tarefas com esse modelo: por exemplo, você pode pedir que ele aja como um revisor de código prestativo. Alguns agentes também podem usar ferramentas ou manter o histórico da conversa, mas esses recursos precisam ser configurados; a palavra “agente” não os garante.

Neste laboratório, você executará um agente, mudará sua função e explorará como levar o contexto de um turno para outro. O modelo ainda gera a resposta, então confira os resultados importantes.

![Padrão ChatAgent](../../../translated_images/pt-BR/part5-agent-pattern.36289d1421169525.webp)

## O Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) oferece abstrações de agente para diferentes provedores de modelos. O Python usa sua integração com o Foundry Local. O C# encapsula um cliente de chat genérico compatível com OpenAI, apontado para o serviço local; o guia de integração do framework com o [Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) não lista atualmente um provedor nativo para .NET. Já o exemplo em JavaScript implementa um pequeno **criado manualmente** `ChatAgent` em torno do cliente OpenAI; não é uma integração com o Agent Framework.

| Conceito | Neste workshop |
|---------|------------------|
| Cliente | Conecta o agente a um modelo local. |
| Instruções | Descrevem a função e o comportamento desejado. |
| Execução | Envia uma tarefa e recebe uma resposta. |
| Sessão ou histórico | Mantém os turnos anteriores quando é reutilizado explicitamente. |

---

## Exercícios

### Exercício 1 - Entenda o padrão de agente

Um agente combina um cliente de modelo com instruções e uma invocação. As instruções são diferentes da mensagem do usuário: elas descrevem a função contínua do agente, enquanto a mensagem do usuário fornece a tarefa desta execução.

Considere um revisor de código. As instruções podem pedir comentários construtivos; a mensagem do usuário fornece o código a ser revisado. Como a resposta poderia mudar se as instruções pedissem, em vez disso, um resumo curto?

### Exercício 2 - Execute o exemplo de agente único

Escolha uma linguagem. A primeira execução pode baixar um modelo e provedores de execução, então reserve tempo e espaço em disco. Os exemplos usam aliases diferentes: o Python usa `phi-4-mini`; JavaScript e C# usam `phi-3.5-mini`. Se um alias não estiver disponível, escolha um modelo de chat compatível em `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Use Python 3.11–3.14. Na raiz do repositório, configure o ambiente do workshop:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

No macOS ou Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Leia [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Ele importa `Agent` de `agent_framework` e `FoundryLocalClient` de `agent_framework.foundry`, cria `FoundryLocalClient(model=alias)`e o passa para `Agent(client=client, ...)`. Ele imprime `result.text`e, em seguida, usa `agent.run(..., stream=True)` para transmitir uma resposta. O cliente prepara o modelo e o serviço HTTP local; o exemplo fecha o cliente e o gerenciador ao encerrar. Consulte o [guia oficial de integração com o Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Use Node.js 22 ou posterior. Leia [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` retorna o gerenciador, que inicia o serviço Web. O exemplo carrega o modelo e constrói um cliente OpenAI usando a URL descoberta e `/v1`. O próprio `ChatAgent` envia as instruções, o histórico salvo e a mensagem do usuário; ele salva cada turno em uma matriz na memória.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Leia [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). O exemplo prepara provedores de execução e um modelo, inicia um serviço local e cria um cliente OpenAI `ChatClient` apontado para a URL descoberta. `AsAIAgent()` encapsula esse cliente como um Agent Framework `AIAgent`. `RunAsync()` retorna uma resposta; `RunStreamingAsync()` produz atualizações. O projeto tem como destino o .NET 10 e faz referência a `Microsoft.Agents.AI.OpenAI` 1.28.0. Para versões mais recentes, consulte as [notas de versão do Agent Framework](https://github.com/microsoft/agent-framework/releases) e a [integração oficial com OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Resultado esperado:** Python e C# imprimem uma piada completa e uma resposta transmitida. O exemplo em JavaScript imprime uma resposta completa. A formulação varia conforme o modelo e a execução.

> **Solução de problemas:** Se o modelo não for encontrado ou não carregar, confira os aliases disponíveis e o hardware nas Partes 1–2. Verifique as versões das dependências no manifesto do projeto escolhido, em vez de misturar exemplos de SDKs antigos.

### Exercício 3 - Mude a personalidade

As instruções ajudam a moldar a resposta de um agente. Experimente uma das funções a seguir substituindo o `instructions` texto no exemplo escolhido:

| Personalidade | Exemplo de instruções |
|---------|----------------------|
| Revisor de código | “Dê comentários construtivos sobre legibilidade e correção.” |
| Guia de viagem | “Sugira atividades para um visitante e explique brevemente cada escolha.” |
| Tutor socrático | “Oriente o aluno com perguntas, em vez de dar a resposta imediatamente.” |
| Redator técnico | “Explique ideias técnicas com clareza e inclua um exemplo curto.” |

1. Altere o prompt do usuário para que corresponda à função.
2. Execute o exemplo novamente e compare a resposta com a original.
3. Torne as instruções mais específicas e tente mais uma vez.

**Resultado esperado:** A resposta deve refletir a nova função, embora uma instrução não garanta uma resposta correta ou em conformidade.

### Exercício 4 - Mantenha o contexto entre turnos

As instruções de um agente não significam automaticamente que chamadas independentes compartilham uma conversa. Uma **sessão** mantém o contexto de uma conversa; reutilize-a nas duas chamadas. Os exemplos de agente único do workshop em Python e C# não passam uma sessão compartilhada, então suas duas chamadas não devem ser apresentadas como uma demonstração de memória. Para este exercício, altere as instruções do agente para “Você é um assistente prestativo” antes de substituir as chamadas.

No exemplo em Python, depois de criar `agent`, substitua os blocos de demonstração sem transmissão e com transmissão dentro de `try` por:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

No exemplo em C# , depois de criar `joker`, substitua o código de `var prompt` até a saída transmitida por:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Esses trechos são adições aos métodos existentes do exemplo, não arquivos independentes. Em JavaScript, o exemplo de agente único já mantém `this.history`. Substitua a chamada existente a `agent.run()` e a instrução de impressão, antes da limpeza, por:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

As duas chamadas usam a mesma instância do agente. O histórico fica apenas na memória e é perdido quando o processo termina.

**Resultado esperado:** A segunda resposta pode usar o nome informado no primeiro turno. Se isso não acontecer, inspecione as mensagens ou a sessão e tente novamente; as respostas geradas não são determinísticas. Consulte [conversas e memória do Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Exercício 5 - Solicite uma saída estruturada

Peça ao agente que retorne um objeto JSON com os campos `sentiment` e `summary` para uma frase curta. O exercício a seguir em Python parte do exemplo existente de agente único: adicione `import json` perto das importações, altere as instruções do agente para `Return only JSON with string fields sentiment and summary.`e substitua as chamadas de demonstração dentro de `try` por:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

Em JavaScript ou C#, aplique a mesma alteração às instruções e use o texto retornado pelo exemplo com `JSON.parse` ou `System.Text.Json.JsonDocument.Parse`, respectivamente. Trate erros de análise e confira se os dois campos existem e contêm strings antes de usá-los. Execute o exemplo várias vezes e compare as respostas brutas se a validação falhar.

**Resultado esperado:** Você pode obter um objeto JSON útil, mas somente as instruções não impõem um esquema nem garantem uma resposta válida. Nunca trate a confiança declarada pelo próprio modelo como uma probabilidade calibrada. Para ver as opções compatíveis de saída estruturada, consulte o [guia de saída estruturada do Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Principais aprendizados

| Conceito | O que você aprendeu |
|---------|-----------------|
| Função | As instruções orientam o comportamento, mas não o garantem. |
| Framework e código personalizado | Python e C# usam o Agent Framework; JavaScript implementa seu próprio encapsulador. |
| Conversa | Reutilize uma sessão ou mantenha o histórico explicitamente para levar o contexto adiante. |
| Saída estruturada | Analise e valide a saída do modelo, mesmo quando o JSON é solicitado. |
| Execução local | O Foundry Local executa o modelo no dispositivo; os downloads iniciais exigem conectividade. |

## Próximos passos

Continue para [Parte 6: Fluxos de trabalho multiagente](part6-multi-agent-workflows.md) para conectar agentes especializados em um pipeline.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->