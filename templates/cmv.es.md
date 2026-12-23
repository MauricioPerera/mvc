---
type: 'Concept'
title: 'CMV — <Nombre del proyecto>'
description: 'Contexto Mínimo Viable (Hard Frame v2.0) para <Nombre del proyecto>.'
tags: ['cmv', 'discovery', 'hard-frame']
cmv_version: '2.0'
cmv_status: 'APROBADO_CONDICIONAL'
decisor: '<Nombre del decisor>'
updated: '<YYYY-MM-DD>'
gate:
  outcome_mode: 'binary'
  prd_ready: 'conditional'
  frozen_zones: ['<id-zona-congelada>']
---

# CMV · <Nombre del proyecto>

> **Hard Frame (≤ 1 página / ≤ 800 palabras).** Reglas extensas, tablas y relevamientos viven en anexos enlazados (`OKF §4`: no duplicar). Actualizar este nodo antes de modificar `specs/` o `knowledge/contracts/`.

## 0. Decisiones validadas

- `[<YYYY-MM-DD> · <Decisor>]` <Decisión concreta que fija o reemplaza un criterio previo.>

## 1. Objetivo (Outcome)

- **Estado actual:** <Dolor, cuello de botella o limitación observable hoy.>
- **Resultado deseado:** <Qué habrá cambiado en la realidad al desplegar.>
- **Criterio (`quant` o `binary`):** <Métrica + ventana de tiempo, O capacidad observable sin intervención manual.>

## 2. Alcance (Scope)

- **IN-SCOPE:** <Superficies, flujos o módulos incluidos en esta versión.>
- **OUT-OF-SCOPE:** <Exclusiones explícitas, ideas futuras y sobre-ingeniería a evitar.>
- **Casos borde resueltos:**
  - <Caso borde 1: qué entra y hasta dónde.>
  - <Caso borde 2: qué queda fuera y por qué.>
- **Profundidad:** `<POC | Demo controlada | Producción>`

## 3. Restricciones y zonas congeladas

- **Hard Constraints:** <Reglas de negocio no negociables, stack obligado, presupuesto, seguridad, privacidad o legal.>
- **Dependencias:** <APIs, accesos, sistemas externos o terceros.>
- **Supuestos:** <Condiciones asumidas verdaderas en el entorno.>
- **Zonas congeladas (`A CONFIRMAR` / `CONFLICTO`):**
  - `<id-zona-congelada>` (`A CONFIRMAR`): <Incógnita concreta> → **Prohibido asumir o implementar hasta verificar con `<fuente/decisor>`.**

## 4. Criterio de verificación (Proof of Done)

- **Escenario positivo:** <Comprobación repetible y resultado visible esperado.>
- **Escenario negativo / límite:** <Qué debe rechazar, ignorar o abstenerse de hacer (incluyendo zonas congeladas).>

## 5. Anexos de evidencia

- **Nodos OKF (`knowledge/`):** <Enlaces relativos a `.md` o Pendiente.>
- **Evidencia externa:** <Enlaces fuera de `knowledge/` (ej. `../docs/evidence/...`) o URLs `https://...`.>

## 6. Veredicto Gatekeeper

- **Estado:** `APROBADO_CONDICIONAL` *(valores: `DENEGADO` | `APROBADO_CONDICIONAL` | `APROBADO`)*
- **Siguiente paso habilitado:** <Destino (`egm-draft` / `specs/` / `knowledge/contracts/`) y zonas congeladas que siguen bloqueadas.>
