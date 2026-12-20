![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 6: Fluxos de trabalho multiagente

> **Objetivo:** Conectar agentes especializados em um fluxo de trabalho local e sequencial e entender como as informações passam entre eles.

## Por que usar vários agentes?

Na Parte 5, você atribuiu uma função a um agente. Um fluxo de trabalho multiagente divide uma tarefa maior em funções menores: por exemplo, um agente propõe anotações, outro escreve um rascunho e um terceiro faz a revisão.

Essa separação facilita a inspeção de cada etapa, mas não torna os resultados automaticamente precisos. Cada agente pode repetir ou introduzir erros; por isso, verifique afirmações importantes em fontes confiáveis.

![Fluxo de trabalho multiagente](../../../translated_images/pt-BR/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Padrão | Descrição |
|---------|-------------|
| Sequencial | A saída de uma etapa se torna a entrada da próxima. |
| Ciclo de feedback | O feedback de um avaliador aciona uma revisão, sujeita a uma regra de parada. |
| Modelo compartilhado | Os agentes usam o mesmo modelo local ou endpoint, mas instruções diferentes. Isso não compartilha automaticamente o histórico das conversas entre eles. |
| Transferência estruturada | Uma estrutura validada, como um objeto JSON, pode facilitar o processamento das saídas. |

---

## Exercícios

### Exercício 1 - Executar o pipeline multiagente

Os exemplos usam uma sequência Pesquisador → Redator → Editor. Escolha uma linguagem e execute o exemplo completo a partir da raiz do repositório. Os downloads iniciais do modelo e do provedor de execução podem levar algum tempo.

<details>
<summary><strong>🐍 Python</strong></summary>

Com Python 3.11–3.14, configure o ambiente da oficina:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

No macOS ou Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Leia [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Ele cria três objetos Agent Framework `Agent` usando um único `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Leia [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Ele usa três instâncias da implementação manual de exemplo `ChatAgent`, não o Microsoft Agent Framework. As instâncias compartilham um cliente OpenAI apontado para o serviço local; esse wrapper multiagente não mantém o histórico das conversas.

Use Node.js 22 ou posterior, conforme especificado na `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Leia [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Ele usa `AsAIAgent()` para criar três agentes do Agent Framework a partir de um único cliente de chat OpenAI local. O projeto tem como destino o .NET 10.

</details>

**Resultado esperado:** O programa imprime notas de pesquisa, um rascunho e um parecer editorial. O exemplo em Python usa `phi-4-mini`; os exemplos em JavaScript e C# usam `phi-3.5-mini`. A saída e a disponibilidade dos modelos variam. Se necessário, escolha outro alias de chat disponível.

### Exercício 2 - Acompanhar as transferências

Encontre estas três chamadas no seu exemplo e acompanhe os dados:

1. O **Pesquisador** recebe o tema e produz anotações.
2. O **Redator** recebe essas anotações e redige um artigo.
3. O **Editor** recebe as anotações e o rascunho e produz um parecer.

Em Python e JavaScript, as transferências usam o `.text`do resultado anterior; C# interpola os objetos de resposta retornados no próximo prompt. O código chama cada agente explicitamente, em ordem. Embora Python e C# usem o Agent Framework **agentes**, nenhum desses três exemplos cria um fluxo de trabalho do Agent Framework: a sequência é implementada manualmente no código do aplicativo.

**Resultado esperado:** Você consegue identificar exatamente qual texto cada agente recebe. O Pesquisador não tem uma ferramenta de pesquisa na web nesses exemplos: sua “pesquisa” é gerada com base no conhecimento existente do modelo, não em evidências verificadas. O Editor pode comparar o rascunho com as anotações, mas não pode determinar por conta própria se elas são verdadeiras.

> **Dica:** Um parecer de `ACCEPT` ou `REVISE` é apenas texto gerado neste caso. Os exemplos o imprimem; não o analisam, não repetem a tentativa nem impõem regras de publicação.

### Exercício 3 - Adicionar um quarto agente

Amplie uma cópia do exemplo escolhido adicionando um redator de títulos após a chamada do editor. Instrua-o a propor três títulos diferentes e passe o rascunho para ele. Use o mesmo padrão de construção dos agentes existentes: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, ou C# `chatClient.AsAIAgent(...)`.

Insira o exemplo correspondente depois que o parecer do editor for impresso, mas antes da limpeza. Esses trechos usam as variáveis já criadas pelos exemplos; não são programas independentes.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Mantenha o trecho dentro do bloco `try` existente para que o cliente continue aberto.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Resultado esperado:** A nova etapa imprime sugestões de títulos com base no rascunho. Na sequência existente, ela é executada independentemente do parecer do editor. Se quiser que ela seja executada somente após a aprovação, implemente e valide essa decisão explicitamente, em vez de presumir que um parecer em texto é confiável.

Como alternativa, você pode adicionar um “verificador de fatos” que compare afirmações com as anotações fornecidas. Descreva-o como um **verificador de consistência** a menos que tenha acesso a fontes independentes e confiáveis.

### Exercício 4 - Projetar um fluxo de trabalho

Escolha um domínio e descreva as entradas e saídas de cada função antes de escrever o código:

| Domínio | Exemplo de sequência |
|--------|------------------|
| Revisão de código | Analisador → Revisor → Resumidor |
| Atendimento ao cliente | Classificador → Respondente → Verificador de qualidade |
| Educação | Criador de questionários → Respondente → Avaliador |
| Análise de dados | Interpretador → Analista → Relator |

1. Defina três funções e suas instruções.
2. Decida quais informações passam para cada etapa e o que acontece se faltar uma resposta.
3. Implemente uma versão sequencial usando o exemplo da sua linguagem.
4. Opcionalmente, adicione um ciclo de revisão com um número máximo de tentativas e um resultado claro quando esse limite for atingido.

**Resultado esperado:** Você consegue explicar a ordem das chamadas, o contexto recebido por cada função e quando o fluxo de trabalho termina. Adicionar um ciclo de feedback é uma extensão, não um recurso já presente no exemplo.

---

## Padrões de orquestração

### Pipeline sequencial

![Pipeline sequencial](../../../translated_images/pt-BR/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Em um pipeline sequencial, cada etapa é executada após a anterior. É fácil depurar essa abordagem, pois você pode inspecionar cada transferência.

### Ciclo de feedback

![Ciclo de feedback](../../../translated_images/pt-BR/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Um revisor pode solicitar uma nova tentativa. Implemente uma decisão explícita, um limite de tentativas e o tratamento de erros; o parecer de um modelo, por si só, não é um mecanismo de controle confiável.

### Contexto compartilhado

![Contexto compartilhado](../../../translated_images/pt-BR/part6-shared-context.63704188ab4995e4.webp)

Um cliente ou modelo compartilhado economiza configuração, mas não compartilha o histórico das conversas por si só. Os exemplos passam as anotações e o rascunho explicitamente nos prompts. Para pipelines maiores, [a orquestração sequencial do Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) oferece construtores de fluxos de trabalho; as transferências de conversa são diferentes dos prompts escritos manualmente nestes exemplos, então consulte o guia em vez de presumir que o comportamento é idêntico.

---

## Principais conclusões

| Conceito | O que você aprendeu |
|---------|-----------------|
| Especialização | As instruções atribuem uma função distinta a cada agente. |
| Transferências | O código do aplicativo passa saídas selecionadas para as etapas seguintes. |
| Orquestração | Os exemplos chamam os agentes sequencialmente; eles não usam um construtor de fluxos de trabalho de um framework. |
| Verificação | A pesquisa gerada e os pareceres editoriais exigem verificações independentes. |
| Feedback | As novas tentativas e as condições de parada precisam ser implementadas explicitamente. |

## Recursos

- [Integração do Foundry Local com o Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integração do OpenAI com o Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Orquestração sequencial](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Próximas etapas

Continue para [Parte 7: Zava Creative Writer](part7-zava-creative-writer.md) para explorar um aplicativo multiagente maior.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->