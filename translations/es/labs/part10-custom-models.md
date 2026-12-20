![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 10: Uso de modelos personalizados o de Hugging Face con Foundry Local

> **Objetivo:** Explorar cómo compilar un modelo compatible de Hugging Face en formato ONNX, registrarlo con Foundry Local y usar la CLI y una API compatible con OpenAI.

## Descripción general

Foundry Local incluye un catálogo de modelos precompilados, pero no estás limitado a esa lista. Algunos modelos de lenguaje disponibles en [Hugging Face](https://huggingface.co/) o almacenados localmente en formato PyTorch / Safetensors se pueden convertir en un modelo compatible de ONNX Runtime GenAI. La compatibilidad depende de la arquitectura del modelo, las herramientas de conversión y el hardware de destino.

Los ejercicios siguientes exploran **ONNX Runtime GenAI Model Builder**. Microsoft también documenta [Olive para la compilación de modelos](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) y recomienda consultar las recetas actuales específicas de cada modelo. Los comandos de conversión y las arquitecturas compatibles pueden cambiar entre versiones.

Este laboratorio usa **Qwen/Qwen3-0.6B** de Hugging Face como ejemplo. El ejemplo requiere descargar un modelo y no se ha vuelto a validar con todas las versiones actuales de Model Builder. Si la conversión falla, consulta la [guía de compilación de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) actual y la receta del modelo antes de continuar.

---

## Objetivos de aprendizaje

Al finalizar este laboratorio, podrás:

- Explicar por qué es útil compilar modelos personalizados y cuándo podrías necesitarlo
- Instalar ONNX Runtime GenAI Model Builder
- Compilar un modelo de Hugging Face en formato ONNX optimizado con un solo comando
- Comprender los parámetros clave de compilación (proveedor de ejecución, precisión)
- Crear metadatos de modelos para la detección de la caché del SDK
- Registrar un modelo compilado compatible con la CLI de Foundry Local
- Ejecutar inferencias con el modelo personalizado mediante la CLI, la API REST y el SDK de OpenAI

---

## Requisitos previos

| Requisito | Detalles |
|-------------|---------|
| **CLI de Foundry Local** | Instalada y en tu `PATH` ([Parte 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | El rango de versiones de Python compatible con el taller; Model Builder también tiene sus propios requisitos de versión |
| **pip** | Administrador de paquetes de Python |
| **Espacio en disco** | Al menos 5 GB libres para los archivos del modelo original y del modelo compilado |
| **Cuenta de Hugging Face** | Algunos modelos requieren que aceptes una licencia antes de descargarlos. Qwen3-0.6B usa la licencia Apache 2.0 y está disponible gratuitamente. |

---

## Configuración del entorno

La compilación de modelos requiere varios paquetes de Python de gran tamaño (PyTorch, ONNX Runtime GenAI, Transformers). Crea un entorno virtual dedicado para que no interfieran con el Python del sistema ni con otros proyectos.

```bash
# From the repository root
python -m venv .venv
```

Activa el entorno:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Actualiza pip para evitar problemas al resolver dependencias:

```bash
python -m pip install --upgrade pip
```

> **Consejo:** Si ya tienes uno `.venv` de laboratorios anteriores, puedes volver a usarlo. Solo asegúrate de que esté activado antes de continuar.

---

## Concepto: el flujo de compilación

Foundry Local requiere modelos en formato ONNX con una configuración de ONNX Runtime GenAI. La mayoría de los modelos de código abierto de Hugging Face se distribuyen como pesos de PyTorch o Safetensors, por lo que se necesita un paso de conversión.

![Flujo de compilación de modelos personalizados](../../../images/custom-model-pipeline.svg)

### ¿Qué hace Model Builder?

1. **Descarga** el modelo de origen de Hugging Face (o lo lee desde una ruta local).
2. **Convierte** los pesos de PyTorch / Safetensors al formato ONNX.
3. **Cuantiza** el modelo con una precisión menor (por ejemplo, int4) para reducir el uso de memoria y mejorar el rendimiento.
4. **Genera** la configuración de ONNX Runtime GenAI (`genai_config.json`), la plantilla de chat (`chat_template.jinja`)y todos los archivos del tokenizador para que Foundry Local pueda cargar y servir el modelo.

### ONNX Runtime GenAI Model Builder frente a Microsoft Olive

Puede que encuentres referencias a **Microsoft Olive** como herramienta alternativa para optimizar modelos. Ambas herramientas pueden generar modelos ONNX, pero tienen propósitos distintos y diferentes ventajas e inconvenientes:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Paquete** | `onnxruntime-genai` | `olive-ai` |
| **Propósito principal** | Convertir y cuantizar modelos de IA generativa para la inferencia con ONNX Runtime GenAI | Marco integral de optimización de modelos compatible con numerosos backends y objetivos de hardware |
| **Facilidad de uso** | Un solo comando: conversión y cuantización en un paso | Basado en flujos de trabajo: canalizaciones configurables de varias pasadas con YAML/JSON |
| **Formato de salida** | Formato de ONNX Runtime GenAI | ONNX genérico, ONNX Runtime GenAI u otros formatos según el flujo de trabajo |
| **Objetivos de hardware** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN y más |
| **Opciones de cuantización** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, además de optimizaciones del grafo y ajustes por capa |
| **Ámbito de modelos** | Modelos de IA generativa (LLM, SLM) | Cualquier modelo convertible a ONNX (visión, NLP, audio, multimodal) |
| **Ideal para** | Compilación rápida de un único modelo para inferencia local | Canalizaciones de producción que necesitan un control detallado de la optimización |
| **Dependencias** | Moderadas (PyTorch, Transformers, ONNX Runtime) | Mayores (incluye el marco Olive y extras opcionales según el flujo de trabajo) |
| **Integración con Foundry Local** | Requiere recursos compatibles y registro | Depende de la receta seleccionada y el formato de salida |

> **Nota:** La salida de Model Builder y la compatibilidad con el hardware varían según la versión y el modelo. La [guía de compilación de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) actual usa Olive; consúltala junto con la [documentación de Olive](https://microsoft.github.io/Olive/) para obtener una ruta de conversión actualizada. El repositorio de recetas enlazado en la guía de compilación no estaba disponible cuando se consultó.

> **Nota:** La conversión de Qwen3 y su posterior registro en este laboratorio no se han vuelto a validar de principio a fin con las herramientas actuales. Si fallan, usa la guía de compilación actual de Foundry Local y la receta compatible que allí se indica.

---

## Ejercicios del laboratorio

### Ejercicio 1: Instalar ONNX Runtime GenAI Model Builder

Instala el paquete ONNX Runtime GenAI, que incluye la herramienta Model Builder:

```bash
pip install onnxruntime-genai
```

Comprueba que la instalación se haya realizado correctamente verificando que Model Builder esté disponible:

```bash
python -m onnxruntime_genai.models.builder --help
```

Deberías ver la ayuda con una lista de parámetros, como `-m` (nombre del modelo), `-o` (ruta de salida), `-p` (precisión), y `-e` (proveedor de ejecución).

> **Nota:** Model Builder depende de PyTorch, Transformers, ONNX IR y otros paquetes. Puede que el paquete `onnxruntime-genai` por sí solo no instale estas dependencias de Model Builder. Si el comando de ayuda indica que falta un módulo, instala las dependencias requeridas desde tu fuente de paquetes aprobada e inténtalo de nuevo.

Descarga modelos solo de fuentes de confianza y comprueba sus licencias. La opción `hf_remote=true` de Model Builder permite ejecutar código proporcionado por el modelo; déjala desactivada salvo que hayas revisado y consideres confiable ese código. Consulta la [documentación de Model Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Ejercicio 2: Compilar Qwen3-0.6B para CPU

Ejecuta el siguiente comando para descargar el modelo Qwen3-0.6B de Hugging Face y compilarlo para inferencia en CPU con cuantización int4:

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### Función de cada parámetro

| Parámetro | Propósito | Valor usado |
|-----------|---------|------------|
| `-m` | El ID del modelo de Hugging Face o una ruta a un directorio local | `Qwen/Qwen3-0.6B` |
| `-o` | Directorio donde se guardará el modelo ONNX compilado | `models/qwen3` |
| `-p` | Precisión de cuantización aplicada durante la compilación | `int4` |
| `-e` | Proveedor de ejecución de ONNX Runtime (hardware de destino) | `cpu` |
| `--extra_options hf_token=false` | Omite la autenticación de Hugging Face (adecuado para modelos públicos) | `hf_token=false` |

El tiempo de compilación y el uso de memoria dependen del hardware, el modelo y la versión de Model Builder.

Cuando el comando termine, deberías ver un directorio `models/qwen3` que contiene los archivos del modelo compilado. Verifica la salida:

```bash
ls models/qwen3
```

Comprueba que estén `genai_config.json`, los recursos del modelo ONNX y la configuración del tokenizador. Los nombres y archivos complementarios pueden variar según el modelo y la versión de Model Builder.

---

### Ejercicio 3: Compilar para GPU (Opcional)

Si tienes una GPU NVIDIA compatible con CUDA, puedes compilar una variante optimizada para GPU y obtener una inferencia más rápida:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Nota:** La compilación para GPU requiere `onnxruntime-gpu` y una instalación funcional de CUDA. Si no están disponibles, Model Builder informará de un error. Puedes omitir este ejercicio y continuar con la variante para CPU.

#### Referencia de compilación específica para cada hardware

| Destino | Proveedor de ejecución (`-e`) | Precisión recomendada (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU NVIDIA | `cuda` | `fp16` o `int4` |
| DirectML (GPU de Windows) | `dml` | `fp16` o `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Compromisos entre precisiones

| Precisión | Tamaño | Consideraciones |
|-----------|------|----------------|
| `fp32` | Mayor | Valor de referencia; compara en tu hardware |
| `fp16` | Más pequeño que fp32 | A menudo adecuado para hardware GPU compatible |
| `int8` | Pesos más pequeños | Mide la calidad y la velocidad de tu modelo |
| `int4` | Pesos más pequeños | Mide la calidad y la velocidad de tu modelo |

La cuantización puede afectar la calidad y el rendimiento de forma diferente según el modelo y el dispositivo. Compara las opciones compatibles con tu modelo y proveedor de ejecución.

Para las configuraciones CUDA compatibles, Model Builder también ofrece `--extra_options use_cuda_bf16=true` para tipos de entrada y salida BF16. Consulta la [referencia de Model Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) para conocer las restricciones de los modelos y las versiones; BF16 no es un sustituto universal de los valores `-p` anteriores.

---

### Ejercicio 4: Inspeccionar la configuración del modelo

El directorio compilado debería incluir `genai_config.json` y los archivos del tokenizador y de la plantilla de chat del modelo. Los archivos exactos y el formato de la plantilla dependen del modelo y de la herramienta de conversión. Consulta la [guía de compilación actual](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) si la salida es distinta.

#### Paso 1: Inspeccionar la salida compilada

Enumera el contenido del directorio del modelo compilado:

```bash
ls models/qwen3
```

Comprueba que estén los recursos ONNX generados, `genai_config.json`y los archivos del tokenizador. Puede que no haya un archivo independiente para la plantilla de chat.

#### Paso 2: Crear metadatos para la detección de la caché del SDK

La guía de compilación actual usa un archivo `inference_model.json` para asignar un nombre a un modelo compilado y permitir que el SDK lo detecte en la caché. Crea un script de Python llamado `generate_model_metadata.py` **en la raíz del repositorio**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

Ejecuta el script desde la raíz del repositorio:

```bash
python generate_model_metadata.py
```

El `Name` identifica el modelo compilado para el ejemplo de caché del SDK. El registro de la CLI del ejercicio 6 también usa este nombre único para evitar confundirlo con el modelo `qwen3-0.6b` del catálogo.

#### Paso 3: Verificar la configuración

Abre `models/qwen3/inference_model.json` y confirma que contiene el campo `Name` . Los archivos del tokenizador y de la plantilla de chat del modelo son independientes de estos metadatos.

---

### Ejercicio 5: Verificar la estructura del directorio del modelo

Model Builder coloca todos los archivos compilados directamente en el directorio de salida especificado. Verifica que la estructura final sea correcta:

```bash
ls models/qwen3
```

El directorio puede contener archivos como estos; los nombres y recursos complementarios dependen de Model Builder y del modelo:

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

La CLI requiere un directorio compatible que contenga `genai_config.json` y sus recursos de modelo.

---

### Ejercicio 6: Registrar el modelo con la CLI

Registra la carpeta compilada con un ID de modelo distinto. El registro hace referencia a los archivos existentes; no los copia en la caché:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Inspecciona el modelo registrado:

```bash
foundry model info qwen3-workshop:1
```

Mantén el directorio compilado en su sitio mientras se use el registro. `foundry cache cd` cambia el directorio de caché; no registra un modelo.

---

### Ejercicio 7: Ejecutar el modelo personalizado con la CLI

Inicia una sesión de chat interactiva con el ID del modelo que registraste:

```bash
foundry run qwen3-workshop:1 --verbose
```

La opción `--verbose` muestra información de diagnóstico adicional, útil al probar un modelo personalizado por primera vez. Si el modelo se carga correctamente, verás un indicador interactivo. Prueba a enviar algunos mensajes:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Escribe `exit` o pulsa `Ctrl+C` para finalizar la sesión.

> **Solución de problemas:** Si el modelo no se carga, comprueba lo siguiente:
> - Se ha generado el archivo `genai_config.json` con el generador de modelos.
> - La carpeta compilada sigue en la ruta que se pasó a `foundry model register`.
> - Los archivos del modelo ONNX están en el directorio correcto.
> - Hay suficiente RAM disponible para el modelo, el entorno de ejecución y el proveedor de ejecución seleccionado.
> - Si el modelo emite etiquetas `<think>...</think>` , consulta su documentación específica y su plantilla de chat para conocer las opciones de razonamiento compatibles.

---

### Ejercicio 8: Consultar el modelo personalizado mediante la API REST

Si saliste de la sesión interactiva en el ejercicio 7, es posible que el modelo ya no esté cargado. Inicia el servicio Foundry Local y carga primero el modelo:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Comprueba en qué puerto se está ejecutando el servicio:

```bash
foundry server status
```

A continuación, envía una solicitud (sustituye `5273` por el puerto real si es diferente):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Nota para Windows:** El comando `curl` anterior utiliza la sintaxis de bash. En Windows, utiliza en su lugar el cmdlet `Invoke-RestMethod` de PowerShell que aparece a continuación.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### Ejercicio 9: Usar el modelo personalizado con el SDK de OpenAI

Puedes conectarte a tu modelo personalizado usando exactamente el mismo código del SDK de OpenAI que utilizaste para los modelos integrados (consulta la [parte 3](part3-sdk-and-apis.md)). La única diferencia es el nombre del modelo.

En cada ejemplo, sustituye `5273` por el puerto indicado por `foundry server status` en el ejercicio 8. Mantén el servicio en ejecución y el modelo registrado cargado mientras realizas la solicitud.

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **Punto clave:** Los modelos registrados compatibles utilizan la misma API local. Cada modelo puede admitir distintas funciones y parámetros de solicitud.

---

### Ejercicio 10: Probar el modelo personalizado con el SDK de Foundry Local

El registro mediante la CLI y un catálogo de modelos gestionado por el SDK son dos formas distintas de encontrar un modelo personalizado. Para explorar la inferencia gestionada por el SDK, utiliza los ejemplos de Python, JavaScript o C# de la [guía de compilación actual](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Establece el directorio de caché de modelos del SDK en el directorio **principal** del directorio de tu modelo compilado, selecciona `qwen3-workshop:1` entre los modelos almacenados en caché y descárgalo de la memoria después de usarlo. Los ejemplos de la guía utilizan otro nombre de modelo y otra ruta, así que adapta ambos a este ejercicio. La detección de la caché del SDK y la conversión de Qwen3 no se han vuelto a validar de principio a fin para este taller.

---

## Elección de un modelo para compilar

Qwen3-0.6B se utiliza como ejemplo de referencia en este laboratorio porque es pequeño, rápido de compilar y está disponible libremente bajo la licencia Apache 2.0. Sin embargo, puedes compilar muchos otros modelos. Estas son algunas sugerencias:

| Modelo | ID de Hugging Face | Parámetros | Licencia | Notas |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Muy pequeño, compilación rápida, adecuado para pruebas |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Mejor calidad y sigue siendo rápido de compilar |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Alta calidad, necesita más RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Requiere aceptar la licencia en Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Alta calidad, descarga más grande y compilación más larga |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Ya está en el catálogo de Foundry Local (útil para comparar) |

> **Recordatorio sobre licencias:** Comprueba siempre la licencia del modelo en Hugging Face antes de usarlo. Algunos modelos (como Llama) requieren que aceptes un acuerdo de licencia y te autentiques con `huggingface-cli login` antes de descargarlos.

---

## Conceptos: cuándo usar modelos personalizados

| Situación | ¿Por qué compilar tu propio modelo? |
|----------|----------------------|
| **Un modelo que necesitas no está en el catálogo** | El catálogo de Foundry Local es una selección de modelos. Si el modelo que quieres no aparece, compílalo tú mismo. |
| **Modelos ajustados** | Si has ajustado un modelo con datos específicos de un dominio, debes compilar tus propios pesos. |
| **Requisitos específicos de cuantización** | Es posible que quieras una precisión o una estrategia de cuantización distinta de la predeterminada en el catálogo. |
| **Versiones más recientes de modelos** | Cuando se publica un nuevo modelo en Hugging Face, es posible que todavía no esté en el catálogo de Foundry Local. Compilarlo tú mismo te da acceso inmediato. |
| **Investigación y experimentación** | Probar distintas arquitecturas, tamaños o configuraciones de modelos localmente antes de elegir una opción para producción. |

---

## Resumen

En este laboratorio aprendiste a:

| Paso | Qué hiciste |
|------|-------------|
| 1 | Instalaste el generador de modelos de ONNX Runtime GenAI |
| 2 | Compilaste `Qwen/Qwen3-0.6B` desde Hugging Face en un modelo ONNX optimizado |
| 3 | Creaste metadatos del modelo para que el SDK lo detectara en la caché |
| 4 | Registraste el modelo compilado mediante la CLI |
| 5 | Ejecutaste un chat interactivo con el modelo personalizado mediante la CLI |
| 6 | Consultaste el modelo a través de la API REST compatible con OpenAI |
| 7 | Te conectaste desde Python, JavaScript y C# usando el SDK de OpenAI |
| 8 | Exploraste los ejemplos actuales del SDK para modelos personalizados |

Los modelos compatibles requieren una arquitectura admitida, archivos de ONNX Runtime GenAI y una configuración adecuada. La API compatible con OpenAI permite a los clientes usar un modelo registrado a través del servicio local.

---

## Conclusiones clave

| Concepto | Detalle |
|---------|--------|
| Generador de modelos de ONNX Runtime GenAI | Convierte modelos de Hugging Face al formato ONNX con cuantización mediante un solo comando |
| Formato ONNX | Foundry Local requiere modelos ONNX con configuración de ONNX Runtime GenAI |
| Plantillas de chat | El tokenizador y la plantilla del modelo describen cómo dar formato a los prompts |
| Destinos de hardware | Compila para CPU, GPU NVIDIA (CUDA), DirectML (GPU de Windows)o WebGPU, según tu hardware |
| Cuantización | Una precisión menor (int4) reduce el tamaño y mejora la velocidad a costa de cierta exactitud; fp16 conserva una alta calidad en las GPU |
| Compatibilidad de API | Los modelos personalizados utilizan la misma API compatible con OpenAI que los modelos integrados |
| SDK de Foundry Local | Configura la caché o el catálogo local del SDK para detectar un modelo personalizado |

---

## Lecturas adicionales

| Recurso | Enlace |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Guía de modelos personalizados de Foundry Local | [Compilar modelos para Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Familia de modelos Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Documentación de Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Próximos pasos

Continúa con la [parte 11: Llamadas a herramientas con modelos locales](part11-tool-calling.md) para aprender a habilitar tus modelos locales para que llamen a funciones externas.

[← Parte 9: Transcripción de voz con Whisper](part9-whisper-voice-transcription.md) | [Parte 11: Llamadas a herramientas →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->