# Reservas de salas por internet · Requisitos del piloto

El piloto cubre una sede del estudio. El objetivo es que los socios puedan reservar fácilmente, que la agenda evite dobles reservas y que los recordatorios ayuden a reducir las ausencias. Incluye reserva, confirmación, cancelación y aviso. Quedan fuera los pagos y los cambios de fecha.

## Criterio de aceptación indicado por el estudio

Con una sala libre y dos socios habilitados que compiten por el mismo turno de esa sala, debe quedar **una sola reserva provisional**. Gana la primera solicitud registrada. La otra se rechaza sin lista de espera. La prueba debe verificar tanto el resultado que ve cada socio como el estado de la agenda.

## Reglas para diseñar el recorrido

**R1. Acceso.** Solo los socios activos pueden reservar. Recepción solo consulta la agenda. Gerencia interviene en las cancelaciones tardías.

**R2. Elección del turno.** Luz y Sombra son independientes. Cada reserva ocupa una sala completa durante 90 minutos. Los turnos comienzan a las 10:00, 12:00 y 16:00, de martes a sábado, hora de Montevideo. Reservar Luz deja intacta la disponibilidad de Sombra.

**R3. Admisión.** Se puede reservar desde 14 días hasta dos horas antes del inicio, incluidos ambos límites. Cada socio puede tener como máximo dos reservas futuras entre ambas salas, incluidas las provisionales. El límite también debe cumplirse cuando se reciben varias solicitudes simultáneas.

**R4. Bloqueo y confirmación.** La solicitud aceptada crea una reserva provisional que bloquea la sala y el turno durante diez minutos. Si el socio confirma dentro del plazo, la reserva queda confirmada y sigue ocupando ese turno. Si el plazo vence sin confirmación, se libera el turno y la provisional deja de consumir cupo. Una solicitud rechazada no se reactiva al vencer el bloqueo.

**R5. Cancelación.** El socio puede cancelar su reserva hasta cuatro horas antes del inicio inclusive. Después solo gerencia puede cancelar. Esto implica que, si el socio reserva cuando faltan entre dos y menos de cuatro horas, desde el principio necesitará a gerencia para cancelar.

**R6. Recordatorio.** Se envía un único correo al socio titular seis horas antes del turno confirmado. Si al confirmar faltan menos de seis horas, se omite el recordatorio. Si falla el correo, se avisa a recepción y no se reintenta automáticamente. WhatsApp está pendiente de autorización y no se utiliza en el piloto.

## Casos de comprobación derivados de las reglas

| Situación | Resultado esperado |
|---|---|
| Turno del sábado a las 16:00, solicitado exactamente 14 días antes o ese sábado a las 14:00 | Ambos instantes están dentro del plazo. A las 14:01 ya no se admite una nueva solicitud. |
| Un socio tiene una reserva futura confirmada y una provisional | Se rechaza una tercera. Si vence la provisional, recupera un cupo. |
| Turno del sábado a las 16:00, confirmado el viernes | El recordatorio corresponde al sábado a las 10:00 si sigue confirmado. Si falla el envío, se avisa a recepción sin reintentar. |
| El socio confirma el sábado a las 11:00 para las 16:00 | Se omite el aviso. El titular puede cancelar a las 12:00. A las 12:01 solo puede hacerlo gerencia. |

## Recomendaciones de diseño

Distinguir claramente una reserva provisional de una confirmada. Mostrar el tiempo restante para confirmar y advertir antes de reservar si ya pasó el plazo de cancelación por el titular. Ante un conflicto, mostrar los turnos que siguen disponibles.

## Decisiones abiertas

La entrevista terminó sin precisar los siguientes puntos. Las recomendaciones anteriores tampoco constituyen criterios de aceptación acordados.

- Cómo verificar la identidad y la membresía activa, qué información ve cada perfil y qué acción confirma una reserva.
- Si un socio puede ocupar ambas salas a la misma hora y si conserva los diez minutos para confirmar cuando faltan menos de dos horas para el inicio.
- Cuándo se vuelve a ofrecer un turno cancelado y cómo se descarta un aviso pendiente tras la cancelación.
- Cómo resolver coincidencias exactas entre confirmación y vencimiento o envío, y por qué canal se avisa a recepción de un fallo.
- Qué medida de facilidad de uso se exigirá. El criterio de aceptación comunicado evalúa la concurrencia.
