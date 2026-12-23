---
type: 'Concept'
title: 'Piloto A'
description: 'Descubrimiento experimental para una sede'
tags: ['cmv', 'piloto']
cmv_version: '2.0'
cmv_status: 'DENEGADO'
decisor: 'Operaciones'
updated: '2026-03-01'
gate:
  outcome_mode: 'quant'
  prd_ready: 'false'
  frozen_zones: []
---
## 0. Decisiones
[2026-03-01 · Operaciones] CONFIRMADO para el piloto en una sede.
- Planificamos por sector de riego, que tiene cultivo, superficie y una única válvula; cada sector puede contener varias parcelas.
- El sistema solamente propone turnos; el encargado confirma presencialmente cada apertura y cierre de válvula.
- Reducir un 15% los litros por kilogramo cosechado frente al mismo cultivo y periodo anterior, sin aumentar pérdidas por estrés hídrico.
- Primero se atienden semilleros, después hortalizas y finalmente olivos; entre sectores iguales decide el técnico agrónomo.
- Las tareas del día deben consultarse y registrarse sin cobertura, sincronizando después sin duplicar ejecuciones.

## 1. Objetivo
Solicitud original: Queremos una aplicación para organizar el riego de nuestra finca, evitar desperdiciar agua y que los encargados sepan qué hacer cada día, sin depender tanto de llamadas y libretas.

Reducir un 15% los litros por kilogramo cosechado frente al mismo cultivo y periodo anterior sin aumentar pérdidas por estrés hídrico.

## 2. Alcance
IN-SCOPE: Planificar por sector con cultivo, superficie y válvula única, aunque incluya varias parcelas. Priorizar semilleros, hortalizas y olivos, en ese orden; el técnico agrónomo desempata.

OUT-OF-SCOPE: La apertura y el cierre automáticos quedan excluidos; el encargado confirma presencialmente ambas operaciones.

## 3. Restricciones
El sistema propone turnos. Permitir consulta y registro diarios sin cobertura, con sincronización posterior sin duplicados.

A CONFIRMAR: Determinar límites de agua y reglas de interrupción o ajuste por lluvia; evitar imponer cupos o modificar turnos por meteorología hasta aclararlos.

## 4. Verificación
- Positiva: Prueba propuesta: registrar un turno sin cobertura, recuperar conexión y verificar que aparece una única ejecución.
- Negativa: Prueba propuesta: generar un turno y verificar que la propuesta por sí sola no abre la válvula.

## 5. Evidencia
Respuestas literales disponibles en la sección 0. La petición no resuelve por sí sola decisiones pendientes.

## 6. Veredicto
Estado: DENEGADO

Borrador de investigación. No habilita desarrollo sin resolver la sección 3 y confirmar el alcance.
