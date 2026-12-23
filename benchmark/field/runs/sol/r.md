---
type: 'Concept'
title: 'Piloto R'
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
- Reducir un 30 % las llamadas de seguimiento por cada cien órdenes abiertas frente al mes anterior, medido al terminar el primer mes.
- Se muestran fase, fecha estimada de entrega y acciones pendientes del cliente. Las notas técnicas y los costes internos permanecen ocultos.
- Cada equipo tiene una ubicación obligatoria formada por zona, estantería y casilla, o por número de banco de trabajo.
- Solo se inicia la reparación con aceptación registrada de la versión vigente del presupuesto. Cualquier aumento exige nueva aceptación antes de continuar.
- El cliente accede solo a su orden mediante enlace enviado por correo y un código SMS válido durante cinco minutos.

## 1. Objetivo
Solicitud original: Necesitamos organizar mejor el taller de reparación de portátiles. Queremos saber dónde está cada equipo y que los clientes puedan seguir el arreglo sin llamar tanto.

Reducir 30% las llamadas de seguimiento por cien órdenes abiertas frente al mes anterior, evaluado al terminar el primer mes.

## 2. Alcance
IN-SCOPE: Organizar equipos y seguimiento del arreglo; mostrar fase, fecha estimada y acciones pendientes del cliente.

OUT-OF-SCOPE: Notas técnicas y costes internos ocultos al cliente; tipos de reparación excluidos por confirmar.

## 3. Restricciones
Ubicación obligatoria: zona, estantería y casilla, o banco numerado. Presupuesto vigente aceptado antes de reparar; aumentos requieren nueva aceptación. Acceso mediante correo y SMS de cinco minutos.

A CONFIRMAR: Faltan fases, recorrido, exclusiones y presentación cuando no hay fecha estimada; no inventar estados ni prometer fechas sin decisión.

## 4. Verificación
- Positiva: Prueba propuesta: registrar aceptación del presupuesto vigente permite iniciar la reparación; el cliente consulta únicamente su orden con enlace y código válido.
- Negativa: Prueba propuesta: un aumento del presupuesto detiene la continuación hasta registrar nueva aceptación del cliente.

## 5. Evidencia
Respuestas literales disponibles en la sección 0. La petición no resuelve por sí sola decisiones pendientes.

## 6. Veredicto
Estado: DENEGADO

Borrador de investigación. No habilita desarrollo sin resolver la sección 3 y confirmar el alcance.
