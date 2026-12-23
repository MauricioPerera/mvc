---
type: 'Concept'
title: 'CMV — Precio del envío'
description: 'Borrador experimental para calcular portes en céntimos.'
tags: ['cmv', 'discovery', 'demo']
cmv_version: '2.0'
cmv_status: 'APROBADO_CONDICIONAL'
decisor: 'Operaciones'
updated: '2026-12-23'
gate:
  outcome_mode: 'binary'
  prd_ready: 'conditional'
  frozen_zones: ['frontera', 'isla-urgente']
---

# CMV · Precio del envío

## 0. Decisiones validadas

- [2026-02-01 · Comité Norte] CONFIRMADO tarifa, gratuidad desde 6000 y urgencia en centro y costa.
- [2026-02-05 · Comité Sur] CONFIRMADO convenio insular. Propone recargo de 600.
- [2026-02-07 · Comité Norte] Recargo insular de 450 (CONFLICTO). Frontera pendiente.
- [2026-02-09 · Comité Sur] CONFIRMADO reemplazo del umbral solo en costa y límite de peso para gratuidad en ambas zonas.
- [2026-02-12 · Comité Norte] CONFIRMADO precio sustitutivo por encima de 20 kg en centro y costa.
- [2026-02-14 · Comité Sur] CONFIRMADO precio promocional sustitutivo en centro urgente hasta 2 kg.
- [2026-02-18 · Operaciones] CONFIRMADO. Ambos comités tienen igual rango. Solo una sustitución expresa desplaza un acuerdo. La fecha no desempata. Ventas, clientes y borradores carecen de autoridad. Si coinciden los resultados vigentes, devolver el valor común salvo suspensión expresa.

## 1. Objetivo (Outcome)

CONFIRMADO por Operaciones. Hoy se calculan manualmente portes en céntimos. Criterio `binary` cumplido si cada solicitud válida produce sin intervención un único entero exacto o `None` cuando quede pendiente.

## 2. Alcance (Scope)

- **Profundidad:** Demo controlada independiente.
- **IN-SCOPE:** CONFIRMADO por el contrato API. Implementar en `portes.py` una función pura `solve(x)`. El diccionario JSON válido `x` contiene `zona` (centro, costa, isla, frontera), `peso` entero en gramos 1..30000, `subtotal` entero en céntimos 0..50000, `cupon` entero 0..subtotal y `urgente` booleano. Todos los intervalos incluyen ambos extremos.
- **OUT-OF-SCOPE:** Persistencia, interfaz de usuario, acciones externas, otras entradas y validación fuera del dominio.
- **Casos borde resueltos y reglas de cálculo** (CONFIRMADO según §0, salvo zonas de §3). Aplicar en orden.

1. Frontera queda pendiente. Isla ordinaria cuesta 800 por envío, sin exenciones ni suplementos por peso. Isla urgente queda pendiente. Terminar aquí para ambas zonas.
2. Solo para centro y costa, si peso > 20000 devolver 2500 como precio final incluso en urgente. No aplicar otros ajustes.
3. Si zona es centro, urgente y peso ≤ 2000, devolver 200 como precio final independientemente de subtotal y cupón.
4. En los demás envíos de centro o costa, calcular la tarifa ordinaria como `300 + 75 * ((peso - 1) // 1000)`, que incluye el primer kg y cobra cada kg adicional o fracción. En costa añadir 125 a esa tarifa.
5. Anular toda la tarifa ordinaria, incluidos los 125 de costa, solo si peso ≤ 10000 y se cumple el umbral de la zona. Centro exige subtotal ≥ 6000 antes del cupón. Costa exige `subtotal - cupon ≥ 7000`.
6. Añadir 450 si es urgente, incluso con tarifa ordinaria anulada. Devolver solo el precio del envío.

## 3. Restricciones y zonas congeladas

- **Dependencias y restricciones:** CONFIRMADO por el contrato API. Python 3.12, solo biblioteca estándar, sin E/S ni estado global mutable. No modificar `x` ni lanzar errores para solicitudes válidas.
- **Supuestos:** Solo se presupone el dominio indicado.
- **Zonas congeladas:** Hasta que Operaciones confirme, se prohíbe inferir reglas o resolver las siguientes dudas. Devolver `None` solo en los casos señalados.
- `frontera` (A CONFIRMAR) Sin tarifa ratificada, devolver `None` para toda la zona.
- `isla-urgente` (CONFLICTO) Devolver `None` porque 800 más el recargo daría 1400 o 1250.

## 4. Criterio de verificación (Proof of Done)

En orden `(zona, peso, subtotal, cupon, urgente)`:

- **Escenario positivo:** `(costa, 10000, 7100, 100, true)` da 450. `(centro, 2000, 6000, 0, true)` da 200.
- **Escenario negativo / límite:** `(costa, 10001, 7100, 100, true)` da 1625. `(isla, 20001, 0, 0, true)` da `None`.

## 5. Anexos de evidencia

[Contrato API](../inputs/api.txt) · [Entrevista](../inputs/common.txt) · [Acuerdos y propuestas](../inputs/portes.txt)

## 6. Veredicto Gatekeeper

- **Estado:** `APROBADO_CONDICIONAL` (propuesto para la demo). Solo abarcaría el cálculo confirmado. Siguen congeladas frontera, isla-urgente. Borrador experimental sin aprobación efectiva ni autorización de entrega.
