# Hoja de ruta

Las duraciones son estimaciones, no promesas. El orden toma de la referencia compartida el avance por hitos verificables, y agrega las revisiones lingüísticas, privacidad y evaluación específicas del proyecto. La participación de personas signantes es trabajo central desde la definición, no una etapa final.

| Etapa | Entregables | Criterio de salida |
|---|---|---|
| 0. Alcance y consulta comunitaria | Dominio cotidiano, intenciones/candidatos priorizados, personas asesoras, política de consentimiento, revisión de permisos | Vocabulario y propósito revisados con signantes; permisos claros antes de grabar |
| 1. Entorno y cámara | Entorno virtual, cámara webcam abre/pausa/cierra, vista previa local, tasa de cuadros visible, sin grabación | Captura estable en el equipo objetivo; se libera la cámara al pausar/cerrar; ningún frame sale del equipo |
| 2. Landmarks | Visualización de manos con MediaPipe; luego prueba de pose/rostro; timestamps y representación temporal versionados | Demostración detecta articuladores disponibles; la documentación aclara que el detector de manos solo no traduce LSA |
| 3. Baseline de reconocimiento aislado | Pipeline reproducible sobre un recurso LSA con permiso confirmado; baseline simple y matriz de errores; separación por participante | Métricas y restricciones documentadas; no se extrapola de señas aisladas a frases o conversación |
| 4. Dataset del dominio | Candidatos lingüísticos acordados, protocolo de anotación/consentimiento accesible, muestra piloto y splits | Anotación revisada; diversidad y permisos suficientes; número de muestras decidido desde el piloto, no fijado de antemano |
| 5. Prototipo de texto y voz | Inferencia local, control de repetición/abstención, editor de texto, confirmar y reproducir voz manualmente | Predicciones inciertas no se leen; salida corregible; historial solo temporal en memoria |
| 6. Evaluación con signantes | Pruebas con personas no vistas, condiciones variadas, latencia, errores y feedback | Criterios fijados antes de evaluar; limitaciones y desempeño comunicados con transparencia |
| 7. Piloto documentado | Paquete instalable, ayuda, límites, política de datos y modelo card | Aprobación de uso y representación por asesoría; proceso de soporte/retiro de datos documentado |
| 8. Investigación de traducción continua | Corpus pareado y licenciado, alineación, modelos CTC/seq2seq, evaluación lingüística | Datos suficientes y mejora revisada por signantes; objetivo presentado como investigación, no como capacidad ya lograda |

## Primer incremento recomendado

1. Confirmar que la computadora elegida y su cámara son las que se usarán para desarrollar.
2. Crear un entorno virtual con una versión de Python soportada por OpenCV y MediaPipe en ese equipo.
3. Implementar una vista previa que abra, pause y libere la cámara; no guardar fotogramas.
4. Añadir MediaPipe Hand Landmarker como demo de visión, no como traductor.
5. Medir CPU/latencia a la resolución real y recién entonces decidir si se agrega pose/rostro y cómo se ejecutará el modelo temporal.

## Definición de terminado por incremento

- Criterio funcional reproducible y captura de pantalla/demo sin participantes identificables.
- Métricas con splits por signante y condiciones; limitaciones comunicadas.
- Sin secretos, videos privados, datos identificables ni modelos con licencia incierta en GitHub.
- Revisado por personas signantes/asesoría LSA cuando cambien vocabulario, etiquetas, traducciones o UX lingüística.
- Issues cerrados o seguimiento registrado; documentación y versión de modelo actualizadas.
