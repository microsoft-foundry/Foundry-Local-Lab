![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 2: análisis detallado del SDK de Foundry Local

> **Objetivo:** Usar el SDK de Foundry Local para descubrir y administrar modelos locales, y entender cuándo usar un servicio web local.

## Descripción general

En la parte 1 usaste la interfaz de línea de comandos de Foundry Local (CLI) para explorar modelos. Ahora puedes hacer lo mismo desde una aplicación usando un kit de desarrollo de software (SDK). Piensa en el SDK como la parte de tu aplicación que prepara un modelo; después, tu código de chat puede usarlo para responder preguntas.

Explorarás el ciclo de vida del modelo en Python, JavaScript o C#. Elige un lenguaje y avanza por los ejercicios a tu ritmo. La [referencia actual del SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) es la referencia autorizada para la API completa.

## Objetivos de aprendizaje

Al final de este laboratorio podrás:

- Explicar la diferencia entre la CLI y el SDK.
- Inicializar un administrador y encontrar modelos en su catálogo.
- Describir la diferencia entre descargar, cargar y descargar de memoria un modelo.
- Explicar los alias, las variantes de hardware y los proveedores de ejecución.
- Elegir entre la inferencia nativa y el servicio web local opcional.

---

## Requisitos previos

Completa la [Parte 1](part1-getting-started.md). Para los ejemplos del taller, usa Python 3.11–3.14, Node.js 22 o posterior, o el SDK de .NET 10. El intervalo de versiones de Python también tiene en cuenta la dependencia Agent Framework que se usa en ejercicios posteriores.

La CLI resulta útil para explorar el catálogo, pero el SDK actual no requiere que la CLI esté instalada en el dispositivo del usuario final de una aplicación. Necesitas acceso a Internet para descargar inicialmente los paquetes, los modelos y, posiblemente, los proveedores de ejecución.

> **Nota:** El proyecto del taller en C# tiene como destino .NET 10, una versión con soporte a largo plazo. El soporte de .NET 9 terminó el 10 de noviembre de 2026; consulta el [ciclo de vida de .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Concepto: SDK y CLI

Ambas herramientas administran modelos locales, pero responden a necesidades diferentes. Usa la CLI de forma interactiva; usa el SDK cuando tu programa necesite administrar los modelos por sí mismo.

| Tarea | CLI | SDK |
|------|-----|-----|
| Descubrir modelos | `foundry model list` | Explorar el catálogo del administrador |
| Descargar un modelo | `foundry model download <alias>` | Descargarlo mediante un objeto de modelo |
| Inspeccionar el servidor | `foundry server status` | Iniciar el servicio web opcional y leer sus URL |
| Ejecutar la inferencia | Comandos de la CLI | Inferencia nativa en el proceso o un punto de conexión local compatible con OpenAI |

El **plano de control** prepara el modelo: lo descubre, descarga, carga y descarga de memoria. El **plano de datos** gestiona la inferencia: envía una instrucción y recibe la respuesta generada. La inferencia nativa no necesita un servidor HTTP; un SDK de inferencia externo usa el servicio web local opcional.

---

## Ejercicios del laboratorio

### Ejercicio 1: Instalar el SDK

Usa el archivo de dependencias del proyecto del taller en lugar de combinar código de distintas generaciones del SDK. Comprueba los archivos de tu copia de trabajo para ver qué versiones están instaladas realmente.

<details>
<summary><h3>🐍 Python</h3></summary>

Desde la raíz del repositorio, crea un entorno virtual y actívalo:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS o Linux, usa:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

El paquete actual es `foundry-local-sdk`, que se importa como `foundry_local_sdk`. La `foundry_local` importación y el inicio mediante el constructor anteriores pertenecen al SDK heredado; consulta la [guía de migración](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

La versión del taller `package.json` fija `foundry-local-sdk` la versión 2.5.0. El código fuente de JavaScript v2 está en [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); el `sdk/js` directorio describe la implementación heredada. No mezcles ejemplos de versiones principales distintas del paquete.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Para un proyecto nuevo, la [referencia actual del SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) usa `Microsoft.AI.Foundry.Local`. La configuración del proyecto específica de la plataforma, el identificador del entorno de ejecución y las dependencias opcionales de GPU para Linux son importantes: sigue esa referencia y el [proyecto oficial del servidor web](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), en lugar de copiar un intervalo antiguo de paquetes WinML. La [página del paquete NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) incluye las versiones publicadas.

> **Nota:** Es posible que la configuración del proyecto del ejemplo oficial tenga como destino .NET 9. Comprueba la versión de destino y adáptala a un marco compatible antes de usarlo como proyecto nuevo; verifica el resultado en tu plataforma.

</details>

### Ejercicio 2: Explorar el catálogo

Un **catálogo** enumera los modelos disponibles para el SDK; eso no significa que todos se hayan descargado. Empieza con la guía de inicio rápido breve para tu lenguaje en la [referencia actual del SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Esta crea un administrador y enumera los modelos sin cargar ninguno.

| Lenguaje | Inicialización y catálogo |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, luego `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, luego `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, luego `FoundryLocalManager.Instance.GetCatalogAsync()` y `ListModelsAsync()` |

El acceso al singleton de Python forma parte de la API actual de Python. En JavaScript 2.5.0, usa el administrador que devuelve `create()` y libéralo cuando termines.

<details>
<summary><h3>🐍 Python</h3></summary>

Guarda este ejemplo como `inspect_catalog.py` en `python`, y luego ejecútalo `python inspect_catalog.py` desde ese directorio:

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

**Resultado esperado:** Aparecen el recuento y hasta diez alias. Esta enumeración no descarga ningún modelo. El administrador se cierra incluso si falla la enumeración.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Prueba este ejemplo completo de JavaScript 2.5.0 después de instalar las dependencias del taller. Guárdalo como `inspect-catalog.mjs` en `javascript`, y luego ejecútalo `node inspect-catalog.mjs`:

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

**Resultado esperado:** Verás el número de alias, el ID seleccionado y los ID y metadatos disponibles de las variantes de ese alias. El número y los campos varían según el dispositivo y el catálogo. Si no está disponible ese alias, elige uno de `foundry model list`. Inspeccionar el catálogo no descarga el modelo. Este ejemplo sigue la [API de modelos de JavaScript con versiones](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) y los [tipos de metadatos](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

En [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), inserta lo siguiente justo después de `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Ejecuta `dotnet run chat` desde `csharp`. **Resultado esperado:** Aparecen el recuento y hasta diez alias antes de que el ejemplo continúe descargando y cargando el modelo elegido. Este fragmento se añade al método existente; no es un programa independiente.

</details>

Para inspeccionar metadatos en distintos temas, usa `foundry model info phi-3.5-mini` y `foundry model list --variants` sin depender de campos de la antigua `FoundryModelInfo` API.

### Ejercicio 3: Descargar, cargar y descargar de memoria

Ahora sigue el recorrido del modelo. Una **caché** es almacenamiento en disco; la carga mueve el modelo seleccionado al entorno de ejecución para la inferencia. Descargarlo de memoria lo libera de la memoria, pero no elimina la descarga almacenada en caché.

1. Elige un alias de `foundry model list` o del catálogo del SDK. Un **alias** es un nombre corto, como `phi-4-mini`, `phi-3.5-mini`, o `qwen2.5-0.5b`.
2. Obtén el objeto de modelo con `manager.catalog.get_model(alias)` en Python, `await manager.catalog.getModel(alias)` en JavaScript o `await catalog.GetModelAsync(alias)` en C#.
3. Comprueba que la búsqueda haya tenido éxito. Descárgalo si es necesario y luego cárgalo. Después de usarlo, descárgalo de memoria y libera los recursos.

Para ver un ejemplo completo de chat, lee el ejemplo correspondiente del taller: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), o [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). La parte 3 te guía para ejecutarlo. Los ejemplos de Python y JavaScript usan `finally` para liberar recursos; el ejemplo de C# descarga el modelo de memoria en la ruta normal, así que añade una liberación de recursos segura frente a errores al adaptarlo.

| Paso | Python | JavaScript | C# |
|------|--------|------------|----|
| Descargar | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Cargar | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Descargar de memoria | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Estas son operaciones individuales sobre el modelo que obtuviste en el paso 2, no programas independientes. La copia descargada permanece en la caché después de descargarla de memoria, por lo que se puede reutilizar en una ejecución posterior.

Prueba primero el ciclo de vida completo con la CLI; sustituye el alias si no está disponible:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Resultado esperado:** El modelo almacenado en caché sigue apareciendo en la lista después de descargarlo de memoria. La primera descarga puede tardar. Estos comandos administran el demonio de la CLI; las aplicaciones del SDK administran su propio entorno de ejecución dentro del proceso y pueden tener una configuración o ubicaciones de caché distintas. No supongas que la lista de modelos cargados del demonio coincide con la lista de modelos cargados de la aplicación del SDK. Consulta la [referencia de la CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Para ver el mismo ciclo de vida desde el SDK, usa el ejemplo completo de JavaScript del ejercicio 5 que aparece a continuación. Comprueba los modelos almacenados en caché y los cargados mediante su propio administrador antes y después de la operación.

> **Consejo:** La primera descarga puede tardar varios minutos y ocupar bastante espacio en disco. La disponibilidad, el tamaño de los modelos y el hardware compatible pueden cambiar, así que consulta el catálogo actualizado en lugar de basarte en una lista fija. El [proyecto ascendente](https://github.com/microsoft/Foundry-Local) describe familias de modelos como GPT-OSS, Qwen, DeepSeek, Mistral y Phi; no todos los modelos ni todas las variantes están disponibles en todos los dispositivos.

### Ejercicio 4: Comprender las variantes y el hardware

Una **variante** es un modelo preparado para un entorno de ejecución o dispositivo determinado. Un **proveedor de ejecución** (EP) conecta la inferencia con hardware como una CPU, GPU o NPU. Un alias permite que el SDK seleccione una variante disponible adecuada; no garantiza un dispositivo concreto ni el mejor rendimiento en todas las configuraciones.

Ejecuta `foundry model list --variants` y `foundry model info <alias>` para inspeccionar las opciones disponibles. Para consultar los metadatos y métodos de selección específicos del SDK, consulta la referencia correspondiente a la versión instalada.

Los metadatos pueden ayudarte a comparar la tarea, el tamaño, la licencia y las variantes disponibles del modelo antes de descargarlo. Comprueba estos detalles en el catálogo actualizado; un modelo adecuado para el chat no necesariamente sirve para la transcripción de voz o la invocación de herramientas.

La actual [guía de integración de inferencia](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) incluye en sus ejemplos el registro de proveedores de ejecución. La compatibilidad de hardware y la configuración varían según la plataforma y la versión del paquete. No des por sentado que se necesita un paquete WinML independiente ni que haya un proveedor de NPU específico: comprueba la configuración oficial del proyecto y los proveedores disponibles en tu dispositivo.

### Ejercicio 5: ¿Inferencia nativa o HTTP local?

La inferencia nativa se ejecuta en el proceso de la aplicación. Es un buen punto de partida cuando solo esa aplicación necesita el modelo. La [guía de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ofrece ejemplos completos y actuales para cada lenguaje.

El servicio web local expone un punto de conexión REST compatible con OpenAI. Úsalo cuando un SDK de OpenAI u otro cliente HTTP necesite llamar al modelo. Inicia el servicio antes de leer la URL que se le haya asignado y añade `/v1` para el cliente de OpenAI, tal como se muestra en la parte 3. Un puerto asignado dinámicamente evita dar por sentado que un puerto fijo está libre.

> **Nota:** El SDK de JavaScript 2.5.0 usa `ChatSession` para el ejemplo nativo siguiente. El método directo anterior `ChatClient` está obsoleto y tiene un formato de respuesta distinto. Consulta la [guía de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Prueba la transmisión nativa y la inspección del ciclo de vida del SDK a la vez. Guarda este ejemplo completo de JavaScript 2.5.0 como `native-lifecycle.mjs` en `javascript` y ejecútalo `node native-lifecycle.mjs`:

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

**Resultado esperado:** El texto llega en fragmentos. Después de descargar el modelo de memoria, ya no aparece como cargado por este administrador, pero permanece en la caché. También pueden aparecer otros modelos en las listas. Este ejemplo no inicia el servicio web. Si tu dispositivo necesita configuración adicional de proveedores de ejecución, consulta la [guía oficial de integración](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Solución de problemas:** La generación nativa puede requerir una cantidad considerable de memoria para la caché de contexto del modelo. Si falla la asignación, cierra otras aplicaciones que consuman mucha memoria o prueba un modelo más pequeño, como `qwen2.5-0.5b`, cambiando el alias. Los resultados y los requisitos de memoria varían según el modelo y el dispositivo.

Python y C# Los estudiantes pueden seguir los ejemplos completos en la [guía de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), y luego comparar los resultados con su ejemplo HTTP de la Parte 3.

### Ejercicio 6: Comprobar las versiones de los modelos y las actualizaciones del catálogo

El catálogo de modelos disponibles cambia con el tiempo. En el ejercicio del catálogo de JavaScript 2.5.0, añade lo siguiente después de obtener `model` para comparar la variante seleccionada con la versión coincidente más reciente del catálogo:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Resultado esperado:** Los ID pueden coincidir o diferir. Esto comprueba los metadatos del catálogo del SDK; no fuerza la actualización, descarga, carga ni mejora de un modelo. Revisa la variante, el tamaño, la licencia y la compatibilidad con el hardware antes de elegir otra versión. El método está documentado en la [fuente del catálogo versionado](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Los antiguos ejemplos de Python `refresh_catalog()`, `is_model_upgradeable()`y `upgrade_model()` pertenecen a una API heredada. Consulta la [referencia actual](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) y la guía de migración de la versión instalada antes de intentar una actualización o mejora explícita; este laboratorio no afirma que exista una operación pública equivalente sin una API verificada.

### Ejercicio 7: Comparar un modelo de razonamiento

Prueba un segundo alias de modelo de chat disponible en tu dispositivo. Si el catálogo ofrece `phi-4-mini-reasoning` para tu hardware, compáralo con otro modelo de chat disponible usando la misma pregunta de matemáticas. La [ficha del modelo](https://huggingface.co/microsoft/Phi-4-mini-reasoning) de Microsoft describe su enfoque en el razonamiento matemático.

Por ejemplo, después de comprobar los alias en `foundry model list`, ejecuta lo siguiente por separado:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Resultado esperado:** Compara las respuestas con 391 y observa el tiempo de respuesta y la longitud de la salida. Los modelos pueden dar respuestas distintas o incorrectas. Un modelo de razonamiento puede incluir marcadores específicos del modelo; no des por sentado que todos los modelos exponen el razonamiento o usan las mismas etiquetas. Si el alias de razonamiento no está disponible, compara dos modelos de chat disponibles.

Si no se encuentra un modelo o no se carga, vuelve a consultar el catálogo y prueba una variante compatible. Consulta la [referencia de la CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) y la referencia del SDK de la versión instalada antes de cambiar la configuración del hardware.

---

## Conclusiones clave

| Concepto | Lo aprendido |
|---------|------------------|
| Catálogo y caché | Los modelos disponibles y los modelos descargados son listas distintas. |
| Ciclo de vida | Descubrir → descargar → cargar → usar → descargar de la memoria. |
| Alias | Los nombres cortos ayudan a seleccionar una variante de hardware adecuada y disponible. |
| Nativo y REST | La inferencia en proceso no requiere un servicio web; los clientes compatibles con OpenAI usan el punto de conexión local opcional. |
| Versiones | Las distintas generaciones del SDK tienen diferentes API; usa ejemplos que correspondan al paquete instalado. |

## Recursos

- [Referencia actual del SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guía de migración del SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integración del SDK de inferencia](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Completado de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Próximos pasos

Continúa a [Parte 3: Uso del SDK con OpenAI](part3-sdk-and-apis.md) para conectar un cliente de OpenAI a un modelo local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->