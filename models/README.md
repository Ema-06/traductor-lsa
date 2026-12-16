# Modelos locales

Los archivos `.task` y pesos se excluyen de Git; el repositorio guarda solo instrucciones, procedencia y checksums.

## MediaPipe Hand Landmarker (demo técnico)

- Fuente: [MediaPipe Hand Landmarker (Full)](https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full)
- Archivo: `hand_landmarker.task`
- Licencia indicada por la ficha del modelo: Apache-2.0.
- SHA-256 fijado por este proyecto: `fbc2a30080c3c557093b5ddfc334698132eb341044ccee322ccf8bcf3607cde1`.
- Descargar/verificar desde la raíz: `python scripts/download_hand_landmarker.py`.

Esta demo detecta hasta dos manos y dibuja landmarks. No reconoce señas ni traduce LSA. Para cualquier modelo que se incorpore al producto se registrarán fuente, revisión, licencia y tarjeta de modelo antes de distribuirlo.
