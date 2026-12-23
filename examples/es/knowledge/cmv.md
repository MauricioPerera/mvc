---
type: 'Concept'
title: 'CMV — Clínica Norte: Asistente de Recordatorios de Turnos'
description: 'Contexto Mínimo Viable (Hard Frame v2.0) para la v1 del asistente de recordatorios de Clínica Norte.'
tags: ['cmv', 'discovery', 'hard-frame', 'ejemplo']
cmv_version: '2.0'
cmv_status: 'APROBADO_CONDICIONAL'
decisor: 'Directora de Operaciones'
updated: '2026-12-20'
gate:
  outcome_mode: 'quant'
  prd_ready: 'conditional'
  frozen_zones: ['aprobacion-plantilla-whatsapp', 'reintentos-webhook-ehr']
---

# CMV · Clínica Norte — Asistente de Recordatorios de Turnos (v1)

> **Hard Frame (≤ 1 página / ≤ 800 palabras).** Cifras de línea base y notas del proveedor viven en el anexo enlazado (`OKF §4`). Ejemplo ficticio sin datos reales de clientes.

## 0. Decisiones validadas

- `[2026-12-18 · Directora de Operaciones]` La v1 automatiza solo **recordatorios 24 h antes del turno** (sin mensajes el mismo día ni posconsulta).
- `[2026-12-19 · Directora de Operaciones]` **Email sale primero**; WhatsApp se habilita únicamente tras aprobar la plantilla oficial.
- `[2026-12-20 · Directora de Operaciones]` SMS queda fuera de v1 por costo por mensaje.

## 1. Objetivo (Outcome)

- **Estado actual:** El ausentismo es **18,4%**; recepción solo alcanza a llamar al 60% de los pacientes el día previo.
- **Resultado deseado:** 100% de los pacientes con consentimiento reciben un recordatorio automático 24 h antes con confirmación o cancelación en un clic.
- **Criterio (`quant`):** Bajar el ausentismo de **18,4% a ≤ 12,0%** en **8 semanas** desde el despliegue completo.

## 2. Alcance (Scope)

- **IN-SCOPE:** Lectura del feed de turnos de la agenda actual (EHR); envío automático 24 h antes por **email** (y **WhatsApp** tras aprobación); enlace de un clic para confirmar/cancelar actualizando el estado; resumen diario a recepción de turnos sin confirmar.
- **OUT-OF-SCOPE:** Envíos por SMS; chat conversacional con IA o triaje médico; reprogramación automática de horarios; cobros o facturación; formularios de admisión; rediseño del portal de pacientes.
- **Casos borde resueltos:**
  - Turnos reservados con menos de 24 h de anticipación **no** disparan recordatorio automático (se confirman al agendar).
  - Varios turnos del mismo paciente en el mismo día generan **un solo** recordatorio consolidado, no mensajes separados.
  - Pacientes sin consentimiento explícito continúan solo por llamada manual.
- **Profundidad:** `Producción` (una sede, ~420 turnos/semana).

## 3. Restricciones y zonas congeladas

- **Hard Constraints:** Prohibido incluir diagnóstico, nombre de procedimiento o notas clínicas en el mensaje (solo clínica, fecha, hora y apellido del profesional). Respetar baja de consentimiento en menos de 60 segundos. Integrar contra la API existente del EHR sin acceso directo a base de datos.
- **Dependencias:** Feed de solo lectura y webhook de confirmación del EHR, proveedor SMTP/API de email, aprobación de cuenta WhatsApp Business.
- **Supuestos:** Admisión registra correo/teléfono válido y consentimiento explícito para los pacientes incluidos.
- **Zonas congeladas (`A CONFIRMAR`):**
  - `aprobacion-plantilla-whatsapp` (`A CONFIRMAR`): Texto final y aprobación de plantilla en Meta → **Prohibido activar envíos por WhatsApp en producción hasta confirmar aprobación.**
  - `reintentos-webhook-ehr` (`A CONFIRMAR`): Política del proveedor ante HTTP 429/5xx e idempotencia → **Prohibido implementar reintentos automáticos más allá de una alerta manual a recepción hasta confirmar.**

## 4. Criterio de verificación (Proof of Done)

- **Escenario positivo:** Un turno de prueba con consentimiento a 24 h genera exactamente un email consolidado solo con clínica, fecha, hora y profesional; al pulsar **Confirmar**, se actualiza el EHR y sale del resumen de pendientes.
- **Escenario negativo / límite:** Turnos reservados con 6 h de anticipación o pacientes dados de baja envían **cero** mensajes. El payload rechaza campos de diagnóstico o notas clínicas. El envío por WhatsApp permanece deshabilitado mientras `aprobacion-plantilla-whatsapp` esté congelada.

## 5. Anexos de evidencia

- **Nodos OKF (`knowledge/`):** Ninguno por ahora.
- **Evidencia externa:** [Relevamiento de Clínica Norte (ficticio)](../docs/evidence/relevamiento_clinica.md).

## 6. Veredicto Gatekeeper

- **Estado:** `APROBADO_CONDICIONAL`
- **Siguiente paso habilitado:** Pasar a `egm-draft` / `specs/` para el flujo de email y el resumen diario, manteniendo congeladas `aprobacion-plantilla-whatsapp` y `reintentos-webhook-ehr`.
