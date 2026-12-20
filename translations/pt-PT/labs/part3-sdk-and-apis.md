![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 3: Utilizar o SDK do Foundry Local com o OpenAI

> **Objetivo:** Ligar a um modelo local e observar uma resposta em fluxo contínuo.

## Descrição geral

Na Parte 2, descobriu como o SDK do Foundry Local prepara um modelo. Neste laboratório, vai fazer-lhe uma pergunta através de uma sessão nativa ou de um cliente compatível com OpenAI.

O SDK gere o **plano de controlo**: de encontrar, transferir e carregar o modelo. Para o **plano de dados**, um cliente OpenAI pode enviar um pedido de chat para o serviço Web local opcional, enquanto uma sessão nativa é executada no próprio processo. Escolha Python, JavaScript ou C#.

![Arquitetura do SDK](../../../translated_images/pt-PT/part3-sdk-architecture.9925e51f20a277e5.webp)

## Objetivos de aprendizagem

No final deste laboratório, será capaz de:

- Preparar um modelo com o SDK do Foundry Local.
- Descrever o serviço Web opcional e o respetivo URL local.
- Enviar um pedido de conclusão de chat através de uma sessão nativa ou de um cliente do SDK do OpenAI.
- Explicar a diferença entre o fluxo contínuo e a receção de uma resposta completa.
- Comparar o chat nativo no próprio processo com HTTP compatível com OpenAI.

---

## Pré-requisitos

Conclua a [Parte 1](part1-getting-started.md) e a [Parte 2](part2-foundry-local-sdk.md). Instale Python 3.11–3.14, Node.js 22 ou posterior, ou o SDK do .NET 10 para a opção escolhida. O intervalo de versões do Python também abrange a dependência do Agent Framework indicada nos requisitos do workshop.

O projeto C# tem como destino o .NET 10. Consulte o [ciclo de vida do .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

É necessário acesso à Internet para a primeira transferência de pacotes e modelos. A disponibilidade dos modelos e o suporte de hardware variam; utilize `foundry model list` para ver os aliases disponíveis no seu dispositivo.

---

## Exercícios do laboratório

### Exercício 1: Configurar o ambiente

Utilize o manifesto de dependências fornecido com o exemplo escolhido. Assim, as APIs instaladas e o exemplo correspondem entre si, em vez de misturar gerações do SDK.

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

O pacote atual do Foundry é `foundry-local-sdk`, importado como `foundry_local_sdk`; `openai` fornece o cliente. A antiga `foundry_local` importação e a `FoundryLocalManager(alias)` inicialização são APIs obsoletas. Consulte o [guia de migração](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

O projeto instala `foundry-local-sdk` e `openai`. O respetivo `package.json` determina a versão do SDK: verifique-a antes de utilizar um exemplo de outra versão.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

O projeto utiliza pacotes NuGet do Foundry Local e do OpenAI. Para um projeto novo, utilize a [configuração atual do projeto do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) e as orientações de execução específicas da plataforma. Os ficheiros de projeto mais antigos que referenciam o pacote `0.9.x` WinML são obsoletos; não combine as respetivas definições com as instruções atuais do SDK sem migrar.

</details>

### Exercício 2: Executar uma conclusão de chat em fluxo contínuo

Abra o exemplo completo correspondente à sua opção e siga estes passos antes de o executar:

1. **Inicialize o gestor** e obtenha um modelo pelo alias no respetivo catálogo.
2. **Transfira e carregue o modelo** para que fique pronto para a inferência.
3. **Escolha o caminho do pedido:** Python e C# utilizam o serviço Web local e um cliente OpenAI. O JavaScript cria um `ChatSession`nativo, pelo que não inicia o serviço Web.
4. **Envie uma conclusão de chat** utilizando o modelo carregado. Imprima cada fragmento de texto à medida que chega e, em seguida, limpe os recursos.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Leia o ficheiro [`foundry-local.py`](../../../python/foundry-local.py)e, em seguida, execute-o a partir do diretório `python` :

```bash
python foundry-local.py
```

Procure `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, e `model.download()` / `model.load()`. Depois de `manager.start_web_service()`, o exemplo constrói o URL base do OpenAI a partir de `manager.urls[0]`. A chave da API é um marcador de posição para este ponto final local.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Leia o ficheiro [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)e, em seguida, execute-o a partir do diretório `javascript` :

```bash
node foundry-local.mjs
```

O gestor é o valor devolvido por `FoundryLocalManager.create()`. O exemplo obtém e carrega um modelo através de `manager.catalog`, e depois cria um `ChatSession` e uma `Request`. O ciclo `for await` imprime os elementos de texto de `processStreamingRequest()`. A sessão, o modelo e o gestor são limpos em `finally`.

</details>

<details>
<summary><b>💜 C# -# - <code>csharp/BasicChat.cs</code></b></summary>

Leia o ficheiro [`BasicChat.cs`](../../../csharp/BasicChat.cs). O encaminhador do repositório executa este exemplo a partir do diretório `csharp` :

```bash
dotnet run chat
```

Siga `CreateAsync`, a pesquisa no catálogo, a transferência e o carregamento e, em seguida, a chamada OpenAI `ChatClient` . Para ver outro exemplo atual, consulte o [exemplo oficial de servidor Web em C# #](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Deverá ver uma resposta a uma pergunta sobre a razão áurea. A formulação exata varia. Na primeira execução, a transferência de um modelo ou dos fornecedores de execução pode demorar; se um alias não estiver disponível, escolha outro modelo de chat no catálogo.

> **Resolução de problemas:** Se o cliente OpenAI não conseguir estabelecer ligação, verifique se o serviço Web foi iniciado antes de o respetivo URL ser lido e se o cliente utiliza esse URL com `/v1`. Não substitua o valor por uma porta presumida. Para obter informações atuais sobre a configuração e o registo de fornecedores, compare com os [exemplos oficiais de integração](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

No Windows, se o redirecionamento da saída do Python gerar `UnicodeEncodeError`, defina `$env:PYTHONIOENCODING = "utf-8"` no PowerShell antes de executar o exemplo. As respostas do modelo podem conter caracteres que não fazem parte da codificação predefinida do terminal.

### Exercício 3: Experimentar pedidos

Quando o exemplo estiver a funcionar, altere uma coisa de cada vez e compare os resultados:

1. Altere a pergunta do utilizador. De que informações precisa o modelo para responder?
2. Adicione uma mensagem de sistema que descreva a função do assistente e mantenha a mesma pergunta do utilizador.
3. Experimente uma conclusão sem fluxo contínuo: o cliente devolve a resposta completa, em vez de imprimir fragmentos à medida que chegam. Siga o [guia de integração](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) da sua linguagem e do SDK instalado.
4. Altere o alias para outro modelo de chat disponível. Compare o tempo de resposta e a qualidade, não apenas o tamanho da transferência.

Um alias é o nome abreviado utilizado para pesquisar no catálogo; `model.id` identifica a variante selecionada. Os clientes HTTP utilizam esse ID nos pedidos, enquanto a sessão nativa de JavaScript é criada a partir do objeto do modelo.

### Exercício 4: Experimentar o chat nativo

Os exemplos de Python e C# acima utilizam um ponto final HTTP local. O exemplo de JavaScript utiliza chat nativo, que é executado no próprio processo e não requer o início desse ponto final. Esta opção é útil quando a aplicação não precisa de um cliente HTTP externo.

As APIs diferem consoante a geração do SDK. O pacote JavaScript 2.5.0 suporta `ChatSession`; a utilização direta mais antiga de `ChatClient` está obsoleta. O [guia de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) demonstra sessões nativas. Utilize o exemplo completo e as versões das dependências correspondentes à API que escolher.

---

## Principais conclusões

| Conceito | O que aprendeu |
|---------|------------------|
| Plano de controlo | O Foundry Local prepara e gere o modelo. |
| Plano de dados | O cliente de inferência envia um pedido e recebe uma resposta. |
| Ponto final dinâmico | Leia o URL do serviço após o arranque e utilize-o com `/v1`. |
| Fluxo contínuo | A resposta chega em fragmentos, em vez de numa única mensagem completa. |
| Compatibilidade | O Foundry Local suporta interfaces compatíveis com OpenAI; as funcionalidades e os modelos individuais podem variar. |
| Chat nativo | A inferência no próprio processo é uma alternativa a um cliente HTTP local. |

## Recursos

- [Referência atual do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guia de migração do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integração de inferência compatível com OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Conclusões de chat nativas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Próximos passos

Continue para a [Parte 4: Criar uma aplicação RAG](part4-rag-fundamentals.md) para aprender a fundamentar as respostas de um modelo local nos seus próprios documentos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->