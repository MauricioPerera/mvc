---
type: 'Concept'
title: 'MVC — <Project Name>'
description: 'Minimum Viable Context (Hard Frame v2.0) for <Project Name>.'
tags: ['mvc', 'discovery', 'hard-frame']
mvc_version: '2.0'
mvc_status: 'CONDITIONALLY_APPROVED'
owner: '<Decision Maker>'
updated: '<YYYY-MM-DD>'
gate:
  outcome_mode: 'binary'
  prd_ready: 'conditional'
  frozen_zones: ['<frozen-zone-id>']
---

# MVC · <Project Name>

> **Hard Frame (≤ 1 page / ≤ 800 words).** Detailed rules, tables, and research live in linked annexes (`OKF §4`: do not duplicate). Update this node before changing `specs/` or `knowledge/contracts/`.

## 0. Validated Decisions

- `[<YYYY-MM-DD> · <Owner>]` <Closed decision that sets or supersedes a rule.>

## 1. Objective (Outcome)

- **Current state:** <Observable pain, bottleneck, or limitation today.>
- **Desired state:** <What has changed in reality after delivery.>
- **Criterion (`quant` or `binary`):** <Metric + time window, OR observable capability without manual workarounds.>

## 2. Scope

- **IN-SCOPE:** <Surfaces, flows, or modules included in this version.>
- **OUT-OF-SCOPE:** <Explicit exclusions, future ideas, and over-engineering traps.>
- **Edge cases resolved:**
  - <Edge case 1: what enters and how.>
  - <Edge case 2: what stays excluded and why.>
- **Depth:** `<POC | Controlled Demo | Production>`

## 3. Constraints & Frozen Zones

- **Hard Constraints:** <Non-negotiable business rules, required stack, budget, security, privacy, or legal rules.>
- **Dependencies:** <External APIs, accesses, third-party systems, or people.>
- **Assumptions:** <Conditions assumed true in the target environment.>
- **Frozen zones (`TO_CONFIRM` / `CONFLICT`):**
  - `<frozen-zone-id>` (`TO_CONFIRM`): <Open unknown> → **Forbidden to assume or implement until verified with `<source/owner>`.**

## 4. Proof of Done

- **Positive scenario:** <Repeatable check and visible expected outcome.>
- **Negative / boundary check:** <What the system must reject, ignore, or abstain from doing (including frozen zones).>

## 5. Evidence Annexes

- **OKF nodes (`knowledge/`):** <Relative links to `.md` nodes or None yet.>
- **External evidence:** <Links outside `knowledge/` (e.g., `../docs/evidence/...`) or URLs `https://...`.>

## 6. Gatekeeper Verdict

- **Status:** `CONDITIONALLY_APPROVED` *(valid: `DENIED` | `CONDITIONALLY_APPROVED` | `APPROVED`)*
- **Next step enabled:** <Handoff target (`egm-draft` / `specs/` / `knowledge/contracts/`) and frozen zones that stay blocked.>
