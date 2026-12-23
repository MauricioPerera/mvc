---
type: 'Concept'
title: 'CMV — Reservas de salas del estudio'
description: 'Piloto de reservas por internet y recordatorios para socios activos en una sede.'
tags: ['cmv', 'discovery', 'reservas']
cmv_version: '2.0'
cmv_status: 'DENEGADO'
decisor: 'Gerencia del estudio'
updated: '2026-03-15'
gate:
  outcome_mode: 'quant'
  prd_ready: 'false'
  frozen_zones: ['whatsapp', 'profundidad', 'cancelacion-aviso', 'medicion', 'dependencias']
---

# CMV · Reservas de salas del estudio

## 0. Decisiones validadas

- [2026-03-15 · Gerencia del estudio] CONFIRMADO. Piloto en una sede con Atlas como única fuente de disponibilidad. Se acuerdan el objetivo, las reglas de reserva y las restricciones del aviso descritas a continuación. Fuente de los puntos CONFIRMADOS en §§1–4: respuestas de Gerencia en §5.

## 1. Objetivo

**CONFIRMADO · quant.** Hoy se pierde el 18 % de las horas por ausencias. Reducir esa proporción al 9 % o menos en ocho semanas desde el lanzamiento mediante reservas en línea y recordatorios.

## 2. Alcance

**CONFIRMADO**

- **IN-SCOPE.** Reserva, confirmación, cancelación y aviso. Solo socios activos pueden reservar. Recepción solo consulta. Cada reserva ocupa una sala completa, Luz o Sombra. Son independientes. Turnos de 90 minutos de martes a sábado a las 10, 12 y 16, hora de Montevideo.
- **OUT-OF-SCOPE.** Pagos, cambios de fecha y otras sedes.
- **Profundidad.** Piloto en una sede. A CONFIRMAR si será demo controlada o producción.
- **Casos borde.** Para la misma sala y turno gana la primera solicitud registrada. Se rechaza la otra sin cola. El socio puede cancelar hasta cuatro horas antes inclusive. Después solo Gerencia puede cancelar.

## 3. Restricciones y zonas congeladas

**CONFIRMADO.** Sin conexión a Atlas se bloquean las altas. La reserva provisional bloquea la sala diez minutos. Si el socio no confirma en ese plazo, se libera. Si al confirmar faltan menos de seis horas para el turno, se omite el recordatorio. Solo se envía un recordatorio por correo al socio titular seis horas antes del turno confirmado. Incluye únicamente sala, fecha y hora. Se prohíbe incluir el nombre del socio. Sin permiso vigente al enviar, se suprime el aviso.

**A CONFIRMAR con Gerencia.** No se adoptan supuestos sobre estos puntos.

- `whatsapp`. Prohibido enviar por WhatsApp hasta recibir autorización.
- `profundidad`. No habilitar reservas reales hasta confirmar el entorno del piloto.
- `cancelacion-aviso`. No fijar el tratamiento del aviso pendiente al cancelar.
- `medicion`. No definir por inferencia el denominador, las exclusiones ni la fuente del indicador.
- `dependencias`. No asumir dónde comprobar la condición de socio activo o el permiso de envío.

## 4. Criterio de verificación

Pruebas derivadas de reglas **CONFIRMADAS**.

- **Positiva.** Con Atlas conectado y Luz libre para el sábado a las 16, un socio activo reserva el viernes a las 12 y confirma cinco minutos después. Con permiso vigente y reserva confirmada, comprobar el sábado a las 10 un único correo al titular con sala, fecha y hora, sin nombre.
- **Negativa.** Repetir retirando el permiso el sábado a las 9. Verificar que no se envía el recordatorio.
- **Límite.** Para ese turno, comprobar que el socio puede cancelar el sábado a las 12 y que a las 12:01 solo Gerencia puede hacerlo, usando reservas independientes.

- **Confirmación tardía.** Con Sombra disponible para el sábado a las 16, reservar a las 9:58 y confirmar a las 10:03 del mismo día. Aun con permiso vigente, verificar que no se envía aviso.

## 5. Anexos de evidencia

[Primera ronda](a1.txt), [segunda ronda](a2.txt) y [tercera ronda](a3.txt). Sin nodos OKF aportados.

## 6. Veredicto Gatekeeper

Estado: DENEGADO

Solo Discovery. Gerencia debe resolver `profundidad`, `cancelacion-aviso`, `medicion` y `dependencias`. La autorización de `whatsapp` puede seguir pendiente si se mantiene el canal excluido. No habilita PRD ni implementación.
