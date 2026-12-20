![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 3: Usando o SDK do Foundry Local com OpenAI

> **Objetivo:** Conectar-se a um modelo local e observar uma resposta em streaming.

## Visão geral

Na Parte 2, você descobriu como o SDK do Foundry Local prepara um modelo. Neste laboratório, você fará uma pergunta usando uma sessão nativa ou um cliente compatível com OpenAI.

O SDK gerencia o **plano de controle**: de localizar, baixar e carregar o modelo. Para o **plano de dados**, um cliente OpenAI pode enviar uma solicitação de chat ao serviço Web local opcional, enquanto uma sessão nativa é executada no processo. Escolha Python, JavaScript ou C#.

![Arquitetura do SDK](../../../translated_images/pt-BR/part3-sdk-architecture.9925e51f20a277e5.webp)

## Objetivos de aprendizagem

Ao final deste laboratório, você poderá:

- Preparar um modelo com o SDK do Foundry Local.
- Descrever o serviço Web opcional e sua URL local.
- Enviar uma solicitação de conclusão de chat usando uma sessão nativa ou um cliente do SDK do OpenAI.
- Explicar como o streaming difere do recebimento de uma resposta completa.
- Comparar o chat nativo no processo com HTTP compatível com OpenAI.

---

## Pré-requisitos

Conclua a [Parte 1](part1-getting-started.md) e a [Parte 2](part2-foundry-local-sdk.md). Instale o Python 3.11–3.14, o Node.js 22 ou posterior, ou o SDK do .NET 10 para a trilha escolhida. O intervalo de versões do Python também atende à dependência do Agent Framework nos requisitos do workshop.

O projeto em C# tem como destino o .NET 10. Consulte o [ciclo de vida do .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Você precisará de acesso à Internet para baixar os primeiros pacotes e modelos. A disponibilidade dos modelos e o suporte de hardware variam; use `foundry model list` para ver os aliases disponíveis para o seu dispositivo.

---

## Exercícios do laboratório

### Exercício 1: Configurar o ambiente

Use o manifesto de dependências que acompanha o exemplo escolhido. Assim, a API instalada e o exemplo permanecem compatíveis, sem misturar gerações diferentes do SDK.

<details>
<summary><b>🐍 Python</b></summary>

Na raiz do repositório, crie e ative um ambiente virtual:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS ou Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

O pacote atual do Foundry é `foundry-local-sdk`, importado como `foundry_local_sdk`; `openai` fornece o cliente. A antiga `foundry_local` import e o `FoundryLocalManager(alias)` bootstrap são APIs legadas. Consulte o [guia de migração](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

O projeto instala `foundry-local-sdk` e `openai`. O `package.json` determina a versão do SDK: confira-o antes de usar um exemplo de outra versão.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

O projeto usa os pacotes NuGet do Foundry Local e do OpenAI. Para um projeto novo, use a [configuração atual do projeto SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) e as orientações de provedores de execução específicas da plataforma. Arquivos de projeto mais antigos que fazem referência ao pacote `0.9.x` WinML são legados; não misture suas configurações com as instruções atuais do SDK sem migrá-los.

</details>

### Exercício 2: Executar uma conclusão de chat em streaming

Abra o exemplo completo da sua trilha e acompanhe estas etapas antes de executá-lo:

1. **Inicialize o gerenciador** e obtenha um modelo pelo alias no catálogo.
2. **Baixe e carregue o modelo** para que esteja pronto para inferência.
3. **Escolha o caminho da solicitação:** Python e C# usam o serviço Web local e um cliente OpenAI. JavaScript cria uma `ChatSession`, portanto, não inicia o serviço Web.
4. **Envie uma conclusão de chat** usando o modelo carregado. Imprima cada bloco de texto à medida que chega e, em seguida, faça a limpeza.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Leia [`foundry-local.py`](../../../python/foundry-local.py), depois execute-o no `python` diretório:

```bash
python foundry-local.py
```

Procure por `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, e `model.download()` / `model.load()`. Depois de `manager.start_web_service()`, o exemplo monta a URL base do OpenAI usando `manager.urls[0]`. A chave de API é um marcador de posição para este endpoint local.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Leia [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), depois execute-o no `javascript` diretório:

```bash
node foundry-local.mjs
```

O gerenciador é o valor de retorno de `FoundryLocalManager.create()`. O exemplo obtém e carrega um modelo por meio de `manager.catalog`, depois cria um `ChatSession` e um `Request`. O loop `for await` imprime os itens de texto de `processStreamingRequest()`. A sessão, o modelo e o gerenciador são liberados em `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Leia [`BasicChat.cs`](../../../csharp/BasicChat.cs). O roteador do repositório executa este exemplo no `csharp` diretório:

```bash
dotnet run chat
```

Siga `CreateAsync`, a consulta ao catálogo, o download e o carregamento e, em seguida, a chamada OpenAI `ChatClient` . Para ver outro exemplo atual, consulte o [exemplo oficial de servidor Web em C# #](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Você deverá ver uma resposta a uma pergunta sobre a proporção áurea. A redação exata varia. Na primeira execução, baixar um modelo ou provedores de execução pode levar algum tempo; se um alias não estiver disponível, escolha outro modelo de chat no catálogo.

> **Solução de problemas:** Se o cliente OpenAI não conseguir se conectar, verifique se o serviço Web foi iniciado antes da leitura da URL e se o cliente usa essa URL com `/v1`. Não substitua por uma porta presumida. Para obter informações atuais sobre configuração e registro de provedores, compare com os [exemplos oficiais de integração](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

No Windows, se a saída redirecionada do Python gerar `UnicodeEncodeError`, defina `$env:PYTHONIOENCODING = "utf-8"` no PowerShell antes de executar o exemplo. As respostas dos modelos podem conter caracteres que não fazem parte da codificação padrão do terminal.

### Exercício 3: Experimentar com prompts

Quando o exemplo estiver funcionando, altere uma coisa de cada vez e compare os resultados:

1. Altere a pergunta do usuário. De quais informações o modelo precisa para respondê-la?
2. Adicione uma mensagem de sistema para descrever a função do assistente e, em seguida, mantenha a mesma pergunta do usuário.
3. Experimente uma conclusão sem streaming: o cliente retorna a resposta completa em vez de imprimir os blocos à medida que chegam. Siga o [guia de integração](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) da sua linguagem e do SDK instalado.
4. Altere o alias para outro modelo de chat disponível. Compare o tempo de resposta e a qualidade, não apenas o tamanho do download.

Um alias é o nome curto usado para consultar o catálogo; `model.id` identifica a variante selecionada. Clientes HTTP usam esse ID nas solicitações, enquanto a sessão nativa de JavaScript é criada a partir do objeto do modelo.

### Exercício 4: Experimentar o chat nativo

Os exemplos de Python e C# acima usam um endpoint HTTP local. O exemplo de JavaScript usa chat nativo, executado no processo e que não exige iniciar esse endpoint. Isso é útil quando o aplicativo não precisa de um cliente HTTP externo.

As APIs variam conforme a geração do SDK. A versão 2.5.0 do pacote JavaScript oferece suporte a `ChatSession`; o antigo `ChatClient` direto está obsoleto. O [guia de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) demonstra sessões nativas. Use o exemplo completo e as versões de dependência correspondentes à API escolhida.

---

## Principais conclusões

| Conceito | O que você aprendeu |
|---------|------------------|
| Plano de controle | O Foundry Local prepara e gerencia o modelo. |
| Plano de dados | O cliente de inferência envia um prompt e recebe uma resposta. |
| Endpoint dinâmico | Leia a URL do serviço após a inicialização e use-a com `/v1`. |
| Streaming | A resposta chega em blocos, em vez de uma única mensagem completa. |
| Compatibilidade | O Foundry Local oferece suporte a interfaces compatíveis com OpenAI; recursos individuais e modelos podem variar. |
| Chat nativo | A inferência no processo é uma alternativa a um cliente HTTP local. |

## Recursos

- [Referência atual do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guia de migração do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integração de inferência compatível com OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Conclusões de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Próximas etapas

Continue para a [Parte 4: Criando um aplicativo RAG](part4-rag-fundamentals.md) para aprender a fundamentar as respostas de um modelo local em seus próprios documentos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->