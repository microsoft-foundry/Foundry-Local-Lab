# Parte 1: Primeros pasos con Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## ¿Qué es Foundry Local?

[Foundry Local](https://foundrylocal.ai) te permite ejecutar modelos de IA **directamente en tu computadora**, sin una suscripción a Azure. Se necesita conexión a Internet para descargar inicialmente los modelos y los proveedores de ejecución; después de la configuración, la inferencia se ejecuta localmente. El servicio:

- **Descarga y ejecuta modelos localmente** con optimización automática del hardware (GPU, CPU o NPU)
- **Proporciona una API compatible con OpenAI** para que puedas usar SDK y herramientas conocidos
- **No requiere una suscripción a Azure** ni registrarse: solo instala y empieza a crear

Piensa en ello como tener tu propia IA privada que se ejecuta completamente en tu equipo.

## Objetivos de aprendizaje

Al finalizar este laboratorio, podrás:

- Instalar la CLI de Foundry Local en tu sistema operativo
- Entender qué son los alias de modelo y cómo funcionan
- Descargar y ejecutar tu primer modelo de IA local
- Enviar un mensaje de chat a un modelo local desde la línea de comandos
- Entender la diferencia entre los modelos de IA locales y los alojados en la nube

---

## Requisitos previos

### Requisitos del sistema

| Requisito | Mínimo | Recomendado |
|-------------|---------|-------------|
| **RAM** | Varía según el modelo | 8 GB o más para los ejemplos del taller |
| **Espacio en disco** | Varía según el modelo y el proveedor de ejecución | 10 GB libres para las descargas del taller |
| **CPU / GPU / NPU** | Un dispositivo y un proveedor de ejecución compatibles | Consulta las [recomendaciones de hardware](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) para tu dispositivo |
| **Sistema operativo** | Windows, macOS en Apple silicon o Linux compatible | Consulta la [información de la plataforma](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Nota:** Un alias selecciona una variante disponible para tu hardware. Los proveedores de CPU, GPU y NPU disponibles dependen de tu dispositivo, los controladores y el modelo.

### Instalar la CLI de Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Consulta las [versiones de Foundry Local](https://github.com/microsoft/Foundry-Local/releases) para ver los paquetes de Linux disponibles y los requisitos de la plataforma.

Verifica la instalación:
```bash
foundry --version
```

---

## Ejercicios del laboratorio

### Ejercicio 1: Explorar los modelos disponibles

Foundry Local incluye un catálogo de modelos de código abierto preoptimizados. Muestra la lista:

```bash
foundry model list
```

El catálogo incluye modelos de chat como `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` y `qwen3-0.6b`, y modelos de voz como `whisper-base` y `whisper-large-v3-turbo`. La disponibilidad, el tamaño de descarga y las funciones compatibles varían según la variante del modelo. Usa `foundry model info <alias>` y `foundry model list --variants` para inspeccionar el catálogo actual.

> **¿Qué es un alias de modelo?** Un alias como `phi-3.5-mini` es un nombre corto para un modelo. Foundry Local selecciona una variante disponible para tu hardware; especifica el ID de una variante si necesitas una para un dispositivo concreto.

### Ejercicio 2: Ejecutar tu primer modelo

Descarga un modelo y comienza a conversar con él de forma interactiva:

```bash
foundry run phi-3.5-mini
```

La primera vez que lo ejecutes, Foundry Local hará lo siguiente:
1. Detectar tu hardware
2. Descargar la variante óptima del modelo (esto puede tardar unos minutos)
3. Cargar el modelo en la memoria
4. Iniciar una sesión de chat interactiva

Prueba a hacerle algunas preguntas:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Escribe `exit` o presiona `Ctrl+C` para salir.

### Ejercicio 3: Descargar un modelo previamente

Si quieres descargar un modelo sin iniciar un chat:

```bash
foundry model download phi-3.5-mini
```

Comprueba qué modelos ya están descargados en tu equipo:

```bash
foundry cache list
```

### Ejercicio 4: Entender la arquitectura

El SDK puede ejecutar inferencias en tu aplicación o exponer un **servicio HTTP local** opcional con una API REST compatible con OpenAI. Para los ejemplos basados en el servicio de este taller:

1. Inicia el servicio local cuando tu cliente necesite acceso HTTP.
2. Busca su punto de conexión en lugar de dar por hecho un puerto. Usa `foundry server status` para el servicio de la CLI o la información del punto de conexión del SDK para un servicio gestionado por el SDK.
3. Usa una biblioteca cliente compatible para enviar solicitudes a ese punto de conexión.

![Arquitectura de Foundry Local](../../../translated_images/es/part1-architecture.f6887b84d23f9e1d.webp)

> **Importante:** Un servicio local puede usar un puerto dinámico o uno configurado. Comprueba su punto de conexión actual antes de enviar solicitudes; no des por hecho que un puerto de ejemplo coincide con el de tu equipo.

---

## Conclusiones clave

| Concepto | Lo que aprendiste |
|---------|------------------|
| IA en el dispositivo | La inferencia se ejecuta en tu dispositivo; las descargas iniciales del modelo y del proveedor requieren acceso a Internet |
| Alias de modelo | Los alias como `phi-3.5-mini` seleccionan automáticamente la mejor variante para tu hardware |
| Puertos del servicio | Comprueba el punto de conexión del servicio en lugar de dar por hecho un puerto |
| CLI y SDK | Usa la CLI (`foundry run`) o el SDK; el servicio HTTP del SDK es opcional |

---

## Próximos pasos

Continúa con [Parte 2: Análisis detallado del SDK de Foundry Local](part2-foundry-local-sdk.md) para dominar la API del SDK para administrar modelos, servicios y almacenamiento en caché mediante programación.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->