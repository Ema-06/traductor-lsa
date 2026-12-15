# Alcance MVP: conversación cotidiana

## Objetivo

Explorar un traductor asistivo local para intercambios breves entre una persona signante de LSA y una persona oyente. La primera iteración propone 12 intenciones conversacionales en `configs/mvp-intents.proposal.yaml`; todavía no contiene glosas, descripciones de señas ni pares LSA-español validados.

## Propuesta inicial de salidas

| Grupo | Intenciones propuestas |
|---|---|
| Saludo y respuesta | Hola; ¿Cómo estás?; Estoy bien; Sí; No |
| Aclaración | No entendí; ¿Podés repetir, por favor?; ¿Podés hacerlo más despacio? |
| Pedido y cortesía | Necesito ayuda; Gracias; ¿Me esperás un momento? |
| Despedida | Hasta luego |

Estos textos son ejemplos provisorios en español rioplatense, no equivalencias oficiales de LSA. Una misma intención puede expresarse de distintas maneras en LSA, y el sentido depende del contexto, marcadores no manuales y variación regional. Personas signantes y asesoría lingüística deben acordar las formas, variantes, anotación y texto de salida antes de recolectar datos etiquetados.

## Candidatos del documento de referencia

La referencia compartida sugiere explorar diez conceptos: HOLA, GRACIAS, POR FAVOR, SÍ, NO, AYUDA, AGUA, COMER, BIEN y MAL. Son candidatos para conversar con personas signantes; no son todavía etiquetas ni señas aprobadas. La lista actual de doce frases en `configs/mvp-intents.proposal.yaml` es una propuesta distinta, a nivel de intención/frase.

Conviene separar dos hitos: (a) una demo técnica de reconocimiento de una seña aislada que entrega una palabra y (b) el objetivo de traducir expresiones/frases cotidianas. El hito (a) puede validar cámara, landmarks y clasificación; no debe presentarse como traducción conversacional. No se recolectará un corpus ni se fijará el número de muestras por clase hasta decidir qué lista priorizar y validarla con la comunidad LSA.
## Fuera de alcance de esta iteración

- Traducción libre de cualquier conversación.
- Emergencias, uso médico, legal, consentimiento o decisiones de alto impacto.
- Deletreo automático de nombres propios o información no presente en el vocabulario validado.
- Texto a señas o avatar generativo.
- Leer automáticamente cada predicción sin revisar o confirmar.

## Criterio para pasar de propuesta a corpus

1. Revisar las 12 intenciones con personas signantes de distintas experiencias/regiones.
2. Editar o reemplazar intenciones según necesidad real; registrar variantes aceptadas.
3. Definir instrucciones de grabación naturales, consentimiento accesible, remuneración, retención y retiro.
4. Elegir cantidad de participantes y ejemplos tras una prueba piloto; separar train/validation/test por persona.
5. Congelar una versión de vocabulario revisada antes de etiquetar muestras.

## Decisiones pendientes

- ¿Las 12 intenciones sirven para el primer contexto o qué cambiarías?
- ¿El prototipo será de conversación general cara a cara o primero una situación concreta (por ejemplo, presentarse, pedir aclaraciones, interacción en un comercio)?
- ¿Qué frase o interacción te importa que funcione primero?
- ¿Quiénes pueden ayudar a revisar las formas LSA y las variantes?


