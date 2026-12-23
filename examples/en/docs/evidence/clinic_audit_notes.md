# Acme Clinic — Appointment Audit Notes (Fictional Evidence Annex)

> **Note:** Fictional dataset for demonstrating MVC v2.0 two-layer documentation. No real patient or clinic data.

## Baseline (Q3 2026)
- Average weekly scheduled appointments: 420.
- No-show rate without reminders: 18.4% (77 missed visits/week).
- Receptionists currently call ~60% of patients manually the day before; 40% receive no reminder due to staff time limits.

## Channel Notes
- Patients already provide mobile numbers and email addresses at intake.
- SMS was ruled out for v1 due to per-message carrier cost in the target region.
- WhatsApp Business API template approval typically takes 3–5 business days; email reminders can launch immediately.

## EHR Integration Notes
- Existing EHR exposes a read-only appointment feed (JSON) and a confirmation webhook endpoint.
- Retry behavior on HTTP 429/5xx from the EHR webhook is undocumented by the vendor (`ehr-webhook-retry` frozen zone).
