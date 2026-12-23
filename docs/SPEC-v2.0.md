# Minimum Viable Context (MVC / CMV) — Specification v2.0

## 1. Definition

**Minimum Viable Context (MVC)** — in Spanish, **Contexto Mínimo Viable (CMV)** — is a **one-page clarity contract (*Hard Frame*)** that acts as a **gate between Discovery and Delivery** (PRD, technical design, or AI-assisted implementation).

Its goal is not to document every detail of a project, but to fix the **minimum set of facts, boundaries, and verifiable criteria** an agent or human needs to work without filling gaps with assumptions.

> **Golden Rule v2.0:** *If you cannot fit on one page (≤ 800 words) what changes, what is in and out of scope, what is non-negotiable, what remains unconfirmed, and how the result is verified, you are still in Discovery.*

---

## 2. The 5 Invariants

1. **Never fill gaps.** When information is missing, the agent must expose the gap rather than completing it with plausible assumptions.
2. **Two-layer architecture (Core vs. Evidence Annexes).** The MVC Core stays strictly concise (**≤ 800 words** in the Markdown body) so it fits cleanly inside any context window. Extensive tables, matrices, logs, transcripts, and research live in **Evidence Annexes** linked by reference — never duplicated inside the core (`OKF §4`).
3. **Explicit epistemology.** Every material claim carries a certainty status:
   - `CONFIRMED` / `CONFIRMADO` — backed by a named source or decisor + date.
   - `TO_CONFIRM` / `A CONFIRMAR` — frozen zone; agents may not infer or build upon it.
   - `CONFLICT` / `CONFLICTO` — sources disagree; requires a human decision before acting on that area.
4. **No umbrella terms without concrete examples.** Words such as *"secure"*, *"fast"*, *"scalable"*, *"integrated"*, *"complete"*, or *"intuitive"* are invalid until grounded with at least **1 positive example and 1 excluded edge case**.
5. **Living, versioned contract.** When scope or business rules change, **update the MVC node first**, then update specs, PRDs, or task contracts.

---

## 3. Required Structure (`## 0.` through `## 6.`)

| Section | Name (EN / ES) | Requirement |
|---|---|---|
| `## 0.` | Validated Decisions / Decisiones validadas | Chronological log (`[YYYY-MM-DD · Owner]`) of closed agreements. Superseding decisions must explicitly note what they replace. |
| `## 1.` | Objective (Outcome) / Objetivo | Current state, desired state, and a **bimodal criterion**: **`quant`** (baseline + metric + time window) **or** **`binary`** (observable capability with no manual workaround). Avoid inventing premature metrics for POCs or internal tools. |
| `## 2.` | Scope / Alcance | Must include explicit **`IN-SCOPE`**, explicit **`OUT-OF-SCOPE`**, at least 2 resolved **edge cases**, and **depth** (`POC` / `Controlled Demo` / `Production`). |
| `## 3.` | Constraints & Frozen Zones / Restricciones y zonas congeladas | Hard constraints (business, stack, budget, security, privacy, legal), critical dependencies, explicit assumptions, and **frozen zones** stating *what action is forbidden* until verified. |
| `## 4.` | Proof of Done / Criterio de verificación | At least one **positive** repeatable scenario and one **negative / boundary** check (what the system must reject, ignore, or abstain from doing). |
| `## 5.` | Evidence Annexes / Anexos de evidencia | Links to internal OKF `.md` nodes (if any) and external evidence files (outside `knowledge/`) or URLs. |
| `## 6.` | Gatekeeper Verdict / Veredicto Gatekeeper | Must match the frontmatter status and list remaining frozen zones or blockers. |

---

## 4. Three-State Gate & Consistency Rules

| Frontmatter Status (EN / ES) | `gate.prd_ready` | `gate.frozen_zones` | What It Unlocks |
|---|---|---|---|
| `DENIED` / `DENEGADO` | `'false'` | Any (typically `[]` or open blockers) | Discovery only. Blocks PRD and non-draft KDD task contracts. |
| `CONDITIONALLY_APPROVED` / `APROBADO_CONDICIONAL` | `'conditional'` | **Non-empty** list | Allows design/delivery **strictly on confirmed scope**. Frozen zones carry an explicit no-assumption rule. |
| `APPROVED` / `APROBADO` | `'true'` | **Empty** list (`[]`) | Clean handoff to PRD, technical design (`egm-draft`), or task contracts. |

