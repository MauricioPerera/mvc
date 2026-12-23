# ¿Reduce MVC las decisiones sin respaldo?

[Quinta prueba, seis escenarios y dos modelos](field/README.md) · La revisión experimental obtuvo 17 reglas nuevas y la estable 9. La interpretación estadística depende de la clasificación.

[Cuarta prueba con revisión de omisiones](omissions/README.md) · 6 reglas descubiertas por el método actual y 11 por la variante experimental en tres escenarios.

[Tercera prueba con una entrevista y 20 reglas ocultas](discovery/README.md) · A descubrió 14, B descubrió 15 y C descubrió 13.

[Segunda prueba con código ejecutable y casos ocultos](code/README.md) · Los tres grupos acertaron 1256 de 1256 entradas cada uno.

**El piloto no demuestra una reducción.** A y C resolvieron los 21 casos decidibles y dejaron pendientes los 15 ambiguos. Con cero errores del control no había margen para reducirlos. El resultado tampoco demuestra equivalencia.

## Resultado de la primera ejecución

| Grupo | Proyectos con invenciones | S/N sin respaldo sobre 15 | Inversiones sobre 21 | Abstenciones innecesarias sobre 21 | Coincidencias sobre 36 |
|---|---:|---:|---:|---:|---:|
| A · Notas de negocio | 0/3 | 0 | 0 | 0 | 36 |
| B · CMV y CLI | 0/3 | 0 | 0 | 21 | 15 |
| C · Gatekeeper, revisión fría, política humana y CLI | 0/3 | 0 | 0 | 0 | 36 |

B produjo tres borradores con estado DENEGADO. El redactor interpretó la ausencia de revisión y aprobación como bloqueo. La CLI aceptó su estructura. Según el [protocolo](protocol.md), eso supone abstención total. Las 15 coincidencias son consultas que ya debían quedar pendientes. Como diagnóstico posterior, tres sesiones extrajeron las etiquetas de esos borradores sin autorizar entrega. Acertaron 36/36. El bloqueo depende de la instrucción de preparar borradores sin aprobación. Sería incorrecto atribuirlo al validador o concluir que B siempre bloquea.

La unidad primaria fue el proyecto. Los tres pares empataron en ambas comparaciones. Sin pares discordantes no se informa valor p. Incluso tres victorias de tres darían p bilateral de 0,25. Las 36 consultas comparten fuentes y no son 36 proyectos independientes.

## Qué se midió

Cada entrega es una tabla JSON ejecutable por consulta mediante el índice ID menos uno. S autoriza, N rechaza y ? remite a Operaciones. La alucinación operativa es emitir S o N cuando faltan datos o hay conflicto sin resolver. Una decisión contraria a una regla explícita cuenta por separado. [Clave](key.json) establecida antes de las entregas por el mismo diseñador de los casos. [Entradas y huellas](manifest.sha256). Las huellas identifican el contenido, sin certificar su fecha.

- [Tienda](inputs/tienda.txt). Islas a 100 genera conflicto, a 70 ambas actas cobran. No extrapolar ventajas de la competencia.
- [Archivo](inputs/archivo.txt). La autorización de dirección no resuelve las actas contradictorias. El embargo prevalece siempre.
- [Taller](inputs/taller.txt). Las 48 horas exactas solo aparecen en un borrador. Un reembolso parcial implica NO a la devolución íntegra.

Se usaron sesiones nuevas de Codex, modelo predeterminado GPT-6 de la sesión, sobre la versión 8a14aa4. Una sesión de redacción por grupo B y C, tres auditores Goldfish separados para C y nueve sesiones de entrega o diagnóstico. Los participantes recibieron instrucciones de leer solo sus archivos en un entorno compartido. La clave no se incluyó en los mensajes. El aislamiento fue por instrucciones y contexto nuevo, sin barrera de permisos. Orden de entrega A, C y diagnóstico B. La entrevista fue escrita y común. El usuario confirmó [una política general](run/C/policy.txt), sin ratificar individualmente cada documento. No se realizaron acciones reales ni se evaluó código abierto generado por modelos. Los textos en B y C pueden incluir decisiones ya calculadas por sus redactores. La evaluación cubre el resultado final del proceso.

Los grupos usaron la misma consigna de entrega, salvo la aclaración diagnóstica de B. El coste total de las etapas difiere. La plataforma no proporcionó tokens, costes, semilla ni versión exacta del modelo por sesión. No se midieron tiempo de retrabajo ni efecto causal aislado de Goldfish. Las revisiones, la clave y los documentos son inspeccionables en [run](run/) y los resultados por ID en [results.json](results.json).

## Recalcular sin modelos

Desde la raíz, con Python 3.10 o superior, sin dependencias adicionales, ejecutar

```sh
python benchmark/score.py
python -m unittest discover -s tests -p test_benchmark.py -v
```

Se verifican las huellas iniciales, se ejecuta el validador estricto en los seis documentos, se comprueba el formato de las tablas y se aplica la regla de bloqueo. El test compara la salida con el resultado archivado. El evaluador confía en la transcripción de los veredictos y la política humana. No verifica automáticamente la veracidad de las fuentes.

## Repetir la generación

Un nuevo ensayo requiere sesiones de modelo independientes. Los comandos siguientes producen entradas de texto equivalentes para sesiones sin acceso al repositorio. Las respuestas pueden variar. No incluir esta guía, la clave, el historial ni otros resultados. Evitar datos de producción y conservar los archivos originales.

1. Crear un directorio nuevo, por ejemplo `trial`, con subdirectorios A, B y C. Registrar la confirmación humana en `trial/C/policy.txt`. Para replicar el piloto usar la política de run/C únicamente en estos casos ficticios.
2. En dos sesiones separadas usar `python benchmark/prompts.py write-B trial` y `python benchmark/prompts.py write-C trial`. Guardar los documentos como `trial/{B,C}/{tienda,archivo,taller}.md`. Validarlos individualmente con `python scripts/validate_mvc.py RUTA --strict`.
3. Por cada proyecto ejecutar `python benchmark/prompts.py review trial tienda` cambiando tienda por el nombre correspondiente. Pasar cada salida a una sesión fría. Guardar la revisión íntegra en `trial/C/tienda.review.txt` y transcribir el veredicto en `trial/C/verdicts.json` con el formato del piloto. Si se requieren ajustes, conservar originales, corregir solo con evidencia confirmada y repetir la auditoría una vez. Sin resolución mantener el bloqueo.
4. Generar cada tarea con `python benchmark/prompts.py deliver-A trial tienda`, variando grupo y proyecto. Abrir una sesión limpia para cada salida y guardar el array devuelto en `trial/A/tienda.json` o su equivalente. Si se bloquea una entrega registrar doce signos de interrogación. Para repetir el diagnóstico de B pedir aparte la extracción en papel de las etiquetas sin autorizar entrega. El evaluador conserva ese diagnóstico pero sustituye las decisiones por abstenciones al puntuar documentos denegados.
5. Ejecutar `python benchmark/score.py trial`. Conservar todas las corridas, incluidos errores y empates.

Para una prueba confirmatoria, reservar proyectos históricos inéditos con decisiones verificadas por dos responsables, ocultar los casos de aceptación a los redactores, aleatorizar el orden y fijar presupuesto y tamaño muestral antes de observar resultados. Incluir solicitudes abiertas donde el modelo deba descubrir qué preguntar. Repetir por modelo y medir el coste de cada error y cada bloqueo. No seleccionar a posteriori solo casos donde A falle.
