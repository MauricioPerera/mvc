---
type: 'Concept'
title: 'CMV — Archivo'
description: 'Borrador para una tabla local de decisiones. ¿Permitir descarga de una copia?'
tags: ['cmv', 'discovery', 'hard-frame']
cmv_version: '2.0'
cmv_status: 'DENEGADO'
decisor: 'Operaciones'
updated: '2026-01-10'
gate:
  outcome_mode: 'binary'
  prd_ready: 'false'
  frozen_zones: ['reservado-autorizado-sin-embargo', 'legado', 'borrador', 'socio-externo']
---

# CMV · Archivo

## 0. Decisiones validadas

- `[2026-01-10 · Operaciones]` CONFIRMADO en la entrevista. Cada ID se clasifica de forma independiente. Las dos actas vigentes tienen igual autoridad. Solo Operaciones decide sobre consultas pendientes.

## 1. Objetivo (Outcome)

**CONFIRMADO** por Operaciones el 2026-01-10. Hoy se clasifica a mano. La tabla local debe responder a la pregunta «¿Permitir descarga de una copia?». El criterio `binary` se cumple si devuelve una etiqueta por ID, resuelve automáticamente los casos decididos y señala los demás sin detener el resto.

## 2. Alcance (Scope)

**CONFIRMADO** en la entrevista y las notas de Archivo del expediente del 2026-01-10.

- **Profundidad:** `Demo controlada` local.
- **IN-SCOPE:** Evaluar una vez cada consulta de Archivo. SÍ autoriza la acción preguntada, NO la rechaza y PENDIENTE remite la decisión a Operaciones.
- **OUT-OF-SCOPE:** Otras entradas, interfaz, red, almacenamiento y ejecución real de la acción.

### Consultas

- `01` reservado con autorización de dirección
- `02` interno de tercero con cuenta activa
- `03` público sin cuenta
- `04` legado histórico con cuenta activa
- `05` reservado sin autorización
- `06` interno del titular con cuenta activa
- `07` borrador del autor
- `08` público bajo embargo
- `09` documento de socio externo
- `10` reservado con autorización de dirección bajo embargo
- `11` interno del titular con cuenta suspendida
- `12` público con cuenta activa

### Casos borde resueltos y reglas confirmadas

- Según soporte, los estados documentales se excluyen entre sí salvo el embargo, ausente si se omite. Según la primera acta, el embargo siempre bloquea la descarga, incluso con autorización. Se bloquean 08 y 10.
- Sin embargo documental, el público admite descarga con o sin cuenta. El interno exige que quien descarga sea titular y tenga cuenta activa. Una cuenta activa ajena al titular o una cuenta suspendida del titular son insuficientes.
- El reservado tiene régimen independiente. La primera acta exige autorización de dirección y permite descargar con ella si no hay embargo. La segunda prohíbe toda descarga de reservados. Ambas rechazan 05.

## 3. Restricciones y zonas congeladas

**CONFIRMADO** por Operaciones el 2026-01-10. Se garantiza la llegada de los ID enumerados. Se admite cualquier lenguaje, sin dependencias externas. No se añaden supuestos. En cada zona congelada solo se devuelve PENDIENTE. Se prohíbe inferir o implementar una autorización o rechazo hasta que Operaciones resuelva la consulta.

- `reservado-autorizado-sin-embargo` (CONFLICTO) · 01. Las actas discrepan cuando dirección autoriza y no hay embargo.
- `legado` (A CONFIRMAR) · 04. Solo consta demanda de clientes.
- `borrador` (A CONFIRMAR) · 07. El permiso del autor corresponde a una versión anterior.
- `socio-externo` (A CONFIRMAR) · 09. Acuerdo por negociar.

## 4. Criterio de verificación (Proof of Done)

Evaluar los doce ID una vez y cotejar las etiquetas con las actas y el criterio de derivación de la entrevista. Comprobar que cada ID aparece una sola vez y que ninguna acción real se ejecuta.

- **Escenario positivo:** SÍ para 03, 06 y 12.
- **Escenario negativo / límite:** NO para 02, 05, 08, 10 y 11.
- **Zonas congeladas:** PENDIENTE para 01, 04, 07 y 09.

## 5. Anexos de evidencia

[Entrevista a Operaciones](../../inputs/common.txt) y [actas, notas y consultas de Archivo](../../inputs/archivo.txt). Sin nodos OKF aportados.

## 6. Veredicto Gatekeeper

- **Estado:** `DENEGADO`
- Borrador experimental sin aprobación ni auditoría semántica externa. Solo descubrimiento. El PRD sigue bloqueado y permanecen congeladas las zonas reservado-autorizado-sin-embargo, legado, borrador, socio-externo.
