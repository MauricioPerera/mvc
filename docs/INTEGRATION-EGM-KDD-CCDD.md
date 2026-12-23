# Integration Guide: MVC v2.0 → EGM → KDD → CCDD v0.4.0

These four methodologies do not compete. They form a **progressive control pipeline** from human business discovery (lowest determinism) to CI/runtime enforcement (highest determinism).

---

## 1. Four-Layer Comparison

| Dimension | **MVC v2.0** *(this repo)* | [**EGM**](https://github.com/google/elephant-goldfish-model) | [**KDD**](https://github.com/MauricioPerera/KDD) | [**CCDD v0.4.0**](https://github.com/MauricioPerera/ccdd) |
|---|---|---|---|---|
| **Stage** | Layer 0 · Discovery → Delivery | Layer 1 · Technical Design | Layer 2 · Repo Construction & QA | Layer 3 · Agent Runtime & CI |
| **Core question** | *Do we have enough business clarity to start without inventing?* | *Does the design hold up without conversational bias?* | *Can an ephemeral agent implement & prove a task in Git?* | *Does the live LLM context payload respect budgets, policies & security?* |
| **Primary artifact** | `knowledge/mvc.md` (≤ 800 words) + linked annexes | `concepts_brief.md` → `design_draft.md` → Goldfish reports | OKF graph (`knowledge/`), task contracts, rules, `acceptance.json` | `context.yaml`, `expected-hashes.json`, Ed25519 attestations, L3 guardrails |
| **Scope control** | `IN-SCOPE` / `OUT-OF-SCOPE` + edge cases (semantic) | Zoom-out critique + enumerated file list | `touch_only` perimeter check (`validate_perimeter.py`) | Slot isolation (`static` → `system`; `dynamic`/`runtime` → `<untrusted_slot>`) |
| **Verification** | 3-state gate + Proof of Done + cold Goldfish v2.1 | Multi-persona cold review (`comprehension`, `design`, `readiness`) | 0-LLM deterministic gates (`tests_sha256`, complexity, Layer 3 rule engine) | 0-LLM deterministic/crypto gates (SHA-256, `R1–R9`, Ed25519, fail-closed L3) |
| **Friction** | Very low (minutes; works with non-technical stakeholders) | Medium (interactive drafting + subagent stages) | Medium-high (repo template + CI + optional KDD-Board) | High initial setup; zero LLM cost per CI L1/L2 run |

---

## 2. How MVC v2.0 Maps Mechanically into KDD

| MVC v2.0 Section | Translation in KDD |
|---|---|
| `## 0. Decisiones validadas` + `## 5. Anexos` | OKF nodes under `knowledge/` (linked, zero duplication per `OKF §4`) |
| `## 2. OUT-OF-SCOPE` | Guides what paths are excluded from each contract's `touch_only` list |
| `## 3. Hard Constraints` | Rule contracts (`rule_engine.py`), behavior contracts (`behavior/v1`), and Layer 3 checks |
| `## 4. Proof of Done` | Frozen test oracle sealed with `tests_sha256` and `acceptance.json` |
| Core ≤ 800 words | Fixed low-token entry node for `scripts/assemble_context.py` |

---

## 3. Anti-Drift Workflow (Single Source of Truth)

Avoid keeping separate copies of business rules across docs, specs, and task contracts.

```text
[1. MVC v2.0]   knowledge/mvc.md (or knowledge/cmv.md), indexed in knowledge/index.md
       │        Passed through cold Goldfish v2.1 + validate_mvc.py --strict
       │        Passed directly as Context File
       ▼
[2. EGM]        egm-draft produces specs/<feature>.md; egm-review audits cold
       │        References [MVC](../knowledge/mvc.md) instead of copying rules
       ▼
[3. KDD]        knowledge/contracts/<task>.md references [MVC](../mvc.md)
       │        Enforces touch_only, tests_sha256, and optional --contracts-dir gate
       ▼
[4. CCDD v0.4]  (If the product ships LLM agents) Hard Constraints feed priority-1
                static `policies` slot (compaction: none, sign: true) in context.yaml
```

### Rule of Thumb: Pick Only the Layers You Need
- **MVC v2.0 alone:** discovery workshops, client scoping, quick prototypes, internal tools.
- **MVC v2.0 + EGM:** complex features with costly architectural decisions.
- **MVC v2.0 + EGM + KDD:** ongoing codebases built with ephemeral AI agents requiring immutable tests and audit trails.
- **+ CCDD v0.4.0:** production software containing LLM agents whose live prompts/policies require cryptographic governance.
