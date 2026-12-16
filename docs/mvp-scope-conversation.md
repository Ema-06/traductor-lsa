# Alcance MVP: conversación cotidiana

## Objetivo

Explorar un traductor asistivo local para intercambios breves entre una persona signante de LSA y una persona oyente. De las 12 intenciones propuestas en `configs/mvp-intents.proposal.yaml`, se priorizan tres para el primer alcance funcional. Esta selección organiza el trabajo, pero sigue pendiente de revisión por personas signantes. El archivo todavía no contiene glosas, descripciones de señas ni pares LSA-español validados.

## Primeras tres intenciones priorizadas

| Prioridad | ID | Texto provisional en español |
|---:|---|---|
| 1 | `greeting.hello` | Hola. |
| 2 | `clarification.i_did_not_understand` | No entendí. |
| 3 | `clarification.repeat_please` | ¿Podés repetir, por favor? |

La prioridad fue elegida para organizar el MVP. Las frases son ejemplos en español rioplatense: no definen cómo se expresa cada intención en LSA. Glosas, formas, variantes regionales y salidas finales requieren revisión comunitaria antes de diseñar etiquetas o reunir datos.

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

Conviene separar dos hitos: (a) una demo técnica de reconocimiento de una seña aislada que entrega una palabra y (b) el objetivo de traducir expresiones/frases cotidianas. El hito (a) puede validar cámara, landmarks y clasificación; no debe presentarse como traducción conversacional. No se recolectará un corpus ni se fijará el número de muestras por clase hasta validar las tres prioridades y sus formas con la comunidad LSA.
## Fuera de alcance de esta iteración

- Traducción libre de cualquier conversación.
- Emergencias, uso médico, legal, consentimiento o decisiones de alto impacto.
- Deletreo automático de nombres propios o información no presente en el vocabulario validado.
- Texto a señas o avatar generativo.
- Leer automáticamente cada predicción sin revisar o confirmar.

## Criterio para pasar de propuesta a corpus

1. Revisar las tres intenciones priorizadas y las candidatas restantes con personas signantes de distintas experiencias/regiones.
2. Confirmar, editar o reemplazar intenciones según necesidad real; registrar variantes aceptadas.
3. Definir instrucciones de grabación naturales, consentimiento accesible, remuneración, retención y retiro.
4. Elegir cantidad de participantes y ejemplos tras una prueba piloto; separar train/validation/test por persona.
5. Congelar una versión de vocabulario revisada antes de etiquetar muestras.

## Decisiones pendientes

- ¿Quiénes pueden ayudar a revisar las formas LSA y las variantes?
- ¿En qué situación cotidiana conviene evaluar primero este grupo: una conversación general cara a cara o un contexto concreto?


