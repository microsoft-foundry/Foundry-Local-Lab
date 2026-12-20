![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 2: Análise aprofundada do SDK do Foundry Local

> **Objetivo:** Utilizar o SDK do Foundry Local para localizar e gerir modelos locais e compreender quando utilizar um serviço Web local.

## Descrição geral

Na Parte 1, utilizou a interface de linha de comandos do Foundry Local (CLI) para explorar modelos. Agora pode fazer o mesmo a partir de uma aplicação, utilizando um kit de desenvolvimento de software (SDK). Pense no SDK como a parte da aplicação que prepara um modelo; o código de chat pode então utilizá-lo para responder a perguntas.

Vai explorar o ciclo de vida do modelo em Python, JavaScript ou C#. Escolha uma linguagem e avance pelos exercícios ao seu próprio ritmo. A [referência atual do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) é a referência oficial para a API completa.

## Objetivos de aprendizagem

No final deste laboratório, será capaz de:

- Explicar a diferença entre a CLI e o SDK.
- Inicializar um gestor e localizar modelos no respetivo catálogo.
- Descrever a diferença entre transferir, carregar e descarregar um modelo.
- Explicar aliases, variantes de hardware e fornecedores de execução.
- Escolher entre inferência nativa e o serviço Web local opcional.

---

## Pré-requisitos

Conclua a [Parte 1](part1-getting-started.md). Para os exemplos do workshop, utilize Python 3.11–3.14, Node.js 22 ou posterior, ou o SDK do .NET 10. O intervalo de versões do Python também tem em conta a dependência do Agent Framework utilizada em exercícios posteriores.

A CLI é útil para explorar o catálogo, mas o SDK atual não requer a CLI no dispositivo do utilizador final da aplicação. É necessário ter acesso à Internet para transferir inicialmente os pacotes, os modelos e, possivelmente, os fornecedores de execução.

> **Nota:** O projeto C# do workshop tem como destino o .NET 10, uma versão com suporte de longo prazo. O suporte do .NET 9 terminou a 10 de novembro de 2026; consulte o [ciclo de vida do .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Conceito: SDK e CLI

Ambas as ferramentas gerem modelos locais, mas destinam-se a necessidades diferentes. Utilize a CLI de forma interativa; utilize o SDK quando o seu programa precisar de gerir os modelos por si próprio.

| Tarefa | CLI | SDK |
|------|-----|-----|
| Localizar modelos | `foundry model list` | Explorar o catálogo do gestor |
| Transferir um modelo | `foundry model download <alias>` | Transferir através de um objeto de modelo |
| Inspecionar o servidor | `foundry server status` | Iniciar o serviço Web opcional e consultar os respetivos URLs |
| Executar inferência | Comandos da CLI | Inferência nativa no processo ou um ponto final local compatível com OpenAI |

O **plano de controlo** prepara o modelo: localiza-o, transfere-o, carrega-o e descarrega-o. O **plano de dados** trata da inferência: envia um pedido e recebe a resposta gerada. A inferência nativa não precisa de um servidor HTTP; um SDK de inferência externo utiliza o serviço Web local opcional.

---

## Exercícios de laboratório

### Exercício 1: Instalar o SDK

Utilize o ficheiro de dependências do projeto do workshop, em vez de combinar código de diferentes gerações do SDK. Verifique os ficheiros da sua cópia para saber quais são as versões efetivamente instaladas.

<details>
<summary><h3>🐍 Python</h3></summary>

Na raiz do repositório, crie um ambiente virtual e ative-o:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS ou Linux, utilize:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

O pacote atual chama-se `foundry-local-sdk`, e é importado como `foundry_local_sdk`. A importação e a inicialização do construtor da versão anterior pertencem ao SDK legado; consulte o `foundry_local` guia de migração [📘 JavaScript](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>A versão do</h3></summary>

```bash
cd javascript
npm install
```

workshop `package.json` é a 2.5.0. O código-fonte JavaScript v2 encontra-se em `foundry-local-sdk` ; o diretório mais antigo [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)descreve a implementação legada. Não misture exemplos de versões principais diferentes do pacote. `sdk/js` 💜 C

</details>

<details>
<summary><h3>Para um novo projeto, a#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

referência atual do SDK [utiliza](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) . As definições específicas da plataforma do projeto, o identificador de runtime e as dependências opcionais de GPU para Linux são importantes: siga essa referência e o `Microsoft.AI.Foundry.Local`projeto oficial do servidor Web [, em vez de copiar um intervalo antigo de versões do pacote WinML. A](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)página do pacote NuGet [apresenta as versões publicadas.](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) Nota

> **A configuração do projeto do exemplo oficial pode ter como destino o .NET 9. Verifique a versão de destino e adapte-a a uma plataforma suportada antes de o utilizar como novo projeto; valide o resultado na sua plataforma.:** Exercício 2: Explorar o catálogo

</details>

### Um

catálogo **lista os modelos disponíveis para o SDK; isso não significa que todos os modelos tenham sido transferidos. Comece pelo guia de introdução rápido na sua linguagem, na** referência atual do SDK [. Este cria um gestor e lista os modelos sem carregar nenhum.](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)Linguagem

| Inicialização e catálogo | Python |
|----------|------------------------------|
| , depois | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`JavaScript `FoundryLocalManager.instance.catalog.list_models()` |
| , depois | `const manager = FoundryLocalManager.create({ appName: "app-name" })`C `await manager.catalog.getModels()` |
| , depois# | `CreateAsync(config, logger)`e `FoundryLocalManager.Instance.GetCatalogAsync()` O acesso singleton do Python faz parte da API Python atual. No JavaScript 2.5.0, utilize o gestor devolvido por `ListModelsAsync()` |

e elimine-o quando terminar. `create()` 🐍 Python

<details>
<summary><h3>Guarde este exemplo como</h3></summary>

em `inspect_catalog.py` , depois execute `python`a partir desse diretório: `python inspect_catalog.py` Resultado esperado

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

**São apresentados o número e até dez aliases. Esta listagem não transfere nenhum modelo. O gestor é fechado mesmo que a listagem falhe.:** 📘 JavaScript

</details>

<details>
<summary><h3>Experimente este exemplo completo em JavaScript 2.5.0 depois de instalar as dependências do workshop. Guarde-o como</h3></summary>

em `inspect-catalog.mjs` , depois execute `javascript`Resultado esperado `node inspect-catalog.mjs`:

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

**São apresentados o número de aliases, o ID selecionado e os IDs e metadados disponíveis para as variantes desse alias. O número e os campos variam consoante o dispositivo e o catálogo. Se esse alias não estiver disponível, escolha um de:** . A inspeção do catálogo não transfere o modelo. Este exemplo segue a `foundry model list`API de modelos JavaScript versionada [e os](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) tipos de metadados [💜 C](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>Em#</h3></summary>

, insira o seguinte imediatamente a seguir a [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)Execute `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

de `dotnet run chat` Resultado esperado `csharp`. **São apresentados o número e até dez aliases antes de o exemplo continuar a transferir e carregar o modelo escolhido. Este excerto é um complemento ao método existente, não um programa autónomo.:** Para inspecionar metadados em diferentes versões, utilize

</details>

e `foundry model info phi-3.5-mini` sem depender de campos da antiga API `foundry model list --variants` . `FoundryModelInfo` Exercício 3: Transferir, carregar e descarregar

### Agora acompanhe o percurso do modelo. Uma

cache **é armazenamento em disco; o carregamento coloca o modelo selecionado no runtime para inferência. Descarregá-lo liberta-o da memória, mas não elimina a transferência em cache.** Escolha um alias de

1. ou do catálogo do SDK. Um `foundry model list` alias **é um nome curto, como** , ou `phi-4-mini`, `phi-3.5-mini`Obtenha o objeto de modelo com `qwen2.5-0.5b`.
2. em Python, `manager.catalog.get_model(alias)` em JavaScript ou `await manager.catalog.getModel(alias)` em C `await catalog.GetModelAsync(alias)` Verifique se a pesquisa foi bem-sucedida. Transfira o modelo, se necessário, e depois carregue-o. Quando terminar, descarregue-o e liberte os recursos.#.
3. Para ver um exemplo completo de chat, consulte o exemplo correspondente do workshop:

, ou [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs). A Parte 3 orienta-o na execução. Os exemplos de Python e JavaScript utilizam [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)para a limpeza; o exemplo em C `finally` descarrega o modelo no percurso normal, por isso acrescente uma limpeza segura perante erros quando o adaptar.# Passo

| Python | JavaScript | C | Transferir# |
|------|--------|------------|----|
| Carregar | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Descarregar | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Estas são operações individuais sobre o modelo obtido no passo 2, não programas autónomos. A cópia transferida permanece na cache após ser descarregada, pelo que uma execução posterior a pode reutilizar. | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Experimente primeiro o ciclo de vida completo com a CLI; substitua o alias se não estiver disponível:

Resultado esperado

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**O modelo em cache continua listado depois de ser descarregado. A primeira transferência pode demorar. Estes comandos gerem o daemon da CLI; as aplicações SDK gerem o seu próprio runtime no processo e podem ter uma configuração ou localização de cache diferente. Não assuma que a lista de modelos carregados do daemon corresponde à lista de modelos carregados pela aplicação SDK. Consulte a:** referência da CLI [Para observar o mesmo ciclo de vida através do SDK, utilize o exemplo completo em JavaScript do Exercício 5 abaixo. Antes e depois da operação, este verifica os modelos em cache e os carregados através do seu próprio gestor.](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Sugestão

> **Uma primeira transferência pode demorar vários minutos e ocupar bastante espaço em disco. A disponibilidade, o tamanho do modelo e o hardware compatível podem mudar, por isso consulte o catálogo atualizado em vez de confiar numa lista fixa. O:** projeto a montante [descreve famílias de modelos, incluindo GPT-OSS, Qwen, DeepSeek, Mistral e Phi; nem todos os modelos ou variantes estão disponíveis em todos os dispositivos.](https://github.com/microsoft/Foundry-Local) Exercício 4: Compreender variantes e hardware

### Uma

variante **é um modelo preparado para um runtime ou dispositivo específico. Um** fornecedor de execução **(EP)** (liga a inferência a hardware como uma CPU, GPU ou NPU. Um alias permite que o SDK selecione uma variante adequada disponível; não garante um dispositivo específico nem o melhor desempenho em todas as configurações.) Execute

e `foundry model list --variants` para inspecionar as opções disponíveis. Para consultar metadados e métodos de seleção específicos do SDK, consulte a referência da versão instalada. `foundry model info <alias>` Os metadados podem ajudar a comparar a tarefa, o tamanho, a licença e as variantes disponíveis do modelo antes de o transferir. Consulte estes detalhes no catálogo atualizado; um modelo adequado para chat não é necessariamente adequado para transcrição de voz ou chamadas a ferramentas.

O

guia de integração de inferência [atual inclui o registo de fornecedores de execução nos exemplos. O suporte de hardware e a configuração variam consoante a plataforma e a versão do pacote. Não assuma que é necessário um pacote WinML separado ou que existe um fornecedor NPU específico: verifique a configuração oficial do projeto e os fornecedores disponíveis no seu dispositivo.](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) Exercício 5: Inferência nativa ou HTTP local?

### A inferência nativa é executada no processo da aplicação. É um bom ponto de partida quando apenas essa aplicação precisa do modelo. O

guia de chat nativo [fornece exemplos completos e atualizados para cada linguagem.](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) O serviço Web local expõe um ponto final REST compatível com OpenAI. Utilize-o quando um SDK OpenAI ou outro cliente HTTP precisar de chamar o modelo. Inicie o serviço antes de consultar o URL que lhe foi atribuído e acrescente

para o cliente OpenAI, conforme mostrado na Parte 3. Uma porta atribuída dinamicamente evita assumir que uma porta fixa está livre. `/v1` Nota

> **O SDK JavaScript 2.5.0 utiliza:** para o exemplo nativo abaixo. O seu `ChatSession` direto mais antigo `ChatClient` está obsoleto e tem um formato de resposta diferente. Consulte o [guia de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Experimente em conjunto a transmissão nativa e a inspeção do ciclo de vida do SDK. Guarde este exemplo completo em JavaScript 2.5.0 como `native-lifecycle.mjs` em `javascript` e execute `node native-lifecycle.mjs`:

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

**Resultado esperado:** O texto chega em blocos. Depois de descarregar o modelo, este deixa de aparecer como carregado por este gestor, mas permanece em cache. Também podem aparecer outros modelos nas listas. Este exemplo não inicia o serviço Web. Se o seu dispositivo precisar de configuração adicional do fornecedor de execução, consulte o [guia de integração oficial](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Resolução de problemas:** A geração nativa pode exigir uma quantidade considerável de memória para a cache de contexto do modelo. Se a alocação falhar, feche outras aplicações que consumam muita memória ou experimente um modelo mais pequeno, como `qwen2.5-0.5b`, alterando o alias. Os resultados e os requisitos de memória variam consoante o modelo e o dispositivo.

Python e C# Os alunos podem seguir os exemplos completos no [guia de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), e depois comparar os resultados com o exemplo HTTP da Parte 3.

### Exercício 6: Verificar as versões dos modelos e as atualizações do catálogo

O catálogo de modelos disponíveis muda ao longo do tempo. No exercício do catálogo do JavaScript 2.5.0, adicione o seguinte depois de obter `model` para comparar a variante selecionada com a versão correspondente mais recente do catálogo:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Resultado esperado:** Os IDs podem ser iguais ou diferentes. Isto verifica os metadados do catálogo do SDK; não força a atualização, transferência, carregamento ou atualização de um modelo. Analise a variante, o tamanho, a licença e a compatibilidade com o hardware antes de escolher outra versão. O método está documentado na [fonte do catálogo com versões](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

O antigo Python `refresh_catalog()`, `is_model_upgradeable()`, e os `upgrade_model()` exemplos pertencem a uma API antiga. Consulte a referência atual da versão instalada e o guia de migração antes de tentar uma atualização ou mudança de versão explícita; este laboratório não afirma que exista uma operação pública equivalente sem uma API verificada. [referência atual](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) e o guia de migração antes de tentar uma atualização ou mudança de versão explícita; este laboratório não afirma que exista uma operação pública equivalente sem uma API verificada.

### Exercício 7: Comparar um modelo de raciocínio

Experimente um segundo alias de modelo de chat disponível no seu dispositivo. Se o catálogo disponibilizar `phi-4-mini-reasoning` para o seu hardware, compare-o com outro modelo de chat disponível, utilizando a mesma pergunta de matemática. O [cartão do modelo](https://huggingface.co/microsoft/Phi-4-mini-reasoning) da Microsoft descreve o seu foco no raciocínio matemático.

Por exemplo, depois de verificar os aliases em `foundry model list`, execute o seguinte separadamente:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Resultado esperado:** Compare as respostas com 391 e observe o tempo de resposta e o comprimento da saída. Os modelos podem dar respostas diferentes ou incorretas. Um modelo de raciocínio pode incluir marcadores específicos do modelo; não parta do princípio de que todos os modelos expõem o raciocínio ou utilizam as mesmas etiquetas. Se o alias de raciocínio não estiver disponível, compare dois modelos de chat disponíveis.

Se um modelo não for encontrado ou não carregar, volte a listar o catálogo e experimente uma variante compatível. Consulte a [referência da CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) e a referência do SDK da versão instalada antes de alterar as definições de hardware.

---

## Principais conclusões

| Conceito | O que aprendeu |
|---------|------------------|
| Catálogo e cache | Os modelos disponíveis e os modelos transferidos são listas diferentes. |
| Ciclo de vida | Descobrir → transferir → carregar → utilizar → descarregar. |
| Aliases | Os nomes curtos ajudam a selecionar uma variante disponível adequada ao hardware. |
| Nativo e REST | A inferência no processo não requer um serviço Web; os clientes compatíveis com OpenAI utilizam o endpoint local opcional. |
| Versões | As gerações do SDK têm APIs diferentes; utilize exemplos correspondentes ao pacote instalado. |

## Recursos

- [Referência atual do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guia de migração do SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integração do SDK de inferência](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Conclusões de chat nativas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Próximos passos

Continue para [Parte 3: Utilizar o SDK com OpenAI](part3-sdk-and-apis.md) para ligar um cliente OpenAI a um modelo local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->