# Reconocimiento y abstención

`model.py` carga bundles locales creados por el trainer y devuelve `Hypothesis` con probabilidades calibradas. `decoder.py` define `ScorePolicy` y `AbstainingDecoder`: valida los scores, la ventana y la versión de modelo; devuelve un intent solo si pasa umbrales definidos mediante validación. Si no se proporciona política, se abstiene con `modelo_no_disponible`.

Los límites no tienen valores por defecto: fijarlos ahora sería inventar confianza sin datos. La política debe documentar un conjunto de validación separado por persona signante. Un `score` limitado a 0–1 no es automáticamente una probabilidad calibrada.

El extractor y trainer producen un baseline experimental cuando existen videos autorizados con etiquetas LSA revisadas. El catálogo de intenciones actual sigue pendiente; el trainer no crea texto ni una política de abstención para producción, y la demo no carga automáticamente el artefacto.
