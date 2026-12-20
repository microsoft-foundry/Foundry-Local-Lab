# Parte 1: Introdução ao Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## O que é o Foundry Local?

[Foundry Local](https://foundrylocal.ai) permite executar modelos de IA **diretamente no seu computador**, sem uma subscrição do Azure. É necessária uma ligação à Internet para as transferências iniciais do modelo e do fornecedor de execução; após a configuração, a inferência é executada localmente. O Foundry Local:

- **Transfere e executa modelos localmente** com otimização automática para o hardware (GPU, CPU ou NPU)
- **Disponibiliza uma API compatível com OpenAI** para que possa utilizar SDKs e ferramentas familiares
- **Não requer uma subscrição do Azure** nem registo — basta instalar e começar a desenvolver

Pense nisto como ter uma IA privada que funciona inteiramente na sua máquina.

## Objetivos de aprendizagem

No final deste laboratório, será capaz de:

- Instalar a CLI do Foundry Local no seu sistema operativo
- Compreender o que são aliases de modelos e como funcionam
- Transferir e executar o seu primeiro modelo de IA local
- Enviar uma mensagem de chat para um modelo local a partir da linha de comandos
- Compreender a diferença entre modelos de IA locais e alojados na cloud

---

## Pré-requisitos

### Requisitos do sistema

| Requisito | Mínimo | Recomendado |
|-------------|---------|-------------|
| **RAM** | Varia consoante o modelo | 8 GB ou mais para os exemplos do workshop |
| **Espaço em disco** | Varia consoante o modelo e o fornecedor de execução | 10 GB de espaço livre para as transferências do workshop |
| **CPU / GPU / NPU** | Um dispositivo e um fornecedor de execução compatíveis | Consulte as [recomendações de hardware](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) para o seu dispositivo |
| **SO** | Windows, macOS em Apple silicon ou Linux compatível | Consulte as [informações sobre plataformas](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Nota:** Um alias seleciona uma variante disponível para o seu hardware. Os fornecedores de execução de CPU, GPU e NPU disponíveis dependem do dispositivo, dos controladores e do modelo.

### Instalar a CLI do Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Consulte as [versões do Foundry Local](https://github.com/microsoft/Foundry-Local/releases) para ver os pacotes Linux disponíveis e os requisitos da plataforma.

Verifique a instalação:
```bash
foundry --version
```

---

## Exercícios do laboratório

### Exercício 1: Explorar os modelos disponíveis

O Foundry Local inclui um catálogo de modelos open source pré-otimizados. Apresente a lista:

```bash
foundry model list
```

O catálogo inclui modelos de chat, como `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` e `qwen3-0.6b`, e modelos de voz, como `whisper-base` e `whisper-large-v3-turbo`. A disponibilidade, o tamanho da transferência e as funcionalidades suportadas variam consoante a variante do modelo. Utilize `foundry model info <alias>` e `foundry model list --variants` para inspecionar o catálogo atual.

> **O que é um alias de modelo?** Um alias, como `phi-3.5-mini` é um nome curto para um modelo. O Foundry Local seleciona uma variante disponível para o seu hardware; especifique um ID de variante se precisar de um dispositivo específico.

### Exercício 2: Executar o seu primeiro modelo

Transfira um modelo e comece a conversar com ele de forma interativa:

```bash
foundry run phi-3.5-mini
```

Na primeira vez que executar este comando, o Foundry Local irá:
1. Detetar o seu hardware
2. Transferir a variante de modelo ideal (pode demorar alguns minutos)
3. Carregar o modelo para a memória
4. Iniciar uma sessão de chat interativa

Experimente fazer-lhe algumas perguntas:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Escreva `exit` ou prima `Ctrl+C` para sair.

### Exercício 3: Pré-transferir um modelo

Se pretender transferir um modelo sem iniciar um chat:

```bash
foundry model download phi-3.5-mini
```

Verifique que modelos já estão transferidos para a sua máquina:

```bash
foundry cache list
```

### Exercício 4: Compreender a arquitetura

O SDK pode executar inferência na sua aplicação ou disponibilizar um **serviço HTTP local** com uma API REST compatível com OpenAI. Para os exemplos baseados em serviços deste workshop:

1. Inicie o serviço local quando o seu cliente precisar de acesso HTTP.
2. Descubra o respetivo ponto de acesso em vez de presumir uma porta. Utilize `foundry server status` para o serviço da CLI ou as informações sobre o ponto de acesso do SDK para um serviço gerido pelo SDK.
3. Utilize uma biblioteca cliente compatível para enviar pedidos para esse ponto de acesso.

![Arquitetura do Foundry Local](../../../translated_images/pt-PT/part1-architecture.f6887b84d23f9e1d.webp)

> **Importante:** Um serviço local pode utilizar uma porta dinâmica ou uma porta configurada. Verifique o ponto de acesso atual antes de enviar pedidos; não presuma que uma porta de exemplo corresponde à da sua máquina.

---

## Principais conclusões

| Conceito | O que aprendeu |
|---------|------------------|
| IA no dispositivo | A inferência é executada no seu dispositivo; as transferências iniciais do modelo e do fornecedor requerem acesso à Internet |
| Aliases de modelos | Os aliases, como `phi-3.5-mini` selecionam automaticamente a melhor variante para o seu hardware |
| Portas do serviço | Verifique o ponto de acesso do serviço em vez de presumir uma porta |
| CLI e SDK | Utilize a CLI (`foundry run`) ou o SDK; o serviço HTTP do SDK é opcional |

---

## Próximos passos

Avance para [Parte 2: Análise aprofundada do SDK do Foundry Local](part2-foundry-local-sdk.md) para dominar a API do SDK para gerir modelos, serviços e armazenamento em cache através de programação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->