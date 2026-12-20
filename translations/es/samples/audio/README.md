# Archivos de audio de muestra para la parte 9: transcripción de voz con Whisper

Estos archivos WAV usan `pyttsx3` síntesis de voz y tienen como tema **productos de bricolaje Zava** de la demostración de Creative Writer. Los archivos incluidos en el repositorio se generaron en Windows con SAPI5.

## Generar las muestras

Instala `pyttsx3` en tu entorno de Python y, luego, ejecuta el generador desde la raíz del repositorio:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

El generador omite los archivos existentes que no estén vacíos. Para volver a generar una muestra, primero mueve o elimina el archivo WAV específico que quieras reemplazar. Git ignora los archivos WAV nuevos; las seis muestras existentes que ya están bajo seguimiento seguirán estándolo.

## Archivos de muestra

| Archivo | Escenario | Duración del archivo incluido en el repositorio |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Cliente que pregunta por el **Zava ProGrip Cordless Drill** - par de torsión, duración de la batería y maletín de transporte | 23,4 s |
| `zava-product-review.wav` | Cliente que reseña la **Zava UltraSmooth Interior Paint** - cobertura, tiempo de secado y bajo contenido de COV | 34,9 s |
| `zava-support-call.wav` | Llamada de asistencia sobre el **Zava TitanLock Tool Chest** - llaves de repuesto y revestimientos adicionales para los cajones | 30,6 s |
| `zava-project-planning.wav` | Aficionado al bricolaje que planifica una terraza en el patio con **Zava EcoBoard Composite Decking** e iluminación BrightBeam | 38,3 s |
| `zava-workshop-setup.wav` | Recorrido por un taller completo que utiliza **los cinco productos Zava** | 48,9 s |
| `zava-full-project-walkthrough.wav` | Recorrido ampliado por la renovación de un garaje que utiliza **todos los productos Zava** (para probar audio de larga duración, consulta [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 s |

## Notas

- El script da preferencia a una voz instalada de inglés estadounidense o a David; si ninguna está disponible, utiliza la primera voz instalada o la voz predeterminada del motor. Establece la velocidad del habla en 160 palabras por minuto. La duración generada y la voz dependen de la plataforma y de las voces instaladas.
- Todos los escenarios hacen referencia a productos de [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->