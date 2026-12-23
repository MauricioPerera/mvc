# Replicar el experimento

La puntuación archivada se reproduce con Python 3.10+ sin llamadas a modelos. Desde benchmark/field ejecutar

```sh
python field.py
python report.py
python ../../scripts/validate_mvc.py runs --strict
```

field.py comprueba las huellas del protocolo, casos y prompts. Rehace el barajado con una semilla por ronda, reconstruye las respuestas y comprueba que sean las que se entregaron. La correspondencia semántica entre pregunta y regla procede de los autores. El programa no sustituye ese juicio. report.py reescribe interviews.md. Los resultados agregados son deterministas para los archivos archivados.

## Generar otra corrida

Usar una copia separada. Guardar los insumos y scripts. Crear carpetas vacías en runs para client, astra, sol, astra_stable, astra_candidate, sol_stable y sol_candidate. Mantener los casos y el historial de otros grupos fuera del alcance de entrevistadores y revisores. Las sesiones pueden recibir el contenido como texto. No enviarles esta guía.

1. Dar a cada entrevistador el prompt Gatekeeper ES, requests.json e instructions.txt. Guardar una lista de cuatro preguntas por caso en runs/MODELO/q1.json. Cada modelo trabaja los seis casos en una sesión.
2. Ejecutar `python field.py prepare 1`. Entregar a cada cliente sus dos casos y su lote runs/client/PAR1.json junto a client.txt. Los pares son ic, am y tr. Guardar el JSON de cada autor en PAR1.labels.json. Ejecutar `python field.py answers 1` y devolver a cada modelo solo su a1.json. Repetir para la ronda 2 adaptando el número.
3. Pasar summary.txt a los entrevistadores. Guardar summary.json y ejecutar `python render.py astra sol`. Para cada documento usar una sesión nueva con el prompt Goldfish ES y solo ese Markdown. Conservar junto a cada borrador el informe ID.review.txt.
4. Abrir dos sesiones nuevas por modelo con Gatekeeper ES, requests.json, instructions.txt, sus preguntas y respuestas previas, borradores e informes. Solo candidate recibe también el prompt de omisiones. Solicitar la ronda final q3.json y guardar en la carpeta de cada rama. Aplicar el paso 2 con ronda 3. Solicitar la síntesis final usando summary.txt tras entregar a cada rama sus a3.json. Ejecutar `python render.py astra_stable astra_candidate sol_stable sol_candidate` y los comandos de puntuación.
5. Mantener el estado provisional DENEGADO para investigación. El generador lo asigna a todos los artefactos por diseño. No emplearlo como indicador de calidad. Repetir con nuevos casos y nuevas sesiones para contrastar la variabilidad. Si se cambia el protocolo, los casos o los prompts, generar otro manifiesto antes de empezar y distinguir la corrida anterior.

## Análisis de sensibilidad

Como comprobación complementaria, ejecutar `python -c "from sensitivity import packets; packets(write=True)"` después de congelar todas las preguntas. Cada par de escenarios se reclasifica en una nueva sesión con check.txt y solo el paquete check/PAR.json, sin las respuestas, el orden de las rondas ni el modelo. Se mezclan también los temas para que las reglas críticas no sean identificables por posición. Guardar check/PAR.labels.json y ejecutar `python sensitivity.py`. El acuerdo incluye los ceros. Este recuento conserva las preguntas que realmente se hicieron. No simula cómo se habría adaptado el entrevistador ante otras respuestas.
