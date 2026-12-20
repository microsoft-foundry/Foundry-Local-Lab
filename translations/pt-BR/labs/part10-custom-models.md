![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 10: Usando modelos personalizados ou do Hugging Face com o Foundry Local

> **Objetivo:** Explore como compilar um modelo compatível do Hugging Face para o formato ONNX, registrá-lo no Foundry Local e usar a CLI e uma API compatível com OpenAI.

## Visão geral

O Foundry Local vem com um catálogo de modelos pré-compilados, mas você não está limitado a essa lista. Alguns modelos de linguagem disponíveis no [Hugging Face](https://huggingface.co/) ou armazenados localmente como pesos do PyTorch / no formato Safetensors podem ser convertidos em um modelo compatível com o ONNX Runtime GenAI. O suporte depende da arquitetura do modelo, das ferramentas de conversão e do hardware de destino.

Os exercícios abaixo exploram o **ONNX Runtime GenAI Model Builder**. A Microsoft também documenta o [Olive para compilação de modelos](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) e recomenda consultar as receitas específicas para cada modelo. Os comandos de conversão e as arquiteturas compatíveis podem mudar entre versões.

Este laboratório usa **Qwen/Qwen3-0.6B** do Hugging Face como exemplo. O exemplo requer o download de um modelo e não foi revalidado com todas as versões atuais do model builder. Se a conversão falhar, consulte o guia atual de [compilação do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) e a receita do modelo antes de continuar.

---

## Objetivos de aprendizagem

Ao final deste laboratório, você será capaz de:

- Explicar por que a compilação de modelos personalizados é útil e quando você pode precisar dela
- Instalar o ONNX Runtime GenAI model builder
- Compilar um modelo do Hugging Face para o formato ONNX otimizado com um único comando
- Entender os principais parâmetros de compilação (provedor de execução, precisão)
- Criar metadados de modelo para a descoberta pelo cache do SDK
- Registrar um modelo compilado compatível usando a CLI do Foundry Local
- Executar inferências com o modelo personalizado usando a CLI, a API REST e o SDK da OpenAI

---

## Pré-requisitos

| Requisito | Detalhes |
|-------------|---------|
| **CLI do Foundry Local** | Instalada e disponível em seu `PATH` ([Parte 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Intervalo de versões do Python compatível com o workshop; o builder também tem seus próprios requisitos de versão |
| **pip** | Gerenciador de pacotes do Python |
| **Espaço em disco** | Pelo menos 5 GB livres para os arquivos do modelo de origem e do modelo compilado |
| **Conta do Hugging Face** | Alguns modelos exigem que você aceite uma licença antes de baixá-los. O Qwen3-0.6B usa a licença Apache 2.0 e está disponível gratuitamente. |

---

## Configuração do ambiente

A compilação de modelos requer vários pacotes Python grandes (PyTorch, ONNX Runtime GenAI, Transformers). Crie um ambiente virtual dedicado para evitar que esses pacotes interfiram no Python do sistema ou em outros projetos.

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

> **Dica:** Se você já tiver um `.venv` de laboratórios anteriores, poderá reutilizá-lo. Basta ativá-lo antes de continuar.

---

## Conceito: o pipeline de compilação

O Foundry Local requer modelos no formato ONNX com configuração do ONNX Runtime GenAI. A maioria dos modelos de código aberto no Hugging Face é distribuída como pesos PyTorch ou Safetensors, portanto é necessária uma etapa de conversão.

![Pipeline de compilação de modelos personalizados](../../../images/custom-model-pipeline.svg)

### O que o Model Builder faz?

1. **Baixa** o modelo de origem do Hugging Face (ou o lê de um caminho local).
2. **Converte** os pesos PyTorch / ou Safetensors para o formato ONNX.
3. **Quantiza** o modelo para uma precisão menor (por exemplo, int4) para reduzir o uso de memória e melhorar a taxa de transferência.
4. **Gera** a configuração do ONNX Runtime GenAI (`genai_config.json`), o modelo de chat (`chat_template.jinja`)e todos os arquivos do tokenizador para que o Foundry Local possa carregar e disponibilizar o modelo.

### ONNX Runtime GenAI Model Builder versus Microsoft Olive

Você pode encontrar referências ao **Microsoft Olive** como uma ferramenta alternativa para otimização de modelos. Ambas as ferramentas podem produzir modelos ONNX, mas têm finalidades diferentes e compensações distintas:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Pacote** | `onnxruntime-genai` | `olive-ai` |
| **Finalidade principal** | Converter e quantizar modelos de IA generativa para inferência com ONNX Runtime GenAI | Estrutura de otimização de modelos de ponta a ponta, compatível com muitos back-ends e destinos de hardware |
| **Facilidade de uso** | Um único comando — conversão e quantização em uma etapa | Baseado em fluxo de trabalho — pipelines configuráveis de várias etapas com YAML/JSON |
| **Formato de saída** | Formato ONNX Runtime GenAI | ONNX genérico, ONNX Runtime GenAI ou outros formatos, dependendo do fluxo de trabalho |
| **Destinos de hardware** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN e outros |
| **Opções de quantização** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, além de otimizações de grafo e ajustes por camada |
| **Escopo dos modelos** | Modelos de IA generativa (LLMs, SLMs) | Qualquer modelo conversível para ONNX (visão, NLP, áudio, multimodal) |
| **Ideal para** | Compilação rápida de um único modelo para inferência local | Pipelines de produção que precisam de controle detalhado da otimização |
| **Conjunto de dependências** | Moderado (PyTorch, Transformers, ONNX Runtime) | Maior (adiciona a estrutura Olive e extras opcionais por fluxo de trabalho) |
| **Integração com o Foundry Local** | Requer ativos compatíveis e registro | Depende da receita selecionada e do formato de saída |

> **Observação:** A saída do Model Builder e o suporte de hardware variam conforme a versão e o modelo. O guia atual de [compilação do Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) usa Olive; consulte-o e a [documentação do Olive](https://microsoft.github.io/Olive/) para obter um processo de conversão atualizado. O repositório de receitas vinculado no guia de compilação estava indisponível quando foi consultado.

> **Observação:** A conversão do Qwen3 e o registro subsequente neste laboratório não foram revalidados de ponta a ponta com as ferramentas atuais. Se falharem, use o guia atual de compilação do Foundry Local e a receita compatível indicada nele.

---

## Exercícios do laboratório

### Exercício 1: instalar o ONNX Runtime GenAI Model Builder

Instale o pacote ONNX Runtime GenAI, que inclui a ferramenta model builder:

```bash
pip install onnxruntime-genai
```

Verifique a instalação confirmando que o model builder está disponível:

```bash
python -m onnxruntime_genai.models.builder --help
```

Você deverá ver uma saída de ajuda listando parâmetros como `-m` (nome do modelo), `-o` (caminho de saída), `-p` (precisão)e `-e` (provedor de execução).

> **Observação:** O Model Builder depende do PyTorch, Transformers, ONNX IR e outros pacotes. Talvez o próprio pacote `onnxruntime-genai` não instale essas dependências do builder. Se o comando de ajuda informar que falta um módulo, instale as dependências necessárias da fonte de pacotes aprovada e tente novamente.

Baixe modelos somente de fontes confiáveis e verifique as licenças. A opção `hf_remote=true` do builder permite a execução de código fornecido pelo modelo; deixe-a desativada, a menos que tenha revisado e confie nesse código. Consulte a [documentação do builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Exercício 2: compilar o Qwen3-0.6B para CPU

Execute o comando a seguir para baixar o modelo Qwen3-0.6B do Hugging Face e compilá-lo para inferência na CPU com quantização int4:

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

#### O que cada parâmetro faz

| Parâmetro | Finalidade | Valor usado |
|-----------|---------|------------|
| `-m` | O ID do modelo no Hugging Face ou o caminho para um diretório local | `Qwen/Qwen3-0.6B` |
| `-o` | Diretório onde o modelo ONNX compilado será salvo | `models/qwen3` |
| `-p` | Precisão da quantização aplicada durante a compilação | `int4` |
| `-e` | Provedor de execução do ONNX Runtime (hardware de destino) | `cpu` |
| `--extra_options hf_token=false` | Ignora a autenticação do Hugging Face (adequado para modelos públicos) | `hf_token=false` |

O tempo de compilação e o uso de memória dependem do hardware, do modelo e da versão do builder.

Quando o comando terminar, você deverá ver um diretório `models/qwen3` contendo os arquivos do modelo compilado. Verifique a saída:

```bash
ls models/qwen3
```

Verifique se há `genai_config.json`, ativos do modelo ONNX e configuração do tokenizador. Os nomes e arquivos de suporte podem variar conforme o modelo e a versão do builder.

---

### Exercício 3: compilar para GPU (Opcional)

Se você tiver uma GPU NVIDIA com suporte a CUDA, poderá compilar uma variante otimizada para GPU para obter inferências mais rápidas:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Observação:** A compilação para GPU requer `onnxruntime-gpu` e uma instalação funcional do CUDA. Se eles não estiverem disponíveis, o Model Builder informará um erro. Você pode pular este exercício e continuar com a variante para CPU.

#### Referência de compilação específica para hardware

| Destino | Provedor de execução (`-e`) | Precisão recomendada (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU NVIDIA | `cuda` | `fp16` ou `int4` |
| DirectML (GPU do Windows) | `dml` | `fp16` ou `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Compensações entre precisões

| Precisão | Tamanho | Considerações |
|-----------|------|----------------|
| `fp32` | Maior | Referência; compare no seu hardware |
| `fp16` | Menor que fp32 | Geralmente adequada para hardware de GPU compatível |
| `int8` | Pesos menores | Avalie a qualidade e a velocidade para o seu modelo |
| `int4` | Pesos menores | Avalie a qualidade e a velocidade para o seu modelo |

A quantização pode afetar a qualidade e o desempenho de maneiras diferentes conforme o modelo e o dispositivo. Faça testes comparativos com as opções compatíveis com seu modelo e provedor de execução.

Para configurações CUDA compatíveis, o builder também oferece `--extra_options use_cuda_bf16=true` para tipos de entrada e saída BF16. Consulte a [referência do builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) para verificar as restrições de modelo e versão; BF16 não é uma substituição universal para os valores de `-p` acima.

---

### Exercício 4: inspecionar a configuração do modelo

O diretório compilado deve incluir `genai_config.json` e os arquivos do tokenizador e do modelo de chat. Os arquivos exatos e o formato do modelo dependem do modelo e da ferramenta de conversão. Consulte o [guia de compilação atual](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) se a saída for diferente.

#### Etapa 1: inspecionar a saída compilada

Liste o conteúdo do diretório do modelo compilado:

```bash
ls models/qwen3
```

Verifique se há ativos ONNX gerados, `genai_config.json`e arquivos do tokenizador. Talvez não haja um arquivo separado para o modelo de chat.

#### Etapa 2: criar metadados para a descoberta pelo cache do SDK

O guia de compilação atual usa um arquivo `inference_model.json` para nomear um modelo compilado para descoberta pelo cache do SDK. Crie um script Python chamado `generate_model_metadata.py` **na raiz do repositório**:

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

Execute o script na raiz do repositório:

```bash
python generate_model_metadata.py
```

O `Name` identifica o modelo compilado para o exemplo de cache do SDK. O registro da CLI no Exercício 6 também usa esse nome exclusivo para evitar confundi-lo com o modelo `qwen3-0.6b` do catálogo.

#### Etapa 3: verificar a configuração

Abra `models/qwen3/inference_model.json` e confirme que ele contém o campo `Name` . Os arquivos do tokenizador e do modelo de chat são separados desses metadados.

---

### Exercício 5: verificar a estrutura do diretório do modelo

O Model Builder coloca todos os arquivos compilados diretamente no diretório de saída especificado. Verifique se a estrutura final está correta:

```bash
ls models/qwen3
```

O diretório pode conter arquivos como estes; os nomes e ativos de suporte dependem do builder e do modelo:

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

A CLI requer um diretório compatível contendo `genai_config.json` e os ativos do modelo.

---

### Exercício 6: registrar o modelo com a CLI

Registre a pasta compilada usando um ID de modelo distinto. O registro aponta para os arquivos existentes; não os copia para o cache:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Inspecione o modelo registrado:

```bash
foundry model info qwen3-workshop:1
```

Mantenha o diretório compilado no lugar enquanto o registro estiver em uso. `foundry cache cd` altera o diretório do cache; não registra um modelo.

---

### Exercício 7: executar o modelo personalizado com a CLI

Inicie uma sessão de chat interativa com o ID do modelo que você registrou:

```bash
foundry run qwen3-workshop:1 --verbose
```

O `--verbose` sinalizador mostra informações adicionais de diagnóstico, úteis ao testar um modelo personalizado pela primeira vez. Se o modelo for carregado com sucesso, você verá um prompt interativo. Experimente algumas mensagens:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Digite `exit` ou pressione `Ctrl+C` para encerrar a sessão.

> **Solução de problemas:** Se o modelo não for carregado, verifique o seguinte:
> - O arquivo `genai_config.json` foi gerado pelo construtor de modelos.
> - A pasta compilada ainda está no caminho passado para `foundry model register`.
> - Os arquivos do modelo ONNX estão no diretório correto.
> - Há RAM disponível suficiente para o modelo, o runtime e o provedor de execução selecionado.
> - Se o modelo emitir `<think>...</think>` tags, consulte a documentação específica do modelo e o modelo de chat para verificar as configurações de raciocínio compatíveis.

---

### Exercício 8: Consultar o modelo personalizado pela API REST

Se você encerrou a sessão interativa no Exercício 7, talvez o modelo não esteja mais carregado. Inicie o serviço Foundry Local e carregue o modelo primeiro:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Verifique em qual porta o serviço está sendo executado:

```bash
foundry server status
```

Em seguida, envie uma solicitação (substitua `5273` pela porta real, caso seja diferente):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Observação para Windows:** O comando `curl` acima usa sintaxe do bash. No Windows, use o cmdlet do PowerShell `Invoke-RestMethod` a seguir.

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

### Exercício 9: Usar o modelo personalizado com o SDK do OpenAI

Você pode se conectar ao seu modelo personalizado usando exatamente o mesmo código do SDK do OpenAI que usou para os modelos internos (consulte [Parte 3](part3-sdk-and-apis.md)). A única diferença é o nome do modelo.

Em cada exemplo, substitua `5273` pela porta informada por `foundry server status` no Exercício 8. Mantenha o serviço em execução e o modelo registrado carregado enquanto faz a solicitação.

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

> **Ponto principal:** Modelos registrados compatíveis usam a mesma API local. Modelos individuais podem oferecer suporte a diferentes recursos e parâmetros de solicitação.

---

### Exercício 10: Testar o modelo personalizado com o SDK do Foundry Local

O registro pela CLI e um catálogo de modelos gerenciado pelo SDK são maneiras distintas de encontrar um modelo personalizado. Para explorar a inferência gerenciada pelo SDK, use os exemplos em Python, JavaScript ou C# # exemplos no [guia de compilação atual](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Defina o diretório de cache de modelos do SDK como o **diretório pai** do diretório do modelo compilado, escolha `qwen3-workshop:1` entre os modelos em cache e descarregue-o após o uso. Os exemplos do guia usam um nome e um caminho de modelo diferentes, então adapte ambos para este exercício. A descoberta pelo cache do SDK e a conversão do Qwen3 não foram revalidadas de ponta a ponta para este workshop.

---

## Escolhendo um modelo para compilar

O Qwen3-0.6B é usado como exemplo de referência neste laboratório porque é pequeno, rápido de compilar e disponibilizado gratuitamente sob a licença Apache 2.0. No entanto, você pode compilar muitos outros modelos. Veja algumas sugestões:

| Modelo | ID no Hugging Face | Parâmetros | Licença | Observações |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Muito pequeno, compilação rápida, bom para testes |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Melhor qualidade, ainda rápido de compilar |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Alta qualidade, requer mais RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | É necessário aceitar a licença no Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Alta qualidade, download maior e compilação mais demorada |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Já está no catálogo do Foundry Local (útil para comparação) |

> **Lembrete sobre licenças:** Sempre verifique a licença do modelo no Hugging Face antes de usá-lo. Alguns modelos (como o Llama) exigem que você aceite um contrato de licença e se autentique com `huggingface-cli login` antes de baixá-los.

---

## Conceitos: quando usar modelos personalizados

| Cenário | Por que compilar o seu próprio modelo? |
|----------|----------------------|
| **Um modelo de que você precisa não está no catálogo** | O catálogo do Foundry Local é selecionado. Se o modelo que você quer não estiver listado, compile-o você mesmo. |
| **Modelos ajustados** | Se você ajustou um modelo com dados específicos do domínio, precisa compilar seus próprios pesos. |
| **Requisitos específicos de quantização** | Talvez você queira uma estratégia de precisão ou quantização diferente do padrão do catálogo. |
| **Lançamentos de modelos mais recentes** | Quando um novo modelo é lançado no Hugging Face, talvez ele ainda não esteja no catálogo do Foundry Local. Compilá-lo por conta própria dá acesso imediato a ele. |
| **Pesquisa e experimentação** | Testar diferentes arquiteturas, tamanhos ou configurações de modelos localmente antes de optar por uma solução de produção. |

---

## Resumo

Neste laboratório, você aprendeu a:

| Etapa | O que você fez |
|------|-------------|
| 1 | Instalou o construtor de modelos ONNX Runtime GenAI |
| 2 | Compilou `Qwen/Qwen3-0.6B` do Hugging Face em um modelo ONNX otimizado |
| 3 | Criou metadados de modelo para descoberta pelo cache do SDK |
| 4 | Registrou o modelo compilado pela CLI |
| 5 | Executou um chat interativo com o modelo personalizado pela CLI |
| 6 | Consultou o modelo pela API REST compatível com o OpenAI |
| 7 | Conectou-se usando Python, JavaScript e C# com o SDK do OpenAI |
| 8 | Explorou os exemplos atuais do SDK para modelos personalizados |

Modelos compatíveis exigem uma arquitetura compatível, recursos do ONNX Runtime GenAI e configuração apropriada. A API compatível com o OpenAI permite que os clientes usem um modelo registrado por meio do serviço local.

---

## Principais conclusões

| Conceito | Detalhe |
|---------|--------|
| Construtor de modelos ONNX Runtime GenAI | Converte modelos do Hugging Face para o formato ONNX com quantização em um único comando |
| Formato ONNX | O Foundry Local requer modelos ONNX com configuração do ONNX Runtime GenAI |
| Modelos de chat | O tokenizador e o modelo de chat do modelo descrevem como formatar os prompts |
| Destinos de hardware | Compile para CPU, GPU NVIDIA (CUDA), DirectML (GPU do Windows)ou WebGPU, dependendo do seu hardware |
| Quantização | Menor precisão (int4) reduz o tamanho e melhora a velocidade, ao custo de alguma precisão; fp16 mantém alta qualidade em GPUs |
| Compatibilidade da API | Modelos personalizados usam a mesma API compatível com o OpenAI que os modelos internos |
| SDK do Foundry Local | Configure o cache ou o catálogo local do SDK para descobrir um modelo personalizado |

---

## Leitura complementar

| Recurso | Link |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Guia de modelos personalizados do Foundry Local | [Compilar modelos para o Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Família de modelos Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Documentação do Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Próximas etapas

Continue para [Parte 11: Chamada de ferramentas com modelos locais](part11-tool-calling.md) para aprender a habilitar seus modelos locais a chamar funções externas.

[← Parte 9: Transcrição de voz com Whisper](part9-whisper-voice-transcription.md) | [Parte 11: Chamada de ferramentas →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->