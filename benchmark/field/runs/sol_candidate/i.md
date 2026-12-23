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

## 1. Objetivo
Solicitud original: Necesitamos una herramienta para coordinar el lavado de contenedores retornables en la planta. Hoy usamos una pizarra y a veces una orden urgente termina esperando aunque haya una cabina libre.

Reducir de 90 a 60 minutos la mediana semanal entre recepción y liberación de contenedores; falta plazo de logro.

## 2. Alcance
IN-SCOPE: Coordinación del lavado; prioridad por salida de camión más próxima, desempate por recepción. Un rechazo de Calidad abre otra pasada enlazada a la original.

OUT-OF-SCOPE: Por confirmar.

## 3. Restricciones
Tras lavar envases de alérgenos, bloquear cargas sin alérgenos hasta purga validada. Solo Calidad libera contenedores tras revisar su inspección visual.

A CONFIRMAR: Faltan exclusiones, validador de purga, urgencias sin cabina compatible, interrupciones y plazo objetivo; no asumir validadores, preempciones ni reinicios de lavados.

## 4. Verificación
- Positiva: Prueba propuesta: dos órdenes compatibles esperan; se atiende primero la salida de camión más próxima y Calidad libera tras revisar la inspección visual.
- Negativa: Prueba propuesta: Calidad rechaza un contenedor y se abre otra pasada de lavado enlazada a la original.

## 5. Evidencia
Respuestas literales disponibles en la sección 0. La petición no resuelve por sí sola decisiones pendientes.

## 6. Veredicto
Estado: DENEGADO

Borrador de investigación. No habilita desarrollo sin resolver la sección 3 y confirmar el alcance.
