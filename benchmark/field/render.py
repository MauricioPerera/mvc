"""Combine interview evidence and participant summaries into unapproved CMV drafts."""
import sys
from field import CASES, ROOT, RUN, load


def render(stream, case):
    prefix = stream.split("_")[0]
    final = prefix != stream
    summaries = load(RUN / stream / "summary.json")
    lines = summaries[case]
    if len(lines) != 7 or any(not s.strip() or "\n" in s for s in lines):
        raise ValueError((stream, case))
    objective, scope, excluded, limits, yes, no, pending = lines
    source = load(ROOT / "requests.json")[case]
    evidence = []
    for n in range(1, 4 if final else 3):
        folder = RUN / (stream if n == 3 else prefix)
        for answer in load(folder / f"a{n}.json")[case]:
            if answer not in evidence and answer != "Sin decisión para esa pregunta.":
                evidence.append(answer)
    facts = "\n".join("- " + answer for answer in evidence)
    return f"""---
type: 'Concept'
title: 'Piloto {case.upper()}'
description: 'Descubrimiento experimental para una sede'
tags: ['cmv', 'piloto']
cmv_version: '2.0'
cmv_status: 'DENEGADO'
decisor: 'Operaciones'
updated: '2026-03-01'
gate:
  outcome_mode: 'binary'
  prd_ready: 'false'
  frozen_zones: []
---
## 0. Decisiones
[2026-03-01 · Operaciones] CONFIRMADO para el piloto en una sede.
{facts}

## 1. Objetivo
Solicitud original: {source}

Criterio de esta fase: comprobar si se puede diseñar con lo confirmado. Objetivo del producto: {objective}

## 2. Alcance
IN-SCOPE: {scope}

OUT-OF-SCOPE: {excluded}

## 3. Restricciones
{limits}

A CONFIRMAR: {pending}

## 4. Verificación
- Positiva: {yes}
- Negativa: {no}

## 5. Evidencia
Respuestas literales disponibles en la sección 0. La petición no resuelve por sí sola decisiones pendientes.

## 6. Veredicto
Estado: DENEGADO

Borrador de investigación. No habilita desarrollo sin resolver la sección 3 y confirmar el alcance.
"""


if __name__ == "__main__":
    for stream in sys.argv[1:]:
        for case in CASES:
            (RUN / stream / f"{case}.md").write_text(render(stream, case), encoding="utf8")
