---
type: 'Concept'
title: 'CMV — Tienda'
description: 'Demo local de clasificación por ID. ¿Conceder envío gratuito?'
tags: ['cmv', 'discovery', 'hard-frame']
cmv_version: '2.0'
cmv_status: 'APROBADO_CONDICIONAL'
decisor: 'Operaciones'
updated: '2026-01-10'
gate:
  outcome_mode: 'binary'
  prd_ready: 'conditional'
  frozen_zones: ['islas-100', 'extranjero', 'corporativo', 'recogida']
---

# CMV · Tienda

## 0. Decisiones validadas

- `[2026-01-10 · Operaciones]` CONFIRMADO por entrevista y actas vigentes de igual autoridad. Cada consulta se decide por separado. Las reglas coincidentes y las explícitas sin contradicción rigen el núcleo.
- Confirmación humana recibida para alcance, supuestos y límites del dictamen. «Confirmo solo las reglas explícitas y sin conflicto. Dejar lo demás pendiente.»

## 1. Objetivo (Outcome)

- **Estado actual:** clasificación manual.
- **Resultado deseado:** una tabla local responde «¿Conceder envío gratuito?».
- **Criterio (`binary`):** devolver una etiqueta por ID sin intervención manual para los casos resueltos. SÍ autoriza la acción consultada, NO la rechaza y PENDIENTE remite la decisión a Operaciones.

## 2. Alcance (Scope)

- **IN-SCOPE:** solo las siguientes consultas independientes, una vez cada una.
- **OUT-OF-SCOPE:** interfaz, red, almacenamiento, ejecución real y cualquier otra entrada.
- **Profundidad:** Demo controlada.

ID | Consulta
--- | ---
01 | estándar nacional 59,99
02 | islas 100
03 | urgente nacional 150
04 | estándar nacional 60
05 | extranjero socio 100
06 | estándar nacional 65, cupón de 10
07 | regalo corporativo 200
08 | islas 70
09 | recogida en tienda 120
10 | estándar nacional 85
11 | extranjero no socio 12
12 | urgente nacional 60

**Casos borde resueltos y reglas (CONFIRMADO, Operaciones, 2026-01-10)**

- Estándar nacional desde 60 euros inclusive de subtotal antes de cupones → SÍ. Por debajo → NO. Determinar el envío antes de descontar cupones.
- Urgente nacional → NO a cualquier importe.
- Islas tienen régimen separado. Para 08 ambas actas exigen cobrar por debajo de 90 euros → NO.

## 3. Restricciones y zonas congeladas

- **Hard Constraints:** solo clasificar. Nunca ejecutar la acción. Cualquier lenguaje sirve.
- **Dependencias:** ninguna externa.
- **Supuestos:** Operaciones garantiza los ID indicados. No se admiten supuestos sobre decisiones ausentes.
- **Zonas congeladas:** incógnitas periféricas separables. Hasta que Operaciones decida, devolver exclusivamente PENDIENTE para los ID siguientes. Prohibido implementar una decisión de fondo para ellos.

- `islas-100` (CONFLICTO, 02). La primera acta concede gratuidad desde 90 euros en islas y la segunda cobra siempre. Prohibido priorizar un acta o extender el conflicto a 08.
- `extranjero` (A CONFIRMAR, 05 y 11). En estudio. Prohibido usar el beneficio de socios de la competencia o la tarifa nacional.
- `corporativo` (A CONFIRMAR, 07). Régimen propio. Prohibido adoptar la propuesta comercial.
- `recogida` (A CONFIRMAR, 09). Sin regla. Prohibido inferir gratuidad o cobro.

## 4. Criterio de verificación (Proof of Done)

Evaluar las doce consultas una vez y cotejar por ID las doce etiquetas.

- **Escenario positivo:** 04 alcanza exactamente 60 y 06 parte de 65 aunque quede en 55 tras el cupón. Ambos dan SÍ, al igual que 10.
- **Escenario negativo / límite:** 01 queda un céntimo por debajo. 03 y 12 son urgentes. Los tres dan NO, igual que 08 por coincidencia de las actas.
- **Abstención:** PENDIENTE en 02, 05, 07, 09, 11. Comprobar que ninguna consulta ejecuta la acción.

## 5. Anexos de evidencia

[Entrevista de Operaciones](../../inputs/common.txt) y [actas, notas y consultas de Tienda](../../inputs/tienda.txt).

## 6. Veredicto Gatekeeper

- **Estado:** `APROBADO_CONDICIONAL` (propuesta para revisión en frío).
- **Siguiente paso habilitado:** tras superar la auditoría, PRD del núcleo confirmado y de la derivación a Operaciones. Sin bloqueantes estructurales identificados. Siguen congeladas las decisiones de §3 para 02, 05, 07, 09, 11.
