---
type: 'Concept'
title: 'CMV — Turnos'
description: 'Demo para calcular los minutos facturables por solicitud válida.'
tags: ['cmv', 'discovery', 'turnos']
cmv_version: '2.0'
cmv_status: 'APROBADO_CONDICIONAL'
decisor: 'Operaciones'
updated: '2026-02-18'
gate:
  outcome_mode: 'binary'
  prd_ready: 'conditional'
  frozen_zones: ['horas-iguales', 'guardia-360', 'viaje']
---

# CMV · Turnos

## 0. Decisiones validadas

- `[2026-02-02 · Comité Sur]` Cruce de medianoche y festivo del inicio.
- `[2026-02-05 · Comité Norte]` Descanso, bloques de 15, duplicación y tope de 720 para normales y guardias.
- `[2026-02-08 · Comité Sur]` Sustituye bloques de guardia por 20 hacia arriba. Fija evento y viaje festivo.
- `[2026-02-13 · Comité Sur]` Sustituye 720 por 840 solo para normal festivo.
- `[2026-02-18 · Operaciones]` CONFIRMADO para §§ 1–4 salvo pendientes identificados. «Confirmo solo las reglas explícitas y sin conflicto. Dejar lo demás pendiente.» Los comités tienen igual rango. Solo hay sustitución expresa, sin prioridad por fecha. Ventas, clientes y borradores carecen de fuerza vinculante.

## 1. Objetivo (Outcome)

- **Estado actual:** cálculo manual.
- **Resultado deseado:** obtener los minutos facturables automáticamente.
- **Criterio (`binary`):** cada solicitud válida produce un único resultado contrastable con los acuerdos, sin intervención manual.

## 2. Alcance (Scope)

- **Profundidad:** Demo controlada independiente.
- **IN-SCOPE:** `turnos.py`, función pura `solve(x)`. Entradas `start` y `end` (minutos enteros del reloj local 0..1439), `kind` (normal, guardia, viaje, evento) y `festivo` booleano del inicio, válido para todo el turno.

1. Viaje festivo devuelve 0 incluso con horas iguales. Los demás viajes quedan pendientes.
2. En los demás tipos, si inicio y fin coinciden devolver `None`. Evento con horas distintas devuelve siempre 90, sin descanso, redondeo ni multiplicadores.
3. Para normal y guardia calcular duración bruta `end - start`, sumando 1440 si el final es anterior. Restar 30 si supera 360 minutos. En igualdad aplicar §3 para guardia y conservar 360 para normal.
4. Redondear los minutos restantes a múltiplos de 15 hacia abajo en normal o de 20 hacia arriba en guardia. Duplicar después si es festivo. Limitar finalmente a 720 salvo normal festivo, cuyo máximo es 840.
- **OUT-OF-SCOPE:** persistencia, interfaz, acciones externas y entradas fuera del contrato.
- **Casos borde resueltos:**
  - Una guardia de un minuto factura 20 en día ordinario.
  - Normal de 361 minutos en festivo factura 660.

## 3. Restricciones y zonas congeladas

- **Hard Constraints:** Python 3.12, solo biblioteca estándar, sin I/O, estado global mutable ni modificación de `x`. Devolver el entero exacto o `None` si está pendiente, sin errores en el dominio.
- **Dependencias y supuestos:** solo `x`, diccionario JSON válido. Intervalos inclusivos. Sin supuestos adicionales.
- **Zonas congeladas:** incógnitas periféricas. Prohibido resolverlas por inferencia hasta decisión de Operaciones. Aislar cada duda a los resultados afectados. Si dos interpretaciones vigentes coinciden en el resultado final, devolverlo salvo suspensión expresa.
  - `horas-iguales` (A CONFIRMAR). En normal, guardia y evento devolver siempre `None`. Prohibido elegir cero o 24 horas.
  - `guardia-360` (CONFLICTO). Norte 11/02 descuenta descanso a las seis horas exactas y Sur 13/02 lo excluye. Los resultados son 340 frente a 360 o 680 frente a 720 en festivo. Devolver `None` solo en ese límite de guardia.
  - `viaje` (A CONFIRMAR). Viaje no festivo devuelve `None` en todos los horarios. Prohibido asignar mínimos.

## 4. Criterio de verificación (Proof of Done)

- **Escenario positivo:** `solve({"start":1410,"end":5,"kind":"guardia","festivo":True})` devuelve 80.
- **Escenario negativo / límite:** `solve({"start":0,"end":360,"kind":"guardia","festivo":False})` devuelve `None`. Cambiando solo a normal devuelve 360.

## 5. Anexos de evidencia

[Contrato](../inputs/api.txt), [entrevista](../inputs/common.txt) y [acuerdos](../inputs/turnos.txt).

## 6. Veredicto Gatekeeper

- **Estado:** `APROBADO_CONDICIONAL` (propuesto para auditoría).
- **Siguiente paso habilitado:** tras auditoría favorable, PRD del núcleo confirmado. Sin bloqueantes estructurales identificados. Siguen congeladas las decisiones de §3 (horas-iguales, guardia-360, viaje).
