# Scripts

Comandos reproducibles de preparación y evaluación. Documentar cada entrada y sus parámetros.

- `validate_dataset_manifest.py`: exige los metadatos de consentimiento, permiso/licencia y revisión signante, comprueba rutas locales y evita que una misma persona aparezca en más de una partición. Ejecutar únicamente cuando existan datos autorizados y las etiquetas hayan sido revisadas.
- `download_holistic_landmarker.py`: descarga el bundle oficial de rostro, pose y manos y comprueba su SHA-256.
- `extract_landmarks_dataset.py`: valida el manifiesto y extrae secuencias Holistic locales a `data/processed/`; produce datos derivados sensibles, no los agregues a Git.
- `train_landmark_baseline.py`: entrena un SVC experimental, calibra scores con validation y reserva test para evaluación. No está integrado a la demo ni listo para uso comunicacional.
