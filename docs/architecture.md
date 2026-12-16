# Arquitectura propuesta

## 1. Principios

1. **Local primero:** video y landmarks se procesan en el equipo; la salida de voz se sintetiza allí. No se transmiten imágenes.
2. **LSA con participación signante:** definición del vocabulario, etiquetas, variantes, pruebas y decisiones de producto incluyen personas sordas y hablantes de LSA remuneradas.
3. **Confianza calibrada:** el sistema puede abstenerse. Una hipótesis incierta no se convierte en una frase definitiva ni se lee automáticamente.
4. **Separar reconocimiento y traducción:** identificar secuencias de señas no equivale a traducir una lengua a otra.
5. **Medir generalización:** separar entrenamiento y prueba por persona, y documentar dispositivo, iluminación y variantes.
6. **Trazabilidad:** cada modelo tiene versión, datos de entrenamiento, licencia, métricas, limitaciones y hash.

## 2. Alcance por etapas

- **MVP (recomendado):** frases/expresiones cortas del dominio acordado, entrenadas con videos nuevos de múltiples signantes; confirmar y editar texto antes de voz. Puede incluir modo de señas aisladas como demostración técnica.
- **V1:** vocabulario y secuencias más amplias, segmentación temporal, adaptación a signantes/dispositivos y evaluación externa.
- **Investigación:** traducción continua LSA→español con modelo secuencia-a-secuencia. No se presenta como resuelta ni se infiere una frase por coincidencias aisladas.

LSA64 contiene videos de 64 señas aisladas realizadas por 10 sujetos; sirve para reproducir un baseline, no para afirmar comprensión de conversaciones. LSA-T aporta secuencias continuas y subtítulos, pero hay que revisar términos, sesgos de dominio y permisos antes de incorporarlo.

## 3. Diagrama de componentes

```mermaid
flowchart LR
  C[Webcam] -->|frames en memoria| UI[Aplicación local]
  UI -->|frames RGB / control| CV[Captura y preprocesamiento]
  CV -->|secuencia temporal| LM[Landmarks rostro + pose + manos]
  LM -->|ventanas normalizadas| REC[Reconocedor temporal LSA]
  REC -->|hipótesis + confianza + timestamps| DEC[Decodificador / abstención]
  DEC -->|texto candidato| EDIT[Editor y confirmación]
  EDIT -->|texto confirmado| TTS[Síntesis de voz local]
  TTS --> SPK[Altavoces]
  UI -->|métricas anónimas opcionales, apagadas por defecto| LOG[Registro local]
  CFG[Config. modelo y vocabulario] --> REC
```

## 4. Componentes y responsabilidades

| Componente | Responsabilidad | Tecnología propuesta |
|---|---|---|
| Interfaz y cámara | Solicitar permiso de cámara, vista previa, iniciar/detener, indicador de privacidad, texto editable y reproducción | Python + PySide6 para una app desktop simple; alternativa: React local con getUserMedia y servicio local. Elegir una sola tras prototipo de cámara |
| Captura | Leer webcam a 20–30 fps, timestamp monotónico, resize controlado, cola acotada y descarte de frames atrasados | OpenCV; no persistir frames por defecto |
| Landmarks | Estimar manos, pose y rostro para preservar movimiento y señales no manuales | MediaPipe Tasks: Hand Landmarker para el primer demo; evaluar pose y rostro antes de afirmar reconocimiento de LSA. Versionar cada modelo y configuración |
| Preprocesamiento | Normalizar por escala y posición corporal, rellenar faltantes con máscara, conservar lateralidad, suavizado temporal moderado | NumPy; normalización relativa a hombros/torso, no coordenadas absolutas de pantalla |
| Reconocedor | Clasificar ventanas de señas o emitir tokens/subunidades temporales | Baseline: TCN o BiLSTM sobre landmarks; comparar contra Transformer temporal. Para secuencia continua, encoder temporal + CTC como baseline de alineación; luego encoder-decoder si hay datos y validación lingüística suficientes |
| Decodificador | Histeresis temporal, ventana de contexto, umbral calibrado, rechazo de baja confianza y control de repeticiones | Python; umbral calibrado en set de validación independiente, no un valor arbitrario |
| Traducción | Convertir secuencias reconocidas a español legible preservando intención | En MVP: plantillas revisadas por LSA. Más adelante: modelo seq2seq entrenado con corpus pareado y evaluación por signantes; no usar LLM como autoridad lingüística |
| Texto/voz | Mostrar candidato; permitir editar/confirmar; leer solo tras acción explícita | TTS local del sistema (Windows SAPI, macOS AVSpeechSynthesizer, Linux espeak-ng u otra voz local disponible) |
| Modelo y vocabulario | Cargar artefactos versionados, esquema de etiquetas, metadatos de entrenamiento | Scikit-learn (Random Forest/SVM) como baseline aislado; luego comparar TCN/GRU/LSTM en un único framework temporal (borrador: PyTorch). ONNX Runtime solo si el benchmark confirma equivalencia |
| Evaluación | Métricas por clase, signante y condición, matriz de confusión, latencia y tasa de abstención | pytest para unitarias; scripts Python reproducibles y reportes sin video público |