Any mismatch between status, `prd_ready`, and `frozen_zones` fails deterministic validation (`ERROR [GATE_CONSISTENCY]`).

---

## 5. OKF / KDD Compatibility Contract

To remain 100% valid under `scripts/validate_okf.py` from [`MauricioPerera/KDD`](https://github.com/MauricioPerera/KDD):

1. **Encoding:** UTF-8 **without BOM**. (A BOM breaks KDD's `lines[0].strip() != '---'` frontmatter check.)
2. **File type:** `type` MUST be exactly `'Concept'` (not `'MVC'` or `'CMV'`).
3. **Required OKF keys:** `type`, `title`, `description`, and `tags` (non-empty lowercase inline list containing `'mvc'` or `'cmv'`).
4. **Minimal YAML dialect:** Use only scalars, **inline lists** `['a', 'b']`, and indented mappings inside frontmatter. **Do not use multiline `- item` YAML lists.**
5. **Link hygiene:** Relative links resolving *inside* `knowledge/` MUST point to an existing `.md` file or directory. Non-`.md` evidence files (`.csv`, `.xlsx`, `.pdf`, images) live outside `knowledge/` (e.g., `../docs/evidence/`) or as external URLs.
6. **Indexing:** Link `knowledge/mvc.md` (or `knowledge/cmv.md`) from `knowledge/index.md` to prevent `ERROR [ORPHAN]`.

### Canonical Frontmatter Keys

```yaml
---
type: 'Concept'
title: 'MVC — Project Name'
description: 'One-line summary of this Hard Frame.'
tags: ['mvc', 'discovery', 'hard-frame']
mvc_version: '2.0'          # or cmv_version: '2.0'
mvc_status: 'CONDITIONALLY_APPROVED'  # or cmv_status
owner: 'Decision Maker'     # or decisor
updated: '2026-12-23'       # YYYY-MM-DD
gate:
  outcome_mode: 'binary'    # 'quant' | 'binary'
  prd_ready: 'conditional'  # 'true' | 'false' | 'conditional'
  frozen_zones: ['zone-id'] # [] when APPROVED
---
```

---

## 6. Cold Goldfish Audit Protocol (v2.1)

A Gatekeeper agent conversing over many turns accumulates implicit chat context and begins assuming details that were never written down. Before approving an MVC node, run a **cold Goldfish audit** in a **fresh context with zero conversation history**, passing **only** the draft MVC file and the auditor prompt (`prompts/goldfish-auditor-en.md` or `prompts/goldfish-auditor-es.md`).

The v2.1 auditor classifies findings into two buckets to avoid blocking Discovery on implementation details:

- **`MVC_BLOCKER` / `BLOQUEANTE CMV`:** internal contradiction, scope leak, missing edge case, or business/scope ambiguity that forces guessing a business decision. **Must be closed before approval.**
- **`DEFER_TO_SPEC` / `DEFERIBLE A SPEC/PRD`:** technical architecture or implementation details (storage engine, auth mechanism, env var names, retry timeouts, deduplication policy) that belong in `egm-draft` / `specs/` and **must not** block the MVC gate.

Verdict values:
- `SELF_CONTAINED` / `AUTOSUFICIENTE` — zero blockers, zero material deferrals.
- `APPROVED_WITH_DEFERRALS` / `APROBADO_CON_DEFERIBLES` — zero blockers; ready for design with deferrals carried forward as the technical agenda.
- `NEEDS_CHANGES` / `REQUIERE_AJUSTES` — at least one `MVC_BLOCKER` / `BLOQUEANTE CMV` remains.

---

## 7. Evolution from v1 to v2.0

| Dimension | MVC v1 | MVC v2.0 |
|---|---|---|
| Pillars | 3 (Objective, Scope, Constraints) | **4 + Decision Log** (adds Proof of Done & dated traceability) |
| Outcome format | Always metric + time window | **Bimodal:** `quant` or `binary` |
| Uncertainty handling | All-or-nothing blocking | Explicit **frozen zones** + 3-state gate |
| Document scaling | Single page (often ballooned into dossiers) | **2 layers:** Core (≤ 800 words) + Evidence Annexes |
| Self-containment check | Same-chat Gatekeeper review | **Cold Goldfish v2.1** audit (`MVC_BLOCKER` vs. `DEFER_TO_SPEC`) |
| Validation | Manual | Deterministic CLI (`scripts/validate_mvc.py`) + OKF compatibility |
