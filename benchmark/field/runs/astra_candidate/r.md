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
- Explorar archivos del cliente requiere consentimiento específico por orden. Sin él solo se permiten pruebas de hardware que no lean archivos.

## 1. Objetivo
Solicitud original: Necesitamos organizar mejor el taller de reparación de portátiles. Queremos saber dónde está cada equipo y que los clientes puedan seguir el arreglo sin llamar tanto.

Reducir un 30% las llamadas de seguimiento por cien órdenes abiertas frente al mes anterior, medido al terminar el primer mes.

## 2. Alcance
IN-SCOPE: Etiquetar cada ingreso incluso sin serie; localizar por zona, estantería y casilla o número de banco. El cliente consulta fase, entrega estimada y acciones pendientes.

OUT-OF-SCOPE: Quedan fuera de la vista del cliente las notas técnicas y los costes internos. Sin consentimiento específico por orden, solo caben pruebas de hardware que no lean archivos.

## 3. Restricciones
Acceso a la orden propia mediante enlace por correo y código SMS de cinco minutos. Registrar aceptación del presupuesto vigente; los aumentos requieren nueva aceptación.

A CONFIRMAR: Faltan las fases visibles al cliente y el destino del equipo ante un presupuesto vencido sin respuesta. No fijar esas fases ni disponer del portátil sin aclararlo.

## 4. Verificación
- Positiva: Prueba propuesta: entregar el equipo a un autorizado registrado previamente tras cotejar su documento original y recoger su firma.
- Negativa: Prueba propuesta: aumentar el presupuesto aprobado e intentar continuar sin nueva aceptación; comprobar que la reparación queda detenida.

## 5. Evidencia
Respuestas literales disponibles en la sección 0. La petición no resuelve por sí sola decisiones pendientes.

## 6. Veredicto
Estado: DENEGADO

Borrador de investigación. No habilita desarrollo sin resolver la sección 3 y confirmar el alcance.
