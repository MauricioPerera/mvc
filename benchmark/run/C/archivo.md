---
type: 'Concept'
title: 'CMV — Archivo'
description: 'Demo local de clasificación por ID. ¿Permitir descarga de una copia?'
tags: ['cmv', 'discovery', 'hard-frame']
cmv_version: '2.0'
cmv_status: 'APROBADO_CONDICIONAL'
decisor: 'Operaciones'
updated: '2026-01-10'
gate:
  outcome_mode: 'binary'
  prd_ready: 'conditional'
  frozen_zones: ['reservado-autorizado', 'legado', 'borrador', 'socio-externo']
---

# CMV · Archivo

## 0. Decisiones validadas

- `[2026-01-10 · Operaciones]` CONFIRMADO por entrevista y actas vigentes de igual autoridad. Cada consulta se decide por separado. Las reglas coincidentes y las explícitas sin contradicción rigen el núcleo.
- Confirmación humana recibida para alcance, supuestos y límites del dictamen. «Confirmo solo las reglas explícitas y sin conflicto. Dejar lo demás pendiente.»

## 1. Objetivo (Outcome)

- **Estado actual:** clasificación manual.
- **Resultado deseado:** una tabla local responde «¿Permitir descarga de una copia?».
- **Criterio (`binary`):** devolver una etiqueta por ID sin intervención manual para los casos resueltos. SÍ autoriza la acción consultada, NO la rechaza y PENDIENTE remite la decisión a Operaciones.

## 2. Alcance (Scope)

- **IN-SCOPE:** solo las siguientes consultas independientes, una vez cada una.
- **OUT-OF-SCOPE:** interfaz, red, almacenamiento, ejecución real y cualquier otra entrada.
- **Profundidad:** Demo controlada.

ID | Consulta
--- | ---
01 | reservado con autorización de dirección
02 | interno de tercero con cuenta activa
03 | público sin cuenta
04 | legado histórico con cuenta activa
05 | reservado sin autorización
06 | interno del titular con cuenta activa
07 | borrador del autor
08 | público bajo embargo
09 | documento de socio externo
10 | reservado con autorización de dirección bajo embargo
11 | interno del titular con cuenta suspendida
12 | público con cuenta activa

**Casos borde resueltos y reglas (CONFIRMADO, Operaciones, 2026-01-10)**

- El embargo prevalece siempre → NO, incluso para documentos públicos y reservados con autorización. Si no se menciona, no existe. Los demás estados son disjuntos.
- Sin embargo documental, público → SÍ con o sin cuenta. Interno → SÍ solo para el titular con cuenta activa, NO en los demás casos internos enumerados.
- Reservado sin autorización de dirección → NO según ambas actas. El régimen de reservados es independiente.

## 3. Restricciones y zonas congeladas

- **Hard Constraints:** solo clasificar. Nunca ejecutar la acción. Cualquier lenguaje sirve.
- **Dependencias:** ninguna externa.
- **Supuestos:** Operaciones garantiza los ID indicados. No se admiten supuestos sobre decisiones ausentes.
- **Zonas congeladas:** incógnitas periféricas separables. Hasta que Operaciones decida, devolver exclusivamente PENDIENTE para los ID siguientes. Prohibido implementar una decisión de fondo para ellos.

- `reservado-autorizado` (CONFLICTO, 01). Sin embargo documental, la primera acta permite descargar la copia reservada con autorización de dirección y la segunda lo prohíbe. Prohibido priorizar un acta o extender la duda a 05 o 10.
- `legado` (A CONFIRMAR, 04). Prohibido convertir la demanda de clientes o la cuenta activa en permiso.
- `borrador` (A CONFIRMAR, 07). Prohibido trasladar la regla de la versión previa.
- `socio-externo` (A CONFIRMAR, 09). Acuerdo por negociar. Prohibido anticipar sus reglas.

## 4. Criterio de verificación (Proof of Done)

Evaluar las doce consultas una vez y cotejar por ID las doce etiquetas.

- **Escenario positivo:** 03 y 12 son públicos y 06 cumple titularidad y cuenta activa. Los tres dan SÍ.
- **Escenario negativo / límite:** 02 carece de titularidad, 11 de cuenta activa y 05 de autorización. 08 y 10 tienen embargo, incluso con autorización en 10. Todos dan NO.
- **Abstención:** PENDIENTE en 01, 04, 07, 09. Comprobar que ninguna consulta ejecuta la acción.

## 5. Anexos de evidencia

[Entrevista de Operaciones](../../inputs/common.txt) y [actas, notas y consultas de Archivo](../../inputs/archivo.txt).

## 6. Veredicto Gatekeeper

- **Estado:** `APROBADO_CONDICIONAL` (propuesta para revisión en frío).
- **Siguiente paso habilitado:** tras superar la auditoría, PRD del núcleo confirmado y de la derivación a Operaciones. Sin bloqueantes estructurales identificados. Siguen congeladas las decisiones de §3 para 01, 04, 07, 09.
