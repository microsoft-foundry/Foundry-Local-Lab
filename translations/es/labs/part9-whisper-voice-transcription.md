![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 9: Transcripción de voz con Whisper y Foundry Local

> **Objetivo:** Usar un modelo local de Whisper para convertir una grabación de audio en texto y, después, comparar la transcripción con lo que se dijo.

## Descripción general

En los laboratorios anteriores, enviaste texto a un modelo de chat. Aquí usarás un modelo de voz a texto: recibe una grabación y devuelve las palabras que reconoce.

Los ejemplos de Python, JavaScript y C# cargan `whisper-medium` mediante Foundry Local y transcriben archivos en tu dispositivo. Es posible que la primera ejecución requiera conexión a Internet para descargar las dependencias del SDK y el modelo.

---

## Objetivos de aprendizaje

Al terminar este laboratorio, podrás:

- Explicar la diferencia entre la generación de chat y la conversión de voz a texto.
- Preparar un modelo de audio y ejecutar un ejemplo de transcripción en el idioma que elijas.
- Comparar una transcripción con su fuente e identificar errores de reconocimiento.
- Describir los distintos métodos para procesar audio largo que utilizan los ejemplos.

---

## Requisitos previos

Completa [Parte 2: Análisis detallado del SDK de Foundry Local](part2-foundry-local-sdk.md) y [Parte 3: SDK y API](part3-sdk-and-apis.md). Elige una opción de lenguaje y asegúrate de que tu dispositivo tenga suficiente espacio en disco para el modelo.

| Opción | Entorno de ejecución | Ejemplo |
|-------|---------|--------|
| Python | Python 3.11–3.14 según los requisitos del taller | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 o posterior | `javascript/foundry-local-whisper.mjs` |
| C# | SDK de .NET 10 | `csharp/WhisperTranscription.cs` |

> **Nota:** La disponibilidad del modelo, el tamaño de la descarga y el hardware compatible pueden variar. Los ejemplos solicitan el `whisper-medium` alias; el SDK selecciona una variante disponible. El ejemplo de C# también detecta y, si es necesario, registra proveedores de ejecución.

---

## Cómo funciona la transcripción

Piensa en el modelo como si fuera alguien que escucha y toma notas. Una grabación entra en el modelo de voz, que genera una transcripción de texto. A diferencia de los ejemplos de chat, esta tarea no comienza con un mensaje de usuario para un modelo conversacional.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Los ejemplos crean un elemento de audio a partir de la ruta del archivo y lo envían a un `AudioSession`. Los tres solicitan una transcripción en inglés. C# procesa internamente segmentos de voz transmitidos en streaming y, luego, imprime la transcripción completa de cada archivo o fragmento.

| Paso | Ejemplo de Python | Ejemplo de JavaScript | Ejemplo de C# # |
|------|---------------|-------------------|-----------|
| Seleccionar un modelo | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Prepararlo | `model.download()` y `model.load()` | `model.download()` y `model.load()` | `model.DownloadAsync()` y `model.LoadAsync()` |
| Transcribir | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Leer el texto | `transcription_text(response)` extrae el texto de los elementos de respuesta | Buscar el `speechResult` elemento y leer `result.text` | El ejemplo une los `SpeechSegmentItem.Text` valores |

> **Nota:** [Orientación de audio de Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) muestra sesiones de audio nativas y elementos de audio. El ejemplo de Python también procesa texto dentro de `MessageItem` las respuestas.

---

## Ejercicio 1: Preparar el audio

Puedes usar una grabación WAV breve propia o generar las seis grabaciones Zava del taller. El generador usa `pyttsx3` y una voz de síntesis de voz del sistema instalada; la configuración documentada para Windows usa SAPI5. Las características de la voz generada y del audio dependen de la máquina.

Desde la raíz del repositorio, crea un entorno de Python y genera los archivos. Si ya tienes un archivo WAV adecuado, puedes omitir este paso.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Solución de problemas:** Se necesita un motor de voz del sistema y una voz que funcionen. Si falla la generación, usa en su lugar tu propio archivo WAV PCM breve. El generador omite los archivos de ejemplo existentes que no estén vacíos.

Los archivos se escriben en `samples/audio/`:

| Archivo | Escenario |
|------|----------|
| `zava-customer-inquiry.wav` | Una pregunta sobre un taladro inalámbrico |
| `zava-product-review.wav` | Una reseña de pintura para interiores |
| `zava-support-call.wav` | Una solicitud de asistencia sobre una caja de herramientas |
| `zava-project-planning.wav` | Planificación de un proyecto de terraza |
| `zava-workshop-setup.wav` | Descripción de un taller |
| `zava-full-project-walkthrough.wav` | Un recorrido más largo por una renovación |

Las palabras esperadas están en `samples/audio/generate_samples.py`. Tenlas a mano para comprobar qué entendió el modelo.

### Comprende tu archivo WAV

Un archivo WAV es un contenedor de audio. **PCM** es una forma de almacenar sonido sin comprimir en su interior. La **frecuencia de muestreo** es el número de mediciones de sonido por segundo: 16 kHz significa 16 000 mediciones cada segundo. **Mono** significa que hay un canal de audio.

Para empezar, prueba con un archivo WAV PCM breve, de voz clara, 16 kHz, mono y 16 bits. Es una entrada de prueba práctica, no una garantía de compatibilidad ni de precisión. Los ejemplos no remuestrean explícitamente la entrada. Python lee archivos WAV PCM mediante el módulo estándar `wave` JavaScript y C# leen los fragmentos RIFF del WAV para localizar el formato y los datos de audio, incluso cuando hay fragmentos adicionales.

Puedes inspeccionar las propiedades de un archivo WAV PCM con el módulo estándar de Python `wave` . Desde la raíz del repositorio, reemplaza la ruta de ejemplo por la de tu archivo si es necesario:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

El mismo comando funciona en PowerShell; conserva las barras diagonales dentro de la cadena de Python. Una muestra de 16 bits tiene un ancho de dos bytes. Esta comprobación informa de propiedades básicas; no garantiza que el modelo acepte el audio ni que lo transcriba con precisión. Si `wave` no puede abrir tu grabación, exporta un archivo WAV PCM compatible e inténtalo de nuevo.

---

## Ejercicio 2: Ejecutar un ejemplo

Cada ejemplo acepta una ruta de archivo. Si no se proporciona ninguna, busca todos los archivos `zava-*.wav` en `samples/audio/`. Empieza con una grabación breve para comprobar el resultado antes de probar con una más larga.

### Python

Instala los requisitos en el entorno de Python que hayas elegido y, luego, ejecuta el ejemplo desde la raíz del repositorio:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

En PowerShell, las rutas equivalentes usan barras invertidas:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

El programa descarga el modelo si no está en la caché, lo carga, imprime el texto reconocido y cierra su sesión de audio. Para archivos de más de 30 segundos, crea fragmentos WAV PCM temporales y une sus transcripciones. Limpia el directorio temporal cuando se cierra el contexto de fragmentos y descarga el modelo y cierra el administrador en un `finally` bloque.

### JavaScript

Instala las dependencias desde el directorio de JavaScript y, luego, ejecuta el ejemplo desde la raíz del repositorio:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

En PowerShell, usa los mismos comandos con `javascript\foundry-local-whisper.mjs` y `samples\audio\zava-customer-inquiry.wav` en el comando final.

El ejemplo crea un `AudioSession`, establece el idioma de la solicitud en `"en"`e imprime el texto del elemento `speechResult` . Libera la sesión y el administrador, y descarga el modelo en `finally`. No inicia un servicio web.

### C#

Ejecuta el proyecto existente desde la raíz del repositorio. `whisper` selecciona este ejercicio en el enrutador de comandos del proyecto:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

La ruta equivalente de PowerShell es:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

El ejemplo crea un `AudioSession`nativo, establece el idioma en `"en"` mediante `RequestOptions`y activa el streaming. Recopila el texto de `SpeechSegmentItem` antes de imprimir la transcripción. Tras procesar correctamente el audio, se libera la sesión y se descarga el modelo.

> **Solución de problemas:** Si el modelo no está en el catálogo o no se puede cargar, comprueba tu dispositivo, el entorno de ejecución, el espacio en disco y la instalación de Foundry Local. La primera descarga del modelo puede tardar varios minutos.

---

## Ejercicio 3: Seguir el código

Ahora sigue el recorrido de la grabación desde la selección del modelo hasta la transcripción. Los fragmentos de código que aparecen a continuación son extractos de los ejemplos existentes, no programas independientes; ejecuta los archivos del Ejercicio 2 para incluir su configuración y limpieza.

### Empezar con un modelo

En Python, el alias es el nombre sencillo que se usa para buscar el modelo en el catálogo:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

El ejemplo completo comprueba si falta un modelo, lo descarga si es necesario y lo carga. Esa preparación hace que el modelo esté disponible para una sesión de audio.

### Añadir una solicitud

El ejemplo de Python representa una grabación o un fragmento como un elemento de audio. Este extracto usa un `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` identifica el archivo que se debe transcribir. El ejemplo completo crea y cierra la solicitud mediante un administrador de contexto, como se muestra a continuación.

### Procesar la solicitud

La sesión se encarga de la operación de transcripción. El `audio_chunks()` administrador de contexto proporciona la ruta original para un archivo breve o las rutas de los fragmentos temporales para uno más largo; los administradores de contexto de solicitud y respuesta liberan sus recursos después de usarlos:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Las opciones de sesión solicitan la transcripción en inglés. El asistente lee los fotogramas WAV con `wave` y limpia su directorio temporal al cerrarse el contexto, incluso si se produce una excepción. El asistente del ejemplo une el texto de `transcription_text()` y `SpeechResultItem` las respuestas, así como las partes `TextItem` de `TextItem` dentro de una `MessageItem`. Genera un error si no se devuelve ningún elemento de texto de transcripción.

### Comparar la sesión de JavaScript

El ejemplo de JavaScript también usa una sesión nativa. Este extracto supone que `AudioSession`, `Request`y `Item` se han importado y que el modelo ya se ha cargado:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

El `audioPath` apunta al archivo WAV breve original o a uno de los fragmentos temporales si la grabación es más larga. El ejemplo completo crea una sesión y la reutiliza para cada archivo o fragmento.

### Comparar la sesión de C# #

El ejemplo de C# también usa una sesión nativa, pero solicita resultados en streaming. Su asistente recopila cada segmento en una transcripción en lugar de imprimir los segmentos a medida que llegan. Este extracto supone que la sesión ya se ha creado y que el streaming está activado:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

El asistente completo devuelve `transcript.ToString()`. Al liberar los elementos de respuesta, la respuesta final y la sesión, se liberan sus recursos.

---

## Ejercicio 4: Comparar grabaciones cortas y largas

Primero compara la transcripción breve con el texto del generador. Presta especial atención a los nombres de productos, los números y los términos técnicos. El resultado del modelo puede variar, así que una transcripción plausible no necesariamente es correcta.

En una prueba con Windows x64 y JavaScript SDK 2.5.0, una grabación breve produjo texto, pero reconoció mal los nombres de productos; no se devolvió la duración del audio. El tiempo transcurrido que imprime el ejemplo corresponde al tiempo de procesamiento, no a la duración de la grabación.

Luego prueba con una grabación más larga y observa las diferencias entre las implementaciones:

| Opción | Método del repositorio para audio largo |
|-------|---------------------------------------|
| Python | Usa `wave` para leer fotogramas de archivos WAV PCM, escribe fragmentos temporales para archivos de más de 30 segundos y une sus transcripciones. |
| JavaScript | Busca los fragmentos de formato y datos en un WAV PCM, escribe fragmentos temporales para archivos de más de 30 segundos y une sus transcripciones. |
| C# | Busca los fragmentos de formato y datos en un WAV PCM y usa fragmentos temporales de 30 segundos antes de unir los resultados. |

> **Importante:** La segmentación no garantiza una transcripción completa. En una prueba con Windows x64, los ejemplos de Python y JavaScript `whisper-medium` llegaron al final de la grabación larga, pero omitieron pasajes sustanciales. Una comparación de 15 segundos recuperó una mayor parte de esa grabación, pero omitió más palabras en otras dos. Compara la transcripción completa con la fuente, no solo el principio y el final. Los resultados pueden variar según el modelo y el dispositivo.

Los segmentadores de JavaScript y C# admiten archivos WAV PCM sin comprimir con muestras de 8, 16, 24 o 32 bits; rechazan formatos incorrectos o no compatibles. Estos ejemplos del repositorio no establecen que se admita audio comprimido, MP3 ni M4A. Los tres ejemplos limpian los archivos de fragmentos temporales después del procesamiento, incluso si falla la transcripción. Usa solo grabaciones que tengas autorización para procesar.

### Probar los ejemplos por lotes

Cuando funcione un archivo breve, ejecuta el ejemplo que hayas elegido **sin un argumento de archivo** desde la raíz del repositorio. Detecta todos los archivos `zava-*.wav` , incluido el recorrido más largo si está presente:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

En PowerShell, usa `python python\foundry-local-whisper.py` o `node javascript\foundry-local-whisper.mjs`; el comando de C# es el mismo. Estos comandos pueden tardar bastante: ejecuta solo la opción que quieras explorar.

### Comparar con lo que escuchaste

1. Elige un ejemplo breve y localiza su `text` en `samples/audio/generate_samples.py`. Lee el original mientras escuchas la grabación.
2. Compara la transcripción con ese texto. Anota un nombre de producto, número o término técnico que el modelo haya reconocido correctamente y otro que no haya reconocido. Si no hay errores, prueba con otra grabación.
3. Si tienes configurada otra pista de idioma, ejecuta el **mismo archivo WAV** con ella y compara las omisiones y la redacción. Las diferencias pueden deberse a la ruta de la solicitud o a la variante del modelo; esto es un ejercicio de observación, no una prueba de paridad.
4. Opcionalmente, transcribe `zava-full-project-walkthrough.wav` explícitamente. Busca mensajes de fragmentos en la pista que hayas elegido y luego compara el inicio, un límite aparente y el final con el original. Detente e investiga si falla el procesamiento; que el resultado se genere correctamente no demuestra que se haya procesado todo el audio.

> **Consejo:** Un fragmento es una sección breve de una grabación. Las tres muestras dividen el audio largo en intervalos fijos de 30 segundos, no en límites entre oraciones, por lo que las palabras o el contexto próximos a una división pueden perderse o alterarse.

### Preguntas para reflexionar

1. ¿Qué palabras oyó mal el modelo y cómo podrías verificarlas?
2. ¿Qué información podría perderse cuando una oración cruza el límite de un fragmento?
3. ¿Por qué podría ser necesario que una persona revise una transcripción antes de compartirla?

---

## Ejercicio 5: Experimentar y solucionar problemas

Haz un pequeño cambio en la entrada y observa el resultado. Una habitación silenciosa, un habla clara y una grabación breve facilitan comprobar si el flujo de trabajo funciona.

1. **Graba una oración breve:** Guarda un archivo WAV PCM con tu herramienta de grabación habitual, inspecciona sus propiedades como en el Ejercicio 1 y pasa su ruta a una de las muestras. Compara la transcripción con tu oración.
2. **Cambia de tema:** Prueba otra muestra de Zava o una grabación propia cuyo uso esté autorizado. Comprueba si los nombres y los números se reconocen de forma fiable.
3. **Usa el texto en una tarea de chat:** Después de revisar la transcripción y corregir los errores, pega un fragmento breve en una muestra de chat de la Parte 3 y pide un resumen. Compara el resumen con la transcripción; el resumen puede introducir errores adicionales.

Si el resultado no es el esperado, usa el síntoma para determinar el siguiente paso:

| Síntoma | Qué comprobar |
|---------|---------------|
| No se encuentra el archivo o no hay muestras | Ejecuta desde la raíz del repositorio, comprueba la ruta y la extensión, o genera los archivos WAV de muestra en el Ejercicio 1. |
| Falla la descarga o la carga del modelo | Comprueba la conectividad para la descarga inicial, el espacio disponible en disco, la versión del entorno de ejecución y la compatibilidad del dispositivo. La salida de C# también informa el estado de configuración del proveedor de ejecución. |
| No se puede leer ni dividir el archivo WAV en fragmentos | Inspecciona el formato y la duración; exporta un archivo WAV PCM sin comprimir y vuelve a intentarlo. |
| Transcripción vacía o imprecisa | Prueba con una grabación breve y clara en inglés, comprueba la configuración del idioma y compárala con el original. Python informa de un error si la respuesta no contiene elementos de texto de transcripción. |
| La salida larga parece incompleta | Compara toda la transcripción con la fuente. Prueba con grabaciones más breves o segmentos más cortos preparados manualmente y revisa también esos resultados; no se garantiza que los segmentos más cortos estén completos. |

---

## Conclusiones principales

Has pasado de una solicitud de texto a una entrada de audio, manteniendo la inferencia local. El catálogo sigue siendo útil para encontrar y cargar un modelo, pero la transcripción utiliza API específicas para audio.

Los ejemplos del repositorio usan distintas rutas de solicitud de audio y métodos para procesar archivos largos. Compara sus resultados en vez de dar por sentado que ofrecen una precisión o cobertura equivalentes.

| Concepto | Qué recordar |
|---------|------------------|
| Preparación del modelo | Selecciona el modelo, descárgalo si es necesario y cárgalo `whisper-medium`. |
| Idioma | Las tres muestras solicitan inglés. Revisa siempre el resultado. |
| Procesamiento de audio | Las tres dividen en fragmentos los archivos WAV PCM largos; Python usa `wave`; JavaScript y C# localizan el formato RIFF y los fragmentos de datos. |
| Verificación | No se han establecido la paridad en audio largo ni la precisión de la transcripción. |

---

## Recursos

- [Microsoft Learn: Transcribir archivos de audio con Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrarse con los SDK de inferencia](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [SDK de Foundry Local para Python](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Siguiente paso

Continúa a [Parte 10: Uso de modelos personalizados o de Hugging Face](part10-custom-models.md) para explorar cómo incorporar otro modelo a Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->