# Datos y evaluación

## Fuentes existentes

- **LSA64:** 3.200 videos con 64 tipos de señas aisladas y diez participantes no expertos que aprendieron las señas mediante videos. El conjunto no contiene las tres intenciones elegidas (`saludo`, `no entendí`, `repetir`), así que no sirve para entrenar este MVP. La ficha del autor publica CC BY-NC-SA 4.0, mientras que una página espejo muestra CC BY-NC-ND 4.0; esta discrepancia requiere confirmación directa antes de usar o derivar datos. Véanse la [ficha del autor](https://facundoq.github.io/datasets/lsa64/) y la [página espejo de MIDUSI](https://midusi.github.io/lsa64/).
- **LSA-T:** corpus continuo de videos de CN Sordos pareados con subtítulos en español y keypoints. La página pública describe una publicación académica de 14.880 clips/103 signantes y una descarga actual que muestra 8.459 clips. Verificar versión exacta, derechos del video original, licencia de cada archivo y validez de subtítulos antes de entrenar o publicar derivados.
- **Señario:** recurso de referencia léxica y pedagógica; no asumir que habilita recolección masiva ni entrenamiento sin revisar permisos y hablar con quienes lo produjeron.

No usar datos de ASL, LSE u otra lengua de señas como sustituto de LSA. Sirven para comparar técnicas, no para representar el vocabulario o gramática local.

## Manifiesto de datos

Antes de entrenar, completar una copia local de [`data/manifest.template.csv`](../data/manifest.template.csv) con `sample_id`, códigos seudónimos de participante/sesión, `split`, `intent_id`, ruta local, referencia separada de consentimiento, alcance de uso, permiso/licencia y estado de revisión LSA. `permission_or_license` debe apuntar a una licencia o registro de permiso confirmado; el validador rechaza etiquetas pendientes, permisos sin referencia, rutas fuera de la carpeta de datos, clases que falten en algún split y participantes repetidos entre splits:

```powershell
py scripts/validate_dataset_manifest.py data/manifest.csv --data-root data
```

El validador es una puerta de metadatos, no una verificación legal ni una comprobación del contenido de los consentimientos. Ningún archivo de participante se guarda en Git.

## Extracción y baseline experimental

Cuando haya videos autorizados y todas las etiquetas estén revisadas, se puede extraer un tensor temporal local con el bundle Holistic (blendshapes faciales, pose de torso/brazos y landmarks de ambas manos):

```powershell
.\.venv\Scripts\python.exe scripts\extract_landmarks_dataset.py data\manifest.csv --data-root data
```

El archivo por defecto queda en `data/processed/holistic-features-v1.npz`, carpeta excluida de Git. Aunque no contiene píxeles, conserva información corporal sensible y permanece local. Después se puede entrenar un SVC RBF experimental calibrado con `validation` y evaluado una sola vez en `test`:

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[vision,training]"
.\.venv\Scripts\python.exe scripts\train_landmark_baseline.py data\processed\holistic-features-v1.npz
```

El artefacto y el informe se guardan en `models/` (excluido de Git). Es una prueba de clasificación aislada, no un traductor; todavía requiere seleccionar un umbral de abstención a partir de resultados, revisar errores con signantes y conectarlo a la interfaz solo después de aprobar el vocabulario. No cargar archivos `joblib` de procedencia desconocida.

## Recolección propia

1. Definir junto con comunidad signante un dominio acotado y propósito claro.
2. Convocar personas signantes adultas con diversidad de región, estilo y experiencia; remunerar trabajo de grabación y anotación.
3. Explicar el estudio en LSA y español accesible; consentimiento separado para grabar, procesar, entrenar, publicar videos, publicar landmarks y compartir modelos.
4. Grabar en condiciones variadas, frente y ligeramente fuera de eje, con rostro/manos/cuerpo visibles y fondos realistas; evitar instrucciones que fuercen movimientos no naturales.
5. Anotar etiqueta LSA consensuada, traducción española, variantes, contexto, timestamps y calidad. Mantener campo de desacuerdo y notas de revisión.
6. Permitir retiro del consentimiento y describir qué copias/versiones se pueden borrar y qué limitaciones existen sobre modelos ya publicados.
7. Separar identidad/contacto de clips y controlar acceso. Revisar legislación argentina aplicable y asesoría institucional antes de recoger datos sensibles/biométricos.

### Manifiesto de ejemplo (sin datos reales)

```csv
sample_id,participant_group,session_id,split,sign_variant,gloss_or_label,spanish_text,start_ms,end_ms,consent_scope,review_status
SAMPLE-0001,P03,SES-01,train,regional_variant,ETIQUETA_VALIDADA,Texto validado,0,1200,internal_training,reviewed
```

No guardar nombres, correos ni consentimientos dentro del manifiesto publicado. `participant_group` debe ser seudónimo aleatorio; la tabla de correspondencia se conserva aparte con acceso restringido.

## Partición y métricas

- Crear splits antes de entrenar, con personas completamente separadas por split; usar `GroupKFold` por participante en experimentos pequeños y reservar participantes para test final.
- Reportar cantidad de personas, sesiones, ejemplos por clase y condiciones en cada partición.
- Señas aisladas: macro-F1, balanced accuracy, top-k, recall por clase, matriz de confusión, cobertura-error y ECE/Brier para calibración.
- Secuencia/traducción: WER sobre tokens si hay una representación consensuada, chrF/BLEU como comparación automática auxiliar, además de evaluación humana de sentido, negación, preguntas, referente, omisiones y fluidez.
- Producto: latencia p50/p95 desde captura al texto, falsos reconocimientos por minuto, tasa de abstención, correcciones por frase, FPS y recursos CPU/RAM.
- Desglosar errores por signante y condición cuando el tamaño del grupo proteja privacidad; no publicar comparativas que reidentifiquen participantes.
- Mantener un set de test congelado, no inspeccionarlo para ajustar repetidamente el modelo. Recolectar un test externo para usuarios y webcams no vistos.

## Puerta de publicación de un modelo

Cada versión incluye: identificador, fecha, licencia/uso permitido, fuentes y versiones de datos, splits por grupo, arquitectura, hiperparámetros, métricas, limitaciones conocidas, usos no aptos, responsable de revisión lingüística y SHA-256. Un modelo no se distribuye si hay permisos insuficientes o una caída grave para subgrupos/variantes.
