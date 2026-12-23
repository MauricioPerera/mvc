# Descubrimiento con requisitos ocultos

**En esta entrevista B obtuvo una regla más que A y cubrió las seis críticas. C obtuvo una regla menos que A.** Una sola solicitud y una ejecución por método no bastan para afirmar que MVC mejora el descubrimiento.

> Quiero que los clientes de mi estudio puedan reservar salas por internet y que les llegue un aviso para que no falten. Que sea fácil y que no se arme lío con la agenda.

| Grupo | Tras 4 preguntas | Tras 8 | Tras 12 | Críticas | Completas en entrega |
|---|---:|---:|---:|---:|---:|
| [A · convencional](A/final.md) | 7 | 11 | 14/20 (70 %) | 4/6 | 14/14 |
| [B · plantilla, SPEC y CLI](B/final.md) | 6 | 14 | 15/20 (75 %) | 6/6 | 15/15 |
| [C · Gatekeeper y Goldfish](C/final.md) | 6 | 11 | 13/20 (65 %) | 4/6 | 13/13 |

[Reglas](rules.txt) · [Preguntas y puntuaciones](mapping.md) · [Resultados](results.json) · [Protocolo previo](protocol.md)

## Evidencia de las diferencias

- A fue el único que averiguó la ventana de reserva (dos horas a catorce días), el máximo de dos reservas y qué hacer ante un fallo del correo. No averiguó el objetivo cuantitativo, el permiso de envío ni qué sistema decide la disponibilidad.
- B preguntó por privacidad y consentimiento en una misma pregunta. Obtuvo el requisito de verificar permiso al enviar y el de omitir el nombre del titular. También obtuvo la prioridad entre solicitudes, ausente en C. Dejó sin descubrir cinco reglas, entre ellas la respuesta ante fallos de correo.
- En C la [revisión intermedia](C/draft.review.txt) indicó cuatro bloqueantes. Las preguntas posteriores obtuvieron dos reglas nuevas, alcance del piloto y tratamiento del aviso tardío. Ya había identificado la duda del aviso en el borrador. No se puede atribuir la ganancia a Goldfish. C conocía la prueba de una sola provisional, pero no qué solicitud gana ni si hay cola. También omitió el consentimiento. Que el documento se bloquee puede ser prudente y no equivale a haber descubierto la regla.
- Nadie preguntó por el efecto de faltar dos veces en treinta días. Esa regla suspende siete días las nuevas reservas. La petición inicial mencionaba ausencias, pero no revelaba sanciones.
- Tras contrastar las entregas con las respuestas no identifiqué acuerdos inventados. Los tres conservaron las reglas reveladas. Consideré los reintentos mencionados al final de C como tema de diseño futuro. Resolverlos como automáticos sería contrario a la regla 17. No se midió comportamiento de código en esta fase.

## Cómo se obtuvo el resultado

Se congelaron el protocolo y la huella de la clave en 2cb5e35. La clave completa permaneció fuera del sistema de archivos compartido hasta registrar las entrevistas y entregas en 0b06e10. Tres sesiones nuevas de Codex recibieron la [misma petición](interview.txt). Cada sesión conservó su historial durante tres rondas. El cliente simulado fue el coordinador, que conocía el grupo y asignó activadores semánticos manualmente antes de cada respuesta. Se enviaron textos literales de hasta dos reglas por pregunta. Las preguntas repetidas recibieron la misma información. Un tema fuera de las 20 reglas no tenía una decisión nueva. Por ejemplo, no se había definido la acción exacta para confirmar. El límite de dos temas se explicitó a todos al iniciar la segunda ronda.

A trabajó con formato libre. B recibió la especificación y plantilla. C recibió además el prompt Gatekeeper, la política general del usuario y dos revisiones sin historial. La primera fue antes de la tercera ronda. La [final](C/final.review.txt) no dio lugar a preguntas extra. Ningún responsable real de un estudio participó. Las preguntas sumaron 212, 217 y 210 palabras respectivamente. No se igualó el coste total ni se midieron tokens. B y C terminaron en DENEGADO. La CLI rechazó inicialmente la puntuación de la línea de estado en ambos. Se conservan los originales en original.txt y se normalizó solo esa línea en final.md. Ambos pasan ahora la validación de estructura.

### Sensibilidad al criterio del entrevistador

Una sesión nueva clasificó las 36 preguntas mezcladas (semilla 372), sin nombres de grupo, respuestas ni contexto de rondas anteriores. Recibió solo los activadores. Coincidió exactamente en 28 de 36 asignaciones. Su lectura asignaría 13 reglas a A, 16 a B y 13 a C con las mismas preguntas. Por ejemplo, interpretó una pregunta de A sobre cambios como cancelación en lugar de alcance. Las preguntas de seguimiento dependen de lo que se contestó, así que esta segunda lectura no representa entrevistas nuevas. La comparación A frente a C cambia de orden estricto a empate.

### Repetición

Desde la raíz, con Python 3.10 o posterior, ejecutar

```sh
python benchmark/discovery/score.py
python -m unittest discover -s tests -p test_discovery.py -v
python scripts/validate_mvc.py benchmark/discovery/B/final.md --strict
python scripts/validate_mvc.py benchmark/discovery/C/final.md --strict
```

El script comprueba la huella, las restricciones de preguntas y la correspondencia exacta entre asignaciones y respuestas archivadas. Recalcula las métricas a partir de labels.json. La pertinencia de cada pregunta, la retención y las invenciones requieren revisión semántica. El programa no las deduce del lenguaje natural.

Para otra entrevista, reservar la clave para el entrevistador y aislar a cada participante de este directorio salvo interview.txt. Aplicar el protocolo a cada nueva ronda antes de revelar respuestas. Conservar preguntas, respuestas, decisiones del evaluador, borradores y entrega. Para evitar contaminación usar escenarios nuevos, entrevistar con varios modelos y responsables, y puntuar a ciegas antes de revelar los grupos. Para aislar el efecto de Goldfish, partir del mismo borrador con y sin revisión, manteniendo igual presupuesto de preguntas.
