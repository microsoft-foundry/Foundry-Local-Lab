![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 8: Desenvolvimento orientado por avaliação com Foundry Local

> **Objetivo:** Crie uma estrutura de avaliação que teste e classifique sistematicamente os seus agentes de IA, utilizando o mesmo modelo local tanto como agente em avaliação como juiz, para poder iterar nos prompts com confiança antes de os publicar.

## Porquê o desenvolvimento orientado por avaliação?

Ao criar agentes de IA, «parece estar certo» não é suficiente. **O desenvolvimento orientado por avaliação** trata os resultados dos agentes como código: começa por escrever testes, mede a qualidade e só publica quando as pontuações atingem um limiar.

Na (Parte 7), o **agente Editor** já funciona como avaliador simples; decide entre ACCEPT e REVISE. Este laboratório formaliza esse padrão numa estrutura de avaliação repetível, que pode aplicar a qualquer agente ou pipeline.

| Problema | Solução |
|---------|----------|
| As alterações aos prompts prejudicam a qualidade sem que se note | **Um conjunto de dados de referência** deteta regressões |
| Enviesamento de «funciona num exemplo» | **Vários casos de teste** revelam casos-limite |
| Avaliação subjetiva da qualidade | **Pontuação baseada em regras + LLM como juiz** fornece valores numéricos |
| Não há forma de comparar variantes de prompts | **Execuções de avaliação lado a lado** com pontuações agregadas |

---

## Conceitos-chave

### 1. Conjuntos de dados de referência

Um **conjunto de dados de referência** é um conjunto selecionado de casos de teste com resultados esperados conhecidos. Cada caso de teste inclui:

- **Entrada**: O prompt ou a pergunta a enviar ao agente
- **Resultado esperado**: O que uma resposta correta ou de elevada qualidade deve incluir (palavras-chave, estrutura, factos)
- **Categoria**: Agrupamento para relatórios (por exemplo, «precisão factual», «tom», «completude»)

### 2. Verificações baseadas em regras

Verificações rápidas e determinísticas que não requerem um LLM:

| Verificação | O que testa |
|-------|--------------|
| **Limites de comprimento** | A resposta não é demasiado curta (superficial) nem demasiado longa (prolixa) |
| **Palavras-chave obrigatórias** | A resposta menciona os termos ou entidades esperados |
| **Validação do formato** | O JSON é analisável e os cabeçalhos Markdown estão presentes |
| **Conteúdo proibido** | Sem nomes de marcas inventados nem menções a concorrentes |

### 3. LLM como juiz

Utilize o **mesmo modelo local** para classificar os resultados que gera (ou os resultados de uma variante diferente do prompt). O juiz recebe:

- A pergunta original
- A resposta do agente
- Os critérios de avaliação

E devolve uma pontuação estruturada. Isto reproduz o padrão do Editor da Parte 7, mas aplicado sistematicamente a um conjunto de testes.

### 4. Ciclo de iteração orientado pela avaliação

![Ciclo de iteração orientado pela avaliação](../../../images/eval-loop-flowchart.svg)

---

## Pré-requisitos

| Requisito | Detalhes |
|-------------|---------|
| **SDK do Foundry Local** | Os exemplos utilizam diretamente o SDK; a instalação da CLI do Foundry Local é opcional. Os exemplos transferem `phi-3.5-mini` se ainda não estiverem em cache, por isso, na primeira execução, permita o acesso à Internet e disponibilize espaço em disco suficiente. |
| **Plataforma suportada** | Windows 11, versão 24H2 (compilação 26100) ou posterior; o SDK também suporta macOS e Linux em arquiteturas suportadas. Consulte a [referência do SDK do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) para obter informações sobre as plataformas. |
| **Ambiente de execução da linguagem** | Utilize o ambiente de execução da faixa que escolheu: **Python 3.11–3.14**, **Node.js 22 ou posterior**, ou o **.NET 10 SDK**. |
| **Concluídas as** | [Parte 5: Agentes individuais](part5-single-agents.md) e a [Parte 6: Fluxos de trabalho multiagente](part6-multi-agent-workflows.md) |

---

## Exercícios do laboratório

### Exercício 1 - Executar a estrutura de avaliação

O workshop inclui um exemplo completo de avaliação que testa um agente do Foundry Local com um conjunto de dados de referência de perguntas sobre bricolage da Zava.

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
1. Liga-se ao Foundry Local e carrega o modelo
2. Define um conjunto de dados de referência com 5 casos de teste (perguntas sobre produtos Zava)
3. Executa duas variantes do prompt para cada caso de teste
4. Classifica cada resposta com **verificações baseadas em regras** (comprimento, palavras-chave, formato)
5. Classifica cada resposta com **um LLM como juiz** (o mesmo modelo avalia a qualidade de 1 a 5)
6. Apresenta um quadro de pontuações que compara ambas as variantes do prompt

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

**O mesmo pipeline de avaliação:** conjunto de dados de referência, duas execuções de prompts, pontuação baseada em regras + LLM e quadro de pontuações.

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

**O mesmo pipeline de avaliação:** conjunto de dados de referência, duas execuções de prompts, pontuação baseada em regras + LLM e quadro de pontuações.

</details>

---

### Exercício 2 - Compreender o conjunto de dados de referência

Analise os casos de teste definidos no exemplo de avaliação. Cada caso de teste tem:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Perguntas a considerar:**
1. Por que razão os valores esperados são **palavras-chave** em vez de frases completas?
2. De quantos casos de teste precisa para obter uma avaliação fiável?
3. Que categorias acrescentaria à sua própria aplicação?

---

### Exercício 3 - Compreender a pontuação baseada em regras e a pontuação com LLM como juiz

A estrutura de avaliação utiliza **duas camadas de pontuação**:

#### Verificações baseadas em regras (rápidas e determinísticas)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM como juiz (subjetivo e qualitativo)

O mesmo modelo local atua como juiz, seguindo uma grelha de avaliação estruturada:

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

**Perguntas a considerar:**
1. Em que situações confiaria mais nas verificações baseadas em regras do que num LLM como juiz?
2. Um modelo consegue avaliar de forma fiável os próprios resultados? Quais são as limitações?
3. Como se compara isto com o padrão do agente Editor da Parte 7?

---

### Exercício 4 - Comparar variantes de prompts

O exemplo executa **duas variantes do prompt** com os mesmos casos de teste:

| Variante | Estilo do prompt de sistema |
|---------|-------------------|
| **Base** | Genérico: «És um assistente prestável» |
| **Especializada** | Detalhada: «És um especialista em bricolage da Zava que recomenda produtos específicos e fornece orientações passo a passo» |

Após a execução, verá um quadro de pontuações semelhante a este:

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

Estes valores são ilustrativos e não correspondem a resultados esperados. Se o juiz devolver um número JSON entre 1 e 5 em vez do objeto solicitado, os exemplos registam a pontuação sem justificação. Também assinalam uma resposta que não esteja em JSON e contenha uma pontuação identificada por um rótulo ou na primeira linha. As restantes respostas inválidas interrompem a avaliação, em vez de inventarem uma pontuação. A conclusão de uma execução não garante que uma execução posterior termine ou produza as mesmas pontuações. As pontuações não provam a precisão factual, por isso, analise as respostas e compare-as com fontes de referência fiáveis.

**Exercícios:**
1. Execute a avaliação e registe as pontuações de cada variante
2. Torne o prompt especializado ainda mais específico. A pontuação melhora?
3. Adicione uma terceira variante do prompt e compare as três.
4. Experimente alterar o alias do modelo (por exemplo, `phi-4-mini` em vez de `phi-3.5-mini`) e compare os resultados.

---

### Exercício 5 - Aplicar a avaliação ao seu próprio agente

Utilize a estrutura de avaliação como modelo para os seus próprios agentes:

1. **Defina o seu conjunto de dados de referência**: escreva 5 a 10 casos de teste com as palavras-chave esperadas.
2. **Escreva o seu prompt de sistema**: as instruções do agente que pretende testar.
3. **Execute a avaliação**: obtenha as pontuações de referência.
4. **Itere**: ajuste o prompt, volte a executar e compare.
5. **Defina um limiar**: por exemplo, «não publicar se a pontuação combinada for inferior a 0,75».

---

### Exercício 6 - Ligação ao padrão do Editor da Zava

Reveja o agente Editor do Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Este é o **mesmo conceito** do LLM como juiz da Parte 8, mas integrado no pipeline de produção em vez de num conjunto de testes offline. Ambos os padrões:

- Utilizam resultados JSON estruturados do modelo.
- Aplicam critérios de qualidade definidos no prompt de sistema.
- Tomam uma decisão de aprovação/ou reprovação.

**A diferença:** O Editor é executado em produção (em cada pedido). A estrutura de avaliação é executada durante o desenvolvimento (antes da publicação).

---

## Principais conclusões

| Conceito | Conclusão |
|---------|----------|
| **Conjuntos de dados de referência** | Prepare os casos de teste desde o início; são os seus testes de regressão para IA |
| **Verificações baseadas em regras** | Rápidas, determinísticas e capazes de detetar falhas óbvias (comprimento, palavras-chave, formato) |
| **LLM como juiz** | Pontuação qualitativa diferenciada com o mesmo modelo local |
| **Comparação de prompts** | Execute várias variantes com o mesmo conjunto de testes para escolher a melhor |
| **Vantagem da execução no dispositivo** | Todas as avaliações são executadas localmente: sem custos de API, sem limites de taxa e sem os dados saírem do seu computador |
| **Avaliar antes de publicar** | Defina limiares de qualidade e condicione as publicações às pontuações da avaliação |

---

## Próximos passos

- **Aumente a escala**: Adicione mais casos de teste e categorias ao seu conjunto de dados de referência.
- **Automatize**: Integre a avaliação no seu pipeline de/CI/CD.
- **Juízes avançados**: Utilize um modelo maior como juiz enquanto testa os resultados de um modelo mais pequeno.
- **Acompanhe ao longo do tempo**: Guarde os resultados da avaliação para os comparar entre versões dos prompts e dos modelos.

---

## Próximo laboratório

Continue para a [Parte 9: Transcrição de voz com Whisper](part9-whisper-voice-transcription.md) para explorar a conversão de voz em texto no dispositivo com o SDK do Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->