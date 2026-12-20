![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 6: Fluxos de trabalho multiagente

> **Objetivo:** Ligue agentes especializados num fluxo de trabalho local e sequencial e compreenda como a informação passa entre eles.

## Porquê vários agentes?

Na Parte 5, atribuiu uma função a um agente. Um fluxo de trabalho multiagente divide uma tarefa maior em funções mais pequenas: por exemplo, um agente propõe notas, outro escreve um rascunho e um terceiro revê-o.

Esta separação facilita a inspeção de cada etapa, mas não torna os resultados automaticamente corretos. Cada agente pode repetir ou introduzir erros, por isso, verifique as afirmações importantes com fontes fiáveis.

![Fluxo de trabalho multiagente](../../../translated_images/pt-PT/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Padrão | Descrição |
|---------|-------------|
| Sequencial | O resultado de uma etapa passa a ser a entrada da seguinte. |
| Ciclo de feedback | O feedback de um avaliador desencadeia uma revisão, sujeita a uma regra de paragem. |
| Modelo partilhado | Os agentes usam o mesmo modelo ou ponto final local, mas instruções diferentes. Isto não partilha automaticamente os respetivos históricos de conversa. |
| Transferência estruturada | Uma estrutura validada, como um objeto JSON, pode facilitar o processamento dos resultados. |

---

## Exercícios

### Exercício 1 - Executar o pipeline multiagente

Os exemplos usam uma sequência Investigador → Redator → Editor. Escolha uma linguagem e execute o exemplo completo a partir da raiz do repositório. As transferências iniciais de modelos e fornecedores de execução podem demorar.

<details>
<summary><strong>🐍 Python</strong></summary>

Com Python 3.11–3.14, configure o ambiente do workshop:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Em macOS ou Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Leia [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Cria três objetos Agent Framework `Agent` usando um único `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Leia [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Usa três instâncias da implementação manual do exemplo `ChatAgent`, não o Microsoft Agent Framework. As instâncias partilham um cliente OpenAI direcionado para o serviço local; este wrapper multiagente não mantém o histórico da conversa.

Use Node.js 22 ou posterior, conforme especificado no `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Leia [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Usa `AsAIAgent()` para criar três agentes Agent Framework a partir de um único cliente de chat OpenAI local. O projeto tem como destino o .NET 10.

</details>

**Resultado esperado:** O programa imprime notas de investigação, um rascunho e um parecer editorial. O exemplo em Python usa `phi-4-mini`; os exemplos em JavaScript e C# usam `phi-3.5-mini`. Os resultados e a disponibilidade dos modelos variam. Se necessário, escolha outro alias de chat disponível.

### Exercício 2 - Seguir as transferências

Encontre estas três chamadas no seu exemplo e siga os dados:

1. O **Researcher** recebe o tema e produz notas.
2. O **Writer** recebe essas notas e redige um artigo.
3. O **Editor** recebe as notas e o rascunho e produz um parecer.

Em Python e JavaScript, as transferências usam o resultado anterior `.text`; em C# interpola os objetos de resposta devolvidos no pedido seguinte. O código chama explicitamente cada agente, pela ordem indicada. Embora Python e C# usem o Agent Framework **agents**, nenhum destes três exemplos cria um fluxo de trabalho Agent Framework: a sequência é implementada manualmente no código da aplicação.

**Resultado esperado:** Consegue identificar exatamente o texto que cada agente recebe. O Researcher não dispõe de uma ferramenta de pesquisa na Web nestes exemplos: a sua «investigação» é gerada a partir do conhecimento existente do modelo, não de provas verificadas. O Editor pode comparar o rascunho com as notas, mas não consegue determinar de forma independente se as notas são verdadeiras.

> **Sugestão:** Um parecer de `ACCEPT` ou `REVISE` é apenas texto gerado neste caso. Os exemplos imprimem-no; não o analisam, não voltam a tentar nem aplicam regras de publicação.

### Exercício 3 - Adicionar um quarto agente

Amplie uma cópia do exemplo escolhido, adicionando um redator de títulos depois da chamada ao editor. Dê-lhe instruções para propor três títulos distintos e passe-lhe o rascunho. Use o mesmo padrão de construção dos agentes existentes: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`ou C# `chatClient.AsAIAgent(...)`.

Insira o exemplo correspondente depois de imprimir o parecer do editor, mas antes da limpeza. Estes excertos usam as variáveis já criadas pelos exemplos; não são programas autónomos.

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

Mantenha o excerto dentro do bloco `try` existente para que o cliente continue aberto.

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

**Resultado esperado:** A nova etapa imprime sugestões de títulos com base no rascunho. Na sequência existente, é executada independentemente do parecer do editor. Se quiser que só seja executada após uma aprovação, implemente e valide explicitamente essa decisão, em vez de presumir que um parecer em texto é fiável.

Em alternativa, pode adicionar um «verificador de factos» que compare as afirmações com as notas fornecidas. Descreva-o como um **verificador de consistência** a menos que tenha acesso a fontes independentes e fiáveis.

### Exercício 4 - Conceber um fluxo de trabalho

Escolha um domínio e descreva as entradas e saídas de cada função antes de escrever código:

| Domínio | Exemplo de sequência |
|--------|------------------|
| Revisão de código | Analisador → Revisor → Resumidor |
| Apoio ao cliente | Classificador → Respondedor → Verificador de qualidade |
| Educação | Criador de questionários → Respondedor → Classificador |
| Análise de dados | Intérprete → Analista → Relator |

1. Defina três funções e as respetivas instruções.
2. Decida que informações são transmitidas a cada etapa e o que acontece se faltar uma resposta.
3. Implemente uma versão sequencial usando o exemplo da sua linguagem.
4. Opcionalmente, adicione um ciclo de revisão com um número máximo de tentativas e um resultado claro quando esse limite for atingido.

**Resultado esperado:** Consegue explicar a ordem das chamadas, o contexto recebido por cada função e em que momento o fluxo de trabalho termina. Adicionar um ciclo de feedback é uma extensão, não uma funcionalidade já presente no exemplo.

---

## Padrões de orquestração

### Pipeline sequencial

![Pipeline sequencial](../../../translated_images/pt-PT/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Num pipeline sequencial, cada etapa é executada após a anterior. É simples de depurar porque pode inspecionar cada transferência.

### Ciclo de feedback

![Ciclo de feedback](../../../translated_images/pt-PT/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Um revisor pode pedir uma nova tentativa. Implemente uma decisão explícita, um limite de tentativas e o tratamento de erros; o parecer de um modelo, por si só, não é um mecanismo de controlo fiável.

### Contexto partilhado

![Contexto partilhado](../../../translated_images/pt-PT/part6-shared-context.63704188ab4995e4.webp)

Um cliente ou modelo partilhado poupa trabalho de configuração, mas não partilha, por si só, o histórico da conversa. Os exemplos passam explicitamente as notas e o rascunho nos pedidos. Para pipelines maiores, [a orquestração sequencial do Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) disponibiliza ferramentas de criação de fluxos de trabalho; as transferências de conversa diferem das destes pedidos escritos manualmente, por isso consulte o guia em vez de presumir que o comportamento é idêntico.

---

## Principais conclusões

| Conceito | O que aprendeu |
|---------|-----------------|
| Especialização | As instruções atribuem uma função distinta a cada agente. |
| Transferências | O código da aplicação passa resultados selecionados às etapas seguintes. |
| Orquestração | Os exemplos chamam os agentes sequencialmente; não usam um criador de fluxos de trabalho de uma framework. |
| Verificação | A investigação gerada e os pareceres editoriais exigem verificações independentes. |
| Feedback | As novas tentativas e as condições de paragem têm de ser implementadas explicitamente. |

## Recursos

- [Integração do Foundry Local com o Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integração do OpenAI com o Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Orquestração sequencial](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Próximos passos

Continue para [Parte 7: Escritor criativo Zava](part7-zava-creative-writer.md) para explorar uma aplicação multiagente de maior dimensão.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->