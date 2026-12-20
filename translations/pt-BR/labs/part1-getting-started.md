# Parte 1: Primeiros passos com o Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## O que é o Foundry Local?

[O Foundry Local](https://foundrylocal.ai) permite executar modelos de IA **diretamente no seu computador**, sem uma assinatura do Azure. É necessária uma conexão com a Internet para baixar inicialmente os modelos e os provedores de execução; após a configuração, a inferência é executada localmente. Ele:

- **Baixa e executa modelos localmente** com otimização automática de hardware (GPU, CPU ou NPU)
- **Fornece uma API compatível com OpenAI** para que você possa usar SDKs e ferramentas conhecidos
- **Não exige uma assinatura do Azure** nem cadastro: basta instalar e começar a criar

Pense nele como uma IA privada, que é executada inteiramente na sua máquina.

## Objetivos de aprendizagem

Ao final deste laboratório, você será capaz de:

- Instalar a CLI do Foundry Local no seu sistema operacional
- Entender o que são aliases de modelo e como funcionam
- Baixar e executar seu primeiro modelo de IA local
- Enviar uma mensagem de chat para um modelo local pela linha de comando
- Entender a diferença entre modelos de IA locais e hospedados na nuvem

---

## Pré-requisitos

### Requisitos do sistema

| Requisito | Mínimo | Recomendado |
|-------------|---------|-------------|
| **RAM** | Varia conforme o modelo | 8 GB ou mais para os exemplos do workshop |
| **Espaço em disco** | Varia conforme o modelo e o provedor de execução | 10 GB livres para os downloads do workshop |
| **CPU / GPU / NPU** | Um dispositivo e um provedor de execução compatíveis | Consulte as [orientações de hardware](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) para o seu dispositivo |
| **SO** | Windows, macOS em Apple silicon ou Linux compatível | Consulte as [informações sobre plataformas](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Observação:** Um alias seleciona uma variante disponível para o seu hardware. Os provedores de CPU, GPU e NPU disponíveis dependem do seu dispositivo, dos drivers e do modelo.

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

### Exercício 1: explorar os modelos disponíveis

O Foundry Local inclui um catálogo de modelos de código aberto pré-otimizados. Liste-os:

```bash
foundry model list
```

O catálogo inclui modelos de chat, como `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` e `qwen3-0.6b`, e modelos de fala, como `whisper-base` e `whisper-large-v3-turbo`. A disponibilidade, o tamanho do download e os recursos compatíveis variam conforme a variante do modelo. Use `foundry model info <alias>` e `foundry model list --variants` para inspecionar o catálogo atual.

> **O que é um alias de modelo?** Um alias como `phi-3.5-mini` é um nome curto para o modelo. O Foundry Local seleciona uma variante disponível para o seu hardware; especifique um ID de variante se precisar de um dispositivo específico.

### Exercício 2: executar seu primeiro modelo

Baixe um modelo e comece a conversar com ele de forma interativa:

```bash
foundry run phi-3.5-mini
```

Na primeira vez que você executar este comando, o Foundry Local vai:
1. Detectar seu hardware
2. Baixar a variante ideal do modelo (isso pode levar alguns minutos)
3. Carregar o modelo na memória
4. Iniciar uma sessão de chat interativa

Experimente fazer algumas perguntas:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Digite `exit` ou pressione `Ctrl+C` para sair.

### Exercício 3: baixar um modelo antecipadamente

Se quiser baixar um modelo sem iniciar um chat:

```bash
foundry model download phi-3.5-mini
```

Verifique quais modelos já foram baixados na sua máquina:

```bash
foundry cache list
```

### Exercício 4: entender a arquitetura

O SDK pode executar inferências no seu aplicativo ou expor um **serviço HTTP local** com uma API REST compatível com OpenAI. Para os exemplos baseados em serviço neste workshop:

1. Inicie o serviço local quando o cliente precisar de acesso HTTP.
2. Descubra o endpoint em vez de presumir uma porta. Use `foundry server status` para o serviço da CLI ou as informações do endpoint do SDK para um serviço gerenciado pelo SDK.
3. Use uma biblioteca cliente compatível para enviar solicitações a esse endpoint.

![Arquitetura do Foundry Local](../../../translated_images/pt-BR/part1-architecture.f6887b84d23f9e1d.webp)

> **Importante:** Um serviço local pode usar uma porta dinâmica ou configurada. Confira o endpoint atual antes de enviar solicitações; não presuma que uma porta usada como exemplo corresponde à da sua máquina.

---

## Principais conclusões

| Conceito | O que você aprendeu |
|---------|------------------|
| IA no dispositivo | A inferência é executada no seu dispositivo; os downloads iniciais de modelos e provedores exigem acesso à Internet |
| Aliases de modelo | Aliases como `phi-3.5-mini` selecionam automaticamente a melhor variante para o seu hardware |
| Portas do serviço | Confira o endpoint do serviço em vez de presumir uma porta |
| CLI e SDK | Use a CLI (`foundry run`) ou o SDK; o serviço HTTP do SDK é opcional |

---

## Próximos passos

Continue para [Parte 2: aprofundamento no SDK do Foundry Local](part2-foundry-local-sdk.md) para dominar a API do SDK para gerenciar modelos, serviços e cache de forma programática.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->