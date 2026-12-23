# Clínica Norte — Relevamiento de Turnos (Anexo Ficticio de Evidencia)

> **Nota:** Datos completamente ficticios para demostrar la arquitectura de dos capas de CMV v2.0. No contiene datos reales de pacientes ni clientes.

## Línea base (Q3 2026)
- Promedio semanal de turnos programados: 420.
- Tasa de ausentismo sin recordatorio: 18,4% (77 turnos perdidos/semana).
- Recepción llama manualmente a ~60% de los pacientes el día anterior; el 40% restante queda sin aviso por falta de tiempo.

## Notas de canales
- La admisión ya captura correo electrónico y teléfono móvil con consentimiento explícito.
- SMS quedó descartado en v1 por costo unitario de operador.
- La aprobación de plantillas en WhatsApp Business suele demorar 3–5 días hábiles; el canal email puede salir de inmediato.

## Notas de integración con agenda (EHR)
- La agenda actual expone un feed de solo lectura (JSON) y un webhook de confirmación.
- El proveedor aún no documentó la política de reintentos/idempotencia ante errores HTTP 429/5xx (`reintentos-webhook-ehr` en zona congelada).
