![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 4: Crear una aplicación RAG con Foundry Local

## Descripción general

Los modelos de lenguaje grandes son potentes, pero solo conocen la información que contienen sus datos de entrenamiento. **La generación aumentada por recuperación (RAG)** lo soluciona proporcionando al modelo contexto relevante en el momento de la consulta, extraído de tus propios documentos, bases de datos o bases de conocimiento.

En este laboratorio crearás una canalización RAG completa que se ejecuta **íntegramente en tu dispositivo** mediante Foundry Local. Sin servicios en la nube, bases de datos vectoriales ni API de embeddings: solo recuperación local y un modelo local.

## Objetivos de aprendizaje

Al finalizar este laboratorio, podrás:

- Explicar qué es RAG y por qué es importante para las aplicaciones de IA
- Crear una base de conocimiento local a partir de documentos de texto
- Implementar una función de recuperación sencilla para encontrar contexto relevante
- Redactar un mensaje del sistema que fundamente el modelo en los datos recuperados
- Ejecutar en el dispositivo toda la canalización Recuperar → Aumentar → Generar
- Comprender las ventajas y desventajas de la recuperación sencilla por palabras clave frente a la búsqueda vectorial

---

## Requisitos previos

- Completa [Parte 3: Usar el SDK de Foundry Local con OpenAI](part3-sdk-and-apis.md)
- CLI de Foundry Local instalada y `phi-3.5-mini` modelo descargado

---

## Concepto: ¿Qué es RAG?

Sin RAG, un LLM solo puede responder a partir de sus datos de entrenamiento, que podrían estar desactualizados, incompletos o no incluir tu información privada:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Con RAG, primero **recuperas** documentos relevantes y luego **amplías** el mensaje con ese contexto antes de **generar** una respuesta:

![Canalización RAG](../../../translated_images/es/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

La idea clave: **el modelo no necesita «conocer» la respuesta; solo necesita leer los documentos adecuados.**

---

## Ejercicios del laboratorio

### Ejercicio 1: Comprender la base de conocimiento

Abre el ejemplo de RAG para tu lenguaje y examina la base de conocimiento:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

La base de conocimiento es una lista sencilla de diccionarios con los campos `title` y `content` :

```python
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription..."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model..."
        ),
    },
    # ... more entries
]
```

Cada entrada representa un «fragmento» de conocimiento: una parte de información específica sobre un tema.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

La base de conocimiento utiliza la misma estructura que una matriz de objetos:

```javascript
const KNOWLEDGE_BASE = [
  {
    title: "Foundry Local Overview",
    content:
      "Foundry Local brings the power of Azure AI Foundry to your local " +
      "device without requiring an Azure subscription...",
  },
  {
    title: "Supported Hardware",
    content:
      "Foundry Local automatically selects the best model variant for " +
      "your hardware...",
  },
  // ... more entries
];
```

</details>

<details>
<summary><b>💜 C#: <code>csharp/RagPipeline.cs</code></b></summary>

La base de conocimiento utiliza una lista de tuplas con nombre:

```csharp
private static readonly List<(string Title, string Content)> KnowledgeBase =
[
    ("Foundry Local Overview",
     "Foundry Local brings the power of Azure AI Foundry to your local " +
     "device without requiring an Azure subscription..."),

    ("Supported Hardware",
     "Foundry Local automatically selects the best model variant for " +
     "your hardware..."),

    // ... more entries
];
```

</details>

> **En una aplicación real**, la base de conocimiento procedería de archivos en el disco, una base de datos, un índice de búsqueda o una API. Para este laboratorio, usamos una lista en memoria para simplificar.

---

### Ejercicio 2: Comprender la función de recuperación

El paso de recuperación encuentra los fragmentos más relevantes para la pregunta de un usuario. Este ejemplo utiliza la **coincidencia de palabras clave** : cuenta cuántas palabras de la consulta también aparecen en cada fragmento:

<details>
<summary><b>🐍 Python</b></summary>

```python
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to the query."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]
```

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```javascript
function retrieve(query, topK = 2) {
  const queryWords = new Set(query.toLowerCase().split(/\s+/));
  const scored = KNOWLEDGE_BASE.map((chunk) => {
    const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
    let overlap = 0;
    for (const w of queryWords) {
      if (chunkWords.has(w)) overlap++;
    }
    return { overlap, chunk };
  });
  scored.sort((a, b) => b.overlap - a.overlap);
  return scored.slice(0, topK).map((s) => s.chunk);
}
```

</details>

<details>
<summary><b>💜 C#</b></summary>

```csharp
private static List<(string Title, string Content)> Retrieve(string query, int topK = 2)
{
    var queryWords = new HashSet<string>(
        query.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));

    return KnowledgeBase
        .Select(chunk =>
        {
            var chunkWords = new HashSet<string>(
                chunk.Content.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));
            var overlap = queryWords.Intersect(chunkWords).Count();
            return (Overlap: overlap, Chunk: chunk);
        })
        .OrderByDescending(x => x.Overlap)
        .Take(topK)
        .Select(x => x.Chunk)
        .ToList();
}
```

</details>

**Cómo funciona:**
1. Divide la consulta en palabras individuales
2. Para cada fragmento de conocimiento, cuenta cuántas palabras de la consulta aparecen en él
3. Ordena según la puntuación de coincidencias (de mayor a menor)
4. Devuelve los k fragmentos más relevantes

> **Ventaja y desventaja:** La coincidencia de palabras clave es sencilla, pero limitada; no entiende sinónimos ni significados. Los sistemas RAG de producción suelen utilizar **vectores de embeddings** y una **base de datos vectorial** para la búsqueda semántica. Sin embargo, la coincidencia de palabras clave es un excelente punto de partida y no requiere dependencias adicionales.

---

### Ejercicio 3: Comprender el mensaje aumentado

El contexto recuperado se inserta en el **mensaje del sistema** antes de enviarlo al modelo:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Decisiones clave de diseño:
- **"ÚNICAMENTE la información proporcionada"** : evita que el modelo alucine datos que no aparecen en el contexto
- **"Si el contexto no contiene suficiente información, dilo"** : fomenta respuestas honestas del tipo «No lo sé»
- El contexto se coloca en el mensaje del sistema para que influya en todas las respuestas

---

### Ejercicio 4: Ejecutar la canalización RAG

Ejecuta el ejemplo completo:

**Python:**
```bash
cd python
python foundry-local-rag.py
```

**JavaScript:**
```bash
cd javascript
node foundry-local-rag.mjs
```

**C#:**
```bash
cd csharp
dotnet run rag
```

Deberías ver tres elementos impresos:
1. **La pregunta** que se formula
2. **El contexto recuperado** : los fragmentos seleccionados de la base de conocimiento
3. **La respuesta** : generada por el modelo utilizando únicamente ese contexto

Ejemplo de salida:
```
Question: How do I install Foundry Local and what hardware does it support?

--- Retrieved Context ---
### Installation
On Windows install Foundry Local with: winget install Microsoft.FoundryLocal...

### Supported Hardware
Foundry Local automatically selects the best model variant for your hardware...
-------------------------

Answer: To install Foundry Local, you can use the following methods depending
on your operating system: On Windows, run `winget install Microsoft.FoundryLocal`.
On macOS, use `brew install microsoft/foundrylocal/foundrylocal`...
```

Observa cómo la respuesta del modelo está **fundamentada** en el contexto recuperado: solo menciona datos de los documentos de la base de conocimiento.

---

### Ejercicio 5: Experimentar y ampliar

Prueba estas modificaciones para profundizar tus conocimientos:

1. **Cambia la pregunta** : pregunta algo que SÍ esté en la base de conocimiento y algo que NO esté:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   ¿El modelo responde correctamente «No lo sé» cuando la respuesta no está en el contexto?

2. **Añade un nuevo fragmento de conocimiento** : agrega una nueva entrada a `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Ahora vuelve a hacer la pregunta sobre los precios.

3. **Cambia `top_k`** : recupera más o menos fragmentos:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   ¿Cómo afecta la cantidad de contexto a la calidad de la respuesta?

4. **Elimina la instrucción de fundamentación** : cambia el mensaje del sistema por «Eres un asistente útil.» y comprueba si el modelo empieza a alucinar datos.

---

## Análisis en profundidad: Optimizar RAG para el rendimiento en el dispositivo

Ejecutar RAG en el dispositivo implica limitaciones que no existen en la nube: RAM limitada, ninguna GPU dedicada (CPU/ejecución en NPU), y una ventana de contexto pequeña para el modelo. Las decisiones de diseño que se presentan a continuación abordan directamente estas limitaciones y se basan en patrones de aplicaciones RAG locales de producción creadas con Foundry Local.

### Estrategia de fragmentación: ventana deslizante de tamaño fijo

La fragmentación, es decir, dividir documentos en partes, es una de las decisiones más influyentes en cualquier sistema RAG. Para los escenarios en el dispositivo, se recomienda empezar con una **ventana deslizante de tamaño fijo con solapamiento** :

| Parámetro | Valor recomendado | Motivo |
|-----------|------------------|-----|
| **Tamaño del fragmento** | ~200 tokens | Mantiene compacto el contexto recuperado y deja espacio en la ventana de contexto de Phi-3.5 Mini para el mensaje del sistema, el historial de conversación y la respuesta generada |
| **Solapamiento** | ~25 tokens (12.5%) | Evita la pérdida de información en los límites entre fragmentos; es importante para procedimientos e instrucciones paso a paso |
| **Tokenización** | División por espacios en blanco | Sin dependencias, no se necesita una biblioteca de tokenización. Todo el presupuesto de cómputo queda disponible para el LLM |

El solapamiento funciona como una ventana deslizante: cada fragmento nuevo empieza 25 tokens antes del final del anterior, por lo que las oraciones que atraviesan los límites aparecen en ambos fragmentos.

> **Por qué no usar otras estrategias?**
> - **La división por oraciones** produce fragmentos de tamaños impredecibles; algunos procedimientos de seguridad constan de una sola oración larga que no se dividiría bien
> - **La división por secciones basada** (en `##` encabezados) genera tamaños de fragmento muy dispares: algunos demasiado pequeños y otros demasiado grandes para la ventana de contexto del modelo
> - **La fragmentación semántica** (con detección de temas basada en embeddings) ofrece la mejor calidad de recuperación, pero requiere tener un segundo modelo en memoria junto a Phi-3.5 Mini, lo que resulta arriesgado en hardware con 8-16 GB de memoria compartida

### Mejorar la recuperación: vectores TF-IDF

El método de coincidencia de palabras clave de este laboratorio funciona, pero si quieres una mejor recuperación sin añadir un modelo de embeddings, **TF-IDF (Frecuencia de término-frecuencia inversa de documento)** es una excelente opción intermedia:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF convierte cada fragmento en un vector numérico según la importancia de cada palabra dentro de ese fragmento *en relación con todos los fragmentos*. En el momento de la consulta, la pregunta se vectoriza de la misma manera y se compara mediante similitud coseno. Puedes implementarlo con SQLite y JavaScript puro/o Python: sin base de datos vectorial ni API de embeddings.

> **Rendimiento:** La similitud coseno TF-IDF sobre fragmentos de tamaño fijo suele lograr una **~recuperación de 1 ms**, frente a ~100-500 ms cuando un modelo de embeddings codifica cada consulta. Los más de 20 documentos se pueden fragmentar e indexar en menos de un segundo.

### Modo/Compacto para dispositivos con recursos limitados

Al ejecutarse en hardware muy limitado (portátiles antiguos, tabletas y dispositivos de campo), puedes reducir el uso de recursos ajustando tres parámetros:

| Configuración | Modo estándar | Modo/compacto para dispositivos periféricos |
|---------|--------------|-------------------|
| **Mensaje del sistema** | ~300 tokens | ~80 tokens |
| **Máximo de tokens de salida** | 1024 | 512 |
| **Fragmentos recuperados (máximo de k)** | 5 | 3 |

Recuperar menos fragmentos implica que el modelo debe procesar menos contexto, lo que reduce la latencia y la presión sobre la memoria. Un mensaje del sistema más corto libera más espacio en la ventana de contexto para la respuesta. Esta compensación vale la pena en dispositivos donde cada token de la ventana de contexto cuenta.

### Un solo modelo en memoria

Uno de los principios más importantes para RAG en el dispositivo es: **mantener cargado un solo modelo**. Si utilizas un modelo de embeddings para la recuperación *y* un modelo de lenguaje para la generación, estarás repartiendo los recursos limitados de RAM de la NPU/entre dos modelos. La recuperación ligera (mediante coincidencia de palabras clave o TF-IDF) evita por completo esta situación:

- Ningún modelo de embeddings compite con el LLM por la memoria
- Inicio en frío más rápido: solo hay que cargar un modelo
- Uso predecible de la memoria: el LLM recibe todos los recursos disponibles
- Funciona en equipos con tan solo 8 GB de RAM

### SQLite como almacén vectorial local

Para colecciones de documentos pequeñas y medianas (desde cientos hasta unos pocos miles de fragmentos), **SQLite es lo suficientemente rápido** para realizar búsquedas de similitud coseno por fuerza bruta y no requiere infraestructura adicional:

- Un solo `.db` archivo en el disco; no requiere proceso de servidor ni configuración
- Incluido en los entornos de ejecución de los principales lenguajes (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Almacena fragmentos de documentos junto con sus vectores TF-IDF en una sola tabla
- A esta escala, no necesitas Pinecone, Qdrant, Chroma ni FAISS

### Resumen del rendimiento

Estas decisiones de diseño se combinan para ofrecer RAG con una respuesta ágil en hardware de consumo:

| Métrica | Rendimiento en el dispositivo |
|--------|----------------------|
| **Latencia de recuperación** | ~1 ms (TF-IDF) a ~5 ms (coincidencia de palabras clave) |
| **Velocidad de ingesta** | 20 documentos fragmentados e indexados en < 1 segundo |
| **Modelos en memoria** | 1 (Solo el LLM, sin modelo de embeddings) |
| **Espacio de almacenamiento adicional** | < 1 MB para fragmentos y vectores en SQLite |
| **Inicio en frío** | Carga de un solo modelo, sin iniciar el entorno de ejecución de embeddings |
| **Requisitos mínimos de hardware** | 8 GB de RAM, solo CPU (no se requiere GPU) |

> **Cuándo actualizar:** Si trabajas con cientos de documentos extensos, tipos de contenido mixtos (tablas, código y prosa), o necesitas comprensión semántica de las consultas, considera añadir un modelo de embeddings y cambiar a la búsqueda por similitud vectorial. Para la mayoría de los casos de uso en el dispositivo con conjuntos de documentos específicos, TF-IDF + SQLite ofrece excelentes resultados con un uso mínimo de recursos.

---

## Conceptos clave

| Concepto | Descripción |
|---------|-------------|
| **Recuperación** | Encontrar documentos relevantes en una base de conocimiento según la consulta del usuario |
| **Aumento** | Insertar documentos recuperados en el mensaje como contexto |
| **Generación** | El LLM produce una respuesta fundamentada en el contexto proporcionado |
| **Fragmentación** | Dividir documentos extensos en partes más pequeñas y específicas |
| **Fundamentación** | Restringir el modelo para que solo utilice el contexto proporcionado (reduce las alucinaciones) |
| **Top-k** | Cantidad de fragmentos más relevantes que se recuperan |

---

## RAG en producción frente a este laboratorio

| Aspecto | Este laboratorio | Optimizado para el dispositivo | Producción en la nube |
|--------|----------|--------------------|-----------------|
| **Base de conocimiento** | Lista en memoria | Archivos en disco, SQLite | Base de datos, índice de búsqueda |
| **Recuperación** | Coincidencia de palabras clave | TF-IDF + similitud coseno | Embeddings vectoriales + búsqueda por similitud |
| **Embeddings** | No se necesitan | Ninguno: vectores TF-IDF | Modelo de embeddings (local o en la nube) |
| **Almacén vectorial** | No se necesita | SQLite (un solo `.db` archivo) | FAISS, Chroma, Azure AI Search, etc. |
| **Fragmentación** | Manual | Ventana deslizante de tamaño fijo (~200 tokens, 25 tokens de solapamiento) | Fragmentación semántica o recursiva |
| **Modelos en memoria** | 1 (LLM) | 1 (LLM) | 2+ (embeddings + LLM) |
| **Latencia de recuperación** | ~5 ms | ~1 ms | ~100-500 ms |
| **Escala** | 5 documentos | Cientos de documentos | Millones de documentos |

Los patrones que aprenderás aquí (recuperar, aumentar y generar) son los mismos a cualquier escala. El método de recuperación mejora, pero la arquitectura general se mantiene idéntica. La columna del medio muestra lo que se puede lograr en el dispositivo con técnicas ligeras; suele ser el punto óptimo para aplicaciones locales en las que se cambia la escala de la nube por privacidad, capacidad de funcionar sin conexión y latencia cero respecto a servicios externos.

---

## Conclusiones clave

| Concepto | Qué aprendiste |
|---------|------------------|
| Patrón RAG | Recuperar + aumentar + generar: proporciona al modelo el contexto adecuado y podrá responder preguntas sobre tus datos |
| En el dispositivo | Todo se ejecuta localmente, sin API en la nube ni suscripciones a bases de datos vectoriales |
| Instrucciones de fundamentación | Las restricciones del prompt del sistema son fundamentales para evitar las alucinaciones |
| Coincidencia de palabras clave | Un punto de partida sencillo pero eficaz para la recuperación |
| TF-IDF + SQLite | Una opción de mejora ligera que mantiene la recuperación por debajo de 1 ms sin un modelo de embeddings |
| Un modelo en memoria | Evita cargar un modelo de embeddings junto con el LLM en hardware con recursos limitados |
| Tamaño de los fragmentos | Unos 200 tokens con solapamiento equilibran la precisión de recuperación y la eficiencia de la ventana de contexto |
| Edge/modo compacto | Usa menos fragmentos y prompts más cortos en dispositivos con recursos muy limitados |
| Patrón universal | La misma arquitectura RAG funciona con cualquier fuente de datos: documentos, bases de datos, API o wikis |

> **¿Quieres ver una aplicación RAG completa en el dispositivo?** Echa un vistazo a [Gas Field Local RAG](https://github.com/leestott/local-rag), un agente RAG sin conexión, de nivel de producción, creado con Foundry Local y Phi-3.5 Mini, que demuestra estos patrones de optimización con un conjunto de documentos del mundo real.

---

## Próximos pasos

Continúa con [Parte 5: creación de agentes de IA](part5-single-agents.md) para aprender a crear agentes inteligentes con personalidades, instrucciones y conversaciones de varios turnos mediante Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->