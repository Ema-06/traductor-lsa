# Traductor LSA

Prototipo local para reconocer un alcance acotado de Lengua de Señas Argentina (LSA) desde una cámara web, mostrar un texto editable y reproducir voz solo cuando la persona lo confirma.

> Estado: estructura inicial y propuesta de 12 intenciones cotidianas, pendiente de revisión por personas signantes. Todavía no reconoce señas. No reemplaza intérpretes ni debe usarse como único canal en situaciones médicas, legales, de emergencia o consentimiento.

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

## Entorno

El entorno objetivo del proyecto es Python 3.12 o superior, comenzando por escritorio Windows. El archivo `pyproject.toml` define el paquete pero aún no instala librerías de cámara o IA; las dependencias se incorporarán cuando implementemos el primer flujo vertical y se verifique compatibilidad en el equipo.

Abrir esta carpeta en VS Code, crear el entorno virtual y activar el intérprete `.venv`. Todavía no hay una aplicación ejecutable.

## Documentación

- [Arquitectura](docs/architecture.md)
- [Datos y evaluación](docs/data-and-evaluation.md)
- [Plan de desarrollo](docs/roadmap.md)
- [Alcance MVP: conversación cotidiana](docs/mvp-scope-conversation.md)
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





