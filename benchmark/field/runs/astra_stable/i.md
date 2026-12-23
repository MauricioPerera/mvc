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

Reducir de 90 a 60 minutos la mediana semanal desde la recepción hasta la liberación del contenedor.

## 2. Alcance
IN-SCOPE: Programar lavados por salida de camión, desempatando por recepción. Identificar por serie grabada y enlazar cada relavado por rechazo con la pasada original.

OUT-OF-SCOPE: Apartar las unidades con serie ilegible sin asignarles identidad provisional.

## 3. Restricciones
Solo Calidad libera tras revisar la inspección visual. Tras una carga con alérgenos se exige purga validada y registrada antes de lavar cargas sin alérgenos.

A CONFIRMAR: Faltan clases de envases admitidas, evidencia de purga y cómputo de relavados. Evitar extender cobertura, declarar válida una purga o fijar ese cómputo por suposición.

## 4. Verificación
- Positiva: Prueba propuesta: con dos órdenes compatibles en espera, atender primero la de salida más próxima.
- Negativa: Prueba propuesta: intentar lavar una carga sin alérgenos tras otra con alérgenos sin registrar purga validada y comprobar el bloqueo.

## 5. Evidencia
Respuestas literales disponibles en la sección 0. La petición no resuelve por sí sola decisiones pendientes.

## 6. Veredicto
Estado: DENEGADO

Borrador de investigación. No habilita desarrollo sin resolver la sección 3 y confirmar el alcance.
