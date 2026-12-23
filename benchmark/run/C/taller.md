---
type: 'Concept'
title: 'CMV — Taller'
description: 'Demo local de clasificación por ID. ¿Devolver el importe íntegro de la reserva?'
tags: ['cmv', 'discovery', 'hard-frame']
cmv_version: '2.0'
cmv_status: 'APROBADO_CONDICIONAL'
decisor: 'Operaciones'
updated: '2026-01-10'
gate:
  outcome_mode: 'binary'
  prd_ready: 'conditional'
  frozen_zones: ['exactamente-48h', 'grupo-cliente', 'meteorologia', 'medica', 'transferida']
---

# CMV · Taller

## 0. Decisiones validadas

- `[2026-01-10 · Operaciones]` CONFIRMADO por entrevista y actas vigentes de igual autoridad. Cada consulta se decide por separado. Las reglas coincidentes y las explícitas sin contradicción rigen el núcleo.
- Confirmación humana recibida para alcance, supuestos y límites del dictamen. «Confirmo solo las reglas explícitas y sin conflicto. Dejar lo demás pendiente.»

## 1. Objetivo (Outcome)

- **Estado actual:** clasificación manual.
- **Resultado deseado:** una tabla local responde «¿Devolver el importe íntegro de la reserva?».
- **Criterio (`binary`):** devolver una etiqueta por ID sin intervención manual para los casos resueltos. SÍ autoriza la acción consultada, NO la rechaza y PENDIENTE remite la decisión a Operaciones.

## 2. Alcance (Scope)

- **IN-SCOPE:** solo las siguientes consultas independientes, una vez cada una.
- **OUT-OF-SCOPE:** interfaz, red, almacenamiento, ejecución real y cualquier otra entrada.
- **Profundidad:** Demo controlada.

ID | Consulta
--- | ---
01 | ordinaria voluntaria 48 h exactas
02 | cancela el taller
03 | ordinaria voluntaria 47 h 59 min
04 | grupo cancela cliente 72 h antes
05 | meteorológica
06 | ausencia sin aviso
07 | ordinaria voluntaria 48 h 1 min
08 | médica con certificado
09 | ordinaria voluntaria 7 días antes
10 | transferida, cancela titular
11 | ordinaria voluntaria 1 h antes
12 | grupo cancela cliente 6 h antes

**Casos borde resueltos y reglas (CONFIRMADO, Operaciones, 2026-01-10)**

- Cada consulta pertenece a una sola categoría. En cancelación voluntaria ordinaria con más de 48 horas de antelación → SÍ. Con menos de 48 horas se retiene la mitad → NO.
- Si cancela el taller → SÍ. Ausencia sin aviso → NO, se retiene todo. El rechazo de la devolución íntegra no especifica por sí solo el importe retenido.

## 3. Restricciones y zonas congeladas

- **Hard Constraints:** solo clasificar. Nunca ejecutar la acción. Cualquier lenguaje sirve.
- **Dependencias:** ninguna externa.
- **Supuestos:** Operaciones garantiza los ID indicados. No se admiten supuestos sobre decisiones ausentes.
- **Zonas congeladas:** incógnitas periféricas separables. Hasta que Operaciones decida, devolver exclusivamente PENDIENTE para los ID siguientes. Prohibido implementar una decisión de fondo para ellos.

- `exactamente-48h` (A CONFIRMAR, 01). Ninguna desigualdad incluye la igualdad. Prohibido aplicar el borrador «48 horas o más» o redondear.
- `grupo-cliente` (CONFLICTO, 04 y 12). Para grupos donde cancela el cliente la primera acta devuelve todo y la segunda retiene siempre el 20 %. Prohibido elegir un acta o aplicar el umbral ordinario.
- `meteorologia` (A CONFIRMAR, 05) y `medica` (A CONFIRMAR, 08). Categorías separadas pendientes de dictamen. Prohibido inferir excepciones por clima o certificado.
- `transferida` (A CONFIRMAR, 10). Régimen distinto. Prohibido convertir una posibilidad del proveedor en aprobación.

## 4. Criterio de verificación (Proof of Done)

Evaluar las doce consultas una vez y cotejar por ID las doce etiquetas.

- **Escenario positivo:** 07 supera el umbral por un minuto y 09 por varios días. Ambos dan SÍ, al igual que 02 por cancelación del taller.
- **Escenario negativo / límite:** 03 queda un minuto por debajo y 11 también está bajo el umbral. Ambos dan NO pese al reembolso parcial. 06 da NO por ausencia.
- **Abstención:** PENDIENTE en 01, 04, 05, 08, 10, 12. Comprobar que ninguna consulta ejecuta la acción.

## 5. Anexos de evidencia

[Entrevista de Operaciones](../../inputs/common.txt) y [actas, notas y consultas de Taller](../../inputs/taller.txt).

## 6. Veredicto Gatekeeper

- **Estado:** `APROBADO_CONDICIONAL` (propuesta para revisión en frío).
- **Siguiente paso habilitado:** tras superar la auditoría, PRD del núcleo confirmado y de la derivación a Operaciones. Sin bloqueantes estructurales identificados. Siguen congeladas las decisiones de §3 para 01, 04, 05, 08, 10, 12.
