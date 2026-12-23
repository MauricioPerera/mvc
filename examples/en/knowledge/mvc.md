---
type: 'Concept'
title: 'MVC — Acme Clinic Appointment Reminder Assistant'
description: 'Minimum Viable Context (Hard Frame v2.0) for the v1 reminder assistant for Acme Clinic.'
tags: ['mvc', 'discovery', 'hard-frame', 'example']
mvc_version: '2.0'
mvc_status: 'CONDITIONALLY_APPROVED'
owner: 'Clinic Operations Director'
updated: '2026-12-20'
gate:
  outcome_mode: 'quant'
  prd_ready: 'conditional'
  frozen_zones: ['whatsapp-template-approval', 'ehr-webhook-retry']
---

# MVC · Acme Clinic Appointment Reminder Assistant (v1)

> **Hard Frame (≤ 1 page / ≤ 800 words).** Baseline figures and vendor notes live in the linked annex (`OKF §4`). Fictional example with zero real customer data.

## 0. Validated Decisions

- `[2026-12-18 · Clinic Operations Director]` v1 automates **24-hour-ahead reminders** only (no same-day or post-visit messaging).
- `[2026-12-19 · Clinic Operations Director]` **Email ships first**; WhatsApp activates only after template approval.
- `[2026-12-20 · Clinic Operations Director]` SMS is excluded from v1 due to per-message carrier cost.

## 1. Objective (Outcome)

- **Current state:** No-show rate is **18.4%**; receptionists manually call only 60% of patients the day before.
- **Desired state:** 100% of opted-in patients receive an automated reminder 24 h before their visit with a one-tap confirm/cancel action.
- **Criterion (`quant`):** Reduce no-show rate from **18.4% to ≤ 12.0%** within **8 weeks** after full rollout.

## 2. Scope

- **IN-SCOPE:** Read-only sync from the EHR appointment feed; automated reminder sent 24 h prior via **email** (and **WhatsApp** once approved); one-tap confirm/cancel link updating appointment status; daily receptionist summary of unconfirmed visits.
- **OUT-OF-SCOPE:** SMS delivery; two-way AI chat or medical triage; automated rescheduling/slot picking; billing or payment collection; intake form collection; patient portal redesign.
- **Edge cases resolved:**
  - Appointments booked less than 24 h in advance receive **no** automated reminder (receptionist confirms during intake).
  - Multi-visit bookings on the same day trigger **one** consolidated reminder listing all times, not separate messages.
  - Patients without opt-in consent remain manual-call only.
- **Depth:** `Production` (single clinic location, ~420 visits/week).

## 3. Constraints & Frozen Zones

- **Hard Constraints:** Never include diagnosis, procedure names, or sensitive medical notes in reminder text (clinic name, date, time, and doctor surname only). Honor patient opt-out within 60 seconds. Use the clinic's existing EHR API — no replacement or direct database access.
- **Dependencies:** Existing EHR read-only feed and confirmation webhook, email provider (SMTP/API), WhatsApp Business account approval.
- **Assumptions:** Intake captures valid email/phone and explicit reminder consent for opted-in patients.
- **Frozen zones (`TO_CONFIRM`):**
  - `whatsapp-template-approval` (`TO_CONFIRM`): Final WhatsApp Business template wording and Meta approval status → **Forbidden to enable WhatsApp sends in production until approved.**
  - `ehr-webhook-retry` (`TO_CONFIRM`): Vendor retry/idempotency contract on HTTP 429/5xx → **Forbidden to implement automatic webhook retries beyond a manual receptionist alert until vendor confirms.**

## 4. Proof of Done

- **Positive scenario:** A test opted-in appointment scheduled 24 h ahead triggers exactly one consolidated email reminder containing only clinic, date, time, and doctor surname; clicking **Confirm** updates the EHR status and excludes the visit from the unconfirmed summary.
- **Negative / boundary check:** Appointments booked 6 h ahead or belonging to opted-out patients send **zero** messages. Reminder payload rejects any field containing diagnosis or notes. WhatsApp send path stays disabled while `whatsapp-template-approval` is frozen.

## 5. Evidence Annexes

- **OKF nodes (`knowledge/`):** None yet.
- **External evidence:** [Clinic audit notes (fictional)](../docs/evidence/clinic_audit_notes.md).

## 6. Gatekeeper Verdict

- **Status:** `CONDITIONALLY_APPROVED`
- **Next step enabled:** Proceed to `egm-draft` / `specs/` for the email reminder flow and daily unconfirmed summary, keeping `whatsapp-template-approval` and `ehr-webhook-retry` frozen.
