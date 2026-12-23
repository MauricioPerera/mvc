---
name: mvc-gatekeeper
description: Runs the Minimum Viable Context (MVC / CMV) v2.0 discovery gate to produce an OKF/KDD-valid 1-page Hard Frame, audit it with a cold Goldfish v2.1 subagent, and validate it deterministically with scripts/validate_mvc.py before PRD, EGM design, or KDD/CCDD contracts.
---

# MVC Gatekeeper Skill (v2.1)

Use this skill whenever starting a project, scoping a feature with ambiguous requirements, or converting a sprawling dossier into a 1-page OKF-compatible **Minimum Viable Context (`knowledge/mvc.md` or `knowledge/cmv.md`)**.

## Workflow

1. **Choose language & template**
   - English: `templates/mvc.md` + `prompts/gatekeeper-en.md` + `prompts/goldfish-auditor-en.md`
   - Spanish: `templates/cmv.es.md` + `prompts/gatekeeper-es.md` + `prompts/goldfish-auditor-es.md`

2. **Run the Gatekeeper interview (Phases 1–3)**
   - Read and strictly apply the chosen `prompts/gatekeeper-*.md`.
   - Ask 3–5 concrete questions per turn. Never fill gaps or accept umbrella terms without 1 positive example + 1 excluded edge case.
   - Keep the Core body **≤ 800 words**; place raw tables, transcripts, and research in external Evidence Annexes outside `knowledge/` (e.g., `docs/evidence/`).
   - Confirm `OUT-OF-SCOPE`, assumptions, and frozen zones explicitly with the owner.

3. **Write the OKF node (UTF-8 without BOM)**
   - Save as `knowledge/mvc.md` (or `knowledge/cmv.md`) and link it in `knowledge/index.md`.
   - Respect `docs/SPEC-v2.0.md`: `type: 'Concept'`, inline lowercase `tags` containing `'mvc'` or `'cmv'`, no multiline YAML `- item` lists in frontmatter, consistent `status` / `gate.prd_ready` / `gate.frozen_zones`.

4. **Run a cold Goldfish v2.1 audit (Phase 4)**
   - Spawn a **fresh subagent with zero conversation history**.
   - Pass **only** the contents of `prompts/goldfish-auditor-*.md` followed by the literal contents of the draft MVC file.
   - If the auditor returns `MVC_BLOCKER` / `BLOQUEANTE CMV`, resolve those business/scope gaps with the owner and re-run once. Keep `DEFER_TO_SPEC` / `DEFERIBLE A SPEC/PRD` items for `egm-draft` / `specs/`.

5. **Run deterministic validation (Phase 5)**
   ```bash
   python scripts/validate_mvc.py knowledge/mvc.md --strict
   ```
   When operating inside a KDD repository with task contracts:
   ```bash
   python scripts/validate_mvc.py knowledge/mvc.md --contracts-dir knowledge/contracts --strict
   ```
   Do not hand off to PRD, `egm-draft`, or non-draft contracts until validation exits `0` and the owner confirms the verdict (`APPROVED` or `CONDITIONALLY_APPROVED`).
