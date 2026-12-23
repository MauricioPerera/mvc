---
type: 'Concept'
title: 'CMV — Reservas de salas del estudio'
description: 'Piloto de reservas en línea y recordatorios para socios activos.'
tags: ['cmv', 'discovery', 'reservas']
cmv_version: '2.0'
cmv_status: 'DENEGADO'
decisor: 'Gerencia del estudio'
updated: '2026-03-15'
gate:
  outcome_mode: 'quant'
  prd_ready: 'false'
  frozen_zones: ['piloto', 'confirmacion', 'avisos', 'whatsapp', 'medicion']
---

# CMV · Reservas de salas del estudio

## 0. Decisiones validadas

- [2026-03-15 · Gerencia del estudio] CONFIRMADO por la primera ronda. Gerencia decide sobre el piloto, fija la meta y exige que la competencia por un turno produzca una sola reserva provisional.
- [2026-03-15 · Gerencia del estudio] CONFIRMADO por la segunda ronda. Se fijan los turnos, el bloqueo provisional, el aviso por correo y los límites de cancelación.

Las reglas y los resultados esperados marcados CONFIRMADO se atribuyen a estos acuerdos.

## 1. Objetivo

**CONFIRMADO.** Hoy se pierde el 18 % de las horas por ausencias. El estudio quiere que sus socios reserven salas por internet y reciban un recordatorio. Criterio `quant` de éxito en las ocho semanas desde el lanzamiento del piloto, reducir las horas perdidas por ausencias al 9 % o menos.

## 2. Alcance

**IN-SCOPE · CONFIRMADO.** Solo socios activos pueden reservar. Recepción solo consulta. Luz y Sombra son independientes. Cada reserva ocupa una sala completa durante 90 minutos. Los turnos empiezan a las 10, 12 y 16 de martes a sábado, hora de Montevideo.

La reserva provisional bloquea esa sala para ese turno durante diez minutos. Si el socio no confirma en ese plazo, se libera el turno. Para cada turno confirmado se envía un recordatorio por correo solo al socio titular, seis horas antes del inicio.

**OUT-OF-SCOPE · CONFIRMADO.** Reservas parciales, altas por recepción, turnos fuera de la grilla y envíos por WhatsApp.

**Casos borde · CONFIRMADO.** Si dos socios compiten por el mismo turno de una sala libre, solo uno obtiene la provisional. El socio puede cancelar exactamente cuatro horas antes o con mayor anticipación. Con menos de cuatro horas solo gerencia puede cancelar.

**Profundidad.** CONFIRMADO que es un piloto. A CONFIRMAR si se aceptan reservas reales en producción o se hará una demostración controlada.

## 3. Restricciones y zonas congeladas

**CONFIRMADO.** Atlas es la única fuente de disponibilidad. Sin conexión se bloquean las altas.

**A CONFIRMAR con gerencia.** No se adoptan supuestos para cubrir estos vacíos.

- `piloto` · Bloqueante. No autorizar operación real ni ampliar el alcance sin concretar profundidad, exclusiones restantes y qué experiencia se considera fácil.
- `confirmacion` · Bloqueante. No decidir cómo confirma el socio ni imponer condiciones adicionales sin validación.
- `avisos` · Bloqueante. No decidir si se envían avisos tras una cancelación o cuando faltan menos de seis horas al confirmar.
- `whatsapp` · Periférica. Prohibido habilitar envíos hasta obtener autorización.
- `medicion` · No declarar cumplimiento hasta validar el denominador y el tratamiento de cancelaciones en el cálculo.

## 4. Criterio de verificación

**CONFIRMADO · Positivo.** Con Atlas conectado y Luz libre el viernes a las 16, un socio activo reserva y confirma en cinco minutos el jueves. Comprobar que solo el titular recibe un recordatorio por correo el viernes a las 10, hora de Montevideo.

**CONFIRMADO · Límites.** Repetir con dos socios activos solicitando simultáneamente ese turno libre. Verificar una única provisional, la disponibilidad independiente de Sombra si estaba libre y la liberación de Luz al agotarse los diez minutos sin confirmar. Desconectar Atlas e intentar otra alta. Debe quedar bloqueada.

## 5. Anexos de evidencia

[Pedido inicial](../interview.txt), [primera ronda](a1.txt) y [segunda ronda](a2.txt).

## 6. Veredicto Gatekeeper

**DENEGADO.** Solo descubrimiento. Siguen abiertas `piloto`, `confirmacion`, `avisos`, `whatsapp` y `medicion`. Pendientes la confirmación explícita de gerencia y la auditoría en frío.
