![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 6: Flujos de trabajo multiagente

> **Objetivo:** Conecta agentes especializados en un flujo de trabajo local y secuencial, y comprende cómo se transmite la información entre ellos.

## ¿Por qué usar varios agentes?

En la parte 5 asignaste un rol a un agente. Un flujo de trabajo multiagente divide una tarea más amplia en roles más pequeños: por ejemplo, un agente propone notas, otro redacta un borrador y un tercero lo revisa.

Esta separación facilita la inspección de cada paso, pero no garantiza que los resultados sean precisos. Cada agente puede repetir errores o introducir otros, así que verifica las afirmaciones importantes con fuentes fiables.

![Flujo de trabajo multiagente](../../../translated_images/es/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Patrón | Descripción |
|---------|-------------|
| Secuencial | El resultado de un paso se convierte en la entrada del siguiente. |
| Bucle de retroalimentación | Los comentarios de un evaluador desencadenan una revisión, sujeta a una regla de finalización. |
| Modelo compartido | Los agentes usan el mismo modelo o punto de conexión local, pero reciben instrucciones diferentes. Esto no comparte automáticamente sus historiales de conversación. |
| Traspaso estructurado | Una estructura validada, como un objeto JSON, puede facilitar el procesamiento de los resultados. |

---

## Ejercicios

### Ejercicio 1: ejecuta la canalización multiagente

Los ejemplos utilizan una secuencia de Investigador → Redactor → Editor. Elige un lenguaje y ejecuta el ejemplo completo desde la raíz del repositorio. Las descargas iniciales del modelo y del proveedor de ejecución pueden tardar.

<details>
<summary><strong>🐍 Python</strong></summary>

Con Python 3.11–3.14, configura el entorno del taller:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

En macOS o Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Lee [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Crea tres instancias de Agent Framework `Agent` que utilizan un mismo `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Lee [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Utiliza tres instancias de la implementación manual incluida en el ejemplo `ChatAgent`, no Microsoft Agent Framework. Las instancias comparten un cliente de OpenAI dirigido al servicio local; este contenedor multiagente no conserva el historial de conversación.

Usa Node.js 22 o una versión posterior, según lo especificado en el `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Lee [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Utiliza `AsAIAgent()` para crear tres agentes de Agent Framework a partir de un cliente de chat local de OpenAI. El proyecto está dirigido a .NET 10.

</details>

**Resultado esperado:** El programa imprime notas de investigación, un borrador y un dictamen editorial. El ejemplo de Python utiliza `phi-4-mini`; los ejemplos de JavaScript y C# utilizan `phi-3.5-mini`. Los resultados y la disponibilidad de los modelos pueden variar. Si es necesario, elige otro alias de chat disponible.

### Ejercicio 2: sigue los traspasos

Busca estas tres llamadas en tu ejemplo y sigue el flujo de datos:

1. El **Investigador** recibe el tema y produce notas.
2. El **Redactor** recibe esas notas y redacta un artículo.
3. El **Editor** recibe tanto las notas como el borrador y emite un dictamen.

En Python y JavaScript, los traspasos usan el `.text`del resultado anterior; C# interpela los objetos de respuesta devueltos en la siguiente instrucción. El código llama explícitamente a cada agente en orden. Aunque Python y C# utilizan Agent Framework, **agentes**, ninguno de estos tres ejemplos crea un flujo de trabajo de Agent Framework: la secuenciación está escrita manualmente en el código de la aplicación.

**Resultado esperado:** Puedes identificar exactamente qué texto recibe cada agente. En estos ejemplos, el Investigador no tiene una herramienta de búsqueda web: su «investigación» se genera a partir de los conocimientos existentes del modelo y no constituye evidencia verificada. El Editor puede comparar el borrador con las notas, pero no puede determinar de forma independiente si las notas son verdaderas.

> **Consejo:** Un dictamen de `ACCEPT` o `REVISE` es solo texto generado en este caso. Los ejemplos lo imprimen, pero no lo analizan, no vuelven a intentarlo ni hacen cumplir reglas de publicación.

### Ejercicio 3: añade un cuarto agente

Amplía una copia del ejemplo elegido y añade un redactor de titulares después de la llamada al editor. Indícale que proponga tres titulares distintos y pásale el borrador. Sigue el mismo patrón de construcción que los agentes existentes: en Python `Agent(client=client, ...)`, en JavaScript `new ChatAgent({ client, modelId: model.id, ... })`o en C# `chatClient.AsAIAgent(...)`.

Inserta el ejemplo correspondiente después de imprimir el dictamen del editor, pero antes de limpiar los recursos. Estos fragmentos utilizan las variables que ya crean los ejemplos; no son programas independientes.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Mantén el fragmento dentro del `try` bloque existente para que el cliente siga abierto.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Resultado esperado:** El nuevo paso imprime sugerencias de titulares basadas en el borrador. En la secuencia existente, se ejecuta independientemente del dictamen del editor. Si quieres que se ejecute solo tras la aprobación, implementa y valida esa decisión explícitamente, en lugar de suponer que un dictamen en texto es fiable.

Como alternativa, podrías añadir un «verificador de datos» que compare las afirmaciones con las notas proporcionadas. Descríbelo como un **verificador de coherencia** a menos que tenga acceso a fuentes independientes y fiables.

### Ejercicio 4: diseña un flujo de trabajo

Elige un ámbito y describe las entradas y salidas de cada rol antes de escribir código:

| Ámbito | Secuencia de ejemplo |
|--------|------------------|
| Revisión de código | Analista → Revisor → Resumidor |
| Atención al cliente | Clasificador → Respondedor → Verificador de calidad |
| Educación | Creador de cuestionarios → Respondedor → Calificador |
| Análisis de datos | Intérprete → Analista → Informador |

1. Define tres roles y sus instrucciones.
2. Decide qué información se transmite a cada paso y qué ocurre si falta una respuesta.
3. Implementa una versión secuencial usando el ejemplo de tu lenguaje.
4. Si quieres, añade un bucle de revisión con un número máximo de intentos y un resultado claro para cuando se alcance el límite.

**Resultado esperado:** Puedes explicar el orden de las llamadas, el contexto que recibe cada rol y cuándo se detiene el flujo de trabajo. Añadir un bucle de retroalimentación es una ampliación, no una función ya presente en el ejemplo.

---

## Patrones de orquestación

### Canalización secuencial

![Canalización secuencial](../../../translated_images/es/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

En una canalización secuencial, cada etapa se ejecuta después de la anterior. Es fácil depurarla porque puedes inspeccionar cada traspaso.

### Bucle de retroalimentación

![Bucle de retroalimentación](../../../translated_images/es/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Un revisor puede solicitar otro intento. Implementa una decisión explícita, un límite de intentos y un manejo de errores; el dictamen de un modelo por sí solo no es un mecanismo de control fiable.

### Contexto compartido

![Contexto compartido](../../../translated_images/es/part6-shared-context.63704188ab4995e4.webp)

Un cliente o modelo compartido evita repetir la configuración, pero no comparte por sí mismo el historial de conversación. Los ejemplos pasan explícitamente las notas y el borrador en las instrucciones. Para canalizaciones más grandes, [la orquestación secuencial de Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) ofrece herramientas para crear flujos de trabajo; sus traspasos de conversación son distintos de los de estas instrucciones escritas manualmente, así que consulta la guía en lugar de dar por sentado que el comportamiento es idéntico.

---

## Conclusiones clave

| Concepto | Lo aprendido |
|---------|-----------------|
| Especialización | Las instrucciones asignan un rol distinto a cada agente. |
| Traspasos | El código de la aplicación pasa los resultados seleccionados a los pasos posteriores. |
| Orquestación | Los ejemplos llaman a los agentes secuencialmente; no utilizan un generador de flujos de trabajo de un marco. |
| Verificación | La investigación generada y los dictámenes editoriales requieren comprobaciones independientes. |
| Retroalimentación | Los reintentos y las condiciones de finalización deben implementarse explícitamente. |

## Recursos

- [Integración de Foundry Local con Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integración de OpenAI con Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Orquestación secuencial](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Pasos siguientes

Continúa con [Parte 7: Zava, escritor creativo](part7-zava-creative-writer.md) para explorar una aplicación multiagente más amplia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->