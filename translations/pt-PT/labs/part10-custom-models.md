![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 10: Utilizar modelos personalizados ou do Hugging Face com o Foundry Local

> **Objetivo:** Explore como compilar um modelo compatível do Hugging Face para o formato ONNX, registá-lo no Foundry Local e utilizar a CLI e uma API compatível com OpenAI.

## Descrição geral

O Foundry Local inclui um catálogo de modelos pré-compilados, mas não está limitado a essa lista. Alguns modelos de linguagem disponíveis no [Hugging Face](https://huggingface.co/) ou armazenados localmente em PyTorch / no formato Safetensors podem ser convertidos num modelo compatível com ONNX Runtime GenAI. O suporte depende da arquitetura do modelo, das ferramentas de conversão e do hardware de destino.

Os exercícios abaixo exploram o **ONNX Runtime GenAI Model Builder**. A Microsoft também documenta o [Olive para compilação de modelos](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) e recomenda que consulte as receitas específicas dos modelos mais recentes. Os comandos de conversão e as arquiteturas suportadas podem mudar entre versões.

Este laboratório utiliza **Qwen/Qwen3-0.6B** do Hugging Face como exemplo. O exemplo requer a transferência de um modelo e não foi revalidado com todas as versões atuais do model builder. Se a conversão falhar, consulte o [guia de compilação do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) e a receita do modelo antes de continuar.

---

## Objetivos de aprendizagem

No final deste laboratório, será capaz de:

- Explicar por que razão a compilação de modelos personalizados é útil e em que situações poderá ser necessária
- Instalar o model builder do ONNX Runtime GenAI
- Compilar um modelo do Hugging Face para o formato ONNX otimizado com um único comando
- Compreender os principais parâmetros de compilação (fornecedor de execução, precisão)
- Criar metadados de modelo para deteção da cache do SDK
- Registar um modelo compilado compatível através da CLI do Foundry Local
- Executar inferências com o modelo personalizado através da CLI, da API REST e do SDK do OpenAI

---

## Pré-requisitos

| Requisito | Detalhes |
|-------------|---------|
| **CLI do Foundry Local** | Instalada e disponível no `PATH` ([Parte 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Intervalo de versões do Python suportado pelo workshop; o builder também tem os seus próprios requisitos de versão |
| **pip** | Gestor de pacotes do Python |
| **Espaço em disco** | Pelo menos 5 GB livres para os ficheiros do modelo de origem e do modelo compilado |
| **Conta do Hugging Face** | Alguns modelos requerem que aceite uma licença antes de os transferir. O Qwen3-0.6B utiliza a licença Apache 2.0 e está disponível gratuitamente. |

---

## Configuração do ambiente

A compilação de modelos requer vários pacotes Python de grandes dimensões (PyTorch, ONNX Runtime GenAI, Transformers). Crie um ambiente virtual dedicado para evitar que estes interfiram com o Python do sistema ou com outros projetos.

```bash
# From the repository root
python -m venv .venv
```

Ative o ambiente:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Atualize o pip para evitar problemas na resolução de dependências:

```bash
python -m pip install --upgrade pip
```

> **Sugestão:** Se já tiver um `.venv` de laboratórios anteriores, pode reutilizá-lo. Certifique-se apenas de que está ativado antes de continuar.

---

## Conceito: o processo de compilação

O Foundry Local requer modelos no formato ONNX com configuração do ONNX Runtime GenAI. A maioria dos modelos de código aberto no Hugging Face é distribuída como pesos PyTorch ou Safetensors, pelo que é necessário convertê-los.

![Processo de compilação de modelos personalizados](../../../images/custom-model-pipeline.svg)

### O que faz o Model Builder?

1. **Transfere** o modelo de origem do Hugging Face (ou lê-o a partir de um caminho local).
2. **Converte** os pesos PyTorch / ou Safetensors para o formato ONNX.
3. **Quantiza** o modelo para uma precisão inferior (por exemplo, int4) para reduzir a utilização de memória e melhorar o débito.
4. **Gera** a configuração do ONNX Runtime GenAI (`genai_config.json`), o modelo de conversação (`chat_template.jinja`)e todos os ficheiros do tokenizador, para que o Foundry Local possa carregar e servir o modelo.

### ONNX Runtime GenAI Model Builder e Microsoft Olive

Poderá encontrar referências ao **Microsoft Olive** como ferramenta alternativa para otimizar modelos. Ambas as ferramentas podem produzir modelos ONNX, mas têm finalidades e compromissos diferentes:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Pacote** | `onnxruntime-genai` | `olive-ai` |
| **Finalidade principal** | Converter e quantizar modelos de IA generativa para inferência com ONNX Runtime GenAI | Estrutura de otimização de modelos de ponta a ponta que suporta vários backends e destinos de hardware |
| **Facilidade de utilização** | Comando único — conversão e quantização numa só etapa | Baseado em fluxos de trabalho — pipelines configuráveis com várias passagens em YAML/JSON |
| **Formato de saída** | Formato ONNX Runtime GenAI | ONNX genérico, ONNX Runtime GenAI ou outros formatos, consoante o fluxo de trabalho |
| **Destinos de hardware** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN e outros |
| **Opções de quantização** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, além de otimizações do grafo e afinação por camada |
| **Âmbito dos modelos** | Modelos de IA generativa (LLM, SLM) | Qualquer modelo convertível para ONNX (visão, PLN, áudio, multimodal) |
| **Mais indicado para** | Compilação rápida de um único modelo para inferência local | Pipelines de produção que requerem controlo detalhado da otimização |
| **Dimensão das dependências** | Moderada (PyTorch, Transformers, ONNX Runtime) | Maior (inclui a estrutura Olive e extras opcionais por fluxo de trabalho) |
| **Integração com o Foundry Local** | Requer recursos compatíveis e registo | Depende da receita e do formato de saída selecionados |

> **Nota:** A saída do Model Builder e o suporte de hardware variam consoante a versão e o modelo. O atual [guia de compilação do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) utiliza o Olive; consulte-o, bem como a [documentação do Olive](https://microsoft.github.io/Olive/) para obter um processo de conversão atualizado. O repositório de receitas ligado no guia de compilação não estava disponível quando foi consultado.

> **Nota:** A conversão do Qwen3 e o respetivo registo neste laboratório não foram revalidados de ponta a ponta com as ferramentas atuais. Se falharem, utilize o guia de compilação atual do Foundry Local e a receita aí suportada.

---

## Exercícios do laboratório

### Exercício 1: Instalar o ONNX Runtime GenAI Model Builder

Instale o pacote ONNX Runtime GenAI, que inclui a ferramenta model builder:

```bash
pip install onnxruntime-genai
```

Verifique a instalação confirmando que o model builder está disponível:

```bash
python -m onnxruntime_genai.models.builder --help
```

Deverá ver a ajuda, com parâmetros como `-m` (nome do modelo), `-o` (caminho de saída), `-p` (precisão)e `-e` (fornecedor de execução).

> **Nota:** O model builder depende do PyTorch, Transformers, ONNX IR e de outros pacotes. É possível que apenas o pacote `onnxruntime-genai` não instale estas dependências do builder. Se o comando de ajuda indicar que falta um módulo, instale as dependências necessárias a partir da origem de pacotes aprovada e tente novamente.

Transfira modelos apenas de fontes fidedignas e verifique as respetivas licenças. A opção `hf_remote=true` do builder permite executar código fornecido pelo modelo; deixe-a desativada, a menos que tenha analisado e considere fiável esse código. Consulte a [documentação do builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Exercício 2: Compilar o Qwen3-0.6B para CPU

Execute o seguinte comando para transferir o modelo Qwen3-0.6B do Hugging Face e compilá-lo para inferência em CPU com quantização int4:

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### Função de cada parâmetro

| Parâmetro | Finalidade | Valor utilizado |
|-----------|---------|------------|
| `-m` | O ID do modelo no Hugging Face ou o caminho para um diretório local | `Qwen/Qwen3-0.6B` |
| `-o` | Diretório onde será guardado o modelo ONNX compilado | `models/qwen3` |
| `-p` | Precisão de quantização aplicada durante a compilação | `int4` |
| `-e` | Fornecedor de execução do ONNX Runtime (hardware de destino) | `cpu` |
| `--extra_options hf_token=false` | Ignora a autenticação do Hugging Face (adequado para modelos públicos) | `hf_token=false` |

O tempo de compilação e a utilização de memória dependem do hardware, do modelo e da versão do builder.

Quando o comando terminar, deverá ver um diretório `models/qwen3` que contém os ficheiros do modelo compilado. Verifique a saída:

```bash
ls models/qwen3
```

Verifique se existem `genai_config.json`, recursos do modelo ONNX e configuração do tokenizador. Os nomes e ficheiros de suporte podem variar consoante o modelo e a versão do builder.

---

### Exercício 3: Compilar para GPU (Opcional)

Se tiver uma GPU NVIDIA com suporte CUDA, pode compilar uma variante otimizada para GPU, para obter inferências mais rápidas:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Nota:** A compilação para GPU requer `onnxruntime-gpu` e uma instalação funcional do CUDA. Se estes elementos não estiverem presentes, o model builder apresentará um erro. Pode ignorar este exercício e continuar com a variante para CPU.

#### Referência de compilação específica para cada hardware

| Destino | Fornecedor de execução (`-e`) | Precisão recomendada (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU NVIDIA | `cuda` | `fp16` ou `int4` |
| DirectML (GPU Windows) | `dml` | `fp16` ou `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Compromissos entre níveis de precisão

| Precisão | Tamanho | Considerações |
|-----------|------|----------------|
| `fp32` | Maior | Referência de base; compare no seu hardware |
| `fp16` | Mais pequeno do que fp32 | Frequentemente adequado para hardware GPU compatível |
| `int8` | Pesos mais pequenos | Avalie a qualidade e a velocidade do seu modelo |
| `int4` | Pesos mais pequenos | Avalie a qualidade e a velocidade do seu modelo |

A quantização pode afetar de forma diferente a qualidade e o desempenho consoante os modelos e dispositivos. Avalie as opções suportadas pelo modelo e pelo fornecedor de execução.

Para configurações CUDA compatíveis, o builder também disponibiliza `--extra_options use_cuda_bf16=true` para tipos de entrada e saída BF16. Consulte a [referência do builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) para conhecer as restrições dos modelos e das versões; BF16 não é um substituto universal dos valores `-p` indicados acima.

---

### Exercício 4: Inspecionar a configuração do modelo

O diretório compilado deverá incluir `genai_config.json` e os ficheiros do tokenizador e do modelo de conversação. Os ficheiros exatos e o formato do modelo de conversação dependem do modelo e da ferramenta de conversão. Consulte o [guia de compilação atual](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) se a saída for diferente.

#### Passo 1: Inspecionar a saída compilada

Apresente o conteúdo do diretório do modelo compilado:

```bash
ls models/qwen3
```

Verifique se existem os recursos ONNX gerados, `genai_config.json`e os ficheiros do tokenizador. Poderá não existir um ficheiro separado para o modelo de conversação.

#### Passo 2: Criar metadados para deteção da cache do SDK

O guia de compilação atual utiliza um ficheiro `inference_model.json` para atribuir um nome a um modelo compilado para deteção da cache do SDK. Crie um script Python com o nome `generate_model_metadata.py` **na raiz do repositório**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

Execute o script a partir da raiz do repositório:

```bash
python generate_model_metadata.py
```

O `Name` identifica o modelo compilado para o exemplo de cache do SDK. O registo da CLI no Exercício 6 também utiliza este nome exclusivo para evitar confundi-lo com o modelo `qwen3-0.6b` do catálogo.

#### Passo 3: Verificar a configuração

Abra `models/qwen3/inference_model.json` e confirme que contém o campo `Name` . Os ficheiros do tokenizador e do modelo de conversação são separados destes metadados.

---

### Exercício 5: Verificar a estrutura do diretório do modelo

O model builder coloca todos os ficheiros compilados diretamente no diretório de saída especificado. Verifique se a estrutura final está correta:

```bash
ls models/qwen3
```

O diretório poderá conter ficheiros como estes; os nomes e recursos de suporte dependem do builder e do modelo:

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

A CLI requer um diretório compatível que contenha `genai_config.json` e os respetivos recursos do modelo.

---

### Exercício 6: Registar o modelo na CLI

Registe a pasta compilada com um ID de modelo distinto. O registo faz referência aos ficheiros existentes; não os copia para a cache:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Inspecione o modelo registado:

```bash
foundry model info qwen3-workshop:1
```

Mantenha o diretório compilado no local enquanto o registo estiver a ser utilizado. `foundry cache cd` altera o diretório da cache; não regista um modelo.

---

### Exercício 7: Executar o modelo personalizado com a CLI

Inicie uma sessão de chat interativa com o ID do modelo que registou:

```bash
foundry run qwen3-workshop:1 --verbose
```

A opção `--verbose` mostra informações de diagnóstico adicionais, úteis ao testar um modelo personalizado pela primeira vez. Se o modelo carregar com êxito, verá uma linha de comandos interativa. Experimente algumas mensagens:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Escreva `exit` ou prima `Ctrl+C` para terminar a sessão.

> **Resolução de problemas:** Se o modelo não carregar, verifique o seguinte:
> - O ficheiro `genai_config.json` foi gerado pelo model builder.
> - A pasta compilada continua no caminho passado a `foundry model register`.
> - Os ficheiros do modelo ONNX estão no diretório correto.
> - Tem RAM disponível suficiente para o modelo, o runtime e o fornecedor de execução selecionado.
> - Se o modelo emitir etiquetas `<think>...</think>` consulte a documentação específica do modelo e o respetivo modelo de chat para verificar as definições de raciocínio suportadas.

---

### Exercício 8: Consultar o modelo personalizado através da API REST

Se saiu da sessão interativa no Exercício 7, o modelo poderá já não estar carregado. Inicie o serviço Foundry Local e carregue primeiro o modelo:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Verifique em que porta o serviço está a ser executado:

```bash
foundry server status
```

Em seguida, envie um pedido (substitua `5273` pela porta efetiva, se for diferente):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Nota para Windows:** O comando `curl` acima usa sintaxe bash. No Windows, use antes o cmdlet `Invoke-RestMethod` do PowerShell abaixo.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### Exercício 9: Usar o modelo personalizado com o OpenAI SDK

Pode ligar-se ao seu modelo personalizado usando exatamente o mesmo código do OpenAI SDK que usou para os modelos integrados (consulte a [Parte 3](part3-sdk-and-apis.md)). A única diferença é o nome do modelo.

Em cada exemplo, substitua `5273` pela porta indicada por `foundry server status` no Exercício 8. Mantenha o serviço em execução e o modelo registado carregado enquanto faz o pedido.

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **Ponto essencial:** Os modelos registados compatíveis usam a mesma API local. Cada modelo pode suportar funcionalidades e parâmetros de pedido diferentes.

---

### Exercício 10: Testar o modelo personalizado com o Foundry Local SDK

O registo pela CLI e um catálogo de modelos gerido pelo SDK são formas distintas de encontrar um modelo personalizado. Para explorar a inferência gerida pelo SDK, use os exemplos de Python, JavaScript ou C# no [guia de compilação atual](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Defina o diretório da cache de modelos do SDK como o diretório **principal** do diretório do modelo compilado, escolha `qwen3-workshop:1` entre os modelos em cache e descarregue-o após a utilização. Os exemplos do guia usam um nome e um caminho de modelo diferentes, pelo que deve adaptar ambos a este exercício. A descoberta da cache do SDK e a conversão do Qwen3 não foram novamente validadas de ponta a ponta para este workshop.

---

## Escolher um modelo para compilar

O Qwen3-0.6B é usado como exemplo de referência neste laboratório porque é pequeno, rápido de compilar e está disponível gratuitamente sob a licença Apache 2.0. No entanto, pode compilar muitos outros modelos. Eis algumas sugestões:

| Modelo | ID do Hugging Face | Parâmetros | Licença | Notas |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0,6 mil milhões | Apache 2.0 | Muito pequeno, compilação rápida, adequado para testes |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1,7 mil milhões | Apache 2.0 | Melhor qualidade, ainda rápido de compilar |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4 mil milhões | Apache 2.0 | Boa qualidade, requer mais RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1 milhar de milhões | Llama 3.2 | Requer aceitação da licença no Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7 mil milhões | Apache 2.0 | Alta qualidade, transferência maior e compilação mais demorada |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3,8 mil milhões | MIT | Já consta do catálogo do Foundry Local (útil para comparação) |

> **Lembrete sobre licenças:** Verifique sempre a licença do modelo no Hugging Face antes de o utilizar. Alguns modelos (como o Llama) exigem que aceite um contrato de licença e se autentique com `huggingface-cli login` antes de os transferir.

---

## Conceitos: quando usar modelos personalizados

| Cenário | Porquê compilar o seu próprio modelo? |
|----------|----------------------|
| **Um modelo de que precisa não consta do catálogo** | O catálogo do Foundry Local é sujeito a curadoria. Se o modelo pretendido não estiver listado, compile-o. |
| **Modelos ajustados** | Se ajustou um modelo com dados específicos de um domínio, precisa de compilar os seus próprios pesos. |
| **Requisitos específicos de quantização** | Poderá pretender uma precisão ou estratégia de quantização diferente da predefinida no catálogo. |
| **Lançamentos mais recentes de modelos** | Quando um novo modelo é lançado no Hugging Face, pode ainda não constar do catálogo do Foundry Local. Compilá-lo permite-lhe aceder ao modelo de imediato. |
| **Investigação e experimentação** | Experimentar localmente diferentes arquiteturas, tamanhos ou configurações de modelos antes de escolher uma opção para produção. |

---

## Resumo

Neste laboratório aprendeu a:

| Passo | O que fez |
|------|-------------|
| 1 | Instalou o model builder do ONNX Runtime GenAI |
| 2 | Compilou `Qwen/Qwen3-0.6B` do Hugging Face para um modelo ONNX otimizado |
| 3 | Criou metadados do modelo para descoberta na cache do SDK |
| 4 | Registou o modelo compilado através da CLI |
| 5 | Executou um chat interativo com o modelo personalizado através da CLI |
| 6 | Consultou o modelo através da API REST compatível com OpenAI |
| 7 | Estabeleceu ligação a partir de Python, JavaScript e C# usando o OpenAI SDK |
| 8 | Explorou os exemplos atuais do SDK para modelos personalizados |

Os modelos compatíveis requerem uma arquitetura suportada, recursos do ONNX Runtime GenAI e uma configuração adequada. A API compatível com OpenAI permite aos clientes usar um modelo registado através do serviço local.

---

## Pontos principais

| Conceito | Detalhe |
|---------|--------|
| Model Builder do ONNX Runtime GenAI | Converte modelos do Hugging Face para o formato ONNX com quantização num único comando |
| Formato ONNX | O Foundry Local requer modelos ONNX com configuração do ONNX Runtime GenAI |
| Modelos de chat | O tokenizador e o modelo de chat do modelo descrevem como formatar os prompts |
| Hardware de destino | Compile para CPU, GPU NVIDIA (CUDA), DirectML (GPU no Windows)ou WebGPU, consoante o seu hardware |
| Quantização | Uma precisão mais baixa (int4) reduz o tamanho e aumenta a velocidade, à custa de alguma exatidão; fp16 mantém uma qualidade elevada em GPU |
| Compatibilidade da API | Os modelos personalizados usam a mesma API compatível com OpenAI que os modelos integrados |
| Foundry Local SDK | Configure a cache ou o catálogo local do SDK para descobrir um modelo personalizado |

---

## Leitura adicional

| Recurso | Ligação |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Guia de modelos personalizados do Foundry Local | [Compilar modelos para o Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Família de modelos Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Documentação do Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Próximos passos

Prossiga para a [Parte 11: Chamada de ferramentas com modelos locais](part11-tool-calling.md) para aprender a permitir que os seus modelos locais chamem funções externas.

[← Parte 9: Transcrição de voz com Whisper](part9-whisper-voice-transcription.md) | [Parte 11: Chamada de ferramentas →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->