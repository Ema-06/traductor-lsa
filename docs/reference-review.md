# Revisión de la estructura de referencia

Fecha de revisión: 2026-12-15. Fuente: documento de referencia compartido por la persona propietaria del proyecto.

## Qué incorporamos

- La aplicación se divide en captura, visión, reconocimiento, traducción, voz e interfaz.
- El primer hito ejecutable será cámara local; el segundo, visualización y extracción de landmarks. No entrenamos un modelo antes de confirmar que la captura funciona.
- Para evitar repetir predicciones: ventana temporal, suavizado/histeresis, bloqueo de duplicados y abstención ante baja confianza.
- La interfaz muestra cámara/estado, texto candidato, controles de confirmar/editar/reproducir y borrar. El historial será de sesión y en memoria en el MVP; no guardaremos conversaciones por defecto.
- El documento propone 10 conceptos cotidianos (HOLA, GRACIAS, POR FAVOR, SÍ, NO, AYUDA, AGUA, COMER, BIEN y MAL). Los agregamos como candidatos a revisar, no como formas LSA aprobadas.
- La evaluación debe separar personas signantes entre entrenamiento y prueba, medir errores y latencia, y no prometer una precisión antes de recolectar datos representativos.

## Qué ajustamos para LSA

- Los 21 landmarks de cada mano son un buen hito técnico, pero no alcanzan para traducir LSA. La arquitectura incluye manos, ubicación/movimiento en el espacio, postura y componentes no manuales relevantes, con participación signante.
- No fijamos 100 videos por clase. La cantidad se definirá después de un piloto de anotación y se medirá diversidad de signantes, sesiones, variantes, cámaras e iluminación.
- No asumimos que las señas de la lista sean estáticas o que una clase corresponda a una oración en español. Las formas y salidas se validan con personas competentes en LSA.
- Random Forest/SVM pueden servir como baseline económico para clases aisladas; los modelos temporales (TCN, GRU/LSTM u otra variante) se comparan cuando haya datos. Elegimos un solo framework de aprendizaje profundo cuando exista un experimento que lo justifique.
- Los porcentajes de confianza del ejemplo son ilustrativos. En la app solo se mostrará una confianza calibrada; en otro caso se muestra “No pude reconocer con seguridad”. La voz nunca se dispara por una predicción tentativa.
- El bloque de código de cámara en el archivo compartido llegó con saltos de línea perdidos; se considera una guía de etapas, no código ejecutable.

## Compatibilidad del entorno

El equipo de desarrollo observado ejecuta Windows y Python 3.13.5. A la fecha de revisión, PyPI publica un wheel de MediaPipe 1.4.0 para Windows x86-64 y TensorFlow 2.22.0 para CPython 3.13/Windows x86-64. Esto permite probar la instalación en un entorno virtual del proyecto; no reemplaza la comprobación de cámara, rendimiento y compatibilidad del conjunto de dependencias.

La configuración será CPU-first y se medirá en el equipo disponible antes de aumentar resolución o complejidad del modelo. MediaPipe Tasks usa CPU por defecto en Python; la aceleración es opt-in y depende de compatibilidad del hardware y del modelo.

## Fuentes primarias y técnicas

- [Ley 27.710, texto oficial](https://www.argentina.gob.ar/normativa/nacional/norma-383041/texto): reconoce LSA como lengua natural y originaria; define que tiene estructura gramatical completa, compleja y distinta del castellano. También identifica organismos constituidos íntegramente por personas sordas como organismos legítimos de consulta.
- [Investigación UNLP sobre LSA-T](https://sedici.unlp.edu.ar/handle/10915/183831): presenta el corpus continuo y la plataforma Seni.ar para validarlo y ampliarlo con expertos y comunidad.
- [MediaPipe Tasks: configuración Python](https://developers.google.com/edge/mediapipe/solutions/setup_python): describe ejecución CPU por defecto y aceleración opcional en plataformas compatibles.
- [MediaPipe en PyPI](https://pypi.org/project/mediapipe/) y [TensorFlow en PyPI](https://pypi.org/project/tensorflow/): wheels disponibles al momento de revisar Python 3.13 en Windows x86-64.

La referencia académica ayuda a ordenar el trabajo; las decisiones lingüísticas finales pertenecen a la comunidad signante y sus organizaciones representativas.
