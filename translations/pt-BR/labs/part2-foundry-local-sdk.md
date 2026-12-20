![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 2: análise aprofundada do SDK do Foundry Local

> **Objetivo:** Use o SDK do Foundry Local para descobrir e gerenciar modelos locais e entender quando usar um serviço Web local.

## Visão geral

Na Parte 1, você usou a interface de linha de comando do Foundry Local (CLI) para explorar modelos. Agora você pode fazer o mesmo trabalho em um aplicativo usando um kit de desenvolvimento de software (SDK). Pense no SDK como a parte do seu aplicativo que prepara um modelo; então, seu código de chat pode usá-lo para responder a perguntas.

Você vai explorar o ciclo de vida dos modelos em Python, JavaScript ou C#. Escolha uma linguagem e faça os exercícios no seu próprio ritmo. A [referência atual do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) é a referência oficial e completa da API.

## Objetivos de aprendizagem

Ao final deste laboratório, você será capaz de:

- Explicar a diferença entre a CLI e o SDK.
- Inicializar um gerenciador e encontrar modelos em seu catálogo.
- Descrever a diferença entre baixar, carregar e descarregar um modelo.
- Explicar aliases, variantes de hardware e provedores de execução.
- Escolher entre inferência nativa e o serviço Web local opcional.

---

## Pré-requisitos

Conclua a [Parte 1](part1-getting-started.md). Para os exemplos do workshop, use Python 3.11–3.14, Node.js 22 ou posterior, ou o SDK do .NET 10. O intervalo do Python também leva em conta a dependência do Agent Framework usada em exercícios posteriores.

A CLI é útil para explorar o catálogo, mas o SDK atual não exige que a CLI esteja no dispositivo do usuário final do aplicativo. É necessário ter acesso à Internet para baixar inicialmente pacotes, modelos e, possivelmente, provedores de execução.

> **Observação:** O projeto do workshop em C# tem como destino o .NET 10, uma versão com suporte de longo prazo. O suporte ao .NET 9 terminou em 10 de novembro de 2026; consulte o [ciclo de vida do .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Conceito: SDK e CLI

As duas ferramentas gerenciam modelos locais, mas atendem a necessidades diferentes. Use a CLI de forma interativa; use o SDK quando seu programa precisar gerenciar os modelos por conta própria.

| Tarefa | CLI | SDK |
|------|-----|-----|
| Descobrir modelos | `foundry model list` | Navegar pelo catálogo do gerenciador |
| Baixar um modelo | `foundry model download <alias>` | Baixar por meio de um objeto de modelo |
| Inspecionar o servidor | `foundry server status` | Iniciar o serviço Web opcional e consultar os URLs |
| Executar inferência | Comandos da CLI | Inferência nativa no processo ou um endpoint local compatível com OpenAI |

O **plano de controle** prepara o modelo: ele o descobre, baixa, carrega e descarrega. O **plano de dados** lida com a inferência: envia um prompt e recebe a resposta gerada. A inferência nativa não precisa de um servidor HTTP; um SDK de inferência externo usa o serviço Web local opcional.

---

## Exercícios de laboratório

### Exercício 1: instalar o SDK

Use o arquivo de dependências do projeto do workshop, em vez de combinar código de diferentes gerações do SDK. Confira os arquivos do seu checkout para verificar as versões realmente instaladas.

<details>
<summary><h3>🐍 Python</h3></summary>

Na raiz do repositório, crie e ative um ambiente virtual:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS ou Linux, use:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

O pacote atual é `foundry-local-sdk`, importado como `foundry_local_sdk`. O antigo `foundry_local` import e inicialização do construtor pertencem ao SDK legado; consulte o [guia de migração](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

O `package.json` fixa a versão `foundry-local-sdk` 2.5.0. O código-fonte do JavaScript v2 está em [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); o diretório mais antigo `sdk/js` descreve a implementação legada. Não misture exemplos de versões principais diferentes do pacote.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Para um projeto novo, a [referência atual do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) usa `Microsoft.AI.Foundry.Local`. As configurações específicas da plataforma, o identificador de runtime e as dependências opcionais de GPU do Linux são importantes: siga essa referência e o [projeto oficial do servidor Web](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), em vez de copiar um intervalo antigo de versões do pacote WinML. A [página do pacote NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) lista as versões publicadas.

> **Observação:** A configuração do projeto do exemplo oficial pode ter como destino o .NET 9. Confira o destino e adapte-o para uma estrutura compatível antes de usá-lo em um projeto novo; verifique o resultado na sua plataforma.

</details>

### Exercício 2: explorar o catálogo

Um **catálogo** lista os modelos disponíveis para o SDK; isso não significa que todos os modelos tenham sido baixados. Comece pelo guia de início rápido resumido da sua linguagem na [referência atual do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Ele cria um gerenciador e lista os modelos sem carregar nenhum.

| Linguagem | Inicialização e catálogo |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, depois `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, depois `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, depois `FoundryLocalManager.Instance.GetCatalogAsync()` e `ListModelsAsync()` |

O acesso singleton do Python faz parte da API atual do Python. No JavaScript 2.5.0, use o gerenciador retornado por `create()` e descarte-o ao terminar.

<details>
<summary><h3>🐍 Python</h3></summary>

Salve este exemplo como `inspect_catalog.py` em `python`, depois execute `python inspect_catalog.py` nesse diretório:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**Resultado esperado:** A contagem e até dez aliases serão exibidos. Essa listagem não baixa nenhum modelo. O gerenciador é fechado mesmo que a listagem falhe.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Experimente este exemplo completo em JavaScript 2.5.0 após instalar as dependências do workshop. Salve-o como `inspect-catalog.mjs` em `javascript`, depois execute `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**Resultado esperado:** Você verá o número de aliases, o ID selecionado e os IDs e metadados disponíveis para as variantes desse alias. O número e os campos variam conforme o dispositivo e o catálogo. Se esse alias não estiver disponível, escolha um em `foundry model list`. Inspecionar o catálogo não baixa o modelo. Este exemplo segue a [API de modelos do JavaScript com versão definida](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) e os [tipos de metadados](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Em [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), insira o seguinte imediatamente após `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Execute `dotnet run chat` de `csharp`. **Resultado esperado:** A contagem e até dez aliases serão exibidos antes de o exemplo continuar e baixar e carregar o modelo escolhido. Este trecho é um complemento ao método existente, não um programa independente.

</details>

Para inspecionar metadados em diferentes faixas, use `foundry model info phi-3.5-mini` e `foundry model list --variants` sem depender de campos da antiga `FoundryModelInfo` API.

### Exercício 3: baixar, carregar e descarregar

Agora acompanhe a jornada do modelo. Um **cache** é um armazenamento em disco; o carregamento transfere o modelo selecionado para o runtime para que seja usado na inferência. O descarregamento libera a memória, mas não exclui o modelo baixado do cache.

1. Escolha um alias em `foundry model list` ou no catálogo do SDK. Um **alias** é um nome curto, como `phi-4-mini`, `phi-3.5-mini`, ou `qwen2.5-0.5b`.
2. Obtenha o objeto de modelo com `manager.catalog.get_model(alias)` em Python, `await manager.catalog.getModel(alias)` em JavaScript ou `await catalog.GetModelAsync(alias)` em C#.
3. Confira se a busca foi bem-sucedida. Baixe o modelo, se necessário, e depois carregue-o. Após o uso, descarregue-o e libere os recursos.

Para ver um exemplo completo de chat, consulte o exemplo correspondente do workshop: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)ou [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). A Parte 3 orienta você na execução. Os exemplos de Python e JavaScript usam `finally` para liberar recursos; o exemplo em C# descarrega o modelo no fluxo normal, portanto adicione uma limpeza segura em caso de erro ao adaptá-lo.

| Etapa | Python | JavaScript | C# |
|------|--------|------------|----|
| Baixar | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Carregar | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Descarregar | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Estas são operações individuais no modelo obtido na etapa 2, não programas independentes. A cópia baixada permanece no cache após o descarregamento, então uma execução posterior pode reutilizá-la.

Experimente primeiro o ciclo de vida completo com a CLI; substitua o alias se ele não estiver disponível:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Resultado esperado:** O modelo em cache continua listado depois de ser descarregado. O primeiro download pode demorar. Esses comandos gerenciam o daemon da CLI; os aplicativos que usam o SDK gerenciam seu próprio runtime no processo e podem ter configurações ou locais de cache diferentes. Não presuma que a lista de modelos carregados pelo daemon seja a mesma lista de modelos carregados pelo aplicativo que usa o SDK. Consulte a [referência da CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Para ver o mesmo ciclo de vida pelo SDK, use o exemplo completo em JavaScript do Exercício 5 abaixo. Ele verifica os modelos em cache e carregados por meio do próprio gerenciador, antes e depois da operação.

> **Dica:** O primeiro download pode levar vários minutos e ocupar bastante espaço em disco. A disponibilidade, o tamanho dos modelos e o hardware compatível podem mudar; por isso, consulte o catálogo atualizado em vez de confiar em uma lista fixa. O [projeto upstream](https://github.com/microsoft/Foundry-Local) descreve famílias de modelos, incluindo GPT-OSS, Qwen, DeepSeek, Mistral e Phi; nem todos os modelos ou variantes estão disponíveis em todos os dispositivos.

### Exercício 4: entender variantes e hardware

Uma **variante** é um modelo preparado para um runtime ou dispositivo específico. Um **provedor de execução** (EP) conecta a inferência ao hardware, como CPU, GPU ou NPU. Um alias permite que o SDK selecione uma variante adequada entre as disponíveis; isso não garante um dispositivo específico nem o melhor desempenho em todas as configurações.

Execute `foundry model list --variants` e `foundry model info <alias>` para inspecionar as opções disponíveis. Para consultar metadados e métodos de seleção específicos do SDK, consulte a referência da versão instalada.

Os metadados podem ajudar você a comparar a tarefa, o tamanho, a licença e as variantes disponíveis do modelo antes de baixá-lo. Confira esses detalhes no catálogo atualizado; um modelo adequado para chat não é necessariamente adequado para transcrição de fala ou chamadas de ferramentas.

O atual [guia de integração de inferência](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) inclui o registro de provedores de execução nos exemplos. O suporte e a configuração de hardware variam conforme a plataforma e a versão do pacote. Não presuma que exista um pacote WinML separado ou um provedor de NPU específico: confira a configuração oficial do projeto e os provedores disponíveis no seu dispositivo.

### Exercício 5: inferência nativa ou HTTP local?

A inferência nativa é executada no processo do aplicativo. É um bom ponto de partida quando somente esse aplicativo precisa do modelo. O [guia de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) fornece exemplos completos e atuais para cada linguagem.

O serviço Web local expõe um endpoint REST compatível com OpenAI. Use-o quando um SDK da OpenAI ou outro cliente HTTP precisar chamar o modelo. Inicie o serviço antes de consultar o URL atribuído e acrescente `/v1` ao cliente OpenAI, conforme mostrado na Parte 3. Uma porta atribuída dinamicamente evita presumir que uma porta fixa esteja livre.

> **Observação:** O SDK JavaScript 2.5.0 usa `ChatSession` para o exemplo nativo abaixo. O uso direto mais antigo de `ChatClient` está obsoleto e tem um formato de resposta diferente. Consulte o [guia de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Experimente combinar streaming nativo e inspeção do ciclo de vida do SDK. Salve este exemplo completo em JavaScript 2.5.0 como `native-lifecycle.mjs` em `javascript` e execute `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**Resultado esperado:** O texto chega em partes. Após o descarregamento, o modelo deixa de aparecer como carregado por este gerenciador, mas permanece em cache. Outros modelos também podem aparecer nas listas. Este exemplo não inicia o serviço Web. Se o seu dispositivo precisar de configuração adicional de provedores de execução, consulte o [guia oficial de integração](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Solução de problemas:** A geração nativa pode exigir bastante memória para o cache de contexto do modelo. Se a alocação falhar, feche outros aplicativos que consomem muita memória ou experimente um modelo menor, como `qwen2.5-0.5b`, alterando o alias. Os resultados e os requisitos de memória variam conforme o modelo e o dispositivo.

Python e C# quem está aprendendo pode acompanhar os exemplos completos no [guia de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), e depois comparar os resultados com o exemplo HTTP da Parte 3.

### Exercício 6: verificar versões de modelos e atualizações do catálogo

O catálogo de modelos disponíveis muda com o tempo. No exercício de catálogo do JavaScript 2.5.0, adicione o seguinte após obter `model` para comparar a variante selecionada com a versão correspondente mais recente do catálogo:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Resultado esperado:** Os IDs podem ser iguais ou diferentes. Isso verifica os metadados do catálogo do SDK; não força uma atualização, um download, o carregamento ou a atualização de um modelo. Confira a variante, o tamanho, a licença e a compatibilidade com o hardware antes de escolher outra versão. O método está documentado na [fonte do catálogo versionado](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

O antigo código Python `refresh_catalog()`, `is_model_upgradeable()`, e os `upgrade_model()` exemplos fazem parte de uma API legada. Consulte a referência atual da versão instalada e o guia de migração antes de tentar uma atualização explícita; este laboratório não afirma que exista uma operação pública equivalente sem uma API verificada. [referência atual](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) e o guia de migração antes de tentar uma atualização explícita; este laboratório não afirma que exista uma operação pública equivalente sem uma API verificada.

### Exercício 7: comparar um modelo de raciocínio

Experimente um segundo alias de modelo de chat disponível no seu dispositivo. Se o catálogo oferecer `phi-4-mini-reasoning` para o seu hardware, compare-o com outro modelo de chat disponível usando a mesma pergunta de matemática. O cartão do modelo da Microsoft [cartão do modelo](https://huggingface.co/microsoft/Phi-4-mini-reasoning) descreve seu foco em raciocínio matemático.

Por exemplo, depois de conferir os aliases em `foundry model list`, execute o seguinte separadamente:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Resultado esperado:** Compare as respostas com 391 e observe o tempo de resposta e o tamanho da saída. Os modelos podem fornecer respostas diferentes ou incorretas. Um modelo de raciocínio pode incluir marcadores específicos do modelo; não presuma que todos os modelos exponham o raciocínio ou usem as mesmas tags. Se o alias de raciocínio não estiver disponível, compare dois modelos de chat disponíveis.

Se um modelo não for encontrado ou não carregar, liste o catálogo novamente e tente uma variante compatível. Consulte a [referência da CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) e a referência do SDK para a versão instalada antes de alterar as configurações de hardware.

---

## Principais conclusões

| Conceito | O que você aprendeu |
|---------|------------------|
| Catálogo e cache | Modelos disponíveis e modelos baixados são listas diferentes. |
| Ciclo de vida | Descobrir → baixar → carregar → usar → descarregar. |
| Aliases | Nomes curtos ajudam a selecionar uma variante disponível adequada ao hardware. |
| Nativo e REST | A inferência no próprio processo não exige um serviço web; clientes compatíveis com OpenAI usam o endpoint local opcional. |
| Versões | Gerações diferentes do SDK têm APIs diferentes; use exemplos compatíveis com o pacote instalado. |

## Recursos

- [Referência atual do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guia de migração do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integração com o SDK de inferência](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Conclusões de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Próximos passos

Continue para [Parte 3: usando o SDK com OpenAI](part3-sdk-and-apis.md) para conectar um cliente OpenAI a um modelo local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->