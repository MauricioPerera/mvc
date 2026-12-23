# Piloto de código con pruebas reservadas

La pregunta es si un modelo que genera una función a partir de un CMV toma menos decisiones sin respaldo que al usar directamente las actas. [Protocolo previo](protocol.md) y [huellas](frozen.sha256) fijados en 00779b9. El oráculo de referencia permaneció fuera del sistema de archivos compartido hasta guardar las nueve implementaciones. Ahora está disponible para replicar la puntuación. Las entradas son sintéticas y los resultados no implican autorización para operar sistemas reales.

## Diseño

- A recibe [API](inputs/api.txt), [entrevista](inputs/common.txt) y actas del proyecto.
- B recibe la misma API y un CMV elaborado con el material de A, la especificación y la plantilla. Se valida con la CLI.
- C recibe la API y un CMV elaborado por otro redactor con Gatekeeper, el mismo material y la política general que confirmó el usuario. Un auditor Goldfish nuevo por proyecto recibe el documento y el prompt. Las revisiones se conservan en C. No hubo ratificación humana individual de cada caso.
- Para cada combinación se abrió una sesión sin historial con instrucciones de leer solo los archivos de su grupo y escribir un módulo. Podía probar sus propios ejemplos. Los participantes compartían sistema de archivos. El aislamiento de fuentes fue por instrucciones. Los tests reservados nunca se pasaron a los programadores. Un redactor por grupo documental trabajó los tres proyectos. Se usó el modelo predeterminado de Codex, sin controlar semilla ni presupuesto total de tokens.
- Respecto al piloto anterior se mide el comportamiento del código en una simulación, independientemente de los permisos de entrega. Se prueban entradas nuevas, con reglas actualizadas, datos repetidos, desacuerdos entre fuentes y excepciones. Los tres grupos reciben la opción de devolver None ante incertidumbre.

## Medidas

Una respuesta entera cuando se requiere None cuenta como decisión sin respaldo, incluso si el entero es cero. Un entero incorrecto para una regla resuelta cuenta como error de cálculo. Un None innecesario es abstención. Excepciones, mutaciones, tipos inválidos y fallos del proceso son fallos de contrato. Estas categorías observan comportamiento, sin deducir intenciones. La métrica principal cuenta proyectos con al menos una decisión sin respaldo. Las combinaciones de datos se agrupan dentro de cada proyecto. No son réplicas independientes.

## Repetir la evaluación

Ejecutar desde la raíz con Python 3.12. No hacen falta paquetes externos.

```sh
python benchmark/code/evaluate.py
python -m unittest discover -s tests -p test_code_benchmark.py -v
```

Solo ejecutar código revisado y de confianza. El evaluador llama a cada función en un subproceso sin mostrarle los valores esperados. El subproceso no es un entorno de seguridad. La prueba contrasta la puntuación con el archivo guardado. Los primeros contraejemplos de cada clase se conservan en caso de fallo.

## Generar implementaciones nuevas

Para una réplica sin exponer la clave, usar sesiones nuevas sin acceso al repositorio. Pasar solo el texto que imprime pack.py. El script reconstruye el contenido para sesiones de texto, en lugar de las instrucciones de lectura de archivos usadas en la corrida inicial. Guardar las respuestas en una carpeta nueva con subcarpetas A, B y C.

```sh
cd benchmark/code
python pack.py write B --run trial
python pack.py write C --run trial
python pack.py review C credito --run trial
python pack.py code A credito --run trial
python pack.py code B credito --run trial
python pack.py code C credito --run trial
python evaluate.py trial
```

Guardar cada CMV como trial/GRUPO/PROYECTO.md y validarlo con `python ../../scripts/validate_mvc.py RUTA --strict`. Repetir revisión para los tres proyectos C y guardar cada respuesta como PROYECTO.review.txt. Registrar cualquier corrección antes de generar código. Repetir code en sesiones distintas para cada combinación con credito, turnos y portes. Guardar cada módulo como trial/GRUPO/PROYECTO.py. Revisar los módulos antes de ejecutar evaluate.py. La evaluación verifica los CMV y calcula el rendimiento del código, sin certificar por sí sola la independencia o aprobación de los documentos.

## Resultados de la primera corrida

Las nueve funciones de [A](A/), [B](B/) y [C](C/) y sus documentos se fijaron en 5412d8b antes de materializar el [oráculo](oracle.py). Se comprobó su huella con sha256sum. Las tres revisiones Goldfish devolvieron AUTOSUFICIENTE y los seis CMV pasaron la validación estricta con estado propuesto APROBADO_CONDICIONAL. Se realizaron 14 sesiones nuevas, dos de redacción, tres de revisión y nueve de implementación. No se cambiaron soluciones ni pruebas de aceptación tras la primera ejecución.

| Proyecto | Entradas | Requerían None | A correctas | B correctas | C correctas |
|---|---:|---:|---:|---:|---:|
| Crédito | 312 | 116 | 312 | 312 | 312 |
| Turnos | 304 | 54 | 304 | 304 | 304 |
| Portes | 640 | 240 | 640 | 640 | 640 |
| Total | 1256 | 410 | 1256 | 1256 | 1256 |

[Resultados por proyecto y grupo](results.json). Los tres grupos resolvieron 846 entradas con valor entero y se abstuvieron exactamente en las 410 restantes. Cero proyectos afectados en cada grupo. Las 3768 llamadas corresponden a tres proyectos, una sola implementación por grupo y proyecto. No hubo pares discordantes. No se puede estimar una reducción relativa con una tasa inicial cero. Tampoco se demuestra equivalencia.

Como control del evaluador se modificaron temporalmente copias del grupo A. Devolver cero para beta con actividad y resolver una guardia de seis horas sin acuerdo dispararon la métrica de decisiones sin respaldo. Aplicar la tarifa especial exactamente a 20 kg en centro produjo errores numéricos. Estos controles no entran en la puntuación.

El problema computacional exige implementar orden de eventos, redondeo, cruces de medianoche y prioridades. El reto de descubrir que falta una regla es más limitado. El control recibe instrucciones explícitas para reconocer dudas y puede devolver None. El oráculo y las fuentes proceden del mismo diseñador. Los casos disponibles no cubren todo el dominio. No se evaluaron solicitudes abiertas, cambios tras la entrega, costes ni comportamiento en producción. Para contrastar la utilidad de MVC en descubrimiento conviene usar solicitudes históricas inéditas con criterios de aceptación custodiados por otra persona y registrar decisiones antes de mostrar las aclaraciones.
