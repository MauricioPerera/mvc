---
type: 'Concept'
title: 'CMV — Portes'
description: 'Demo para calcular el precio final del envío en céntimos por solicitud válida.'
tags: ['cmv', 'discovery', 'portes']
cmv_version: '2.0'
cmv_status: 'APROBADO_CONDICIONAL'
decisor: 'Operaciones'
updated: '2026-02-18'
gate:
  outcome_mode: 'binary'
  prd_ready: 'conditional'
  frozen_zones: ['frontera', 'isla-urgente']
---

# CMV · Portes

## 0. Decisiones validadas

- `[2026-02-01 · Comité Norte]` Tarifa ordinaria, mínimo inicial de 6000 antes de cupón y urgencia para centro y costa.
- `[2026-02-05 · Comité Sur]` Isla con tarifa ordinaria plana. Frontera aparte.
- `[2026-02-09 · Comité Sur]` Sustituye solo el mínimo de costa por 7000 netos y anula gratuidad por encima de 10 kg en centro y costa.
- `[2026-02-12 · Comité Norte]` Precio sustitutivo sobre 20 kg en centro y costa.
- `[2026-02-14 · Comité Sur]` Promoción sustitutiva en centro urgente hasta 2 kg.
- `[2026-02-18 · Operaciones]` CONFIRMADO para §§ 1–4 salvo pendientes identificados. «Confirmo solo las reglas explícitas y sin conflicto. Dejar lo demás pendiente.» Los comités tienen igual rango. Solo hay sustitución expresa, sin prioridad por fecha. Ventas, clientes y borradores carecen de fuerza vinculante.

## 1. Objetivo (Outcome)

- **Estado actual:** cálculo manual.
- **Resultado deseado:** obtener el precio final del envío en céntimos automáticamente.
- **Criterio (`binary`):** cada solicitud válida produce un único resultado contrastable con los acuerdos, sin intervención manual.

## 2. Alcance (Scope)

- **Profundidad:** Demo controlada independiente.
- **IN-SCOPE:** `portes.py`, función pura `solve(x)`. Entradas `zona` (centro, costa, isla, frontera), `peso` entero en gramos 1..30000, `subtotal` entero en céntimos 0..50000, `cupon` entero en céntimos 0..subtotal y `urgente` booleano.

Isla ordinaria cuesta 800 sin exenciones ni suplementos por peso. Para isla urgente y frontera ver §3. Solo en centro y costa seguir este orden.

1. Si el peso supera 20000 devolver 2500 sin ninguna otra regla, incluso urgente.
2. Si es centro urgente y pesa hasta 2000 devolver 200 independientemente del subtotal y cupón.
3. Cobrar 300 por el primer kilogramo y 75 por kilogramo adicional o fracción. Añadir 125 en costa como parte de la tarifa ordinaria.
4. Eliminar toda la tarifa ordinaria únicamente con peso de hasta 10000 y mínimo alcanzado. Centro exige `subtotal >= 6000` antes del cupón. Costa exige `subtotal - cupon >= 7000`.
5. Si es urgente añadir 450 incluso tras gratuidad.
- **OUT-OF-SCOPE:** persistencia, interfaz, acciones externas y entradas fuera del contrato.
- **Casos borde resueltos:**
  - En costa con 1001 gramos sin gratuidad ni urgencia se cobran 500.
  - En centro urgente con 2000 gramos se cobran 200 incluso si se alcanza el mínimo.

## 3. Restricciones y zonas congeladas

- **Hard Constraints:** Python 3.12, solo biblioteca estándar, sin I/O, estado global mutable ni modificación de `x`. Devolver el entero exacto o `None` si está pendiente, sin errores en el dominio.
- **Dependencias y supuestos:** solo `x`, diccionario JSON válido. Intervalos inclusivos. Sin supuestos adicionales.
- **Zonas congeladas:** incógnitas periféricas. Prohibido resolverlas por inferencia hasta decisión de Operaciones. Aislar cada duda a los resultados afectados. Si dos interpretaciones vigentes coinciden en el resultado final, devolverlo salvo suspensión expresa.
  - `frontera` (A CONFIRMAR). Sin precio ratificado, devolver siempre `None`. Prohibido extrapolar costa.
  - `isla-urgente` (CONFLICTO). Sur 05/02 añade 600 y Norte 07/02 añade 450 a los 800. Devolver `None` sin elegir recargo.

## 4. Criterio de verificación (Proof of Done)

- **Escenario positivo:** `solve({"zona":"costa","peso":10000,"subtotal":7500,"cupon":500,"urgente":True})` devuelve 450.
- **Escenario negativo / límite:** con 10001 gramos y el resto igual devuelve 1625. Con 20001 gramos devuelve 2500.

## 5. Anexos de evidencia

[Contrato](../inputs/api.txt), [entrevista](../inputs/common.txt) y [acuerdos](../inputs/portes.txt).

## 6. Veredicto Gatekeeper

- **Estado:** `APROBADO_CONDICIONAL` (propuesto para auditoría).
- **Siguiente paso habilitado:** tras auditoría favorable, PRD del núcleo confirmado. Sin bloqueantes estructurales identificados. Siguen congeladas las decisiones de §3 (frontera, isla-urgente).