**Stack por hitos:** Python, OpenCV y MediaPipe para cámara/landmarks; PySide6 para escritorio; NumPy para features. El entorno local observado usa Python 3.13.5. A la fecha de esta revisión existen wheels de MediaPipe 1.4.0 para Windows x86-64 y de TensorFlow 2.22.0 para CPython 3.13/Windows x86-64, pero todavía hay que instalar y validar las dependencias juntas en un entorno virtual. Scikit-learn sirve para el primer baseline; el framework temporal queda para una comparación posterior. La inferencia se planifica CPU-first. No instalar TensorFlow y PyTorch a la vez antes de necesitar la etapa de entrenamiento. Empaquetado con PyInstaller/Briefcase después de validar el prototipo.

## 5. Conexiones y contratos

### Flujo en tiempo real

1. Usuario acepta cámara; UI abre webcam seleccionada.
2. Captura crea frames RGB con timestamp monotónico. El buffer mantiene solo los últimos frames para limitar latencia.
3. Cada frame pasa por landmarks; la cámara se cierra al pausar o salir.
4. Se acumulan ventanas temporales de landmarks (por ejemplo, 1–3 s para el primer experimento; el valor final se aprende/valida con datos).
5. El reconocedor produce clase/token y score por ventana. El decodificador suaviza, aplica abstención y conserva timestamps.
6. La UI muestra texto tentativo; persona signante u oyente lo corrige/confirma.
7. El TTS reproduce únicamente texto confirmado, a solicitud del usuario.

### Contrato de inferencia (conceptual)

Entrada: `Frame(timestamp_ms, rgb)`; salida por ventana: `Hypothesis(label, score, start_ms, end_ms, model_version)`. El módulo de traducción entrega `Candidate(text, confidence, alternatives, source_tokens)`. Nunca enviar un score como si fuera probabilidad fiable hasta calibrarlo.

La base ejecutable está en `src/lsa_translator/recognition/` y `src/lsa_translator/translation/catalog.py`. El extractor y trainer producen un baseline Holistic experimental desde clips autorizados y un manifiesto validado; el loader convierte sus probabilidades calibradas en hipótesis. El decodificador exige una política cuyos umbrales tengan referencia de validación, y se abstiene si la política no existe. El catálogo de texto está vacío por defecto y solo crea `TextCandidate` para frases cargadas explícitamente como revisadas; cada candidato exige confirmación. El baseline no está conectado a la demo y no hay una frase aprobada cargada.

Si interfaz e inferencia corren en procesos separados, usar WebSocket en `127.0.0.1` con mensajes versionados y autenticación aleatoria de sesión. Restringir CORS/origen, no abrir escucha de red LAN. El canal solo transporta frames si se requiere; preferir landmarks para reducir ancho de banda. Para PySide6 monolítico, usar señales/colas internas en lugar de red.

### Requisitos no funcionales iniciales

- Inferencia fluida en CPU de computadora estándar; medir, no prometer FPS/latencia antes de tener prototipo.
- La UI diferencia “escuchando”, “seña detectada”, “revisar” y “no reconocido”.
- Botón visible para pausar cámara, corregir texto y cancelar voz.
- Procesamiento temporal en memoria; grabación y telemetría desactivadas por defecto.
- La app funciona sin conexión después de instalar modelos y voces.
- No incluir automáticamente rostros, voz ni videos en logs o issues.

