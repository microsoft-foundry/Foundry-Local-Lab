![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 12: Crear una interfaz web para Zava Creative Writer

> **Objetivo:** Añadir una interfaz basada en navegador a Zava Creative Writer para poder ver la ejecución de la canalización multiagente en tiempo real, con distintivos de estado de los agentes en directo y texto del artículo transmitido, todo servido desde un único servidor web local.

En [Parte 7](part7-zava-creative-writer.md) exploraste Zava Creative Writer como una **aplicación CLI** (JavaScript, C#) y una **API sin interfaz** (Python). En este laboratorio conectarás una interfaz compartida de **HTML sin frameworks/CSS/JavaScript** a cada backend para que los usuarios puedan interactuar con la canalización mediante un navegador en lugar de un terminal.

---

## Qué aprenderás

| Objetivo | Descripción |
|-----------|-------------|
| Servir archivos estáticos desde un backend | Montar un directorio de HTML/CSS/y JS junto a la ruta de la API |
| Consumir NDJSON transmitido en el navegador | Usar la Fetch API con `ReadableStream` para leer JSON delimitado por saltos de línea |
| Mensajes transmitidos | Comparar los mensajes de progreso de los backends y sus diferencias conocidas |
| Actualizaciones progresivas de la interfaz | Actualizar los distintivos de estado de los agentes y transmitir el texto del artículo token a token |
| Añadir una capa HTTP a una aplicación CLI | Envolver la lógica existente del orquestador en un servidor de estilo Express (JS) o una API mínima de ASP.NET Core (C#) |

---

## Arquitectura

La interfaz de usuario es un único conjunto de archivos estáticos (`index.html`, `style.css`, `app.js`) compartidos por los tres backends. Cada backend expone las mismas dos rutas:

![Arquitectura de la interfaz de Zava: interfaz compartida con tres backends](../../../images/part12-architecture.svg)

| Ruta | Método | Propósito |
|-------|--------|---------|
| `/` | GET | Sirve la interfaz estática |
| `/api/article` | POST | Ejecuta la canalización multiagente y transmite mensajes de progreso |

La interfaz envía un cuerpo JSON y lee la respuesta como JSON delimitado por saltos de línea (NDJSON). Procesa líneas de objetos con un campo `type` para actualizar el panel correspondiente e ignora las demás líneas JSON:

El cuerpo de la solicitud contiene `research`, `products`, y campos de tipo `assignment` . Aunque los backends establecen el tipo de contenido de la respuesta como `text/event-stream`, no utilizan el formato de Server-Sent Events (`data:` líneas y delimitadores de línea en blanco).

El backend de Python emite cada mensaje de progreso y la matriz de evaluación final en su propia línea JSON. No se ha verificado que los tres backends se comporten de forma idéntica.

| Tipo de mensaje | Significado |
|-------------|---------|
| `message` | Actualización de estado (p. ej., «Iniciando la tarea del agente investigador...») |
| `researcher` | Los resultados de investigación están listos |
| `marketing` | Los resultados de búsqueda de productos están listos |
| `writer` | El redactor ha comenzado o terminado (contiene `{ start: true }` o `{ complete: true }`) |
| `partial` | Un único token transmitido por el redactor (contiene `{ text: "..." }`) |
| `editor` | El veredicto del editor está listo |
| `error` | Algo salió mal |

![Enrutamiento de tipos de mensajes en el navegador](../../../images/part12-message-types.svg)

![Secuencia de transmisión: comunicación del navegador con el backend](../../../images/part12-streaming-sequence.svg)

---

## Requisitos previos

- Completa [Parte 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Una plataforma compatible con Foundry Local: Windows 11, versión 24H2 (compilación 26100) o posterior, o macOS/Linux en una arquitectura compatible. Consulta la [referencia del SDK de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) para obtener información sobre las plataformas.
- El entorno de ejecución del backend que planeas utilizar: **Python 3.11–3.14**, **Node.js 22 o posterior**, o el **.SDK de .NET 10**.
- Acceso a Internet y suficiente espacio en disco para la primera ejecución. Cada backend utiliza el SDK para descargar `phi-3.5-mini` si aún no está en la caché; no es necesario instalar la CLI de Foundry Local ni descargar el modelo por adelantado.
- Un navegador web moderno (Chrome, Edge, Firefox o Safari)

---

## La interfaz compartida

Antes de modificar el código de cualquier backend, dedica un momento a explorar la interfaz que usarán las tres variantes de lenguaje. Los archivos se encuentran en `zava-creative-writer-local/ui/`:

| Archivo | Propósito |
|------|---------|
| `index.html` | Diseño de la página: formulario de entrada, distintivos de estado de los agentes, área de salida del artículo y paneles de detalles plegables |
| `style.css` | Estilos básicos con estados de color para los distintivos de estado (en espera, en curso, completado, error) |
| `app.js` | Llamada a Fetch, `ReadableStream` lector de líneas y lógica de actualización del DOM |

> **Consejo:** Abre `index.html` directamente en el navegador para obtener una vista previa del diseño. Todavía no funcionará nada porque no hay un backend, pero podrás ver la estructura.

### Cómo funciona el lector de la transmisión

El siguiente fragmento de `app.js` lee el cuerpo de la respuesta fragmento a fragmento y lo divide en los límites de salto de línea:

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

Cada mensaje analizado se envía a `handleMessage()`, que actualiza el elemento del DOM correspondiente según `msg.type`. Lee la función completa en `app.js` para ver cómo gestiona el búfer restante cuando termina la transmisión.

---

## Ejercicios

### Ejercicio 1: Ejecutar el backend de Python con la interfaz

La variante de Python (FastAPI) ya tiene un punto de conexión de API de transmisión. El único cambio consiste en montar la carpeta `ui/` como archivos estáticos.

**1.1** Ve al directorio de la API de Python e instala las dependencias:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Inicia el servidor:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Abre el navegador en `http://localhost:8000`. Deberías ver la interfaz de Zava Creative Writer con tres campos de texto y un botón «Generar artículo».

**1.4** Haz clic en **Generar artículo** con los valores predeterminados. Observa los cambios de estado de los agentes y el texto del artículo en el panel de salida. Si el editor solicita una revisión, el redactor y el editor vuelven a ejecutarse.

Si el editor devuelve JSON no válido o una decisión no reconocida, el backend envía un error en lugar de dar por aprobado el artículo.

> **Solución de problemas:** Si la página muestra una respuesta JSON en lugar de la interfaz, asegúrate de estar ejecutando la versión actualizada de `main.py` que monta los archivos estáticos. El punto de conexión `/api/article` sigue funcionando en su ruta original; el montaje de archivos estáticos sirve la interfaz en todas las demás rutas.

**Cómo funciona:** La versión actualizada de `main.py` añade una sola línea al final:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Esto sirve todos los archivos de `zava-creative-writer-local/ui/` como recursos estáticos, con `index.html` como documento predeterminado. La ruta `/api/article` POST se registra antes del montaje estático, por lo que tiene prioridad.

---

### Ejercicio 2: Añadir un servidor web a la variante de JavaScript

La variante de JavaScript es actualmente una aplicación CLI (`main.mjs`). Un nuevo archivo, `server.mjs`, envuelve los mismos módulos de agente en un servidor HTTP y sirve la interfaz compartida.

**2.1** Ve al directorio de JavaScript e instala las dependencias:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Inicia el servidor web:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Deberías ver:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Abre `http://localhost:3000` en el navegador y haz clic en **Generar artículo**. El backend de JavaScript sirve la misma interfaz; compara sus mensajes de estado con los del backend de Python.

**Estudia el código:** Abre `server.mjs` y observa los patrones clave:

- **Servicio de archivos estáticos** utiliza los módulos integrados de Node.js `http`, `fs`, y los módulos `path` sin necesidad de un framework externo.
- **Protección contra el recorrido de rutas** normaliza la ruta solicitada y verifica que permanezca dentro del directorio `ui/` .
- **Transmisión NDJSON** utiliza un asistente `sendLine()` que serializa cada objeto, elimina los saltos de línea internos y añade un salto de línea al final.
- **Orquestación de agentes** reutiliza sin cambios los módulos existentes `researcher.mjs`, `product.mjs`, `writer.mjs`, y `editor.mjs` .

<details>
<summary>Fragmento clave de server.mjs</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### Ejercicio 3: Añadir una API mínima a la variante de C# Variante

La variante de C# es actualmente una aplicación de consola. Un nuevo proyecto, `csharp-web`, utiliza las API mínimas de ASP.NET Core para exponer la misma canalización como servicio web.

**3.1** Ve al proyecto web de C# y restaura los paquetes:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Ejecuta el servidor web:

```bash
dotnet run
```

```powershell
dotnet run
```

Deberías ver:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Abre `http://localhost:5000` en el navegador y haz clic en **Generar artículo**.

**Estudia el código:** Abre `Program.cs` en el directorio `csharp-web` y observa lo siguiente:

- El archivo de proyecto utiliza `Microsoft.NET.Sdk.Web` en lugar de `Microsoft.NET.Sdk`, lo que añade compatibilidad con ASP.NET Core.
- Los archivos estáticos se sirven mediante `UseDefaultFiles` y `UseStaticFiles` apuntan al directorio compartido `ui/` .
- El punto de conexión `/api/article` escribe líneas NDJSON directamente en `HttpContext.Response` y vacía el búfer después de cada línea para transmitir en tiempo real.
- Toda la lógica de los agentes (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) es igual que en la versión de consola.

<details>
<summary>Fragmento clave de csharp-web/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### Ejercicio 4: Explorar los distintivos de estado de los agentes

Ahora que has explorado la interfaz, observa cómo actualiza los distintivos de estado. El progreso real depende de que el backend, el modelo y la transmisión se completen correctamente.

**4.1** Abre `zava-creative-writer-local/ui/app.js` en tu editor.

**4.2** Busca la función `handleMessage()` . Observa cómo asigna los tipos de mensaje a las actualizaciones del DOM:

| Tipo de mensaje | Acción de la interfaz |
|-------------|-----------|
| `message` que contiene «researcher» | Establece el distintivo de Researcher en «En curso» |
| `researcher` | Establece el distintivo de Researcher en «Completado» y rellena el panel de resultados de investigación |
| `marketing` | Establece el distintivo de Product Search en «Completado» y rellena el panel de coincidencias de productos |
| `writer` con `data.start` | Establece el distintivo de Writer en «En curso» y borra la salida del artículo |
| `partial` | Añade el texto del token a la salida del artículo |
| `writer` con `data.complete` | Establece el distintivo de Writer en «Completado» |
| `editor` | Establece el distintivo de Editor en «Completado» y rellena el panel de comentarios del editor |

**4.3** Abre los paneles plegables «Resultados de investigación», «Coincidencias de productos» y «Comentarios del editor» que aparecen debajo del artículo para inspeccionar el JSON sin procesar que generó cada agente.

---

### Ejercicio 5: Personalizar la interfaz (Ampliación)

Prueba una o varias de estas mejoras:

**5.1 Añadir un recuento de palabras.** Cuando termine el redactor, muestra el recuento de palabras del artículo debajo del panel de salida. Puedes calcularlo en `handleMessage` cuando `type === "writer"` y `data.complete` sean verdaderos:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Añadir un indicador de reintento.** Cuando el editor solicita una revisión, la canalización se vuelve a ejecutar. Muestra un aviso «Revisión 1» o «Revisión 2» en el panel de estado. Escucha un tipo `message` que contenga «Revision» y actualiza un nuevo elemento del DOM.

**5.3 Modo oscuro.** Añade un botón de alternancia y una clase `.dark` a `<body>`. Sobrescribe los colores del fondo, el texto y los paneles en `style.css` con un selector `body.dark` .

---

## Resumen

| Lo que hiciste | Cómo |
|-------------|-----|
| Serviste la interfaz desde el backend de Python | Montaste la carpeta `ui/` con `StaticFiles` en FastAPI |
| Añadiste un servidor HTTP a la variante de JavaScript | Creaste `server.mjs` utilizando el módulo integrado de Node.js `http` . |
| Se añadió una API web a la variante de C# variante | Se creó un nuevo `csharp-web` proyecto con ASP.NET Core minimal APIs |
| Se consumió NDJSON en streaming en el navegador | Se utilizó `fetch()` con `ReadableStream` y análisis de JSON línea por línea |
| Se actualizó la interfaz de usuario en tiempo real | Se asignaron tipos de mensaje a actualizaciones del DOM (insignias, texto y paneles desplegables) |

---

## Conclusiones clave

1. Una **interfaz estática compartida** puede funcionar con cualquier backend que use el mismo protocolo de streaming, lo que refuerza el valor del patrón de API compatible con OpenAI.
2. **JSON delimitado por saltos de línea (NDJSON)** es un formato de streaming sencillo que funciona de forma nativa con la `ReadableStream` API del navegador.
3. La **variante de Python** necesitó menos cambios porque ya tenía un endpoint de FastAPI; las variantes de JavaScript y C# necesitaron una fina capa HTTP.
4. Mantener la interfaz de usuario como **HTML vanilla/CSS/JS** evita herramientas de compilación, dependencias de frameworks y complejidad adicional para quienes participan en el taller.
5. Los mismos módulos de agente (Investigador, Producto, Redactor, Editor) se reutilizan sin modificaciones; solo cambia la capa de transporte.

---

## Lecturas adicionales

| Recurso | Enlace |
|----------|------|
| MDN: Uso de flujos legibles | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Archivos estáticos de FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Archivos estáticos de ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Especificación de NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Continúa a [Parte 13: Taller completado](part13-workshop-complete.md) para ver un resumen de todo lo que has creado durante este taller.

---

[← Parte 11: Llamadas a herramientas](part11-tool-calling.md) | [Parte 13: Taller completado →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->