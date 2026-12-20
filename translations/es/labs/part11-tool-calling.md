![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 11: Llamadas a herramientas con modelos locales

> **Objetivo:** Permitir que tu modelo local llame a funciones externas (herramientas) para que pueda obtener datos en tiempo real, realizar cálculos o interactuar con API, todo de forma privada en tu dispositivo.

## ¿Qué son las llamadas a herramientas?

Las llamadas a herramientas (también conocidas como **llamadas a funciones**) permiten que un modelo de lenguaje solicite la ejecución de funciones que tú defines. En lugar de adivinar una respuesta, el modelo reconoce cuándo una herramienta podría ser útil y devuelve una solicitud estructurada para que tu código la ejecute. Tu aplicación ejecuta la función, envía el resultado de vuelta y el modelo incorpora esa información a su respuesta final.

![Flujo de llamadas a herramientas](../../../images/tool-calling-flow.svg)

Este patrón es esencial para crear agentes que puedan:

- **Buscar datos en tiempo real** (el tiempo, cotizaciones bursátiles, consultas a bases de datos)
- **Realizar cálculos precisos** (matemáticas, conversiones de unidades)
- **Realizar acciones** (enviar correos electrónicos, crear tickets, actualizar registros)
- **Acceder a sistemas privados** (API internas, sistemas de archivos)

---

## Cómo funcionan las llamadas a herramientas

El flujo de llamadas a herramientas consta de cuatro etapas:

| Etapa | Qué ocurre |
|-------|-------------|
| **1. Definir herramientas** | Describes las funciones disponibles mediante JSON Schema: nombre, descripción y parámetros |
| **2. El modelo decide** | El modelo recibe tu mensaje junto con las definiciones de las herramientas. Si una herramienta pudiera ser útil, devuelve una `tool_calls` respuesta en lugar de una respuesta de texto |
| **3. Ejecutar localmente** | Tu código analiza la llamada a la herramienta, ejecuta la función y recopila el resultado |
| **4. Respuesta final** | Envías el resultado de la herramienta al modelo, que genera su respuesta final |

> **Punto clave:** El modelo nunca ejecuta código. Solo *solicita* que se llame a una herramienta. Tu aplicación decide si acepta esa solicitud; así mantienes el control total.

---

## ¿Qué modelos admiten llamadas a herramientas?

No todos los modelos admiten llamadas a herramientas. El catálogo incluye modelos como `qwen2.5-0.5b`, `qwen3-0.6b` y `phi-4-mini` que anuncian esta capacidad. La disponibilidad, las capacidades y los tamaños de descarga pueden variar según la variante y cambiar a medida que se actualiza el catálogo.

Comprueba el modelo que piensas usar:

```bash
foundry model info qwen2.5-0.5b -o json
```

Busca `supportsToolCalling` y revisa la variante seleccionada antes de ejecutar un ejemplo. Este laboratorio usa `qwen2.5-0.5b`; incluso un modelo compatible puede generar una llamada a herramienta inesperada o decidir no llamar a ninguna.

---

## Objetivos de aprendizaje

Al terminar este laboratorio podrás:

- Explicar el patrón de llamadas a herramientas y por qué es importante para los agentes de IA
- Definir esquemas de herramientas con el formato de llamadas a funciones de OpenAI
- Gestionar el flujo de conversación de llamadas a herramientas de varios turnos
- Ejecutar llamadas a herramientas localmente y devolver los resultados al modelo
- Elegir el modelo adecuado para situaciones que requieren llamadas a herramientas

---

## Requisitos previos

| Requisito | Detalles |
|-------------|---------|
| **CLI de Foundry Local** | Instalada y en tu `PATH` ([Parte 1](part1-getting-started.md)) |
| **SDK de Foundry Local** | Python, JavaScript o C# SDK instalado ([Parte 2](part2-foundry-local-sdk.md)) |
| **Un modelo con llamadas a herramientas** | qwen2.5-0.5b (se descargará automáticamente) |

---

## Ejercicios

### Ejercicio 1 — Comprender el flujo de llamadas a herramientas

Antes de escribir código, estudia este diagrama de secuencia:

![Diagrama de secuencia de llamadas a herramientas](../../../images/tool-calling-sequence.svg)

**Observaciones clave:**

1. Defines las herramientas de antemano como objetos JSON Schema
2. La respuesta del modelo contiene `tool_calls` en lugar de contenido normal
3. Cada llamada a una herramienta tiene un `id` único al que debes hacer referencia al devolver los resultados
4. El modelo ve todos los mensajes anteriores *además de* los resultados de las herramientas al generar la respuesta final
5. En una misma respuesta pueden producirse varias llamadas a herramientas

> **Debate:** ¿Por qué el modelo devuelve llamadas a herramientas en lugar de ejecutar las funciones directamente? ¿Qué ventajas de seguridad ofrece esto?

---

### Ejercicio 2 — Definir esquemas de herramientas

Las herramientas se definen mediante el formato estándar de llamadas a funciones de OpenAI. Cada herramienta necesita:

- **`type`**: Siempre `"function"`
- **`function.name`**: Un nombre de función descriptivo (por ejemplo, `get_weather`)
- **`function.description`**: Una descripción clara: el modelo la usa para decidir cuándo llamar a la herramienta
- **`function.parameters`**: Un objeto JSON Schema que describa los argumentos esperados

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **Prácticas recomendadas para las descripciones de herramientas:**
> - Sé específico: «Obtener el tiempo actual de una ciudad» es mejor que «Obtener el tiempo»
> - Describe los parámetros con claridad: el modelo lee estas descripciones para completar los valores correctos
> - Indica qué parámetros son obligatorios y cuáles opcionales; esto ayuda al modelo a decidir qué debe preguntar

---

### Ejercicio 3 — Ejecutar los ejemplos de llamadas a herramientas

Cada ejemplo de lenguaje define dos herramientas (`get_weather` y `get_population`), envía una pregunta que podría activar el uso de herramientas, ejecuta localmente cualquier herramienta solicitada y envía el resultado de vuelta para obtener una respuesta final.

Las herramientas de ejemplo devuelven **datos simulados**: el tiempo está codificado de forma fija y los valores de población provienen de una pequeña tabla de consulta. No se conectan a un servicio meteorológico ni obtienen información en tiempo real. Además, el modelo puede optar por no usar una herramienta, devolver una respuesta vacía o dar una respuesta final inexacta; por eso, compara su respuesta con el resultado mostrado por la herramienta. Una solicitud de función impresa como texto normal no es una llamada estructurada a una herramienta y los ejemplos no la ejecutan.

<details>
<summary><strong>🐍 Python</strong></summary>

**Requisitos previos:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Ejecutar:**
```bash
python foundry-local-tool-calling.py
```

> **Solución de problemas:** En Windows, si la salida redirigida genera `UnicodeEncodeError`, ejecuta `$env:PYTHONIOENCODING = "utf-8"` en PowerShell antes de iniciar el ejemplo.

**Salida esperada:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Recorrido del código** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**Requisitos previos:**
```bash
cd javascript
npm install
```

**Ejecutar:**
```bash
node foundry-local-tool-calling.mjs
```

**Salida esperada:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Recorrido del código** (`javascript/foundry-local-tool-calling.mjs`):

El SDK de Foundry Local carga el modelo e inicia el servicio local. El ejemplo pasa `model.id` como `modelId` a una función auxiliar, que utiliza el SDK de OpenAI para enviar los mensajes y las definiciones de herramientas:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

El resto del ejemplo comprueba `assistantMessage.tool_calls`, ejecuta cada función local solicitada y envía los resultados de vuelta al modelo. La salida varía según el modelo y la ejecución; verifica la respuesta final comparándola con el resultado de la herramienta.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Requisitos previos:**
```bash
cd csharp
dotnet restore
```

**Ejecutar:**
```bash
dotnet run toolcall
```

**Salida esperada:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Recorrido del código** (`csharp/ToolCalling.cs`):

C# usa el asistente `ChatTool.CreateFunctionTool` para definir herramientas:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### Ejercicio 4 — El flujo de conversación de llamadas a herramientas

Comprender la estructura de los mensajes es fundamental. Aquí se muestra el flujo completo, con la matriz `messages` en cada etapa:

**Etapa 1 — Solicitud inicial:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Etapa 2 — El modelo responde con tool_calls (no contenido):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**Etapa 3 — Añades el mensaje del asistente Y el resultado de la herramienta:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**Etapa 4 — El modelo genera la respuesta final usando el resultado de la herramienta.**

> **Importante:** El `tool_call_id` en el mensaje de la herramienta debe coincidir con el `id` de la llamada a la herramienta. Así es como el modelo asocia los resultados con las solicitudes.

---

### Ejercicio 5 — Varias llamadas a herramientas

Un modelo puede solicitar varias llamadas a herramientas en una sola respuesta. Prueba a cambiar el mensaje del usuario para activar varias llamadas:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

El modelo puede devolver dos `tool_calls` : una para `get_weather` y otra para `get_population`. El ejemplo gestiona varias llamadas recorriéndolas en un bucle, pero el modelo podría elegir hacer menos llamadas o responder directamente.

> **Pruébalo:** Modifica el mensaje del usuario y vuelve a ejecutar el ejemplo. ¿El modelo llama a ambas herramientas?

---

### Ejercicio 6 — Añadir tu propia herramienta

Amplía uno de los ejemplos con una herramienta nueva. Por ejemplo, añade una herramienta `get_time` :

1. Define el esquema de la herramienta:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. Añade la lógica de ejecución:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Añade la herramienta a la matriz `tools` y prueba con: «¿Qué hora es en Tokio?»

> **Desafío:** Añade una herramienta que realice un cálculo, como una `convert_temperature` que convierta entre Celsius y Fahrenheit. Pruébala con: «Convierte 100 °F a Celsius».

---

### Ejercicio 7 — Comparar clientes locales de llamadas a herramientas

Los ejemplos de Python y JavaScript usan el SDK de OpenAI con el endpoint REST local de Foundry Local. El SDK de Foundry Local también ofrece una API de sesión nativa que no requiere un cliente HTTP.

Compara el ciclo de solicitudes y resultados de herramientas del ejemplo con el ejemplo de JavaScript en [Usar llamadas a herramientas con Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). En ambos enfoques, tu aplicación gestiona la función solicitada y devuelve su resultado al modelo.

---

### Ejercicio 8 — Comprender tool_choice

El parámetro `tool_choice` indica cómo debe usar las herramientas el modelo:

| Valor | Comportamiento |
|-------|-----------|
| `"auto"` | El modelo decide si llama a una herramienta (predeterminado) |
| `"none"` | El modelo no llamará a ninguna herramienta, aunque se le proporcionen |
| `"required"` | Solicitar al menos una llamada a una herramienta (mejor esfuerzo) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Solicitar la herramienta indicada (mejor esfuerzo) |

Prueba cada opción en el ejemplo de Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Nota:** La compatibilidad varía según el modelo. Las opciones `"required"` y de función con nombre son de mejor esfuerzo, así que comprueba siempre si la respuesta contiene llamadas a herramientas antes de procesarla.

---

## Problemas habituales

| Problema | Solución |
|---------|----------|
| El modelo nunca llama a las herramientas | Comprueba que el modelo admita llamadas a herramientas y prueba una solicitud que necesite una de las herramientas definidas. |
| `tool_call_id` no coincide | Usa siempre el `id` de la respuesta de la llamada a la herramienta, no un valor codificado de forma fija |
| El modelo devuelve JSON mal formado en `arguments` | Los modelos más pequeños producen ocasionalmente JSON no válido. Incluye `JSON.parse()` en un bloque try/catch |
| El modelo llama a una herramienta inexistente | Añade un controlador predeterminado en tu `execute_tool` función |
| Bucle infinito de llamadas a herramientas | Establece un número máximo de rondas (por ejemplo, 5) para evitar bucles descontrolados |

---

## Conclusiones clave

1. **Las llamadas a herramientas** permiten que los modelos soliciten la ejecución de funciones en lugar de adivinar respuestas
2. El modelo **nunca ejecuta código**; tu aplicación decide qué ejecutar
3. Las herramientas se definen como objetos **JSON Schema** que siguen el formato de llamadas a funciones de OpenAI
4. La conversación sigue un patrón de **varios turnos**: usuario, luego asistente (tool_calls), luego herramienta (resultados), luego asistente (respuesta final)
5. Comprueba siempre que el **modelo y la variante elegidos admitan llamadas a herramientas**.
6. Usa un endpoint local compatible con OpenAI o la API de sesión nativa del SDK para enviar solicitudes de llamadas a herramientas

---

Continúa a [Parte 12: Crear una interfaz web para Zava Creative Writer](part12-zava-ui.md) para añadir una interfaz de usuario basada en navegador a la canalización multiagente, con transmisión en tiempo real.

---

[← Parte 10: Modelos personalizados](part10-custom-models.md) | [Parte 12: Interfaz de usuario de Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->