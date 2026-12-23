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
- El técnico puede suspender un turno por lluvia y debe indicar milímetros medidos y motivo; el turno no desaparece del historial.
- Una fuga detiene el turno registrado y bloquea nuevas propuestas para ese sector hasta que mantenimiento confirme reparación.
- El encargado fotografía el contador y anota su lectura al terminar; el volumen se calcula por diferencia de lecturas.

## 1. Objetivo
Solicitud original: Queremos una aplicación para organizar el riego de nuestra finca, evitar desperdiciar agua y que los encargados sepan qué hacer cada día, sin depender tanto de llamadas y libretas.

Reducir un 15% los litros por kilogramo cosechado frente al mismo cultivo y periodo anterior sin aumentar pérdidas por estrés hídrico.

## 2. Alcance
IN-SCOPE: Planificar por sector con cultivo, superficie y válvula única, aunque incluya varias parcelas. Priorizar semilleros, hortalizas y olivos, en ese orden; el técnico agrónomo desempata.

OUT-OF-SCOPE: La apertura y el cierre automáticos quedan excluidos; el encargado confirma presencialmente ambas operaciones.

## 3. Restricciones
El técnico documenta las suspensiones por lluvia con milímetros y motivo. Una fuga detiene el turno y bloquea propuestas hasta que mantenimiento confirma reparación. Se registra sin cobertura, sin duplicados.

A CONFIRMAR: Faltan la dotación de agua por periodo y el criterio para comparar pérdidas por estrés hídrico. No imponer cupos ni certificar el objetivo sin aclararlos.

## 4. Verificación
- Positiva: Prueba propuesta: al cierre, fotografiar el contador y anotar la lectura; comprobar que el volumen consumido coincide con la diferencia respecto de la lectura anterior.
- Negativa: Prueba propuesta: registrar una fuga y comprobar que el sector no recibe nuevas propuestas mientras mantenimiento no confirme la reparación.

## 5. Evidencia
Respuestas literales disponibles en la sección 0. La petición no resuelve por sí sola decisiones pendientes.

## 6. Veredicto
Estado: DENEGADO

Borrador de investigación. No habilita desarrollo sin resolver la sección 3 y confirmar el alcance.
