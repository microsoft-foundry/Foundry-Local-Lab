![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 5: Criar agentes de IA com o Agent Framework

> **Objetivo:** Criar um agente com instruções e uma função definida, suportado por um modelo local do Foundry Local.

## O que é um agente de IA?

Na Parte 3, enviou um prompt a um modelo. Um agente acrescenta instruções e uma forma de executar tarefas com esse modelo: por exemplo, pode pedir-lhe que aja como um revisor de código prestável. Alguns agentes também podem usar ferramentas ou manter o histórico da conversa, mas essas capacidades têm de ser configuradas; não são garantidas pela palavra «agente».

Neste laboratório, vai executar um agente, alterar a sua função e explorar como transportar contexto entre interações. O modelo continua a gerar a resposta, por isso verifique os resultados importantes.

![Padrão ChatAgent](../../../translated_images/pt-PT/part5-agent-pattern.36289d1421169525.webp)

## O Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) fornece abstrações de agentes para diferentes fornecedores de modelos. O Python utiliza a integração com o Foundry Local. O C# envolve um cliente de chat genérico compatível com OpenAI, apontado para o serviço local; o [guia de integração com o Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) não inclui atualmente um fornecedor .NET nativo. Em vez disso, o exemplo de JavaScript implementa um pequeno **escrito manualmente** `ChatAgent` em torno do cliente OpenAI; não se trata de uma integração com o Agent Framework.

| Conceito | Neste workshop |
|---------|------------------|
| Cliente | Liga o agente a um modelo local. |
| Instruções | Descrevem a função e o comportamento pretendido. |
| Execução | Envia uma tarefa e recebe uma resposta. |
| Sessão ou histórico | Transporta interações anteriores quando é reutilizado explicitamente. |

---

## Exercícios

### Exercício 1 - Compreender o padrão de agente

Um agente combina um cliente de modelo com instruções e uma invocação. As instruções são diferentes da mensagem do utilizador: descrevem a função contínua do agente, enquanto a mensagem do utilizador lhe atribui uma tarefa para esta execução.

Considere um revisor de código. As respetivas instruções podem pedir-lhe que dê feedback construtivo; a mensagem do utilizador fornece o código a rever. Como poderia a resposta mudar se as instruções pedissem, em vez disso, um breve resumo?

### Exercício 2 - Executar o exemplo de agente único

Escolha uma linguagem. A primeira execução poderá transferir um modelo e fornecedores de execução, por isso reserve tempo e espaço em disco. Os exemplos utilizam aliases diferentes: o Python utiliza `phi-4-mini`; o JavaScript e o C# utilizam `phi-3.5-mini`. Se um alias não estiver disponível, escolha um modelo de chat compatível em `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Utilize o Python 3.11–3.14. Na raiz do repositório, configure o ambiente do workshop:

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

Leia [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Importa `Agent` de `agent_framework` e `FoundryLocalClient` de `agent_framework.foundry`, cria `FoundryLocalClient(model=alias)`e passa-o a `Agent(client=client, ...)`. Apresenta `result.text`e, em seguida, utiliza `agent.run(..., stream=True)` para uma resposta transmitida em fluxo. O cliente prepara o modelo e o serviço HTTP local; o exemplo fecha o cliente e o gestor ao terminar. Consulte o [guia oficial de integração com o Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Utilize o Node.js 22 ou posterior. Leia [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` devolve o gestor, que inicia o serviço Web. O exemplo carrega o modelo e constrói um cliente OpenAI utilizando o URL detetado e `/v1`. O próprio `ChatAgent` envia as instruções, o histórico guardado e a mensagem do utilizador; guarda cada interação numa matriz em memória.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Leia [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). O exemplo prepara os fornecedores de execução e um modelo, inicia um serviço local e cria um cliente OpenAI `ChatClient` apontado para o URL detetado. `AsAIAgent()` envolve esse cliente como um agente do Agent Framework `AIAgent`. `RunAsync()` devolve uma resposta; `RunStreamingAsync()` produz atualizações. O projeto destina-se ao .NET 10 e faz referência a `Microsoft.Agents.AI.OpenAI` 1.28.0. Para versões mais recentes, consulte as [notas de lançamento do Agent Framework](https://github.com/microsoft/agent-framework/releases) e a [integração oficial com OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Resultado esperado:** O Python e o C# apresentam uma anedota completa e uma resposta transmitida em fluxo. O exemplo de JavaScript apresenta uma resposta completa. A formulação varia consoante o modelo e a execução.

> **Resolução de problemas:** Se o modelo não for encontrado ou não carregar, verifique os aliases disponíveis e o hardware nas Partes 1–2. Verifique as versões das dependências no manifesto do projeto selecionado, em vez de misturar exemplos de SDKs mais antigos.

### Exercício 3 - Alterar a personalidade

As instruções ajudam a moldar a resposta de um agente. Experimente uma das seguintes funções, substituindo o `instructions` texto no exemplo escolhido:

| Personalidade | Exemplo de instruções |
|---------|----------------------|
| Revisor de código | «Dê feedback construtivo sobre a legibilidade e a correção.» |
| Guia de viagens | «Sugira atividades a um visitante e explique brevemente cada escolha.» |
| Tutor socrático | «Oriente o aluno com perguntas, em vez de dar imediatamente a resposta.» |
| Redator técnico | «Explique claramente as ideias técnicas e inclua um breve exemplo.» |

1. Altere o prompt do utilizador para se adequar à função.
2. Execute novamente o exemplo e compare a resposta com a original.
3. Torne as instruções mais específicas e experimente mais uma vez.

**Resultado esperado:** A resposta deverá refletir a nova função, embora uma instrução não garanta uma resposta correta ou conforme.

### Exercício 4 - Transportar contexto entre interações

As instruções de um agente não significam automaticamente que chamadas independentes partilhem uma conversa. Uma **sessão** mantém o contexto de uma conversa; reutilize-a nas duas chamadas. Os exemplos de agente único do workshop em Python e C# não passam uma sessão partilhada, pelo que as duas chamadas não devem ser apresentadas como uma demonstração de memória. Para este exercício, altere as instruções do agente para «É um assistente prestável» antes de substituir as chamadas.

No exemplo de Python, depois de criar `agent`, substitua os blocos de demonstração de resposta não transmitida em fluxo e de resposta transmitida em fluxo dentro de `try` por:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

No exemplo de C# , depois de criar `joker`, substitua o código desde `var prompt` até ao resultado transmitido em fluxo por:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Estas são adições aos métodos existentes do exemplo, não ficheiros autónomos. Em JavaScript, o exemplo de agente único já mantém `this.history`. Substitua a chamada existente a `agent.run()` e a instrução de apresentação, antes da limpeza, por:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Ambas as chamadas utilizam a mesma instância do agente. O respetivo histórico existe apenas em memória e perde-se quando o processo termina.

**Resultado esperado:** A segunda resposta pode utilizar o nome indicado na primeira interação. Se isso não acontecer, inspecione as mensagens ou a sessão e tente novamente; as respostas geradas não são determinísticas. Consulte [conversas e memória do Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Exercício 5 - Pedir uma saída estruturada

Peça ao agente que devolva um objeto JSON com os campos `sentiment` e `summary` para uma frase curta. O exercício seguinte em Python baseia-se no exemplo de agente único existente: adicione `import json` junto às importações, altere as instruções do agente para `Return only JSON with string fields sentiment and summary.`e substitua as chamadas de demonstração dentro de `try` por:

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

Em JavaScript ou C#, aplique a mesma alteração às instruções e utilize o texto devolvido pelo exemplo com `JSON.parse` ou `System.Text.Json.JsonDocument.Parse`, respetivamente. Trate os erros de análise e verifique se ambos os campos existem e contêm cadeias de caracteres antes de os utilizar. Execute o exemplo várias vezes e compare as respostas originais se a validação falhar.

**Resultado esperado:** Poderá obter um objeto JSON útil, mas as instruções, por si só, não impõem um esquema nem garantem uma resposta válida. Nunca trate a confiança declarada pelo próprio modelo como uma probabilidade calibrada. Para conhecer as opções de saída estruturada suportadas, consulte o [guia de saída estruturada do Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Principais conclusões

| Conceito | O que aprendeu |
|---------|-----------------|
| Função | As instruções orientam o comportamento, mas não o garantem. |
| Framework e código personalizado | O Python e o C# utilizam o Agent Framework; o JavaScript implementa o seu próprio wrapper. |
| Conversa | Reutilize uma sessão ou mantenha explicitamente o histórico para transportar o contexto. |
| Saída estruturada | Analise e valide a saída do modelo, mesmo quando é pedido JSON. |
| Execução local | O Foundry Local executa o modelo no dispositivo; as transferências iniciais requerem conectividade. |

## Próximos passos

Continue para [Parte 6: Fluxos de trabalho multiagente](part6-multi-agent-workflows.md) para ligar agentes especializados num pipeline.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->