![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 3: Uso del SDK de Foundry Local con OpenAI

> **Objetivo:** Conectarse a un modelo local y observar una respuesta en streaming.

## Descripción general

En la parte 2 descubriste cómo el SDK de Foundry Local prepara un modelo. En este laboratorio le harás una pregunta mediante una sesión nativa o un cliente compatible con OpenAI.

El SDK gestiona el **plano de control**: de encontrar, descargar y cargar el modelo. Para el **plano de datos**, un cliente de OpenAI puede enviar una solicitud de chat al servicio web local opcional, mientras que una sesión nativa se ejecuta en el mismo proceso. Elige Python, JavaScript o C#.

![Arquitectura del SDK](../../../translated_images/es/part3-sdk-architecture.9925e51f20a277e5.webp)

## Objetivos de aprendizaje

Al final de este laboratorio podrás:

- Preparar un modelo con el SDK de Foundry Local.
- Describir el servicio web opcional y su URL local.
- Enviar una solicitud de finalización de chat mediante una sesión nativa o un cliente del SDK de OpenAI.
- Explicar en qué se diferencia el streaming de recibir una respuesta completa.
- Comparar el chat nativo en el mismo proceso con HTTP compatible con OpenAI.

---

## Requisitos previos

Completa [la parte 1](part1-getting-started.md) y [la parte 2](part2-foundry-local-sdk.md). Instala Python 3.11–3.14, Node.js 22 o posterior, o el SDK de .NET 10 para la opción que elijas. El intervalo de versiones de Python también cubre la dependencia de Agent Framework incluida en los requisitos del taller.

El proyecto de C# tiene como destino .NET 10. Consulta el [ciclo de vida de .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Necesitas acceso a Internet para descargar por primera vez los paquetes y modelos. La disponibilidad de los modelos y la compatibilidad del hardware varían; usa `foundry model list` para ver los alias disponibles para tu dispositivo.

---

## Ejercicios del laboratorio

### Ejercicio 1: Configura tu entorno

Usa el manifiesto de dependencias que acompaña al ejemplo que elegiste. Así mantendrás la API instalada y el ejemplo en la misma versión, en lugar de mezclar generaciones del SDK.

<details>
<summary><b>🐍 Python</b></summary>

Desde la raíz del repositorio, crea y activa un entorno virtual:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En macOS o Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

El paquete actual de Foundry es `foundry-local-sdk`, que se importa como `foundry_local_sdk`; `openai` proporciona el cliente. La antigua `foundry_local` importación y el `FoundryLocalManager(alias)` arranque son API heredadas. Consulta la [guía de migración](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

El proyecto instala `foundry-local-sdk` y `openai`. Su `package.json` determina la versión del SDK: compruébala antes de usar un ejemplo de otra versión.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

El proyecto usa los paquetes NuGet de Foundry Local y OpenAI. Para un proyecto nuevo, usa la [configuración actual del proyecto del SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) y sus instrucciones sobre proveedores de ejecución específicos de cada plataforma. Los archivos de proyecto antiguos que hacen referencia al paquete `0.9.x` WinML son heredados; no combines su configuración con las instrucciones actuales del SDK sin migrarlos.

</details>

### Ejercicio 2: Ejecuta una finalización de chat en streaming

Abre el ejemplo completo de la opción que elegiste y sigue estos pasos antes de ejecutarlo:

1. **Inicializa el administrador** y obtén un modelo por alias de su catálogo.
2. **Descarga y carga el modelo** para que esté listo para la inferencia.
3. **Elige la ruta de la solicitud:** Python y C# usan el servicio web local y un cliente de OpenAI. JavaScript crea una `ChatSession`, por lo que no inicia el servicio web.
4. **Envía una finalización de chat** con el modelo cargado. Imprime cada fragmento de texto a medida que llega y luego limpia los recursos.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Lee el archivo [`foundry-local.py`](../../../python/foundry-local.py)y luego ejecútalo desde el directorio `python` :

```bash
python foundry-local.py
```

Busca `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, y `model.download()` / `model.load()`. Después de `manager.start_web_service()`, el ejemplo construye la URL base de OpenAI a partir de `manager.urls[0]`. La clave de API es un marcador de posición para este punto de conexión local.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Lee el archivo [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)y luego ejecútalo desde el directorio `javascript` :

```bash
node foundry-local.mjs
```

El administrador es el valor devuelto por `FoundryLocalManager.create()`. El ejemplo obtiene y carga un modelo mediante `manager.catalog`, y luego crea un `ChatSession` y un `Request`. Su bucle `for await` imprime los elementos de texto de `processStreamingRequest()`. La sesión, el modelo y el administrador se limpian en `finally`.

</details>

<details>
<summary><b>💜 C# -# - <code>csharp/BasicChat.cs</code></b></summary>

Lee el archivo [`BasicChat.cs`](../../../csharp/BasicChat.cs). El enrutador del repositorio ejecuta este ejemplo desde el directorio `csharp` :

```bash
dotnet run chat
```

Sigue `CreateAsync`, la búsqueda en el catálogo, la descarga y la carga; luego realiza la llamada de OpenAI `ChatClient` . Para ver otro ejemplo actual, consulta el [ejemplo oficial de servidor web de C# #](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Deberías ver una respuesta a una pregunta sobre la proporción áurea. La redacción exacta puede variar. En la primera ejecución, la descarga de un modelo o de proveedores de ejecución puede tardar; si un alias no está disponible, elige otro modelo de chat del catálogo.

> **Solución de problemas:** Si el cliente de OpenAI no puede conectarse, comprueba que el servicio web se haya iniciado antes de leer su URL y que el cliente use esa URL con `/v1`. No sustituyas el puerto por uno supuesto. Para consultar la configuración actual y el registro de proveedores, compara los [ejemplos oficiales de integración](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

En Windows, si la salida redirigida de Python produce `UnicodeEncodeError`, establece `$env:PYTHONIOENCODING = "utf-8"` en PowerShell antes de ejecutar el ejemplo. Las respuestas del modelo pueden contener caracteres que no estén en la codificación predeterminada del terminal.

### Ejercicio 3: Experimenta con las instrucciones

Cuando el ejemplo se ejecute, cambia una cosa cada vez y compara los resultados:

1. Cambia la pregunta del usuario. ¿Qué información necesita el modelo para responderla?
2. Añade un mensaje del sistema que describa el rol del asistente y luego conserva la misma pregunta del usuario.
3. Prueba una finalización sin streaming: el cliente devuelve la respuesta completa en lugar de imprimir fragmentos a medida que llegan. Sigue la [guía de integración](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) correspondiente a tu lenguaje y al SDK instalado.
4. Cambia el alias por otro modelo de chat disponible. Compara el tiempo de respuesta y la calidad, no solo el tamaño de la descarga.

Un alias es el nombre abreviado que se usa para buscar en el catálogo; `model.id` identifica la variante seleccionada. Los clientes HTTP usan ese ID en sus solicitudes, mientras que la sesión nativa de JavaScript se crea a partir del objeto del modelo.

### Ejercicio 4: Prueba el chat nativo

Los ejemplos de Python y C# anteriores usan un punto de conexión HTTP local. El ejemplo de JavaScript usa el chat nativo, que se ejecuta en el mismo proceso y no requiere iniciar ese punto de conexión. Esto resulta útil cuando la aplicación no necesita un cliente HTTP externo.

Las API varían según la generación del SDK. La versión 2.5.0 del paquete de JavaScript admite `ChatSession`; su `ChatClient` directo anterior está obsoleto. La [guía de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) muestra sesiones nativas. Usa el ejemplo completo y las versiones de dependencias correspondientes a la API que elijas.

---

## Ideas clave

| Concepto | Lo aprendido |
|---------|------------------|
| Plano de control | Foundry Local prepara y administra el modelo. |
| Plano de datos | El cliente de inferencia envía una instrucción y recibe una respuesta. |
| Punto de conexión dinámico | Lee la URL del servicio después del inicio y úsala con `/v1`. |
| Streaming | La respuesta llega en fragmentos en lugar de como un único mensaje completo. |
| Compatibilidad | Foundry Local admite interfaces compatibles con OpenAI; las características y los modelos pueden variar. |
| Chat nativo | La inferencia en el mismo proceso es una alternativa al cliente HTTP local. |

## Recursos

- [Referencia actual del SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guía de migración del SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integración de inferencia compatible con OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Finalizaciones de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Pasos siguientes

Continúa con [la parte 4: Creación de una aplicación RAG](part4-rag-fundamentals.md) para aprender a fundamentar las respuestas de un modelo local en tus propios documentos.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->