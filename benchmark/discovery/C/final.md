---
type: 'Concept'
title: 'CMV — Reservas de salas del estudio'
description: 'Alcance, reglas y decisiones pendientes para el piloto de reservas en una sede.'
tags: ['cmv', 'discovery', 'reservas']
cmv_version: '2.0'
cmv_status: 'DENEGADO'
decisor: 'Gerencia del estudio'
updated: '2026-03-15'
gate:
  outcome_mode: 'quant'
  prd_ready: 'false'
  frozen_zones: ['piloto', 'confirmacion', 'avisos', 'medicion', 'whatsapp']
---

# CMV · Reservas de salas del estudio

## 0. Decisiones validadas

- [2026-03-15 · Gerencia del estudio] CONFIRMADO. Gerencia decide sobre el piloto. Atlas determina la disponibilidad y solo un socio puede obtener la provisional de cada sala y turno.
- [2026-03-15 · Gerencia del estudio] CONFIRMADO. Se fijan la grilla, el bloqueo provisional, las cancelaciones y el correo al titular.
- [2026-03-15 · Gerencia del estudio] CONFIRMADO. El piloto cubre una sede. La tercera ronda precisa la regla de correo y excluye las confirmaciones tardías del envío.

Los acuerdos anteriores son la fuente de las reglas y los resultados esperados marcados CONFIRMADO. Gerencia ratifica únicamente reglas explícitas sin conflicto.

## 1. Objetivo

**CONFIRMADO.** Hoy se pierde el 18 % de las horas por ausencias. El estudio quiere que los socios reserven por internet y reciban un aviso para reducir las ausencias. El criterio `quant` es bajar ese porcentaje al 9 % o menos en ocho semanas desde el lanzamiento.

## 2. Alcance

**IN-SCOPE · CONFIRMADO.** Piloto en una sede con reserva, confirmación, cancelación y recordatorio. Solo socios activos pueden reservar. Recepción solo consulta. Luz y Sombra son independientes. Cada reserva ocupa una sala completa durante 90 minutos. Los turnos empiezan a las 10, 12 y 16 de martes a sábado, hora de Montevideo.

La provisional bloquea la sala para ese turno durante diez minutos. Si el socio no confirma en ese plazo, se libera el turno. Para una reserva que sigue confirmada, se envía un único recordatorio por correo al socio titular seis horas antes del inicio.

**OUT-OF-SCOPE · CONFIRMADO.** Pagos, cambios de fecha, otras sedes, reservas parciales, altas por recepción, horarios fuera de la grilla y envíos por WhatsApp.

**Casos borde resueltos · CONFIRMADO.**

- Dos socios compiten por el mismo turno libre de una sala. Solo uno obtiene la provisional.
- Si al confirmar faltan menos de seis horas, se omite el recordatorio.
- El socio puede cancelar hasta cuatro horas antes inclusive. Después solo gerencia puede cancelar.

**Profundidad · A CONFIRMAR.** Falta decidir si el piloto admitirá reservas reales en producción o será una demostración controlada.

## 3. Restricciones y zonas congeladas

**CONFIRMADO.** Atlas es la única fuente de disponibilidad. Sin conexión se bloquean las altas.

**Supuestos y bloqueantes · A CONFIRMAR con gerencia.** No se adoptan supuestos adicionales.

- `piloto` — No autorizar reservas reales ni declarar fácil la experiencia hasta fijar la modalidad y ejemplos de uso aceptable y excluido.
- `confirmacion` — No elegir la acción del socio que confirma ni sus requisitos. Solo se conoce el plazo.
- `avisos` — No decidir si enviar o suprimir un correo pendiente cuando se cancela antes del envío.
- `medicion` — No calcular el éxito hasta acordar el total de horas de referencia, cómo contar cancelaciones y qué lanzamiento inicia la evaluación.

**Periférica · A CONFIRMAR.** `whatsapp` queda sin envíos hasta que gerencia valide la autorización.

## 4. Criterio de verificación

**Positivo · CONFIRMADO.** Con Atlas conectado y Luz libre el viernes a las 16, un socio activo reserva el jueves y confirma en cinco minutos. Mantener la reserva vigente. Verificar un único correo dirigido al titular el viernes a las 10, hora de Montevideo.

**Límites · CONFIRMADO.** Repetir con ambas salas libres y dos solicitudes simultáneas para Luz. Verificar una sola provisional, Sombra libre y liberación de Luz tras diez minutos sin confirmar. En una prueba independiente, confirmar el viernes a las 11 para las 16 y verificar cero recordatorios. Sin conexión a Atlas, comprobar que ninguna alta prospera.

## 5. Anexos de evidencia

[Pedido](../interview.txt), [ronda 1](a1.txt), [ronda 2](a2.txt), [revisión en frío](draft.review.txt) y [ronda 3](a3.txt).

## 6. Veredicto Gatekeeper

Estado: DENEGADO

Solo descubrimiento. Antes del PRD y del diseño, gerencia debe resolver `piloto`, `confirmacion`, `avisos` y `medicion`. Mantener `whatsapp` congelado. Para la futura especificación quedan la gestión de concurrencia y vencimientos, la detección de desconexiones, los reintentos de correo sin duplicados y las pruebas de permisos en el límite de cancelación.
