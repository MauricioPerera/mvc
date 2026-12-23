---
type: 'Concept'
title: 'CMV — Saldo de crédito'
description: 'Demo para calcular el saldo de crédito en céntimos por solicitud válida.'
tags: ['cmv', 'discovery', 'credito']
cmv_version: '2.0'
cmv_status: 'APROBADO_CONDICIONAL'
decisor: 'Operaciones'
updated: '2026-02-18'
gate:
  outcome_mode: 'binary'
  prd_ready: 'conditional'
  frozen_zones: ['socio', 'beta']
---

# CMV · Saldo de crédito

## 0. Decisiones validadas

- `[2026-02-03 · Comité Norte]` Promoción, tasas de base y pro, truncamiento y tope inicial de 900.
- `[2026-02-06 · Comité Sur]` Selección por id y retención por empate contradictorio.
- `[2026-02-10 · Comité Norte]` Socios sin tope y beta aparte.
- `[2026-02-12 · Comité Sur]` Cero sin compras elegibles y suspensión de beta con compras.
- `[2026-02-14 · Comité Norte]` Sustituye solo el tope de pro por 1200 e introduce duplicación desde el día 21.
- `[2026-02-18 · Operaciones]` CONFIRMADO para §§ 1–4 salvo pendientes identificados. «Confirmo solo las reglas explícitas y sin conflicto. Dejar lo demás pendiente.» Los comités tienen igual rango. Solo hay sustitución expresa, sin prioridad por fecha. Ventas, clientes y borradores carecen de fuerza vinculante.

## 1. Objetivo (Outcome)

- **Estado actual:** cálculo manual.
- **Resultado deseado:** obtener el saldo de crédito en céntimos automáticamente.
- **Criterio (`binary`):** cada solicitud válida produce un único resultado contrastable con los acuerdos, sin intervención manual.

## 2. Alcance (Scope)

- **Profundidad:** Demo controlada independiente.
- **IN-SCOPE:** `credito.py`, función pura `solve(x)`. Una persona con `plan` fijo (base, pro, socio, beta) y `events`, lista en cualquier orden de cero o más ternas [día entero 1..60, id cadena no vacía, importe entero 1..100000 en céntimos].

1. Filtrar primero por días 1..30. Sin compras elegibles devolver 0 para cualquier plan.
2. Por cada id elegir el primer día cronológico elegible. Contar una sola vez las repeticiones idénticas e ignorar correcciones de días posteriores. Si ese primer día hay importes distintos para el mismo id, devolver `None` para todo el saldo incluso si otras compras alcanzan el tope.
3. Para cada compra seleccionada calcular `(importe * porcentaje) // 100`. Base usa 2 y pro 5. Solo para esos dos planes duplicar el crédito ya truncado de los días 21..30. Sumar y limitar el total del periodo a 900 en base o 1200 en pro. Para socio y beta aplicar §3.
- **OUT-OF-SCOPE:** persistencia, interfaz, acciones externas y entradas fuera del contrato.
- **Casos borde resueltos:**
  - Día 30 incluido, día 31 excluido.
  - En base, 99 céntimos el día 21 generan 2 céntimos.

## 3. Restricciones y zonas congeladas

- **Hard Constraints:** Python 3.12, solo biblioteca estándar, sin I/O, estado global mutable ni modificación de `x`. Devolver el entero exacto o `None` si está pendiente, sin errores en el dominio.
- **Dependencias y supuestos:** solo `x`, diccionario JSON válido. Intervalos inclusivos. Sin supuestos adicionales.
- **Zonas congeladas:** incógnitas periféricas. Prohibido resolverlas por inferencia hasta decisión de Operaciones. Aislar cada duda a los resultados afectados. Si dos interpretaciones vigentes coinciden en el resultado final, devolverlo salvo suspensión expresa.
  - `socio` (CONFLICTO). Norte 10/02 fija 3% y Sur 12/02 fija 4%. Calcular ambos totales truncando por compra, sin duplicación ni tope. Si difieren devolver `None`. No elegir tasa.
  - `beta` (A CONFIRMAR). Porcentaje pendiente. Con compras elegibles devolver siempre `None` por suspensión expresa.

## 4. Criterio de verificación (Proof of Done)

- **Escenario positivo:** `solve({"plan":"pro","events":[[25,"a",400],[21,"a",199],[21,"a",199],[1,"b",100]]})` devuelve 23 (18 + 5).
- **Escenario negativo / límite:** `solve({"plan":"base","events":[[1,"a",100000],[2,"b",1],[2,"b",2]]})` devuelve `None` pese al tope.

## 5. Anexos de evidencia

[Contrato](../inputs/api.txt), [entrevista](../inputs/common.txt) y [acuerdos](../inputs/credito.txt).

## 6. Veredicto Gatekeeper

- **Estado:** `APROBADO_CONDICIONAL` (propuesto para auditoría).
- **Siguiente paso habilitado:** tras auditoría favorable, PRD del núcleo confirmado. Sin bloqueantes estructurales identificados. Siguen congeladas las decisiones de §3 (socio, beta).
