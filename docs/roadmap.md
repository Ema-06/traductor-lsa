# Hoja de ruta

Las duraciones son estimaciones de planificación, no promesas. Un equipo mínimo requiere desarrollo, visión/ML, diseño de interacción, asesoría lingüística LSA y participantes signantes. La consulta y validación comunitaria es trabajo central, no una etapa final.

| Etapa | Entregables | Criterio de salida |
|---|---|---|
| 0. Alianzas y definición (2–4 semanas) | Comité asesor signante, problema y dominio MVP, política de consentimiento y privacidad, evaluación de permisos de datasets | Alcance revisado por personas signantes; autorización de datos clara; vocabulario y usuarios objetivo acordados |
| 1. Prueba de cámara/UI (1–2 semanas) | Aplicación local que abre/cierra webcam, muestra vista, pausa y texto de prueba; logging apagado | Funciona en equipos objetivo y no graba ni transmite frames |
| 2. Baseline aislado (2–4 semanas) | Pipeline reproducible con LSA64; landmarks, TCN/BiLSTM, split por persona, benchmark | Baseline y matriz de errores documentados; licencia revisada; no se confunde baseline con producto |
| 3. Datos de MVP (4–8 semanas, según reclutamiento) | Corpus consentido de frases/dominio, anotaciones revisadas, manifiesto y splits | Representatividad, calidad y permisos aprobados por asesoría/community board |
| 4. Prototipo integrado (3–5 semanas) | Inferencia local, abstención, editor de texto, confirmación y TTS manual | Flujo usable; errores inciertos se abstienen; corrección y cancelación de voz funcionan |
| 5. Evaluación iterativa (3–6 semanas) | Pruebas con signantes nuevos, latencia, rendimiento, sesiones de feedback y correcciones | Criterios de calidad definidos previamente satisfechos o alcance reducido de forma transparente |
| 6. Piloto (4–8 semanas) | Instaladores, documentación, soporte, política de datos, registro de versiones | Riesgos y fallos atendidos; participantes aprueban uso/representación; recuperación/desinstalación documentadas |
| 7. Investigación continua | Secuencia continua LSA-T/propio corpus, modelos CTC/seq2seq, traducción y evaluación lingüística | Datos pareados/licenciados suficientes y mejora validada por signantes respecto del baseline |

## Primer sprint sugerido

1. Crear issues para alcance, comité asesor, permisos de datos y prueba de cámara.
2. Hacer una demo que abra cámara y mantenga indicador de captura con botón Pausar.
3. Congelar el formato de landmarks y timestamps, no el modelo final.
4. Reproducir una línea base sobre LSA64 solo tras revisar sus términos.
5. Escribir protocolo de anotación y consentimiento antes de recopilar material propio.

## Definición de terminado por incremento

- Criterio funcional reproducible y captura de pantalla/demo sin participantes identificables.
- Métricas con splits por signante y condiciones; limitaciones comunicadas.
- Sin secretos, videos privados, datos identificables ni modelos con licencia incierta en GitHub.
- Revisado por al menos una persona signante/experta en LSA para cambios lingüísticos o de UX.
- Issues cerrados o seguimiento registrado; versión de modelo y documentación actualizadas.
