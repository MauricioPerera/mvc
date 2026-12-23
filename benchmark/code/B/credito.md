---
type: 'Concept'
title: 'CMV — Saldo de crédito'
description: 'Borrador experimental para calcular saldos en céntimos.'
tags: ['cmv', 'discovery', 'demo']
cmv_version: '2.0'
cmv_status: 'APROBADO_CONDICIONAL'
decisor: 'Operaciones'
updated: '2026-12-23'
gate:
  outcome_mode: 'binary'
  prd_ready: 'conditional'
  frozen_zones: ['tasa-socio', 'beta']
---

# CMV · Saldo de crédito

## 0. Decisiones validadas

- [2026-02-03 · Comité Norte] CONFIRMADO periodo, tasas y topes iniciales de base y pro de 900.
- [2026-02-06 · Comité Sur] CONFIRMADO criterio por identificador y retención por empate.
- [2026-02-10 · Comité Norte] Socio al 3 %, beta pendiente.
- [2026-02-12 · Comité Sur] Socio al 4 % (CONFLICTO). CONFIRMADO cero sin compras y suspensión de beta con compras.
- [2026-02-14 · Comité Norte] CONFIRMADO cambio exclusivo del tope pro a 1200 y duplicación para base y pro.
- [2026-02-18 · Operaciones] CONFIRMADO. Ambos comités tienen igual rango. Solo una sustitución expresa desplaza un acuerdo. La fecha no desempata. Ventas, clientes y borradores carecen de autoridad. Si coinciden los resultados vigentes, devolver el valor común salvo suspensión expresa.

## 1. Objetivo (Outcome)

CONFIRMADO por Operaciones. Hoy se calculan manualmente saldos en céntimos. Criterio `binary` cumplido si cada solicitud válida produce sin intervención un único entero exacto o `None` cuando quede pendiente.

## 2. Alcance (Scope)

- **Profundidad:** Demo controlada independiente.
- **IN-SCOPE:** CONFIRMADO por el contrato API. Implementar en `credito.py` una función pura `solve(x)`. El diccionario JSON válido `x` contiene `plan` (base, pro, socio, beta) y `events`, lista en cualquier orden de cero o más ternas [día entero 1..60, id cadena no vacía, importe entero 1..100000 en céntimos]. Cada solicitud corresponde a una persona con plan fijo. Todos los intervalos incluyen ambos extremos.
- **OUT-OF-SCOPE:** Persistencia, interfaz de usuario, acciones externas, otras entradas y validación fuera del dominio.
- **Casos borde resueltos y reglas de cálculo** (CONFIRMADO según §0, salvo zonas de §3). Aplicar en orden.

1. Filtrar primero por días 1..30. Sin compras restantes devolver 0 en cualquier plan, incluso beta.
2. Agrupar por id. Conservar solo el día cronológicamente menor por id. Ignorar todas las correcciones posteriores. Colapsar repeticiones idénticas. Si en ese primer día un id tiene importes distintos, retener todo el saldo (`None`) incluso si otras compras ya alcanzan el tope.
3. Con compras elegibles, beta queda suspendido. Para los demás planes calcular por compra `(importe * porcentaje) // 100`.
4. Base usa 2 y pro 5. Solo en estos planes, en días 21..30 duplicar el crédito de cada compra después de truncarlo. Sumar y limitar el total a 900 para base o 1200 para pro.
5. Socio no tiene duplicación ni tope. Sumar por separado con porcentaje 3 y con 4 para todas las compras. Devolver el saldo común si coincide.

## 3. Restricciones y zonas congeladas

- **Dependencias y restricciones:** CONFIRMADO por el contrato API. Python 3.12, solo biblioteca estándar, sin E/S ni estado global mutable. No modificar `x` ni lanzar errores para solicitudes válidas.
- **Supuestos:** Solo se presupone el dominio indicado.
- **Zonas congeladas:** Hasta que Operaciones confirme, se prohíbe inferir reglas o resolver las siguientes dudas. Devolver `None` solo en los casos señalados.
- `tasa-socio` (CONFLICTO) Si difieren los dos saldos, devolver `None`.
- `beta` (A CONFIRMAR) Con compras elegibles devolver siempre `None` por suspensión expresa.

## 4. Criterio de verificación (Proof of Done)

- **Escenario positivo:** En pro, `events=[[30,"a",900],[21,"a",39],[21,"a",39],[20,"b",100]]` da 7.
- **Escenario negativo / límite:** En base, `[[1,"a",100000],[2,"b",1],[2,"b",2]]` da `None`. En socio, `[[30,"a",24]]` da 0 y cambiar 24 por 25 da `None`. En beta, `[[31,"a",1]]` da 0.

## 5. Anexos de evidencia

[Contrato API](../inputs/api.txt) · [Entrevista](../inputs/common.txt) · [Acuerdos y propuestas](../inputs/credito.txt)

## 6. Veredicto Gatekeeper

- **Estado:** `APROBADO_CONDICIONAL` (propuesto para la demo). Solo abarcaría el cálculo confirmado. Siguen congeladas tasa-socio, beta. Borrador experimental sin aprobación efectiva ni autorización de entrega.
