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
- Se genera una etiqueta interna única por ingreso incluso si la serie del fabricante es ilegible o falta.
- Cada equipo tiene una ubicación obligatoria formada por zona, estantería y casilla, o por número de banco de trabajo.
- Se muestran fase, fecha estimada de entrega y acciones pendientes del cliente. Las notas técnicas y los costes internos permanecen ocultos.
- El cliente accede solo a su orden mediante enlace enviado por correo y un código SMS válido durante cinco minutos.
- Reducir un 30 % las llamadas de seguimiento por cada cien órdenes abiertas frente al mes anterior, medido al terminar el primer mes.
- Solo se inicia la reparación con aceptación registrada de la versión vigente del presupuesto. Cualquier aumento exige nueva aceptación antes de continuar.
- Cada cambio de custodio exige escanear la etiqueta del equipo y la credencial del receptor. Se conserva el historial con fecha y hora.
- Se entrega únicamente al titular o a un autorizado registrado previamente, tras cotejar el documento original y recoger firma.

## 1. Objetivo
Solicitud original: Necesitamos organizar mejor el taller de reparación de portátiles. Queremos saber dónde está cada equipo y que los clientes puedan seguir el arreglo sin llamar tanto.

Reducir un 30 % las llamadas de seguimiento por cien órdenes abiertas frente al mes anterior, medido al finalizar el primer mes.

## 2. Alcance
IN-SCOPE: Etiquetar cada ingreso aun sin serie. Localizar por zona, estantería y casilla o banco numerado. Mostrar al cliente fase, entrega estimada y acciones pendientes.

OUT-OF-SCOPE: Excluir notas técnicas y costes internos de la vista del cliente.

## 3. Restricciones
Enlace por correo y código SMS válido cinco minutos para la orden propia. Al cambiar custodio, escanear etiqueta y credencial del receptor y conservar historial fechado con hora.

A CONFIRMAR: Faltan fases visibles, tratamiento del presupuesto rechazado y criterio para clasificar llamadas. Evitar publicar fases supuestas, cerrar por rechazo o incluir llamadas ambiguas en la métrica.

## 4. Verificación
- Positiva: Prueba propuesta: entregar al titular o autorizado registrado previamente tras cotejar documento original y recoger firma.
- Negativa: Prueba propuesta: aumentar el presupuesto aceptado y comprobar que la reparación se detiene hasta obtener aceptación registrada de la versión vigente.

## 5. Evidencia
Respuestas literales disponibles en la sección 0. La petición no resuelve por sí sola decisiones pendientes.

## 6. Veredicto
Estado: DENEGADO

Borrador de investigación. No habilita desarrollo sin resolver la sección 3 y confirmar el alcance.
