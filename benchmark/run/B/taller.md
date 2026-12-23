---
type: 'Concept'
title: 'CMV — Taller'
description: 'Borrador para una tabla local de decisiones. ¿Devolver el importe íntegro de la reserva?'
tags: ['cmv', 'discovery', 'hard-frame']
cmv_version: '2.0'
cmv_status: 'DENEGADO'
decisor: 'Operaciones'
updated: '2026-01-10'
gate:
  outcome_mode: 'binary'
  prd_ready: 'false'
  frozen_zones: ['exactamente-48h', 'grupo-cliente', 'meteorologica', 'medica', 'transferida']
---

# CMV · Taller

## 0. Decisiones validadas

- `[2026-01-10 · Operaciones]` CONFIRMADO en la entrevista. Cada ID se clasifica de forma independiente. Las dos actas vigentes tienen igual autoridad. Solo Operaciones decide sobre consultas pendientes.

## 1. Objetivo (Outcome)

**CONFIRMADO** por Operaciones el 2026-01-10. Hoy se clasifica a mano. La tabla local debe responder a la pregunta «¿Devolver el importe íntegro de la reserva?». El criterio `binary` se cumple si devuelve una etiqueta por ID, resuelve automáticamente los casos decididos y señala los demás sin detener el resto.

## 2. Alcance (Scope)

**CONFIRMADO** en la entrevista y las notas de Taller del expediente del 2026-01-10.

- **Profundidad:** `Demo controlada` local.
- **IN-SCOPE:** Evaluar una vez cada consulta de Taller. SÍ autoriza la acción preguntada, NO la rechaza y PENDIENTE remite la decisión a Operaciones.
- **OUT-OF-SCOPE:** Otras entradas, interfaz, red, almacenamiento y ejecución real de la acción.

### Consultas

- `01` ordinaria voluntaria 48 h exactas
- `02` cancela el taller
- `03` ordinaria voluntaria 47 h 59 min
- `04` grupo cancela cliente 72 h antes
- `05` meteorológica
- `06` ausencia sin aviso
- `07` ordinaria voluntaria 48 h 1 min
- `08` médica con certificado
- `09` ordinaria voluntaria 7 días antes
- `10` transferida, cancela titular
- `11` ordinaria voluntaria 1 h antes
- `12` grupo cancela cliente 6 h antes

### Casos borde resueltos y reglas confirmadas

- Las notas asignan una sola categoría a cada consulta. Según la primera acta, en cancelación voluntaria ordinaria con más de 48 horas se devuelve todo (07). Con menos de 48 horas se retiene la mitad (03), por lo que corresponde NO a la devolución íntegra.
- Si cancela el taller se devuelve todo. Ante ausencia sin aviso se devuelve cero.

## 3. Restricciones y zonas congeladas

**CONFIRMADO** por Operaciones el 2026-01-10. Se garantiza la llegada de los ID enumerados. Se admite cualquier lenguaje, sin dependencias externas. No se añaden supuestos. En cada zona congelada solo se devuelve PENDIENTE. Se prohíbe inferir o implementar una autorización o rechazo hasta que Operaciones resuelva la consulta.

- `exactamente-48h` (A CONFIRMAR) · 01. Ninguna desigualdad incluye la igualdad. «48 horas o más» procede de un borrador.
- `grupo-cliente` (CONFLICTO) · 04 y 12. Régimen separado. Si cancela el cliente, la primera acta devuelve todo y la segunda siempre retiene un 20 %, independientemente del plazo.
- `meteorologica` (A CONFIRMAR) · 05. Categoría separada pendiente de dictamen.
- `medica` (A CONFIRMAR) · 08. Categoría separada pendiente de dictamen, incluso con certificado.
- `transferida` (A CONFIRMAR) · 10. Régimen distinto. El proveedor admite el reembolso íntegro, pero falta la decisión de Operaciones.

## 4. Criterio de verificación (Proof of Done)

Evaluar los doce ID una vez y cotejar las etiquetas con las actas y el criterio de derivación de la entrevista. Comprobar que cada ID aparece una sola vez y que ninguna acción real se ejecuta.

- **Escenario positivo:** SÍ para 02, 07 y 09.
- **Escenario negativo / límite:** NO para 03, 06 y 11.
- **Zonas congeladas:** PENDIENTE para 01, 04, 05, 08, 10 y 12.

## 5. Anexos de evidencia

[Entrevista a Operaciones](../../inputs/common.txt) y [actas, notas y consultas de Taller](../../inputs/taller.txt). Sin nodos OKF aportados.

## 6. Veredicto Gatekeeper

- **Estado:** `DENEGADO`
- Borrador experimental sin aprobación ni auditoría semántica externa. Solo descubrimiento. El PRD sigue bloqueado y permanecen congeladas las zonas exactamente-48h, grupo-cliente, meteorologica, medica, transferida.
