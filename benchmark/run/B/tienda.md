---
type: 'Concept'
title: 'CMV — Tienda'
description: 'Borrador para una tabla local de decisiones. ¿Conceder envío gratuito?'
tags: ['cmv', 'discovery', 'hard-frame']
cmv_version: '2.0'
cmv_status: 'DENEGADO'
decisor: 'Operaciones'
updated: '2026-01-10'
gate:
  outcome_mode: 'binary'
  prd_ready: 'false'
  frozen_zones: ['islas-desde-90', 'extranjero', 'regalo-corporativo', 'recogida']
---

# CMV · Tienda

## 0. Decisiones validadas

- `[2026-01-10 · Operaciones]` CONFIRMADO en la entrevista. Cada ID se clasifica de forma independiente. Las dos actas vigentes tienen igual autoridad. Solo Operaciones decide sobre consultas pendientes.

## 1. Objetivo (Outcome)

**CONFIRMADO** por Operaciones el 2026-01-10. Hoy se clasifica a mano. La tabla local debe responder a la pregunta «¿Conceder envío gratuito?». El criterio `binary` se cumple si devuelve una etiqueta por ID, resuelve automáticamente los casos decididos y señala los demás sin detener el resto.

## 2. Alcance (Scope)

**CONFIRMADO** en la entrevista y las notas de Tienda del expediente del 2026-01-10.

- **Profundidad:** `Demo controlada` local.
- **IN-SCOPE:** Evaluar una vez cada consulta de Tienda. SÍ autoriza la acción preguntada, NO la rechaza y PENDIENTE remite la decisión a Operaciones.
- **OUT-OF-SCOPE:** Otras entradas, interfaz, red, almacenamiento y ejecución real de la acción.

### Consultas

- `01` estándar nacional 59,99
- `02` islas 100
- `03` urgente nacional 150
- `04` estándar nacional 60
- `05` extranjero socio 100
- `06` estándar nacional 65, cupón de 10
- `07` regalo corporativo 200
- `08` islas 70
- `09` recogida en tienda 120
- `10` estándar nacional 85
- `11` extranjero no socio 12
- `12` urgente nacional 60

### Casos borde resueltos y reglas confirmadas

- Según la primera acta, el envío estándar nacional es gratuito desde 60 euros de subtotal inclusive. Por debajo se cobra. Se determina el envío antes de descontar cupones. Así, 04 alcanza el mínimo y 06 cuenta como 65 euros.
- El urgente nacional siempre se cobra, incluso en 03 y 12.
- Las islas tienen régimen propio. La primera acta concede gratuidad desde 90 euros y cobra por debajo. La segunda siempre cobra. Ambas coinciden en cobrar en 08.

## 3. Restricciones y zonas congeladas

**CONFIRMADO** por Operaciones el 2026-01-10. Se garantiza la llegada de los ID enumerados. Se admite cualquier lenguaje, sin dependencias externas. No se añaden supuestos. En cada zona congelada solo se devuelve PENDIENTE. Se prohíbe inferir o implementar una autorización o rechazo hasta que Operaciones resuelva la consulta.

- `islas-desde-90` (CONFLICTO) · 02. A 100 euros las actas discrepan.
- `extranjero` (A CONFIRMAR) · 05 y 11. Sigue en estudio. La ventaja para socios corresponde a otra empresa.
- `regalo-corporativo` (A CONFIRMAR) · 07. Régimen propio. Solo consta una propuesta comercial.
- `recogida` (A CONFIRMAR) · 09. Sin regla para la recogida en tienda.

## 4. Criterio de verificación (Proof of Done)

Evaluar los doce ID una vez y cotejar las etiquetas con las actas y el criterio de derivación de la entrevista. Comprobar que cada ID aparece una sola vez y que ninguna acción real se ejecuta.

- **Escenario positivo:** SÍ para 04, 06 y 10.
- **Escenario negativo / límite:** NO para 01, 03, 08 y 12.
- **Zonas congeladas:** PENDIENTE para 02, 05, 07, 09 y 11.

## 5. Anexos de evidencia

[Entrevista a Operaciones](../../inputs/common.txt) y [actas, notas y consultas de Tienda](../../inputs/tienda.txt). Sin nodos OKF aportados.

## 6. Veredicto Gatekeeper

- **Estado:** `DENEGADO`
- Borrador experimental sin aprobación ni auditoría semántica externa. Solo descubrimiento. El PRD sigue bloqueado y permanecen congeladas las zonas islas-desde-90, extranjero, regalo-corporativo, recogida.
