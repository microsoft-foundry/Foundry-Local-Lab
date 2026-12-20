![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 8: Desarrollo guiado por evaluación con Foundry Local

> **Objetivo:** Crear un marco de evaluación que pruebe y califique sistemáticamente tus agentes de IA, usando el mismo modelo local tanto para el agente evaluado como para el juez, para que puedas iterar sobre las indicaciones con confianza antes de publicar.

## ¿Por qué el desarrollo guiado por evaluación?

Al crear agentes de IA, «parece más o menos correcto» no es suficiente. **El desarrollo guiado por evaluación** trata los resultados de los agentes como código: primero escribes pruebas, mides la calidad y solo publicas cuando las puntuaciones alcanzan un umbral.

En Zava Creative Writer (Parte 7), el **agente Editor** ya actúa como un evaluador ligero: decide entre ACCEPT y REVISE. Este laboratorio formaliza ese patrón en un marco de evaluación repetible que puedes aplicar a cualquier agente o canalización.

| Problema | Solución |
|---------|----------|
| Los cambios en las indicaciones degradan la calidad sin que te des cuenta | **Conjunto de datos de referencia** detecta regresiones |
| Sesgo de «funciona en un ejemplo» | **Varios casos de prueba** revelan casos límite |
| Evaluación subjetiva de la calidad | **Puntuación basada en reglas + LLM como juez** proporciona cifras |
| No hay forma de comparar variantes de indicaciones | **Ejecuciones de evaluación en paralelo** con puntuaciones agregadas |

---

## Conceptos clave

### 1. Conjuntos de datos de referencia

Un **conjunto de datos de referencia** es una colección seleccionada de casos de prueba con resultados esperados conocidos. Cada caso de prueba incluye:

- **Entrada**: La indicación o pregunta que se envía al agente
- **Resultado esperado**: Lo que debería incluir una respuesta correcta o de alta calidad (palabras clave, estructura, datos)
- **Categoría**: Agrupación para los informes (por ejemplo, «exactitud factual», «tono», «integridad»)

### 2. Comprobaciones basadas en reglas

Comprobaciones rápidas y deterministas que no requieren un LLM:

| Comprobación | Qué evalúa |
|-------|--------------|
| **Límites de longitud** | La respuesta no es demasiado corta (escueta) ni demasiado larga (divagante) |
| **Palabras clave obligatorias** | La respuesta menciona los términos o entidades esperados |
| **Validación del formato** | El JSON se puede analizar y hay encabezados Markdown |
| **Contenido prohibido** | Sin nombres de marcas inventados ni menciones a la competencia |

### 3. LLM como juez

Usa el **mismo modelo local** para calificar sus propios resultados (o los resultados de una variante distinta de la indicación). El juez recibe:

- La pregunta original
- La respuesta del agente
- Los criterios de calificación

Y devuelve una puntuación estructurada. Esto refleja el patrón del Editor de la Parte 7, pero aplicado sistemáticamente a un conjunto de pruebas.

### 4. Ciclo de iteración guiado por la evaluación

![Ciclo de iteración guiado por la evaluación](../../../images/eval-loop-flowchart.svg)

---

## Requisitos previos

| Requisito | Detalles |
|-------------|---------|
| **SDK de Foundry Local** | Los ejemplos usan directamente el SDK; instalar la CLI de Foundry Local es opcional. Descargan `phi-3.5-mini` si todavía no está en la caché, así que permite el acceso a Internet y suficiente espacio en disco la primera vez que se ejecuten. |
| **Plataforma compatible** | Windows 11, versión 24H2 (compilación 26100) o posterior; el SDK también es compatible con macOS y Linux en arquitecturas compatibles. Consulta la [referencia del SDK de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) para obtener detalles sobre las plataformas. |
| **Entorno de ejecución del lenguaje** | Usa el entorno de ejecución de la ruta que hayas elegido: **Python 3.11–3.14**, **Node.js 22 o posterior**, o el **.SDK de .NET 10**. |
| **Completadas las** | [Parte 5: Agentes individuales](part5-single-agents.md) y la [Parte 6: Flujos de trabajo multiagente](part6-multi-agent-workflows.md) |

---

## Ejercicios del laboratorio

### Ejercicio 1: Ejecutar el marco de evaluación

El taller incluye un ejemplo completo de evaluación que prueba un agente de Foundry Local con un conjunto de datos de referencia de preguntas sobre Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Configuración:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Ejecución:**
```bash
python foundry-local-eval.py
```

**Qué ocurre:**
1. Se conecta a Foundry Local y carga el modelo
2. Define un conjunto de datos de referencia con 5 casos de prueba (preguntas sobre productos de Zava)
3. Ejecuta dos variantes de indicaciones para cada caso de prueba
4. Califica cada respuesta con **comprobaciones basadas en reglas** (longitud, palabras clave, formato)
5. Califica cada respuesta con **LLM como juez** (el mismo modelo califica la calidad del 1 al 5)
6. Imprime una tabla de puntuaciones que compara ambas variantes de indicaciones

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Configuración:**
```bash
cd javascript
npm install
```

**Ejecución:**
```bash
node foundry-local-eval.mjs
```

**La misma canalización de evaluación:** conjunto de datos de referencia, ejecuciones con dos indicaciones, puntuación basada en reglas y con LLM, tabla de puntuaciones.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Configuración:**
```bash
cd csharp
dotnet restore
```

**Ejecución:**
```bash
dotnet run eval
```

**La misma canalización de evaluación:** conjunto de datos de referencia, ejecuciones con dos indicaciones, puntuación basada en reglas y con LLM, tabla de puntuaciones.

</details>

---

### Ejercicio 2: Comprender el conjunto de datos de referencia

Examina los casos de prueba definidos en el ejemplo de evaluación. Cada caso de prueba tiene:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Preguntas para considerar:**
1. ¿Por qué los valores esperados son **palabras clave** en lugar de oraciones completas?
2. ¿Cuántos casos de prueba necesitas para una evaluación fiable?
3. ¿Qué categorías añadirías para tu propia aplicación?

---

### Ejercicio 3: Comprender la puntuación basada en reglas frente a la puntuación con LLM como juez

El marco de evaluación utiliza **dos capas de puntuación**:

#### Comprobaciones basadas en reglas (rápidas y deterministas)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM como juez (matizado y cualitativo)

El mismo modelo local actúa como juez con una rúbrica estructurada:

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Preguntas para considerar:**
1. ¿Cuándo confiarías en las comprobaciones basadas en reglas más que en un LLM como juez?
2. ¿Puede un modelo juzgar su propio resultado de forma fiable? ¿Cuáles son las limitaciones?
3. ¿Cómo se compara esto con el patrón del agente Editor de la Parte 7?

---

### Ejercicio 4: Comparar variantes de indicaciones

El ejemplo ejecuta **dos variantes de indicaciones** con los mismos casos de prueba:

| Variante | Estilo de la indicación del sistema |
|---------|-------------------|
| **Línea base** | Genérica: «Eres un asistente útil» |
| **Especializada** | Detallada: «Eres un experto en Zava DIY que recomienda productos específicos y ofrece instrucciones paso a paso» |

Después de la ejecución, verás una tabla de puntuaciones como esta:

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

Estas cifras son ilustrativas, no resultados esperados. Si el juez devuelve un número JSON del 1 al 5 en lugar del objeto solicitado, los ejemplos registran la puntuación sin razonamiento. También señalan las respuestas que no son JSON y tienen una puntuación etiquetada o una puntuación en la primera línea. Otras respuestas no válidas detienen la evaluación en lugar de inventar una puntuación. Que una ejecución termine no garantiza que una ejecución posterior también termine o produzca las mismas puntuaciones. Las puntuaciones no demuestran la exactitud factual, así que inspecciona las respuestas y compáralas con referencias fiables.

**Ejercicios:**
1. Ejecuta la evaluación y anota las puntuaciones de cada variante
2. Modifica la indicación especializada para que sea aún más específica. ¿Mejora la puntuación?
3. Añade una tercera variante de indicación y compara las tres.
4. Prueba a cambiar el alias del modelo (por ejemplo, `phi-4-mini` frente a `phi-3.5-mini`) y compara los resultados.

---

### Ejercicio 5: Aplicar la evaluación a tu propio agente

Usa el marco de evaluación como plantilla para tus propios agentes:

1. **Define tu conjunto de datos de referencia**: escribe entre 5 y 10 casos de prueba con palabras clave esperadas.
2. **Escribe la indicación del sistema**: las instrucciones del agente que quieres probar.
3. **Ejecuta la evaluación**: y obtén las puntuaciones de referencia.
4. **Itera**: ajusta la indicación, vuelve a ejecutar y compara.
5. **Establece un umbral**: por ejemplo, «no publicar si la puntuación combinada es inferior a 0,75».

---

### Ejercicio 6: Relación con el patrón del Editor de Zava

Repasa el agente Editor de Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Este es el **mismo concepto** que el LLM como juez de la Parte 8, pero integrado en la canalización de producción en lugar de en un conjunto de pruebas sin conexión. Ambos patrones:

- Usan resultados JSON estructurados del modelo.
- Aplican criterios de calidad definidos en la indicación del sistema.
- Toman una decisión de aprobación/o rechazo.

**La diferencia:** El editor se ejecuta en producción (con cada solicitud). El marco de evaluación se ejecuta durante el desarrollo (antes de publicar).

---

## Conclusiones clave

| Concepto | Conclusión |
|---------|----------|
| **Conjuntos de datos de referencia** | Selecciona los casos de prueba desde el principio; son tus pruebas de regresión para la IA |
| **Comprobaciones basadas en reglas** | Rápidas, deterministas y capaces de detectar fallos evidentes (longitud, palabras clave, formato) |
| **LLM como juez** | Puntuación matizada de la calidad con el mismo modelo local |
| **Comparación de indicaciones** | Ejecuta varias variantes con el mismo conjunto de pruebas para elegir la mejor |
| **Ventaja de ejecutarlo en el dispositivo** | Todas las evaluaciones se ejecutan localmente: sin costes de API, sin límites de velocidad y sin que los datos salgan de tu equipo |
| **Evaluar antes de publicar** | Establece umbrales de calidad y condiciona las publicaciones a las puntuaciones de evaluación |

---

## Próximos pasos

- **Amplía**: Añade más casos de prueba y categorías a tu conjunto de datos de referencia.
- **Automatiza**: Integra la evaluación en tu canalización de CI//CD.
- **Jueces avanzados**: Usa un modelo más grande como juez mientras pruebas los resultados de un modelo más pequeño.
- **Haz seguimiento a lo largo del tiempo**: Guarda los resultados de evaluación para compararlos entre versiones de indicaciones y modelos.

---

## Próximo laboratorio

Continúa con la [Parte 9: Transcripción de voz con Whisper](part9-whisper-voice-transcription.md) para explorar la conversión de voz a texto en el dispositivo usando el SDK de Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->