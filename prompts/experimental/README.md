# MVC v2.2 · Beta experimental

## Español

El flujo estable sigue siendo Gatekeeper y Goldfish v2.1 con la [especificación v2.0](../../docs/SPEC-v2.0.md). Para activar la beta en una entrevista, entrega al entrevistador el [Gatekeeper](../gatekeeper-es.md), el [complemento](omisiones-es.md) y esta instrucción.

> Activa MVC v2.2 beta solo para esta entrevista. Sigue las fases de Gatekeeper. En la fase 4, envía únicamente el [prompt Goldfish](../goldfish-auditor-es.md) y el borrador a una sesión nueva sin historial. Espera el informe. Aplica la revisión de omisiones al borrador y al informe antes de la siguiente ronda. Conserva el veredicto del auditor. Prioriza las preguntas dentro del límite habitual de 3 a 5 por turno. Deja los detalles técnicos para el PRD o la especificación.
>
> Registra solo decisiones explícitas sin conflicto con fuente y fecha. Mantén las demás pendientes o en conflicto. Si cambia el borrador, repite la auditoría en frío antes del veredicto final. Aplica los criterios estables de la fase 5 y valida con `python scripts/validate_mvc.py knowledge/cmv.md --strict`.

Para volver al flujo estable, omite el complemento y la instrucción. No hace falta migrar el documento.

En el [benchmark de seis escenarios con dos modelos](../../benchmark/field/README.md), la última ronda descubrió 17 reglas con el complemento y 9 con el flujo estable. El resultado depende del criterio de evaluación. Se midió descubrimiento de requisitos en español. Sigue sin demostrarse una reducción de alucinaciones.

## English

The default remains Gatekeeper and Goldfish v2.1 with the [v2.0 specification](../../docs/SPEC-v2.0.md). To opt in for one interview, give the interviewer [Gatekeeper](../gatekeeper-en.md), the [supplement](omissions-en.md) and this instruction.

> Enable MVC v2.2 beta for this interview only. Follow the Gatekeeper phases. In phase 4, send only the [Goldfish prompt](../goldfish-auditor-en.md) and the draft to a fresh session with no history. Wait for the report. Apply the omissions review to the draft and report before the next round. Preserve the auditor’s verdict. Prioritize questions within the usual limit of 3 to 5 per turn. Defer technical details to the PRD or specification.
>
> Record only explicit, uncontested decisions with a source and date as confirmed. Keep the rest pending or in conflict. If the draft changes, repeat the cold audit before issuing the final verdict. Apply the stable phase 5 criteria and validate with `python scripts/validate_mvc.py knowledge/mvc.md --strict`.

To return to stable, omit the supplement and the instruction. No document migration is needed.

In the [six-scenario, two-model benchmark](../../benchmark/field/README.md), the final round uncovered 17 rules with the supplement and 9 with stable. Results depend on scoring criteria. The benchmark measured requirements discovery in Spanish. The English translation remains untested and a reduction in hallucinations remains unproven.
