![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 8: Desenvolvimento orientado à avaliação com o Foundry Local

> **Objetivo:** Crie uma estrutura de avaliação que teste e pontue sistematicamente seus agentes de IA, usando o mesmo modelo local como agente em teste e como avaliador, para que você possa iterar nos prompts com confiança antes de lançar.

## Por que desenvolvimento orientado à avaliação?

Ao criar agentes de IA, "parece estar certo" não é suficiente. **O desenvolvimento orientado à avaliação** trata as saídas dos agentes como código: você escreve testes primeiro, mede a qualidade e só lança quando as pontuações atingem um limite.

No Zava Creative Writer (Parte 7), o **agente Editor** já atua como um avaliador simples; ele decide entre ACCEPT ou REVISE. Este laboratório formaliza esse padrão em uma estrutura de avaliação repetível que você pode aplicar a qualquer agente ou pipeline.

| Problema | Solução |
|---------|----------|
| Alterações no prompt prejudicam a qualidade sem que você perceba | **Conjunto de dados de referência** detecta regressões |
| Viés de "funciona em um exemplo" | **Vários casos de teste** revelam casos extremos |
| Avaliação subjetiva da qualidade | **Pontuação baseada em regras + LLM como avaliador** fornece métricas |
| Não há como comparar variantes de prompt | **Execuções de avaliação lado a lado** com pontuações agregadas |

---

## Conceitos principais

### 1. Conjuntos de dados de referência

Um **conjunto de dados de referência** é uma coleção selecionada de casos de teste com saídas esperadas conhecidas. Cada caso de teste inclui:

- **Entrada**: O prompt ou a pergunta a enviar ao agente
- **Saída esperada**: O que uma resposta correta ou de alta qualidade deve conter (palavras-chave, estrutura, fatos)
- **Categoria**: Agrupamento para relatórios (por exemplo, "precisão factual", "tom", "abrangência")

### 2. Verificações baseadas em regras

Verificações rápidas e determinísticas que não precisam de um LLM:

| Verificação | O que testa |
|-------|--------------|
| **Limites de tamanho** | A resposta não é curta demais (superficial) nem longa demais (prolixa) |
| **Palavras-chave obrigatórias** | A resposta menciona os termos ou entidades esperados |
| **Validação de formato** | O JSON pode ser analisado, os cabeçalhos Markdown estão presentes |
| **Conteúdo proibido** | Sem nomes de marcas inventados e sem menções a concorrentes |

### 3. LLM como avaliador

Use o **mesmo modelo local** para avaliar as próprias saídas (ou saídas de uma variante diferente do prompt). O avaliador recebe:

- A pergunta original
- A resposta do agente
- Os critérios de avaliação

E retorna uma pontuação estruturada. Isso espelha o padrão do Editor da Parte 7, mas aplicado sistematicamente a um conjunto de testes.

### 4. Ciclo de iteração orientado por avaliações

![Ciclo de iteração orientado por avaliações](../../../images/eval-loop-flowchart.svg)

---

## Pré-requisitos

| Requisito | Detalhes |
|-------------|---------|
| **SDK do Foundry Local** | Os exemplos usam o SDK diretamente; instalar a CLI do Foundry Local é opcional. Eles baixam `phi-3.5-mini` quando ainda não está em cache, então permita acesso à internet e espaço em disco suficiente na primeira execução. |
| **Plataforma compatível** | Windows 11, versão 24H2 (compilação 26100) ou posterior; o SDK também oferece suporte a macOS e Linux em arquiteturas compatíveis. Consulte a [referência do SDK do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) para ver os detalhes sobre as plataformas. |
| **Runtime da linguagem** | Use o runtime da trilha escolhida: **Python 3.11–3.14**, **Node.js 22 ou posterior**, ou o SDK **.NET 10**. |
| **Concluídas** | [Parte 5: Agentes únicos](part5-single-agents.md) e [Parte 6: Fluxos de trabalho multiagente](part6-multi-agent-workflows.md) |

---

## Exercícios do laboratório

### Exercício 1 - Execute a estrutura de avaliação

O workshop inclui um exemplo completo de avaliação que testa um agente do Foundry Local usando um conjunto de dados de referência com perguntas sobre produtos Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Configuração:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Execução:**
```bash
python foundry-local-eval.py
```

**O que acontece:**
1. Conecta-se ao Foundry Local e carrega o modelo
2. Define um conjunto de dados de referência com 5 casos de teste (perguntas sobre produtos Zava)
3. Executa duas variantes de prompt para cada caso de teste
4. Pontua cada resposta com **verificações baseadas em regras** (tamanho, palavras-chave, formato)
5. Pontua cada resposta com **LLM como avaliador** (o mesmo modelo avalia a qualidade de 1 a 5)
6. Exibe um quadro de pontuação que compara as duas variantes de prompt

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Configuração:**
```bash
cd javascript
npm install
```

**Execução:**
```bash
node foundry-local-eval.mjs
```

**Mesmo pipeline de avaliação:** conjunto de dados de referência, execuções com dois prompts, pontuação baseada em regras + LLM, quadro de pontuação.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Configuração:**
```bash
cd csharp
dotnet restore
```

**Execução:**
```bash
dotnet run eval
```

**Mesmo pipeline de avaliação:** conjunto de dados de referência, execuções com dois prompts, pontuação baseada em regras + LLM, quadro de pontuação.

</details>

---

### Exercício 2 - Entenda o conjunto de dados de referência

Analise os casos de teste definidos no exemplo de avaliação. Cada caso de teste tem:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Perguntas para refletir:**
1. Por que os valores esperados são **palavras-chave** em vez de frases completas?
2. De quantos casos de teste você precisa para ter uma avaliação confiável?
3. Que categorias você adicionaria para seu próprio aplicativo?

---

### Exercício 3 - Entenda a pontuação baseada em regras e a avaliação por LLM

A estrutura de avaliação usa **duas camadas de pontuação**:

#### Verificações baseadas em regras (rápidas, determinísticas)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM como avaliador (detalhada, qualitativa)

O mesmo modelo local atua como avaliador com uma rubrica estruturada:

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Perguntas para refletir:**
1. Quando você confiaria mais nas verificações baseadas em regras do que em um LLM como avaliador?
2. Um modelo consegue avaliar a própria saída de forma confiável? Quais são as limitações?
3. Como isso se compara ao padrão do agente Editor da Parte 7?

---

### Exercício 4 - Compare variantes de prompt

O exemplo executa **duas variantes de prompt** nos mesmos casos de teste:

| Variante | Estilo do prompt do sistema |
|---------|-------------------|
| **Referência** | Genérico: "Você é um assistente prestativo" |
| **Especializada** | Detalhado: "Você é especialista em Zava DIY, recomenda produtos específicos e fornece orientações passo a passo" |

Após a execução, você verá um quadro de pontuação como este:

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

Esses números são ilustrativos, não são resultados esperados. Se o avaliador retornar um número JSON de 1 a 5 em vez do objeto solicitado, os exemplos registram a pontuação sem justificativa. Eles também sinalizam uma resposta que não seja JSON com uma única pontuação identificada ou com uma pontuação na primeira linha. Outras respostas inválidas interrompem a avaliação em vez de inventar uma pontuação. Concluir uma execução não garante que uma execução posterior termine ou produza as mesmas pontuações. As pontuações não comprovam a precisão factual; portanto, inspecione as respostas e compare-as com fontes confiáveis.

**Exercícios:**
1. Execute a avaliação e anote as pontuações de cada variante
2. Modifique o prompt especializado para deixá-lo ainda mais específico. A pontuação melhora?
3. Adicione uma terceira variante de prompt e compare as três.
4. Experimente alterar o alias do modelo (por exemplo, `phi-4-mini` em vez de `phi-3.5-mini`) e compare os resultados.

---

### Exercício 5 - Aplique a avaliação ao seu próprio agente

Use a estrutura de avaliação como modelo para seus próprios agentes:

1. **Defina seu conjunto de dados de referência**: escreva de 5 a 10 casos de teste com palavras-chave esperadas.
2. **Escreva seu prompt do sistema**: as instruções do agente que você quer testar.
3. **Execute a avaliação**: obtenha pontuações de referência.
4. **Itere**: ajuste o prompt, execute novamente e compare.
5. **Defina um limite**: por exemplo, "não lance se a pontuação combinada for inferior a 0,75".

---

### Exercício 6 - Relação com o padrão do Editor Zava

Relembre o agente Editor do Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Este é o **mesmo conceito** do LLM como avaliador da Parte 8, mas incorporado ao pipeline de produção em vez de a um conjunto de testes offline. Ambos os padrões:

- Usam saída JSON estruturada do modelo.
- Aplicam critérios de qualidade definidos no prompt do sistema.
- Tomam uma decisão de aprovação/ou reprovação.

**A diferença:** O editor é executado em produção (em cada solicitação). A estrutura de avaliação é executada durante o desenvolvimento (antes do lançamento).

---

## Principais conclusões

| Conceito | Conclusão |
|---------|----------|
| **Conjuntos de dados de referência** | Selecione os casos de teste desde o início; eles são seus testes de regressão para IA |
| **Verificações baseadas em regras** | Rápidas, determinísticas e capazes de detectar falhas óbvias (tamanho, palavras-chave, formato) |
| **LLM como avaliador** | Pontuação de qualidade detalhada usando o mesmo modelo local |
| **Comparação de prompts** | Execute várias variantes no mesmo conjunto de testes para escolher a melhor |
| **Vantagem de execução no dispositivo** | Todas as avaliações são executadas localmente: sem custos de API, sem limites de taxa e sem dados saindo da sua máquina |
| **Avalie antes de lançar** | Defina limites de qualidade e condicione os lançamentos às pontuações da avaliação |

---

## Próximas etapas

- **Amplie**: Adicione mais casos de teste e categorias ao seu conjunto de dados de referência.
- **Automatize**: Integre a avaliação ao seu pipeline de/CI/CD.
- **Avaliadores avançados**: Use um modelo maior como avaliador enquanto testa a saída de um modelo menor.
- **Acompanhe ao longo do tempo**: Salve os resultados das avaliações para compará-los entre versões de prompts e modelos.

---

## Próximo laboratório

Continue para a [Parte 9: Transcrição de voz com Whisper](part9-whisper-voice-transcription.md) para explorar a conversão de fala em texto no dispositivo usando o SDK do Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->