## 6. Algoritmos

### A. Señas aisladas (baseline)

1. Extraer trayectoria multicanal de landmarks de manos, cara y pose.
2. Normalizar con escala del torso; conservar relación espacial entre ambas manos y cuerpo.
3. Muestrear o interpolar a longitud fija con máscara de observación.
4. Entrenar TCN/BiLSTM/Transformer temporal con cross-entropy; comparar un baseline clásico (SVM sobre features) para establecer referencia.
5. Aumentar solo transformaciones plausibles revisadas por signantes: escala/traslación leve, ruido de landmarks y velocidad. No voltear horizontalmente a ciegas porque puede cambiar lateralidad/dominancia/rasgos lingüísticos.
6. Evaluar top-1/top-5, macro-F1, matriz de confusión y rechazo por clase; split por persona.

### B. Señas continuas (camino de investigación)

1. Segmentar con landmarks/cambios temporales y/o predictor de límites; no asumir pausas claras entre signos.
2. Encoder temporal que represente articuladores manuales y no manuales.
3. Baseline CTC para secuencia de tokens cuando existan anotaciones compatibles; comparar segmentación supervisada y encoder-decoder.
4. Decodificador produce texto de LSA (glosas si comunidad y anotación lo acuerdan) y componente de traducción a español. Glosas son anotación, no transcripción literal completa de la lengua.
5. Entrenar traducción con corpus pareado LSA-español revisado; medir BLEU/chrF como señales auxiliares, más evaluación humana de adecuación, omisiones, negación, referentes y sentido.

### C. Abstención y calibración

Calibrar scores con validación (temperature scaling/isotonic si los datos lo permiten). Elegir umbral según riesgo de confusión y tasa aceptable de revisión, reportar curvas cobertura-error. Si no supera criterio de confianza, mostrar “No pude reconocer con seguridad” y no hablar.

## 7. Datos y aprendizaje

- Empezar con LSA64 para reproducir baseline académico tras confirmar licencia/uso; no mezclar test con entrenamiento.
- Evaluar LSA-T para tareas de secuencia solo tras revisión de condiciones, atribución, derechos del material audiovisual y etiquetas.
- Construir un corpus propio para el vocabulario real de MVP: varios signantes, edades/tonos de piel/estilos/velocidades/regiones, cámaras y fondos variados; incluir repeticiones naturales, frases negativas, preguntas y señas de dos manos según alcance.
- Anotar por persona experta/signante: inicio/fin, etiqueta consensuada, variantes regionales, traducción validada, calidad y permisos. Registrar desacuerdo en vez de forzar una etiqueta única.
- Consentimiento informado accesible en LSA y español, finalidad concreta, retención, acceso, publicación, uso para entrenamiento y procedimiento de retiro. Separar datos identificables del dataset de trabajo.
- Versionar metadatos/manifiestos y hashes; almacenar dataset grande fuera de Git (DVC/almacenamiento con control de acceso) solo después de definir licencias y permisos. Nunca subir datos personales o videos sin consentimiento explícito.

## 8. Validación y criterios

- Partición por signante: no compartir participantes entre train/validation/test; mantener un set externo de usuarios nuevos.
- Reportar macro-F1 y recall por clase, tasa de abstención, calibración, tasa de falsos positivos, latencia de extremo a extremo, fallos de detección de manos y desempeño por condiciones.
- Pruebas con participantes signantes remunerados; revisar errores de forma conjunta y permitir reportar daño/representación inadecuada.
- MVP no se declara “traductor de LSA” general. Se describe como prototipo de reconocimiento de un vocabulario/dominio y se muestran límites en UI y README.

## 9. Seguridad y privacidad

- Cámara con permiso explícito por sesión; indicador permanente cuando está activa.
- Frames y landmarks en memoria; grabación solo en una herramienta de recolección separada, con consentimiento y controles.
- Sin analítica remota por defecto; crash reports sin frames, texto personal ni identificadores.
- Servidor local limitado a loopback si existe; secreto aleatorio y cierre al salir.
- Retención, eliminación, control de acceso y procedimiento de retiro documentados antes de invitar participantes.

