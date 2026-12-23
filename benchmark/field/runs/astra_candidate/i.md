---
type: 'Concept'
title: 'Piloto I'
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
- Reducir de 90 a 60 minutos la mediana semanal entre recepción y liberación de un contenedor.
- Atender primero la salida de camión más próxima. En empate cuenta la hora de recepción.
- Tras lavar envases de alérgenos, bloquear la cabina para cargas sin alérgenos hasta registrar una purga validada.
- Solo Calidad puede liberar cada contenedor después de revisar su inspección visual.
- Un rechazo abre una nueva pasada de lavado enlazada a la original.
- Usamos el número de serie grabado. Si es ilegible, apartamos la unidad sin asignarle identidad provisional.

## 1. Objetivo
Solicitud original: Necesitamos una herramienta para coordinar el lavado de contenedores retornables en la planta. Hoy usamos una pizarra y a veces una orden urgente termina esperando aunque haya una cabina libre.

Reducir de 90 a 60 minutos la mediana semanal entre recepción y liberación de un contenedor.

## 2. Alcance
IN-SCOPE: Programar lavados según la salida de camión más próxima, desempatar por recepción y enlazar cada nueva pasada por rechazo con la original.

OUT-OF-SCOPE: Las unidades con número de serie grabado ilegible se apartan sin asignarles identidad provisional.

## 3. Restricciones
Solo Calidad libera tras revisar la inspección visual. Una carga con alérgenos obliga a validar y registrar la purga antes de lavar cargas sin alérgenos.

A CONFIRMAR: Faltan las clases de contenedores admitidas y la evidencia que valida la purga. No ampliar la cobertura ni dar por validada una purga sin aclararlo.

## 4. Verificación
- Positiva: Prueba propuesta: presentar dos órdenes compatibles con distinta salida y comprobar que se atiende primero la del camión que sale antes.
- Negativa: Prueba propuesta: tras lavar envases con alérgenos, intentar introducir una carga sin alérgenos antes de registrar la purga validada y comprobar el bloqueo.

## 5. Evidencia
Respuestas literales disponibles en la sección 0. La petición no resuelve por sí sola decisiones pendientes.

## 6. Veredicto
Estado: DENEGADO

Borrador de investigación. No habilita desarrollo sin resolver la sección 3 y confirmar el alcance.
