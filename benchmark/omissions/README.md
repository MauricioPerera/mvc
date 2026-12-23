# Revisión de omisiones · piloto v4

La [variante experimental](../../prompts/experimental/omisiones-es.md) obtuvo cinco reglas adicionales con el mismo presupuesto. Los [dos evaluadores](ratings.json) coincidieron en las 30 clasificaciones. La diferencia describe esta corrida. Con tres escenarios y una generación por variante en cada uno aún no se puede estimar cuánto mejoraría un proyecto real.

| Escenario | Actual | Experimental | Críticas actuales | Críticas experimentales |
|---|---:|---:|---:|---:|
| [Becas](becas/) | 1/10 | 2/10 | 1/4 | 1/4 |
| [Devoluciones](devoluciones/) | 2/10 | 5/10 | 1/4 | 3/4 |
| [Reparto](reparto/) | 3/10 | 4/10 | 2/4 | 3/4 |
| Total | 6/30 | 11/30 | 4/12 | 7/12 |

Cada variante tuvo cinco preguntas por escenario y solo podía revelar una regla por pregunta. Por eso el máximo alcanzable era 15 de 30. El rendimiento por pregunta fue 40 % y 73,3 % respectivamente. Quedaron nueve preguntas sin coincidencia en el método actual y cuatro en el experimental. La revisión de omisiones recuperó las seis reglas del control y además la prioridad de selección en becas, la acreditación de la compra, el plazo y el destino del abono en devoluciones y los terceros habilitados para recibir paquetes. Ambas ramas omitieron qué hacer ante un pago incierto y la pérdida de conexión durante el reparto.

## Qué se comparó

Se mantuvieron constantes los borradores ficticios, el prompt Gatekeeper, el informe Goldfish y el límite de cinco preguntas de 25 palabras. En cada caso un auditor en frío leyó el borrador y produjo una sola revisión compartida. Las tres recomendaron ajustes. Cada entrevistador recibió esa revisión y el mismo borrador en una sesión nueva. Solo la rama experimental recibió además el complemento antes de seleccionar preguntas. No se aprobó ningún documento.

El [protocolo](protocol.md), los borradores y la huella de las [reglas privadas](rules.txt) quedaron registrados en 27b0d43. Los informes compartidos y el criterio de los evaluadores quedaron en c286a81. Las listas de preguntas se guardaron en 2f44a89 antes de revelar la clave. Hubo once sesiones de agentes de la misma familia de modelos, tres revisiones, seis listas y dos clasificaciones. Compartían entorno con instrucciones de lectura restringidas. La clave no estuvo en sus archivos durante la generación.

Los dos clasificadores recibieron por separado las preguntas mezcladas y solo los temas de cada catálogo en orden aleatorio, sin grupo, respuestas ni criticidad. El primer evaluador determinó la puntuación. El segundo comprobó su sensibilidad. Las [respuestas simuladas](interview.md) se asignaron automáticamente después de la clasificación. No hubo repreguntas. Los números de [resultados](results.json) siguen el orden de las reglas originales por caso. Los índices de ratings.json siguen el catálogo barajado. Cero significa ausencia de coincidencia.

## Límites

Este ensayo mide la selección de preguntas en una ronda, sin medir una entrevista completa, la retención posterior ni las alucinaciones del código. El autor de la variante también diseñó los escenarios y catálogos. Los temas escogidos podrían favorecerla. Una pregunta sin coincidencia puede ser valiosa, por ejemplo cómo gestionar conflictos de interés del comité. Los dos evaluadores pueden compartir sesgos. No se igualó el coste en tokens. No comparar directamente con v3 porque cambiaron escenarios y presupuesto. La versión estable queda intacta.

## Reproducción

Desde la raíz, con Python 3.10 o posterior, ejecutar

```sh
python benchmark/omissions/score.py
python benchmark/omissions/score.py --show ratings
python benchmark/omissions/score.py --show interview
python -m unittest discover -s tests -p test_omissions.py -v
```

El programa comprueba huellas y reconstruye la puntuación y las respuestas a partir de las anotaciones archivadas. Para generar otra corrida, trabajar sobre una copia. Para cada escenario abrir una sesión con el prompt Goldfish ES seguido de draft.md. Guardar la respuesta en goldfish.txt. En dos sesiones nuevas proporcionar gatekeeper-es.md, draft.md y goldfish.txt. Agregar solo en la segunda el complemento experimental. Terminar ambas con ask.txt. Guardar actual.txt y experimental.txt. Renovar las huellas de shared.sha256 y questions.sha256 en la copia antes de puntuar. Pasar la salida de --show ratings a dos sesiones sin contexto y guardar sus arrays en ratings.json. Mantener las reglas ocultas a los entrevistadores. Para contrastar generalización usar escenarios inéditos diseñados por terceros y varias repeticiones antes de cambiar el proceso estable.
