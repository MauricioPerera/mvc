# MVC — Minimum Viable Context (Contexto Mínimo Viable)

[English](#english) | [Español](#español)

[![validate-mvc](https://github.com/MauricioPerera/mvc/actions/workflows/validate.yml/badge.svg)](https://github.com/MauricioPerera/mvc/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

> **Interactive Guide (ES / EN · Non-technical & Technical views):** [https://mauricioperera.github.io/mvc/](https://mauricioperera.github.io/mvc/)

<a id="english"></a>

## English

Gatekeeper and Goldfish v2.1 remain the default. [MVC v2.2 experimental beta](prompts/experimental/README.md#english) adds an optional review for missing business rules.

[Reproducible three-group pilot](benchmark/README.md) · The control and full MVC tied on 36 synthetic queries. This pilot does not establish a reduction in unsupported decisions.

**Minimum Viable Context (MVC / CMV) v2.0** is a **1-page clarity contract (*Hard Frame*)** that acts as a **gate between Discovery and Delivery** (PRD, technical design, or AI-assisted implementation).

It solves the root failure mode of naive AI coding: **an LLM never stops at missing information — it fills the gap with plausible assumptions** ("well-intentioned hallucination"). MVC reverses that dynamic by forcing ambiguity, exclusions, frozen zones, and verification criteria into a single auditable OKF node before any design or code begins.

> **Golden Rule v2.0:** *If you cannot fit on one page (≤ 800 words) what changes, what is in and out of scope, what is non-negotiable, what remains unconfirmed, and how the outcome is verified, you are still in Discovery.*

### The 4 Pillars + Decision Log

| Section | Purpose | Failure Mode Blocked |
|---|---|---|
| **0. Validated Decisions** | Dated log of closed agreements with owner/decisor | Circular debates and silent overwrites across sessions |
| **1. Objective (Outcome)** | Bimodal: `quant` (metric + window) **or** `binary` (observable capability) | Premature fake metrics and output-instead-of-outcome thinking |
| **2. Scope + Edge Cases** | Explicit `IN-SCOPE`, `OUT-OF-SCOPE`, resolved edge cases, and depth | Agent scope creep and over-engineering |
| **3. Constraints & Frozen Zones** | Hard constraints, dependencies, assumptions, and frozen `TO_CONFIRM`/`CONFLICT` items | Building on unverified claims or hidden business rules |
| **4. Proof of Done** | Positive acceptance scenario + negative/boundary test | Unverifiable specs and unchecked edge conditions |

### 3-State Gate

| Status (EN / ES) | `gate.prd_ready` | Meaning |
|---|---|---|
| `DENIED` / `DENEGADO` | `'false'` | Critical gap or conflict. Stay in Discovery; no PRD or non-draft contracts. |
| `CONDITIONALLY_APPROVED` / `APROBADO_CONDICIONAL` | `'conditional'` | Core is complete; ≥ 1 peripheral zone is frozen with an explicit no-assumption rule. |
| `APPROVED` / `APROBADO` | `'true'` | All 4 pillars closed, `frozen_zones: []`, zero blockers. Ready for design/delivery. |

### Quickstart

1. **Copy a template** into your repository's `knowledge/` folder:
   ```bash
   cp templates/mvc.md knowledge/mvc.md
   # or in Spanish:
   cp templates/cmv.es.md knowledge/cmv.md
   ```
2. **Run the Gatekeeper** using [`prompts/gatekeeper-en.md`](prompts/gatekeeper-en.md) (or load the [Agent Skill](.agents/skills/mvc-gatekeeper/SKILL.md)).
3. **Run a cold Goldfish audit** in a fresh context with **no chat history** using [`prompts/goldfish-auditor-en.md`](prompts/goldfish-auditor-en.md). It separates **`MVC_BLOCKER`** (business/scope gaps) from **`DEFER_TO_SPEC`** (technical details for design).
4. **Validate deterministically** (stdlib Python 3.10+, 0 LLM calls):
   ```bash
   python scripts/validate_mvc.py knowledge/mvc.md --strict
   ```
   Optional KDD contract gate (blocks non-draft contracts while MVC is `DENIED`):
   ```bash
   python scripts/validate_mvc.py knowledge/mvc.md --contracts-dir knowledge/contracts --strict
   ```
   Machine-readable JSON output:
   ```bash
   python scripts/validate_mvc.py examples/en/knowledge/mvc.md --json
   ```

### Where MVC Fits in the 4-Layer Stack

| Layer | Methodology | Role |
|---|---|---|
| **0. Discovery → Delivery** | **MVC v2.0** *(this repo)* | Filters business ambiguity; freezes unconfirmed items; produces 1-page OKF root node |
| **1. Technical Design** | [**EGM**](https://github.com/google/elephant-goldfish-model) | Drafts specs with deep context (*Elephant*) and audits them cold (*Goldfish*) |
| **2. Repo Construction** | [**KDD**](https://github.com/MauricioPerera/KDD) | Stores rules as OKF nodes; executes tasks with `touch_only`, `tests_sha256`, and CI checks |
| **3. Agent Runtime & CI** | [**CCDD v0.4.0**](https://github.com/MauricioPerera/ccdd) | Hardens live LLM context payloads with slot priorities, hashes, Ed25519 attestations, and L3 guardrails |

See [`docs/INTEGRATION-EGM-KDD-CCDD.md`](docs/INTEGRATION-EGM-KDD-CCDD.md) for the full mapping and anti-drift pattern.

### Repository Map

```text
mvc/
├── .agents/skills/mvc-gatekeeper/SKILL.md   # Agent skill entrypoint
├── .github/workflows/
│   ├── validate.yml                         # Dual-OS CI (Ubuntu + Windows)
│   └── deploy-pages.yml                     # GitHub Pages deployment
├── site/
│   ├── index.html                           # Interactive ES/EN guide (Non-technical & Technical)
│   └── .nojekyll
├── docs/
│   ├── SPEC-v2.0.md                         # Normative MVC/CMV v2.0 spec
│   └── INTEGRATION-EGM-KDD-CCDD.md          # 4-layer stack guide
├── examples/
│   ├── en/                                  # Fictional English example (OKF-valid)
│   └── es/                                  # Fictional Spanish example (OKF-valid)
├── prompts/
│   ├── gatekeeper-en.md / gatekeeper-es.md
│   └── goldfish-auditor-en.md / goldfish-auditor-es.md
├── scripts/validate_mvc.py                  # Stdlib deterministic validator
├── templates/mvc.md / templates/cmv.es.md   # OKF/KDD-ready templates
└── tests/test_validate_mvc.py               # unittest suite
```

### CLI Options (`scripts/validate_mvc.py`)

| Flag | Default | Description |
|---|---|---|
| `--max-words N` | `800` | Maximum word budget for the Markdown body (emits `WARNING [LENGTH]`). |
| `--allow-placeholders` | off | Allows `<placeholder>` tokens (for validating templates). |
| `--strict` | off | Fails (`exit 1`) on warnings as well as errors. |
| `--knowledge-dir DIR` | auto | Explicit OKF root for internal link and `index.md` orphan checks. |
| `--contracts-dir DIR` | none | Blocks non-draft KDD contracts when MVC status is `DENIED`/`DENEGADO`. |
| `--json` | off | Emits JSON report (`files`, `summary`, `findings`, `passed`). |

The validator accepts a standalone status in section 6 or a line starting with
`Status:` or `Estado:`, as shown in the templates. The verdict and both status
keys, if present, must agree. English and Spanish equivalents are accepted.
Each frozen zone requires a nonblank string identifier.

When a knowledge root is detected or specified, it must contain `index.md`.
For a denied node, `--contracts-dir` checks Markdown files directly in that
directory except `TEMPLATE-*`. Each must explicitly declare `status: draft`
in frontmatter. Exit code 0 indicates document validity. Check the actual
status and owner approval separately before proceeding to delivery.


### Development & Verification

```bash
python -m unittest discover -s tests -v
python scripts/validate_mvc.py examples/en/knowledge/mvc.md --strict
python scripts/validate_mvc.py examples/es/knowledge/cmv.md --strict
python scripts/validate_mvc.py templates/mvc.md --allow-placeholders --strict
python scripts/validate_mvc.py templates/cmv.es.md --allow-placeholders --strict
```

---

<a id="español"></a>

## Español

Gatekeeper y Goldfish v2.1 siguen siendo el flujo predeterminado. [MVC v2.2 beta experimental](prompts/experimental/README.md#español) añade una revisión opcional para detectar reglas de negocio omitidas.

[Piloto reproducible de tres grupos](benchmark/README.md) · El control y MVC completo empataron en 36 consultas ficticias. El piloto no demuestra una reducción de decisiones sin respaldo.

**Contexto Mínimo Viable (CMV / MVC) v2.0** es un **contrato de claridad de una página (*Hard Frame*)** que actúa como **compuerta (*gate*) entre *Discovery* y *Delivery*** (PRD, diseño técnico o ejecución asistida por IA).

Ataca el fallo raíz del desarrollo ingenuo con IA: **un LLM nunca se detiene ante un vacío de información — lo rellena con suposiciones plausibles** ("alucinación con buena intención"). El CMV invierte esa dinámica exponiendo ambigüedades, exclusiones, zonas congeladas y criterios de verificación en un único nodo OKF auditable antes de diseñar o escribir código.

> **Regla de oro v2.0:** *Si no puedes escribir en una página (≤ 800 palabras) qué cambia, qué entra y qué no, qué no se negocia, qué sigue sin confirmar y cómo se comprueba el resultado, todavía estás en Discovery.*

> **Guía visual interactiva (ES / EN · vistas No técnico y Técnico):** [https://mauricioperera.github.io/mvc/](https://mauricioperera.github.io/mvc/)

### Inicio rápido

1. **Copia la plantilla** en la carpeta `knowledge/` de tu repo:
   ```bash
   cp templates/cmv.es.md knowledge/cmv.md
   ```
2. **Corre el Gatekeeper** con [`prompts/gatekeeper-es.md`](prompts/gatekeeper-es.md) (o usa la skill [`.agents/skills/mvc-gatekeeper/SKILL.md`](.agents/skills/mvc-gatekeeper/SKILL.md)).
3. **Ejecuta la auditoría Goldfish en frío** (chat o subagente nuevo **sin historial**) con [`prompts/goldfish-auditor-es.md`](prompts/goldfish-auditor-es.md). Separa **`BLOQUEANTE CMV`** (vacíos de negocio/alcance) de **`DEFERIBLE A SPEC/PRD`** (detalles técnicos para el diseño).
4. **Valida de forma determinista** (Python 3.10+ solo stdlib, 0 LLMs):
   ```bash
   python scripts/validate_mvc.py knowledge/cmv.md --strict
   ```
   Con guarda opcional sobre contratos KDD (bloquea contratos que no estén en `draft` si el CMV está `DENEGADO`):
   ```bash
   python scripts/validate_mvc.py knowledge/cmv.md --contracts-dir knowledge/contracts --strict
   ```

### Compatibilidad con KDD / OKF

Los archivos emitidos usan `type: 'Concept'`, listas YAML inline en minúsculas y UTF-8 sin BOM, por lo que pasan directamente el validador **`scripts/validate_okf.py`** de [MauricioPerera/KDD](https://github.com/MauricioPerera/KDD) sin modificaciones.

Consulta [`docs/SPEC-v2.0.md`](docs/SPEC-v2.0.md) para la especificación normativa y [`docs/INTEGRATION-EGM-KDD-CCDD.md`](docs/INTEGRATION-EGM-KDD-CCDD.md) para encadenar **MVC v2.0 → EGM → KDD → CCDD v0.4.0** sin duplicar reglas.

### Licencia

[MIT](LICENSE) © 2026 Mauricio Perera.
