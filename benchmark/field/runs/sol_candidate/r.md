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
- Explorar archivos del cliente requiere consentimiento específico por orden. Sin él solo se permiten pruebas de hardware que no lean archivos.
- Se entrega únicamente al titular o a un autorizado registrado previamente, tras cotejar el documento original y recoger firma.

## 1. Objetivo
Solicitud original: Necesitamos organizar mejor el taller de reparación de portátiles. Queremos saber dónde está cada equipo y que los clientes puedan seguir el arreglo sin llamar tanto.

Reducir 30% las llamadas de seguimiento por cien órdenes abiertas frente al mes anterior, evaluado al terminar el primer mes.

## 2. Alcance
IN-SCOPE: Organizar ubicación y seguimiento: fase, fecha estimada y acciones pendientes. Entrega al titular o autorizado previamente registrado, cotejando documento original y recogiendo firma.

OUT-OF-SCOPE: Notas técnicas y costes internos ocultos al cliente; reparaciones excluidas por confirmar.

## 3. Restricciones
Ubicación obligatoria: zona, estantería y casilla, o banco. Presupuesto vigente aceptado; aumentos exigen nueva aceptación. Consulta propia mediante correo y SMS de cinco minutos.

A CONFIRMAR: Faltan fases, recorrido, exclusiones, actuación ante presupuesto rechazado y presentación sin fecha estimada; no inventar estados, disponer del equipo rechazado ni prometer fechas.

## 4. Verificación
- Positiva: Prueba propuesta: con consentimiento específico por orden, el taller puede explorar archivos del cliente.
- Negativa: Prueba propuesta: sin consentimiento específico por orden, impedir explorar archivos y permitir solo pruebas de hardware que no lean archivos.

## 5. Evidencia
Respuestas literales disponibles en la sección 0. La petición no resuelve por sí sola decisiones pendientes.

## 6. Veredicto
Estado: DENEGADO

Borrador de investigación. No habilita desarrollo sin resolver la sección 3 y confirmar el alcance.
