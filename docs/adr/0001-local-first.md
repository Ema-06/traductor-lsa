# ADR 0001: procesamiento local primero

- Estado: Aceptado para el MVP
- Fecha: 2026-12-15

## Contexto

La función depende de cámara y procesa señales corporales potencialmente identificables. Una arquitectura cloud-first añade latencia, conectividad, costos y transferencia de material sensible antes de que exista una necesidad comprobada.

## Decisión

La captura, extracción de landmarks, inferencia y TTS se ejecutan localmente. El MVP no envía frames, landmarks ni transcripciones a servidores. Si la interfaz y el motor se separan, solo se comunican por loopback y el servicio se detiene al salir.

## Consecuencias

- La operación sin conexión y la privacidad mejoran; el tamaño del modelo y las diferencias de hardware deben medirse.
- Actualizaciones de modelos y reportes voluntarios serán un flujo separado, opt-in y documentado.
- No se habilita almacenamiento de datos de entrenamiento desde el producto. Las sesiones de investigación usan una herramienta y consentimiento separados.
