# Problemas conocidos — Taller de Foundry Local

Problemas encontrados al compilar y probar este taller en un **Snapdragon X Elite (ARM64)** dispositivo con Windows, con Foundry Local SDK v0.9.0, CLI v0.8.117 y .NET SDK 10.0.

> **Última validación del hardware:** 2026-03-11. Estos informes describen las versiones indicadas abajo, no necesariamente el SDK actual. Aún no se han vuelto a validar en hardware Snapdragon después de la migración del SDK. Los ejemplos actuales de JavaScript usan el SDK 2.5.0.

En Windows, ejecuta `.\validate-npu-workaround.ps1` desde la raíz del repositorio para compilar y probar los ejemplos de C# Los ejemplos pueden descargar modelos. El script registra los indicadores de registro relacionados con la NPU, pero por sí solos esos indicadores no demuestran qué hardware ejecutó la inferencia.

---

## 1. La CPU Snapdragon X Elite no es reconocida por ONNX Runtime

**Estado:** Informe histórico del proyecto upstream [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) se cerró; el comportamiento actual no se ha vuelto a validar
**Gravedad:** Advertencia (no bloqueante)
**Componente:** ONNX Runtime / cpuinfo
**Reproducción histórica:** Cada inicio del servicio de Foundry Local en el dispositivo Snapdragon X Elite probado

Con el SDK anterior, cada inicio del servicio de Foundry Local emitía dos advertencias:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Impacto histórico:** La inferencia funcionaba pese a las advertencias. No se ha comprobado la combinación actual de SDK y dispositivo.

**Esperado:** Snapdragon X Elite debería reconocerse como una CPU ARM64 compatible sin emitir mensajes de nivel de error.

---

## 2. Excepción NullReferenceException de SingleAgent en la primera ejecución

**Estado:** Informe histórico del proyecto upstream [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) se cerró; el comportamiento actual no se ha vuelto a validar
**Gravedad:** Crítica (fallo)
**Componente:** Foundry Local C# SDK + Microsoft Agent Framework
**Reproducción histórica:** Con las versiones indicadas abajo, `dotnet run agent` se bloqueaba inmediatamente después de cargar el modelo.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Contexto:** En la versión histórica, la línea 37 llamaba a `model.IsCachedAsync(default)`. El fallo se produjo en la primera ejecución después de detener el servicio. Las ejecuciones posteriores con el mismo código se completaron correctamente. Desde entonces, cambiaron el ejemplo y los comandos de la CLI; la versión actual aún necesita validación en hardware.

**Impacto:** Intermitente: sugiere una condición de carrera en la inicialización del servicio o en la consulta del catálogo del SDK. La llamada `GetModelAsync()` puede devolver el control antes de que el servicio esté completamente listo.

**Esperado:** `GetModelAsync()` debería bloquearse hasta que el servicio esté listo o devolver un mensaje de error claro si el servicio aún no ha terminado de inicializarse.

---

## 3. C# SDK requiere un RuntimeIdentifier explícito

**Estado:** Informe histórico del proyecto upstream [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) se cerró. En Windows x64, una copia de ejemplo que usaba el SDK 2.5.0 se compiló y ejecutó el chat con un modelo en caché sin un RID explícito. ARM64 y macOS siguen sin verificarse.
**Gravedad:** Falta de documentación
**Componente:** `Microsoft.AI.Foundry.Local` Paquete NuGet
**Reproducción histórica:** Crea un proyecto .NET 8+ sin `<RuntimeIdentifier>` en el `.csproj`

La compilación falla con:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Contexto histórico:** El SDK anterior incluía binarios nativos y requería resolver recursos específicos de cada plataforma. La comprobación en Windows x64 anterior no permite determinar si se necesita la misma solución alternativa en otras plataformas o con otras versiones del SDK.

