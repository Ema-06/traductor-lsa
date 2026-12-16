# Reconocimiento y abstención

`decoder.py` define `Hypothesis`, `ScorePolicy` y `AbstainingDecoder` para conectar un reconocedor temporal futuro con la interfaz. Valida los scores, la ventana y la versión de modelo; devuelve un intent solo si pasa umbrales definidos mediante validación. Si no se proporciona política, se abstiene con `modelo_no_disponible`.

Los límites no tienen valores por defecto: fijarlos ahora sería inventar confianza sin datos. La política debe documentar un conjunto de validación separado por persona signante. Un `score` limitado a 0–1 no es automáticamente una probabilidad calibrada.

Este módulo no contiene modelo, pesos ni predicciones LSA. El catálogo de intenciones actual sigue pendiente de revisión, por eso todavía no hay una política válida ni un flujo que produzca texto reconocible.
