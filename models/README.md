# Modelos locales

Los archivos `.task` y pesos se excluyen de Git; el repositorio guarda solo instrucciones, procedencia y checksums.

## MediaPipe Hand Landmarker (demo técnico)

- Fuente: [MediaPipe Hand Landmarker (Full)](https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full)
- Archivo: `hand_landmarker.task`
- Licencia indicada por la ficha del modelo: Apache-2.0.
- SHA-256 fijado por este proyecto: `fbc2a30080c3c557093b5ddfc334698132eb341044ccee322ccf8bcf3607cde1`.
- Descargar/verificar desde la raíz: `python scripts/download_hand_landmarker.py`.

Esta demo detecta hasta dos manos y dibuja landmarks. No reconoce señas ni traduce LSA. Para cualquier modelo que se incorpore al producto se registrarán fuente, revisión, licencia y tarjeta de modelo antes de distribuirlo.

## MediaPipe Holistic Landmarker (demo de escritorio)

- Fuente: [modelo oficial Holistic Landmarker](https://storage.googleapis.com/mediapipe-models/holistic_landmarker/holistic_landmarker/float16/1/holistic_landmarker.task) y [guía oficial](https://developers.google.com/edge/mediapipe/solutions/vision/holistic_landmarker?hl=es-419).
- Archivo: `holistic_landmarker.task` (ignorado por Git; unos 13 MB).
- SHA-256: `e2dab61191e2dcd0a15f943d8e3ed1dce13c82dfa597b9dd39f562975a50c3f8`.
- La guía publica tarjetas de modelo Apache 2.0 para los modelos de pose, rostro y manos que componen el bundle.
- Descargar/verificar: `.\.venv\Scripts\python.exe scripts\download_holistic_landmarker.py`.

La demo calcula rostro, pose y manos en memoria. No conserva landmarks ni cuadros; no es reconocimiento LSA.
