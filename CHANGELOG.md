# Changelog

All notable changes to this project will be documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- [MVC v2.2 experimental beta](prompts/experimental/README.md) offers an optional omissions review after Goldfish. The default v2.1 workflow and v2.0 schema remain unchanged.
- [Reproducible benchmarks](benchmark/README.md) including [paired requirements interviews](benchmark/field/README.md).

## [0.1.0] - 2026-12-23

### Added
- **MVC / CMV v2.0 normative specification** (`docs/SPEC-v2.0.md`): 5 invariants, 4 pillars + decision log, 3-state gate, OKF compatibility rules, and calibrated cold Goldfish v2.1 audit protocol.
- **Stack integration guide** (`docs/INTEGRATION-EGM-KDD-CCDD.md`): how MVC v2.0 connects upstream of EGM, KDD, and CCDD v0.4.0 without documentation drift.
- **OKF/KDD-compatible templates** (`templates/mvc.md`, `templates/cmv.es.md`).
- **Bilingual prompts** (`prompts/`): Gatekeeper v2.1 (`gatekeeper-en.md`, `gatekeeper-es.md`) and calibrated cold Goldfish Auditor v2.1 (`goldfish-auditor-en.md`, `goldfish-auditor-es.md`).
- **Agent Skill** (`.agents/skills/mvc-gatekeeper/SKILL.md`).
- **Deterministic stdlib validator** (`scripts/validate_mvc.py`): zero LLM calls, validates OKF frontmatter, UTF-8 BOM, inline YAML discipline, MVC v2.0 gate consistency, required sections, scope boundaries, placeholder detection, word-count budget, internal link/orphan checks, and optional KDD contract gating (`--contracts-dir`).
- **Unit test suite** (`tests/test_validate_mvc.py`, `tests/test_site.py`) and **GitHub Actions CI** (`.github/workflows/validate.yml`, Ubuntu + Windows matrix).
- **Interactive GitHub Pages guide** (`site/index.html`, `.github/workflows/deploy-pages.yml`): zero-dependency bilingual (ES/EN) explainer with Non-technical / Technical view toggle, Does / Does-not breakdown, 3-state Gate simulator, copyable OKF example, 4-layer stack overview, and FAQ.
- **Sanitized bilingual examples** (`examples/en/`, `examples/es/`): fictional appointment reminder assistant passing both `validate_mvc.py --strict` and KDD's `validate_okf.py`.
