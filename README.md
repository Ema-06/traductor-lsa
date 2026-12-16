# Traductor LSA

Prototipo local para reconocer un alcance acotado de Lengua de Señas Argentina (LSA) desde una cámara web, mostrar un texto editable y reproducir voz solo cuando la persona lo confirma.

> Estado: tres de las 12 intenciones cotidianas están priorizadas para el primer alcance; selección, formas LSA y frases siguen pendientes de revisión por personas signantes. Todavía no reconoce señas. No reemplaza intérpretes ni debe usarse como único canal en situaciones médicas, legales, de emergencia o consentimiento.

## Principios

- LSA es una lengua natural con gramática, variaciones y señales manuales y no manuales; no se modela como una lista de gestos equivalentes al español.
- Empezaremos con un vocabulario/dominio pequeño validado por personas signantes y ampliaremos solo con datos y evaluación adecuados.
- Cámara e inferencia se procesarán localmente por defecto. No se registran ni envían videos.
- La aplicación debe poder abstenerse ante incertidumbre. La voz requiere confirmación explícita.

## Estructura

```text
src/lsa_translator/  aplicación Python por módulos
  app/               composición y ciclo de vida
  camera/            captura de webcam
  vision/            landmarks y preprocesamiento
  recognition/       modelos temporales y abstención
  translation/       salida en español validada
  speech/            síntesis local de voz
  ui/                interfaz de escritorio
configs/              configuración y vocabulario de ejemplo
data/                 documentación local de datos (videos excluidos de Git)
models/                metadatos de modelos (pesos excluidos de Git)
scripts/               comandos reproducibles
tests/                 espacio reservado para pruebas sin clips personales
docs/                  arquitectura, datos, evaluación y hoja de ruta
.github/               plantillas de issues y pull requests
.vscode/               ajustes recomendados del editor
```

## Primera demo: cámara y landmarks de manos

Esta demo detecta hasta dos manos y dibuja sus landmarks. **No reconoce señas ni traduce LSA.** Los frames se procesan en memoria y no se guardan. Presiona `Q` o `Esc` para salir.

En PowerShell, desde la raíz del repositorio:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[vision]"
python scripts/download_hand_landmarker.py
lsa-vision-demo
```

Si Windows usa otro índice para la cámara integrada, ejecútala con `lsa-vision-demo --camera-index 1` (o el índice detectado). En la Lenovo de desarrollo, el índice `0` abre la cámara virtual de Smart Connect y puede mostrar una imagen vacía; el índice `1` abre la cámara integrada y ya fue confirmado. La demo usa 640×480 y CPU como punto de partida; el rendimiento real se medirá en esta Lenovo.

También está disponible una ventana de escritorio para iniciar/pausar la cámara y ver landmarks:

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[vision,speech]"
.\.venv\Scripts\python.exe scripts\download_holistic_landmarker.py
.\.venv\Scripts\python.exe -m lsa_translator.app.desktop_demo --camera-index 1
```

Esta ventana informa explícitamente que el reconocedor LSA todavía no está disponible. Incluye un campo de escritura manual; el botón «Confirmo» lee ese texto con la voz local, sin usar red y sin asociarlo a una seña.

El idioma y la voz dependen de las voces configuradas en Windows.

## Documentación

- [Arquitectura](docs/architecture.md)
- [Datos y evaluación](docs/data-and-evaluation.md)
- [Plan de desarrollo](docs/roadmap.md)
- [Alcance MVP: conversación cotidiana](docs/mvp-scope-conversation.md)
- [Voces y experiencias públicas para orientar el MVP](docs/community-context-review.md)
- [Borrador de consulta comunitaria](docs/community-review-outreach.md)
- [Estructura del proyecto](docs/project-structure.md)
- [Revisión de la estructura compartida](docs/reference-review.md)
- [Contribución](CONTRIBUTING.md)
- [Decisión de arquitectura 0001](docs/adr/0001-local-first.md)

## Fuentes de datos a evaluar

- [LSA64](https://facundoq.github.io/datasets/lsa64/): señas aisladas para baseline académico; no representa traducción general de conversaciones.
- [LSA-T](https://midusi.github.io/lsa-t/): corpus continuo con subtítulos y keypoints; revisar permisos y condiciones antes de usar.

## Marco lingüístico

La [Ley 27.710](https://www.argentina.gob.ar/normativa/nacional/norma-383041/texto) reconoce la LSA como lengua natural y originaria, con gramática completa, compleja y distinta del castellano. El vocabulario y sus salidas requieren consulta con personas signantes y organizaciones representativas.

## Privacidad y seguridad

No subir a GitHub datos personales, grabaciones, landmarks identificables, modelos entrenados sin revisión, secretos ni archivos `.env`. El consentimiento, los permisos/licencias y un proceso de retiro deben estar acordados antes de recolectar o publicar datos.

## Licencia

Pendiente de acordar con las personas mantenedoras y la comunidad participante.