Esto está documentado en MS Learn ([Cómo usar las finalizaciones de chat nativas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), donde las instrucciones de ejecución muestran:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Sin embargo, los usuarios deben recordar el `-r` indicador cada vez, algo que es fácil olvidar.

**Solución alternativa:** Añade una alternativa de detección automática a tu `.csproj` para que `dotnet run` funcione sin ningún indicador:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` es una propiedad integrada de MSBuild que resuelve automáticamente el RID de la máquina anfitriona. Los proyectos de prueba del propio SDK ya usan este patrón. Los indicadores explícitos `-r` se siguen respetando si se proporcionan.

> **Nota:** El taller `.csproj` incluye esta alternativa para que `dotnet run` funcione de inmediato en cualquier plataforma.

**Esperado:** La `.csproj` plantilla de la documentación de MS Learn debería incluir este patrón de detección automática para que los usuarios no tengan que recordar el `-r` indicador.

---

## 4. Whisper de JavaScript: la transcripción de audio devuelve una salida vacía/binaria

**Estado:** La salida binaria vacía histórica/no se reprodujo en Windows x64 con JavaScript SDK 1.2.4 y un modelo `whisper-tiny`en caché; un archivo WAV corto diferente produjo texto con algunos errores de reconocimiento e indicó una duración de cero para una grabación de 23,4 segundos. Una `AudioSession` comprobación con el SDK 2.5.0 y un archivo corto también devolvió texto, pero reconoció mal nombres de productos y no devolvió duración. El archivo histórico original sigue sin verificarse.
**Gravedad:** Importante
**Componente:** implementación de Whisper en JavaScript (`foundry-local-whisper.mjs`) / `AudioSession`
**Reproducción histórica:** Con JavaScript SDK v0.9.x, `node foundry-local-whisper.mjs` devolvió una salida vacía o binaria en lugar de una transcripción de texto.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Originalmente, solo el quinto archivo de audio devolvía una salida vacía; a partir de v0.9.x, los cinco archivos devolvían un único byte (`\ufffd`) en lugar del texto transcrito. En la comprobación x64 posterior, `zava-customer-inquiry.wav` produjo una transcripción no vacía y sin caracteres de reemplazo, aunque reconoció mal los nombres de productos. El archivo histórico `zava-product-description.wav` no está presente en los datos de prueba actuales.

**Esperado:** `AudioSession` debería devolver una transcripción de texto útil. Compara los nombres y otros detalles con la grabación; la precisión puede variar entre modelos y pistas.

---

## 5. C# SDK histórico 0.9.0: marco de destino

**Estado:** Observación del SDK histórico 0.9.0; el informe relacionado del proyecto upstream [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) se cerró
**Gravedad:** Falta de documentación
**Componente:** `Microsoft.AI.Foundry.Local` Paquete NuGet v0.9.0
**Comando de instalación:** `dotnet add package Microsoft.AI.Foundry.Local`

El paquete NuGet solo incluye un marco de destino:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

No `net9.0` ni `net10.0` están incluidos como TFM. En cambio, el paquete complementario `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) incluye `net8.0`, `net9.0`, `net10.0`, `net472`y `netstandard2.0`.

### Pruebas de compatibilidad

| Marco de destino | Compilación | Ejecución | Notas |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Compatible oficialmente |
| net9.0 | ✅ | ✅ | Se compila mediante compatibilidad futura; se usa en los ejemplos del taller |
| net10.0 | ✅ | ✅ | Se compila y ejecuta mediante compatibilidad futura con el runtime de .NET 10.0.3 |

El ensamblado net8.0 se carga en runtimes más recientes mediante el mecanismo de compatibilidad futura de .NET, por lo que la compilación se completa correctamente. Sin embargo, esto no está documentado ni probado por el equipo del SDK.

El paquete instalado del SDK 2.5.0 contiene `net8.0`, `net9.0` y `netstandard2.0` ensamblados. El taller tiene como destino .NET 10; los tres proyectos se compilaron en Windows x64, pero el comportamiento actual en tiempo de ejecución en el dispositivo ARM64 histórico no se ha vuelto a validar. La tabla solo recoge las pruebas anteriores.

---

## Detalles del entorno

| Componente | Versión |
|-----------|---------|
| Sistema operativo | Windows 11 ARM64 |
| Hardware | Snapdragon X Elite (X1E78100) |
| CLI de Foundry Local | 0.8.117 |
| SDK de Foundry Local (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->