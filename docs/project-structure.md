# Estructura del proyecto

El repositorio separa la captura, la visión, el reconocimiento, la traducción, la voz y la interfaz para poder validar cada módulo por separado. La implementación empezará como aplicación local de escritorio; las carpetas son límites de responsabilidad, no servicios de red.

```text
.
├── .github/                  plantillas de colaboración
├── .vscode/                  configuración opcional del editor
├── configs/                  vocabulario de ejemplo y parámetros
├── data/                     solo documentación; datos locales ignorados
├── docs/                     arquitectura, datos, roadmap, revisión y ADRs
├── models/                   documentación; pesos locales ignorados
├── scripts/                  tareas reproducibles
├── src/lsa_translator/
│   ├── app/                   composición e inicio
│   ├── camera/                webcam y frames en memoria
│   ├── vision/                landmarks, normalización y demo de cámara
│   ├── recognition/           inferencia, confianza y abstención
│   ├── translation/           candidato de texto español
│   ├── speech/                TTS local con confirmación
│   └── ui/                    interfaz de escritorio accesible
└── tests/                     espacio para tests sin datos identificables
```

Las decisiones de tecnología, privacidad y flujo de datos están en [architecture.md](architecture.md). La estructura se puede ajustar en cuanto el prototipo de cámara y las decisiones de producto lo requieran.
