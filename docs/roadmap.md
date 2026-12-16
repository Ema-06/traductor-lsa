# Hoja de ruta

Las duraciones son estimaciones, no promesas. El orden toma de la referencia compartida el avance por hitos verificables, y agrega las revisiones lingüísticas, privacidad y evaluación específicas del proyecto. La participación de personas signantes es trabajo central desde la definición, no una etapa final.

| Etapa | Entregables | Criterio de salida |
|---|---|---|
| 0. Alcance y consulta comunitaria | Dominio cotidiano, intenciones/candidatos priorizados, personas asesoras, política de consentimiento, revisión de permisos | Vocabulario y propósito revisados con signantes; permisos claros antes de grabar |
| 1. Demo cámara + landmarks | Entorno virtual, webcam local, detección/dibujo de hasta dos manos, tasa de cuadros visible | La demo abre y libera la cámara, no guarda frames y se describe claramente como detector de landmarks, no traductor |
| 2. Representación corporal y temporal | Añadir pose/rostro según evaluación; fijar timestamps y esquema de landmarks versionado | Se preserva ubicación, movimiento y señales no manuales necesarias antes de entrenar clases lingüísticas |
| 3. Baseline de reconocimiento aislado | Pipeline reproducible sobre un recurso LSA con permiso confirmado; baseline simple y matriz de errores; separación por participante | Métricas y restricciones documentadas; no se extrapola de señas aisladas a frases o conversación |
| 4. Dataset del dominio | Candidatos lingüísticos acordados, protocolo de anotación/consentimiento accesible, muestra piloto y splits | Anotación revisada; diversidad y permisos suficientes; número de muestras decidido desde el piloto, no fijado de antemano |
| 5. Prototipo de texto y voz | Inferencia local, control de repetición/abstención, editor de texto, confirmar y reproducir voz manualmente | Predicciones inciertas no se leen; salida corregible; historial solo temporal en memoria |
| 6. Evaluación con signantes | Pruebas con personas no vistas, condiciones variadas, latencia, errores y feedback | Criterios fijados antes de evaluar; limitaciones y desempeño comunicados con transparencia |
| 7. Piloto documentado | Paquete instalable, ayuda, límites, política de datos y modelo card | Aprobación de uso y representación por asesoría; proceso de soporte/retiro de datos documentado |
| 8. Investigación de traducción continua | Corpus pareado y licenciado, alineación, modelos CTC/seq2seq, evaluación lingüística | Datos suficientes y mejora revisada por signantes; objetivo presentado como investigación, no como capacidad ya lograda |

## Primer incremento implementado

La demo `lsa-vision-demo` abre la cámara integrada de la Lenovo con `--camera-index 1`, ejecuta MediaPipe Hand Landmarker con hasta dos manos, dibuja el esqueleto y muestra FPS. El índice 0 corresponde a la cámara virtual de Smart Connect y puede entregar imagen vacía en este equipo. El modelo se descarga localmente con checksum; modelo y video quedan fuera de Git. En una observación inicial se detectó una mano y la pantalla mostró 10.1 FPS a 640×480; falta una medición sostenida con una y dos manos en condiciones de iluminación controladas. El texto de estado ahora queda legible en la vista espejada.

## Próximo incremento recomendado

1. Probar la Lenovo y su cámara integrada con la demo; confirmar permisos de Windows si la cámara no abre.
2. Medir FPS y estabilidad en esa computadora y ajustar resolución/backend si hace falta.
3. Decidir con asesoría LSA si la representación requiere pose y rostro, además de manos, antes de entrenar vocabulario.
4. Preparar el primer protocolo de vocabulario cotidiano y anotación revisada por personas signantes.

## Definición de terminado por incremento

- Criterio funcional reproducible y captura de pantalla/demo sin participantes identificables.
- Métricas con splits por signante y condiciones; limitaciones comunicadas.
- Sin secretos, videos privados, datos identificables ni modelos con licencia incierta en GitHub.
- Revisado por personas signantes/asesoría LSA cuando cambien vocabulario, etiquetas, traducciones o UX lingüística.
- Issues cerrados o seguimiento registrado; documentación y versión de modelo actualizadas.
