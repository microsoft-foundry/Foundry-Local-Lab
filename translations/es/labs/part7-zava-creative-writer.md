![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 7: Zava Creative Writer: aplicación final

> **Objetivo:** Explorar una aplicación multiagente en la que cuatro agentes especializados colaboran para redactar artículos para Zava Retail DIY usando un modelo local.

Este es el **laboratorio final** del taller. Reúne todo lo que has aprendido: integración del SDK (Parte 3), recuperación de datos locales (Parte 4), personalidades de los agentes (Parte 5), y orquestación multiagente (Parte 6) en una aplicación completa disponible en **Python**, **JavaScript**, y **C#**.

---

## Qué explorarás

| Concepto | Dónde en Zava Writer |
|---------|----------------------------|
| Preparación del modelo | La configuración compartida selecciona, descarga y carga un modelo local |
| Recuperación de tipo RAG | El agente de productos busca en un catálogo local |
| Especialización de agentes | 4 agentes con distintas instrucciones de sistema |
| Salida en streaming | Writer emite tokens en tiempo real |
| Traspasos estructurados | Researcher → JSON, Editor → decisión JSON |
| Ciclos de retroalimentación | Editor puede solicitar hasta dos revisiones |

---

## Arquitectura

Zava Creative Writer utiliza un **flujo secuencial con retroalimentación impulsada por un evaluador**. Las tres implementaciones de lenguaje siguen la misma arquitectura:

![Arquitectura de Zava Creative Writer](../../../translated_images/es/part7-zava-architecture.6abd0d700b667bf6.webp)

### Los cuatro agentes

| Agente | Entrada | Salida | Propósito |
|-------|-------|--------|---------|
| **Researcher** | Tema + comentarios opcionales | `{"web": [{url, name, description}, ...]}` | Recopila información de contexto mediante un LLM |
| **Product Search** | Cadena de contexto de productos | Lista de productos coincidentes | Consultas generadas por LLM + búsqueda por palabras clave en el catálogo local |
| **Writer** | Investigación + productos + tarea + comentarios | Texto del artículo en streaming (dividido en `---`) | Redacta en tiempo real un artículo de calidad editorial |
| **Editor** | Artículo + comentarios del propio redactor | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Revisa la calidad y activa un nuevo intento si es necesario |

### Flujo de la canalización

1. **Researcher** recibe el tema y produce notas de investigación estructuradas (JSON)
2. **Product Search** consulta el catálogo local de productos usando términos de búsqueda generados por un LLM
3. **Writer** combina la investigación + los productos + la tarea en un artículo en streaming y añade sus propios comentarios después de un `---` separador
4. **Editor** revisa el artículo y devuelve un veredicto JSON:
   - `"accept"` → la canalización finaliza
   - `"revise"` → los comentarios se envían de vuelta a Researcher y Writer (máximo 2 reintentos)

> **Importante:** Researcher genera notas usando el modelo; no busca en la web ni verifica las fuentes. Comprueba todos los datos y las citas antes de usar un artículo. El veredicto de Editor también lo genera el modelo y no garantiza la calidad.

Si Editor devuelve un JSON no válido o una decisión no reconocida, la canalización informa de un error en lugar de dar el artículo por aceptado.

---

## Requisitos previos

- Completa [Parte 6: Flujos de trabajo multiagente](part6-multi-agent-workflows.md)
- Un dispositivo compatible y suficiente espacio en disco para el `phi-3.5-mini` modelo, que los ejemplos descargan si es necesario
- Python 3.11–3.14 para el servicio de Python; Node.js 22 o posterior para JavaScript; o el SDK de .NET 10 para C#

---

## Ejercicios

### Ejercicio 1: Ejecutar Zava Creative Writer

Elige tu lenguaje y ejecuta la aplicación:

<details>
<summary><strong>🐍 Python: servicio web FastAPI</strong></summary>

La versión de Python se ejecuta como un **servicio web** local con una API REST. Es un ejemplo para el taller, no un backend reforzado para producción.

**Configuración (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Configuración (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Ejecución:**
```bash
uvicorn main:app --reload
```

**Pruébalo desde otra terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Pruébalo desde otra terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

El endpoint declara `text/event-stream` pero emite JSON delimitado por saltos de línea en lugar de Server-Sent Events. PowerShell puede almacenar en búfer la respuesta. Las revisiones de Editor y los registros de evaluación final aparecen cada uno en su propia línea JSON.

</details>

<details>
<summary><strong>📦 JavaScript: CLI de Node.js</strong></summary>

La versión de JavaScript se ejecuta como una **aplicación CLI**, que muestra el progreso de los agentes y el artículo directamente en la consola.

**Configuración:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Ejecución:**
```bash
node main.mjs
```

Verás lo siguiente:
1. Estado de descarga y carga del modelo de Foundry Local
2. Ejecución secuencial de cada agente con mensajes de estado
3. El artículo se transmite a la consola en tiempo real
4. La decisión de aceptación o/revisión de Editor

</details>

<details>
<summary><strong>💜 C# : aplicación de consola .NET</strong></summary>

La versión de C# se ejecuta como una aplicación de consola de **..NET** con la misma canalización y salida en streaming.

**Configuración:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Ejecución:**
```bash
dotnet run
```

El mismo patrón de salida que en la versión de JavaScript: mensajes de estado de los agentes, artículo en streaming y veredicto de Editor.

</details>

---

### Ejercicio 2: Estudiar la estructura del código

Cada implementación de lenguaje tiene los mismos componentes lógicos. Compara las estructuras:

**Python** (`src/api/`):
| Archivo | Propósito |
|------|---------|
| `foundry_config.py` | Administrador compartido de Foundry Local, modelo y cliente |
| `orchestrator.py` | Coordinación de la canalización con ciclo de retroalimentación |
| `main.py` | Endpoints de FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Investigación basada en LLM con salida JSON |
| `agents/product/product.py` | Consultas generadas por LLM + búsqueda por palabras clave |
| `agents/writer/writer.py` | Generación de artículos en streaming |
| `agents/editor/editor.py` | Decisión de aceptación o/revisión basada en JSON |

**JavaScript** (`src/javascript/`):
| Archivo | Propósito |
|------|---------|
| `foundryConfig.mjs` | Configuración compartida de Foundry Local y estado de descarga |
| `main.mjs` | Orquestador + punto de entrada de CLI |
| `researcher.mjs` | Agente de investigación basado en LLM |
| `product.mjs` | Generación de consultas mediante LLM + búsqueda por palabras clave |
| `writer.mjs` | Generación de artículos en streaming (generador asíncrono) |
| `editor.mjs` | Aceptación JSON/decisión de revisión |
| `products.mjs` | Datos del catálogo de productos |

**C#** (`src/csharp/`):
| Archivo | Propósito |
|------|---------|
| `Program.cs` | Canalización completa: carga del modelo, agentes, orquestador y ciclo de retroalimentación |
| `ZavaCreativeWriter.csproj` | Proyecto .NET 10 con paquetes de Foundry Local y OpenAI |

> **Nota de diseño:** Python separa cada agente en su propio archivo/directorio (adecuado para equipos grandes). JavaScript usa un módulo por agente (adecuado para proyectos medianos). C# lo mantiene todo en un único archivo con funciones locales (adecuado para ejemplos autocontenidos). En producción, elige el patrón que se ajuste a las convenciones de tu equipo.

---

### Ejercicio 3: Seguir la configuración compartida

Todos los agentes de la canalización comparten un único cliente de modelo de Foundry Local. Estudia cómo se configura en cada lenguaje:

<details>
<summary><strong>🐍 Python: foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

Este fragmento muestra cómo el alias se convierte en un modelo cargado y en un cliente HTTP local. Todos los agentes importan `client` y `model_id`; el archivo completo también gestiona los errores de configuración y cierra el cliente, el servicio, el modelo y el administrador al apagarse.

</details>

<details>
<summary><strong>📦 JavaScript: foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

Este fragmento inicia el servicio y prepara un modelo antes de construir el cliente. Todos los agentes importan `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# : parte superior de Program.cs</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

Las funciones de los agentes usan el `chatClient` compartido en el mismo archivo. El ejemplo completo también detecta proveedores de ejecución, que son componentes del entorno de ejecución que pueden habilitar la aceleración de hardware.

</details>

> **Patrón clave:** Selecciona un modelo, descárgalo si es necesario y cárgalo antes de enviar solicitudes. El ejemplo de Python inicia su servicio web después de la carga; los de JavaScript y C# lo inician primero. Cada uno usa la URL del servicio asignada dinámicamente.

---

### Ejercicio 4: Entender el ciclo de retroalimentación

El ciclo de retroalimentación es lo que hace «inteligente» esta canalización: Editor puede devolver el trabajo para que se revise. Sigue la lógica:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**Preguntas para considerar:**
- ¿Por qué el límite de reintentos está establecido en 2? ¿Qué ocurre si lo aumentas?
- ¿Por qué Researcher recibe `researchFeedback` pero Writer recibe `editorFeedback`?
- ¿Qué ocurriría si Editor siempre indicara «revisar»?

---

### Ejercicio 5: Modificar un agente

Prueba a cambiar el comportamiento de un agente y observa cómo afecta a la canalización:

| Modificación | Qué cambiar |
|-------------|----------------|
| **Editor más estricto** | Cambia las instrucciones de sistema de Editor para que siempre solicite al menos una revisión |
| **Artículos más largos** | Cambia las instrucciones de Writer de «800-1000 palabras» a «1500-2000 palabras» |
| **Productos diferentes** | Añade o modifica productos en el catálogo de productos |
| **Nuevo tema de investigación** | Cambia el valor predeterminado `researchContext` por un tema diferente |
| **Researcher solo con JSON** | Haz que Researcher devuelva 10 elementos en lugar de 3-5 |

> **Consejo:** Como los tres lenguajes implementan la misma arquitectura, puedes hacer la misma modificación en el lenguaje con el que te sientas más cómodo.

---

### Ejercicio 6: Añadir un quinto agente

Amplía la canalización con un nuevo agente. Algunas ideas:

| Agente | Ubicación en la canalización | Propósito |
|-------|-------------------|---------|
| **Verificador de datos** | Después de Writer y antes de Editor | Verificar las afirmaciones con los datos de investigación |
| **Optimizador SEO** | Después de que Editor acepte | Añadir una metadescripción, palabras clave y un slug |
| **Ilustrador** | Después de que Editor acepte | Generar indicaciones de imagen para el artículo |
| **Traductor** | Después de que Editor acepte | Traducir el artículo a otro idioma |

**Pasos:**
1. Escribe las instrucciones de sistema del agente
2. Crea la función del agente (siguiendo el patrón existente en tu lenguaje)
3. Insértalo en el orquestador en el punto adecuado
4. Actualiza el registro de/salida para mostrar la contribución del nuevo agente

---

## Cómo trabajan juntos Foundry Local y los agentes

Esta aplicación usa llamadas de chat habituales e instrucciones específicas para crear agentes especializados. La orquestación está escrita en la aplicación; no la proporciona un marco de agentes:

| Capa | Componente | Función |
|-------|-----------|------|
| **Entorno de ejecución** | Foundry Local | Descarga, administra y sirve el modelo localmente |
| **Cliente** | SDK de OpenAI | Envía completaciones de chat al endpoint local |
| **Agente** | Instrucción de sistema + llamada de chat | comportamiento especializado mediante instrucciones específicas |
| **Orquestador** | Coordinador de la canalización | Administra el flujo de datos, la secuencia y los ciclos de retroalimentación |

La idea clave: las mismas ideas generales de orquestación pueden usarse con un endpoint local. Las capacidades del modelo, la calidad de la salida y las API compatibles pueden diferir de las de un servicio en la nube. Para conocer un enfoque distinto basado en un marco de trabajo, consulta [Foundry Local con Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Conclusiones clave

| Concepto | Qué aprendiste |
|---------|-----------------|
| Arquitectura de la aplicación | Cómo estructurar un ejemplo multiagente con configuración compartida y agentes separados |
| Preparación del modelo | Cómo seleccionar, almacenar en caché, cargar y conectar con un modelo |
| Especialización de agentes | Cada uno de los 4 agentes tiene instrucciones específicas y un formato de salida concreto |
| Generación en streaming | Writer emite tokens en tiempo real, lo que permite crear interfaces de usuario adaptables |
| Ciclos de retroalimentación | Los reintentos solicitados por Editor pueden pedir revisiones, pero la salida sigue necesitando revisión |
| Patrones entre lenguajes | La misma arquitectura funciona en Python, JavaScript y C# |
| API local | Foundry Local proporciona un endpoint compatible con OpenAI para la inferencia local |

---

## Siguiente paso

Continúa con [Parte 8: Desarrollo guiado por la evaluación](part8-evaluation-led-development.md) para crear un marco de evaluación sistemático para tus agentes usando conjuntos de datos de referencia, comprobaciones basadas en reglas y puntuación mediante LLM como juez.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->