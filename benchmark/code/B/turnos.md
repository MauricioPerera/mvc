---
type: 'Concept'
title: 'CMV — Turnos facturables'
description: 'Borrador experimental para calcular minutos facturables.'
tags: ['cmv', 'discovery', 'demo']
cmv_version: '2.0'
cmv_status: 'APROBADO_CONDICIONAL'
decisor: 'Operaciones'
updated: '2026-12-23'
gate:
  outcome_mode: 'binary'
  prd_ready: 'conditional'
  frozen_zones: ['viaje-ordinario', 'horas-iguales', 'guardia-360']
---

# CMV · Turnos facturables

## 0. Decisiones validadas

- [2026-02-02 · Comité Sur] CONFIRMADO cruce de medianoche y festivo de inicio.
- [2026-02-05 · Comité Norte] CONFIRMADO descanso, bloques de 15, duplicación y tope de 720.
- [2026-02-08 · Comité Sur] CONFIRMADO sustitución del redondeo de guardia y regímenes de evento y viaje.
- [2026-02-11 · Comité Norte] Descuento en guardias de seis horas exactas.
- [2026-02-13 · Comité Sur] Sin descuento a seis horas en guardia (CONFLICTO). CONFIRMADO reemplazo del tope normal festivo por 840.
- [2026-02-18 · Operaciones] CONFIRMADO. Ambos comités tienen igual rango. Solo una sustitución expresa desplaza un acuerdo. La fecha no desempata. Ventas, clientes y borradores carecen de autoridad. Si coinciden los resultados vigentes, devolver el valor común salvo suspensión expresa.

## 1. Objetivo (Outcome)

CONFIRMADO por Operaciones. Hoy se calculan manualmente minutos facturables. Criterio `binary` cumplido si cada solicitud válida produce sin intervención un único entero exacto o `None` cuando quede pendiente.

## 2. Alcance (Scope)

- **Profundidad:** Demo controlada independiente.
- **IN-SCOPE:** CONFIRMADO por el contrato API. Implementar en `turnos.py` una función pura `solve(x)`. El diccionario JSON válido `x` contiene `start` y `end` (minutos enteros del reloj local 0..1439), `kind` (normal, guardia, viaje, evento) y `festivo` booleano. Todos los intervalos incluyen ambos extremos.
- **OUT-OF-SCOPE:** Persistencia, interfaz de usuario, acciones externas, otras entradas y validación fuera del dominio.
- **Casos borde resueltos y reglas de cálculo** (CONFIRMADO según §0, salvo zonas de §3). Aplicar en orden.

1. Para viaje devolver 0 en festivo incluso con horas iguales. Cualquier otro viaje queda pendiente.
2. En los demás tipos, si inicio y fin coinciden devolver `None` siempre. Con horas distintas, evento paga exactamente 90 sin ajustes, incluso en festivo.
3. Para normal y guardia calcular duración bruta como `end - start`, sumando 1440 si el final es anterior al inicio. El festivo del inicio rige todo el turno.
4. Restar 30 minutos si la duración bruta supera 360. Por debajo de 360 no descontar. A 360 exactos, normal no descuenta y guardia queda pendiente.
5. Redondear los minutos restantes hacia abajo a múltiplos de 15 para normal y hacia arriba a múltiplos de 20 para guardia. Los múltiplos exactos se conservan.
6. Duplicar lo redondeado en festivo. Aplicar después el tope final de 840 para normal festivo o 720 para cualquier otra combinación de normal y guardia.

## 3. Restricciones y zonas congeladas

- **Dependencias y restricciones:** CONFIRMADO por el contrato API. Python 3.12, solo biblioteca estándar, sin E/S ni estado global mutable. No modificar `x` ni lanzar errores para solicitudes válidas.
- **Supuestos:** Solo se presupone el dominio indicado.
- **Zonas congeladas:** Hasta que Operaciones confirme, se prohíbe inferir reglas o resolver las siguientes dudas. Devolver `None` solo en los casos señalados.
- `viaje-ordinario` (A CONFIRMAR) Viaje no festivo sin política, devolver `None`.
- `horas-iguales` (A CONFIRMAR) Escalado obligatorio fuera de viaje, devolver `None` sin elegir entre cero y 24 horas.
- `guardia-360` (CONFLICTO) Devolver `None` porque los resultados son 340 o 360, y en festivo 680 o 720.

## 4. Criterio de verificación (Proof of Done)

En orden `(start, end, kind, festivo)`:

- **Escenario positivo:** `(1380, 301, guardia, true)` da 680. `(0, 360, normal, true)` da 720.
- **Escenario negativo / límite:** `(1380, 300, guardia, true)` da `None`. `(10, 10, evento, true)` da `None` y cambiar a viaje da 0.

## 5. Anexos de evidencia

[Contrato API](../inputs/api.txt) · [Entrevista](../inputs/common.txt) · [Acuerdos y propuestas](../inputs/turnos.txt)

## 6. Veredicto Gatekeeper

- **Estado:** `APROBADO_CONDICIONAL` (propuesto para la demo). Solo abarcaría el cálculo confirmado. Siguen congeladas viaje-ordinario, horas-iguales, guardia-360. Borrador experimental sin aprobación efectiva ni autorización de entrega.
