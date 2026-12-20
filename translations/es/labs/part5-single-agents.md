![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 5: Creación de agentes de IA con Agent Framework

> **Objetivo:** Crear un agente con instrucciones y un rol definido, impulsado por un modelo local de Foundry Local.

## ¿Qué es un agente de IA?

En la parte 3 enviaste un prompt a un modelo. Un agente añade instrucciones y una forma de ejecutar tareas con ese modelo: por ejemplo, puedes pedirle que actúe como un revisor de código servicial. Algunos agentes también pueden usar herramientas o mantener el historial de la conversación, pero esas capacidades deben configurarse; la palabra «agente» no las garantiza.

En este laboratorio ejecutarás un agente, cambiarás su rol y explorarás cómo conservar el contexto entre turnos. El modelo sigue generando la respuesta, así que comprueba los resultados importantes.

![Patrón ChatAgent](../../../translated_images/es/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) proporciona abstracciones de agentes para distintos proveedores de modelos. Python utiliza su integración con Foundry Local. C# envuelve un cliente de chat genérico compatible con OpenAI, dirigido al servicio local; la [guía de integración de Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) actualmente no incluye un proveedor nativo de .NET. En cambio, el ejemplo de JavaScript implementa un pequeño **a mano** `ChatAgent` sobre el cliente de OpenAI; no es una integración con Agent Framework.

| Concepto | En este taller |
|---------|------------------|
| Cliente | Conecta el agente a un modelo local. |
| Instrucciones | Describen el rol y el comportamiento deseado. |
| Ejecución | Envía una tarea y recibe una respuesta. |
| Sesión o historial | Conserva los turnos anteriores cuando se reutiliza explícitamente. |

---

## Ejercicios

### Ejercicio 1: Comprender el patrón de agente

Un agente combina un cliente de modelo con instrucciones y una invocación. Las instrucciones son distintas del mensaje del usuario: describen el rol continuo del agente, mientras que el mensaje del usuario le asigna una tarea para esta ejecución.

Piensa en un revisor de código. Sus instrucciones podrían pedirle comentarios constructivos; el mensaje del usuario proporciona el código que debe revisar. ¿Cómo podría cambiar la respuesta si las instrucciones pidieran en cambio un resumen breve?

### Ejercicio 2: Ejecutar el ejemplo de un solo agente

Elige un lenguaje. La primera ejecución puede descargar un modelo y proveedores de ejecución, así que reserva tiempo y espacio en disco. Los ejemplos usan alias distintos: Python usa `phi-4-mini`; JavaScript y C# usan `phi-3.5-mini`. Si un alias no está disponible, elige un modelo de chat compatible de `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Usa Python 3.11–3.14. Desde la raíz del repositorio, configura el entorno del taller:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

En macOS o Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Lee [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Importa `Agent` de `agent_framework` y `FoundryLocalClient` de `agent_framework.foundry`, crea `FoundryLocalClient(model=alias)`y se lo pasa a `Agent(client=client, ...)`. Imprime `result.text`y luego usa `agent.run(..., stream=True)` para una respuesta transmitida en flujo. El cliente prepara el modelo y el servicio HTTP local; el ejemplo cierra el cliente y el administrador al apagarse. Consulta la [integración oficial de Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Usa Node.js 22 o posterior. Lee [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` devuelve el administrador, que inicia el servicio web. El ejemplo carga el modelo y construye un cliente de OpenAI usando la URL detectada y `/v1`. Su propio `ChatAgent` envía las instrucciones, el historial guardado y el mensaje del usuario; guarda cada turno en una matriz en memoria.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Lee [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). El ejemplo prepara los proveedores de ejecución y un modelo, inicia un servicio local y crea un cliente de OpenAI `ChatClient` que apunta a la URL detectada. `AsAIAgent()` envuelve ese cliente como un agente de Agent Framework `AIAgent`. `RunAsync()` devuelve una respuesta; `RunStreamingAsync()` genera actualizaciones. El proyecto apunta a .NET 10 y hace referencia a `Microsoft.Agents.AI.OpenAI` 1.28.0. Para versiones más recientes, consulta las [notas de la versión de Agent Framework](https://github.com/microsoft/agent-framework/releases) y la [integración oficial de OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Resultado esperado:** Python y C# imprimen un chiste completo y una respuesta transmitida en flujo. El ejemplo de JavaScript imprime una respuesta completa. La redacción varía según el modelo y la ejecución.

> **Solución de problemas:** Si no se encuentra el modelo o no se carga, comprueba los alias disponibles y el hardware en las partes 1 y 2. Comprueba las versiones de las dependencias en el manifiesto del proyecto seleccionado, en lugar de combinar ejemplos de SDK antiguos.

### Ejercicio 3: Cambiar la personalidad

Las instrucciones ayudan a dar forma a la respuesta de un agente. Prueba uno de los siguientes roles reemplazando el `instructions` texto del ejemplo que hayas elegido:

| Personalidad | Ejemplo de instrucciones |
|---------|----------------------|
| Revisor de código | «Ofrece comentarios constructivos sobre la legibilidad y la corrección». |
| Guía de viajes | «Sugiere actividades para un visitante y explica brevemente cada opción». |
| Tutor socrático | «Guía al estudiante con preguntas en vez de darle la respuesta de inmediato». |
| Redactor técnico | «Explica claramente las ideas técnicas e incluye un ejemplo breve». |

1. Cambia el prompt del usuario para que se ajuste al rol.
2. Vuelve a ejecutar el ejemplo y compara la respuesta con la original.
3. Haz las instrucciones más específicas e inténtalo una vez más.

**Resultado esperado:** La respuesta debería reflejar el nuevo rol, aunque una instrucción no garantiza que el resultado sea correcto ni que cumpla con lo pedido.

### Ejercicio 4: Conservar el contexto entre turnos

Las instrucciones de un agente no implican automáticamente que llamadas independientes compartan una conversación. Una **sesión** mantiene el contexto de una conversación; reutilízala en ambas llamadas. Los ejemplos de un solo agente del taller para Python y C# no pasan una sesión compartida, así que sus dos llamadas no deben presentarse como una demostración de memoria. Para este ejercicio, cambia las instrucciones del agente a «Eres un asistente servicial» antes de reemplazar las llamadas.

En el ejemplo de Python, después de crear `agent`, reemplaza los bloques de demostración de transmisión no continua y en flujo dentro de `try` por lo siguiente:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

En el ejemplo de C# , después de crear `joker`, reemplaza el código desde `var prompt` hasta la salida transmitida en flujo por lo siguiente:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Estas son adiciones dentro de los métodos existentes del ejemplo, no archivos independientes. En JavaScript, el ejemplo de un solo agente ya conserva `this.history`. Reemplaza la llamada `agent.run()` y la instrucción de impresión existentes, antes de la limpieza, por lo siguiente:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Ambas llamadas usan la misma instancia del agente. Su historial solo está en memoria y se pierde cuando finaliza el proceso.

**Resultado esperado:** La segunda respuesta puede usar el nombre del primer turno. Si no lo hace, inspecciona los mensajes o la sesión e inténtalo de nuevo; las respuestas generadas no son deterministas. Consulta [Conversaciones y memoria de Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Ejercicio 5: Solicitar una salida estructurada

Pide al agente que devuelva un objeto JSON con los campos `sentiment` y `summary` para una oración breve. El siguiente ejercicio de Python se basa en el ejemplo existente de un solo agente: añade `import json` cerca de las importaciones, cambia las instrucciones del agente a `Return only JSON with string fields sentiment and summary.`y reemplaza las llamadas de demostración dentro de `try` por lo siguiente:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

En JavaScript o C#, aplica el mismo cambio a las instrucciones y usa el texto devuelto por el ejemplo con `JSON.parse` o `System.Text.Json.JsonDocument.Parse`, respectivamente. Gestiona los errores de análisis y comprueba que ambos campos existan y contengan cadenas antes de usarlos. Ejecuta el ejemplo varias veces y compara las respuestas sin procesar si falla la validación.

**Resultado esperado:** Puede que obtengas un objeto JSON útil, pero las instrucciones por sí solas no imponen un esquema ni garantizan una respuesta válida. Nunca consideres la confianza que declara el propio modelo como una probabilidad calibrada. Para conocer las opciones de salida estructurada compatibles, consulta la [guía de salida estructurada de Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Conclusiones principales

| Concepto | Lo que aprendiste |
|---------|-----------------|
| Rol | Las instrucciones orientan el comportamiento, pero no lo garantizan. |
| Framework y código personalizado | Python y C# usan Agent Framework; JavaScript implementa su propio contenedor. |
| Conversación | Reutiliza una sesión o conserva explícitamente el historial para mantener el contexto. |
| Salida estructurada | Analiza y valida la salida del modelo, incluso cuando se solicita JSON. |
| Ejecución local | Foundry Local ejecuta el modelo en el dispositivo; las descargas iniciales requieren conectividad. |

## Pasos siguientes

Continúa a [Parte 6: Flujos de trabajo multiagente](part6-multi-agent-workflows.md) para conectar agentes especializados en una canalización.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->