# Datos locales

Las carpetas `raw/` y `processed/` están excluidas de Git. No guardar aquí videos, rostros, voces ni landmarks de participantes hasta tener consentimiento, finalidad y licencia acordados. Este repositorio conserva solo documentación y manifiestos de ejemplo sin datos personales.

El vocabulario inicial propuesto contiene IDs de intención y textos en español provisorios. No son etiquetas de señas LSA listas para entrenar; consultar [el alcance del MVP](../docs/mvp-scope-conversation.md) antes de anotar datos. El script [validate_dataset_manifest.py](../scripts/validate_dataset_manifest.py) exige que cada muestra tenga permiso, alcance de consentimiento y revisión LSA aprobada, y verifica la separación por participante antes de iniciar entrenamiento.
