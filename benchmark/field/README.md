# MVC v2.2 experimental frente al flujo estable

**La revisión de omisiones consiguió ocho descubrimientos adicionales en doce comparaciones emparejadas.** La ventaja fue mayor con GPT-6.1 Sol. El resultado es prometedor y sensible al criterio con el que se interpretan las preguntas.

[Entrevistas completas y entregas](interviews.md) · [Protocolo previo](protocol.md) · [Datos principales](results.json) · [Análisis de sensibilidad](sensitivity.json) · [Cómo reproducir](reproduce.md)

## Resultado observado

Las columnas de la ronda final cuentan reglas que aún no se conocían. Las columnas de cierre incluyen todo lo descubierto durante las tres rondas.

| Modelo | Inicial común | Final estable, nuevas | Final 2.2, nuevas | Cierre estable | Cierre 2.2 | Críticas al cierre, estable → 2.2 |
|---|---:|---:|---:|---:|---:|---:|
| GPT-6.2 Astra | 36 | 8 | 10 | 44/96 | 46/96 | 18 → 19 de 24 |
| GPT-6.1 Sol | 24 | 1 | 7 | 25/96 | 31/96 | 13 → 16 de 24 |
| Ambas ejecuciones | 60 | 9 | 17 | 69/192 | 77/192 | 31 → 35 de 48 |

Son 96 reglas distintas de negocio, evaluadas con dos modelos. La cobertura final pasó de 35,9 % a 40,1 % (+4,2 puntos). Con 12 preguntas y una regla como máximo por pregunta el techo era 75 % de las 16 por escenario. Las decisiones críticas cubiertas pasaron del 64,6 % al 72,9 %. Las 48 preguntas finales por rama produjeron 34 sin coincidencia y cinco repetidas en estable, frente a 28 y tres en la experimental. Una pregunta útil puede quedar fuera del catálogo.

La candidata ganó en siete combinaciones y empató en cinco. En el taller, por ejemplo, Sol averiguó con 2.2 que explorar archivos exige autorización por orden y que la retirada requiere acreditar al titular o a un autorizado previo. En el riego con Sol, ambos cerraron con solo dos de las 16 reglas. Ninguna versión garantiza completar la entrevista.

## Qué cambió entre ramas

Tres autores sin el historial del proyecto diseñaron dos casos cada uno antes de conocer las variantes. GPT-6.2 Astra creó [lavado industrial](cases/i.json) y [museo](cases/c.json). GPT-6.1 Sol creó [riego](cases/a.json) y [avisos municipales](cases/m.json). GPT-6.3 Astra creó [excursiones](cases/t.json) y [reparación de portátiles](cases/r.json). El intento previo con GPT-5.5 no estaba disponible en esta cuenta y no produjo casos. Se fijaron las claves, las 24 reglas críticas y los prompts en ec2cd72.

Cada autor hizo de cliente simulado con su catálogo y recibió preguntas mezcladas por caso sin nombre del modelo o variante. El programa transmitió solo la respuesta asignada. En cada modelo una sesión llevó las dos primeras rondas de seis entrevistas. Tras ocho preguntas por caso se generaron doce borradores con sus acuerdos literales. Cada uno tuvo un auditor Goldfish GPT-6.2 Astra sin historial. Los doce pidieron ajustes. Se abrieron cuatro sesiones nuevas, dos por modelo, con el mismo material previo dentro de cada par. Una recibió además el [complemento experimental](../../prompts/experimental/omisiones-es.md). Cada rama hizo cuatro preguntas por caso, recibió las respuestas y escribió las síntesis de cierre.

Se hicieron 192 preguntas reales, 96 compartidas y 96 de las dos ramas finales. Las 24 trayectorias completas reutilizan los 12 inicios. Las entrevistas se agruparon por modelo y rama, sin separar cada escenario en su propia sesión. Hubo instrucciones de lectura restringida en un espacio compartido, sin aislamiento de permisos. Los modelos entrevistadores usaron esfuerzo medio. No se controló la semilla del modelo ni el coste. Los autores y entrevistadores son sesiones diferentes de una misma familia de modelos.

Los Markdown incorporan por programa los acuerdos literales y el estado provisional DENEGADO. El estado es una decisión del protocolo de investigación. La CLI mide conformidad estructural. No se midieron aprobación humana por caso, retención espontánea, alucinaciones en código, tiempo de desarrollo ni impacto en producción.

## Incertidumbre

El análisis principal promedia las diferencias de ambos modelos por escenario. Cinco escenarios ganaron 0,5 reglas y el taller 1,5. Media +0,67 por entrevista. La prueba bilateral de inversión de signos sobre seis pares dio p = 0,03125. Con seis pares sin empates, esta es la menor p bilateral posible. Su interpretación exige simetría bajo la hipótesis nula e independencia entre escenarios, limitada aquí por autores y sesiones compartidos.

Tres nuevas sesiones de GPT-6.2 Astra reclasificaron las preguntas sin modelo, brazo, ronda, respuestas ni prioridad de los temas. Hubo 142 coincidencias de 192 (74,0 %). Con esas etiquetas la ventaja sigue en ocho reglas (19 frente a 11 nuevas), pero dos escenarios empatan y p = 0,125. La reclasificación conserva el historial realmente observado. No reconstruye entrevistas alternativas. Los archivos etiquetados se conservan en [check](check/).

**Decisión recomendada.** Mantener el complemento optativo. Para decidir si incorporarlo al flujo estable, repetir en proyectos históricos de responsables distintos, con varias generaciones por modelo y adjudicación independiente de desacuerdos antes de revelar los grupos.
